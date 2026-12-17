import csv
from pathlib import Path

ROOT = Path("research_manuscript")
SPRINT = ROOT / "10_integration_sprint"
OUT = SPRINT / "2026-12-18"

ledger = ROOT / "02_evidence_ledger/evidence_ledger.csv"

with ledger.open(newline="") as f:
    reader = csv.DictReader(f)
    fields = reader.fieldnames
    existing = list(reader)

C16 = "ba873d93f58e76e81bf89010713d29d01665119b"
C17 = "a292337b240d724dd53d4ff4ad9d68e4a12ac325"

new = []

def add(i, section, claim, source, day, file,
        result, status, limitation):

    path = SPRINT / f"2026-12-{day}" / file

    assert path.is_file(), path

    new.append(dict(zip(fields, [
        f"E{i:03d}",
        section,
        claim,
        source,
        file,
        result,
        "Local verification",
        status,
        C16 if day == 16 else C17 if day == 17 else "PENDING",
        f"DEC{day}_CONSOLIDATION",
        str(path),
        limitation,
        "Independent review and supervisor acceptance"
    ])))

add(54, "Dataset", "Dataset V1 generation",
    "SRC025", 16, "dataset_quality_report.md",
    "344064 records; 84 trajectories",
    "PASS", "Local generation only")

add(55, "Dataset", "Trajectory-disjoint partitions",
    "SRC025", 16, "dataset_split_report.md",
    "Train 56; validation 12; test 12; heldout 4",
    "PASS", "Independent split audit pending")

add(56, "Dataset", "Logical label verification",
    "SRC025", 16, "label_verification_report.md",
    "688128 error channels validated",
    "PASS", "Independent oracle review pending")

add(57, "Dataset", "Dataset provenance",
    "SRC025", 16, "dataset_evidence_register.csv",
    "19 registered artifacts accounted for",
    "PARTIAL", "External dataset distribution pending")

add(58, "ML Results", "Logistic regression evaluation",
    "SRC026", 17, "results/supervised_final_comparison.csv",
    "Test joint error 5.2226%",
    "PASS", "Local evaluation")

add(59, "ML Results", "MLP evaluation",
    "SRC026", 17, "results/supervised_final_comparison.csv",
    "Test joint error 5.2653%",
    "PASS", "No demonstrated advantage over lookup")

add(60, "ML Results", "Held-out generalization",
    "SRC026", 17, "results/supervised_final_comparison.csv",
    "Non-majority models worse than majority on heldout",
    "FAIL", "Limited held-out trajectories")

add(61, "Integrated Results", "Runtime benchmark",
    "SRC027", 17, "results/decoder_comparison.csv",
    "64 experiments; 262144 rounds",
    "PASS", "Simulation-based evaluation")

add(62, "Integrated Results", "R2D2 test performance",
    "SRC027", 17, "results/decoder_comparison.csv",
    "Z LER 3.8778%; static 5.6010%",
    "PASS", "Evaluated protocol only")

add(63, "Integrated Results", "R2D2 heldout performance",
    "SRC027", 17, "results/decoder_comparison.csv",
    "Z LER 6.4392%; static 14.6667%",
    "PASS", "Four held-out trajectories")

add(64, "Statistics", "R2D2 versus estimator on heldout",
    "SRC027", 17, "results/integrated_paired_comparison.csv",
    "Difference -0.2808 percentage points; CI crosses zero",
    "INCONCLUSIVE", "Exploratory bootstrap comparison")

add(65, "Calibration", "Integrated calibration regression",
    "SRC027", 17, "results/decoder_comparison.csv",
    "Calibrated R2D2 worse than uncalibrated R2D2",
    "FAIL", "Protocol-specific adverse result")

add(66, "Mathematical Framework", "Bayes reference",
    "SRC028", 17, "results/bayes_floor_comparison.csv",
    "Privileged simulation Bayes reference evaluated",
    "PASS", "Not deployable inference")

add(67, "Reproducibility", "Weekly artifact integrity",
    "SRC029", 18, "weekly_artifact_summary.csv",
    "597 of 597 artifacts verified",
    "PASS", "Identity verification only")

add(68, "Reproducibility", "Numerical reconciliation",
    "SRC030", 18, "experimental_reconciliation_checks.csv",
    "118 of 118 checks passed",
    "PASS", "Not independent reproduction")

add(69, "Figures", "Final V2 figure identity",
    "SRC031", 18, "final_figure_handover_register.csv",
    "25 of 25 figures match RC snapshot",
    "PASS", "Scientific approval pending")

ids = {r["Evidence_ID"] for r in existing}

assert len(existing) == 53
assert not ids.intersection(r["Evidence_ID"] for r in new)

combined = existing + new

for path in [ledger, OUT / "final_evidence_register.csv"]:
    with path.open("w", newline="") as f:
        writer = csv.DictWriter(f, fieldnames=fields)
        writer.writeheader()
        writer.writerows(combined)

print("Previous evidence entries:", len(existing))
print("New evidence entries:", len(new))
print("Total evidence entries:", len(combined))
print("Evidence consolidation: PASS")
print("Scientific acceptance: PENDING")
