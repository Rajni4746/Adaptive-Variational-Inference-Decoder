# AVID Reproducibility Handover

## 1. Baseline

Task18 source baseline: a292337

RC code revision: 818db2c

RC results revision: dbe08b9

## 2. External Archive

Archive: avid_dataset_and_stimuli.tar.gz

Members: 83

Size: 9766368 bytes

SHA256:
fdf8bb01bf09d582fe517ef30213f01319d184be995f474dece09ee4766d91f5

Local storage:
/workspaces/avid-handover-artifacts/

Archive contains three full dataset CSV files and
80 benchmark stimulus and truth artifacts.

All archive members were checked against their original
registered hashes and sizes.

Distribution and durable storage approval: PENDING.

## 3. Verification Records

- weekly_artifact_summary.csv
- final_artifact_register.csv
- final_artifact_availability.csv
- external_archive_manifest.csv
- experimental_reconciliation_checks.csv
- recomputed_decoder_comparison.csv
- final_figure_handover_register.csv
- final_evidence_register.csv
- final_verification_matrix.csv

## 4. Local Numerical Reconciliation

From the repository root:

    python3 research_manuscript/10_integration_sprint/2026-12-18/scripts/reconcile_experimental_results.py

Expected result: 118/118 checks passed.

This command reconciles stored experimental results.
It does not independently regenerate the experiments.

## 5. Independent Reproduction Requirements

- Obtain approved access to the complete artifact archive.
- Verify archive and individual artifact SHA256 hashes.
- Restore artifacts under their documented task directories.
- Confirm executable baseline and dependencies.
- Follow the Task16 and Task17 generation and execution scripts.
- Reproduce the principal experiments independently.
- Compare raw outputs, metrics and manifests.
- Submit a final independent verification assessment.

A complete independently tested one-command experimental
reproduction workflow has not yet been established here.

## 6. Handover Limitations

Local integrity checks are not independent reproduction.

The external archive must be transferred to approved durable
storage before the package is considered fully distributed.

Final scientific and release approval remain pending.
