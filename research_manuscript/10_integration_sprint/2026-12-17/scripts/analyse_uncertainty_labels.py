import csv
import json
import sys
import hashlib
import numpy as np

from pathlib import Path
from collections import defaultdict
from functools import lru_cache
from itertools import zip_longest

ROOT = Path(__file__).resolve().parents[1]
REPO = ROOT.parents[2]

sys.path.insert(0, str(REPO))

from simulation.reference.noise_model.logical_class_distribution import (
    LogicalClassDistributionEngine
)

DATA = ROOT.parent / "2026-12-16/dataset_v1/full"

expected = {
    "observations.csv":
        "8c11222b1697669de2123c09c2078da5934812528d87a99f605c97b7e7832c93",
    "truth_labels.csv":
        "14e1f9f5cfd59861b7fd0e1f6cb2fd88557c0c1de44d46379fc2c0d6d68d9e70",
    "trajectory_partitions.csv":
        "de80e918de67c51d20cf2bed89cefd2414f66ccfd51605bacbad7219e8855ad1"
}

for name, digest in expected.items():
    assert hashlib.sha256(
        (DATA / name).read_bytes()
    ).hexdigest() == digest

print("Dataset integrity: PASS")

engines = {
    "X": LogicalClassDistributionEngine("Z"),
    "Z": LogicalClassDistributionEngine("X")
}

with open(DATA / "trajectory_partitions.csv") as f:
    partitions = {
        r["trajectory_id"]: r
        for r in csv.DictReader(f)
    }

@lru_cache(maxsize=32768)
def posterior(basis, theta):
    joint = engines[basis].compute_joint_distribution(
        np.asarray(theta, dtype=float)
    )

    assert joint.shape == (16, 2)
    assert np.all(joint >= 0)
    assert np.isclose(joint.sum(), 1.0)

    marginal = joint.sum(axis=1)

    return np.divide(
        joint[:, 1],
        marginal,
        out=np.zeros(16),
        where=marginal > 0
    )

stats = defaultdict(lambda: defaultdict(float))

total = 0
selected = 0

with open(DATA / "observations.csv") as fo, \
     open(DATA / "truth_labels.csv") as ft:

    for o, t in zip_longest(
        csv.DictReader(fo),
        csv.DictReader(ft)
    ):
        assert o is not None and t is not None
        assert o["record_id"] == t["record_id"]

        total += 1

        p = partitions[o["trajectory_id"]]

        # Offline label investigation only.
        # No test or held-out model tuning.
        if p["partition"] not in ("train", "validation"):
            continue

        selected += 1

        for basis, syndrome_field, theta_field, label_field in [
            ("X", "s_z", "true_theta_x_21", "logical_x"),
            ("Z", "s_x", "true_theta_z_21", "logical_z")
        ]:
            theta = tuple(json.loads(t[theta_field]))
            syndrome = int(o[syndrome_field])
            y = int(t[label_field])

            q = float(posterior(basis, theta)[syndrome])

            assert 0 <= q <= 1

            uncertainty = min(q, 1 - q)

            qc = np.clip(q, 1e-12, 1 - 1e-12)

            entropy = -(
                qc * np.log2(qc)
                + (1 - qc) * np.log2(1 - qc)
            )

            key = (
                p["partition"],
                p["noise_family"],
                basis
            )

            a = stats[key]

            a["records"] += 1
            a["posterior_sum"] += q
            a["uncertainty_sum"] += uncertainty
            a["entropy_sum"] += entropy
            a["brier_sum"] += (q - y) ** 2
            a["positive_labels"] += y

            a["ambiguous_10"] += uncertainty >= 0.10
            a["ambiguous_25"] += uncertainty >= 0.25
            a["ambiguous_40"] += uncertainty >= 0.40

            a["oracle_errors"] += int(q >= 0.5) != y

assert total == 344064
assert selected == 278528

rows = []

for (partition, family, basis), a in sorted(stats.items()):

    n = int(a["records"])

    rows.append({
        "partition": partition,
        "noise_family": family,
        "basis": basis,
        "records": n,
        "mean_soft_label": a["posterior_sum"] / n,
        "observed_positive_rate": a["positive_labels"] / n,
        "mean_uncertainty": a["uncertainty_sum"] / n,
        "mean_entropy_bits": a["entropy_sum"] / n,
        "oracle_brier_score": a["brier_sum"] / n,
        "ambiguity_rate_ge_010": a["ambiguous_10"] / n,
        "ambiguity_rate_ge_025": a["ambiguous_25"] / n,
        "ambiguity_rate_ge_040": a["ambiguous_40"] / n,
        "empirical_oracle_error_rate": a["oracle_errors"] / n
    })

assert len(rows) == 16

out = ROOT / "results/uncertainty_label_analysis.csv"

with out.open("w") as f:
    writer = csv.DictWriter(
        f, fieldnames=list(rows[0])
    )
    writer.writeheader()
    writer.writerows(rows)

manifest = {
    "method": "exact_logical_class_posterior",
    "partitions": ["train", "validation"],
    "records": selected,
    "basis_evaluations": selected * 2,
    "ambiguity_thresholds": [0.10, 0.25, 0.40],
    "uses_privileged_simulation_theta": True,
    "deployable_inference_feature": False,
    "soft_label_training_performed": False,
    "test_heldout_tuning_performed": False,
    "independent_verification": "PENDING"
}

(ROOT / "provenance/uncertainty_label_manifest.json").write_text(
    json.dumps(manifest, indent=2) + "\n"
)

print("Selected records:", selected)
print("Basis evaluations:", selected * 2)
print("Scenario summary rows:", len(rows))
print("Oracle cache:", posterior.cache_info())

for r in rows:
    print(
        r["partition"],
        r["noise_family"],
        r["basis"],
        "uncertainty=",
        round(r["mean_uncertainty"], 6),
        "ambiguity=",
        round(r["ambiguity_rate_ge_010"], 6)
    )

print("UNCERTAINTY LABEL ANALYSIS: PASS")
