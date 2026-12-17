# 16 December 2026 — Consolidated Technical Report

## 1. Project Information

- Project: Adaptive Variational Inference Decoder (AVID)
- Task: Dataset V1 Generation and Validation
- Branch: manuscript-consolidation
- Dataset version: 1.0-candidate
- Repository baseline: 8d2aaa558d555501500e11a2e1c3cbbccec6e6f3
- Local implementation: COMPLETED
- Internal validation: PASS
- Independent verification: PENDING
- Final approval: PENDING

## 2. Executive Summary

Dataset V1 candidate generation and internal
validation were completed successfully.

The full dataset contains 344064 records across
84 trajectories, with 4096 rounds per trajectory.

All records and 688128 error channels passed
the implemented internal validation checks.

An additional verification confirmed consistency
of all 688128 stored correction class labels.

## 3. Dataset Distribution

| Partition | Trajectories | Records |
|---|---:|---:|
| Training | 56 | 229376 |
| Validation | 12 | 49152 |
| Testing | 12 | 49152 |
| Held-out | 4 | 16384 |
| Total | 84 | 344064 |

## 4. Dataset Configuration

- Code distance: 3
- History length: 8
- Current round included: Yes
- Readout flip probability: 0.0
- Dropout probability: 0.0
- Calibration labels: Disabled
- Correction type: Offline coset representative
- Full dataset size: approximately 176 MB

## 5. Technical Discrepancy Resolution

Initial pilot generation identified an X/Z
basis convention mismatch.

Exhaustive verification covered 1024 error masks
across both bases.

The generator mapping was corrected:

- X errors classified using Engine Z.
- Z errors classified using Engine X.

The failed pilot dataset was archived.

The corrected pilot generated 3328 records
across 13 trajectories.

Pilot internal validation: PASS.

## 6. Full Dataset Validation

| Verification | Status |
|---|---|
| Artifact SHA-256 integrity | PASS |
| Generator hash | PASS |
| Git HEAD alignment | PASS |
| Manifest configuration | PASS |
| Record count and uniqueness | PASS |
| Cross-file alignment | PASS |
| Trajectory consistency | PASS |
| Partition and seed isolation | PASS |
| Held-out family isolation | PASS |
| Observation schema isolation | PASS |
| Correction class verification | PASS |
| Syndrome consistency | PASS |
| Logical label consistency | PASS |
| Reference correction consistency | PASS |
| Residual error checks | PASS |
| History and temporal isolation | PASS |
| Ideal readout configuration | PASS |
| Stored class X labels | PASS |
| Stored class Z labels | PASS |

Validated records: 344064.
Validated trajectories: 84.
Validated error channels: 688128.
Validated stored class labels: 688128.

## 7. Evidence Verification

- Evidence register entries: 19
- Verified artifact hashes: 19
- Artifact hash mismatches: 0
- Evidence register verification: PASS

Primary evidence:

- full_dataset_validation.log
- class_label_validation.log
- dataset_evidence_register.csv
- dataset_v1/full/dataset_manifest.json

## 8. Documentation Deliverables

- dataset_v1_report.md
- dataset_methodology.md
- dataset_schema.md
- dataset_quality_report.md
- dataset_split_report.md
- dataset_limitations.md
- label_verification_report.md
- noise_scenario_register.csv
- dataset_evidence_register.csv
- 16_december_consolidated_report.md

## 9. Scientific Limitations

- Validation uses the repository reference engine.
- Independent scientific verification is pending.
- Full deterministic regeneration is pending.
- Only code distance 3 is evaluated.
- Readout errors and dropout are not evaluated.
- Calibration labels are disabled.
- Offline correction targets use ground-truth data.
- Ground-truth fields must not be inference inputs.
- Model-training leakage verification is pending.
- Pilot data is not an independent test dataset.
- Decoder performance has not been established.
- Generator Git provenance remains incomplete.
- Large artifacts require approved storage.

## 10. Final Status

Dataset generation: COMPLETED.
Internal validation: PASS.
Stored class label validation: PASS.
Evidence register verification: PASS.
Local documentation: COMPLETED.

Independent verification: PENDING.
Supervisor approval: PENDING.
Publication approval: PENDING.

Git commit, push and pull request: NOT PERFORMED.

Dataset V1 remains a validated internal candidate,
subject to independent review and approval.
