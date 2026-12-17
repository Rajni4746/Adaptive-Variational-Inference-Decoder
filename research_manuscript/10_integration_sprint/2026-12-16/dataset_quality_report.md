# Dataset V1 Quality Report

## Dataset Coverage

| Metric | Result |
|---|---:|
| Pilot records | 3328 |
| Full records | 344064 |
| Full trajectories | 84 |
| Validated error channels | 688128 |
| Validation assertion failures | 0 |

## Quality Checks

| Check | Status |
|---|---|
| Artifact SHA-256 integrity | PASS |
| Generator hash | PASS |
| Git HEAD alignment | PASS |
| Manifest configuration | PASS |
| Unique record identifiers | PASS |
| Cross-file alignment | PASS |
| Trajectory consistency | PASS |
| Partition and seed isolation | PASS |
| Observation schema isolation | PASS |
| Syndrome consistency | PASS |
| Logical label consistency | PASS |
| Correction class validation | PASS |
| Reference correction consistency | PASS |
| Residual error checks | PASS |
| History and temporal isolation | PASS |
| Ideal readout configuration | PASS |

## Evidence

- full_dataset_validation.log
- dataset_v1/full/dataset_manifest.json
- scripts/validate_dataset_v1.py

## Overall Status

Internal dataset validation: PASS.

Independent verification: PENDING.

Model-level leakage verification: PENDING.
