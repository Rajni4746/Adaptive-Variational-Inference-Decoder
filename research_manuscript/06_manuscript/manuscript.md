# AVID: An Uncertainty-Aware Dual-Timescale Adaptive
# Decoder for Quantum Error Correction under
# Non-Stationary and Spatially Correlated Noise

**Document status:** Consolidated research draft

**Author list:** Pending supervisor approval

**Publication status:** Not approved for submission

## Abstract

Quantum error correction requires decoding strategies
that remain effective when physical noise changes
over time and exhibits spatial correlations.

This work investigates the Adaptive Variational
Inference Decoder (AVID), a five-layer architecture
that separates slow-timescale noise estimation and
adaptive control from fast-timescale syndrome decoding.

The framework combines Bayesian noise estimation,
recurrent reinforcement learning, software-to-RTL
integration and fixed-point belief-propagation decoding.

In 24 paired full-system RTL simulation trajectories,
AVID achieved a reported 17.19% reduction in logical
error rate relative to static decoding, with a 95%
bootstrap confidence interval of 13.21% to 20.99%.

Independent evaluation reproduced this result on the
original seeds and reported a 12.24% reduction on
fresh seeds.

However, the independent analysis also identified
a fundamental syndrome-identifiability limitation.
Under matched single-qubit hotspot conditions,
adaptive decoding can substantially increase the
logical error rate.

Labeled calibration partially mitigates this ambiguity,
but introduces additional information requirements
and does not eliminate all residual performance losses.

The results establish conditional benefits of adaptive
decoding within the evaluated simulation configurations.
Physical FPGA deployment and full circuit-level
scalability remain unverified.

## Keywords

Quantum error correction; surface codes; adaptive
decoding; Bayesian estimation; reinforcement learning;
syndrome ambiguity; RTL simulation; reproducibility.

## 1. Introduction

Quantum error correction protects encoded quantum
information against physical noise through syndrome
measurements and classical decoding.

Conventional decoding methods commonly rely on
predefined or approximately stationary noise models.
Temporal drift and spatially correlated errors can
reduce the effectiveness of fixed decoder weights.

AVID addresses this problem through a dual-timescale
architecture in which a slow estimation and control
loop updates decoding parameters while a fast
decoding loop processes incoming syndromes.

The principal research question is whether adaptive
decoding improves logical error suppression under
non-stationary noise without compromising performance
under alternative noise mechanisms.

The consolidated investigation addresses:

1. Noise-model identifiability.
2. Logical-class ambiguity.
3. Conditional adaptive decoding performance.
4. Calibration-assisted ambiguity mitigation.
5. Scheduler and weight-update limitations.
6. Simulation-based RTL verification.
7. Experimental reproducibility.

## 2. Related Work

Surface-code quantum error correction provides
the foundational setting for this investigation
[@fowler2012; @dennis2002].

Efficient decoding and simulation tools support
the evaluation of logical error suppression
[@gidney2021; @higgott2025].

Adaptive weight estimation and learning-based
decoding provide approaches for handling correlated
and time-dependent noise
[@spitz2018; @baireuther2018; @sweke2020].

Real-time decoding introduces additional constraints
on latency, computational resources and integration
with quantum control systems
[@barber2025; @battistel2023].

AVID investigates these requirements through
a combined estimation, control and RTL architecture.

The present work also examines conditions under
which adaptation fails, rather than treating
adaptive improvement as universal.

## 3. Mathematical Framework

### 3.1 Surface-Code Configuration

The principal experiments use a rotated distance-3
surface code with nine data qubits.

The investigated noise model contains 21 fault
mechanisms, consisting of nine single-qubit and
twelve nearest-neighbour pair mechanisms.

Evidence: E002, E003.

### 3.2 Syndrome Observation

For a binary Z-error vector e, the measured
X-check syndrome is represented as:

$$
s(e)=H_X e \pmod{2}.
$$

Four binary checks generate 16 possible syndromes.

The 512 possible Z-error patterns are distributed
across these syndrome classes, with 32 patterns
per syndrome.

### 3.3 Logical-Class Ambiguity

Each syndrome class contains two logical classes,
with 16 error patterns in each class.

Consequently, different physical error patterns
can produce identical measured syndromes while
having different logical effects.

A decoder must therefore distinguish logical
classes using information beyond the syndrome
whenever the observation is ambiguous.

Evidence: E005.

Candidate figures: F008, F009, F010.

### 3.4 Identifiability Limitation

The single-window observation model has a reported
rank of nine within the 21-parameter noise model.

The corresponding nullity is twelve.

Consequently, syndrome histograms alone do not
uniquely determine all physical noise parameters.

Prior assumptions and projection rules influence
the selection among observationally equivalent
noise explanations.

Evidence: E004.

Candidate figures: F004, F011, F012, F015.

### 3.5 Logical Error Reference

Let P(s,l) denote the joint probability of syndrome
s and binary logical class l.

