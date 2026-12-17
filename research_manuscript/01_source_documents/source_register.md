# AVID Research Manuscript - Source Register

## Objective

Consolidate scientific evidence, figures, references,
technical discrepancies and reproducibility artifacts
for the AVID research manuscript.

## Source Documents

| Source ID | Document | Contribution |
|---|---|---|
| SRC001 | tirtha.pdf | Main manuscript and five-layer AVID architecture |
| SRC002 | Dhaya.pdf | Syndrome ambiguity and logical-coset analysis |
| SRC003 | Sachin.pdf | Independent verification and mathematical analysis |
| SRC004 | AVID_Sachin_Validation_Report(1).pdf | Independent validation and held-out experiments |
| SRC005 | AVID_Task_20_to_29_Dr_Jain_Handover_by Rajni.docx | Task status, integration audit and pending issues |
| SRC006 | Riverlane - QEC Report 2026.pdf | External research and industry background |

| SRC007 | latest_v2_evidence/publication_gate.md | V2 publication gate and RTL verification |
| SRC008 | latest_v2_evidence/statistical_acceptance.md | S1-S8 statistical acceptance and confirmatory results |
| SRC009 | latest_v2_evidence/independent_recheck.md | Independent 6600-run recheck and scheduler limitations |
| SRC010 | latest_v2_evidence/limitations.md | Mandatory V2 scientific and hardware scope boundaries |
| SRC011 | latest_v2_evidence/task26_results.md | Version-specific results and statistical methodology |

| SRC012 | latest_v2_evidence/t1_verdict.json | Alias trap verification |
| SRC013 | latest_v2_evidence/t2_verdict.json | Scheduler delay verification |
| SRC014 | latest_v2_evidence/t3_verdict.json | Calibration verification |
| SRC015 | latest_v2_evidence/t5_verdict.json | RTL invariant verification |
| SRC016 | latest_v2_evidence/long_horizon_soak_summary.json | Long-horizon simulation |
| SRC017 | latest_v2_evidence/final_run_manifest.json | Archived run provenance |

## Evidence Classification

- Mathematical evidence
- Simulation evidence
- Independent validation
- RTL verification
- Internal project documentation
- External literature

## Important Restrictions

- Simulation results must not be presented as physical hardware results.
- Positive and adverse results must both be retained.
- Every scientific claim must be linked to supporting evidence.
- Missing evidence must be recorded in the issue tracker.
- Final publication requires reviewer approval.


## Latest V2 Source Provenance

Snapshot commit: `55cd8a437b7611155b8f2f10e42a8dba4bf7ebac`

| Source ID | Original Repository Path | SHA-256 |
|---|---|---|
| SRC007 | `V2-logs/logs/AVID_Publication_Gate_Report.md` | `d8693d1dc436198b60a24f09cc6d7d7d22a090470fd072c01c2bff7737eda652` |
| SRC008 | `V2-logs/logs/AVID_Statistical_Acceptance_Report.md` | `25d6b84a6a8e43202dc7c037dcf5bbc9b7dea495872b94600e5687f1b9e3c091` |
| SRC009 | `verification/sachin/roadmap/reverify/HEAD_RECHECK_2026-12-08.md` | `f00e307b2687585d037e4f62bd94eb1f8e19baf7787d6a0f9e9236ad37331881` |
| SRC010 | `publication/limitations/limitations_ledger.md` | `16c6562a20c7333600706c488a7b9ea129871b9603fc419e65ee6453c6cf7ecb` |
| SRC011 | `reports/task26/results_summary.md` | `1b6791dc4138f5a1eeacaf2efd4219b8c56fbd2c350b540ea05e2aa4bbf4404c` |

All five snapshots were verified byte-for-byte against
the specified Git commit.

Source identity verification does not constitute
independent scientific reproduction.

The earlier evidence remains preserved.
Version-specific claims require reconciliation.


## Additional JSON Source Provenance

Snapshot commit: `55cd8a437b7611155b8f2f10e42a8dba4bf7ebac`

| Source ID | Repository Path | SHA-256 |
|---|---|---|
| SRC012 | `V2-logs/logs/sachin_t1_verdict.json` | `290e70d75830a7f1671e9b94cc4c12aa7dace2fa2a01e138b447c1148beacc5e` |
| SRC013 | `V2-logs/logs/sachin_t2_verdict.json` | `ab1ad97513387b38c1572c7d4aca05ba850f183be7deacb1cc6afee33f04d74e` |
| SRC014 | `V2-logs/logs/sachin_t3_verdict.json` | `2a9ec2f8dc8c0d9af6cf10c88a0c12a6f48e56b86645dcdbbb5f40930097cd39` |
| SRC015 | `V2-logs/logs/sachin_t5_verdict.json` | `d40c620c1ea9b5ad0095a714f49275602fe7dae94c5ce444074abb1bb8b4eb97` |
| SRC016 | `V2-logs/logs/long_horizon_soak_summary.json` | `3d7d26f694e4a53108d8c7185d05d3efcd3943ff7bdec0497588a80790b3ae99` |
| SRC017 | `V2-logs/logs/final_run_manifest.json` | `07e056737f88c886d033b2cb383cdb4b9bdd73235acf37deef13549310dd5509` |

## 14 December Integration Evidence

| Source ID | Document | Contribution |
|---|---|---|
| SRC018 | latest_v2_evidence/t4_verdict.json | Replay truth-scoring and invalid-label rejection |

