# AVID Common Calibration Record Specification

Target date: 14 December 2026
Status: PROPOSED - APPROVAL PENDING

## 1. Objective

Establish a shared calibration record format that preserves
syndrome observations and verified logical labels.

## 2. Mathematical Requirements

- 16 syndrome bins.
- 32 logical cosets.
- Distinguish syndrome probability from logical conditional probability.
- Preserve matched single-error and pair-error ambiguity.
- Verify Rule A and oracle fixtures before integration.

## 3. Proposed Record Fields

| Field | Type | Purpose |
|---|---|---|
| schema_version | string | Record format version |
| experiment_id | string | Experiment provenance |
| record_id | string | Unique record identifier |
| seed | integer | Reproducibility |
| round_index | integer | Observation ordering |
| syndrome | integer | Syndrome observation |
| logical_label | integer or null | Verified logical outcome |
| label_valid | boolean | Truth-label validity |
| noise_regime | string | Experimental condition |
| dataset_split | string | Calibration or evaluation partition |
| source_revision | string | Code provenance |
| source_hash | string | Source artifact identity |

## 4. Proposed Validation Rules

- Syndrome must be between 0 and 15.
- Valid logical labels must be binary.
- Missing labels must not be treated as logical zero.
- Sequence numbers must not be interpreted as truth labels.
- Calibration and evaluation partitions must remain disjoint.
- Record identifiers must be unique within the experiment.
- Source provenance must be retained.

## 5. Outstanding Decisions

- Exact Rule A implementation and fixture paths.
- Label acquisition mechanism.
- Serialization format and field widths.
- Integration with the existing runtime.
- Calibration budget and operational overhead.
- Agreement on schema version and validation procedure.

## 6. Review

Dhaya: mathematical and logical-label validation.
Tirtha: runtime and interface compatibility.
Sachin: independent validation.
Supervisor approval: PENDING.

Related issue: I028
Related decision: D017

## 7. Existing Repository Schema

Path:
research_tests/schemas/calibration_record.schema.json

The existing calibration-result schema requires:

- calibration_id
- source_trial_ids
- shot_count
- elapsed_time
- posterior
- uncertainty
- model_version
- input_hash
- status

Posterior mean_21 and var_21 each contain 21 values.

The proposed observation-level format in Section 3
is distinct from the existing calibration-result schema.

Rule A implementation and oracle fixtures are available
in the repository.

Local frozen-binary calibration rules retest: PASS.

Final schema agreement between Dhaya and Tirtha: PENDING.
