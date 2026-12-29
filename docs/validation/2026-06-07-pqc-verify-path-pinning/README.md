# Verification path and vCPU placement · 7 June 2026

This addendum covers service-path checks and single-VM verification with different CPU placements. The [original pull request](https://github.com/RebelCoding84/pqc-lab/pull/14) records the scope of the published files.

## Public evidence

- [Service-path summary](summaries/noop_path_summary.csv) contains 12 data rows.
- [CPU placement summary](summaries/pinning_verify_summary.csv) contains 24 data rows. Five rows have no reported standard deviation. Treat these values as unavailable.

The public package contains summary tables only. The original run directories and signature pools remain outside this package.

## Example at 32 workers

The ML-DSA rows report 66,225.97 verifications/s and P99 of 3.324 ms without pinning. With the one-to-one mapping on logical CPUs 0–7, the values were 71,454.77 verifications/s and 4.445 ms. A higher observed rate coincided with a longer tail. These two rows cannot establish a general placement recommendation.

Five `verify_per_sec_stdev` cells are blank for the one-to-one mapping. They cover ML-DSA at c8 and all four `slhdsa` rows. Do not impute zeros. The label `slhdsa` is a workload label. This summary does not independently identify the library version.
