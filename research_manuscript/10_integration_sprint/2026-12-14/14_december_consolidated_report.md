# AVID - 14 December Consolidated Technical Report

Project: Adaptive Variational Inference Decoder
Target date: 14 December 2026
Status: PREPARED FOR TEAM AND SUPERVISOR REVIEW

## 1. Objective

Establish a common executable baseline and consolidate
technical reports, experimental evidence, integration
requirements and outstanding review decisions.

## 2. Proposed Common Repository Baseline

Repository:
Teraformer09/Adaptive-Variational-Inference-Decoder

Integration branch: AVID_EPJ_Patches

Release tag: AVID_UNIFIED_RC_2026-12-11

Code revision:
818db2c89851f87397ea00b8982c1240d94c84bc

Results archive revision:
dbe08b99bed8dfb78f9cac89eb0714a8929b9ee8

Local manuscript verification revision:
b15126a827623029a9dd4cd32dd99dd06320d2ac

Canonical baseline approval: PENDING.

## 3. Technical Report Consolidation

### Tirtha - SRC020

- Five-layer implementation documented.
- R2D2 V2 uses an 82-dimensional observation.
- Code and results revisions distinguished.
- Native software and RTL interfaces documented.
- Implementation limitations retained.

### Dhaya - SRC021

- Exact 32-state logical-coset oracle verified.
- Matched single and pair ambiguity documented.
- Syndrome-only identifiability rank: 9/21.
- Rule A and calibration fixtures available.
- Reported tests: 170 passed, 3 skipped.
- Shared calibration record agreement pending.

### Sachin - SRC019

- Independent T1-T5 reproduction at 282d616.
- All five pipeline tests reported PASS.
- Fresh-seed checks: 40/40 PASS.
- Published record parity: 870 identical records.
- Scheduler and replay fixes verified in tested cases.
- Independent full publication gate remains failed.

## 4. Local Technical Verification

| Verification | Result |
|---|---|
| Native software build | PASS |
| C++ baseline tests | 7/7 PASS |
| Logical-coset oracle | 30/30 PASS |
| R2D2 82-D runtime | PASS |
| Checkpoint size | 310720 bytes |
| Checkpoint hash | MATCH |
| Native Verilator RTL build | PASS |
| RTL reference mismatches | 0 |
| Calibration rules retest | 1/1 PASS |

Checkpoint SHA256:
4ac023567ee12819a8a2ebf62587614c938853692fe8c801c1f50a8aa45da8da

Local verification used the manuscript working tree.
It is not a complete independent clean-RC reproduction.

## 5. Independent Publication Gate Discrepancy

Revision: 818db2c

Final stage: 78 passed, 1 failed.

Failed test: Noise-estimation proposition.

Identifiable parameters:
19 independently identified versus 12 archived.

Additional reported bias: -0.0307.
Absolute acceptance limit: 0.025.

Reported cause: Numerical sensitivity near the
identifiability threshold.

Exact numerical reconciliation remains pending.

Related issue: I027
Related decision: D016

## 6. Local Calibration Output Failure

Initial result: KeyError calibration.

Fresh daemon and native RTL bridge rebuilt.

Retest: 1/1 PASS.

Stale binary explanation is supported but the sole
cause was not independently isolated.

Related issue: I032
Related decision: D021

## 7. Consolidated Registers

| Register | Records |
|---|---:|
| Repository baseline | 9 |
| Experiments | 23 |
| Technical issues | 32 |
| Open issues | 17 |
| Partially addressed issues | 15 |
| Supervisor decisions | 21 |

Archived pipeline checks: 35/35 PASS.
Latest independent fresh-seed checks: 40/40 PASS.

These are separate evidence collections.

## 8. Outstanding Responsibilities

Tirtha:
Confirm canonical baseline and five-layer interfaces.

Dhaya:
Confirm calibration semantics and shared record format.

Sachin:
Reconcile independent publication-gate discrepancy
and provide direct raw-output comparison.

Dr. Ranjini:
Coordinate review, confirm issue ownership and record
actual supervisor decisions.

Issue owners are proposed, not formally approved.

## 9. Limitations

- Syndrome-only identifiability remains limited.
- Hot-single regression is not universally eliminated.
- Independent publication-gate discrepancy remains open.
- Final calibration record agreement is pending.
- Physical FPGA and post-route validation are not claimed.
- External source PDFs are not stored in this repository.
- External PDF hashes have not been recorded.

## 10. Conclusion

The 14 December consolidation package is prepared
for technical and supervisor review.

A locally executable baseline has been demonstrated.

Final team agreement on the common baseline,
integration specification and calibration record
format remains pending.

No final publication or supervisor approval is claimed.
