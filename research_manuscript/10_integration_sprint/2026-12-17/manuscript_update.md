# Proposed Manuscript Contribution Update

Date: 17 December 2026
Review status: PENDING

## Contribution 1: Reproducible Dataset and Evaluation

A trajectory-partitioned dataset comprising 344064
observations across 84 simulated trajectories was used
to evaluate supervised logical-class prediction.

Observation-derived features were separated from
privileged simulation ground truth.

## Contribution 2: Supervised Logical-Class Prediction

On the regular test partition, joint logical-class
prediction error was:

| Model | Error rate |
|---|---:|
| Majority baseline | 6.5735% |
| Syndrome lookup | 5.2165% |
| Logistic regression | 5.2226% |
| MLP | 5.2653% |

The learned history-based models did not establish
superiority over the syndrome-conditioned lookup.

On the held-out partition, all three non-majority
models produced higher joint error than the majority
baseline, demonstrating distribution-shift limitations.

## Contribution 3: Integrated Adaptive Decoding

A four-arm Verilator co-simulation benchmark completed
64 experimental runs and 262144 decoded rounds.

| Decoder | Test Z LER | Held-out Z LER |
|---|---:|---:|
| Static | 5.6010% | 14.6667% |
| Estimator | 4.0649% | 6.7200% |
| R2D2 | 3.8778% | 6.4392% |
| Calibrated R2D2 | 5.7210% | 10.8582% |

R2D2 achieved the lowest observed Z logical error rate
in both evaluated partitions.

Relative reductions against static decoding were
30.77% on the regular test partition and 56.10%
on the held-out partition.

## Contribution 4: Incremental R2D2 Benefit

The paired difference between R2D2 and estimator-based
decoding was:

- Test: -0.1872 percentage points
  95% CI [-0.3032, -0.0753]

- Held-out: -0.2808 percentage points
  95% CI [-1.1169, 0.3723]

The incremental R2D2 benefit is supported by the
exploratory regular-test interval, but remains
inconclusive on the held-out partition.

## Contribution 5: Calibration Regression

The calibrated configuration increased Z logical
error relative to uncalibrated R2D2:

- Test: +1.8433 percentage points
- Held-out: +4.4189 percentage points

Calibration distribution equivalence was not established.
These results do not demonstrate that calibration is
inherently detrimental.

## Contribution 6: Bayes Floor and Logical Ambiguity

Exact logical-class posterior calculations identify
scenario-dependent irreducible classification error.

The held-out Z-basis theoretical Bayes floor is
approximately 5.1657%.

Offline uncertainty analysis covers 557056 basis
evaluations and demonstrates greater Z-basis ambiguity,
particularly under hot-pair noise at the selected
0.10 ambiguity threshold.

Soft-label training remains future work.

## Claim Boundaries

The results are exploratory and simulation-based.
Independent reproduction and supervisor review are pending.

The manuscript must not claim:

- Universal R2D2 superiority over non-RL adaptation.
- Established held-out incremental RL benefit.
- Successful matched-distribution calibration.
- Demonstrated soft-label training improvement.
- Physical FPGA performance validation.
- Confirmed independence from archived checkpoint training.
- Equivalence of supervised classification error and
  integrated correction-based logical error rate.
