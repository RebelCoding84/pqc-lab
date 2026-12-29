# Ryzen 9 9950X · Local KEM operations on 1 March 2026

The [seven reports](results/) cover three local profiles with three repeats at 32 and 64 workers, plus two repeats at 128 workers for ML-KEM + HQC. Each repeat used a 10-second warm-up and a 60-second measurement window. See the [reported values and build limitations](report.md).

For ML-KEM + HQC, mean throughput at 32, 64 and 128 workers was 501.78, 501.74 and 504.58 operations/s. Mean run-level P99 increased from 81.40 to 219.18 and 555.60 ms respectively. The 128-worker point has fewer repeats.

For ML-KEM-768 and ML-KEM + FrodoKEM, throughput was lower at 64 workers than at 32. The two observations per profile cannot resolve the onset of saturation. No queue size or cache pressure was measured. These lab results give no direct production sizing or end-to-end TLS guarantee.
