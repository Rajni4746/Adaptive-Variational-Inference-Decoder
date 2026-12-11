# AVID Research Manuscript Consolidation
## Technical Escalation and Supervisor Review Notes

Prepared for: Dr. Kurunandan Jain
Project: Adaptive Variational Inference Decoder (AVID)
Branch: manuscript-consolidation
Status: Draft for Technical Review

## 1. Executive Summary

The manuscript consolidation process has established
a structured framework for scientific evidence,
figure provenance, references, technical discrepancies
and reproducibility documentation.

The current package is intended for supervisor review
and must not be treated as publication-approved.

## 2. Completed Activities

- Source register containing 17 sources.
- Evidence ledger containing 45 entries.
- Figure ledger containing 19 entries.
- Reference register containing 26 entries.
- Initial BibTeX bibliography.
- Consolidated issue tracker containing 25 issues.
- Reproducibility manifest containing nine manifest entries.
- Artifact discrepancy and reconciliation report.

## 3. Verified Artifact Findings

Frozen publication commit:

a6f930b7d441f748361c20ae6855b6c0194df117

Verification results:

- Publication PDF hash matches: 6/6.
- Frozen JSON hash matches: 2/2.
- Negligible numerical differences: 67.
- Timing differences: 7.
- Significant non-timing numerical differences: 0.
- Structural and categorical differences: 0.

The comparison establishes numerical consistency
within the selected tolerance for the compared files.

It does not establish full experimental reproducibility.

## 4. Critical Scientific Escalations

### I001 - Syndrome Identifiability

The observation model does not uniquely identify
all 21 physical noise parameters.

Required decision:

Restrict manuscript claims to identifiable quantities
and explicitly state the projection assumptions.

### I002 - Hot-Single Noise Degradation

Independent validation identifies adverse performance
under matched single-qubit noise scenarios.

Required decision:

Include adverse results alongside correlated-noise
improvements and qualify general performance claims.

### I003 - Scheduler Commit Starvation

Delayed updates may prevent the stock scheduler
from committing adaptive weights.

Required decision:

Review the proposed scheduler correction and require
independent validation before operational claims.

### I004 - Replay Ground Truth

Replay scoring requires verified ground-truth labels.

Required decision:

Exclude unsupported replay accuracy claims until
truth mapping has been validated.

### I005 - Physical FPGA Validation

Available evidence supports simulation and RTL
verification but does not establish physical deployment.

Required decision:

Separate simulation-derived timing from measured
hardware performance throughout the manuscript.

## 5. High-Priority Technical Escalations

- I006: Training and testing partition documentation.
- I007: Calibration overhead and residual error.
- I008: Verilator version discrepancies.
- I009: Immutable raw evidence provenance.
- I010: R2D2 contribution and estimator-only ablation.
- I011: Task 29 reviewer acceptance.
- I013: Distance-5 experimental scope.
- I014: Publication approval.
- I015: BM4 latency discrepancy.

## 6. BM4 Timing Discrepancy

Frozen latency range: 6.423-6.631 ms.
Current latency range: 1.037-1.597 ms.

Both ranges satisfy the reported 10 ms deadline.

The cause of the timing difference remains unverified.
No algorithmic speedup should be claimed from this
comparison without controlled environment evidence.

## 7. Documentation Requirements

- Complete bibliographic metadata verification.
- Resolve incomplete internal report metadata.
- Locate missing architecture and supplementary figures.
- Record experiment-specific seeds.
- Record execution commands and dependencies.
- Complete immutable evidence links.
- Verify evidence-to-claim mappings.

## 8. Proposed Supervisor Decisions

D001: Approve the revised scientific claim scope.
D002: Review adverse single-qubit noise results.
D003: Decide whether scheduler correction requires reruns.
D004: Approve replay claim restrictions.
D005: Confirm simulation-only hardware claim boundaries.
D006: Review timing and environment discrepancies.
D007: Confirm Task 29 audit acceptance.
D008: Approve internal report citation permissions.
D009: Approve final manuscript and publication package.

All decisions remain pending.

## 9. Recommended Publication Gate

The manuscript should not be marked publication-ready
until critical claims are corrected or supported,
remaining publication blockers are reviewed,
and authorized reviewers approve the final package.

## 10. Current Status

Documentation framework: PREPARED.
Selected artifact identity verification: COMPLETED.
Selected numerical reconciliation: COMPLETED.
Scientific issue resolution: PENDING.
Full experimental reproducibility: PENDING.
Supervisor review: PENDING.
Publication approval: PENDING.


## 11. Latest V2 Evidence Update

Archived snapshot: 55cd8a4.
Reported soak execution commit: d79a3e9.

- Statistical acceptance P1-P7: reported PASS.
- Independent recheck: 6600/6600 count parity.
- T1, T2, T3 and T5 archived verdicts: PASS.
- Long-horizon native RTL soak: 31.14 minutes.
- Simulated rounds: 2,916,352.
- RTL cycles: 83,369,740.
- Commit requests and acknowledgements: 11,209 each.
- Soak invariants: all passed.
- Latest V2 PNG artifacts registered: 24.
- Main PNG identity mismatches: 6/6.
- Additional reviewer decisions D010-D014: pending.

## 12. Additional Review Requirements

- I019: Reconcile identifiability definitions.
- I020: Reconcile adverse hot-single and TOST results.
- I021: Correct the C9 lowest-LER narrative.
- I022: Reconcile F10 confidence intervals.
- I023: Separate V0/V1/V2 evidence.
- I024: Complete archived run provenance review.
- I025: Resolve PNG version discrepancies.

T2 PASS documents scheduler starvation and does
not establish that the defect has been corrected.

Archived verification results do not establish
physical FPGA deployment or independent reproduction.

Final scientific and publication approval remain pending.
