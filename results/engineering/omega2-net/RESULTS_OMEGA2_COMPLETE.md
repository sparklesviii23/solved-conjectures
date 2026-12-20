# Ω²-Net numerical preflight

(c) 2026 Vlad-Andrei Pomirleanu

The primary operator uses four scaling rounds and a symmetric capacity projection. The uncapped map failed the capacity limit. The [integer interval certificate](tests/test_certificate.py) bounds row 6 above 0.5198 for capacity 0.5. The [derivation](MATHEMATICS_OMEGA2.md) describes the two dense references.

| Engine | Kernel | Max. absolute entry error | Maximum row mass | Capacity |
|---|---|---:|---:|---|
| cpu | literal | 0.0000000466 | 0.5198436975 | FAIL |
| cpu | corrected | 0.0000000466 | 0.4842043499 | PASS |
| mlx | literal | 0.0000000466 | 0.5198436975 | FAIL |
| mlx | corrected | 0.0000000466 | 0.4842043499 | PASS |
| metal | literal | 0.0000000372 | 0.5198437116 | FAIL |
| metal | corrected | 0.0000000349 | 0.4842043425 | PASS |

Each local path passed the 85 original tests and nine component and certificate tests. Pivot indices matched across the three paths on six inputs. The model padding test compares outputs and derivatives at four orders.

The table applies to the factorization only. Model checks use separate records.

The 558 distributed files, 101 legacy files and four data archives matched at both checks. Posted expenditure was USD 10.55311888. New charges were USD 3.44674681. Open reservations were USD 0. The final container count was zero.

## Numerical qualification

Each row uses six cases at each checkpoint. The reference is Metal. The error is the largest relative maximum norm across individual arrays. Each case must reproduce the same bytes in two further executions.

| Path | Capped entry error | Padding error | Initial passes | Initial maximum | Fitted passes | Fitted maximum | Verdict |
|---|---:|---:|---:|---:|---:|---:|---|
| cpu | 4.65773938e-08 | 4.17232513e-07 | 6 | 7.05181277e-06 | 6 | 5.84681403e-06 | PASS |
| mlx | 4.65773938e-08 | 5.96046448e-07 | 6 | 7.39550104e-06 | 6 | 7.54248158e-06 | PASS |
| metal | 3.49254177e-08 | 1.1920929e-07 | 6 | 0 | 6 | 0 | PASS |
| L4 | 2.07582583e-08 | 1.1920929e-07 | 6 | 6.65705434e-06 | 6 | 4.51822588e-06 | PASS |
| A100-80GB | 4.65773938e-08 | 8.94069672e-08 | 6 | 4.22763027e-06 | 6 | 4.9638554e-06 | PASS |

## Development trials

These trials used the earlier fitted weights. Each row gives the worst relative derivative error over six cases. The final trial used ordered products for tree transport. Its fitted failure remains in the record. The current fit repeats the same update schedule with ordered products.

| L4 record | Initial maximum | Fitted maximum |
|---|---:|---:|
| preflight-l4 | 7.61608875e-06 | 1.32899708e-05 |
| reduction-l4 | 1.06665207e-05 | 4.87940549e-06 |
| rotation-l4 | 9.05647619e-06 | 1.07860515e-05 |
| rows-l4 | 1.09683824e-05 | 1.01440168e-05 |
| product-l4 | 6.65705434e-06 | 2.08659565e-05 |

## Graph timing

The clock includes the objective and derivatives. It excludes the optimizer. Each entry gives the median duration in milliseconds.

| Record | Order | Eager | Replay | Maximum absolute difference |
|---|---:|---:|---:|---:|
| product-l4 | 20 | 373.395 | 22.991 | 0 |
| product-l4 | 31 | 390.649 | 23.204 | 0 |
| product-l4 | 48 | 339.711 | 26.998 | 0 |
| product-l4 | 57 | 339.686 | 27.234 | 0 |
| refit-l4 | 20 | 405.452 | 23.406 | 0 |
| refit-l4 | 31 | 511.336 | 23.718 | 0 |
| refit-l4 | 48 | 374.908 | 27.507 | 0 |
| refit-l4 | 57 | 363.846 | 27.783 | 0 |
| rotation-a100 | 20 | 239.012 | 32.418 | 0 |
| rotation-a100 | 31 | 241.915 | 32.596 | 0 |
| rotation-a100 | 48 | 260.175 | 37.513 | 0 |
| rotation-a100 | 57 | 234.768 | 37.542 | 0 |

