# DECEMBER 17 - CONSOLIDATED TECHNICAL REPORT

Project: Adaptive Variational Inference Decoder (AVID)
Date: 17 December 2026
Branch: manuscript-consolidation
Baseline revision: ba873d9
Local experimental status: COMPLETED
Independent verification: PENDING
Supervisor approval: PENDING

## 1. Executive Summary

The December 17 workflow includes supervised ML training,
R2D2 checkpoint verification, theoretical Bayes-floor analysis,
integrated decoder benchmarking, statistical evaluation,
and uncertainty-aware logical label investigation.

All 64 integrated runtime experiments completed successfully,
covering 262144 decoded rounds.

## 2. Dataset Verification

| Parameter | Value |
|---|---:|
| Total records | 344064 |
| Total trajectories | 84 |
| Training records | 229376 |
| Validation records | 49152 |
| Test records | 49152 |
| Held-out records | 16384 |
| Rounds per trajectory | 4096 |

Dataset integrity and feature isolation checks passed.

Ground-truth error masks and true noise parameters were
excluded from supervised inference features.

## 3. Supervised ML Results

| Model | Test joint error | Held-out joint error |
|---|---:|---:|
| Majority | 6.5735% | 15.9607% |
| Syndrome lookup | 5.2165% | 19.9646% |
| Logistic regression | 5.2226% | 19.9768% |
| MLP | 5.2653% | 19.7388% |

History-based models did not establish superiority over
the syndrome-conditioned lookup.

All three non-majority models exhibited higher joint
error than the majority baseline on held-out data.

## 4. R2D2 Architecture and Provenance

The existing V2 checkpoint was reused without retraining.

- Input dimension: 82
- Hidden dimension: 64
- Controller actions: 6
- Qubit gain outputs: 9
- Trainable parameters: 38672
- Binary size: 310720 bytes

Checkpoint SHA-256:

4ac023567ee12819a8a2ebf62587614c938853692fe8c801c1f50a8aa45da8da

Runtime checkpoint identity and policy action execution
were verified.

Archived training-seed independence remains unresolved.

## 5. Integrated Runtime Benchmark

| Parameter | Result |
|---|---:|
| Evaluation trajectories | 16 |
| Decoder configurations | 4 |
| Completed experiments | 64 |
| Decoded rounds | 262144 |
| Runtime traces | 64 |
| Command records | 64 |

All four configurations replayed identical stimuli
for each trajectory.

The primary runtime metric is correction-based Z LER.

### Regular Test Results

| Decoder | Failures | Z LER |
|---|---:|---:|
| Static | 2753 | 5.6010% |
| Estimator | 1998 | 4.0649% |
| R2D2 | 1906 | 3.8778% |
| Calibrated R2D2 | 2812 | 5.7210% |

### Held-out Results

| Decoder | Failures | Z LER |
|---|---:|---:|
| Static | 2403 | 14.6667% |
| Estimator | 1101 | 6.7200% |
| R2D2 | 1055 | 6.4392% |
| Calibrated R2D2 | 1779 | 10.8582% |

R2D2 achieved the lowest observed Z LER in both partitions.

Relative reductions against static decoding were
approximately 30.77% and 56.10%, respectively.

## 6. Statistical Evaluation

Paired stratified trajectory bootstrap:
10000 replicates, 95% confidence intervals.

Differences are expressed in percentage points.

| Partition | Comparison | Difference | 95% CI |
|---|---|---:|---|
| Test | Estimator vs Static | -1.5361 | [-1.8311,-1.2146] |
| Test | R2D2 vs Static | -1.7232 | [-1.9531,-1.4852] |
| Test | R2D2 vs Estimator | -0.1872 | [-0.3032,-0.0753] |
| Held-out | Estimator vs Static | -7.9468 | [-8.2458,-7.5256] |
| Held-out | R2D2 vs Static | -8.2275 | [-9.1553,-7.2021] |
| Held-out | R2D2 vs Estimator | -0.2808 | [-1.1169,0.3723] |

The incremental R2D2 benefit over the non-RL estimator
is supported by the exploratory regular-test interval.

The corresponding held-out improvement is inconclusive.

Confidence intervals are exploratory and unadjusted
for multiple comparisons.

## 7. Calibration Regression

Calibrated R2D2 increased error relative to
uncalibrated R2D2.

- Test: +1.8433 percentage points
- Held-out: +4.4189 percentage points

The calibrated arm used 256 additional internally
generated calibration labels per run.

Calibration distribution equivalence was not established.
These findings do not establish that calibration is
inherently detrimental.

## 8. Theoretical Bayes Floor

| Noise family | X floor | Z floor |
|---|---:|---:|
| Stationary | 1.2172% | 2.5287% |
| Abrupt switch | 1.2172% | 3.0055% |
| Gradual drift | 1.2172% | 3.8819% |
| Hot pair | 1.2172% | 4.1002% |
| Held-out pair | 1.2172% | 5.1657% |

The oracle uses privileged simulation noise parameters.
It is not a deployable inference model.

## 9. Uncertainty-Aware Labels

- Analyzed records: 278528
- Basis evaluations: 557056
- Scenario summaries: 16
- Partitions: training and validation

At the selected ambiguity threshold of 0.10,
Z-basis hot-pair ambiguity was approximately
18.27% in training and 18.17% in validation.

Soft-label model training was not performed.

## 10. Adverse Results

- History-based models did not establish superiority
  over the syndrome lookup.
- Supervised held-out generalization degraded relative
  to the majority baseline.
- Stationary runtime pilot showed no LER improvement.
- Calibration increased error relative to R2D2.
- Incremental held-out R2D2 benefit remains inconclusive.

These findings must be retained in the manuscript.

## 11. Scientific Limitations

- Verilator co-simulation only.
- No physical FPGA or post-route timing validation.
- Only four held-out trajectories.
- Unmatched calibration distribution.
- Potential archived R2D2 training-seed overlap.
- No fresh R2D2 retraining.
- No soft-label model training.
- Independent reproduction pending.
- External truth sidecar supports Z scoring only.
- Supervised classification error and integrated
  correction-based logical error rate are distinct.

## 12. Supporting Evidence

- training_methodology.md
- r2d2_architecture_report.md
- manuscript_update.md
- results/supervised_final_comparison.csv
- results/decoder_comparison.csv
- results/bayes_floor_comparison.csv
- results/integrated_confidence_intervals.csv
- results/integrated_paired_comparison.csv
- results/uncertainty_label_analysis.csv
- results/integrated_full/run_summary.csv
- provenance/benchmark_stimulus_register.csv

## 13. Final Status

Local experimental workflow: COMPLETED
Evidence packaging: PENDING VALIDATION
Independent reproduction: PENDING
Manuscript approval: PENDING
Supervisor sign-off: PENDING

The results support a qualified exploratory comparison
of adaptive decoding configurations, not a universal
claim of decoder superiority.
