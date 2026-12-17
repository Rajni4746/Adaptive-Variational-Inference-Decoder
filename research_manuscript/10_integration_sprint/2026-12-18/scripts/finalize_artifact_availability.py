import csv
from pathlib import Path
from collections import Counter

OUT = Path(__file__).resolve().parents[1]

def read_csv(name):
    with (OUT / name).open(newline="") as f:
        return list(csv.DictReader(f))

original = read_csv(
    "original_evidence_hash_verification.csv"
)

recovered = read_csv(
    "artifact_recovery_register.csv"
)

recovery = {
    (r["Task_Date"], r["Evidence_ID"]): r
    for r in recovered
}

results = []

for row in original:

    key = (row["Task_Date"], row["Evidence_ID"])

    if row["Status"] == "MATCH":

        availability = "COMMITTED_VERIFIED"
        location = "TASK18_WORKTREE"

    elif (
        row["Status"] == "MISSING"
        and key in recovery
        and recovery[key]["Recovery_Status"]
            == "RECOVERABLE_MATCH"
    ):

        availability = "EXTERNAL_VERIFIED"
        location = "ORIGINAL_WORKSPACE"

    else:

        availability = "UNRESOLVED"
        location = "UNVERIFIED"

    results.append({
        "Task_Date": row["Task_Date"],
        "Evidence_ID": row["Evidence_ID"],
        "Artifact_Path": row["Artifact_Path"],
        "Expected_SHA256": row["Expected_SHA256"],
        "Expected_Size": row["Expected_Size"],
        "Availability_Status": availability,
        "Storage_Location": location,
        "Independent_Review": "PENDING"
    })

with (
    OUT / "final_artifact_availability.csv"
).open("w", newline="") as f:

    writer = csv.DictWriter(
        f, fieldnames=list(results[0])
    )

    writer.writeheader()
    writer.writerows(results)

counts = Counter(
    r["Availability_Status"] for r in results
)

print("Total registered artifacts:", len(results))
print("Committed verified:", counts["COMMITTED_VERIFIED"])
print("External verified:", counts["EXTERNAL_VERIFIED"])
print("Unresolved:", counts["UNRESOLVED"])

assert len(results) == 426
assert counts["COMMITTED_VERIFIED"] == 343
assert counts["EXTERNAL_VERIFIED"] == 83
assert counts["UNRESOLVED"] == 0

print("Cross-workspace artifact availability: PASS")
print("Portable package completeness: PARTIAL")
print("Independent reproduction: PENDING")
