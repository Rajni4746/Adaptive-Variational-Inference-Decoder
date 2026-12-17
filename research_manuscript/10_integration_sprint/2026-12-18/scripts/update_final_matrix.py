import csv
from pathlib import Path
from collections import Counter

root = Path(
    "research_manuscript/10_integration_sprint/2026-12-18"
)

p = root / "final_verification_matrix.csv"

with p.open(newline="") as f:
    reader = csv.DictReader(f)
    fields = reader.fieldnames
    rows = list(reader)

updates = {
    "G003": (
        "Global ALL references confirmed for I009 and I014",
        "PARTIAL",
        "Global reference semantics",
        "Complete final cross-register validation"
    ),
    "G005": (
        "24 of 24 registered figures match RC; four historical versions traced",
        "PASS",
        "Artifact identity",
        "Scientific figure review pending"
    ),
    "G006": (
        "25 of 25 V2 figures registered and RC verified",
        "PASS",
        "V2 figure inventory",
        "Publication approval pending"
    ),
    "G019": (
        "31 sources; 69 evidence entries; 45 issues; 34 decisions",
        "PASS",
        "Documentation consolidation",
        "Scientific acceptance pending"
    ),
    "G020": (
        "Six new manuscript subsections integrated",
        "PASS",
        "Manuscript documentation",
        "Scientific review pending"
    )
}

for r in rows:
    if r["Gate_ID"] in updates:
        result, status, scope, action = updates[r["Gate_ID"]]
        r.update({
            "Result": result,
            "Status": status,
            "Scope": scope,
            "Required_Action": action
        })

extra = [
    ["G022", "Original evidence availability",
     "426 of 426 accounted for across both workspaces",
     "PASS", "Local artifact verification",
     "Preserve original hashes"],

    ["G023", "External artifact archive",
     "83 archive members verified; 9.31 MiB",
     "PASS", "Archive integrity",
     "Preserve archive and manifest"],

    ["G024", "Portable package distribution",
     "Verified archive exists outside repository",
     "PARTIAL", "Handover availability",
     "Obtain approved durable storage and distribution"],

    ["G025", "Scientific figure approval",
     "Artifact identity established; interpretation pending",
     "PENDING", "Scientific review",
     "Obtain reviewer approval"]
]

assert len(rows) == 21

rows.extend(dict(zip(fields, r)) for r in extra)

assert len(rows) == 25
assert len({r["Gate_ID"] for r in rows}) == 25

with p.open("w", newline="") as f:
    writer = csv.DictWriter(f, fieldnames=fields)
    writer.writeheader()
    writer.writerows(rows)

print("Final verification gates:", len(rows))
print("Status distribution:")
print(dict(Counter(r["Status"] for r in rows)))
print("Overall release acceptance: PENDING")
