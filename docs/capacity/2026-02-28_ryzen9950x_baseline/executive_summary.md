# February 2026 · Local KEM operations on the Ryzen 9 9950X

The [36 measurements](../../../docs/capacity_dataset_manifest.md) cover three profiles, four worker counts and three runs per point. A separate smoke check is excluded from that count. The [c32 summary](report.md) was reconstructed from nine existing JSON files.

At 32 workers, mean throughput ranged from about 502 operations/s for ML-KEM + HQC to 20,551 operations/s for ML-KEM-768. The mean of the three run-level P99 values was 71.584 ms and 4.112 ms respectively. The profiles represent different amounts of work.

The harness measured local KEM operations. Authentication, TLS negotiation, application response time and production sizing were outside this experiment. The previous recommendation about authentication is withdrawn.

See the [methodology](../../capacity_methodology.md) and [release notes](../../release-notes.md) for sampling and provenance limitations.