## Qualification and scope

The three comparisons with Metal passed all 18 initialized and 18 fitted cases. MLX CPU passed separately. The earlier fitted failure remains in the development table. The first L4 batch expired after 4,400 seconds. All three original R2 processes reached the 240-second deadline. The R2 retry used a 700-second deadline and the same 60-second update clock. The tables include the separately recorded retries. The primary numerical lock remains unchanged. The first A100 process at order 65,536 expired after 150 seconds. The retry allowed 680 seconds with the same three timed updates.

The restricted support uses supplied edges and chain neighbors. The model ranks available candidates within that support. Graph timing covers the objective and derivatives. It excludes optimizer work. The small-order replay target of 8 ms failed on L4.


## Locked evaluations and separately recorded retries

[Per-input groups, validation controls, individual seeds and timing records](results/combined.json). Each ratio uses the calls within one seed. The uniform control samples without replacement at the observed call count for each case. The probability of zero hits assumes independent samples across cases.

### M4 · A

| Method | Seed | rmsd | agreement | contacts | overlap | reflected | latency_ms | steps | step_mean_ms | peak_mib |
|---|---|---|---|---|---|---|---|---|---|---|
| Ω²-Net | 0 | 4.68691 | 0.429611 | 0.978009 | 0.0088558 | 0.5 | 30.6428 | 3831 | 156.646 | 501.197 |
| Ω²-Net | 1 | 4.72484 | 0.424606 | 0.969907 | 0.00930693 | 0.486111 | 30.8974 | 3828 | 156.766 | 500.818 |
| Ω²-Net | 2 | 4.68621 | 0.428377 | 0.959491 | 0.00816435 | 0.458333 | 31.2151 | 3786 | 158.503 | 501.208 |

| Method | rmsd | agreement | contacts | overlap | reflected | latency_ms | steps | step_mean_ms | peak_mib |
|---|---|---|---|---|---|---|---|---|---|
| Dense | 4.6646 | 0.438569 | 0.962577 | 2.3067 | — | 317.512 | 1253.67 | — | 2887.96 |
| Pairmixer | 4.44163 | 0.441716 | 0.992284 | 2.07594 | — | 98.5434 | 3138.33 | — | 1936.99 |
| EGNN | 7.51217 | 0.317476 | 0.513117 | 0.425647 | — | 5.48683 | 49243.3 | — | 609.794 |
| KBC-Net | 4.50965 | 0.495066 | 0.990355 | 5.71824e-05 | — | 76.6923 | 3508.33 | — | 3000.02 |
| GMT-v1 | 6.78075 | 0.367335 | 0.498071 | 0.266652 | — | 69.5494 | 7090.33 | — | 1013.87 |
| BMH-Net | 6.3998 | 0.373601 | 0.483796 | 0.421023 | — | 36.2328 | 6311.67 | — | 1572.4 |
| Ω-Net | 4.41987 | 0.480993 | 0.982639 | 0.153165 | 0.486111 | 52.0659 | 5966.67 | 100.591 | 920.358 |
| Ω²-Net | 4.69932 | 0.427531 | 0.969136 | 0.00877569 | 0.481481 | 30.9184 | 3815 | 157.305 | 501.074 |

### M4 · D

| Method | Seed | sq | dist | latency_ms | steps | step_mean_ms | peak_mib |
|---|---|---|---|---|---|---|---|
| Ω²-Net | 0 | 0.592162 | 0.371469 | 29.445 | 2193 | 136.826 | 257.49 |
| Ω²-Net | 1 | 0.589937 | 0.374655 | 30.1264 | 2181 | 137.561 | 257.546 |
| Ω²-Net | 2 | 0.562051 | 0.352394 | 28.4565 | 2177 | 137.823 | 257.533 |

