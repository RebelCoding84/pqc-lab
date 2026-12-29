# ML-DSA verification · archived local series

Nine [public JSON files](../reports/capacity/mldsa_verify/) identify `ML-DSA-65` as the resolved mechanism. Each point has three verification-only repeats using a pre-generated pool, three seconds of warm-up and 20 seconds of measurement. The exact runtime revision is unconfirmed. See [provider scope](release-notes.md).

An important limit applies to the reported percentiles and maxima. In 24 of 27 repeats, `latency_truncated` is true. The latency fields describe retained samples. Operation counters cover the full reporting window. The files report zero worker errors.

## Measured Points
Concurrency points measured in this dataset:
`1, 8, 10, 12, 16, 24, 32, 64, 128`

| concurrency | verify_per_sec_mean | p50_ms_mean | p95_ms_mean | p99_ms_mean | max_ms_max |
| --- | ---: | ---: | ---: | ---: | ---: |
| 1 | 37396.90254016156 | 0.02633433329416827 | 0.026760333336521096 | 0.027846666701710394 | 0.576884000111022 |
| 8 | 266952.60923477705 | 0.02893699987301564 | 0.03154333323133566 | 0.04048999987086669 | 2.674510999895574 |
| 10 | 236174.31308722604 | 0.03917399953934364 | 0.05979000040194175 | 0.07974433296112693 | 1.7735840010573156 |
| 12 | 226273.85433162836 | 0.05050066647527274 | 0.08481433330113457 | 0.11586066678622349 | 2.0928160001858487 |
| 16 | 213434.0027074984 | 0.06852366671713146 | 0.14359766676837657 | 0.21037800675912877 | 1.0407770005258499 |
| 24 | 146153.54622609145 | 0.1599643334581439 | 0.4307933334833554 | 0.6271017264013306 | 2.802310999868496 |
| 32 | 137252.44844227502 | 0.22735466685238256 | 0.6393514834144293 | 0.9944010965106524 | 3.4059649997288943 |
| 64 | 136215.9399703428 | 0.4606996661398928 | 1.3554269996044848 | 2.1864667702326797 | 6.86633300028916 |
| 128 | 136596.3206403944 | 0.9248869998070101 | 2.766787833555402 | 4.519687610081746 | 15.157085000282677 |

## Interpretation

The highest observed rate was 266,952.61 verifications/s at c8. From c32 to c128 the measured rate stayed near 136,000–137,300 verifications/s while the mean of run-level P99 values rose from 0.994 to 4.520 ms. These observations cannot locate the exact knee or identify the scheduling mechanism responsible.

The [separate comparison](mldsa_vs_slhdsa_verify_comparison.md) used a different c8 figure. The public JSON files here do not contain the CPU series or the matching SPHINCS+ run records for that table.
