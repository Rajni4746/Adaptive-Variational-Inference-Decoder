import csv
import re
from pathlib import Path
from collections import Counter

ROOT = Path("research_manuscript")
OUT = ROOT / "10_integration_sprint/2026-12-18"

def load(path):
    with path.open(newline="") as f:
        return list(csv.DictReader(f))

def validate(rows, key, expected):
    ids = [r[key] for r in rows]
    assert len(ids) == expected, (key, len(ids))
    assert len(ids) == len(set(ids)), key
    assert all(
        None not in r and None not in r.values()
        for r in rows
    )
    print(key, len(ids), "PASS")
    return set(ids)

def refs(value):
    return [
        x.strip() for x in value.split(";")
        if x.strip() not in {"", "NA", "N/A", "PENDING"}
    ]

sources = set(re.findall(
    r"\bSRC\d{3}\b",
    (ROOT / "01_source_documents/source_register.md").read_text()
))

assert len(sources) == 31
print("Source IDs: 31 PASS")

evidence = load(ROOT / "02_evidence_ledger/evidence_ledger.csv")
issues = load(ROOT / "05_issue_tracker/consolidated_issue_tracker.csv")
decisions = load(ROOT / "08_escalation_notes/decision_register.csv")
sections = load(ROOT / "06_manuscript/section_source_map.csv")
figures = load(OUT / "final_figure_handover_register.csv")
gates = load(OUT / "final_verification_matrix.csv")

eids = validate(evidence, "Evidence_ID", 69)
iids = validate(issues, "Issue_ID", 45)

validate(decisions, "Decision_ID", 34)
validate(sections, "Section_ID", 12)
validate(figures, "Figure_ID", 25)
validate(gates, "Gate_ID", 25)

for r in evidence:
    for ref in refs(r["Source_ID"]):
        assert ref in sources, r

for r in issues:
    for ref in refs(r["Source_ID"]):
        assert ref in sources, r

    for ref in refs(r["Evidence_ID"]):
        if ref == "ALL":
            assert r["Issue_ID"] in {"I009", "I014"}
        else:
            assert ref in eids, r

for r in decisions:
    for ref in refs(r["Related_Issue_ID"]):
        assert ref in iids, r

for r in sections:
    for ref in refs(r["Source_ID"]):
        assert ref in sources, r

    for ref in refs(r["Evidence_ID"]):
        assert ref == "ALL" or ref in eids, r

assert all(r["RC_Identity"] == "MATCH" for r in figures)

for r in evidence:
    if int(r["Evidence_ID"][1:]) >= 54:
        assert Path(r["Raw_Data_Path"]).is_file(), r

assert evidence == load(OUT / "final_evidence_register.csv")

required = [
    "weekly_consolidated_report.md",
    "supervisor_milestone_summary.md",
    "reproducibility_handover.md",
    "external_archive_manifest.csv",
    "final_artifact_availability.csv",
    "final_figure_handover_register.csv"
]

for name in required:
    path = OUT / name
    assert path.is_file()
    assert path.stat().st_size > 0

print("Evidence-source linkage: PASS")
print("Issue-source linkage: PASS")
print("Issue-evidence linkage: PASS")
print("Decision-issue linkage: PASS")
print("Section-source linkage: PASS")
print("Section-evidence linkage: PASS")
print("New evidence artifact paths: PASS")
print("Final evidence snapshot consistency: PASS")
print("Required documentation availability: PASS")

for r in gates:
    if r["Gate_ID"] == "G003":
        r.update({
            "Result": "Final source evidence issue decision and section links validated",
            "Status": "PASS",
            "Scope": "Structural reference validation",
            "Required_Action": "Preserve links and obtain scientific review"
        })

with (OUT / "final_verification_matrix.csv").open(
    "w", newline=""
) as f:
    writer = csv.DictWriter(f, fieldnames=list(gates[0]))
    writer.writeheader()
    writer.writerows(gates)

print("Final gate distribution:",
      dict(Counter(r["Status"] for r in gates)))

print("Final structural validation: PASS")
print("Independent reproduction: PENDING")
print("Overall release acceptance: PENDING")