| Method | sq | dist | latency_ms | steps | step_mean_ms | peak_mib |
|---|---|---|---|---|---|---|
| Dense | 0.570117 | 0.398056 | — | 2964 | — | 1754.43 |
| Pairmixer | 0.584554 | 0.407343 | — | 4350.33 | — | 1503.09 |
| EGNN | 0.637407 | 0.392084 | — | 29875.7 | — | 288.233 |
| KBC-Net | 0.382409 | 0.240279 | — | 2638 | — | 1777.01 |
| GMT-v1 | 0.670759 | 0.401363 | — | 4656 | — | 423.63 |
| BMH-Net | 0.62896 | 0.393532 | — | 3616 | — | 660.226 |
| Ω-Net | 0.409012 | 0.255493 | 19.2645 | 4762.33 | 63.0914 | 476.945 |
| Ω²-Net | 0.581383 | 0.366173 | 29.3427 | 2183.67 | 137.403 | 257.523 |

| Criterion | Verdict |
|---|---|
| D1 | PASS |
| D2 | FAIL |
| D3 | PASS |
| Distance below KBC-Net | FAIL |

### L4 · A

| Method | Seed | rmsd | agreement | contacts | overlap | reflected | latency_ms | steps | step_mean_ms | peak_mib |
|---|---|---|---|---|---|---|---|---|---|---|
| Ω²-Net | 0 | 4.60771 | 0.438564 | 0.988426 | 0.00654664 | 0.5 | 121.273 | 8427 | 71.2034 | 302.747 |
| Ω²-Net | 1 | 4.6561 | 0.43489 | 0.967593 | 0.00734587 | 0.513889 | 126.214 | 8491 | 70.6669 | 306.474 |
| Ω²-Net | 2 | 4.65525 | 0.434616 | 0.961806 | 0.00709353 | 0.486111 | 124.682 | 8484 | 70.7292 | 302.747 |

| Method | rmsd | agreement | contacts | overlap | reflected | latency_ms | steps | step_mean_ms | peak_mib |
|---|---|---|---|---|---|---|---|---|---|
| Dense | 4.36538 | 0.452274 | 0.981096 | 2.01351 | — | 98.5266 | 2439.67 | — | 1196.19 |
| Pairmixer | 4.30254 | 0.451168 | 0.993441 | 2.23024 | — | 103.183 | 3555.67 | — | 1113.22 |
| EGNN | 6.31332 | 0.374684 | 0.615741 | 0.55784 | — | 36.3635 | 10622 | — | 227.153 |
| KBC-Net | 4.60396 | 0.487352 | 0.984182 | 1.42956e-05 | — | 136.919 | 1102 | — | 4951.08 |
| Ω-Net | 4.41391 | 0.482542 | 0.982639 | 0.222294 | 0.50463 | 65.0957 | 18003 | 33.3307 | 323.047 |
| Ω²-Net | 4.63968 | 0.436023 | 0.972608 | 0.00699535 | 0.5 | 124.057 | 8467.33 | 70.8665 | 303.989 |

| Criterion | Verdict |
|---|---|
| All peaks below 350 MiB | PASS |
| RMSD below Pairmixer | FAIL |

### L4 · D

| Method | Seed | sq | dist | latency_ms | steps | step_mean_ms | peak_mib |
|---|---|---|---|---|---|---|---|
| Ω²-Net | 0 | 0.544653 | 0.339808 | 122.046 | 6369 | 47.112 | 212.131 |
| Ω²-Net | 1 | 0.597012 | 0.367289 | 121.473 | 6366 | 47.1285 | 229.779 |
| Ω²-Net | 2 | 0.584773 | 0.366827 | 121.461 | 6374 | 47.0667 | 212.131 |