The minimum achievable logical-class decision
error under the specified distribution is:

$$
P_{\mathrm{logical}}^{*}
=
\sum_s \min\{P(s,0),P(s,1)\}.
$$

This reference provides a basis for evaluating
decisions under syndrome ambiguity.

Its interpretation is restricted to the specified
noise distribution and observation model.

## 4. AVID System Architecture

The AVID architecture contains five interacting layers.

### 4.1 Layer 1: Noise Framework

Generates syndrome trajectories under specified
stationary and non-stationary noise conditions.

### 4.2 Layer 2: Adaptive Controller

Uses a recurrent reinforcement-learning controller
to select adaptive control actions.

The controller is trained offline and evaluated
using a frozen policy during runtime experiments.

### 4.3 Layer 3: Bayesian Estimation

Estimates noise-related quantities from syndrome
observations and generates information for adaptive
control and decoder-weight updates.

The estimator remains subject to the mathematical
identifiability limitations described in Section 3.

### 4.4 Layer 4: Co-Simulation Bridge

Connects software control, hardware abstraction
and RTL-oriented decoder interfaces.

Software and emulation results must be distinguished
from physical hardware execution.

### 4.5 Layer 5: Fast RTL Decoder

Implements fixed-point belief-propagation decoding
with an OSD-0 component and buffered weight updates.

The fast decoding path operates using active
weights while the slow loop prepares subsequent
parameter updates.

Evidence: E001, E018, E019.

Candidate figures: F001, F005.

## 5. Experimental Methodology

The consolidated evaluation includes:

- Static decoding baselines.
- Adaptive estimator-only configurations.
- Recurrent reinforcement-learning control.
- Correlated-pair hotspot scenarios.
- Matched single-qubit hotspot scenarios.
- Labeled calibration experiments.
- Burst-duration and commit-delay experiments.
- Full-system RTL simulation trajectories.
- Independent reference-model comparisons.

Logical error rate is the principal performance
metric.

Relative logical error reduction is defined as:

$$
R=100\frac{LER_{\mathrm{static}}-LER_{\mathrm{adaptive}}}
{LER_{\mathrm{static}}}.
$$

Positive values indicate improvement over static
decoding and negative values indicate degradation.

Reported confidence intervals are retained from
the corresponding source experiments.

Training, calibration and testing partitions must
be documented separately for each experiment.

## 6. Results

### 6.1 Full-System Closed-Loop Evaluation

The F10 experiment reported the following results:

| Metric | Result |
|---|---:|
| Paired trajectories | 24 |
| Static LER | 0.06712 |
| AVID LER | 0.05558 |
| Relative reduction | 17.19% |
| 95% confidence interval | 13.21%-20.99% |

The comparison against the memoryless baseline
reported a 16.42% relative reduction.

Evidence: E010, E013.

Candidate figure: F006.

### 6.2 Independent F10 Reproduction

Independent evaluation reported:

| Seed configuration | Relative LER reduction |
|---|---:|
| Original seeds 2030-2053 | 17.19% |
| Fresh seeds 2060-2083 | 12.24% |

The fresh-seed reduction had a reported 95%
confidence interval of 8.69%-16.09%.

These results support improvement within the
evaluated favourable noise regime.

They do not establish universal generalization.

Evidence: E011, E012.

### 6.3 Matched Hotspot Evaluation

Task 25 reported:

| Scenario | Static LER | Adaptive LER | Relative change |
|---|---:|---:|---:|
| Correlated pair | 0.0887 | 0.0458 | -48.4% |
| Single qubit | 0.0328 | 0.0927 | +182.4% |

Negative change denotes lower logical error rate.
Positive change denotes higher logical error rate.

Independent validation of the latest daemon
reported a 49.6% reduction for the matched
correlated-pair scenario and a 200.5% increase
for the matched single-qubit scenario.

These results demonstrate that adaptive performance
depends on the underlying noise mechanism and
the assumptions used in decoder-weight projection.

Evidence: E006, E007, E008, E009.

Candidate figure: F016.

### 6.4 Calibration-Assisted Estimation

Independent reference-model experiments reported
that 256 labeled rounds out of 4096 reduced the
worst-case excess logical error above the reference
optimum from 7.09 to 0.79 percentage points.

A separate held-out daemon evaluation reported
a 66.6% reduction relative to the labels-off
estimator-only configuration.

Residual performance loss relative to static
decoding remained.

Calibration therefore provides useful additional
information but does not establish complete
resolution of all operational limitations.

Evidence: E015, E016.

Candidate figure: F017.

### 6.5 Reinforcement-Learning Contribution

The independent latest-build comparison reported
similar performance for the recurrent controller
and estimator-only adaptive configuration.

The available results do not establish a distinct
performance advantage attributable to reinforcement
learning alone.

Additional controlled ablation experiments are
required.

Evidence: E017.

### 6.6 RTL Verification and Timing

