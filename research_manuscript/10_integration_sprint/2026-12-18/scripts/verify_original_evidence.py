import csv
import hashlib
from pathlib import Path
from collections import Counter

OUT = Path(__file__).resolve().parents[1]
SPRINT = OUT.parent

configs = [
    (
        "2026-12-16",
        "dataset_evidence_register.csv",
        "Evidence_ID",
        "Artifact_Path",
        "SHA256",
        "Size_Bytes"
    ),
    (
        "2026-12-17",
        "experiment_evidence_register.csv",
        "evidence_id",
        "relative_path",
        "sha256",
        "size_bytes"
    )
]

def sha256(path):
    h = hashlib.sha256()

    with path.open("rb") as f:
        for chunk in iter(
            lambda: f.read(1024 * 1024), b""
        ):
            h.update(chunk)

    return h.hexdigest()

results = []
summary = []

for day, register, id_col, path_col, hash_col, size_col in configs:

    root = SPRINT / day

    with (root / register).open(newline="") as f:
        rows = list(csv.DictReader(f))

    counts = Counter()

    for row in rows:

        path = root / row[path_col]
        actual_hash = ""
        actual_size = 0

        if not path.is_file():
            status = "MISSING"

        else:
            actual_hash = sha256(path)
            actual_size = path.stat().st_size

            status = (
                "MATCH"
                if actual_hash == row[hash_col]
                and actual_size == int(row[size_col])
                else "MISMATCH"
            )

        counts[status] += 1

        results.append({
            "Task_Date": day,
            "Evidence_ID": row[id_col],
            "Artifact_Path": row[path_col],
            "Expected_SHA256": row[hash_col],
            "Actual_SHA256": actual_hash,
            "Expected_Size": row[size_col],
            "Actual_Size": actual_size,
            "Status": status,
            "Independent_Review": "PENDING"
        })

    summary.append({
        "Task_Date": day,
        "Registered_Artifacts": len(rows),
        "Matched": counts["MATCH"],
        "Missing": counts["MISSING"],
        "Mismatched": counts["MISMATCH"],
        "Status": (
            "PASS"
            if counts["MATCH"] == len(rows)
            else "REVIEW_REQUIRED"
        )
    })

    print("\nTask:", day)
    print("Registered:", len(rows))
    print("Matched:", counts["MATCH"])
    print("Missing:", counts["MISSING"])
    print("Mismatched:", counts["MISMATCH"])

def write_csv(path, rows):
    with path.open("w", newline="") as f:
        writer = csv.DictWriter(
            f, fieldnames=list(rows[0])
        )
        writer.writeheader()
        writer.writerows(rows)

write_csv(
    OUT / "original_evidence_hash_verification.csv",
    results
)

write_csv(
    OUT / "original_evidence_hash_summary.csv",
    summary
)

print("\nTotal registered artifacts:", len(results))
print("Independent scientific review: PENDING")
