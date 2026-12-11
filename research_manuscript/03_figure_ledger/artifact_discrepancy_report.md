# AVID Figure and Artifact Discrepancy Report

## Reference
Tirtha manuscript, Appendix H, Table 13.

## PDF Verification

Six available publication figures were compared
against the frozen manuscript SHA-256 manifest.

Result: 6/6 exact hash matches.

The architecture figure remains unlocated.

## JSON Verification

Two experimental JSON artifacts do not match
the frozen manuscript SHA-256 manifest:

1. group_f_full_system.json
2. checklist_bm3_bm4_scaling.json

Both files are modified in the local nested repository.

## Repository Provenance

Nested repository: avid/

Local HEAD:
70b4db38db284e1371bb3f18a4b9bc4eb8afe9b2

Frozen publication-suite commit:
a6f930b7d441f748361c20ae6855b6c0194df117

Working tree status: DIRTY

## Required Actions

- Preserve the existing modified artifacts.
- Compare JSON contents against frozen artifacts.
- Identify whether differences affect scientific metrics.
- Establish immutable artifact provenance.
- Obtain reviewer approval before publication freeze.

## Conclusion

PDF artifact identity: VERIFIED (6/6)
JSON artifact identity: MISMATCH (2/2)
Scientific reconciliation: PENDING
Publication approval: PENDING

## Local HEAD Scientific Reconciliation

Baseline: nested repository HEAD 70b4db3.

Group F:
- 59 negligible numerical differences.
- Zero significant non-timing numerical differences.
- Zero timing differences.

BM3/BM4:
- 8 negligible numerical differences.
- 7 execution latency differences.
- Zero significant non-timing numerical differences.

Combined:
- 74 changed values.
- 67 negligible numerical differences.
- 7 timing differences.
- Zero structural, type or categorical changes.

Numerical comparison tolerance:
Relative tolerance: 1e-9.
Absolute tolerance: 1e-12.

BM4 baseline latency range: 6.423-6.631 ms.
BM4 current latency range: 1.037-1.597 ms.

Both ranges satisfy the reported 10 ms deadline.

The timing difference must not be interpreted as
an algorithmic speedup without environment verification.

Frozen publication commit a6f930b is locally available.

Local HEAD reconciliation: COMPLETED.
Frozen artifact reconciliation: PENDING.
Publication approval: PENDING.

## Frozen Artifact Verification

Frozen commit: a6f930b

Group F JSON SHA-256: MATCH.
BM3/BM4 JSON SHA-256: MATCH.

Both original JSON artifacts are recoverable
from the frozen Git commit.

Publication PDF identity: 6/6 VERIFIED.
Frozen JSON identity: 2/2 VERIFIED.

Current working JSON hashes remain different.
Frozen-to-current scientific comparison is pending.
Publication approval remains pending.

## Final Frozen-to-Current Reconciliation

Baseline: frozen publication commit a6f930b.

Group F: 59 negligible numerical differences.
BM3/BM4: 8 negligible numerical differences.
Timing differences: 7.
Significant non-timing numerical differences: 0.
Structural, type and categorical differences: 0.

Frozen-to-current JSON comparison: COMPLETED.
Non-timing numerical consistency: PASS within tolerance.
Timing environment verification: PENDING.
Full scientific validation: PENDING.
Publication approval: PENDING.

This conclusion supersedes earlier pending comparison statuses.

## Latest V2 PNG Artifact Comparison

Archived snapshot: 55cd8a437b7611155b8f2f10e42a8dba4bf7ebac

- Latest PNG artifacts registered: 24.
- Main PNG artifacts compared: 6.
- Byte-level identity mismatches: 6.
- Original verified PDF artifacts remain preserved.
- Scientific content equivalence remains unverified.
- Figure generation scripts require review.

Related issue: I025.

PNG hash differences alone do not establish changes
in scientific results.
