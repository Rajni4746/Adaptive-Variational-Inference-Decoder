import csv
import json
import hashlib
import subprocess
import time
import tempfile
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
REPO = ROOT.parents[2]

DAEMON = REPO / "software/build_dec14/avid_daemon"
BRIDGE = REPO / "emulator/verilator/models/avid_cosim_bridge"
CHECKPOINT = REPO / "checkpoints/v2/r2d2_v2_trained.bin"

OUT = ROOT / "results/integrated_pilot"

def sha256(path):
    return hashlib.sha256(path.read_bytes()).hexdigest()

expected = {
    DAEMON: "f2f4d32ee5a2ddcdca68d62d8bd6abb238ed2c252849a9281278fc9df6816914",
    BRIDGE: "5efb5d48fc425686cfca6ec8a850fa536b804c8b73241461fa2e1addcb2f1e4b",
    CHECKPOINT: "4ac023567ee12819a8a2ebf62587614c938853692fe8c801c1f50a8aa45da8da"
}

for path, digest in expected.items():
    assert sha256(path) == digest, path

print("Runtime binary integrity: PASS")

with open(ROOT / "provenance/benchmark_stimulus_register.csv") as f:
    rows = list(csv.DictReader(f))

p = next(
    r for r in rows
    if r["trajectory_id"] == "test_stationary_2026"
)

stim = ROOT / p["stimulus_path"]
truth = ROOT / p["truth_path"]

assert sha256(stim) == p["stimulus_sha256"]
assert sha256(truth) == p["truth_sha256"]

print("Pilot stimulus integrity: PASS")

OUT.mkdir(parents=True, exist_ok=False)

arms = [
    ("static", "static", "veto", 0),
    ("estimator", "joint_dp_proj", "veto", 0),
    ("r2d2", "avid_r2d2", "veto", 0),
    ("calibrated", "avid_r2d2", "hybrid_ab", 256)
]

seed = int(p["seed"])
rounds = int(p["rounds"])

# Known runtime scenario for smoke testing only.
# Calibration distribution equivalence is NOT established.
scenario = "alias_single_hot_matched"

summary = []

for arm, mode, rule, labels in arms:

    metrics = OUT / f"{arm}.json"
    trace = OUT / f"{arm}.jsonl"
    log = OUT / f"{arm}.log"

    print("\nRunning:", arm, flush=True)

    with tempfile.TemporaryDirectory(
        prefix="avid17_", dir="/tmp"
    ) as tmp:

        sock = Path(tmp) / "bridge.sock"

        with log.open("w") as f:

            server = subprocess.Popen(
                [
                    str(BRIDGE),
                    "--socket", str(sock),
                    "--max-clients", "1"
                ],
                cwd=REPO,
                stdout=f,
                stderr=subprocess.STDOUT
            )

            try:
                for _ in range(100):
                    if server.poll() is not None:
                        raise RuntimeError("Bridge exited")
                    if sock.exists():
                        break
                    time.sleep(0.05)

                assert sock.exists(), "Bridge socket missing"

                cmd = [
                    str(DAEMON),
                    "--backend", "sim",
                    "--socket", str(sock),
                    "--scenario", scenario,
                    "--controller-mode", mode,
                    "--controller-model-version", "2",
                    "--calibration-mode", "off",
                    "--calibration-labels", str(labels),
                    "--calibration-rule", rule,
                    "--calibration-seed", str(100000000 + seed),
                    "--rounds", str(rounds),
                    "--window", "256",
                    "--seed", str(seed),
                    "--stim-bin", str(stim),
                    "--truth-bin", str(truth),
                    "--metrics-out", str(metrics),
                    "--trace-out", str(trace)
                ]

                (OUT / f"{arm}_command.json").write_text(
                    json.dumps(cmd, indent=2)
                )

                subprocess.run(
                    cmd,
                    cwd=REPO,
                    stdout=f,
                    stderr=subprocess.STDOUT,
                    check=True,
                    timeout=300
                )

            finally:
                if server.poll() is None:
                    server.kill()
                server.wait()

    assert metrics.is_file()

    m = json.loads(metrics.read_text())

    if mode == "avid_r2d2":
        assert m["used_v2_controller"] is True

    assert m["calibration"]["labels_used"] == labels

    summary.append({
        "arm": arm,
        "controller_mode": mode,
        "trajectory_id": p["trajectory_id"],
        "runtime_scenario": scenario,
        "rounds_requested": rounds,
        "calibration_rule": rule,
        "calibration_labels": labels,
        "stimulus_sha256": sha256(stim),
        "truth_sha256": sha256(truth),
        "status": "EXECUTED",
        "scientific_status": "PENDING"
    })

    print("Execution: PASS")
    print("Reported LER:", m.get("logical_error_rate"))
    print("Calibration labels:", labels)
    print("RTL transactions:", m.get("decoded_rtl_transactions"))

with open(OUT / "pilot_summary.csv", "w") as f:
    writer = csv.DictWriter(
        f, fieldnames=list(summary[0])
    )
    writer.writeheader()
    writer.writerows(summary)

assert len(summary) == 4

print("\nCompleted arms:", len(summary))
print("FOUR-ARM RUNTIME PILOT: PASS")
print("Scientific metric validation: PENDING")
