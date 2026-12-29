# Comparing signature verification workloads

## Correction · 29 December 2026

The [archived comparison](https://github.com/RebelCoding84/pqc-lab/blob/4991157d8b34355ac32f8a40bff53f86afb1a950/docs/mldsa_vs_slhdsa_verify_comparison.md) lists 267,514.28 verifications/s for ML-DSA at c8. The [public ML-DSA series](mldsa_verify_capacity_analysis.md) yields 266,952.61 at that point. A matching source for the former figure and CPU series is missing. The [historical SPHINCS+ summary](slhdsa_verify_capacity_analysis.md) lacks its per-run files. The two series cannot be combined into a validated head-to-head comparison.

## Later published comparisons

These are independent campaigns. The resolved mechanisms are `ML-DSA-65` and `SPHINCS+-SHA2-128f-simple`. See the [standards and evidence limits](release-notes.md).

| Study at c8 | Unit | ML-DSA-65 | SPHINCS+ |
|---|---|---:|---:|
| [31 May · host](../reports/campaigns/2026-05-31_mldsa-vs-slhdsa-verify-single-node/report/mldsa_vs_slhdsa_verify_comparison.md) | verifications/s | 265,946.59 | 22,759.92 |
| [1 June · VM](../reports/campaigns/2026-06-01_mldsa-vs-slhdsa-verify-single-vm/report/mldsa_vs_slhdsa_vm_verify_comparison.md) | verifications/s | 73,283.07 | 22,555.04 |
| [2 June · HTTP API](../reports/campaigns/2026-06-02_mldsa-vs-slhdsa-verify-2vm-http-nodelay-api/report/mldsa_vs_slhdsa_2vm_http_nodelay_comparison.md) | requests/s | 6,971.68 | 7,072.13 |

A local verification and an HTTP request have different timing boundaries. Resource allocation and software also varied between campaigns. These observations do not isolate the cost of the network or virtualization.

In the two-VM ML-DSA experiment, throughput rose from 6,971.68 to 7,358.48 requests/s between c8 and c128. The mean of client-side P99 values rose from 2.175 to 40.351 ms. The recorded errors were zero. A capacity decision needs both a target rate and a latency budget.

[Public-file integrity notes](evidence/README.md) · [Verification methodology](verify_capacity_methodology.md)
