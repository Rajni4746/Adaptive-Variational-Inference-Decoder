import csv
import json
import hashlib
from pathlib import Path
from collections import defaultdict
from itertools import zip_longest

import numpy as np

ROOT = Path(__file__).resolve().parents[1]
DATA = ROOT.parent / "2026-12-16/dataset_v1/full"

def sha(path):
    return hashlib.sha256(path.read_bytes()).hexdigest()

baseline_path = ROOT / "models/supervised_baseline.json"
mlp_path = ROOT / "models/supervised_mlp.npz"

baseline_manifest = json.loads(
    (ROOT / "provenance/training_manifest.json").read_text()
)

mlp_manifest = json.loads(
    (ROOT / "provenance/mlp_training_manifest.json").read_text()
)

assert sha(baseline_path) == baseline_manifest["model_sha256"]
assert sha(mlp_path) == mlp_manifest["model_sha256"]

dataset_hash = sha(DATA / "dataset_manifest.json")

assert dataset_hash == baseline_manifest["dataset_manifest_sha256"]
assert dataset_hash == mlp_manifest["dataset_manifest_sha256"]

expected_hashes = {
    "observations.csv":
        "8c11222b1697669de2123c09c2078da5934812528d87a99f605c97b7e7832c93",
    "truth_labels.csv":
        "14e1f9f5cfd59861b7fd0e1f6cb2fd88557c0c1de44d46379fc2c0d6d68d9e70",
    "trajectory_partitions.csv":
        "de80e918de67c51d20cf2bed89cefd2414f66ccfd51605bacbad7219e8855ad1"
}

for name, expected in expected_hashes.items():
    assert sha(DATA / name) == expected, name

baseline = json.loads(baseline_path.read_text())

with np.load(mlp_path, allow_pickle=False) as f:
    mlp = {k: f[k] for k in f.files}

with open(DATA / "trajectory_partitions.csv") as f:
    parts = {
        r["trajectory_id"]: r
        for r in csv.DictReader(f)
    }

groups = defaultdict(list)

with open(DATA / "observations.csv") as fo, \
     open(DATA / "truth_labels.csv") as ft:

    for o, t in zip_longest(
        csv.DictReader(fo),
        csv.DictReader(ft)
    ):
        assert o is not None and t is not None
        assert o["record_id"] == t["record_id"]

        tid = o["trajectory_id"]

        if parts[tid]["partition"] not in ["test", "heldout"]:
            continue

        x = np.zeros(277, dtype=np.float32)
        values = []

        for key in ["history_x", "history_z"]:
            h = json.loads(o[key])
            assert 1 <= len(h) <= 8
            assert all(0 <= v <= 15 for v in h)
            values.extend([16] * (8 - len(h)) + h)

        for j, v in enumerate(values):
            x[j * 17 + v] = 1

        x[-5:] = [
            int(o[k]) for k in [
                "valid_x", "valid_z",
                "dropout_x", "dropout_z",
                "calibration_flag"
            ]
        ]

        groups[tid].append((
            x,
            [int(t["logical_x"]), int(t["logical_z"])],
            [int(o["s_z"]), int(o["s_x"])]
        ))

assert len(groups) == 16

rows = []

for tid, records in groups.items():

    assert len(records) == 4096

    X = np.stack([r[0] for r in records])
    y = np.asarray([r[1] for r in records])
    synd = np.asarray([r[2] for r in records])

    a1 = np.maximum(X @ mlp["W1"] + mlp["b1"], 0)
    a2 = np.maximum(a1 @ mlp["W2"] + mlp["b2"], 0)
    logits = a2 @ mlp["W3"] + mlp["b3"]

    predictions = {
        "majority": np.zeros_like(y),
        "syndrome_lookup": np.zeros_like(y),
        "logistic_history": np.zeros_like(y),
        "mlp_history": (logits >= 0).astype(int)
    }

    for b, basis in enumerate(["X", "Z"]):
        model = baseline[basis]

        predictions["majority"][:, b] = model["majority"]

        lookup = np.asarray(model["syndrome_lookup"])

        predictions["syndrome_lookup"][:, b] = lookup[synd[:, b]]

        w = np.asarray(model["logistic_weights"])

        predictions["logistic_history"][:, b] = (
            X @ w[:-1] + w[-1] >= 0
        ).astype(int)

    for name, pred in predictions.items():

        for b, basis in enumerate(["X", "Z", "joint"]):

            if basis == "joint":
                target = np.zeros(len(y), dtype=int)
                guess = np.any(pred != y, axis=1).astype(int)
            else:
                target = y[:, b]
                guess = pred[:, b]

            errors = int(np.sum(target != guess))

            rows.append({
                "model": name,
                "partition": parts[tid]["partition"],
                "noise_family": parts[tid]["noise_family"],
                "trajectory_id": tid,
                "basis": basis,
                "records": len(y),
                "errors": errors,
                "error_rate": errors / len(y)
            })

out = ROOT / "results/supervised_trajectory_results.csv"

with open(out, "w") as f:
    writer = csv.DictWriter(f, fieldnames=list(rows[0]))
    writer.writeheader()
    writer.writerows(rows)

summary = defaultdict(lambda: [0, 0, 0])

for r in rows:
    key = (r["model"], r["partition"], r["basis"])
    summary[key][0] += r["records"]
    summary[key][1] += r["errors"]
    summary[key][2] += 1

final = []

for (model, partition, basis), (n, e, k) in sorted(summary.items()):

    assert n == {"test": 49152, "heldout": 16384}[partition]

    final.append({
        "model": model,
        "partition": partition,
        "basis": basis,
        "trajectories": k,
        "records": n,
        "errors": e,
        "logical_class_error_rate": e / n
    })

    print(model, partition, basis,
          f"Error={100*e/n:.4f}%")

out2 = ROOT / "results/supervised_final_comparison.csv"

with open(out2, "w") as f:
    writer = csv.DictWriter(f, fieldnames=list(final[0]))
    writer.writeheader()
    writer.writerows(final)

assert len(rows) == 192
assert len(final) == 24

print("\nModel integrity: PASS")
print("Dataset integrity: PASS")
print("Test trajectories: 12")
print("Held-out trajectories: 4")
print("Trajectory result rows:", len(rows))
print("Summary rows:", len(final))
print("FINAL SUPERVISED EVALUATION: PASS")
