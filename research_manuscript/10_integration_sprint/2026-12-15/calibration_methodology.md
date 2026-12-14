# Integrated Logical-Bit Calibration Methodology

## 1. Objective

Integrate logical-bit calibration into the AVID
adaptive quantum error correction pipeline.

## 2. Experimental Scope

- Distance-3 surface code.
- Code-capacity noise.
- Simulated logical labels.
- 16 syndrome states.
- 32 joint syndrome-logical states.
- 21 noise mechanism parameters.

## 3. Calibration Rules

### Rule A: hybrid_a

Uses an exact 32-state joint-DP likelihood.

Combines labelled 16x2 calibration counts
with unlabelled 16-bin syndrome window counts.

The fitted noise parameters are used for
decoder weight estimation.

### Rule B: veto

Uses a per-syndrome Wilson 95% upper-bound
veto for projection safety.

This is the default runtime calibration rule.

### Combined Rule: hybrid_ab

Combines Rule A likelihood fitting with
Rule B projection safety.

## 4. Mathematical Comparison Protocol

- Window size: 4096.
- Hotspot strength: 0.08.
- Lambda: 0.5.
- Repeats per condition: 100.
- Primary label budgets: 256 and 512.

The archived mathematical harness is distinct
from the integrated C++ and RTL experiment.

## 5. Integrated Runtime Protocol

- Controller: avid_r2d2.
- Seeds: 6111 through 6114.
- Window size: 256.
- Evaluation rounds: 4096.
- Runtime: C++ daemon and native Verilator bridge.

## 6. Acceptance Criteria

A mathematical rule is disqualified when
single-burst excess LER over static exceeds
0.10 percentage points at 512 labels.

Pair-error performance, wrong-alias intervals,
calibration overhead and pipeline compatibility
must also be evaluated.

## 7. Implementation Sources

- software/src/inference/avid_daemon.cpp
- docs/calibration/RULE_COMPARISON_PREREG.md
- tests/test_frozen_binary_calibration_rules.py
- research_tests/schemas/calibration_record.schema.json

## 8. Limitations

The evidence concerns simulated logical labels
and distance-3 code-capacity experiments.

Physical FPGA validation is not established.

Fresh integrated trace verification, timing
acceptance and supervisor approval remain pending.
