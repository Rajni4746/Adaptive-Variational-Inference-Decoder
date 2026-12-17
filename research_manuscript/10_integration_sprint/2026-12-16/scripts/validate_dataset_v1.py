import csv
import json
import hashlib
import subprocess
import numpy as np

from pathlib import Path
from collections import Counter, deque
from itertools import zip_longest

from simulation.reference.noise_model.logical_class_distribution import (
    LogicalClassDistributionEngine
)

ROOT = Path(__file__).resolve().parents[1]
DATA = ROOT / "dataset_v1/full"

manifest = json.loads(
    (DATA / "dataset_manifest.json").read_text()
)

def sha256(path):
    h = hashlib.sha256()
    with path.open("rb") as f:
        for block in iter(lambda: f.read(1048576), b""):
            h.update(block)
    return h.hexdigest()

# 1. Artifact integrity

for name, expected in manifest["files"].items():
    assert sha256(DATA / name) == expected, name
    print(name, "SHA-256: PASS")

assert sha256(
    ROOT / "scripts/generate_dataset_v1.py"
) == manifest["generator_script_sha256"]

print("Generator hash: PASS")

head = subprocess.check_output(
    ["git", "rev-parse", "HEAD"],
    text=True
).strip()

assert head == manifest["git_commit"]
print("Git HEAD alignment: PASS")

assert manifest["mode"] == "full"
assert manifest["records"] == 344064
assert manifest["trajectories"] == 84
assert manifest["rounds_per_trajectory"] == 4096
assert manifest["history_length"] == 8

print("Manifest configuration: PASS")

# 2. Partition integrity

with (DATA / "trajectory_partitions.csv").open() as f:
    parts = list(csv.DictReader(f))

assert len(parts) == 84

partmap = {
    r["trajectory_id"]: r for r in parts
}

assert len(partmap) == 84
assert len({int(r["seed"]) for r in parts}) == 84

assert Counter(r["partition"] for r in parts) == {
    "train": 56,
    "validation": 12,
    "test": 12,
    "heldout": 4
}

families = {
    "stationary", "hot_pair",
    "abrupt_switch", "gradual_drift"
}

for r in parts:
    assert int(r["rounds"]) == 4096

    if r["partition"] == "heldout":
        assert r["noise_family"] == "heldout_pair_12_67"
    else:
        assert r["noise_family"] in families

print("Partition and seed isolation: PASS")

# 3. Mathematical lookup tables

engines = {
    "x": LogicalClassDistributionEngine("Z"),
    "z": LogicalClassDistributionEngine("X")
}

lookup = {}

for basis, engine in engines.items():
    lookup[basis] = {}

    for mask in range(512):
        bits = np.array(
            [(mask >> q) & 1 for q in range(9)],
            dtype=np.uint8
        )

        syndrome = sum(
            int(b) << i
            for i, b in enumerate((engine.H @ bits) % 2)
        )

        logical = int(
            np.dot(engine.logical_vec, bits) % 2
        )

        lookup[basis][mask] = (syndrome, logical)

classes = json.loads(
    (DATA / "correction_classes.json").read_text()
)

for basis in ["x", "z"]:
    seen = set()

    assert len(classes[basis.upper()]) == 32

    for key, group in classes[basis.upper()].items():
        expected = tuple(map(int, key.split(":")))
        patterns = group["equivalent_patterns"]
        rep = group["representative"]

        assert len(patterns) == 16

        assert rep == min(
            patterns,
            key=lambda m: (m.bit_count(), m)
        )

        for mask in patterns:
            assert mask not in seen
            seen.add(mask)
            assert lookup[basis][mask] == expected

    assert seen == set(range(512))

print("Correction class validation: PASS")

# 4. Streaming record validation

counts = Counter()
seen_ids = set()
histories = {}
total = 0

with (
    (DATA / "observations.csv").open() as fo,
    (DATA / "truth_labels.csv").open() as ft,
    (DATA / "reference_corrections.csv").open() as fc
):
    obs = csv.DictReader(fo)
    truth = csv.DictReader(ft)
    corr = csv.DictReader(fc)

    allowed = {
        "record_id", "trajectory_id", "round_idx",
        "timestamp_ns", "code_distance",
        "s_x", "s_z", "valid_x", "valid_z",
        "dropout_x", "dropout_z",
        "calibration_flag", "history_x", "history_z"
    }

    assert set(obs.fieldnames) == allowed

    forbidden = (
        set(truth.fieldnames) | set(corr.fieldnames)
    ) - {"record_id"}

    assert allowed.isdisjoint(forbidden)

    print("Observation schema isolation: PASS")

    for o, t, c in zip_longest(obs, truth, corr):
        assert o is not None
        assert t is not None
        assert c is not None

        rid = o["record_id"]
        tid = o["trajectory_id"]

        assert rid == t["record_id"] == c["record_id"]
        assert rid not in seen_ids
        seen_ids.add(rid)

        assert tid in partmap
        assert int(o["round_idx"]) == counts[tid]

        counts[tid] += 1

        if tid not in histories:
            histories[tid] = {
                "x": deque(maxlen=8),
                "z": deque(maxlen=8)
            }

        assert int(o["code_distance"]) == 3
        assert int(o["calibration_flag"]) == 0

        for b in ["x", "z"]:
            opposite = "z" if b == "x" else "x"

            s = int(o[f"s_{b}"])
            assert 0 <= s <= 15

            histories[tid][b].append(s)

            assert json.loads(
                o[f"history_{b}"]
            ) == list(histories[tid][b])

            assert int(o[f"valid_{b}"]) == 1
            assert int(o[f"dropout_{b}"]) == 0
            assert int(t[f"readout_flip_{b}"]) == 0

            err = int(t[f"err_{b}_mask"])
            correction = int(c[f"correction_{b}_mask"])

            assert 0 <= err < 512
            assert 0 <= correction < 512

            syndrome, logical = lookup[b][err]

            assert syndrome == int(
                t[f"clean_s_{opposite}"]
            ), rid

            assert syndrome == int(
                o[f"s_{opposite}"]
            ), rid

            assert logical == int(
                t[f"logical_{b}"]
            ), rid

            key = f"{syndrome}:{logical}"

            assert correction == classes[b.upper()][key][
                "representative"
            ], rid

            assert lookup[b][err ^ correction] == (0, 0)

        total += 1

        if total % 50000 == 0:
            print("Validated records:", total)

assert total == 344064
assert len(seen_ids) == total
assert set(counts) == set(partmap)
assert all(v == 4096 for v in counts.values())

print("Record counts and unique IDs: PASS")
print("Cross-file alignment: PASS")
print("Trajectory consistency: PASS")
print("Syndrome consistency: PASS")
print("Logical label consistency: PASS")
print("Reference corrections: PASS")
print("Residual error checks: PASS")
print("History and temporal isolation: PASS")
print("Ideal readout configuration: PASS")

print("\nValidated records:", total)
print("Validated trajectories:", len(counts))
print("Validated error channels:", total * 2)

print("\nFULL DATASET V1 VALIDATION: PASS")
