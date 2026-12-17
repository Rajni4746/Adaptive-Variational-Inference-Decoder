import csv
import json
import sys
import hashlib
from pathlib import Path
from collections import defaultdict
from itertools import zip_longest
from functools import lru_cache

import numpy as np

ROOT = Path(__file__).resolve().parents[1]
REPO = ROOT.parents[2]

sys.path.insert(0, str(REPO))

from simulation.reference.noise_model.logical_class_distribution import (
    LogicalClassDistributionEngine
)

DATA = ROOT.parent / "2026-12-16/dataset_v1/full"

manifest = json.loads(
    (DATA / "dataset_manifest.json").read_text()
)

assert manifest["readout_flip_prob"] == 0
assert manifest["dropout_prob"] == 0
assert manifest["code_distance"] == 3

for name, expected in manifest["files"].items():
    actual = hashlib.sha256(
        (DATA / name).read_bytes()
    ).hexdigest()

    assert actual == expected, name

print("Dataset integrity: PASS", flush=True)

engines = {
    "X": LogicalClassDistributionEngine("Z"),
    "Z": LogicalClassDistributionEngine("X")
}

with open(DATA / "trajectory_partitions.csv") as f:
    parts = {
        r["trajectory_id"]: r
        for r in csv.DictReader(f)
    }

@lru_cache(maxsize=32768)
def oracle(basis, theta):

    joint = engines[basis].compute_joint_distribution(
        np.asarray(theta, dtype=np.float64)
    )

    assert joint.shape == (16, 2)
    assert np.all(joint >= 0)
    assert np.isclose(joint.sum(), 1.0)

    floor = float(joint.min(axis=1).sum())

    decisions = joint.argmax(axis=1)

    marginal = joint.sum(axis=1)

    posterior = np.divide(
        joint,
        marginal[:, None],
        out=np.zeros_like(joint),
        where=marginal[:, None] > 0
    )

    # Probability mass of syndromes with
    # both logical posteriors >= 0.1.
    ambiguity_mass = float(
        marginal[
            posterior.min(axis=1) >= 0.1
        ].sum()
    )

    return floor, decisions, posterior, ambiguity_mass

stats = defaultdict(
    lambda: {
        "records": 0,
        "floor_sum": 0.0,
        "oracle_errors": 0,
        "ambiguity_sum": 0.0,
        "conditional_error_sum": 0.0
    }
)

total = 0

with open(DATA / "observations.csv") as fo, \
     open(DATA / "truth_labels.csv") as ft:

    for o, t in zip_longest(
        csv.DictReader(fo),
        csv.DictReader(ft)
    ):

        assert o is not None and t is not None
        assert o["record_id"] == t["record_id"]

        tid = o["trajectory_id"]

        assert int(o["s_x"]) == int(t["clean_s_x"])
        assert int(o["s_z"]) == int(t["clean_s_z"])

        inputs = {
            "X": (
                "true_theta_x_21",
                "s_z",
                "logical_x"
            ),
            "Z": (
                "true_theta_z_21",
                "s_x",
                "logical_z"
            )
        }

        for basis, keys in inputs.items():

            theta_key, syndrome_key, label_key = keys

            theta = tuple(json.loads(t[theta_key]))

            assert len(theta) == 21

            syndrome = int(o[syndrome_key])
            label = int(t[label_key])

            floor, decisions, posterior, ambiguity = oracle(
                basis, theta
            )

            prediction = int(decisions[syndrome])

            r = stats[(tid, basis)]

            r["records"] += 1
            r["floor_sum"] += floor
            r["oracle_errors"] += int(prediction != label)
            r["ambiguity_sum"] += ambiguity

            r["conditional_error_sum"] += float(
                posterior[syndrome].min()
            )

        total += 1

        if total % 50000 == 0:
            print("Processed:", total, flush=True)

assert total == 344064
assert len(stats) == 168

rows = []

for (tid, basis), r in sorted(stats.items()):

    n = r["records"]

    assert n == 4096

    rows.append({
        "trajectory_id": tid,
        "partition": parts[tid]["partition"],
        "noise_family": parts[tid]["noise_family"],
        "basis": basis,
        "records": n,
        "theoretical_bayes_floor": r["floor_sum"] / n,
        "empirical_oracle_errors": r["oracle_errors"],
        "empirical_oracle_error_rate": r["oracle_errors"] / n,
        "conditional_bayes_risk": r["conditional_error_sum"] / n,
        "ambiguous_syndrome_mass": r["ambiguity_sum"] / n
    })

out = ROOT / "results/bayes_floor_trajectory.csv"

with open(out, "w") as f:
    writer = csv.DictWriter(
        f, fieldnames=list(rows[0])
    )
    writer.writeheader()
    writer.writerows(rows)

summary = defaultdict(
    lambda: np.zeros(5, dtype=np.float64)
)

for r in rows:

    key = (
        r["partition"],
        r["noise_family"],
        r["basis"]
    )

    n = r["records"]

    summary[key] += [
        n,
        n * r["theoretical_bayes_floor"],
        r["empirical_oracle_errors"],
        n * r["conditional_bayes_risk"],
        n * r["ambiguous_syndrome_mass"]
    ]

final = []

for (partition, family, basis), values in sorted(summary.items()):

    n, floor, errors, conditional, ambiguity = values

    final.append({
        "partition": partition,
        "noise_family": family,
        "basis": basis,
        "records": int(n),
        "theoretical_bayes_floor": floor / n,
        "empirical_oracle_error_rate": errors / n,
        "conditional_bayes_risk": conditional / n,
        "ambiguous_syndrome_mass": ambiguity / n
    })

    print(
        partition, family, basis,
        f"Floor={100*floor/n:.4f}%",
        f"Oracle error={100*errors/n:.4f}%"
    )

out2 = ROOT / "results/bayes_floor_by_scenario.csv"

with open(out2, "w") as f:
    writer = csv.DictWriter(
        f, fieldnames=list(final[0])
    )
    writer.writeheader()
    writer.writerows(final)

assert len(final) == 26

print("\nOracle cache:", oracle.cache_info())
print("Records:", total)
print("Basis evaluations:", total * 2)
print("Trajectory result rows:", len(rows))
print("Scenario result rows:", len(final))
print("BAYES FLOOR EVALUATION: PASS")
