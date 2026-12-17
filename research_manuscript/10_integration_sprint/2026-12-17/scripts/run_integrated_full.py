import csv
import json
import hashlib
import subprocess
import tempfile
import time
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
REPO = ROOT.parents[2]

DAEMON = REPO / "software/build_dec14/avid_daemon"
BRIDGE = REPO / "emulator/verilator/models/avid_cosim_bridge"
CHECKPOINT = REPO / "checkpoints/v2/r2d2_v2_trained.bin"

OUT = ROOT / "results/integrated_full"

def sha256(path):
    return hashlib.sha256(path.read_bytes()).hexdigest()

expected = {
    DAEMON: "f2f4d32ee5a2ddcdca68d62d8bd6abb238ed2c252849a9281278fc9df6816914",
    BRIDGE: "5efb5d48fc425686cfca6ec8a850fa536b804c8b73241461fa2e1addcb2f1e4b",
    CHECKPOINT: "4ac023567ee12819a8a2ebf62587614c938853692fe8c801c1f50a8aa45da8da"
}

for path, digest in expected.items():
    assert sha256(path) == digest, path

with open(ROOT / "provenance/benchmark_stimulus_register.csv") as f:
    trajectories = list(csv.DictReader(f))

assert len(trajectories) == 16

OUT.mkdir(parents=True, exist_ok=False)

arms = [
    ("static", "static", "veto", 0),
    ("estimator", "joint_dp_proj", "veto", 0),
    ("r2d2", "avid_r2d2", "veto", 0),
    ("calibrated", "avid_r2d2", "hybrid_ab", 256)
]

summary = []
scenario = "alias_single_hot_matched"

manifest = {
    "git_commit": subprocess.check_output(
        ["git", "rev-parse", "HEAD"],
        cwd=REPO, text=True
    ).strip(),
    "daemon_sha256": sha256(DAEMON),
    "bridge_sha256": sha256(BRIDGE),
    "checkpoint_sha256": sha256(CHECKPOINT),
    "runtime_scenario": scenario,
    "calibration_distribution_matched": False,
    "primary_metric": "Z logical error rate",
    "x_truth_available": False,
    "planned_runs": 64,
    "evidence_status": "exploratory"
}

(OUT / "manifest.json").write_text(
    json.dumps(manifest, indent=2)
)

for p in trajectories:

    tid = p["trajectory_id"]
    seed = int(p["seed"])
    rounds = int(p["rounds"])

    stim = ROOT / p["stimulus_path"]
    truth = ROOT / p["truth_path"]

    assert sha256(stim) == p["stimulus_sha256"]
    assert sha256(truth) == p["truth_sha256"]

    baseline_failures = None
    reference_histograms = None

    for arm, mode, rule, labels in arms:

        tag = f"{tid}__{arm}"

        metrics = OUT / f"{tag}.json"
        trace = OUT / f"{tag}.jsonl"
        log = OUT / f"{tag}.log"

        print(
            f"[{len(summary)+1}/64] {tag}",
            flush=True
        )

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

                    assert sock.exists()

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

                    (OUT / f"{tag}_command.json").write_text(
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

        m = json.loads(metrics.read_text())

        assert m["controller_mode"] == mode
        assert m["scoring_source"] == "sidecar"
        assert m["syndrome_source"] == "stim_binary_stream"
        assert m["decoded_rtl_transactions"] == rounds
        assert m["validator_valid_packets"] == rounds
        assert m["validator_invalid_flags"] == 0
        assert m["validator_seq_gaps"] == 0
        assert m["hal_rejected_transactions"] == 0
        assert m["epoch_commit_reconciled"] is True
        assert m["commit_starved"] is False

        assert m["calibration"]["labels_used"] == labels
        assert m["calibration"]["calibration_rule"] == rule

        assert m["r2d2_checkpoint_fingerprint"] == expected[CHECKPOINT]

        if mode == "avid_r2d2":
            assert m["used_v2_controller"] is True
            assert sum(m["r2d2_action_histogram"]) > 0
        else:
            assert sum(m["r2d2_action_histogram"]) == 0

        histograms = (
            m["total_hist_x"],
            m["total_hist_z"]
        )

        if baseline_failures is None:
            baseline_failures = m["raw_static_b0_failures"]
            reference_histograms = histograms

        assert m["raw_static_b0_failures"] == baseline_failures
        assert histograms == reference_histograms

        failures = m["raw_avid_z_failures"]
        ler = failures / rounds

        assert 0 <= failures <= rounds
        assert abs(ler - m["logical_error_rate"]) <= 0.0000051

        summary.append({
            "trajectory_id": tid,
            "partition": p["partition"],
            "noise_family": p["noise_family"],
            "seed": seed,
            "arm": arm,
            "controller_mode": mode,
            "rounds": rounds,
            "z_failures": failures,
            "z_ler": ler,
            "static_b0_failures": baseline_failures,
            "fallback_events": m["fallback_events"],
            "weight_bank_commits": m["weight_bank_commits"],
            "mean_estimator_us": m["mean_estimator_us"],
            "bp_core_cycles_mean": m["bp_core_cycles_mean"],
            "axis_total_cycles_mean": m["axis_total_cycles_mean"],
            "calibration_labels": labels,
            "calibration_rule": rule,
            "stimulus_sha256": p["stimulus_sha256"],
            "truth_sha256": p["truth_sha256"],
            "status": "PASS"
        })

        # Preserve completed results after every run.
        with open(OUT / "run_summary.csv", "w") as f:
            writer = csv.DictWriter(
                f, fieldnames=list(summary[0])
            )
            writer.writeheader()
            writer.writerows(summary)

        print(
            f"PASS | Z failures={failures} | "
            f"Z LER={ler*100:.4f}%",
            flush=True
        )

assert len(summary) == 64
assert sum(r["rounds"] for r in summary) == 262144

print("\nCompleted runs:", len(summary))
print("Total decoded rounds:", sum(r["rounds"] for r in summary))
print("FULL INTEGRATED RUNTIME BENCHMARK: PASS")
print("Scientific interpretation: EXPLORATORY")
