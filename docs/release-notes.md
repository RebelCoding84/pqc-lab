# Corrections to the 2026 capacity releases

**29 December 2026** · This page records corrections to the two early release descriptions. Tags and original measurement files remain unchanged. The earlier wording is preserved in [the November snapshot](https://github.com/RebelCoding84/pqc-lab/tree/4991157d8b34355ac32f8a40bff53f86afb1a950).

## Classic McEliece · v0.1.1

[Release](https://github.com/RebelCoding84/pqc-lab/releases/tag/v0.1.1-mceliece-complete) · [Tagged files](https://github.com/RebelCoding84/pqc-lab/tree/498fb378cbe2ec06b25b74565140c85e45b26811) · [Later capacity data](../reports/campaigns/2026-05-30_2vm-kem-capacity/report/kem_campaign_report.md)

This tag includes a Classic McEliece profile. The original description incorrectly listed a Classic McEliece capacity dataset among the release contents. No corresponding result file or attached dataset was found in the tagged release.

A [separate campaign on 30 May 2026](https://github.com/RebelCoding84/pqc-lab/blob/4991157d8b34355ac32f8a40bff53f86afb1a950/reports/campaigns/2026-05-30_2vm-kem-capacity/report/kem_campaign_report.md) reports Classic McEliece 460896 at c1 and c8 inside the server VM. These two observations do not establish saturation, cache pressure or network capacity.

The available server-VM observations were 15.65 operations/s at one worker and 114.56 operations/s at eight workers. No inference about an entire deployment, a regulatory fallback requirement or a production limit follows from these two points.

## February baseline · v0.1.0

[Release](https://github.com/RebelCoding84/pqc-lab/releases/tag/v0.1.0-capacity-baseline-2026-02) · [Manifest](capacity_dataset_manifest.md) · [Updated report](capacity/2026-02-28_ryzen9950x_baseline/report.md)

The February baseline contains 36 measurement runs and one smoke check. A [file manifest](https://github.com/RebelCoding84/pqc-lab/blob/4991157d8b34355ac32f8a40bff53f86afb1a950/docs/capacity_dataset_manifest.md) was added after the release tag. The 37 files match its recorded sizes and SHA-256 digests in the reviewed snapshot. The recorded source revision in the 36 measurements predates the published capacity harness. Reconstructing the exact build requires additional evidence from the original environment.

The archived `git_commit` field in the 36 runs is `d87ff7e`. It identifies a source revision without the capacity harness. The actual worktree state and image digest remain unconfirmed. The [published-file checksums](evidence/README.md) give the scope of later integrity checks.

## Which standard does a result refer to?

| Label in the lab | Interpretation |
|---|---|
| ML-KEM-768 | [FIPS 203](https://csrc.nist.gov/pubs/fips/203/final) defines ML-KEM. A profile name alone cannot identify the implementation revision. |
| Classic McEliece 460896 | [NIST IR 8545](https://csrc.nist.gov/pubs/ir/8545/final) describes Classic McEliece as a fourth-round candidate. NIST selected HQC in that round. |
| HQC-256 | This is the mechanism name used by the experimental provider in the early profile. Selection of the family does not validate an older implementation. |
| FrodoKEM-976-SHAKE | Experimental comparison profile. The May campaign pairs it with ML-KEM. |
| ML-DSA-65 | [FIPS 204](https://csrc.nist.gov/pubs/fips/204/final) defines ML-DSA. A resolved provider name alone cannot demonstrate final-standard conformance. |
| SLH-DSA in campaign names | The reported mechanism was `SPHINCS+-SHA2-128f-simple`. The measurements do not establish [FIPS 205](https://csrc.nist.gov/pubs/fips/205/final) conformance. |

The historical [container recipe](https://github.com/RebelCoding84/pqc-lab/blob/4991157d8b34355ac32f8a40bff53f86afb1a950/docker/Dockerfile.pqc#L1-L5) and [bootstrap script](https://github.com/RebelCoding84/pqc-lab/blob/4991157d8b34355ac32f8a40bff53f86afb1a950/scripts/bootstrap_oqs_local.sh#L8-L26) default to [liboqs 0.10.0](https://github.com/open-quantum-safe/liboqs/releases/tag/0.10.0), whose ML-KEM and ML-DSA implementations followed initial public drafts. Build arguments and local installations can differ. The exact runtime version remains unverified where a run lacks that evidence. These defaults provide no basis for reclassifying the separate OpenSSL or Windows TLS measurements.

OQS [discourages older releases](https://github.com/open-quantum-safe/liboqs/security), particularly versions before 0.12.0 because of an HQC issue. Treat the old build as historical context. Review the [opt-in environment](oqs_opt_in_setup.md) before any new work.
