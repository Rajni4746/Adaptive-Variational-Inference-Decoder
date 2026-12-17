# AVID Experimental Methodology

Date: 17 December 2026
Status: Local experimental analysis completed
Independent verification: PENDING

## 1. Dataset

Dataset V1 contains 344064 records across 84 trajectories.

- Training: 56 trajectories, 229376 records
- Validation: 12 trajectories, 49152 records
- Test: 12 trajectories, 49152 records
- Held-out: 4 trajectories, 16384 records

Each trajectory contains 4096 rounds.
Partitions are separated at trajectory level.
Dataset integrity was verified using SHA-256 hashes.

## 2. Supervised Learning

The evaluated models were:

- Majority-class baseline
- Syndrome-conditioned lookup
- L2-regularized logistic regression
- Multilayer perceptron

The history-based models use 277 observation-derived features.
The history length is eight rounds, including the current round.
Ground-truth error masks and noise parameters are excluded
from deployable inference features.

The MLP architecture is 277-64-32-2 with ReLU hidden layers.
Training uses Adam, binary cross-entropy and validation-based
early stopping.

Model fitting uses the training partition only.
Test and held-out evaluation uses frozen model parameters.

## 3. Existing R2D2 Controller

The existing V2 recurrent controller uses:

- 82-dimensional observation vector
- 64-dimensional recurrent hidden state
- Six discrete controller actions
- Nine per-qubit gain outputs
- Dueling LSTM architecture

The existing checkpoint fingerprint was verified.
The R2D2 controller was not retrained during this experiment.

The archived configuration specifies 280 updates, whereas
the training entry point and checkpoint metadata record 240.

Checkpoint training-seed independence from Dataset V1
has not been fully established.

## 4. Integrated Runtime Benchmark

Four decoder configurations were evaluated:

A. Static decoding
B. Non-RL estimator with pair projection
C. R2D2 adaptive decoding
D. R2D2 with hybrid_ab calibration

All configurations replay identical canonical stimuli.

- Evaluation trajectories: 16
- Configurations: 4
- Experimental runs: 64
- Rounds per run: 4096
- Total decoded rounds: 262144
- Adaptation window: 256 rounds
- Backend: Verilator co-simulation

The calibrated configuration uses 256 additional
internally generated calibration labels.

The primary runtime metric is Z-basis logical error rate.
The external truth sidecar contains Z-error masks only.
X-basis and joint runtime scoring are not validated.

Calibration distribution equivalence with the external
stimuli has not been established.

## 5. Theoretical Bayes Floor

The exact logical-class distribution is calculated using
21 independent Bernoulli error mechanisms conditional
on the simulated noise parameters.

The joint syndrome-logical distribution contains
16 syndrome states and two logical classes.

The theoretical Bayes floor is:

R* = sum_s min(P(s,0), P(s,1))

The oracle uses privileged simulation noise parameters.
It is not a deployable decoder.

## 6. Statistical Analysis

Confidence intervals use 10000 bootstrap replicates.

- Resampling unit: complete trajectory
- Stratification: noise family
- Comparisons: paired across identical trajectories
- Random seed: 20261217
- Confidence level: 95 percent

The intervals are exploratory and are not adjusted
for multiple comparisons.

The held-out partition contains only four trajectories.

## 7. Uncertainty-Aware Labels

Soft logical labels are defined as:

q = P(L=1 | syndrome, true_theta)

Uncertainty is defined as:

U = min(q, 1-q)

The analysis includes posterior entropy, Brier score,
empirical oracle error and ambiguity rates.

Exploratory ambiguity thresholds are 0.10, 0.25 and 0.40.

The analysis covers 278528 training and validation records,
equivalent to 557056 basis evaluations.

No soft-label model training was performed.
Privileged noise parameters are not deployable features.

## 8. Limitations

- Simulation-only validation.
- No physical FPGA or post-route timing verification.
- Small held-out sample.
- Unmatched calibration distribution.
- Possible archived R2D2 training-seed overlap.
- Independent reproduction pending.
- Supervisor approval pending.
- Supervised logical-class prediction error and integrated
  correction-based logical error rate must remain distinct.
