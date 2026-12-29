# TLS 1.3 through HAProxy · 22 June 2026

## Where does the hybrid exchange end?

The load generator opened a new TCP connection for each request. The gateway VM ran HAProxy. The backend introduced delays of 0, 10 and 50 ms. The [OpenSSL checks](../reports/campaigns/2026-06-22-3vm-native-mlkem-smoke/summary.md) and [gateway configuration](../reports/campaigns/2026-06-22-3vm-native-mlkem-smoke/evidence/haproxy-x25519mlkem768.cfg) record the boundaries of this experiment.

The six main phases contain 75,600 request records, split evenly between the X25519 and X25519MLKEM768 profiles. All these rows record HTTP 200. Calibration and smoke requests are excluded. TLS terminated at HAProxy, which used a self-signed RSA certificate. The backend connection used HTTP.

Separate OpenSSL checks show the negotiated groups at the gateway. The load CSV files contain profile labels and curl timings. They cannot independently establish the negotiated group for every request. At c128, the difference in total P99 latency (hybrid minus classical) was +16.235 ms, −12.816 ms and +0.438 ms for backend delays of 0, 10 and 50 ms respectively. The direction varied across these conditions.

## Request records by phase

| Load | X25519 | X25519MLKEM768 | All records |
|---|---:|---:|---:|
| [Sequential](../reports/campaigns/2026-06-22-3vm-native-mlkem-phase1-seq/phase1_seq_summary.md) | 600 | 600 | 1,200 |
| [8 workers](../reports/campaigns/2026-06-22-3vm-native-mlkem-phase2-c8/phase2_c8_summary.md) | 1,200 | 1,200 | 2,400 |
| [16 workers](../reports/campaigns/2026-06-22-3vm-native-mlkem-phase3-c16/phase3_c16_summary.md) | 2,400 | 2,400 | 4,800 |
| [32 workers](../reports/campaigns/2026-06-22-3vm-native-mlkem-phase4-c32/phase4_c32_summary.md) | 4,800 | 4,800 | 9,600 |
| [64 workers](../reports/campaigns/2026-06-22-3vm-native-mlkem-phase5-c64/phase5_c64_summary.md) | 9,600 | 9,600 | 19,200 |
| [128 workers](../reports/campaigns/2026-06-22-3vm-native-mlkem-phase6-c128/phase6_c128_summary.md) | 19,200 | 19,200 | 38,400 |
| **Total** | **37,800** | **37,800** | **75,600** |

## Reading the timings

The [curl definition](https://curl.se/docs/manpage.html#time_appconnect) measures `time_appconnect` from the start of the operation. This includes TCP setup. The c128 differences describe the P99 of `time_total`. The measurements alone cannot isolate the cryptographic computation from scheduling, transport and application effects.

For the retrospective consistency check, each phase was grouped by profile and backend delay. The arithmetic mean, median, and sorted observations at zero-based indices `floor((n - 1) × p)` for p = 0.95 and 0.99 reproduced the 288 displayed values for the two timers at the published precision. The 72 differences also matched when computed before rounding. This describes the reconstruction method. The original aggregation implementation was not independently recovered.