### SRC018 Frozen Provenance

- RC tag: AVID_UNIFIED_RC_2026-12-11
- Results commit: dbe08b99bed8dfb78f9cac89eb0714a8929b9ee8
- Original path: V2-logs/logs/sachin_t4_verdict.json
- SHA-256: 234c8aa74f460b5f5d9a5de631e0cf665e4ddc42aef7dbc3d0aa01accbd93671
- Archived verdict: PASS
- Local and frozen artifact hashes: MATCH
- Fresh independent reproduction: PENDING

All five archived pipeline verdicts are now available.
Archived acceptance does not establish fresh independent reproduction.

## Latest Sprint Reports — 11–12 December 2026

### SRC019 — Sachin Independent Reproduction Report
File: AVID_Sachin_Sprint_Report_5-11Dec.pdf
Date: 12 December 2026
Reproduction revision: 282d616
Publication gate revision: 818db2c
Evidence: T1-T5 PASS, 40/40 fresh-seed checks,
870 byte-identical published records.
Independent full publication gate: FAIL.
Source availability: Externally supplied PDF.
Repository PDF copy: Not stored.

### SRC020 — Final Implementation and Patch Evidence
File: AVID-Dec-11_Report - Final Patch References.pdf
Date: 11 December 2026
Branch: AVID_EPJ_Patches
Code revision: 818db2c
Results archive: dbe08b9
Evidence: Five-layer implementation, interface
contracts, applied patches and limitations.
Source availability: Externally supplied PDF.
Repository PDF copy: Not stored.

### SRC021 — Dhaya Oracle and Calibration Report
File: G2_and_Calibiration.pdf
Date: 12 December 2026
Branch: coset-oracle
Revision: 93d5ed9
Evidence: 32-state oracle, G2 cross-check,
calibration rules and data isolation.
Unit tests: 170 passed, 3 skipped.
Source availability: Externally supplied PDF.
Repository PDF copy: Not stored.

PDF hashes: Not recorded in the repository.

## Integrated Calibration Evidence — Task 15

### SRC022 — Local Integrated Calibration Experiments

Execution date: 14 December 2026
Scheduled task: 15 December 2026
Branch: manuscript-consolidation

Evidence directory:
research_manuscript/10_integration_sprint/2026-12-15/

Primary artifacts:
- fresh_experiments/integrated_run_results.csv
- fresh_experiments/integrated_performance_summary.csv
- fresh_experiments/runtime_trace_validation.csv
- fresh_experiments/full_results/manifest.json

Results: 72 experiments, 294912 RTL transactions,
1236 epoch trace records and 72/72 trace consistency checks.

Independent acceptance: PENDING.

### SRC023 — Archived Calibration Rule Comparison

Source: docs/calibration/results/rule_comparison_full.csv

Evidence: Mathematical comparison of calibration rules
across 16 fixtures and multiple label budgets.

Selected records: 96 at 256 and 512 labels.

### SRC024 — Archived Calibration Budget Analysis

Source:
research_tests/results/processed/calibration_budget_analysis.json

Experiment: EXP-05
Evidence: Six calibration budgets, LER and elapsed time.

Archived evidence is separate from the fresh integrated
runtime experiments.

## 16–18 December Integration and Handover Evidence

### SRC025 — Dataset V1 Generation and Validation

Commit: ba873d93f58e76e81bf89010713d29d01665119b
Directory: research_manuscript/10_integration_sprint/2026-12-16/
Primary report: 16_december_consolidated_report.md

Evidence: 344064 records across 84 trajectories,
trajectory-disjoint partitions and 688128 error-channel checks.

Independent validation: PENDING.

### SRC026 — Supervised ML Decoder Evaluation

Commit: a292337b240d724dd53d4ff4ad9d68e4a12ac325
Directory: research_manuscript/10_integration_sprint/2026-12-17/
Primary artifact: results/supervised_final_comparison.csv

Evidence: Majority, syndrome lookup, logistic regression
and MLP classification comparisons.

Held-out generalization limitation retained.

### SRC027 — Integrated Decoder Benchmarking

Commit: a292337b240d724dd53d4ff4ad9d68e4a12ac325
Primary artifacts:
- results/decoder_comparison.csv
- results/integrated_paired_comparison.csv

Evidence: 64 experiments and 262144 runtime rounds.
Independent reproduction: PENDING.

### SRC028 — Bayes Reference and Uncertainty Analysis

Directory: research_manuscript/10_integration_sprint/2026-12-17/
Primary artifacts:
- results/bayes_floor_comparison.csv
- results/uncertainty_label_analysis.csv

Privileged simulation reference; not a deployable decoder.

### SRC029 — Final Artifact Integrity and Recovery

Directory: research_manuscript/10_integration_sprint/2026-12-18/

Evidence:
- 597/597 committed artifacts verified.
- 426/426 original registered artifacts accounted for.
- 83 externally stored artifacts packaged and verified.

Archive distribution approval: PENDING.

### SRC030 — Final Numerical Reconciliation

Primary artifact: experimental_reconciliation_checks.csv

Result: 118/118 numerical checks passed.
Independent experimental reproduction was not performed.

### SRC031 — Final Figure Provenance

Primary artifact: final_figure_handover_register.csv

Result: 25/25 V2 figures match RC archive dbe08b9.
Historical figure versions retained in provenance records.
Scientific and publication approval: PENDING.
