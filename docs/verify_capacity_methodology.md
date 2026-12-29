# Verify Capacity Methodology (Phase 1)

## Why Verify Before Sign
- Verification is often the dominant operation on service edges and gateways.
- Measuring verify first provides an operational baseline before introducing sign-path variability.
- This phase isolates verify behavior under concurrency so scaling trends can be reviewed early.

## Why a Pre-Generated Signature Pool
- Signing work is excluded from the benchmark loop so verify throughput and latency are not contaminated.
- The pool stores only public verification material (`public_key`, `message`, `signature`).
- No private keys are stored in pool artifacts.

## What Phase 1 Measures
- Verify-only operations over a fixed pool.
- Concurrency effects via bounded worker execution.
- Throughput and tail latency (`p50`, `p95`, `p99`, `max`).
- Backpressure proxy via `requests_in_flight_max`.
- Error counts surfaced as `worker_errors`.

## What Phase 1 Does Not Claim
- No cryptographic security claim is made by benchmark throughput numbers.
- Mock provider runs are harness validation only and are not evidence of cryptographic correctness.
- Results are host/runtime specific and not portable as absolute constants.

## Interpreting results

Each point measures a fixed profile in one environment. Inspect per-repeat counts and `latency_truncated` before interpreting percentiles. The retained latency sample may be smaller than the number of completed operations. `requests_in_flight_max` reports concurrency inside the harness. It does not measure scheduler queues or a production service's request backlog.

The CLI reports worker errors through its exit status and refuses to replace an existing report. See the [output guidance](oqs_opt_in_setup.md) and [cross-environment comparison](mldsa_vs_slhdsa_verify_comparison.md).