| Method | sq | dist | latency_ms | steps | step_mean_ms | peak_mib |
|---|---|---|---|---|---|---|
| Dense | 0.594289 | 0.414171 | — | 2213.33 | — | 324.519 |
| Pairmixer | 0.583975 | 0.407945 | — | 3919.33 | — | 306.567 |
| EGNN | 0.633359 | 0.387302 | — | 5420 | — | 117.079 |
| KBC-Net | 0.385147 | 0.241804 | — | 685.667 | — | 3389.68 |
| Ω-Net | 0.405478 | 0.253551 | 43.2082 | 15550.7 | 19.2931 | 232.145 |
| Ω²-Net | 0.575479 | 0.357975 | 121.66 | 6369.67 | 47.1024 | 218.014 |

| Criterion | Verdict |
|---|---|
| D1 | PASS |
| D2 | FAIL |
| D3 | PASS |
| Distance below KBC-Net | FAIL |

### L4 · R1

| Method | Seed | rmsd | agreement | tm | overlap | reflected | latency_ms | steps | step_mean_ms | peak_mib | hits | calls | pairs | fp | cases_hit | precision | recall | uniform_hits | uniform_none |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Ω²-Net | 0 | 17.1973 | 0.236562 | 0.0370987 | 0.00374252 | 0.5 | 122.325 | 749 | 80.179 | 287.821 | 0 | 1463 | 52 | 1463 | 0 | 0 | 0 | 3.80295 | 0.0188499 |
| Ω²-Net | 1 | 16.3307 | 0.248117 | 0.0455796 | 0.00403901 | 0.117647 | 123.755 | 846 | 70.939 | 287.821 | 0 | 1126 | 52 | 1126 | 0 | 0 | 0 | 3.20704 | 0.0359455 |
| Ω²-Net | 2 | 17.0308 | 0.247906 | 0.0385365 | 0.00305654 | 0.823529 | 122.192 | 842 | 71.2643 | 287.821 | 0 | 986 | 52 | 986 | 0 | 0 | 0 | 2.08705 | 0.11806 |

| Method | rmsd | agreement | tm | overlap | reflected | latency_ms | steps | step_mean_ms | peak_mib | hits | pairs | cases_hit | precision | uniform_hits | uniform_none |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Dense | 16.8012 | 0.16718 | 0.0416214 | 0.247026 | — | 22.2488 | 371.333 | — | 327.709 | — | — | — | — | — | — |
| Pairmixer | 16.7048 | 0.168842 | 0.0462088 | 0.243883 | — | 11.8678 | 800 | — | 353.448 | — | — | — | — | — | — |
| EGNN | 24.3801 | 0.0970626 | 0.0225395 | 0.132859 | — | 36.9061 | 1045.67 | — | 115.481 | — | — | — | — | — | — |
| KBC-Net | 18.9587 | 0.289519 | 0.0349349 | 0.00416833 | — | 142.068 | 139.333 | — | 3421.52 | — | — | — | — | — | — |
| Ω-Net | 15.6417 | 0.348012 | 0.045493 | 0.0573526 | 0.5 | 44.1604 | 247 | 246.797 | 245.738 | 0 | 52 | 0 | 0 | 1.27173 | 0.305832 |
| Ω²-Net | 16.8529 | 0.244195 | 0.0404049 | 0.00361269 | 0.480392 | 122.757 | 812.333 | 74.1274 | 287.821 | 0 | 52 | 0 | 0 | 3.03235 | 0.0576186 |

### L4 · R2

| Method | Seed | rmsd | bond | mae | overlap | reflected | latency_ms | steps | step_mean_ms | peak_mib |
|---|---|---|---|---|---|---|---|---|---|---|
| Ω²-Net | 0 | 1.31746 | 0.317104 | 0.548644 | 0.0330247 | 0.448 | 122.812 | 2127 | 28.2096 | 124.913 |
| Ω²-Net | 1 | 1.269 | 0.302214 | 0.507155 | 0.0282023 | 0.44 | 122.663 | 2293 | 26.1672 | 124.913 |
| Ω²-Net | 2 | 1.27444 | 0.300105 | 0.51313 | 0.0250038 | 0.438 | 122.436 | 2289 | 26.2128 | 124.913 |

