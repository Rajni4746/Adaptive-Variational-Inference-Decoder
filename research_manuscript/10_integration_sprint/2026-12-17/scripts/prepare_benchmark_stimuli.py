import csv
import json
import hashlib
import sys
from pathlib import Path
from collections import defaultdict
from itertools import zip_longest

ROOT = Path(__file__).resolve().parents[1]
REPO = ROOT.parents[2]

sys.path.insert(0, str(REPO))

from simulation.stimulus.canonical_stream import (
    generate_canonical_stimulus,
    export_stimulus_bundle,
    replay_stimulus_binary
)

DATA = ROOT.parent / "2026-12-16/dataset_v1/full"
OUT = ROOT / "stimuli"

OUT.mkdir(exist_ok=True)

def sha256(path):
    h = hashlib.sha256()
    with open(path, "rb") as f:
        for block in iter(lambda: f.read(1048576), b""):
            h.update(block)
    return h.hexdigest()

manifest = json.loads(
    (DATA / "dataset_manifest.json").read_text()
)

expected = {
    "observations.csv":
        "8c11222b1697669de2123c09c2078da5934812528d87a99f605c97b7e7832c93",
    "truth_labels.csv":
        "14e1f9f5cfd59861b7fd0e1f6cb2fd88557c0c1de44d46379fc2c0d6d68d9e70",
    "trajectory_partitions.csv":
        "de80e918de67c51d20cf2bed89cefd2414f66ccfd51605bacbad7219e8855ad1"
}

for name, digest in expected.items():
    assert sha256(DATA / name) == digest, name

print("Dataset integrity: PASS")

with open(DATA / "trajectory_partitions.csv") as f:
    partitions = [
        r for r in csv.DictReader(f)
        if r["partition"] in ("test", "heldout")
    ]

assert len(partitions) == 16

selected = {
    r["trajectory_id"]: r for r in partitions
}

records = defaultdict(list)

with open(DATA / "observations.csv") as fo, \
     open(DATA / "truth_labels.csv") as ft:

    for o, t in zip_longest(
        csv.DictReader(fo),
        csv.DictReader(ft)
    ):
        assert o is not None and t is not None
        assert o["record_id"] == t["record_id"]

        tid = o["trajectory_id"]

        if tid in selected:
            records[tid].append((o, t))

summary = []
total = 0

for p in partitions:

    tid = p["trajectory_id"]
    seed = int(p["seed"])
    family = p["noise_family"]
    rounds = int(p["rounds"])

    assert rounds == 4096
    assert len(records[tid]) == rounds

    bundle = generate_canonical_stimulus(
        tid,
        seed=seed,
        num_rounds=rounds,
        noise_family=family,
        readout_flip_prob=0.0,
        dropout_prob=0.0
    )

    assert bundle.binary_sha256 == p["binary_sha256"], tid

    assert len(bundle.events) == rounds
    assert len(bundle.truth) == rounds

    for i, ((o, t), event, truth) in enumerate(
        zip(records[tid], bundle.events, bundle.truth)
    ):
        assert int(o["round_idx"]) == i
        assert event.round_idx == i
        assert truth.round_idx == i

        assert o["record_id"] == f"{tid}:{event.event_id}"

        assert int(truth.err_x_mask) == int(t["err_x_mask"])
        assert int(truth.err_z_mask) == int(t["err_z_mask"])

    target = OUT / tid

    if target.exists():
        raise RuntimeError(f"Output already exists: {target}")

    paths = export_stimulus_bundle(bundle, target)

    replay = replay_stimulus_binary(paths["bin"])

    assert replay["num_packets"] == rounds
    assert replay["binary_sha256"] == p["binary_sha256"]

    for i, (o, t) in enumerate(records[tid]):
        assert int(replay["s_x"][i]) == int(o["s_x"])
        assert int(replay["s_z"][i]) == int(o["s_z"])

    assert paths["truth_u16"].stat().st_size == rounds * 2

    summary.append({
        "trajectory_id": tid,
        "partition": p["partition"],
        "noise_family": family,
        "seed": seed,
        "rounds": rounds,
        "stimulus_path": str(paths["bin"].relative_to(ROOT)),
        "truth_path": str(paths["truth_u16"].relative_to(ROOT)),
        "stimulus_sha256": sha256(paths["bin"]),
        "truth_sha256": sha256(paths["truth_u16"]),
        "verification": "PASS"
    })

    total += rounds

    print(tid, "PASS", rounds, "rounds")

assert total == 65536

out = ROOT / "provenance/benchmark_stimulus_register.csv"

with open(out, "w") as f:
    writer = csv.DictWriter(
        f, fieldnames=list(summary[0])
    )
    writer.writeheader()
    writer.writerows(summary)

print("\nVerified trajectories:", len(summary))
print("Verified rounds:", total)
print("STIMULUS REGENERATION: PASS")
