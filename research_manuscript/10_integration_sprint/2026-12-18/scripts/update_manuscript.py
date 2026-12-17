from pathlib import Path

p = Path("research_manuscript/06_manuscript/manuscript.md")

text = p.read_text()

assert "### 5.3 Dataset V1" not in text

updates = {

"## 6. Results": """
### 5.3 Dataset V1 Generation and Partitioning

Dataset V1 contains 344064 records across 84 trajectories
at code distance three, with eight-round syndrome histories.

The training, validation, test and held-out partitions
contain 56, 12, 12 and 4 trajectories, respectively.

Local verification covered 688128 error channels.
Ground-truth information was separated from ordinary
supervised inference inputs.

The dataset uses simulated observations under the
documented experimental assumptions.

Evidence: E054–E057.

""",

"## 7. Independent Validation and Failure Modes": """
### 6.12 Supervised ML Decoder Evaluation

| Model | Test joint error | Held-out joint error |
|---|---:|---:|
| Majority | 6.5735% | 15.9607% |
| Syndrome lookup | 5.2165% | 19.9646% |
| Logistic regression | 5.2226% | 19.9768% |
| MLP | 5.2653% | 19.7388% |

The supervised models did not demonstrate improved
held-out generalization over the majority baseline.
No superiority of history-based learning over syndrome
lookup was established.

Evidence: E058–E060.

### 6.13 Integrated Decoder Benchmark

The integrated evaluation comprised 64 experiments
and 262144 runtime rounds.

| Controller | Test Z LER | Held-out Z LER |
|---|---:|---:|
| Static | 5.6010% | 14.6667% |
| Estimator | 4.0649% | 6.7200% |
| R2D2 | 3.8778% | 6.4392% |
| Calibrated R2D2 | 5.7210% | 10.8582% |

R2D2 reduced observed logical error relative to static
decoding under the evaluated protocol.

Its held-out advantage over the estimator remained
statistically inconclusive. Calibration increased
logical error relative to uncalibrated R2D2 in this
benchmark. This does not establish that calibration
is universally detrimental.

Supervised joint classification error and integrated
Z correction LER represent different evaluation metrics.

Evidence: E061–E065.

### 6.14 Bayes Reference and Uncertainty

The Bayes reference uses privileged simulation
information and must not be interpreted as a deployable
decoder. Uncertainty analysis motivates future
soft-label training but does not establish its benefit.

Evidence: E066.

""",

"## 9. Discussion": """
### 8.3 Final Weekly Evidence Reconciliation

The final local audit verified 597 committed artifacts
and passed all 118 numerical reconciliation checks.

All 426 original registered Task-16 and Task-17 artifacts
were accounted for. Of these, 343 were available in
the worktree and 83 were recovered from the original
workspace and packaged into a verified external archive.

All 25 registered V2 figures match the archived
release-candidate results snapshot dbe08b9.

These checks establish artifact identity and stored
result consistency, not independent reproduction
or scientific approval.

Evidence: E067–E069.

""",

"## 11. Conclusion": """
### 10.2 Final Integration Limitations

Independent dataset validation, end-to-end reproduction,
calibration regression reconciliation, held-out
generalization and scientific figure review remain pending.

The external artifact archive requires approved
distribution and durable storage.

No physical FPGA or post-route hardware validation
is established by the current integration evidence.

"""
}

for heading, content in updates.items():
    assert text.count(heading) == 1, heading
    text = text.replace(heading, content + heading, 1)

p.write_text(text)

print("Dataset methodology: UPDATED")
print("Supervised ML results: UPDATED")
print("Integrated benchmark: UPDATED")
print("Bayes reference: UPDATED")
print("Reproducibility: UPDATED")
print("Limitations: UPDATED")
print("Manuscript scientific approval: PENDING")
