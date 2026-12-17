# AVID Reproducibility Manifest

## Objective

Maintain traceability between manuscript claims,
experimental results and immutable Git artifacts.

## Verified Evidence

- Six publication PDF hashes match the documented manifest.
- Two frozen JSON hashes match the documented manifest.
- Frozen publication commit: a6f930b.
- Frozen JSON artifacts are recoverable through Git.

## Numerical Reconciliation

- Group F: 59 negligible numerical differences.
- BM3/BM4: 8 negligible numerical differences.
- BM3/BM4: 7 timing differences.
- No significant non-timing numerical differences.
- Relative tolerance: 1e-9.
- Absolute tolerance: 1e-12.

## Remaining Requirements

- Record experiment-specific random seeds.
- Record software and compiler versions.
- Establish training and test partitions.
- Record execution commands and dependencies.
- Verify timing environment.
- Complete independent experimental reruns.
- Obtain reviewer approval.

## Artifact Policy

Frozen publication artifacts must remain unchanged.
Current working artifacts must be tracked separately.
Hash verification does not establish full experimental
reproducibility or physical hardware validation.

## Status

Frozen artifact identity: VERIFIED.
Numerical reconciliation: COMPLETED within tolerance.
Full experimental reproducibility: PENDING.
Publication approval: PENDING.
