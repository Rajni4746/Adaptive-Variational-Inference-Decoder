# TASK 15 - CONSOLIDATED TECHNICAL REPORT

Project: Adaptive Variational Inference Decoder (AVID)
Scheduled task: 15 December 2026
Execution date: 14 December 2026
Branch: manuscript-consolidation

## 1. Executive Summary

Task 15 local verification and documentation covered
logical-bit calibration methodology, mathematical
evidence, integrated runtime performance, calibration
overhead, ground-truth isolation and manuscript updates.

## 2. Calibration Methodology

Three integrated calibration rules were evaluated:

- Veto
- Hybrid A
- Hybrid AB

The evaluation used the R2D2 V2 controller with
an 82-dimensional observation space.

Label budgets: 256 and 512.
Seeds: 6111-6114.
Evaluation rounds: 4096 per run.
Estimation window: 256 rounds.

## 3. Verification Results

Fresh unit and module tests: 12/12 PASS.
Integrated experiments: 72/72 completed.
RTL transactions: 294912.
Runtime trace records: 1236.
Trace consistency: 72/72 PASS.
Epoch errors: 0.
Checksum continuity errors: 0.
Reported commit starvation: 0.

## 4. Logical Error Rate Results

| Scenario | Static (%) | Hybrid AB 256 (%) | Hybrid AB 512 (%) |
|---|---:|---:|---:|
| Matched single | 3.5828 | 3.6987 | 3.7476 |
| Held-out single | 4.9072 | 4.9072 | 4.9072 |
| Held-out multi-pair | 16.0034 | 5.5664 | 5.4688 |

Hybrid AB achieved approximately 65.22% and
65.83% relative LER reduction in the held-out
multi-pair scenario.

Residual matched-single regression remained
at 0.1160 and 0.1648 percentage points.

## 5. Calibration Overhead

Archived EXP-05 results:

| Labels | LER (%) | Mean elapsed time (ms) |
|---:|---:|---:|
| 0 | 7.7413 | 0.0286 |
| 64 | 6.7525 | 3.3535 |
| 128 | 5.6112 | 5.7451 |
| 256 | 5.2266 | 10.9586 |
| 512 | 4.8686 | 20.8453 |
| 1024 | 4.8808 | 39.2291 |

Archived EXP-05 and fresh integrated experiments
represent distinct experimental protocols.

Fresh label sampling times must not be interpreted
as complete calibration-to-correction latency.

## 6. Ground-Truth Isolation

Seven isolation tests and one sidecar scoring
test passed.

The results support isolation within the tested
software paths.

Logical calibration uses explicitly generated
labelled observations. Ordinary decoding and
evaluation scoring remain distinct operations.

## 7. Traceability

All 72 integrated runs passed the implemented
epoch and checksum consistency checks.

However, calibration_id remains cal_none.

Complete logical calibration record lineage
has not been established.

## 8. Evidence Consolidation

Calibration evidence records: 17.
Main evidence records: 53.
Consolidated technical issues: 37.
Supervisor decision records: 26.

New evidence: E046-E053.
New issues: I033-I037.
New decisions: D022-D026.

## 9. Manuscript Updates

Section 5.2: Integrated calibration protocol.
Section 6.4: Integrated calibration results.
Section 10.1: Integrated calibration limitations.

Historical evidence has been retained.

## 10. Outstanding Issues

- Residual matched-single regression.
- Missing logical calibration record identity.
- Incomplete logical calibration input provenance.
- Runtime parameter-count discrepancy.
- Independent integrated reproduction.
- Shared calibration specification approval.
- Physical FPGA validation not established.
- Dedicated correlated_noise runtime coverage is
  not included in the fresh 72-run matrix.

## 11. Primary Evidence Artifacts

- calibration_methodology.md
- calibration_evidence_register.csv
- calibration_overhead_analysis.csv
- logical_error_rate_comparison.csv
- calibration_trace_verification.md
- ground_truth_isolation_report.md
- manuscript_update_summary.md
- fresh_experiments/integrated_run_results.csv
- fresh_experiments/integrated_performance_summary.csv
- fresh_experiments/runtime_trace_validation.csv
- fresh_experiments/full_results/manifest.json

## 12. Final Verdict

Local integrated execution: PASS.
Runtime consistency verification: PASS.
Documentation consolidation: COMPLETED.
Complete calibration lineage: PARTIAL.
Independent scientific acceptance: PENDING.
Supervisor approval: PENDING.

The local Task 15 package is prepared for review.
This does not establish complete group-task acceptance
or publication readiness.
