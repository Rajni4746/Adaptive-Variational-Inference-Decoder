# Ground-Truth Isolation Verification

## Verification Baseline

Branch: manuscript-consolidation
Starting commit: d915eff
Environment: Linux, Python 3.14.2, pytest 9.2.0

## Fresh Isolation Tests

Command:
python3 -m pytest tests/unit/test_isolation.py -v

Result: 7/7 PASS
Execution time: 10.40 seconds

Verified properties:

1. Oracle imports restricted to tests and scripts.
2. Unlabelled shots do not modify labelled counts.
3. Labels enter through explicit logical-bit inputs.
4. Readout parity is counted correctly.
5. Readout labels require valid logical support and shape.
6. Accumulator code has no truth-side object reference.
7. Posterior packets contain no truth or label fields.

## Sidecar Truth Scoring

Command:
python3 -m pytest tests/test_sidecar_truth_scoring.py -v

Result: 1/1 PASS
Execution time: 1.54 seconds

Verified sidecar truth scoring and fail-closed replay.

## Calibration Module Verification

Command:
python3 -m pytest research_tests/04_calibration/test_calibration_module.py -v

Result: 3/3 PASS
Execution time: 1.49 seconds

Verified:

- Calibration isolation, timeout and stale rejection.
- Calibration budget sweep and weight projection traceability.
- Daemon calibration enabled versus disabled.

## Source-Level Findings

The labelled calibration generator uses a dedicated
random-number stream.

Label readout errors use a separate random-number stream.

Bridge-4 pre-evaluation calibration uses another
dedicated random-number stream.

Simulated ground truth is used to generate calibration
observations. This must not be confused with unrestricted
ground-truth access by the decoder.

## Conclusion

Total fresh tests: 11
Passed: 11
Failed: 0

Isolation verification: PASS within tested scope.

Full-system leakage freedom, physical readout validation
and independent release acceptance are not established.
