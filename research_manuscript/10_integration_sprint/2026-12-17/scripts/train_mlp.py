import csv
import json
import hashlib
from pathlib import Path
from itertools import zip_longest

import numpy as np
from scipy.special import expit

ROOT = Path(__file__).resolve().parents[1]
DATA = ROOT.parent / "2026-12-16/dataset_v1/full"

SEED = 20261217
rng = np.random.default_rng(SEED)

DIM = 277
BATCH = 512
EPOCHS = 30
LR = 0.001
PATIENCE = 5

EXPECTED = {
    "train": 229376,
    "validation": 49152
}

with open(DATA / "trajectory_partitions.csv") as f:
    parts = {
        r["trajectory_id"]: r["partition"]
        for r in csv.DictReader(f)
    }

data = {
    p: {
        "X": np.zeros((n, DIM), dtype=np.float32),
        "y": np.zeros((n, 2), dtype=np.float32)
    }
    for p, n in EXPECTED.items()
}

counts = dict.fromkeys(EXPECTED, 0)

print("Loading train and validation data...", flush=True)

with open(DATA / "observations.csv") as fo, \
     open(DATA / "truth_labels.csv") as ft:

    for o, t in zip_longest(
        csv.DictReader(fo),
        csv.DictReader(ft)
    ):
        assert o is not None and t is not None
        assert o["record_id"] == t["record_id"]

        p = parts[o["trajectory_id"]]

        if p not in EXPECTED:
            continue

        i = counts[p]
        values = []

        for key in ["history_x", "history_z"]:
            h = json.loads(o[key])
            assert 1 <= len(h) <= 8
            assert all(0 <= v <= 15 for v in h)
            values.extend([16] * (8 - len(h)) + h)

        for j, v in enumerate(values):
            data[p]["X"][i, j * 17 + v] = 1

        data[p]["X"][i, -5:] = [
            int(o[k]) for k in [
                "valid_x", "valid_z",
                "dropout_x", "dropout_z",
                "calibration_flag"
            ]
        ]

        data[p]["y"][i] = [
            int(t["logical_x"]),
            int(t["logical_z"])
        ]

        counts[p] += 1

assert counts == EXPECTED

Xt = data["train"]["X"]
yt = data["train"]["y"]

Xv = data["validation"]["X"]
yv = data["validation"]["y"]

print("Loaded:", counts, flush=True)

def weight(a, b):
    return (
        rng.standard_normal((a, b))
        * np.sqrt(2 / a)
    ).astype(np.float32)

params = {
    "W1": weight(DIM, 64),
    "b1": np.zeros(64, dtype=np.float32),
    "W2": weight(64, 32),
    "b2": np.zeros(32, dtype=np.float32),
    "W3": weight(32, 2),
    "b3": np.zeros(2, dtype=np.float32)
}

m = {k: np.zeros_like(v) for k, v in params.items()}
v = {k: np.zeros_like(w) for k, w in params.items()}

def forward(X):
    z1 = X @ params["W1"] + params["b1"]
    a1 = np.maximum(z1, 0)

    z2 = a1 @ params["W2"] + params["b2"]
    a2 = np.maximum(z2, 0)

    z3 = a2 @ params["W3"] + params["b3"]

    return z1, a1, z2, a2, z3

def loss_fn(z, y):
    return float(
        np.mean(np.logaddexp(0, z) - y * z)
    )

best_loss = float("inf")
best_params = None
best_epoch = 0
stale = 0
step = 0
history = []

