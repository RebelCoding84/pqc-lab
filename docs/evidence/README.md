# Integrity of published campaign files

**Reconciliation · 29 December 2026** · [Source snapshot](https://github.com/RebelCoding84/pqc-lab/tree/4991157d8b34355ac32f8a40bff53f86afb1a950)

[Public-file SHA-256 list](public-files.sha256) covers all 135 tracked files in the ten campaign directories dated 30 May through 2 June 2026. Paths start at the repository root. This supplementary list includes the original manifests and keeps them unchanged.

To check a checkout with the repository's original line endings, use the following command at the repository root.

```sh
sha256sum -c docs/evidence/public-files.sha256
```

| Package | Historical record | Interpretation |
|---|---|---|
| [30 May](../../reports/campaigns/2026-05-30_2vm-kem-capacity/manifest.sha256) | 13 of 14 listed hashes match available files. | `report/generate_kem_campaign_report.py` is absent. The supplemental list covers only files present in Git. |
| 31 May and 1 June | The six `manifest.sha256` lists agree with the files they identify. | Some 1 June reports reference an unpublished `manifest/run_manifest.json`. Each public package has its own top-level `manifest.json`. The public summaries do not replace raw per-run data. |
| [2 June](../../reports/campaigns/2026-06-02_mldsa-vs-slhdsa-verify-2vm-http-nodelay-api/manifest.json) | All three outer lists match. In the three JSON inventories, 35 of 41 entries match byte for byte. | The six differences are accounted for by line endings as described below. |

## Six differences on 2 June

Each of the three packages contains one affected CSV in `summaries/` and a copy of `environment/host_libvirt_diagnostics.md`. Replacing LF with CRLF in the three CSV files in memory reproduced the recorded sizes and digests. Adding one final LF to each of the three diagnostics copies reproduced their recorded sizes and digests. This comparison required no edits to the archived files.

Matching a digest confirms agreement with the listed bytes. It does not identify the precise runtime, authenticate the source or rerun a measurement. The [February manifest](../../docs/capacity_dataset_manifest.md) is separate.
