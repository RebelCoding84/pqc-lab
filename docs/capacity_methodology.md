# Local KEM capacity methodology

## February 2026 baseline

The [dataset](capacity_dataset_manifest.md) records a Ryzen host running Fedora with a containerized laboratory harness. Three profiles were tested at 1, 8, 32 and 128 workers. Each point has three 60-second windows after 10-second warm-ups. The smoke check is separate.

A worker invoked a local profile. Each invocation performed one KEM exchange or one two-KEM combination with HKDF. The historical term `handshake` refers to that unit of work. TLS messages and network transport were outside the timed operation.

The files contain throughput, success and failure counts, sampled CPU use, and P50, P95, P99 and maximum latency. In the three ML-KEM c8 runs, the latency sample reached the two-million-entry cap. Those percentiles and maxima cover retained samples only. The February files lack P99.9. The [March series](capacity/2026-03-01_ryzen9950x_fedora_baremetal/report.md) records additional percentiles and different worker counts.

## Reading current output

The [worker](../src/capacity/harness.py) overrides the profile to one iteration per invocation. The compatibility field `throughput_hs_per_sec` counts attempts per configured second, including failures. Always inspect the per-repeat success and failure counts. Top-level results describe the first repeat. Each repeat records whether latency sampling was truncated.

The CLI refuses existing output paths. Use a fresh directory under `reports/local/`. Supply `GIT_COMMIT`, `PQC_ENVIRONMENT` and `PQC_IMAGE` for known values. Unset fields are recorded as unknown. These labels are operator-supplied. Keep the actual build revision, local changes, image digest and loaded provider versions with the evidence.

See [release corrections](release-notes.md) for the limits of the archived source revision.