| Method | rmsd | bond | mae | overlap | reflected | latency_ms | steps | step_mean_ms | peak_mib |
|---|---|---|---|---|---|---|---|---|---|
| Dense | 1.19791 | 0.323318 | 0.464723 | 3.89912 | — | 21.5642 | 481 | — | 92.4819 |
| Pairmixer | 1.20383 | 0.254408 | 0.387006 | 3.68971 | — | 11.3183 | 838.667 | — | 91.2705 |
| EGNN | 1.76558 | 0.327084 | 0.619589 | 0.563306 | — | 36.8862 | 1055.33 | — | 58.4414 |
| KBC-Net | 1.60776 | 0.22311 | 0.508504 | 0.0246638 | — | 141.439 | 146 | — | 1393.18 |
| Ω-Net | 1.1498 | 0.142345 | 0.357538 | 0.0367902 | 0.320667 | 30.4441 | 8541 | 7.0405 | 203.733 |
| Ω²-Net | 1.28697 | 0.306474 | 0.522976 | 0.0287436 | 0.442 | 122.637 | 2236.33 | 26.8632 | 124.913 |

### Scaling

The fit uses log time or log bytes against log order from 2,048 onward. Each fit uses available positive observations.

| Path | Forward α | Forward β | Update α | Update β |
|---|---|---|---|---|
| A100-80GB | 0.585939 | 0.978615 | 1.05332 | 0.989255 |
| L4 | 0.716376 | 0.973412 | 0.989713 | 0.983236 |
| M4 | 0.992245 | 0.65174 | 0.872999 | 0.839886 |

| Validation | Variant | RMSD | Sheet counts |
|---|---|---|---|
| M4_A | full | 4.6932 | {0: 28, 2: 2, 3: 8, 1: 10} |
| M4_A | omit_schur | 4.82267 | {2: 8, 1: 9, 3: 13, 0: 18} |
| M4_A | omit_sink | 4.70432 | {0: 38, 1: 2, 3: 4, 2: 4} |
| M4_A | omit_sheets | 4.69322 | {0: 48} |
| M4_A | omit_chiral | 4.6932 | {0: 28, 2: 2, 3: 8, 1: 10} |
| M4_A | omit_pad | 4.6932 | {0: 28, 2: 2, 3: 8, 1: 10} |
| L4_A | full | 4.62435 | {3: 4, 1: 8, 0: 29, 2: 7} |
| L4_A | omit_schur | 4.67997 | {1: 6, 3: 10, 0: 22, 2: 10} |
| L4_A | omit_sink | 4.63762 | {3: 2, 0: 34, 1: 5, 2: 7} |
| L4_A | omit_sheets | 4.62439 | {0: 48} |
| L4_A | omit_chiral | 4.62435 | {3: 4, 1: 8, 0: 29, 2: 7} |
| L4_A | omit_pad | 4.62435 | {3: 4, 1: 8, 0: 29, 2: 7} |
| L4_R1 | full | 29.0363 | {3: 21, 2: 3, 1: 2, 0: 2} |
| L4_R1 | omit_schur | 28.7338 | {3: 9, 2: 13, 1: 2, 0: 4} |
| L4_R1 | omit_sink | 29.0375 | {1: 7, 0: 14, 2: 2, 3: 5} |
| L4_R1 | omit_sheets | 29.0376 | {0: 28} |
| L4_R1 | omit_chiral | 28.8871 | {3: 21, 2: 3, 1: 2, 0: 2} |
| L4_R1 | omit_pad | 29.0363 | {3: 21, 2: 3, 1: 2, 0: 2} |
| L4_R2 | full | 1.28199 | {0: 277, 1: 20, 2: 2, 3: 1} |
| L4_R2 | omit_schur | 1.28199 | {0: 277, 1: 20, 2: 2, 3: 1} |
| L4_R2 | omit_sink | 1.26618 | {0: 217, 1: 55, 2: 21, 3: 7} |
| L4_R2 | omit_sheets | 1.28189 | {0: 300} |
| L4_R2 | omit_chiral | 1.24894 | {0: 277, 1: 20, 2: 2, 3: 1} |
| L4_R2 | omit_pad | 1.28199 | {0: 277, 1: 20, 2: 2, 3: 1} |

