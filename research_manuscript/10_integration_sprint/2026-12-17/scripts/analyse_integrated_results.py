import csv
import json
import numpy as np

from pathlib import Path
from collections import defaultdict

ROOT = Path(__file__).resolve().parents[1]
OUT = ROOT / "results"

SOURCE = OUT / "integrated_full/run_summary.csv"

SEED = 20261217
REPLICATES = 10000

rng = np.random.default_rng(SEED)

with SOURCE.open() as f:
    rows = list(csv.DictReader(f))

assert len(rows) == 64
assert all(r["status"] == "PASS" for r in rows)
assert sum(int(r["rounds"]) for r in rows) == 262144

arms = [
    "static",
    "estimator",
    "r2d2",
    "calibrated"
]

data = defaultdict(dict)

for r in rows:
    key = (r["partition"], r["trajectory_id"])

    assert r["arm"] not in data[key]
    data[key][r["arm"]] = r

assert len(data) == 16

for key, group in data.items():
    assert set(group) == set(arms)

    for field in [
        "rounds",
        "stimulus_sha256",
        "truth_sha256",
        "static_b0_failures",
        "noise_family",
        "seed"
    ]:
        assert len({
            r[field] for r in group.values()
        }) == 1

    assert int(group["static"]["rounds"]) == 4096

print("Matched trajectory verification: PASS")

def save_csv(name, records):
    path = OUT / name
    with path.open("w") as f:
        writer = csv.DictWriter(
            f, fieldnames=list(records[0])
        )
        writer.writeheader()
        writer.writerows(records)
    print("Saved:", path.name, len(records), "rows")

# Aggregate performance by partition and scenario.

groups = defaultdict(list)

for r in rows:
    groups[
        (r["partition"], "ALL", r["arm"])
    ].append(r)

    groups[
        (r["partition"], r["noise_family"], r["arm"])
    ].append(r)

comparison = []

for (partition, family, arm), records in sorted(groups.items()):

    n = sum(int(r["rounds"]) for r in records)
    e = sum(int(r["z_failures"]) for r in records)

    baseline = sum(
        int(data[(partition, r["trajectory_id"])]
            ["static"]["z_failures"])
        for r in records
    )

    comparison.append({
        "partition": partition,
        "noise_family": family,
        "arm": arm,
        "trajectories": len(records),
        "rounds": n,
        "z_failures": e,
        "z_ler": e / n,
        "static_failures": baseline,
        "relative_reduction_vs_static_pct":
            100 * (baseline - e) / baseline
            if baseline else "",
        "total_fallback_events": sum(
            int(r["fallback_events"]) for r in records
        ),
        "total_weight_bank_commits": sum(
            int(r["weight_bank_commits"]) for r in records
        ),
        "mean_estimator_us": float(np.mean([
            float(r["mean_estimator_us"]) for r in records
        ])),
        "mean_bp_core_cycles": float(np.mean([
            float(r["bp_core_cycles_mean"]) for r in records
        ])),
        "mean_axis_cycles": float(np.mean([
            float(r["axis_total_cycles_mean"]) for r in records
        ]))
    })

save_csv("decoder_comparison.csv", comparison)

# Paired stratified trajectory bootstrap.

intervals = []
paired = []

contrasts = [
    ("estimator", "static"),
    ("r2d2", "static"),
    ("calibrated", "static"),
    ("r2d2", "estimator"),
    ("calibrated", "r2d2")
]

for partition in ["test", "heldout"]:

    keys = sorted(
        k for k in data if k[0] == partition
    )

    n = len(keys)

    assert n == (12 if partition == "test" else 4)

    strata = defaultdict(list)

    for i, key in enumerate(keys):
        family = data[key]["static"]["noise_family"]
        strata[family].append(i)

    indices = np.concatenate([
        rng.choice(
            ids,
            size=(REPLICATES, len(ids)),
            replace=True
        )
        for ids in strata.values()
    ], axis=1)

    rates = {}
    boot = {}

    for arm in arms:

        rates[arm] = np.array([
            int(data[key][arm]["z_failures"]) /
            int(data[key][arm]["rounds"])
            for key in keys
        ])

        boot[arm] = rates[arm][indices].mean(axis=1)

        lo, hi = np.percentile(
            boot[arm], [2.5, 97.5]
        )

        intervals.append({
            "partition": partition,
            "arm": arm,
            "trajectories": n,
            "z_ler": float(rates[arm].mean()),
            "ci95_lower": float(lo),
            "ci95_upper": float(hi),
            "bootstrap_replicates": REPLICATES,
            "method": "stratified_trajectory_bootstrap"
        })

    for arm, reference in contrasts:

        delta = 100 * (
            rates[arm] - rates[reference]
        )

        boot_delta = 100 * (
            boot[arm] - boot[reference]
        )

        lo, hi = np.percentile(
            boot_delta, [2.5, 97.5]
        )

        if hi < 0:
            interpretation = "lower_error"
        elif lo > 0:
            interpretation = "higher_error"
        else:
            interpretation = "inconclusive"

        paired.append({
            "partition": partition,
            "arm": arm,
            "reference": reference,
            "trajectories": n,
            "difference_pp": float(delta.mean()),
            "paired_ci95_lower_pp": float(lo),
            "paired_ci95_upper_pp": float(hi),
            "interpretation": interpretation,
            "evidence_status": "exploratory"
        })

        print(
            partition,
            arm, "vs", reference,
            f"delta={delta.mean():.4f} pp",
            f"CI=[{lo:.4f}, {hi:.4f}]",
            interpretation
        )

save_csv("integrated_confidence_intervals.csv", intervals)
save_csv("integrated_paired_comparison.csv", paired)

manifest = {
    "seed": SEED,
    "bootstrap_replicates": REPLICATES,
    "resampling_unit": "trajectory",
    "stratification": "noise_family",
    "primary_metric": "Z logical error rate",
    "paired_comparisons": len(paired),
    "multiple_comparison_adjustment": False,
    "heldout_sample_size": 4,
    "calibration_distribution_matched": False,
    "independent_verification": "PENDING",
    "interpretation": "EXPLORATORY"
}

(OUT / "integrated_statistics_manifest.json").write_text(
    json.dumps(manifest, indent=2) + "\n"
)

print("\nINTEGRATED STATISTICAL ANALYSIS: PASS")