for epoch in range(1, EPOCHS + 1):

    order = rng.permutation(len(Xt))
    total_loss = 0.0

    for start in range(0, len(order), BATCH):

        idx = order[start:start+BATCH]
        X = Xt[idx]
        y = yt[idx]

        z1, a1, z2, a2, z3 = forward(X)

        total_loss += loss_fn(z3, y) * len(idx)

        dz3 = (expit(z3) - y) / y.size

        dz2 = (
            dz3 @ params["W3"].T
        ) * (z2 > 0)

        dz1 = (
            dz2 @ params["W2"].T
        ) * (z1 > 0)

        grads = {
            "W3": a2.T @ dz3,
            "b3": dz3.sum(axis=0),
            "W2": a1.T @ dz2,
            "b2": dz2.sum(axis=0),
            "W1": X.T @ dz1,
            "b1": dz1.sum(axis=0)
        }

        step += 1

        for k in params:
            g = grads[k]

            m[k] = 0.9 * m[k] + 0.1 * g
            v[k] = 0.999 * v[k] + 0.001 * g*g

            mh = m[k] / (1 - 0.9**step)
            vh = v[k] / (1 - 0.999**step)

            params[k] -= LR * mh / (
                np.sqrt(vh) + 1e-8
            )

    train_loss = total_loss / len(Xt)

    logits = forward(Xv)[-1]
    val_loss = loss_fn(logits, yv)

    assert np.isfinite(train_loss)
    assert np.isfinite(val_loss)

    pred = (logits >= 0).astype(np.int8)
    errors = (pred != yv).mean(axis=0)

    history.append({
        "epoch": epoch,
        "train_loss": train_loss,
        "validation_loss": val_loss,
        "validation_error_x": float(errors[0]),
        "validation_error_z": float(errors[1])
    })

    print(
        f"Epoch {epoch:02d} | "
        f"Train loss={train_loss:.6f} | "
        f"Val loss={val_loss:.6f} | "
        f"X error={errors[0]*100:.4f}% | "
        f"Z error={errors[1]*100:.4f}%",
        flush=True
    )

    if val_loss < best_loss - 1e-6:
        best_loss = val_loss
        best_epoch = epoch
        best_params = {
            k: w.copy() for k, w in params.items()
        }
        stale = 0
    else:
        stale += 1

    if stale >= PATIENCE:
        print("Early stopping", flush=True)
        break

assert best_params is not None
params = best_params

model = ROOT / "models/supervised_mlp.npz"
np.savez_compressed(model, **params)

results = []

for partition, X, y in [
    ("train", Xt, yt),
    ("validation", Xv, yv)
]:
    pred = (forward(X)[-1] >= 0).astype(np.int8)

    for b, basis in enumerate(["X", "Z"]):

        target = y[:, b]
        p = pred[:, b]

        tp = int(np.sum((target == 1) & (p == 1)))
        tn = int(np.sum((target == 0) & (p == 0)))
        fp = int(np.sum((target == 0) & (p == 1)))
        fn = int(np.sum((target == 1) & (p == 0)))

        precision = tp / max(tp + fp, 1)
        recall = tp / max(tp + fn, 1)
        specificity = tn / max(tn + fp, 1)

        f1 = (
            2 * precision * recall /
            max(precision + recall, 1e-12)
        )

        results.append({
            "model": "mlp_history",
            "partition": partition,
            "basis": basis,
            "records": len(target),
            "errors": fp + fn,
            "accuracy": (tp + tn) / len(target),
            "logical_class_error_rate": (fp + fn) / len(target),
            "balanced_accuracy": (recall + specificity) / 2,
            "precision": precision,
            "recall": recall,
            "f1": f1,
            "tp": tp,
            "tn": tn,
            "fp": fp,
            "fn": fn
        })

out = ROOT / "results/mlp_training_results.csv"

with open(out, "w") as f:
    writer = csv.DictWriter(
        f, fieldnames=list(results[0])
    )
    writer.writeheader()
    writer.writerows(results)

with open(ROOT / "training/mlp_epoch_history.csv", "w") as f:
    writer = csv.DictWriter(
        f, fieldnames=list(history[0])
    )
    writer.writeheader()
    writer.writerows(history)

manifest = {
    "model": "supervised_mlp",
    "architecture": [277, 64, 32, 2],
    "seed": SEED,
    "numpy": np.__version__,
    "optimizer": "Adam",
    "learning_rate": LR,
    "batch_size": BATCH,
    "max_epochs": EPOCHS,
    "patience": PATIENCE,
    "completed_epochs": len(history),
    "best_epoch": best_epoch,
    "best_validation_loss": best_loss,
    "fit_partition": "train",
    "selection_partition": "validation",
    "test_evaluation": "PENDING",
    "heldout_evaluation": "PENDING",
    "dataset_manifest_sha256": hashlib.sha256(
        (DATA / "dataset_manifest.json").read_bytes()
    ).hexdigest(),
    "script_sha256": hashlib.sha256(
        Path(__file__).read_bytes()
    ).hexdigest(),
    "model_sha256": hashlib.sha256(
        model.read_bytes()
    ).hexdigest(),
    "independent_verification": "PENDING"
}

(ROOT / "provenance/mlp_training_manifest.json").write_text(
    json.dumps(manifest, indent=2) + "\n"
)

print("\nBest epoch:", best_epoch)
print("Best validation loss:", best_loss)
print("MLP TRAINING: PASS")
print("Model:", model)
print("Results:", out)
