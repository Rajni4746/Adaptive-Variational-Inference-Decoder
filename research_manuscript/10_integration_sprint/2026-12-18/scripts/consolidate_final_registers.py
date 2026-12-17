import csv
import hashlib
import subprocess
from pathlib import Path
from collections import Counter

ROOT = Path(
    subprocess.check_output(
        ["git", "rev-parse", "--show-toplevel"],
        text=True
    ).strip()
)

RM = ROOT / "research_manuscript"
OUT = RM / "10_integration_sprint/2026-12-18"

def read_csv(path, id_column):
    with path.open(newline="", encoding="utf-8-sig") as f:
        reader = csv.DictReader(f)
        fields = reader.fieldnames
        rows = list(reader)

    assert fields, f"Missing header: {path}"
    assert id_column in fields, f"Missing ID column: {path}"
    assert rows, f"Empty register: {path}"

    assert all(
        None not in row
        and all(v is not None for v in row.values())
        for row in rows
    ), f"Malformed CSV: {path}"

    ids = [r[id_column].strip() for r in rows]

    assert all(ids), f"Empty IDs: {path}"
    assert len(ids) == len(set(ids)), f"Duplicate IDs: {path}"

    return fields, rows

def write_csv(path, fields, rows):
    with path.open("w", newline="", encoding="utf-8") as f:
        writer = csv.DictWriter(f, fieldnames=fields)
        writer.writeheader()
        writer.writerows(rows)

def sha256(path):
    return hashlib.sha256(path.read_bytes()).hexdigest()

registers = [
    ("Evidence", "02_evidence_ledger/evidence_ledger.csv",
     "Evidence_ID"),

    ("Figure", "03_figure_ledger/figure_ledger.csv",
     "Figure_ID"),

    ("V2 Figure", "03_figure_ledger/latest_v2_figure_register.csv",
     "Artifact_ID"),

    ("Issue", "05_issue_tracker/consolidated_issue_tracker.csv",
     "Issue_ID"),

    ("Decision", "08_escalation_notes/decision_register.csv",
     "Decision_ID"),

    ("Reproducibility", "07_reproducibility/run_manifest.csv",
     "Manifest_ID")
]

data = {}
summary = []

for name, relative_path, id_column in registers:
    path = RM / relative_path

    fields, rows = read_csv(path, id_column)
    data[name] = (fields, rows)

    summary.append({
        "Register": name,
        "Source_Path": str(path.relative_to(ROOT)),
        "Records": len(rows),
        "Columns": len(fields),
        "SHA256": sha256(path),
        "Structure_Status": "PASS",
        "Scientific_Review": "NOT_ASSESSED"
    })

    print(f"{name}: {len(rows)} records, structure PASS")

evidence_fields, evidence = data["Evidence"]
figure_fields, figures = data["Figure"]
v2_fields, v2_figures = data["V2 Figure"]
_, issues = data["Issue"]
_, decisions = data["Decision"]
_, runs = data["Reproducibility"]

evidence_ids = {r["Evidence_ID"] for r in evidence}
figure_ids = {r["Figure_ID"] for r in figures}
issue_ids = {r["Issue_ID"] for r in issues}

def split_ids(value):
    return [
        x.strip() for x in value.split(";")
        if x.strip() not in ("", "NA", "N/A", "PENDING")
    ]

link_problems = []

def check_links(rows, row_id, link_column, valid_ids):
    for row in rows:
        for ref in split_ids(row.get(link_column, "")):
            if ref not in valid_ids:
                link_problems.append({
                    "Record_ID": row[row_id],
                    "Link_Column": link_column,
                    "Missing_Reference": ref,
                    "Status": "REVIEW_REQUIRED"
                })

check_links(
    figures, "Figure_ID", "Evidence_ID", evidence_ids
)

check_links(
    issues, "Issue_ID", "Evidence_ID", evidence_ids
)

check_links(
    decisions, "Decision_ID", "Related_Issue_ID", issue_ids
)

check_links(
    runs, "Manifest_ID", "Related_Evidence_ID", evidence_ids
)

check_links(
    v2_figures, "Artifact_ID",
    "Related_Existing_Figure", figure_ids
)

write_csv(
    OUT / "final_evidence_register.csv",
    evidence_fields,
    evidence
)

write_csv(
    OUT / "final_figure_register.csv",
    figure_fields,
    figures
)

write_csv(
    OUT / "final_v2_figure_register.csv",
    v2_fields,
    v2_figures
)

write_csv(
    OUT / "register_validation_summary.csv",
    list(summary[0]),
    summary
)

write_csv(
    OUT / "register_link_discrepancies.csv",
    ["Record_ID", "Link_Column",
     "Missing_Reference", "Status"],
    link_problems
)

print("\nEvidence status distribution:")
print(dict(Counter(
    r["Verification_Status"] for r in evidence
)))

print("\nFigure status distribution:")
print(dict(Counter(r["Status"] for r in figures)))

print("\nIssue status distribution:")
print(dict(Counter(r["Status"] for r in issues)))

print("\nDecision status distribution:")
print(dict(Counter(r["Status"] for r in decisions)))

print("\nCross-register discrepancies:", len(link_problems))

for problem in link_problems:
    print(problem)

print(
    "Cross-register linkage:",
    "PASS" if not link_problems else "REVIEW_REQUIRED"
)

print("Register snapshots: CREATED")
print("Scientific acceptance: NOT_ASSESSED")
print("Supervisor approval: PENDING")
