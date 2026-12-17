import csv
from pathlib import Path
from collections import defaultdict

import numpy as np

ROOT = Path(__file__).resolve().parents[1]

SEED = 20261217
BOOTSTRAPS = 10000

rng = np.random.default_rng(SEED)

with open(
    ROOT / "results/supervised_trajectory_results.csv"
) as f:
    rows = list(csv.DictReader(f))

groups = defaultdict(dict)

for r in rows:

    key = (
        r["partition"],
        r["basis"],
        r["model"]
    )

    tid = r["trajectory_id"]

    assert tid not in groups[key]

    groups[key][tid] = float(r["error_rate"])

    assert int(r["records"]) == 4096

results = []

for partition in ["test", "heldout"]:

    for basis in ["X", "Z", "joint"]:

        reference = groups[
            (partition, basis, "majority")
        ]

        tids = sorted(reference)

        n = len(tids)

        assert n == {
            "test": 12,
            "heldout": 4
        }[partition]

        # Preserve the regular test scenario composition.
        strata = defaultdict(list)

        family_by_tid = {
            r["trajectory_id"]: r["noise_family"]
            for r in rows
            if r["partition"] == partition
        }

        for i, tid in enumerate(tids):
            strata[family_by_tid[tid]].append(i)

        samples = np.concatenate([
            rng.choice(
                indices,
                size=(BOOTSTRAPS, len(indices)),
                replace=True
            )
            for indices in strata.values()
        ], axis=1)

        base = np.array([
            reference[t] for t in tids
        ])

        for model in [
            "majority",
            "syndrome_lookup",
            "logistic_history",
            "mlp_history"
        ]:

            current = groups[
                (partition, basis, model)
            ]

            assert set(current) == set(reference)

            values = np.array([
                current[t] for t in tids
            ])

            boot = values[samples].mean(axis=1)

            low, high = np.percentile(
                boot, [2.5, 97.5]
            )

            diff = values - base

            paired_boot = diff[samples].mean(axis=1)

            dl, dh = np.percentile(
                paired_boot, [2.5, 97.5]
            )

            results.append({
                "model": model,
                "partition": partition,
                "basis": basis,
                "trajectories": n,
                "error_rate": float(values.mean()),
                "ci95_lower": float(low),
                "ci95_upper": float(high),
                "difference_vs_majority_pp":
                    float(100 * diff.mean()),
                "paired_ci95_lower_pp": float(100 * dl),
                "paired_ci95_upper_pp": float(100 * dh),
                "bootstrap_replicates": BOOTSTRAPS,
                "seed": SEED,
                "method": "stratified_trajectory_bootstrap",
                "interpretation": (
                    "exploratory_small_sample"
                    if n <= 4
                    else "exploratory"
                )
            })

            print(
                model, partition, basis,
                f"Error={100*values.mean():.4f}%",
                f"CI=[{100*low:.4f}, {100*high:.4f}]%",
                f"Delta={100*diff.mean():.4f} pp"
            )

assert len(results) == 24

out = ROOT / "results/confidence_intervals.csv"

with open(out, "w") as f:
    writer = csv.DictWriter(
        f, fieldnames=list(results[0])
    )
    writer.writeheader()
    writer.writerows(results)

print("\nBootstrap replicates:", BOOTSTRAPS)
print("Result rows:", len(results))
print("CONFIDENCE INTERVAL ANALYSIS: PASS")
