import csv
from pathlib import Path
from collections import defaultdict

ROOT = Path(__file__).resolve().parents[1]
RESULTS = ROOT / "results"

with open(RESULTS / "bayes_floor_trajectory.csv") as f:
    oracle = {
        (r["trajectory_id"], r["basis"]): r
        for r in csv.DictReader(f)
    }

assert len(oracle) == 168

with open(RESULTS / "supervised_trajectory_results.csv") as f:
    models = list(csv.DictReader(f))

assert len(models) == 192

rows = []

for r in models:

    if r["basis"] == "joint":
        continue

    key = (r["trajectory_id"], r["basis"])

    b = oracle[key]

    assert r["partition"] == b["partition"]
    assert r["noise_family"] == b["noise_family"]
    assert int(r["records"]) == int(b["records"])

    error = float(r["error_rate"])
    floor = float(b["theoretical_bayes_floor"])
    empirical = float(b["empirical_oracle_error_rate"])

    rows.append({
        "model": r["model"],
        "partition": r["partition"],
        "noise_family": r["noise_family"],
        "trajectory_id": r["trajectory_id"],
        "basis": r["basis"],
        "records": int(r["records"]),
        "model_error_rate": error,
        "theoretical_bayes_floor": floor,
        "empirical_oracle_error_rate": empirical,
        "excess_over_floor_pp": 100 * (error - floor),
        "excess_over_oracle_pp": 100 * (error - empirical),
        "ambiguous_syndrome_mass": float(
            b["ambiguous_syndrome_mass"]
        )
    })

assert len(rows) == 128

out = RESULTS / "bayes_model_trajectory_comparison.csv"

with open(out, "w") as f:
    writer = csv.DictWriter(
        f, fieldnames=list(rows[0])
    )
    writer.writeheader()
    writer.writerows(rows)

groups = defaultdict(list)

for r in rows:
    key = (
        r["model"],
        r["partition"],
        r["noise_family"],
        r["basis"]
    )
    groups[key].append(r)

summary = []

for key, group in sorted(groups.items()):

    model, partition, family, basis = key

    n = sum(r["records"] for r in group)

    def weighted(field):
        return sum(
            r[field] * r["records"]
            for r in group
        ) / n

    row = {
        "model": model,
        "partition": partition,
        "noise_family": family,
        "basis": basis,
        "trajectories": len(group),
        "records": n,
        "model_error_rate": weighted("model_error_rate"),
        "theoretical_bayes_floor": weighted(
            "theoretical_bayes_floor"
        ),
        "empirical_oracle_error_rate": weighted(
            "empirical_oracle_error_rate"
        ),
        "excess_over_floor_pp": weighted(
            "excess_over_floor_pp"
        ),
        "excess_over_oracle_pp": weighted(
            "excess_over_oracle_pp"
        ),
        "ambiguous_syndrome_mass": weighted(
            "ambiguous_syndrome_mass"
        )
    }

    summary.append(row)

    print(
        model, partition, family, basis,
        f"Model={100*row['model_error_rate']:.4f}%",
        f"Floor={100*row['theoretical_bayes_floor']:.4f}%",
        f"Gap={row['excess_over_floor_pp']:.4f} pp"
    )

assert len(summary) == 40

out2 = RESULTS / "bayes_floor_comparison.csv"

with open(out2, "w") as f:
    writer = csv.DictWriter(
        f, fieldnames=list(summary[0])
    )
    writer.writeheader()
    writer.writerows(summary)

print("\nTrajectory comparisons:", len(rows))
print("Scenario comparisons:", len(summary))
print("BAYES MODEL COMPARISON: PASS")
