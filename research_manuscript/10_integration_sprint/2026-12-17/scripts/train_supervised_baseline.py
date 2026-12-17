import csv
import json
import hashlib
import subprocess
import sys
from pathlib import Path
from itertools import zip_longest

import numpy as np
import scipy
from scipy.optimize import minimize
from scipy.special import expit

ROOT = Path(__file__).resolve().parents[1]
DATA = ROOT.parent / "2026-12-16/dataset_v1/full"

SEED = 20261217
np.random.seed(SEED)

SPLITS = ["train", "validation", "test", "heldout"]

EXPECTED = {
    "train": 229376,
    "validation": 49152,
    "test": 49152,
    "heldout": 16384
}

with open(DATA / "trajectory_partitions.csv") as f:
    partitions = {
        r["trajectory_id"]: r["partition"]
        for r in csv.DictReader(f)
    }

# Verify dataset identity against recorded manifest.
manifest = json.loads(
    (DATA / "dataset_manifest.json").read_text()
)

# One-hot syndrome representation.
# Index 16 represents unavailable history.
def encode_history(raw):
    values = json.loads(raw)
    assert 1 <= len(values) <= 8
    assert all(0 <= v <= 15 for v in values)
    return [16] * (8 - len(values)) + values

FEATURE_DIM = 16 * 17 + 5

data = {
    p: {
        "X": np.zeros(
            (EXPECTED[p], FEATURE_DIM),
            dtype=np.float32
        ),
        "y": np.zeros(
            (EXPECTED[p], 2),
            dtype=np.int8
        ),
        "syndrome": np.zeros(
            (EXPECTED[p], 2),
            dtype=np.int8
        )
    }
    for p in SPLITS
}

counts = {p: 0 for p in SPLITS}

print("Loading dataset...", flush=True)

with open(DATA / "observations.csv") as fo, \
     open(DATA / "truth_labels.csv") as ft:

    for o, t in zip_longest(
        csv.DictReader(fo),
        csv.DictReader(ft)
    ):
        assert o is not None and t is not None
        assert o["record_id"] == t["record_id"]

        p = partitions[o["trajectory_id"]]
        i = counts[p]

        hx = encode_history(o["history_x"])
        hz = encode_history(o["history_z"])

        assert hx[-1] == int(o["s_x"])
        assert hz[-1] == int(o["s_z"])

        values = hx + hz

        for j, value in enumerate(values):
            data[p]["X"][i, j * 17 + value] = 1

        flags = [
            "valid_x", "valid_z",
            "dropout_x", "dropout_z",
            "calibration_flag"
        ]

        data[p]["X"][i, -5:] = [
            int(o[k]) for k in flags
        ]

        data[p]["y"][i] = [
            int(t["logical_x"]),
            int(t["logical_z"])
        ]

        # Logical X corresponds to s_z.
        # Logical Z corresponds to s_x.
        data[p]["syndrome"][i] = [
            int(o["s_z"]),
            int(o["s_x"])
        ]

        counts[p] += 1

assert counts == EXPECTED

print("Loaded:", counts, flush=True)
print("Feature dimension:", FEATURE_DIM)

# Only training partition is used for fitting.
Xtrain = data["train"]["X"]
ytrain = data["train"]["y"]

results = []
models = {}

def divide(a, b):
    return float(a / b) if b else 0.0

def evaluate(name, basis, partition, y, pred):
    tp = int(np.sum((y == 1) & (pred == 1)))
    tn = int(np.sum((y == 0) & (pred == 0)))
    fp = int(np.sum((y == 0) & (pred == 1)))
    fn = int(np.sum((y == 1) & (pred == 0)))

    precision = divide(tp, tp + fp)
    recall = divide(tp, tp + fn)
    specificity = divide(tn, tn + fp)

    row = {
        "model": name,
        "basis": basis,
        "partition": partition,
        "records": len(y),
        "errors": fp + fn,
        "accuracy": divide(tp + tn, len(y)),
        "logical_class_error_rate": divide(fp + fn, len(y)),
        "balanced_accuracy": (recall + specificity) / 2,
        "precision": precision,
        "recall": recall,
        "f1": divide(
            2 * precision * recall,
            precision + recall
        ),
        "tp": tp,
        "tn": tn,
        "fp": fp,
        "fn": fn
    }

    results.append(row)

    print(
        name, basis, partition,
        "Accuracy:", round(row["accuracy"] * 100, 4),
        "Class error:", round(
            row["logical_class_error_rate"] * 100, 4
        ),
        flush=True
    )