The original manuscript reports cycle-derived
service latencies of 88 ns for K=3 Mode 1 and
136 ns for K=5 Mode 2 at a nominal 250 MHz clock.

Separate Task 23 Layer 5 verification reported:

- 200 of 200 canonical tests passed.
- 8 of 8 verification gates passed.
- 617521 RTL simulation cycles.

These are simulation-based verification results.

They must not be described as measured physical
FPGA timing or board-level performance.

Evidence: E018, E019, E020.

Candidate figure: F005.

### 6.7 Distance Scaling

The distance-5 investigation includes local-cluster
experiments.

The evaluated configurations do not establish
full distance-5 circuit-level integration or
general spacetime decoding performance.

Evidence: E023.

Candidate figure: F007.

## 7. Independent Validation and Failure Modes

### 7.1 Syndrome Aliasing

Matched noise mechanisms can produce identical
syndrome histograms but different logical-class
probabilities.

A projection rule favouring correlated pairs
can therefore improve one scenario while degrading
another observationally equivalent scenario.

### 7.2 Scheduler Commit Starvation

Independent validation identified conditions
under which the stock scheduler does not commit
updated weights when the commit delay exceeds
the observation window.

This can eliminate the expected adaptive benefit.

Proposed scheduler modifications require further
controlled verification.

Evidence: E021.

### 7.3 Replay Ground Truth

Replay-based accuracy evaluation requires verified
ground-truth correspondence.

The identified replay scoring limitation prevents
unsupported replay accuracy claims.

Evidence: E022.

## 8. Reproducibility and Artifact Verification

The consolidation process examined publication
artifacts associated with frozen Git commit:

a6f930b7d441f748361c20ae6855b6c0194df117

Six publication PDF hashes and two frozen JSON
hashes matched the documented publication manifest.

Comparison of the frozen JSON artifacts against
current working files identified:

- 67 negligible numerical differences.
- 7 timing differences.
- Zero significant non-timing numerical differences.
- Zero structural, type or categorical changes.

The numerical comparison used relative tolerance
1e-9 and absolute tolerance 1e-12.

The BM4 latency ranges were:

- Frozen: 6.423-6.631 ms.
- Current: 1.037-1.597 ms.

Both ranges satisfy the reported 10 ms deadline.

The cause of the timing difference remains
unverified and must not be interpreted as an
algorithmic speedup.

Artifact identity verification does not establish
full independent experimental reproducibility.

## 9. Discussion

The consolidated evidence indicates that adaptive
decoding can improve logical error suppression
under evaluated correlated-noise conditions.

However, the mathematical and independent
experimental findings demonstrate that the
benefit is conditional.

Syndrome-only observations cannot uniquely resolve
all underlying physical noise mechanisms.

Calibration can reduce ambiguity by providing
additional logical information, but its cost,
residual error and operational integration must
be evaluated.

The observed similarity between recurrent control
and estimator-only adaptation also motivates
further investigation of the controller's
independent contribution.

## 10. Limitations

The following limitations remain relevant:

1. Incomplete noise-parameter identifiability.
2. Adverse matched single-qubit performance.
3. Scheduler sensitivity to commit delay.
4. Unverified replay ground-truth correspondence.
5. Absence of established physical FPGA validation.
6. Incomplete training and testing provenance.
7. Calibration overhead and residual error.
8. Toolchain and execution-environment discrepancies.
9. Incomplete immutable raw-data links.
10. Restricted distance-5 experimental scope.
11. Pending reviewer and supervisor approvals.

The consolidated issue tracker contains detailed
corrective actions and proposed publication gates.

## 11. Conclusion

AVID provides a dual-timescale framework for
investigating adaptive quantum error correction
under non-stationary and spatially correlated noise.

The reported simulation results demonstrate
conditional logical error suppression benefits.

Independent validation confirms favourable-regime
improvements while identifying important adverse
cases associated with syndrome ambiguity,
projection assumptions and delayed weight updates.

Future work should prioritize calibration-aware
evaluation, scheduler verification, controlled
ablation studies, complete artifact traceability
and physical hardware validation.

The current evidence supports a qualified
simulation-based research contribution rather
than a universal adaptive-decoding or physical
hardware performance claim.

## Data and Code Availability

The evidence ledger, figure ledger, reproducibility
manifest and artifact discrepancy report accompany
this consolidated draft.

Final repository links, immutable run identifiers,
execution commands and artifact permissions remain
subject to verification and approval.

## Author Contributions

Pending confirmation and supervisor approval.

## Acknowledgements

Pending confirmation and supervisor approval.

## References

Bibliography file: ../04_references/references.bib

Reference register: ../04_references/reference_list.csv

Full citation metadata and internal source
permissions remain pending.

## Internal Review Status

This document is a consolidated research draft.

Evidence-to-claim review: PENDING.
Scientific approval: PENDING.
Full reproducibility: PENDING.
Publication approval: PENDING.
