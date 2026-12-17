import csv
import json
import hashlib
from pathlib import Path
from collections import Counter, deque
from itertools import zip_longest

ROOT = Path(__file__).resolve().parents[1]
DATA = ROOT.parent / "2026-12-16/dataset_v1/full"

FEATURES = [
    "s_x", "s_z",
    "history_x", "history_z",
    "valid_x", "valid_z",
    "dropout_x", "dropout_z",
    "calibration_flag", "code_distance"
]

TARGETS = ["logical_x", "logical_z"]

FORBIDDEN = {
    "err_x_mask", "err_z_mask",
    "clean_s_x", "clean_s_z",
    "logical_x", "logical_z",
    "true_theta_x_21", "true_theta_z_21",
    "correction_x_mask", "correction_z_mask",
    "class_x", "class_z",
    "record_id", "trajectory_id",
    "seed", "noise_family", "partition",
    "round_idx", "timestamp_ns",
    "readout_flip_x", "readout_flip_z"
}

assert not set(FEATURES) & FORBIDDEN

with open(DATA / "dataset_manifest.json") as f:
    manifest = json.load(f)

parts = {}
seeds = set()

with open(DATA / "trajectory_partitions.csv") as f:
    for row in csv.DictReader(f):
        tid = row["trajectory_id"]
        seed = int(row["seed"])
        assert tid not in parts
        assert seed not in seeds
        parts[tid] = row
        seeds.add(seed)

counts = Counter()
trajectory_counts = Counter()
label_counts = Counter()
seen = set()
histories = {}
total = 0

with open(DATA / "observations.csv") as fo, \
     open(DATA / "truth_labels.csv") as ft:

    obs = csv.DictReader(fo)
    truth = csv.DictReader(ft)

    assert set(FEATURES) <= set(obs.fieldnames)
    assert set(TARGETS) <= set(truth.fieldnames)
    assert not set(FEATURES) & set(truth.fieldnames)

    for o, t in zip_longest(obs, truth):
        assert o is not None and t is not None
        assert o["record_id"] == t["record_id"]

        rid = o["record_id"]
        tid = o["trajectory_id"]

        assert rid not in seen
        assert tid in parts
        seen.add(rid)

        partition = parts[tid]["partition"]
        round_idx = int(o["round_idx"])

        assert round_idx == trajectory_counts[tid]

        sx = int(o["s_x"])
        sz = int(o["s_z"])

        assert 0 <= sx <= 15
        assert 0 <= sz <= 15

        assert int(o["code_distance"]) == 3

        for key in [
            "valid_x", "valid_z",
            "dropout_x", "dropout_z",
            "calibration_flag"
        ]:
            assert int(o[key]) in (0, 1)

        if tid not in histories:
            histories[tid] = (
                deque(maxlen=8),
                deque(maxlen=8)
            )

        hx, hz = histories[tid]
        hx.append(sx)
        hz.append(sz)

        assert json.loads(o["history_x"]) == list(hx)
        assert json.loads(o["history_z"]) == list(hz)

        lx = int(t["logical_x"])
        lz = int(t["logical_z"])

        assert lx in (0, 1)
        assert lz in (0, 1)

        counts[partition] += 1
        trajectory_counts[tid] += 1

        label_counts[(partition, "X", lx)] += 1
        label_counts[(partition, "Z", lz)] += 1

        total += 1

assert total == 344064
assert len(trajectory_counts) == 84

for tid, row in parts.items():
    assert trajectory_counts[tid] == int(row["rounds"])

assert dict(counts) == {
    "train": 229376,
    "validation": 49152,
    "test": 49152,
    "heldout": 16384
}

heldout_families = {
    p["noise_family"]
    for p in parts.values()
    if p["partition"] == "heldout"
}

other_families = {
    p["noise_family"]
    for p in parts.values()
    if p["partition"] != "heldout"
}

assert not heldout_families & other_families

report = {
    "status": "PASS",
    "records": total,
    "trajectories": len(trajectory_counts),
    "features": FEATURES,
    "targets": TARGETS,
    "partition_counts": dict(counts),
    "label_counts": [
        {
            "partition": p,
            "basis": b,
            "label": l,
            "count": n
        }
        for (p, b, l), n in sorted(label_counts.items())
    ],
    "dataset_manifest_sha256": hashlib.sha256(
        (DATA / "dataset_manifest.json").read_bytes()
    ).hexdigest(),
    "feature_allowlist": "PASS",
    "record_alignment": "PASS",
    "record_uniqueness": "PASS",
    "trajectory_isolation": "PASS",
    "heldout_family_isolation": "PASS",
    "causal_history": "PASS",
    "target_domain": "PASS",
    "actual_training_leakage": "PENDING"
}

out = ROOT / "validation/training_data_audit.json"
out.write_text(json.dumps(report, indent=2) + "\n")

print("Feature allowlist: PASS")
print("Ground-truth column isolation: PASS")
print("Record alignment: PASS")
print("Record uniqueness: PASS")
print("Trajectory isolation: PASS")
print("Held-out family isolation: PASS")
print("Causal history verification: PASS")
print("Target label domain: PASS")
print("Records:", total)
print("Trajectories:", len(trajectory_counts))
print("Partitions:", dict(counts))

print("\nLabel distribution:")
for key, count in sorted(label_counts.items()):
    print(key, count)

print("\nTRAINING DATA AUDIT: PASS")
print("Report:", out)