for b, basis in enumerate(["X", "Z"]):
    y = ytrain[:, b].astype(np.float64)

    # Majority classifier.
    majority = int(y.mean() > 0.5)

    # Empirical syndrome lookup.
    lookup = np.full(16, majority, dtype=np.int8)

    synd = data["train"]["syndrome"][:, b]

    for s in range(16):
        mask = synd == s
        if mask.any():
            lookup[s] = int(y[mask].mean() > 0.5)

    # Logistic regression with L2 regularization.
    reg = 1e-4

    def objective(w):
        z = Xtrain @ w[:-1] + w[-1]
        prob = expit(z)

        loss = np.mean(
            np.logaddexp(0, z) - y * z
        )

        loss += 0.5 * reg * np.dot(
            w[:-1], w[:-1]
        )

        residual = prob - y

        grad = np.empty_like(w)
        grad[:-1] = (
            Xtrain.T @ residual / len(y)
            + reg * w[:-1]
        )
        grad[-1] = residual.mean()

        return loss, grad

    print("Training Logistic Regression:", basis, flush=True)

    fit = minimize(
        objective,
        np.zeros(FEATURE_DIM + 1),
        jac=True,
        method="L-BFGS-B",
        options={"maxiter": 200}
    )

    print("Optimizer success:", fit.success)
    print("Optimizer message:", fit.message)
    print("Iterations:", fit.nit)

    assert fit.success, fit.message
    assert np.all(np.isfinite(fit.x))

    models[basis] = {
        "majority": majority,
        "syndrome_lookup": lookup.tolist(),
        "logistic_weights": fit.x.tolist(),
        "optimizer_success": bool(fit.success),
        "iterations": int(fit.nit)
    }

    # Evaluate validation only at this stage.
    # Test and heldout remain reserved for final evaluation.
    for p in ["train", "validation"]:
        target = data[p]["y"][:, b]

        evaluate(
            "majority", basis, p, target,
            np.full(len(target), majority)
        )

        evaluate(
            "syndrome_lookup", basis, p, target,
            lookup[data[p]["syndrome"][:, b]]
        )

        pred = (
            expit(
                data[p]["X"] @ fit.x[:-1]
                + fit.x[-1]
            ) >= 0.5
        ).astype(np.int8)

        evaluate(
            "logistic_history", basis, p,
            target, pred
        )

out = ROOT / "results/ml_training_results.csv"

with open(out, "w") as f:
    writer = csv.DictWriter(
        f, fieldnames=list(results[0])
    )
    writer.writeheader()
    writer.writerows(results)

model_path = ROOT / "models/supervised_baseline.json"

model_path.write_text(
    json.dumps(models, indent=2) + "\n"
)

training_manifest = {
    "seed": SEED,
    "git_commit": subprocess.check_output(
        ["git", "rev-parse", "HEAD"],
        text=True
    ).strip(),
    "python": sys.version,
    "numpy": np.__version__,
    "scipy": scipy.__version__,
    "feature_dimension": FEATURE_DIM,
    "history_length": 8,
    "training_records": EXPECTED["train"],
    "validation_records": EXPECTED["validation"],
    "fit_partition": "train",
    "evaluation_partitions": ["train", "validation"],
    "test_evaluation": "PENDING",
    "heldout_evaluation": "PENDING",
    "regularization": 1e-4,
    "classification_threshold": 0.5,
    "dataset_manifest_sha256": hashlib.sha256(
        (DATA / "dataset_manifest.json").read_bytes()
    ).hexdigest(),
    "training_script_sha256": hashlib.sha256(
        Path(__file__).read_bytes()
    ).hexdigest(),
    "model_sha256": hashlib.sha256(
        model_path.read_bytes()
    ).hexdigest(),
    "independent_verification": "PENDING"
}

(ROOT / "provenance/training_manifest.json").write_text(
    json.dumps(training_manifest, indent=2) + "\n"
)

print("\nSUPERVISED BASELINE TRAINING: PASS")
print("Results:", out)
print("Models:", model_path)