The fresh split failed the overlap check. No replacement was made.
{'train': 24, 'val': 4, 'test': 1}

### Scope and failed runs

The original L4 clocks exclude preprocessing. The retry stores copies of prepared training observations in host memory. No training example remains in a device cache between calls except the active graph buffers. The loss, model, scoring, update clocks and seeds are unchanged. The supplementary plans have a separate digest in results/retry.sha256.

The original Apple profile stops optimizer measurements above order 512. The supplemental profile removes that order cutoff. The same memory guard stopped execution at order 8,192. The Apple update slopes use two points. They do not establish an asymptotic law.

The following list retains the original absent or truncated records even when a separate run supplies a measurement. The holdout has no qualifying split. The test case cannot support a four-method comparison.

### Missing or incomplete records

- results/locked-ad-l4/A_0.json
- results/locked-ad-l4/A_1.json
- results/locked-ad-l4/A_2.json
- results/locked-ad-l4/D_0.json
- results/locked-ad-l4/D_1.json
- results/locked-ad-l4/D_2.json
- results/locked-grid-a100/n65536.json
- results/locked-grid-l4/n32768.json
- results/locked-grid-m4/n1024.json
- results/locked-grid-m4/n2048.json
- results/locked-grid-m4/n4096.json
- results/locked-grid-m4/n8192.json
- results/locked-grid-m4/n16384.json
- results/locked-grid-m4/n32768.json
- results/locked-holdout-l4/Dense_0.json
- results/locked-holdout-l4/Dense_1.json
- results/locked-holdout-l4/Dense_2.json
- results/locked-holdout-l4/Pairmixer_0.json
- results/locked-holdout-l4/Pairmixer_1.json
- results/locked-holdout-l4/Pairmixer_2.json
- results/locked-holdout-l4/Omega-Net_0.json
- results/locked-holdout-l4/Omega-Net_1.json
- results/locked-holdout-l4/Omega-Net_2.json
- results/locked-holdout-l4/Omega2-Net_0.json
- results/locked-holdout-l4/Omega2-Net_1.json
- results/locked-holdout-l4/Omega2-Net_2.json
- results/locked-public-l4/R1_0.json
- results/locked-public-l4/R1_1.json
- results/locked-public-l4/R1_2.json
- results/locked-public-l4/R2_0.json
- results/locked-public-l4/R2_1.json
- results/locked-public-l4/R2_2.json
- results/locked-host-public-l4/R2_0.json
- results/locked-host-public-l4/R2_1.json
- results/locked-host-public-l4/R2_2.json

## Scaling observations

| Device | Order | Forward ms | Forward GB | Update ms | Update GB |
|---|---:|---:|---:|---:|---:|
| A100-80GB | 256 | 96.896 | 0.091109 | 282.78 | 0.24997 |
| A100-80GB | 512 | 105.15 | 0.14496 | 407.69 | 0.41287 |
| A100-80GB | 1024 | 118.27 | 0.25189 | 696.09 | 0.74343 |
| A100-80GB | 2048 | 126.41 | 0.46641 | 1278.2 | 1.4158 |
| A100-80GB | 4096 | 148.72 | 0.8984 | 2540.1 | 2.7816 |
| A100-80GB | 8192 | 220.2 | 1.7574 | 4948.9 | 5.5038 |
| A100-80GB | 16384 | 306.76 | 3.4765 | 11869 | 10.935 |
| A100-80GB | 32768 | 485.22 | 6.9194 | 23537 | 21.829 |
| A100-80GB | 65536 | 998.99 | 13.795 | 46779 | 43.56 |
| L4 | 256 | 122.78 | 0.091109 | 355.77 | 0.24997 |
| L4 | 512 | 140.41 | 0.14496 | 451.01 | 0.41287 |
| L4 | 1024 | 168.82 | 0.25189 | 692.45 | 0.74343 |
| L4 | 2048 | 185.18 | 0.46641 | 1290.3 | 1.4158 |
| L4 | 4096 | 236.54 | 0.8984 | 2342.2 | 2.7816 |
| L4 | 8192 | 352.15 | 1.7574 | 4697.4 | 5.5038 |
| L4 | 16384 | 632.5 | 3.4765 | 10070 | 10.935 |
| L4 | 32768 | 1356 | 6.9194 | — | — |
| M4 | 256 | 33.573 | 0.17388 | 175.65 | 0.51025 |
| M4 | 512 | 41.805 | 0.37419 | 247.46 | 1.0141 |
| M4 | 1024 | 61.541 | 0.85813 | 443.18 | 1.9029 |
| M4 | 2048 | 104.84 | 1.5613 | 714.87 | 3.2278 |
| M4 | 4096 | 197.28 | 2.0164 | 1309.3 | 5.7775 |
| M4 | 8192 | 375.93 | 2.7337 | — | — |
| M4 | 16384 | 756.06 | 4.8295 | — | — |
| M4 | 32768 | 1668.3 | 9.6559 | — | — |

