import json
import os
import subprocess
import time
import hashlib
import argparse
from pathlib import Path

ROOT = Path.cwd()

BASE = ROOT / (
    "research_manuscript/10_integration_sprint/"
    "2026-12-15/fresh_experiments"
)

DAEMON = ROOT / "software/build_native/avid_daemon"

BRIDGE = ROOT / (
    "emulator/verilator/models/avid_cosim_bridge"
)

assert DAEMON.is_file(), "Daemon missing"
assert BRIDGE.is_file(), "Bridge missing"

parser = argparse.ArgumentParser()
parser.add_argument("--full", action="store_true")
args = parser.parse_args()

OUT = BASE / ("full_results" if args.full else "pilot_results")
OUT.mkdir(parents=True, exist_ok=True)

manifest = {
    "execution_date": time.strftime("%Y-%m-%d"),
    "git_commit": subprocess.check_output(
        ["git", "rev-parse", "HEAD"], text=True
    ).strip(),
    "daemon_sha256": hashlib.sha256(
        DAEMON.read_bytes()
    ).hexdigest(),
    "bridge_sha256": hashlib.sha256(
        BRIDGE.read_bytes()
    ).hexdigest(),
    "rounds": 4096,
    "window": 256,
    "evidence_type": "LOCAL_RUNTIME_VERIFICATION"
}

(OUT / "manifest.json").write_text(
    json.dumps(manifest, indent=2)
)

def run_experiment(scenario, rule, labels, seed):

    tag = f"{scenario}_{rule}_N{labels}_S{seed}"

    metrics = OUT / f"{tag}.json"
    trace = OUT / f"{tag}.jsonl"
    log = OUT / f"{tag}.log"

    sock = Path(f"/tmp/avid15_{os.getpid()}.sock")
    sock.unlink(missing_ok=True)

    print("Running:", tag, flush=True)

    with log.open("w") as f:

        server = subprocess.Popen(
            [
                str(BRIDGE),
                "--socket", str(sock),
                "--max-clients", "1"
            ],
            stdout=f,
            stderr=subprocess.STDOUT,
            cwd=ROOT
        )

        try:
            for _ in range(100):
                if sock.exists():
                    break
                time.sleep(0.05)

            assert sock.exists(), "Bridge socket missing"

            cmd = [
                str(DAEMON),
                "--backend", "sim",
                "--socket", str(sock),
                "--scenario", scenario,
                "--controller-mode", "avid_r2d2",
                "--controller-model-version", "2",
                "--calibration-mode", "off",
                "--calibration-labels", str(labels),
                "--calibration-seed", str(100000000 + seed),
                "--calibration-rule", rule,
                "--rounds", "4096",
                "--window", "256",
                "--seed", str(seed),
                "--metrics-out", str(metrics),
                "--trace-out", str(trace)
            ]

            subprocess.run(
                cmd,
                cwd=ROOT,
                stdout=f,
                stderr=subprocess.STDOUT,
                check=True,
                timeout=300
            )

        finally:
            if server.poll() is None:
                server.kill()
            server.wait()
            sock.unlink(missing_ok=True)

    m = json.loads(metrics.read_text())

    assert m["calibration"]["labels_used"] == labels
    assert m["calibration"]["calibration_rule"] == rule
    assert m["used_v2_controller"] is True
    assert trace.stat().st_size > 0

    print("LER:", m["logical_error_rate"])
    print("Static LER:", m["static_b0_logical_error_rate"])
    print("Calibration us:", m["calibration"]["label_elapsed_us"])
    print("Epoch reconciled:", m["epoch_commit_reconciled"])
    print("Commit starved:", m["commit_starved"])
    print("RTL transactions:", m["decoded_rtl_transactions"])
    print("Execution completed\n", flush=True)

if args.full:

    scenarios = [
        "alias_single_hot_matched",
        "heldout_alias_single_08",
        "heldout_multi_pair_12_67"
    ]

    for scenario in scenarios:
        for seed in [6111, 6112, 6113, 6114]:
            for labels in [256, 512]:
                for rule in ["veto", "hybrid_a", "hybrid_ab"]:
                    run_experiment(
                        scenario, rule, labels, seed
                    )

else:

    run_experiment(
        "alias_single_hot_matched",
        "hybrid_ab",
        512,
        6111
    )

print("EXPERIMENT EXECUTION COMPLETE")
