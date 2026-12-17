import csv
import hashlib
import subprocess
from pathlib import Path
from collections import Counter

OUT = Path(__file__).resolve().parents[1]

ROOT = Path(subprocess.check_output(
    ["git", "rev-parse", "--show-toplevel"],
    text=True
).strip())

RC = subprocess.check_output(
    ["git", "rev-parse", "dbe08b9"],
    text=True
).strip()

with (OUT / "final_rc_figure_register.csv").open() as f:
    rows = list(csv.DictReader(f))

results = []

for r in rows:

    results.append({
        "Figure_ID": r["Artifact_ID"],
        "Figure_Name": r["Figure_Name"],
        "Repository_Path": r["Repository_Path"],
        "Historical_Commit": r["Snapshot_Commit"],
        "Historical_SHA256": r["Expected_SHA256"],
        "Current_SHA256": r["Actual_SHA256"],
        "Historical_Comparison": r["Snapshot_Identity"],
        "RC_Commit": RC,
        "RC_SHA256": r["RC_SHA256"],
        "RC_Identity": r["RC_Identity"],
        "Scientific_Review": "PENDING",
        "Publication_Approval": "PENDING"
    })

path = "V2-logs/plots/fig_sachin_t4_truth_scoring.png"

actual = hashlib.sha256(
    (ROOT / path).read_bytes()
).hexdigest()

rc_data = subprocess.check_output(
    ["git", "show", f"{RC}:{path}"]
)

rc_hash = hashlib.sha256(rc_data).hexdigest()

results.append({
    "Figure_ID": "V2F025",
    "Figure_Name": "T4 truth scoring",
    "Repository_Path": path,
    "Historical_Commit": "NA",
    "Historical_SHA256": "NA",
    "Current_SHA256": actual,
    "Historical_Comparison": "NOT_REGISTERED",
    "RC_Commit": RC,
    "RC_SHA256": rc_hash,
    "RC_Identity": (
        "MATCH" if actual == rc_hash else "MISMATCH"
    ),
    "Scientific_Review": "PENDING",
    "Publication_Approval": "PENDING"
})

ids = [r["Figure_ID"] for r in results]

assert len(results) == 25
assert len(ids) == len(set(ids))

with (OUT / "final_figure_handover_register.csv").open(
    "w", newline=""
) as f:

    writer = csv.DictWriter(
        f, fieldnames=list(results[0])
    )
    writer.writeheader()
    writer.writerows(results)

print("Total registered figures:", len(results))
print("Unique figure IDs: PASS")
print("RC identity:", dict(Counter(
    r["RC_Identity"] for r in results
)))
print("Scientific review: PENDING")
print("Publication approval: PENDING")
