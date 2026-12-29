# Profile-driven KEM checks

> **Correction · 29 December 2026**
>
> The original report counted 50 successful exchanges for each of four single-KEM profiles. Those success rates are withdrawn. The original implementation called the provider once and copied the requested iteration count into the success field after that call returned.
>
> The [original text](https://github.com/RebelCoding84/pqc-lab/blob/4991157d8b34355ac32f8a40bff53f86afb1a950/docs/crypto_agility_analysis.md#L28-L96), [runner](https://github.com/RebelCoding84/pqc-lab/blob/4991157d8b34355ac32f8a40bff53f86afb1a950/src/crypto_agility/runner.py#L62-L82) and [backend](https://github.com/RebelCoding84/pqc-lab/blob/4991157d8b34355ac32f8a40bff53f86afb1a950/src/crypto_agility/backend.py#L26-L54) are preserved in commit `4991157`. The following review distinguishes the behavior of that code from the number of exchanges performed across the original sessions, which remains unknown. No historical measurement was repeated.

## 1. Objective

This early lab exercise explored how configuration profiles select KEM mechanisms and how the runner reports a functional exchange.

## 2. Environment as originally reported

### Host (local workstation)
- OS: Fedora (linux-64)
- Kernel: 6.17.12
- glibc: 2.42
- Archspec: zen4 (from Pixi virtual packages)
- Pixi: 0.62.2
- Workspace: `pqc-lab` v0.1.0
- Workspace env (default):
  - Channels: conda-forge
  - Dependencies (10): python, pip, hatchling, qiskit, qiskit-aer, numpy, scipy, pytest, rich, pyyaml

### PQC container (opt-in)
- Image: `pqc-lab:pqc`
- Built from: `docker/Dockerfile.pqc`
- Base image: Ubuntu 24.04
- Python (inside container via Pixi): `3.11.14 | packaged by conda-forge | (main, Oct 22 2025, 22:46:25) [GCC 14.3.0]`
- PQC provider: liboqs (Open Quantum Safe) via python-oqs (`import oqs`)
- JSON tooling: `jq` on host (used for normalization + diff)
- Mode: single-KEM + hybrid (HKDF-SHA256)

## 3. Method

The original single-KEM profiles requested 50 iterations and declared a seed. In the reviewed version, the single-KEM path passes no seed material to the provider. A successful invocation checks equality of the encapsulated and decapsulated shared secret. The original demonstration JSON files are absent from this repository snapshot.

## 4. Historical single-KEM observations

| Mechanism | Requested iterations | Backend exchanges per successful invocation | Reported secret length |
|---|---:|---:|---:|
| ML-KEM-768 | 50 | 1 | 32 bytes |
| Classic-McEliece-460896 | 50 | 1 | 32 bytes |
| FrodoKEM-976-SHAKE | 50 | 1 | 24 bytes |
| HQC-256 | 50 | 1 | 64 bytes |

The exchange count describes the reviewed implementation. Historical success rates and per-exchange timing remain undetermined.

A request for 50 iterations cannot establish either 50 independent key pairs or a measured 1/1 historical success rate. The previously quoted elapsed times cannot be converted to per-operation timings by dividing by 50. Comparisons with the total times of the two-KEM loops are withdrawn.

## 5. Normalized report comparison

The original notes record equal digests after removing `elapsed_ms`. These SHA-256 values identify the normalized report fields as recorded at the time. Recomputing them requires the original JSON files.

| Profile | Historical normalized digest |
|---|---|
| Classic McEliece | `5a1b50b1c96639febc3a3f64ee3d1fa1349c73a2604c66add61a13a865910584` |
| ML-KEM + FrodoKEM | `d76302722e266ef6eb36a6273c426e0f280ccc551dcfd02d2db83e24fdbb5193` |
| ML-KEM + HQC | `a9bdb660cbcdd3e5ec6755c1ca5bee6dddd2629360b816ed8184a15772057eb7` |

The JSON records include mechanism names, counters and lengths. Different keys, ciphertexts and shared secrets can produce identical values in those fields.

## 6. Two-KEM profiles

The [separate loop](https://github.com/RebelCoding84/pqc-lab/blob/4991157d8b34355ac32f8a40bff53f86afb1a950/src/crypto_agility/runner.py#L26-L45) attempts both components in sequence and derives a secret with HKDF-SHA256 when both succeed. The historical notes record 50 successes and zero failures per profile. Those values have not been independently re-established from the original reports. A configured seed indicates a request only. The optional provider hook can return without applying it.

## 7. Observations

The two-KEM profiles combine ML-KEM-768 with FrodoKEM-976-SHAKE or HQC-256 and derive 32 bytes with HKDF-SHA256. Each successful iteration completes both component exchanges. The TLS experiments elsewhere in this repository use a different combination, X25519MLKEM768.

## 8. Separate capacity measurements

The [capacity harness](https://github.com/RebelCoding84/pqc-lab/blob/4991157d8b34355ac32f8a40bff53f86afb1a950/src/capacity/harness.py#L482-L534) sets `iterations` to one on a copy of the profile and counts each call independently during a timed measurement window. The [February report](capacity/2026-02-28_ryzen9950x_baseline/report.md) and [May comparison](../reports/campaigns/2026-05-30_2vm-kem-capacity/report/kem_campaign_report.md) describe local workloads. See the [release corrections](release-notes.md) for version and provenance limits.

## 9. Limitations

The recorded digest comparisons cover normalized report fields. Provider seeding and repeatability of cryptographic outputs remain unverified. This exercise makes no claim about implementation security or standards conformance.

## 10. Conclusion

The exercise illustrates profile selection and functional checks. Use the separately documented capacity campaigns for host-specific throughput and latency, and the TLS studies for negotiated groups and request timing.

## How the corrected runner reports results

For single-KEM liboqs profiles, `iterations` is the requested number of exchanges. The [current runner](../src/crypto_agility/runner.py) passes one exchange to the provider per attempt. A success requires a matching shared secret and a valid response with consistent mechanism and length.

- `attempted_count = success_count + failure_count`
- `iterations = attempted_count + unattempted_count`
- An import or operating-system error stops further attempts. A failed exchange counts as a failure. The CLI exits with a nonzero status on incomplete or failed work.
- `deterministic: false` means the runner makes no reproducibility promise for liboqs output. The mock path still supports deterministic fixtures.

The [accounting tests](../tests/test_liboqs_accounting.py) simulate 1, 3 and 50 calls. One test injects a mismatch and expects 49 successes and one failure. These are software checks with test doubles. They add no performance data.
