# Optional liboqs environment

**Historical setup.** The original Docker and local build recipes default to 0.10.0. That version predates final ML-KEM and ML-DSA implementations. [OQS security guidance](https://github.com/open-quantum-safe/liboqs/security) discourages pre-0.12.0 code because of an HQC issue. The historical defaults should stay out of new experiments. The default mock suite does not require this provider.

## Before collecting new evidence

1. Choose a supported, compatible liboqs and liboqs-python pair and pin both source revisions. Record `LIBOQS_REF` and `LIBOQS_PY_REF`. The existing bootstrap can reuse local clones. Verify their checked-out revisions before building.
2. Use a clean workspace and an isolated experimental environment. The Pixi `pqc-real` environment and shell helpers default to `.vendor/liboqs` under the repository. The shell helpers honor an explicit `OQS_INSTALL_PATH`.
3. Review the `bootstrap-oqs` and `preflight-real-mldsa` tasks. The preflight reports the loaded module path, versions where exposed, and signature mechanism availability. Retain the output privately with the source revision, image digest and any local changes.
4. For a new measurement, use a fresh output directory and review errors, achieved work, sampling limits and the resolved mechanism before publication.

## Output behavior

The nine historical ML-DSA profiles still identify the published directory. The CLI redirects those default paths to new `reports/local/mldsa_verify/run-*` directories. The helper scripts group related profiles into one fresh directory per script invocation. A caller can also specify `--output-dir`. Existing files are protected with exclusive creation.

Treat the profile names as labels. See the [provider and release notes](release-notes.md) for historical limitations.
