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

BASELINE = "a292337"
SPRINT = ROOT / "research_manuscript/10_integration_sprint"
OUT = SPRINT / "2026-12-18"

EXPECTED = {
    "14": 8,
    "15": 233,
    "16": 25,
    "17": 331
}

def sha256_file(path):
    h = hashlib.sha256()
    with path.open("rb") as f:
        for block in iter(lambda: f.read(1024 * 1024), b""):
            h.update(block)
    return h.hexdigest()

rows = []
summary = []

for day, expected_count in EXPECTED.items():

    folder = (
        f"research_manuscript/10_integration_sprint/"
        f"2026-12-{day}/"
    )

    files = subprocess.check_output(
        ["git", "ls-tree", "-r", "--name-only",
         BASELINE, "--", folder],
        text=True
    ).splitlines()

    counts = Counter()

    for name in files:

        path = ROOT / name
        digest = ""
        size = 0

        if not path.is_file():
            status = "MISSING"

        else:
            size = path.stat().st_size
            digest = sha256_file(path)

            blob = subprocess.check_output(
                ["git", "show", f"{BASELINE}:{name}"]
            )

            if blob.startswith(
                b"version https://git-lfs.github.com/spec/v1\n"
            ):
                pointer = dict(
                    line.split(" ", 1)
                    for line in blob.decode().splitlines()
                    if " " in line
                )

                expected_hash = pointer.get(
                    "oid", ""
                ).removeprefix("sha256:")

                expected_size = int(pointer.get("size", "-1"))

                if digest == expected_hash and size == expected_size:
                    status = "LFS_MATCH"
                elif digest == hashlib.sha256(blob).hexdigest():
                    status = "LFS_POINTER_ONLY"
                else:
                    status = "MISMATCH"

            else:
                expected_hash = hashlib.sha256(blob).hexdigest()

                status = (
                    "MATCH"
                    if digest == expected_hash
                    else "MISMATCH"
                )

        counts[status] += 1

        rows.append({
            "Artifact_ID": f"A{len(rows)+1:04d}",
            "Task_Date": f"2026-12-{day}",
            "Artifact_Path": name,
            "Size_Bytes": size,
            "SHA256": digest,
            "Baseline_Commit": BASELINE,
            "Integrity_Status": status,
            "Scientific_Verification": "NOT_ASSESSED"
        })

    verified = counts["MATCH"] + counts["LFS_MATCH"]

    result = (
        "PASS"
        if len(files) == expected_count
        and verified == expected_count
        else "REVIEW_REQUIRED"
    )

    summary.append({
        "Task_Date": f"2026-12-{day}",
        "Expected_Files": expected_count,
        "Committed_Files": len(files),
        "Verified_Files": verified,
        "Missing_Files": counts["MISSING"],
        "Mismatched_Files": counts["MISMATCH"],
        "LFS_Pointer_Only": counts["LFS_POINTER_ONLY"],
        "Integrity_Status": result
    })

    print(f"December {day}: {verified}/{expected_count} {result}")

with (OUT / "final_artifact_register.csv").open("w", newline="") as f:
    writer = csv.DictWriter(f, fieldnames=list(rows[0]))
    writer.writeheader()
    writer.writerows(rows)

with (OUT / "weekly_artifact_summary.csv").open("w", newline="") as f:
    writer = csv.DictWriter(f, fieldnames=list(summary[0]))
    writer.writeheader()
    writer.writerows(summary)

print("\nTotal artifacts:", len(rows))
print("Total verified:", sum(r["Verified_Files"] for r in summary))

overall = all(r["Integrity_Status"] == "PASS" for r in summary)

print("Overall artifact integrity:", "PASS" if overall else "REVIEW_REQUIRED")
print("Scientific acceptance: NOT ASSESSED")
print("Artifact register: CREATED")
print("Weekly artifact summary: CREATED")

raise SystemExit(0 if overall else 1)
