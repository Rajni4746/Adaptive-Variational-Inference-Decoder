# Dataset V1 Limitations

## Scientific Scope

- Dataset version: 1.0-candidate.
- Only code distance 3 is evaluated.
- Readout flip probability is zero.
- Dropout probability is zero.
- Calibration labels are disabled.
- Results do not establish generalization to other
  code distances or physical noise conditions.

## Reference Label Limitations

- Reference corrections are offline coset representatives.
- Correction targets are ground-truth-assisted.
- Ground-truth labels must not be inference inputs.
- Reference correction consistency does not establish
  trained decoder performance.

## Evaluation Limitations

- Pilot and full datasets reuse some trajectory seeds.
- Pilot data is not an independent evaluation dataset.
- Model-training leakage verification is pending.
- Held-out evaluation performance is not yet measured.
- Independent scientific verification is pending.

## Reproducibility Limitations

- Full deterministic regeneration is not yet verified.
- Generator source remains untracked in Git.
- Artifact hashes verify integrity, not scientific validity.
- Large dataset files require approved storage.

## Approval Status

Internal dataset validation: PASS.
Independent verification: PENDING.
Supervisor approval: PENDING.
