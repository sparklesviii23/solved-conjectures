# KBC-Net numerical results

Vlad-Andrei Pomirleanu

**22 PASS · 2 FAIL · 24 criteria**

## Acceptance criteria

The criteria in `src/kbc/criteria.py` apply to the values before rounding. The reference date is 2026-12-18, before the locked KBC benchmark runs.

| ID | Criterion | Limit | Result | Verdict |
| --- | --- | --- | --- | --- |
| I1 | Cross factorisation and triangle products against dense products, p = N = 32 | < 1e-05 | 3.16e-06 | **PASS** |
| I2 | Exact residual on every active edge | < 1e-06 | 2.38e-07 | **PASS** |
| I3 | Segment-pair SNR kept by r_s = 32 sample modes; time at N = 32,768 | > 90%; < 5 ms | 112%; 4.51 ms | **PASS** |
| I4 | Krein operator against D^2; spectral start, Kabsch RMSD | < 1e-06; < 0.001 | 8.19e-08; 2.47e-07 | **PASS** |
| I5 | Stress decrease; SE(3) equivariance; Cayley-Menger rank; triangle inequality | strict; < 1e-05; < 1e-06; 0 of ≥ 2,000,000 | strict; 2.24e-07; 9.51e-16; 0 of 2,097,152 | **PASS** |
| I6 | NumPy calls and host transfers in forward; CPU-stream uses in source | 0; 0 | 0; 0 | **PASS** |
| I7 | Finite, non-zero gradients, 6 variants | 0 bad tensors | 0 of 2104 | **PASS** |
| A1 | RMSD below Dense (3-seed mean) | < 4.50761 | 4.50965 ± 0.06002 | **FAIL** |
| A2 | Distance agreement above Dense (3-seed mean) | > 0.447 | 0.495 ± 0.001 | **PASS** |
| A3 | Near-pair recovery (3-seed mean) | > 0.9 | 0.99 ± 0.01 | **PASS** |
| A4 | Overlap rate (3-seed mean) | < 0.3% | 0.000057 ± 0.000050% | **PASS** |
| A5 | Inference latency at N = 256 below Dense | < 193.3 ms | 76.7 ± 4.4 ms | **PASS** |
| A6 | Peak training memory below Dense | < 2.85 GiB | 2.93 ± 0.00 GiB | **FAIL** |
| B1 | KBC-Full agreement above KBC-NoCondense (seed 0) | Δ > 0 | 0.494683 vs 0.492526; Δ +0.002157 (\|Δ\| < 0.03) | **PASS** |
| B2 | KBC-Full agreement above KBC-NoTriAtt (seed 0) | Δ > 0 | 0.494683 vs 0.493053; Δ +0.001630 (\|Δ\| < 0.03) | **PASS** |
| B3 | KBC-Full agreement above KBC-NoSMACOF (seed 0) | Δ > 0 | 0.494683 vs 0.475590; Δ +0.019093 (\|Δ\| < 0.03) | **PASS** |
| B4 | KBC-Full agreement above KBC-NoKreinMDS (seed 0) | Δ > 0 | 0.494683 vs 0.493621; Δ +0.001062 (\|Δ\| < 0.03) | **PASS** |
| B5 | KBC-Full agreement above KBC-NoSparse (seed 0) | Δ > 0 | 0.494683 vs 0.479519; Δ +0.015164 (\|Δ\| < 0.03) | **PASS** |
| C1 | Forward time exponent, N ≥ 2,048 through 32,768 | α ≤ 1.15 | α = 1.05 | **PASS** |
| C2 | Peak memory exponent; N = 32,768 inside the limit | β ≤ 1.05; < 10.5 GiB | β = 0.68; 6.17 GiB | **PASS** |
| C3 | Preprocessing time exponent | α ≤ 1.15 | α = 0.99 | **PASS** |
| D1 | Falsifier: squared-distance error at or above the output rank bound | ≥ 0.179 | 0.383 | **PASS** |
| D2 | Falsifier: distance error ≤ 1.25 × SMACOF | ≤ 0.2773 | 0.2402 (ratio 1.08) | **PASS** |
| D3 | Falsifier: distance error below Dense after MDS | < 0.421 | 0.240 | **PASS** |

## Benchmark A

The comparison uses the same test set for each method. The reference files supply the Dense, GMT-Full v1 and BMH-Full results.

The test set contains 72 point sets. The time limit for each run is 600 s.

The symbol ± gives the sample standard deviation across seeds. RMSD uses the input coordinate unit.

| Metric | Dense | GMT-Full v1 | BMH-Full | KBC-Full |
| --- | --- | --- | --- | --- |
| Training seeds | 1 | 1 | 3 | 3 |
| Parameters | 762,049 | 747,133 | 751,949 | 763,878 |
| Kabsch RMSD | 4.50761 | 6.28556 | 6.39980 ± 0.10852 | 4.50965 ± 0.06002 |
| Distance agreement | 0.447 | 0.402 | 0.374 ± 0.024 | 0.495 ± 0.001 |
| Near-pair recovery | 0.98 | 0.49 | 0.48 ± 0.09 | 0.99 ± 0.01 |
| Overlap rate (%) | 2.372866 | 0.200439 | 0.421023 ± 0.203873 | 0.000057 ± 0.000050 |
| Inference latency, N = 256 (ms) | 193.3 | 70.8 | 36.2 ± 5.7 | 76.7 ± 4.4 |
| Peak training memory (MiB) | 2923 | 1047 | 1572 ± 7 | 3000 ± 0 |
| Peak inference memory, N = 256 (MiB) | 1694 | 249 | 668 ± 5 | 1605 ± 0 |
| Epochs in the budget | 8.4 | 37.3 | 33.2 ± 2.7 | 18.5 ± 0.4 |
| Forward time exponent | 2.94 | 1.25 | 1.01 | 1.05 |
| Preprocessing time exponent | n/a | n/a | 1.35 | 0.99 |
| Falsifier distance error | 0.421 (after MDS) | 0.401 | 0.394 | 0.240 |

