# AVID Pipeline Verification Summary

Target date: 14 December 2026

## Archived Pipeline Results

| Test | Source | Verdict | Checks |
|---|---|---|---|
| T1 | SRC012 | PASS | 8 |
| T2 | SRC013 | PASS | 9 |
| T3 | SRC014 | PASS | 8 |
| T4 | SRC018 | PASS | 4 |
| T5 | SRC015 | PASS | 6 |

Total: 5/5 tests and 35/35 checks passed.

## Publication Gate

| Revision | Stages | Modular Tests |
|---|---|---|
| 28de0ed | 13/13 PASS | 79 PASS |
| c0f4bc5 | 13/13 PASS | 79 PASS |
| d79a3e9 | 13/13 PASS | 79 PASS |
| fa4f937 | 13/13 PASS | 77 PASS |

Research publication gate: 6/6 PASS.

Historical failed gate: Noise-estimation proposition at 818db2c.
Reported cause: Numerical sensitivity near the identifiability threshold. Independent reconciliation pending.

## T4 Replay Verification

Measured static LER: 8.998%.
Exact LER: 8.828%.
Sample count: 81920.
Invalid zero-label rejection: 40/40.
Invalid sequence-number rejection: 40/40.
Frozen artifact hash: MATCH.

## Independent Recheck

Revision: 7899c4e.
Matching runs: 6600/6600.
Backend: daemon and C++ fallback bridge.
Native Verilator rebuild: NOT PERFORMED.

## Outstanding Limitations

Fresh independent reproduction: REPORTED PASS for T1-T5 at 282d616; direct raw-output reconciliation pending.
Scheduler defect resolution: Reported PASS in tested release cases.
Replay fix: Reported PASS in tested release cases; historical truth provenance remains limited.
Physical FPGA validation: NOT ESTABLISHED.
Supervisor approval: PENDING.

## Latest Independent Reproduction - SRC019

Reproduction revision: 282d616

| Test | Fresh checks | Result |
|---|---:|---|
| T1 | 8 | PASS |
| T2 | 14 | PASS |
| T3 | 8 | PASS |
| T4 | 4 | PASS |
| T5 | 6 | PASS |

Total: 40/40 fresh-seed checks passed.
Published records: 870 byte-identical matches.

Independent full publication gate at 818db2c: FAIL.
Final stage: 78 passed, 1 failed.
Identifiable parameters: 19 independent versus 12 archived.
Reported additional bias: -0.0307; absolute limit: 0.025.

Full publication-gate discrepancy remains unresolved.
The archived 35 checks and latest 40 checks are distinct.
