# Dataset V1 — Generation and Validation Report

## 1. Project Information

- Project: Adaptive Variational Inference Decoder (AVID)
- Task Date: 2026-12-16
- Branch: manuscript-consolidation
- Dataset Version: 1.0-candidate
- Repository Baseline: 8d2aaa558d555501500e11a2e1c3cbbccec6e6f3
- Generation Status: PASS
- Internal Validation Status: PASS
- Independent Verification: PENDING

## 2. Dataset Configuration

| Parameter | Value |
|---|---|
| Code distance | 3 |
| Total trajectories | 84 |
| Rounds per trajectory | 4096 |
| Total records | 344064 |
| Error channels | 688128 |
| History length | 8 |
| Current round included | Yes |
| Readout flip probability | 0.0 |
| Dropout probability | 0.0 |
| Calibration labels | Disabled |
| Correction type | Offline coset representative |

## 3. Dataset Distribution

| Partition | Trajectories | Records |
|---|---:|---:|
| Training | 56 | 229376 |
| Validation | 12 | 49152 |
| Testing | 12 | 49152 |
| Held-out | 4 | 16384 |
| Total | 84 | 344064 |

## 4. Noise Families

- Stationary
- Hot pair
- Abrupt switch
- Gradual drift
- Held-out pair 12_67

## 5. Basis Mapping Discrepancy

Initial pilot generation failed due to an X/Z
basis convention mismatch.

The canonical stimulus computes:

- X syndrome from Z error masks.
- Z syndrome from X error masks.

Exhaustive verification was performed over all
512 masks for each basis.

Results:

- Basis X: 512/512 PASS
- Basis Z: 512/512 PASS
- Total: 1024/1024 PASS

The dataset generator was corrected to use:

- X error classification: Engine Z
- Z error classification: Engine X

The failed pilot artifacts were archived.

## 6. Pilot Validation

- Trajectories: 13
- Records: 3328
- Error channels: 6656
- Structural validation: PASS
- Scientific consistency: PASS
- Partition and schema audit: PASS
- History verification: PASS
- SHA-256 verification: PASS

## 7. Full Dataset Validation

- Artifact integrity: PASS
- Generator hash: PASS
- Git HEAD alignment: PASS
- Manifest configuration: PASS
- Partition and seed isolation: PASS
- Correction class validation: PASS
- Observation schema isolation: PASS
- Record counts and unique IDs: PASS
- Cross-file alignment: PASS
- Trajectory consistency: PASS
- Syndrome consistency: PASS
- Logical label consistency: PASS
- Reference corrections: PASS
- Residual error checks: PASS
- History and temporal isolation: PASS
- Ideal readout configuration: PASS

Validated records: 344064

Validated trajectories: 84

Validated error channels: 688128

Overall internal validation: PASS

## 8. Evidence Artifacts

- scripts/generate_dataset_v1.py
- scripts/validate_dataset_v1.py
- dataset_v1/pilot/dataset_manifest.json
- dataset_v1/full/dataset_manifest.json
- full_dataset_validation.log

## 9. Limitations

- Independent scientific verification is pending.
- Validation uses the existing repository reference engine.
- Dataset assumes ideal readout conditions.
- Measurement errors and dropout are not evaluated.
- Calibration labels are disabled.
- Reference corrections are ground-truth-assisted
  offline coset representatives.
- Ground-truth information must not be used as
  inference-time input.
- Actual model-training leakage verification is pending.
- Pilot and full datasets reuse some trajectory seeds.
- Pilot data is not an independent evaluation dataset.
- Generator Git provenance remains incomplete
  until the source is tracked and reviewed.
- Full deterministic regeneration has not been verified.
- Large dataset files require an approved storage strategy.

## 10. Conclusion

Dataset V1 candidate generation and internal
validation completed successfully.

The dataset is available for subsequent controlled
model-development experiments, subject to independent
review and verification of the training pipeline.

Final approval: PENDING.
