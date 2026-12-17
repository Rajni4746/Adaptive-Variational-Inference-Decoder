# Existing R2D2 V2 Architecture and Checkpoint Provenance

Date: 17 December 2026

## Architecture

| Parameter | Value |
|---|---:|
| Input dimension | 82 |
| Hidden dimension | 64 |
| Controller actions | 6 |
| Qubit gain outputs | 9 |
| Trainable parameters | 38672 |
| Normalization parameters | 164 |
| Serialized float64 values | 38836 |
| Binary size | 310720 bytes |

## Observation Contract

- Posterior means: 21 features
- Posterior log variances: 21 features
- X/Z syndrome histograms: 32 features
- Telemetry: 8 features

## Training Provenance

- Archived training updates: 240
- Batch size: 16
- Configuration update count: 280
- Initial archived loss: 0.187491
- Final archived loss: 0.014629

The configuration and executed update counts differ.
The checkpoint metadata and training entry point record 240.

These are archived training results, not fresh training results.

## Checkpoint

Path: checkpoints/v2/r2d2_v2_trained.bin

SHA-256:
4ac023567ee12819a8a2ebf62587614c938853692fe8c801c1f50a8aa45da8da

Binary fingerprint verification: PASS

The existing checkpoint was reused without modification.
The runtime V2 controller and action execution were verified.

## Limitations

- No fresh R2D2 retraining.
- Training-seed independence requires further verification.
- ONNX artifact equivalence was not independently verified.
- Independent checkpoint reproduction remains pending.
