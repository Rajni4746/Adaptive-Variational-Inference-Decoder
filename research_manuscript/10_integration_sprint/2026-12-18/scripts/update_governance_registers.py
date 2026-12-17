import csv
from pathlib import Path

root = Path("research_manuscript")

issue_path = root / "05_issue_tracker/consolidated_issue_tracker.csv"
decision_path = root / "08_escalation_notes/decision_register.csv"

def load(path):
    with path.open(newline="") as f:
        reader = csv.DictReader(f)
        return reader.fieldnames, list(reader)

def save(path, fields, rows):
    with path.open("w", newline="") as f:
        writer = csv.DictWriter(f, fieldnames=fields)
        writer.writeheader()
        writer.writerows(rows)

ifields, issues = load(issue_path)
dfields, decisions = load(decision_path)

assert len(issues) == 37
assert len(decisions) == 26

records = [
    (
        "Dataset",
        "Independent dataset validation",
        "SRC025", "E054;E055;E056;E057",
        "High", "Independent dataset acceptance pending",
        "Verify labels and trajectory partitions",
        "Dhaya", "PARTIAL", "YES"
    ),
    (
        "ML",
        "Held-out generalization",
        "SRC026", "E058;E059;E060",
        "High", "Non-majority models underperform majority",
        "Investigate distribution shift",
        "ML Team", "OPEN", "YES"
    ),
    (
        "Calibration",
        "Integrated calibration regression",
        "SRC027", "E065",
        "High", "Calibration benefit not established",
        "Reconcile Task15 and Task17 protocols",
        "Dhaya;Tirtha", "OPEN", "YES"
    ),
    (
        "Statistics",
        "Held-out controller comparison",
        "SRC027", "E064",
        "Medium", "R2D2 advantage remains inconclusive",
        "Review confidence intervals and expand evaluation",
        "Sachin", "OPEN", "YES"
    ),
    (
        "ML",
        "Uncertainty-aware training",
        "SRC028", "E066",
        "Medium", "Soft-label training not performed",
        "Evaluate uncertainty-aware training separately",
        "ML Team", "OPEN", "NO"
    ),
    (
        "Reproducibility",
        "Final independent reproduction",
        "SRC029;SRC030", "E067;E068",
        "High", "Independent reproduction pending",
        "Perform independent end-to-end reproduction",
        "Sachin", "OPEN", "YES"
    ),
    (
        "Figures",
        "Scientific figure approval",
        "SRC031", "E069",
        "Medium", "25 RC figures verified; review pending",
        "Approve scientific interpretation and figure versions",
        "Documentation Team", "PARTIAL", "YES"
    ),
    (
        "Governance",
        "Final handover approval",
        "SRC029;SRC030;SRC031", "E067;E068;E069",
        "High", "Release and archive distribution pending",
        "Approve storage distribution and release gates",
        "Project Lead", "OPEN", "YES"
    )
]

for n, record in enumerate(records):
    category, title, source, evidence, priority, impact, action, owner, status, gate = record

    iid = f"I{38+n:03d}"
    did = f"D{27+n:03d}"

    issues.append(dict(zip(ifields, [
        iid, category, title, impact,
        source, evidence, priority, impact,
        action, owner, status, gate
    ])))

    decisions.append(dict(zip(dfields, [
        did, iid, action, owner, "PENDING", ""
    ])))

assert len(issues) == 45
assert len(decisions) == 34

iids = {r["Issue_ID"] for r in issues}
dids = {r["Decision_ID"] for r in decisions}

assert len(iids) == 45
assert len(dids) == 34

for r in decisions:
    for ref in r["Related_Issue_ID"].split(";"):
        assert ref.strip() in iids, r

save(issue_path, ifields, issues)
save(decision_path, dfields, decisions)

print("Total issues:", len(issues))
print("Total decisions:", len(decisions))
print("Unique issue IDs: PASS")
print("Unique decision IDs: PASS")
print("Decision-issue linkage: PASS")
print("Governance consolidation: PASS")
print("Reviewer approval: PENDING")
