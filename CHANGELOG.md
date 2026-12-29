# Changelog

## 2026-12-29 · Reporting and evidence corrections

- [Corrected single-KEM accounting](docs/crypto_agility_analysis.md) and added simulated regression cases. Historical 50/50 claims and single-versus-paired timing comparisons are withdrawn.
- [Clarified v0.1.0 and v0.1.1 release contents](docs/release-notes.md), standards and build provenance. Reconstructed the February c32 table from nine archived reports.
- Published a [gateway overview](docs/tls-gateway.md), a [verification comparison](docs/mldsa_vs_slhdsa_verify_comparison.md) and [supplementary checksums](docs/evidence/README.md).
- Protected existing reports, separated new verification paths, surfaced failures to calling processes and aligned Python package metadata with Apache-2.0.
- No historical measurements were repeated. The original measurements and tags are unchanged.

## 2026-11-27 · Windows TLS Reality Check v0.1

- Published [Windows client observations](https://github.com/RebelCoding84/pqc-lab/releases/tag/windows-tls-reality-check-v0.1) and checks for the public CSV.

## 2026-03-02 · v0.1.1-mceliece-complete

- The tag includes a Classic McEliece profile. See the [release correction](docs/release-notes.md) and [later measurements](reports/campaigns/2026-05-30_2vm-kem-capacity/report/kem_campaign_report.md).

## v0.1.0-capacity-baseline-2026-02

- Added the capacity harness.
- Added the capacity methodology document.
- Added datasets for ML-KEM-768, hybrid Frodo, and hybrid HQC.
- Adjusted `.gitignore` to include `reports/capacity`.
