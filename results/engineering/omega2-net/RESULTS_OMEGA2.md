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

## Locked evaluations

[Per-input groups, validation controls, individual seeds and timing records](results/measurements.json). Each ratio uses the calls within one seed. The uniform control samples without replacement at the observed call count for each case. The probability of zero hits assumes independent samples across cases.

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

### Scaling

The fit uses log time or log bytes against log order from 2,048 onward. Each fit uses available positive observations.

| Path | Forward α | Forward β | Update α | Update β |
|---|---|---|---|---|
| A100-80GB | 0.492543 | 0.973412 | 1.06297 | 0.986808 |
| L4 | 0.716376 | 0.973412 | 0.989713 | 0.983236 |
| M4 | 0.992245 | 0.65174 | — | — |

| Validation | Variant | RMSD | Sheet counts |
|---|---|---|---|
| M4_A | full | 4.6932 | {0: 28, 2: 2, 3: 8, 1: 10} |
| M4_A | omit_schur | 4.82267 | {2: 8, 1: 9, 3: 13, 0: 18} |
| M4_A | omit_sink | 4.70432 | {0: 38, 1: 2, 3: 4, 2: 4} |
| M4_A | omit_sheets | 4.69322 | {0: 48} |
| M4_A | omit_chiral | 4.6932 | {0: 28, 2: 2, 3: 8, 1: 10} |
| M4_A | omit_pad | 4.6932 | {0: 28, 2: 2, 3: 8, 1: 10} |

The fresh split failed the overlap check. No replacement was made.
{'train': 24, 'val': 4, 'test': 1}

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