| Seed | RMSD | Agreement | Near-pair recovery | Overlap (%) | Best step | Steps |
| --- | --- | --- | --- | --- | --- | --- |
| 0 | 4.4915 | 0.494683 | 0.99653 | 8.58e-05 | 1342 | 3427 |
| 1 | 4.5766 | 0.494666 | 0.98958 | 8.58e-05 | 2861 | 3578 |
| 2 | 4.4608 | 0.495848 | 0.98495 | 0.00000 | 2475 | 3520 |

| N | Dense agreement | GMT-Full v1 agreement | BMH-Full agreement | KBC-Full agreement |
| --- | --- | --- | --- | --- |
| 64 | 0.53889 | 0.44860 | 0.42548 | 0.59733 |
| 128 | 0.43618 | 0.40348 | 0.36788 | 0.48585 |
| 256 | 0.36582 | 0.35427 | 0.32744 | 0.40202 |

## Benchmark B

Each component test uses seed 0. The range of KBC-Full agreement across seeds is 0.001182.

A positive difference satisfies the criterion. A single seed cannot establish the effect across seeds.

All absolute differences are below the resolution of 0.03.

| Method | Parameters | RMSD | Agreement | Full minus variant | Steps |
| --- | --- | --- | --- | --- | --- |
| KBC-Full | 763878 | 4.4915 | 0.494683 | +0.000000 | 3427 |
| KBC-NoCondense | 762242 | 4.5169 | 0.492526 | +0.002157 | 3863 |
| KBC-NoTriAtt | 511974 | 4.5230 | 0.493053 | +0.001630 | 5273 |
| KBC-NoSMACOF | 763813 | 4.4098 | 0.475590 | +0.019093 | 3425 |
| KBC-NoKreinMDS | 768489 | 4.4491 | 0.493621 | +0.001062 | 3420 |
| KBC-NoSparse | 760642 | 4.4939 | 0.479519 | +0.015164 | 3823 |

## Benchmark C

The Apple M4 Pro uses a fixed chunk size for the fits. The fits use N ≥ 2,048.

| N | Forward (ms) | Peak memory (MiB) | Preprocessing (ms) |
| --- | --- | --- | --- |
| 256 | 224.082 | 125.385 | 15.152 |
| 512 | 294.958 | 247.456 | 27.453 |
| 1024 | 457.336 | 491.568 | 53.592 |
| 2048 | 777.427 | 979.807 | 116.389 |
| 4096 | 1509.986 | 1212.288 | 254.960 |
| 8192 | 3177.801 | 1679.273 | 502.871 |
| 16384 | 6743.166 | 3354.249 | 971.061 |
| 32768 | 14146.919 | 6319.327 | 1823.586 |

| Quantity | Exponent |
| --- | --- |
| Forward time α | 1.053017 |
| Peak memory β | 0.684666 |
| Preprocessing time α | 0.986878 |
| Total time α | 1.044647 |

The peak includes active and cached memory for the watchdog measurement. The watchdog recorded 7.611 GiB.

The limit is 10.5 GiB. The MLX cache limit is 2 GiB.

The original estimate fields had an extra conversion to GiB. The corrected estimates do not change the measured peaks or the fits.

## Benchmark D

The target has no marked pairs. The JSON file uses null for the undefined recovery ratio.

The target dimension is 10. The squared distance matrix has rank 12. The time limit is 300 s.

| Method | Relative distance error | Relative squared distance error |
| --- | --- | --- |
| Rank bound | — | 0.178591 |
| SMACOF | 0.221853 | 0.370309 |
| Dense after MDS | 0.420887 | 0.603154 |
| GMT-Full v1 | 0.401363 | 0.670759 |
| BMH-Full | 0.393532 | 0.628960 |
| KBC-Full | 0.240236 | 0.382545 |

| Stage | Relative distance error |
| --- | --- |
| spectral | 0.428620 |
| scale | 0.291827 |
| 1 | 0.249844 |
| 2 | 0.243152 |
| 3 | 0.241144 |
| 4 | 0.240545 |
| 5 | 0.240285 |
| 6 | 0.240242 |
| separate | 0.240236 |

## Development check

The initial schedule uses 100 steps. Cosine decay reduces the rate to 5.0% of its maximum.

The exponential moving average has a maximum coefficient of 0.998. The highest validation agreement occurs at step 1629.

| Time (s) | Step | Validation agreement | Validation RMSD |
| --- | --- | --- | --- |
| 90.0 | 534.0 | 0.4755 | 4.7 |
| 180.0 | 1091.0 | 0.4935 | 4.5 |
| 270.0 | 1629.0 | 0.4967 | 4.48 |
| 300.0 | 1804.0 | 0.4965 | 4.51 |

## Reproduction

The input files are `results/kbc_*.json`. The source hashes are in `results/kbc_code_lock/sha256_before_runs.txt`.

```bash
./reproduce_kbc.sh
```
