# Dataset V1 Split Report

## Partition Distribution

| Partition | Trajectories | Records | Percentage |
|---|---:|---:|---:|
| train | 56 | 229376 | 66.67% |
| validation | 12 | 49152 | 14.29% |
| test | 12 | 49152 | 14.29% |
| heldout | 4 | 16384 | 4.76% |
| Total | 84 | 344064 | 100% |

## Isolation Checks

- Trajectory partition isolation: PASS
- Seed isolation: PASS
- Held-out family isolation: PASS
- Cross-trajectory history isolation: PASS

## Evaluation Restrictions

Splitting is performed at trajectory level.
Random record-level splitting must be avoided.
Pilot data is not an independent test dataset.
Model-level leakage verification remains pending.
