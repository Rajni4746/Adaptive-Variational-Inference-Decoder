import csv
import hashlib
from pathlib import Path
from collections import Counter

ROOT = Path(__file__).resolve().parents[1]

REGISTER = ROOT / "experiment_evidence_register.csv"
CHECKSUMS = ROOT / "evidence_sha256.txt"

def sha256(path):
    h = hashlib.sha256()
    with path.open("rb") as f:
        for block in iter(lambda: f.read(1048576), b""):
            h.update(block)
    return h.hexdigest()

rows = []

for path in sorted(ROOT.rglob("*")):

    if not path.is_file():
        continue

    rel = path.relative_to(ROOT)

    if "__pycache__" in rel.parts:
        continue

    if path.suffix == ".pyc":
        continue

    if path in (REGISTER, CHECKSUMS):
        continue

    assert path.stat().st_size > 0, rel

    category = (
        rel.parts[0]
        if len(rel.parts) > 1
        else "documentation"
    )

    scope = (
        "LOCAL_ONLY"
        if rel.parts[0] == "stimuli"
        else "PACKAGE_CANDIDATE"
    )

    rows.append({
        "evidence_id": f"D17-E{len(rows)+1:04d}",
        "relative_path": rel.as_posix(),
        "category": category,
        "size_bytes": path.stat().st_size,
        "sha256": sha256(path),
        "package_scope": scope,
        "independent_review": "PENDING"
    })

assert rows

with REGISTER.open("w") as f:
    writer = csv.DictWriter(
        f, fieldnames=list(rows[0])
    )
    writer.writeheader()
    writer.writerows(rows)

with CHECKSUMS.open("w") as f:
    for r in rows:
        f.write(
            f'{r["sha256"]}  {r["relative_path"]}\n'
        )

    f.write(
        f"{sha256(REGISTER)}  {REGISTER.name}\n"
    )

print("Total evidence entries:", len(rows))

print("\nEvidence categories:")

for category, count in sorted(
    Counter(r["category"] for r in rows).items()
):
    print(category, count)

print("\nPackage scope:")

for scope, count in Counter(
    r["package_scope"] for r in rows
).items():
    print(scope, count)

print("\nEVIDENCE REGISTER GENERATION: PASS")
