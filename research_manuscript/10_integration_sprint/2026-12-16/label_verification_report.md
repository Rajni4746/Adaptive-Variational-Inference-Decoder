# Dataset V1 Label Verification Report

## Verification Scope

- Pilot records: 3328
- Full records: 344064
- Full error channels: 688128
- Code distance: 3

## Basis Convention Verification

| Basis | Masks Verified | Status |
|---|---:|---|
| X | 512 | PASS |
| Z | 512 | PASS |
| Total | 1024 | PASS |

The canonical X syndrome corresponds to Z errors.
The canonical Z syndrome corresponds to X errors.

X errors use Engine Z for classification.
Z errors use Engine X for classification.

## Correction Classes

- X correction classes: 32
- Z correction classes: 32
- Equivalent patterns per class: 16
- Minimum-weight representative selection: PASS
- Exhaustive mask coverage: PASS

## Full Dataset Label Checks

| Check | Status |
|---|---|
| Syndrome consistency | PASS |
| Logical label consistency | PASS |
| Observation consistency | PASS |
| Reference correction consistency | PASS |
| Residual syndrome checks | PASS |
| Residual logical checks | PASS |
| Cross-file record alignment | PASS |

## Evidence

- scripts/validate_dataset_v1.py
- full_dataset_validation.log
- dataset_v1/full/correction_classes.json
- dataset_v1/full/truth_labels.csv
- dataset_v1/full/reference_corrections.csv

## Conclusion

Internal label consistency: PASS.

Validation uses the existing repository reference engine.
Independent scientific verification remains pending.
