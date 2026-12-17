import csv
import hashlib
import tarfile
from pathlib import Path

OUT = Path(__file__).resolve().parents[1]

PACKAGE = Path(
    "/workspaces/avid-handover-artifacts/"
    "avid_dataset_and_stimuli.tar.gz"
)

def sha256(path):
    h = hashlib.sha256()
    with path.open("rb") as f:
        for block in iter(lambda: f.read(1048576), b""):
            h.update(block)
    return h.hexdigest()

with (OUT / "artifact_recovery_register.csv").open() as f:
    rows = list(csv.DictReader(f))

assert len(rows) == 83

for r in rows:
    path = Path(r["Original_Workspace_Path"])

    assert path.is_file(), path
    assert path.stat().st_size == int(r["Expected_Size"])
    assert sha256(path) == r["Expected_SHA256"]

if PACKAGE.exists():
    raise SystemExit("Archive already exists; not overwriting")

with tarfile.open(PACKAGE, "x:gz") as archive:
    for r in rows:
        archive.add(
            r["Original_Workspace_Path"],
            arcname=(
                r["Task_Date"] + "/" + r["Artifact_Path"]
            ),
            recursive=False
        )

with tarfile.open(PACKAGE, "r:gz") as archive:
    members = archive.getmembers()

    assert len(members) == 83
    assert all(m.isfile() for m in members)

    for r in rows:
        name = r["Task_Date"] + "/" + r["Artifact_Path"]

        member = archive.getmember(name)
        h = hashlib.sha256()

        with archive.extractfile(member) as f:
            for block in iter(lambda: f.read(1048576), b""):
                h.update(block)

        assert member.size == int(r["Expected_Size"])
        assert h.hexdigest() == r["Expected_SHA256"]

digest = sha256(PACKAGE)

with (OUT / "external_archive_manifest.csv").open(
    "w", newline=""
) as f:
    writer = csv.writer(f)

    writer.writerow([
        "Archive_Name", "Files", "Size_Bytes",
        "SHA256", "Verification_Status",
        "Distribution_Status"
    ])

    writer.writerow([
        PACKAGE.name, 83, PACKAGE.stat().st_size,
        digest, "PASS", "PENDING"
    ])

print("Archive:", PACKAGE)
print("Archived files:", len(members))
print("Archive size MiB:", round(
    PACKAGE.stat().st_size / 1024**2, 2
))
print("Archive SHA256:", digest)
print("Archive member verification: PASS")
print("Distribution approval: PENDING")
