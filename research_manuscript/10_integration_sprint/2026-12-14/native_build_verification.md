# Native Build and Runtime Verification

Branch: manuscript-consolidation
Source HEAD: b15126a827623029a9dd4cd32dd99dd06320d2ac
Compiler: GNU 13.3.0
Build type: Release

## Build Results

Fresh native software build: PASS
C++ baseline tests: 7/7 PASS
Logical-coset oracle: 30/30 PASS

## Checkpoint Verification

Size: 310720 bytes
SHA256:
4ac023567ee12819a8a2ebf62587614c938853692fe8c801c1f50a8aa45da8da

Frozen RC checkpoint identity: MATCH

## Daemon Binary Comparison

Previous binary SHA256:
c5d27e2a0ccc12a4e787878abf7e6edc3bb599fa89ce21ce0e14ac6438f32f05

Fresh binary SHA256:
f2f4d32ee5a2ddcdca68d62d8bd6abb238ed2c252849a9281278fc9df6816914

Fresh binary includes calibration rule support.
Previous binary lacked the expected calibration strings.

## Runtime Verification

Controller: R2D2-V2
Observation dimension: 82
Epochs: 2
Swap count: 3
NLL: 0.7144
Elapsed time: 107.06 microseconds

Runtime self-test: PASS

## Pending Verification

Native RTL bridge rebuild and smoke test: PASS.
Frozen binary calibration rules retest: 1/1 PASS.
Independent clean-RC reproduction.
Supervisor approval.

Physical FPGA validation is not claimed.

## Final Local Verification Results

Verilator version: 5.020
Native RTL build with assertions: PASS
Standalone RTL test: PASS
Reference mismatches: 0
K3 core cycles: 17
K3 AXI cycles: 22

Calibration rules initial result: FAIL (KeyError: calibration)
Fresh daemon and RTL bridge rebuild: PASS
Calibration rules retest: 1/1 PASS
Retest duration: 226.83 seconds

The stale binary explanation is supported by the binary
comparison and successful rebuild, but the sole cause
was not independently isolated.

These are local working-tree results, not a complete
independent clean-RC reproduction.
