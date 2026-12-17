# AVID Common Integration Specification

Target date: 14 December 2026
Status: DRAFT - TEAM APPROVAL PENDING

## 1. Proposed Common Baseline

Repository: Teraformer09/Adaptive-Variational-Inference-Decoder
Integration branch: AVID_EPJ_Patches
RC tag: AVID_UNIFIED_RC_2026-12-11

Code revision:
818db2c89851f87397ea00b8982c1240d94c84bc

Results revision:
dbe08b99bed8dfb78f9cac89eb0714a8929b9ee8

## 2. R2D2 Runtime Requirements

Input dimension: 82
Hidden dimension: 64
Action dimension: 6
Checkpoint size: 310720 bytes

Recorded checkpoint SHA256:
4ac023567ee12819a8a2ebf62587614c938853692fe8c801c1f50a8aa45da8da

Actual checkpoint binary verification: PASS - SHA256 and size matched frozen RC.
Fresh runtime demonstration: PASS - 82-dimensional R2D2 V2 self-test.

## 3. Proposed Five-Layer Interface Contracts

| Layer | Functional responsibility | Interface confirmation |
|---|---|---|
| L1 | Stimulus generation and exact mathematical oracles | PENDING |
| L2 | 82-dimensional R2D2 V2 controller | PENDING |
| L3 | Bayesian estimator, calibration and causal commit queue | PENDING |
| L4 | Co-simulation bridge and ARM/ARM64 QEMU guests | PENDING |
| L5 | Native 250 MHz nominal SystemVerilog RTL | PENDING |

Exact API signatures, packet layouts, tensor dimensions,
error handling and timing contracts require Tirtha confirmation.

## 4. Integration Requirements

- Preserve syndrome and logical-label semantics.
- Maintain checkpoint and runtime compatibility.
- Use verified logical-coset oracle fixtures.
- Reject invalid replay truth labels.
- Monitor scheduled and landed weight commits.
- Preserve deterministic fast-loop RTL execution.
- Record experiment and source revision identifiers.

## 5. Acceptance Requirements

- Approved canonical repository and revision.
- Verified checkpoint binary.
- Successful 82-dimensional runtime demonstration.
- Agreed five-layer interface specification.
- Agreed calibration record schema.
- Fresh independent reproduction of T1-T5.
- Historical failed publication gate investigation.

## 6. Responsibilities

Tirtha: baseline, runtime and interface confirmation.
Dhaya: logical-coset oracle and calibration semantics.
Sachin: independent reproduction and gate investigation.
Dr. Ranjini: consolidation, issue tracking and review coordination.

Assignments remain subject to team approval.

## 7. Verified Interface Evidence

Source: SRC020 and RC release documentation.

Online execution order: L1 -> L3 -> L2 -> L4 -> L5.

- L1: Syndrome packet generation and exact mathematical oracles.
- L3: Bayesian estimation, calibration and causal weight scheduling.
- L2: 82-dimensional R2D2 controller and configuration selection.
- L4: HAL, AF_UNIX JSON RPC and QEMU guest interfaces.
- L5: Q7.8 min-sum BP and OSD0 RTL decoder.

Local native software and Verilator smoke tests passed.
Final interface agreement remains pending team approval.
