# Dataset V1 Methodology

## Objective

Generate a reproducible candidate dataset for
controlled AVID model-development experiments.

## Generation Configuration

- Code distance: 3
- Dataset version: 1.0-candidate
- Pilot trajectories: 13
- Pilot records: 3328
- Full trajectories: 84
- Full records: 344064
- Full rounds per trajectory: 4096
- History window: 8 rounds
- Current round included in history: Yes

## Generation Process

1. Generate canonical stimulus trajectories.
2. Extract observed syndrome information.
3. Store ground-truth error masks separately.
4. Classify errors by syndrome and logical parity.
5. Select minimum-weight coset representatives.
6. Construct causal syndrome history windows.
7. Assign trajectory-level dataset partitions.
8. Generate artifact SHA-256 hashes.
9. Validate generated records.

## Basis Convention

X errors are classified using Engine Z.
Z errors are classified using Engine X.

The mapping was verified exhaustively over
512 error masks per basis.

## Validation

Pilot structural and scientific consistency: PASS.
Full dataset internal validation: PASS.

Independent scientific verification: PENDING.
Deterministic regeneration verification: PENDING.
