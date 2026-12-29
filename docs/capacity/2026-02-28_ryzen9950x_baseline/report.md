# Local KEM operations at concurrency 32 · 28 February 2026

This retrospective summary uses the nine `*_c32_run*.json` files in the [February baseline](https://github.com/RebelCoding84/pqc-lab/tree/4991157d8b34355ac32f8a40bff53f86afb1a950/reports/capacity). Each of the three profiles has three 60-second measurement windows following 10 seconds of warm-up per run. Each call was configured for one iteration. One operation here means a local profile invocation. TLS negotiation, authentication and network transport were outside the measurement.

| Profile | Mean operations/s | Mean of run P99 values (ms) | Reported failures |
|---|---:|---:|---:|
| ML-KEM-768 | 20,551.19 | 4.112 | 0 |
| ML-KEM-768 + FrodoKEM-976-SHAKE | 4,219.73 | 11.204 | 0 |
| ML-KEM-768 + HQC-256 | 502.43 | 71.584 | 0 |

Each column uses the arithmetic mean of the three per-run values, except failures, which are summed. The P99 column describes the mean of three percentiles. The original reports provide no pooled percentile or P99.9. All nine c32 reports record `latency_truncated=false`.

The [file manifest](https://github.com/RebelCoding84/pqc-lab/blob/4991157d8b34355ac32f8a40bff53f86afb1a950/docs/capacity_dataset_manifest.md) identifies the files. The [1 March campaign](https://github.com/RebelCoding84/pqc-lab/blob/4991157d8b34355ac32f8a40bff53f86afb1a950/docs/capacity/2026-03-01_ryzen9950x_fedora_baremetal/report.md) reports additional percentiles from a separate series. The exact February build still needs confirmation.
