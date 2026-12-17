# AVID Weekly Consolidated Technical Report

## Integration Sprint: 14–18 December 2026

Project: Adaptive Variational Inference Decoder (AVID)

Branch: task18-final-handover

Status: Local consolidation completed; final acceptance pending.

## 1. Objective

Consolidate the implementation, calibration, dataset,
machine-learning evaluation, verification evidence,
manuscript updates and final handover documentation.

## 2. Task-wise Progress

### 14 December — Common Implementation Baseline

- Archived pipeline tests: 5/5 passed.
- Archived verification checks: 35/35 passed.
- Fresh C++ baseline: 7/7 passed.
- Mathematical oracle tests: 30/30 passed.
- Native RTL and calibration verification performed.
- Calibration regression test passed after rebuilding.
- Team baseline approval remains pending.

### 15 December — Integrated Calibration

- 72 integrated calibration experiments.
- 294912 RTL transactions.
- 1236 epoch trace records.
- 72/72 runtime trace consistency checks passed.
- Scenario-specific calibration improvement observed.
- Matched-single regression and calibration provenance
  limitations retained.

### 16 December — Dataset V1

- 344064 records generated across 84 trajectories.
- 688128 error channels locally validated.
- Training: 229376 records.
- Validation: 49152 records.
- Test: 49152 records.
- Held-out: 16384 records.
- Ground truth separated from ordinary inference inputs.
- Independent dataset validation pending.

### 17 December — ML Training and Benchmarking

Initial supervised models and integrated decoder
comparisons were evaluated.

| Supervised model | Test joint error | Held-out joint error |
|---|---:|---:|
| Majority | 6.5735% | 15.9607% |
| Syndrome lookup | 5.2165% | 19.9646% |
| Logistic regression | 5.2226% | 19.9768% |
| MLP | 5.2653% | 19.7388% |

Non-majority models did not outperform the majority
baseline on the held-out partition.

Integrated benchmarking comprised 64 experiments
and 262144 runtime rounds.

| Controller | Test Z LER | Held-out Z LER |
|---|---:|---:|
| Static | 5.6010% | 14.6667% |
| Estimator | 4.0649% | 6.7200% |
| R2D2 | 3.8778% | 6.4392% |
| Calibrated R2D2 | 5.7210% | 10.8582% |

R2D2 reduced observed Z LER relative to static decoding
by approximately 30.77% on test and 56.10% on held-out.

The held-out advantage over the estimator remained
statistically inconclusive.

Calibration regression was observed under the Task17
protocol. This does not establish universal calibration
failure.

### 18 December — Final Verification and Handover

- 597/597 committed artifacts verified.
- 118/118 numerical reconciliation checks passed.
- 426/426 original registered artifacts accounted for.
- 83 external artifacts recovered and archived.
- Archive member verification passed.
- 25/25 V2 figures match the RC results snapshot.
- Four historical figure differences traced.
- Central source register expanded to 31 sources.
- Evidence ledger expanded to 69 entries.
- Issue tracker expanded to 45 issues.
- Decision register expanded to 34 decisions.
- Six new manuscript subsections integrated.

## 3. Repository Provenance

RC tag: AVID_UNIFIED_RC_2026-12-11

Code revision: 818db2c

Results archive: dbe08b9

Task16 commit: ba873d9

Task17 commit: a292337

Task18 submission commit: Pending.

## 4. Outstanding Scientific Limitations

- Independent final dataset validation pending.
- Independent end-to-end reproduction pending.
- Historical independent publication-gate failure unresolved.
- Supervised held-out generalization limitation.
- Integrated calibration regression.
- Held-out R2D2 versus estimator comparison inconclusive.
- Scientific figure approval pending.
- Physical FPGA and post-route validation not established.
- External archive distribution and durable storage pending.

## 5. Final Assessment

Local artifact integrity, numerical reconciliation and
documentation consolidation have been completed.

These checks do not establish independent reproduction,
universal decoder superiority or physical hardware validation.

Final scientific acceptance and release approval remain
subject to independent verification and supervisor review.
