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

REGISTER = (
    RM / "03_figure_ledger/latest_v2_figure_register.csv"
)

with REGISTER.open(newline="") as f:
    rows = list(csv.DictReader(f))

results = []
registered_paths = set()

def sha256(path):
    return hashlib.sha256(path.read_bytes()).hexdigest()

for row in rows:

    relative = row["Repository_Path"]
    registered_paths.add(relative)

    path = ROOT / relative

    actual_hash = ""
    actual_size = 0

    if not path.is_file():
        status = "MISSING"
    else:
        actual_hash = sha256(path)
        actual_size = path.stat().st_size

        status = (
            "MATCH"
            if actual_hash == row["SHA256"]
            and actual_size == int(row["Size_Bytes"])
            else "MISMATCH"
        )

    results.append({
        "Artifact_ID": row["Artifact_ID"],
        "Figure_Name": row["Figure_Name"],
        "Repository_Path": relative,
        "Snapshot_Commit": row["Snapshot_Commit"],
        "Expected_SHA256": row["SHA256"],
        "Actual_SHA256": actual_hash,
        "Actual_Size_Bytes": actual_size,
        "Snapshot_Identity": status,
        "Earlier_PNG_Comparison": row["Local_PNG_Identity"],
        "Scientific_Review": "PENDING",
        "Publication_Approval": "PENDING"
    })

    print(row["Artifact_ID"], status)

# Identify figures absent from the existing register.

unregistered = []

for path in sorted((ROOT / "V2-logs/plots").glob("*.png")):

    relative = str(path.relative_to(ROOT))

    if relative not in registered_paths:

        unregistered.append({
            "Figure_Name": path.name,
            "Repository_Path": relative,
            "SHA256": sha256(path),
            "Size_Bytes": path.stat().st_size,
            "Status": "UNREGISTERED",
            "Scientific_Review": "PENDING"
        })

        print("UNREGISTERED:", path.name)

def write_csv(path, fields, records):
    with path.open("w", newline="") as f:
        writer = csv.DictWriter(f, fieldnames=fields)
        writer.writeheader()
        writer.writerows(records)

write_csv(
    OUT / "final_figure_identity_verification.csv",
    list(results[0]),
    results
)

write_csv(
    OUT / "unregistered_figure_inventory.csv",
    [
        "Figure_Name",
        "Repository_Path",
        "SHA256",
        "Size_Bytes",
        "Status",
        "Scientific_Review"
    ],
    unregistered
)

counts = Counter(
    r["Snapshot_Identity"] for r in results
)

print("\n===== FIGURE VERIFICATION SUMMARY =====")
print("Registered figures:", len(rows))
print("Matching figures:", counts["MATCH"])
print("Mismatched figures:", counts["MISMATCH"])
print("Missing figures:", counts["MISSING"])
print("Unregistered figures:", len(unregistered))
print("Scientific review: PENDING")
print("Publication approval: PENDING")

