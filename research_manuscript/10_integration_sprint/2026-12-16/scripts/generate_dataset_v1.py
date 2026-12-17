import csv
import json
import hashlib
import subprocess
import sys
from pathlib import Path
from collections import defaultdict, deque
from contextlib import ExitStack

import numpy as np

from simulation.stimulus.canonical_stream import (
    generate_canonical_stimulus
)
from simulation.reference.noise_model.logical_class_distribution import (
    LogicalClassDistributionEngine
)

ROOT = Path(__file__).resolve().parents[1]
FULL = "--full" in sys.argv
OUT = ROOT / "dataset_v1" / ("full" if FULL else "pilot")

if OUT.exists():
    raise SystemExit(f"Output already exists: {OUT}")

OUT.mkdir(parents=True)

ROUNDS = 4096 if FULL else 256
HISTORY = 8

FAMILIES = [
    "stationary",
    "hot_pair",
    "abrupt_switch",
    "gradual_drift"
]

SPLITS = {
    "train": (1000, 14 if FULL else 1),
    "validation": (1500, 3 if FULL else 1),
    "test": (2026, 3 if FULL else 1)
}

def sha256(path):
    h = hashlib.sha256()
    with path.open("rb") as f:
        for block in iter(lambda: f.read(1048576), b""):
            h.update(block)
    return h.hexdigest()

def classify(engine, mask):
    bits = np.array(
        [(mask >> q) & 1 for q in range(9)],
        dtype=np.uint8
    )

    syndrome = sum(
        int(b) << i
        for i, b in enumerate((engine.H @ bits) % 2)
    )

    logical = int(
        np.dot(engine.logical_vec, bits) % 2
    )

    return syndrome, logical

engines = {
    "X": LogicalClassDistributionEngine("Z"),
    "Z": LogicalClassDistributionEngine("X")
}

classes = {}
lookup = {}

for basis, engine in engines.items():
    groups = defaultdict(list)
    lookup[basis] = {}

    for mask in range(512):
        key = classify(engine, mask)
        groups[key].append(mask)
        lookup[basis][mask] = key

    assert len(groups) == 32
    assert all(len(v) == 16 for v in groups.values())

    classes[basis] = {
        f"{s}:{l}": {
            "representative": min(
                masks,
                key=lambda m: (m.bit_count(), m)
            ),
            "equivalent_patterns": masks
        }
        for (s, l), masks in groups.items()
    }

(OUT / "correction_classes.json").write_text(
    json.dumps(classes, indent=2) + "\n"
)

schemas = {
    "observations.csv": [
        "record_id", "trajectory_id", "round_idx",
        "timestamp_ns", "code_distance",
        "s_x", "s_z", "valid_x", "valid_z",
        "dropout_x", "dropout_z",
        "calibration_flag", "history_x", "history_z"
    ],
    "truth_labels.csv": [
        "record_id", "err_x_mask", "err_z_mask",
        "clean_s_x", "clean_s_z",
        "logical_x", "logical_z",
        "readout_flip_x", "readout_flip_z",
        "true_theta_x_21", "true_theta_z_21"
    ],
    "reference_corrections.csv": [
        "record_id", "correction_x_mask",
        "correction_z_mask",
        "class_x", "class_z"
    ],
    "trajectory_partitions.csv": [
        "trajectory_id", "partition",
        "noise_family", "seed", "rounds",
        "generator_version", "binary_sha256"
    ]
}

total = 0
trajectories = 0
used_seeds = set()