## R1 groups by input digest

Each row pools cases with identical input arrays within one seed.

| Seed | Digest prefix | Cases | Hits | Calls | Pairs | Expected uniform hits |
|---|---|---:|---:|---:|---:|---:|
| 0 | 9fea20f4e8e20907 | 1 | 0 | 42 | 0 | 0 |
| 0 | a0b491f97cfc2875 | 5 | 0 | 350 | 35 | 2.9878 |
| 0 | 2bf9333179c9529b | 9 | 0 | 405 | 0 | 0 |
| 0 | 954ea5fa30b1efb0 | 2 | 0 | 72 | 5 | 0.24291 |
| 0 | 7dfcf7c377d1f992 | 7 | 0 | 203 | 7 | 0.3048 |
| 0 | 3d921ee41ee89352 | 3 | 0 | 96 | 3 | 0.13656 |
| 0 | 33ecf1002c64a6cd | 5 | 0 | 200 | 0 | 0 |
| 0 | ef4c73626d6bb1ba | 1 | 0 | 49 | 0 | 0 |
| 0 | e7749eb9154a7259 | 1 | 0 | 46 | 2 | 0.13087 |
| 1 | 9fea20f4e8e20907 | 1 | 0 | 47 | 0 | 0 |
| 1 | a0b491f97cfc2875 | 5 | 0 | 285 | 35 | 2.4329 |
| 1 | 2bf9333179c9529b | 9 | 0 | 198 | 0 | 0 |
| 1 | 954ea5fa30b1efb0 | 2 | 0 | 76 | 5 | 0.25641 |
| 1 | 7dfcf7c377d1f992 | 7 | 0 | 161 | 7 | 0.24174 |
| 1 | 3d921ee41ee89352 | 3 | 0 | 84 | 3 | 0.11949 |
| 1 | 33ecf1002c64a6cd | 5 | 0 | 175 | 0 | 0 |
| 1 | ef4c73626d6bb1ba | 1 | 0 | 45 | 0 | 0 |
| 1 | e7749eb9154a7259 | 1 | 0 | 55 | 2 | 0.15647 |
| 2 | 9fea20f4e8e20907 | 1 | 0 | 34 | 0 | 0 |
| 2 | a0b491f97cfc2875 | 5 | 0 | 165 | 35 | 1.4085 |
| 2 | 2bf9333179c9529b | 9 | 0 | 297 | 0 | 0 |
| 2 | 954ea5fa30b1efb0 | 2 | 0 | 62 | 5 | 0.20918 |
| 2 | 7dfcf7c377d1f992 | 7 | 0 | 161 | 7 | 0.24174 |
| 2 | 3d921ee41ee89352 | 3 | 0 | 72 | 3 | 0.10242 |
| 2 | 33ecf1002c64a6cd | 5 | 0 | 110 | 0 | 0 |
| 2 | ef4c73626d6bb1ba | 1 | 0 | 41 | 0 | 0 |
| 2 | e7749eb9154a7259 | 1 | 0 | 44 | 2 | 0.12518 |
