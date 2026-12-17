# Dataset V1 Schema

Dataset version: 1.0-candidate

## observations.csv

Observed syndrome data and causal history.

Total columns: 14

| Index | Field |
|---:|---|
| 1 | record_id |
| 2 | trajectory_id |
| 3 | round_idx |
| 4 | timestamp_ns |
| 5 | code_distance |
| 6 | s_x |
| 7 | s_z |
| 8 | valid_x |
| 9 | valid_z |
| 10 | dropout_x |
| 11 | dropout_z |
| 12 | calibration_flag |
| 13 | history_x |
| 14 | history_z |

## truth_labels.csv

Ground-truth labels for supervised experiments.

Total columns: 11

| Index | Field |
|---:|---|
| 1 | record_id |
| 2 | err_x_mask |
| 3 | err_z_mask |
| 4 | clean_s_x |
| 5 | clean_s_z |
| 6 | logical_x |
| 7 | logical_z |
| 8 | readout_flip_x |
| 9 | readout_flip_z |
| 10 | true_theta_x_21 |
| 11 | true_theta_z_21 |

## reference_corrections.csv

Offline ground-truth-assisted correction targets.

Total columns: 5

| Index | Field |
|---:|---|
| 1 | record_id |
| 2 | correction_x_mask |
| 3 | correction_z_mask |
| 4 | class_x |
| 5 | class_z |

## trajectory_partitions.csv

Trajectory-level partition and provenance metadata.

Total columns: 7

| Index | Field |
|---:|---|
| 1 | trajectory_id |
| 2 | partition |
| 3 | noise_family |
| 4 | seed |
| 5 | rounds |
| 6 | generator_version |
| 7 | binary_sha256 |

## Feature Isolation

Ground-truth and reference correction fields
must not be used as inference-time inputs.

Record and trajectory identifiers are metadata.
Model input selection requires separate verification.
