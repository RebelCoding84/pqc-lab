# SPHINCS+ verification · historical summary only

**Evidence status · 29 December 2026.** The original note names `SPHINCS+-SHA2-128f-simple` under the workload label `SLH-DSA`. The cited `reports/capacity/slhdsa_verify/` directory and the original per-run CPU telemetry are absent from this snapshot. The table below preserves the historical note. The underlying run values remain unverified. It cannot establish FIPS 205 conformance.

The note describes a three-repeat verification-only sweep with a pre-generated pool, a three-second warm-up and 20-second windows. For a separate, traceable summary, use the [31 May host comparison](../reports/campaigns/2026-05-31_mldsa-vs-slhdsa-verify-single-node/report/mldsa_vs_slhdsa_verify_comparison.md).

## Coarse Sweep Metrics

| concurrency | verify_per_sec_mean | p99_ms_mean | process_cpu_percent_avg_mean | process_cpu_percent_peak_max | system_cpu_percent_avg_mean | system_cpu_percent_peak_max |
| --- | ---: | ---: | ---: | ---: | ---: | ---: |
| 1 | 3218.709260680938 | 0.32414642333302857 | 99.94333333333334 | 102.0 | 3.183333333333334 | 3.8 |
| 8 | 22850.930173000503 | 0.37684633328656975 | 798.7800000000002 | 799.8 | 24.46500000000001 | 25.7 |
| 16 | 34451.10493424243 | 0.6527341835499102 | 1592.726666666667 | 1599.5 | 48.85250000000001 | 51.7 |
| 32 | 39476.7975537827 | 1.3665093330958624 | 3119.0800000000004 | 3199.2 | 97.50083333333333 | 100.0 |
| 64 | 38785.7666911194 | 7.663786733476934 | 3036.1091666666666 | 3121.7 | 94.66083333333333 | 100.0 |
| 128 | 37440.4384107328 | 17.635660480200357 | 2783.526225820963 | 2965.1 | 86.59410706252814 | 88.5 |

## Algorithm Facts
- `resolved_algorithm`: `SPHINCS+-SHA2-128f-simple`
- `public_key_size_bytes`: `32`
- `secret_key_size_bytes`: `64`
- `signature_size_bytes`: `17088`
