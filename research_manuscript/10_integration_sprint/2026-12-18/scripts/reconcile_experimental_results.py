import csv
import math
from pathlib import Path
from collections import defaultdict

OUT = Path(__file__).resolve().parents[1]
SPRINT = OUT.parent
D17 = SPRINT / "2026-12-17"
RESULTS = D17 / "results"

def read_csv(path):
    with path.open(newline="") as f:
        return list(csv.DictReader(f))

checks = []

def check(name, condition, detail=""):
    status = "PASS" if condition else "FAIL"
    checks.append({
        "Check": name,
        "Status": status,
        "Details": detail
    })
    print(f"{name}: {status}")

def close(a, b):
    return math.isclose(
        float(a), float(b),
        rel_tol=1e-9,
        abs_tol=1e-10
    )

runs = read_csv(
    RESULTS / "integrated_full/run_summary.csv"
)

aggregate = read_csv(
    RESULTS / "decoder_comparison.csv"
)

supervised = read_csv(
    RESULTS / "supervised_final_comparison.csv"
)

paired = read_csv(
    RESULTS / "integrated_paired_comparison.csv"
)

# 1. Experimental execution checks

check("Integrated run count", len(runs) == 64)

check(
    "Total decoded rounds",
    sum(int(r["rounds"]) for r in runs) == 262144
)

check(
    "All execution statuses",
    all(r["status"] == "PASS" for r in runs)
)

keys = [
    (r["trajectory_id"], r["arm"])
    for r in runs
]

check(
    "Unique trajectory-arm combinations",
    len(keys) == len(set(keys))
)

check(
    "Rounds per experiment",
    all(int(r["rounds"]) == 4096 for r in runs)
)

# 2. Individual LER verification

check(
    "Valid runtime failure counts",
    all(
        0 <= int(r["z_failures"]) <= int(r["rounds"])
        for r in runs
    )
)

check(
    "Individual runtime LER arithmetic",
    all(
        close(
            int(r["z_failures"]) / int(r["rounds"]),
            r["z_ler"]
        )
        for r in runs
    )
)

# 3. Identical stimulus verification

trajectories = defaultdict(list)

for r in runs:
    trajectories[r["trajectory_id"]].append(r)

check(
    "Unique trajectory count",
    len(trajectories) == 16
)

expected_arms = {
    "static", "estimator", "r2d2", "calibrated"
}

for trajectory, rows in trajectories.items():

    check(
        f"{trajectory}: decoder coverage",
        len(rows) == 4
        and {r["arm"] for r in rows} == expected_arms
    )

    check(
        f"{trajectory}: stimulus identity",
        len({r["stimulus_sha256"] for r in rows}) == 1
        and all(
            len(r["stimulus_sha256"]) == 64
            for r in rows
        )
    )

    check(
        f"{trajectory}: truth identity",
        len({r["truth_sha256"] for r in rows}) == 1
        and all(
            len(r["truth_sha256"]) == 64
            for r in rows
        )
    )

# 4. Aggregate results reconstruction

groups = defaultdict(list)

for r in runs:
    groups[
        (r["partition"], r["arm"])
    ].append(r)

reported = {
    (r["partition"], r["arm"]): r
    for r in aggregate
    if r["noise_family"] == "ALL"
}

check(
    "Aggregate configuration coverage",
    set(groups) == set(reported)
    and len(groups) == 8
)

summary = []
rates = {}

for (partition, arm), rows in sorted(groups.items()):

    rounds = sum(int(r["rounds"]) for r in rows)
    failures = sum(int(r["z_failures"]) for r in rows)
    ler = failures / rounds

    rates[(partition, arm)] = ler

    original = reported[(partition, arm)]

    match = (
        rounds == int(original["rounds"])
        and failures == int(original["z_failures"])
        and len(rows) == int(original["trajectories"])
        and close(ler, original["z_ler"])
    )

    check(
        f"Aggregate {partition}/{arm}",
        match
    )

    summary.append({
        "Partition": partition,
        "Decoder": arm,
        "Trajectories": len(rows),
        "Rounds": rounds,
        "Failures": failures,
        "Recomputed_LER_Percent": f"{100*ler:.8f}",
        "Reported_LER_Percent":
            f"{100*float(original['z_ler']):.8f}",
        "Reconciliation": "PASS" if match else "FAIL"
    })

# 5. Relative improvement calculations

for key, ler in rates.items():

    partition, arm = key
    static = rates[(partition, "static")]

    reduction = 100 * (static - ler) / static

    check(
        f"Relative reduction {partition}/{arm}",
        close(
            reduction,
            reported[key]["relative_reduction_vs_static_pct"]
        )
    )

# 6. Supervised classification arithmetic

check(
    "Supervised comparison row count",
    len(supervised) == 24
)

for r in supervised:

    records = int(r["records"])
    errors = int(r["errors"])

    check(
        f"Supervised {r['model']}/{r['partition']}/{r['basis']}",
        0 <= errors <= records
        and close(
            errors / records,
            r["logical_class_error_rate"]
        )
    )

# 7. Paired comparison verification

for r in paired:

    partition = r["partition"]
    arm = r["arm"]
    reference = r["reference"]

    difference = 100 * (
        rates[(partition, arm)]
        - rates[(partition, reference)]
    )

    check(
        f"Paired difference {partition}/{arm}/{reference}",
        close(difference, r["difference_pp"])
    )

    lower = float(r["paired_ci95_lower_pp"])
    upper = float(r["paired_ci95_upper_pp"])

    interpretation = (
        "lower_error" if upper < 0
        else "higher_error" if lower > 0
        else "inconclusive"
    )

    check(
        f"CI interpretation {partition}/{arm}/{reference}",
        lower <= upper
        and interpretation == r["interpretation"]
    )

# 8. Export final reconciliation evidence

def write_csv(path, rows):
    with path.open("w", newline="") as f:
        writer = csv.DictWriter(
            f, fieldnames=list(rows[0])
        )
        writer.writeheader()
        writer.writerows(rows)

write_csv(
    OUT / "experimental_reconciliation_checks.csv",
    checks
)

write_csv(
    OUT / "recomputed_decoder_comparison.csv",
    summary
)

passed = sum(
    r["Status"] == "PASS" for r in checks
)

failed = len(checks) - passed

print("\n===== FINAL RECONCILIATION =====")
print("Total checks:", len(checks))
print("Passed:", passed)
print("Failed:", failed)
print("Numerical reconciliation:",
      "PASS" if failed == 0 else "FAIL")
print("Independent reproduction: NOT PERFORMED")
print("Bootstrap regeneration: NOT PERFORMED")
print("Scientific acceptance: PENDING")

raise SystemExit(0 if failed == 0 else 1)
