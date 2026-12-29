# PQC Lab

Experiments in post-quantum migration by [Teppo Reiman](https://github.com/RebelCoding84). I study what applications negotiate, where TLS terminates and how latency changes under load. The reports separate local cryptographic operations from measurements of complete requests.

## Selected studies

| Question | Evidence | Scope |
|---|---|---|
| [Which Windows clients negotiate hybrid TLS 1.3?](docs/windows-tls-reality-check/v0.1/README.md) | 48 preregistered measurements and 12 supplementary browser measurements across six clients | November 2026 · [Versioned release](https://github.com/RebelCoding84/pqc-lab/releases/tag/windows-tls-reality-check-v0.1) · [CSV](docs/windows-tls-reality-check/v0.1/results.csv) |
| [How does request latency change through HAProxy?](docs/tls-gateway.md) | 75,600 request records across six load phases and three backend delays | 22 June 2026 · Three VMs · TLS terminates at the gateway |
| [How do local verification and HTTP measurements differ?](docs/mldsa_vs_slhdsa_verify_comparison.md) | Local host, single VM and two-VM HTTP measurements with distinct timing boundaries | 31 May–2 June 2026 · [API results](reports/campaigns/2026-06-02_mldsa-vs-slhdsa-verify-2vm-http-nodelay-api/report/mldsa_vs_slhdsa_2vm_http_nodelay_comparison.md) |

In the Windows experiment, when the server accepted both groups, Schannel clients used X25519 in the initial configuration while the browsers already negotiated X25519MLKEM768. The selected measurements from the modified configuration all showed the hybrid group. The [limitations](docs/windows-tls-reality-check/v0.1/limitations.md) cover the Insider build, browser version changes and the distinction between key exchange and authentication.

## Evidence and corrections

- [29 December 2026 · Single-KEM counting correction](docs/crypto_agility_analysis.md). The historical 50/50 claims are withdrawn. The corrected runner counts each exchange separately. The [regression tests](tests/test_liboqs_accounting.py) use a simulated provider.
- [Capacity release corrections and standards](docs/release-notes.md). The v0.1.1 tag contains a Classic McEliece profile. The [30 May server-VM study](reports/campaigns/2026-05-30_2vm-kem-capacity/report/kem_campaign_report.md) provides the later c1 and c8 measurements.
- [Public file checksums and omissions](docs/evidence/README.md) document the scope of the published files. The Windows workflow checks the derivative CSV. Original packet captures remain private.

## More experiments

| Study | What the data cover |
|---|---|
| [Local KEM capacity](docs/pqc_landscape_analysis.md) | [February](docs/capacity/2026-02-28_ryzen9950x_baseline/report.md) and [March](docs/capacity/2026-03-01_ryzen9950x_fedora_baremetal/report.md) host measurements, [May KVM draft](reports/campaigns/2026-05-09_fedora-kvm-vm-8vcpu-16gb/report.md) and four server-VM profiles |
| [ML-DSA verification](docs/mldsa_verify_capacity_analysis.md) | Nine worker counts, repeated measurements and latency sampling limits |
| [Verification path and vCPU placement](docs/validation/2026-06-07-pqc-verify-path-pinning/README.md) | Public summary tables, including missing dispersion values |

## Local setup

Install [Pixi](https://pixi.sh/) on Linux x86-64. The default environment uses the checked-in lockfile. The following commands run the development checks and two mock examples.

```sh
pixi install --locked
pixi run test
pixi run python -m crypto_agility.run --profile profiles/mock_ecdh.yaml
pixi run python -m crypto_agility.run --profile profiles/mock_pqc_kem.yaml
```

Mock examples exercise orchestration and reporting. The [optional provider guide](docs/oqs_opt_in_setup.md) describes the historical liboqs recipe, version caveats and safe output paths for future experiments. Review the [KEM methodology](docs/capacity_methodology.md) and [signature methodology](docs/verify_capacity_methodology.md) before interpreting results.

The [archived setup and command examples](https://github.com/RebelCoding84/pqc-lab/blob/4991157d8b34355ac32f8a40bff53f86afb1a950/README.md) document the earlier workflow. Read them alongside the corrections above. The main CI runs the Python checks and a container import check for the optional provider. CI does not repeat the hardware, VM or Windows experiments.

<details>
<summary>Other CPU examples</summary>

The original scaffold also includes independent exercises in simulation, energy and offline finance. They contribute no measurements to the PQC studies.

```sh
pixi run demo-quantum
pixi run demo-finance
pixi run demo-energy
pixi run demo-pqc
pixi run python examples/finance_option_scoring.py
```

The optional PQC example can report a skip when its provider is unavailable.

</details>

## Citation and license

Cite the specific report, release tag or commit you used alongside [CITATION.cff](CITATION.cff). The February tag identifies the February capacity baseline only.

[Apache License 2.0](LICENSE) · [Notice](NOTICE) · [Change log](CHANGELOG.md)
