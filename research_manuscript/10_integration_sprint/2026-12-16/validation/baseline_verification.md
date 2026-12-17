# Task 16 - Baseline Verification

Date: 16 December 2026
Branch: manuscript-consolidation
Baseline commit: 8d2aaa5
Python: 3.14.2
Pytest: 9.2.0

## Fresh Test Results

| Test Suite | Passed | Failed | Duration |
|---|---:|---:|---:|
| Exact coset oracle | 30 | 0 | 7.94 s |
| Syndrome generation | 1 | 0 | 0.25 s |
| Dataset provenance | 1 | 0 | 1.22 s |
| Stimulus and noise | 3 | 0 | 1.15 s |
| Total | 35 | 0 | 10.56 s |

## Verified Properties

- Exact DP and brute-force agreement.
- Logical probability normalization.
- Distance-3 logical-coset classification.
- Ambiguous syndrome preservation.
- Syndrome parity-check consistency.
- Deterministic trajectory generation.
- Seed-based provenance reproducibility.
- Existing partition isolation checks.

## Limitations

These tests verify existing repository modules.
The new Task 16 dataset has not yet been generated
or independently validated.

Baseline verification: PASS.
Dataset-specific verification: PENDING.
Independent scientific approval: PENDING.
