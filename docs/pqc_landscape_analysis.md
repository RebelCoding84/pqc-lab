# What local KEM capacity measurements show

**Scope revised 29 December 2026.** The earlier discussion inferred memory pressure, cache behavior and a Classic McEliece saturation point without linked measurements for those conclusions. Those inferences and deployment recommendations are withdrawn. See the [release corrections](release-notes.md).

## Server VM · 30 May 2026

The [campaign report](../reports/campaigns/2026-05-30_2vm-kem-capacity/report/kem_campaign_report.md) records the following results at eight workers. The server VM ran the local KEM workload. The second VM provided network checks and monitoring.

| Profile | Mean operations/s | P99.9 (ms) |
|---|---:|---:|
| ML-KEM-768 | 13,166.71 | 2.1036 |
| ML-KEM + FrodoKEM | 1,847.83 | 14.0361 |
| ML-KEM + HQC | 257.62 | 31.3534 |
| Classic McEliece 460896 | 114.56 | 174.4542 |

Classic McEliece was measured only at one and eight workers. The c1 observation was 15.65 operations/s. A saturation point, a network penalty and a memory bottleneck cannot be established from those two points.

For ML-KEM + HQC, throughput stayed close to 257 operations/s at 8, 32 and 64 workers while P99.9 rose from 31.35 to 437.90 ms. In this experiment a stable rate concealed a substantial change in tail latency. The cause requires separate evidence.

## Choosing the right measurement

- The [February](capacity/2026-02-28_ryzen9950x_baseline/report.md) and [March](capacity/2026-03-01_ryzen9950x_fedora_baremetal/report.md) datasets count local operations. The two-KEM profiles combine two post-quantum mechanisms with HKDF.
- The [KVM study](../reports/campaigns/2026-05-09_fedora-kvm-vm-8vcpu-16gb/report.md) is a draft. Host resources and software differ across environments. The study cannot isolate virtualization overhead.
- The [TLS gateway study](tls-gateway.md) uses X25519 and X25519MLKEM768. It measures requests through a TLS terminator. The two-KEM profiles above have different semantics.

Compare a workload to its latency and capacity requirements under the same conditions. Authentication, interoperability, certificate handling and fallback policies require separate checks.
