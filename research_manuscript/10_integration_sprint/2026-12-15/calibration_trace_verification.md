# Calibration-to-Correction Trace Verification

## 1. Source-Level Verification

Source:
software/src/inference/avid_daemon.cpp

The following stages were inspected:

- Dedicated labelled calibration RNG.
- Independent label-flip RNG.
- Syndrome and logical-bit count accumulation.
- Wilson confidence interval calculation.
- Per-syndrome veto mask generation.
- Hybrid likelihood fitting.
- Posterior parameter update.
- Q7.8 weight projection.

## 2. Calibration Mechanisms

Logical-bit calibration and Bridge-4 pre-evaluation
calibration are separate mechanisms.

Logical-bit calibration uses calibration-labels.

Bridge-4 calibration uses calibration-shots
and calibration-mode.

## 3. Rule-Specific Behaviour

veto:
Applies the per-syndrome veto mask.

hybrid_a:
Uses the joint likelihood fit without heuristic veto.

hybrid_ab:
Uses the joint likelihood fit with veto protection.

## 4. Estimator Integration

Hybrid fitting is invoked through
HistogramLBFGSSolver::fit_hybrid_histogram.

The inspected source includes hybrid fitting in
pre-evaluation calibration and online estimation.

The projected Q7.8 weights are prepared for
subsequent decoder configuration.

## 5. Fresh Test Evidence

Calibration module tests: 3/3 PASS.

The tests cover budget sweep and weight projection
traceability, stale rejection and calibration on/off.

## 6. Previous Integrated Verification

Task-14 frozen-binary calibration rules retest:
1/1 PASS after native executable rebuild.

The test uses four seeds, 6111 through 6114,
4096 evaluation rounds and window size 256.

The primary labelled budget in the test is 256.

## 7. Remaining Verification

A complete per-run calibration-to-correction trace
must establish:

- Calibration record identity.
- Estimator update identity.
- Projected weight identity.
- Requested and landed commit epochs.
- Correction output.
- Logical error-rate measurement.

A fresh integrated 512-label experiment remains pending.

## 8. Status

Source-level integration: VERIFIED.
Calibration module tests: PASS.
Prior 256-label integration test: PASS.
Complete runtime trace: PARTIAL.
Physical FPGA validation: NOT ESTABLISHED.

## 9. Completed Integrated Runtime Verification

Execution date: 14 December 2026
Scheduled task: 15 December 2026

Controller: AVID R2D2 V2
Observation dimension: 82
Label budgets: 256 and 512
Rules: veto, hybrid_a, hybrid_ab
Seeds: 6111, 6112, 6113, 6114
Evaluation rounds per run: 4096

Completed experiments: 72/72
Total RTL transactions: 294912
Total epoch trace records: 1236
Trace consistency passed: 72/72
Epoch errors: 0
Checksum continuity errors: 0
Reported commit starvation: 0

## 10. Evidence Artifacts

fresh_experiments/integrated_run_results.csv
fresh_experiments/integrated_performance_summary.csv
fresh_experiments/runtime_trace_validation.csv
fresh_experiments/full_results/manifest.json

## 11. Remaining Traceability Limitation

All 72 experiments report calibration_id as cal_none.

Logical-bit calibration is active, but Bridge-4
calibration is disabled in these experiments.

Unique logical calibration record identity is therefore
not established by the current trace format.

The trace verifies epoch and checksum consistency,
but does not establish complete record-level lineage
from individual calibration observations to corrections.

## 12. Updated Verification Verdict

Integrated runtime execution: PASS.
Epoch and checksum consistency: PASS.
256 and 512 label execution: COMPLETED.
Calibration record identity: PARTIAL.
Independent scientific acceptance: PENDING.
Physical FPGA validation: NOT ESTABLISHED.

This section supersedes the earlier pending runtime
execution status.
