# Fresh Technical Verification

Execution date: 13 December 2026
Target task: 14 December 2026
Branch: manuscript-consolidation

## Environment

Python: 3.14.2
Pytest: 9.2.0
Platform: Linux

## Logical-Coset Oracle

Test:
tests/unit/test_coset_oracle.py

Total tests: 30
Passed: 30
Failed: 0
Duration: 2.22 seconds
Status: PASS

Verified:
- Exact DP versus brute-force computation.
- Probability normalization.
- 32 logical coset classes.
- Matched syndrome ambiguity.
- Committed fixture consistency.
- Independent mathematical comparisons.

## Frozen Binary Calibration Rules

Test:
tests/test_frozen_binary_calibration_rules.py

Total tests: 1
Passed: 0
Failed: 1
Duration: 9.86 seconds

Error:
KeyError: 'calibration'

Failure location: line 85

Status: FAIL
Root cause: PENDING

Potential binary and source compatibility requires investigation.

## Scope

These are fresh working-tree test results.
Clean frozen-RC reproduction is not yet established.
Historical publication-gate failure remains unidentified.
Physical FPGA validation is not claimed.