with ExitStack() as stack:
    writers = {}

    for name, fields in schemas.items():
        f = stack.enter_context(
            (OUT / name).open("w", newline="")
        )
        writers[name] = csv.DictWriter(
            f, fieldnames=fields
        )
        writers[name].writeheader()

    plans = []

    for partition, (start, count) in SPLITS.items():
        for family_index, family in enumerate(FAMILIES):
            for i in range(count):
                seed = start + family_index * 20 + i
                plans.append((partition, family, seed))

    heldout_count = 4 if FULL else 1

    for i in range(heldout_count):
        plans.append((
            "heldout",
            "heldout_pair_12_67",
            3000 + i
        ))

    for partition, family, seed in plans:

        assert seed not in used_seeds
        used_seeds.add(seed)

        tid = f"{partition}_{family}_{seed}"

        bundle = generate_canonical_stimulus(
            tid,
            seed=seed,
            num_rounds=ROUNDS,
            noise_family=family,
            readout_flip_prob=0.0,
            dropout_prob=0.0
        )

        assert len(bundle.events) == ROUNDS
        assert len(bundle.truth) == ROUNDS

        hx = deque(maxlen=HISTORY)
        hz = deque(maxlen=HISTORY)

        for event, truth in zip(
            bundle.events, bundle.truth
        ):
            assert event.event_id == truth.event_id
            assert event.trial_id == truth.trial_id
            assert event.round_idx == truth.round_idx

            rid = f"{tid}:{event.event_id}"

            # Determine syndrome and logical class
            # using the repository classification.
            sx_err, lx = lookup["X"][truth.err_x_mask]
            sz_err, lz = lookup["Z"][truth.err_z_mask]

            clean_sx = event.s_x ^ truth.readout_flip_x
            clean_sz = event.s_z ^ truth.readout_flip_z

            # Fail closed if basis conventions differ.
            assert sx_err == clean_sz, (
                "X error syndrome mismatch", rid
            )
            assert sz_err == clean_sx, (
                "Z error syndrome mismatch", rid
            )

            key_x = f"{sx_err}:{lx}"
            key_z = f"{sz_err}:{lz}"

            cx = classes["X"][key_x]["representative"]
            cz = classes["Z"][key_z]["representative"]

            assert lookup["X"][cx ^ truth.err_x_mask] == (0, 0)
            assert lookup["Z"][cz ^ truth.err_z_mask] == (0, 0)

            hx.append(int(event.s_x))
            hz.append(int(event.s_z))

            writers["observations.csv"].writerow({
                "record_id": rid,
                "trajectory_id": tid,
                "round_idx": event.round_idx,
                "timestamp_ns": event.timestamp_ns,
                "code_distance": 3,
                "s_x": event.s_x,
                "s_z": event.s_z,
                "valid_x": int(event.valid_x),
                "valid_z": int(event.valid_z),
                "dropout_x": int(not event.valid_x),
                "dropout_z": int(not event.valid_z),
                "calibration_flag": 0,
                "history_x": json.dumps(list(hx)),
                "history_z": json.dumps(list(hz))
            })

            writers["truth_labels.csv"].writerow({
                "record_id": rid,
                "err_x_mask": truth.err_x_mask,
                "err_z_mask": truth.err_z_mask,
                "clean_s_x": clean_sx,
                "clean_s_z": clean_sz,
                "logical_x": lx,
                "logical_z": lz,
                "readout_flip_x": truth.readout_flip_x,
                "readout_flip_z": truth.readout_flip_z,
                "true_theta_x_21": json.dumps(
                    truth.true_theta_x_21
                ),
                "true_theta_z_21": json.dumps(
                    truth.true_theta_z_21
                )
            })

            writers["reference_corrections.csv"].writerow({
                "record_id": rid,
                "correction_x_mask": cx,
                "correction_z_mask": cz,
                "class_x": key_x,
                "class_z": key_z
            })

            total += 1

        writers["trajectory_partitions.csv"].writerow({
            "trajectory_id": tid,
            "partition": partition,
            "noise_family": family,
            "seed": seed,
            "rounds": ROUNDS,
            "generator_version": bundle.generator_version,
            "binary_sha256": bundle.binary_sha256
        })

        trajectories += 1
        print(tid, "PASS", ROUNDS, flush=True)

manifest = {
    "dataset_version": "1.0-candidate",
    "mode": "full" if FULL else "pilot",
    "git_commit": subprocess.check_output(
        ["git", "rev-parse", "HEAD"],
        text=True
    ).strip(),
    "code_distance": 3,
    "records": total,
    "trajectories": trajectories,
    "rounds_per_trajectory": ROUNDS,
    "history_length": HISTORY,
    "history_includes_current_round": True,
    "readout_flip_prob": 0.0,
    "dropout_prob": 0.0,
    "calibration_labels_enabled": False,
    "correction_type": "offline_coset_representative",
    "noise_families": FAMILIES,
    "heldout_family": "heldout_pair_12_67",
    "generator_script_sha256": sha256(Path(__file__)),
    "files": {
        p.name: sha256(p)
        for p in sorted(OUT.iterdir())
        if p.is_file()
    },
    "independent_verification": "PENDING"
}

(OUT / "dataset_manifest.json").write_text(
    json.dumps(manifest, indent=2) + "\n"
)

print("\nDATASET GENERATION COMPLETE")
print("Trajectories:", trajectories)
print("Total records:", total)
print("Output:", OUT)
