### Phase 0: v2 block memory audit (fp16, r = 8, C = 128, b = 64)

| N | block peak | resident near | resident far core | bases | live a, b | live y | contraction scratch | allocator cache after block |
|---|---|---|---|---|---|---|---|---|
| 2048 | 3.30 | 0.129 | 0.016 | 0.004 | 0.55 | 0.27 | 2.33 | 1.83 |
| 4096 | 6.46 | 0.270 | 0.062 | 0.008 | 1.20 | 0.60 | 4.30 | 3.65 |

Per-step trace (GB): N=2048: resident state peak 0.00 / cache 0.00, stage A (a, b states) peak 1.66 / cache 2.01, stage B (contract) peak 3.30 / cache 4.97, after del a, b peak 0.00 / cache 5.51, after clear_cache peak 0.00 / cache 0.00, stage C peak 1.54 / cache 1.83; N=4096: resident state peak 0.00 / cache 0.00, stage A (a, b states) peak 3.68 / cache 4.00, stage B (contract) peak 6.46 / cache 8.68, after del a, b peak 0.00 / cache 9.88, after clear_cache peak 0.00 / cache 0.00, stage C peak 3.35 / cache 3.65

| v3 (same settings, p = 16, G = 8) | block peak | resident state | live y | allocator cache |
|---|---|---|---|---|
| N = 2048 | 0.59 | 0.156 | 0.156 | 1.00 |
| N = 4096 | 1.42 | 0.386 | 0.386 | 1.17 |

### EXP 8: 48-block drift (N = 512, C = 128, b = 32) and one-block latency (N = 2048, fp16, b = 64)

**Grid, family A, cross-fiber bases every block**

| G | r | p | drift | latency ms | kappa max | kappa median | guard pivots |
|---|---|---|---|---|---|---|---|
| 1 | 8 | 8 | 9.13% | 292 | 4.80 | 2.75 | 0 |
| 1 | 8 | 12 | 8.65% | 332 | 3.89 | 2.40 | 0 |
| 1 | 8 | 16 | 8.28% | 352 | 3.36 | 2.18 | 0 |
| 1 | 12 | 12 | 3.93% | 396 | 5.01 | 2.55 | 0 |
| 1 | 12 | 18 | 3.63% | 448 | 3.39 | 2.14 | 0 |
| 1 | 12 | 24 | 3.35% | 506 | 2.47 | 1.75 | 0 |
| 1 | 16 | 16 | 3.02% | 491 | 5.81 | 2.59 | 0 |
| 1 | 16 | 24 | 2.51% | 633 | 2.68 | 1.86 | 0 |
| 1 | 16 | 32 | 2.01% | 687 | 1.00 | 1.00 | 0 |
| 4 | 8 | 8 | 13.32% | 306 | 9.88 | 2.53 | 299 |
| 4 | 8 | 12 | 11.71% | 341 | 3.39 | 2.26 | 0 |
| 4 | 8 | 16 | 10.68% | 368 | 2.84 | 1.89 | 0 |
| 4 | 12 | 12 | 8.18% | 465 | 9.95 | 2.55 | 641 |
| 4 | 12 | 18 | 4.75% | 485 | 3.88 | 2.00 | 0 |
| 4 | 12 | 24 | 3.98% | 550 | 2.13 | 1.54 | 0 |
| 4 | 16 | 16 | 3.14% | 605 | 9.82 | 2.32 | 817 |
| 4 | 16 | 24 | 2.09% | 631 | 3.75 | 1.69 | 0 |
| 4 | 16 | 32 | 1.85% | 758 | 1.00 | 1.00 | 0 |
| 8 | 8 | 8 | 10.61% | 354 | 9.94 | 2.22 | 694 |
| 8 | 8 | 12 | 9.88% | 336 | 5.43 | 2.20 | 23 |
| 8 | 8 | 16 | 8.87% | 380 | 3.00 | 1.94 | 0 |
| 8 | 12 | 12 | 5.40% | 504 | 7.98 | 2.22 | 1320 |
| 8 | 12 | 18 | 4.86% | 526 | 4.55 | 2.05 | 0 |
| 8 | 12 | 24 | 4.16% | 610 | 2.26 | 1.53 | 0 |
| 8 | 16 | 16 | 2.19% | 689 | 9.98 | 2.24 | 1051 |
| 8 | 16 | 24 | 1.74% | 685 | 4.37 | 1.71 | 0 |
| 8 | 16 | 32 | 1.55% | 1136 | 1.00 | 1.00 | 0 |
| 16 | 8 | 8 | 10.93% | 616 | 9.87 | 2.37 | 987 |
| 16 | 8 | 12 | 8.40% | 460 | 9.43 | 2.23 | 11 |
| 16 | 8 | 16 | 8.03% | 525 | 3.43 | 1.90 | 0 |
| 16 | 12 | 12 | 3.46% | 696 | 9.99 | 2.24 | 1414 |
| 16 | 12 | 18 | 3.06% | 690 | 8.35 | 2.04 | 2 |
| 16 | 12 | 24 | 2.77% | 806 | 2.99 | 1.55 | 0 |
| 16 | 16 | 16 | 1.86% | 1092 | 9.95 | 2.09 | 1394 |
| 16 | 16 | 24 | 1.57% | 919 | 5.29 | 1.69 | 0 |
| 16 | 16 | 32 | 1.40% | 1152 | 1.00 | 1.00 | 0 |

**Refresh modes (G = 8)**

| family | r | p | static_basis | bug_every_2 | bug_fiber | hybrid_exact_4 |
|---|---|---|---|---|---|---|
| A_outerplanar | 8 | 12 | 12.02% (247 ms) | 10.35% (348 ms) | 9.88% (336 ms) | 4.55% (985 ms) |
| A_outerplanar | 16 | 24 | 2.40% (900 ms) | 1.90% (686 ms) | 1.74% (685 ms) | 1.10% (1320 ms) |
| B_genus1 | 8 | 12 | 11.81% (247 ms) | 10.01% (348 ms) | 9.60% (336 ms) | 4.53% (985 ms) |
| B_genus1 | 16 | 24 | 2.38% (900 ms) | 1.82% (686 ms) | 1.64% (685 ms) | 1.08% (1320 ms) |
| C_delaunay | 8 | 12 | 3.30% (247 ms) | 2.59% (348 ms) | 2.35% (336 ms) | 1.83% (985 ms) |
| C_delaunay | 16 | 24 | 1.22% (900 ms) | 0.91% (686 ms) | 0.84% (685 ms) | 0.64% (1320 ms) |

**Configurations run on all three families (bug_fiber)**

| G | r | p | A | B | C | max | latency ms |
|---|---|---|---|---|---|---|---|
| 1 | 8 | 8 | 9.13% | 9.43% | 2.36% | 9.43% | 292 |
| 1 | 8 | 12 | 8.65% | 8.58% | 2.28% | 8.65% | 332 |
| 8 | 8 | 12 | 9.88% | 9.60% | 2.35% | 9.88% | 336 |
| 1 | 8 | 16 | 8.28% | 8.53% | 2.19% | 8.53% | 352 |
| 1 | 12 | 12 | 3.93% | 3.78% | 1.53% | 3.93% | 396 |
| 1 | 12 | 18 | 3.63% | 3.64% | 1.38% | 3.64% | 448 |
| 1 | 16 | 16 | 3.02% | 2.89% | 0.99% | 3.02% | 491 |
| 4 | 16 | 24 | 2.09% | 2.18% | 0.88% | 2.18% | 631 |
| 8 | 16 | 24 | 1.74% | 1.64% | 0.84% | 1.74% | 685 |
| 16 | 16 | 24 | 1.57% | 1.50% | 0.81% | 1.57% | 919 |
| 8 | 16 | 32 | 1.55% | 1.48% | 0.80% | 1.55% | 1136 |
| 16 | 16 | 32 | 1.40% | 1.33% | 0.76% | 1.40% | 1152 |

### EXP 9: one full block (C = 128, b = 64, family A), latency ms / peak GB

| method | N=256 | N=512 | N=1024 | N=2048 | N=4096 | N=8192 |
|---|---|---|---|---|---|---|
| dense_fp32 | 12 ms / 0.38 GB | 44 ms / 1.06 GB | 237 ms / 3.31 GB | - | - | - |
| dense_fp16 | 7 ms / 0.19 GB | 36 ms / 0.75 GB | 144 ms / 1.81 GB | 873 ms / 6.31 GB | - | - |
| v2_r8 | 31 ms / 0.22 GB | 135 ms / 0.35 GB | 488 ms / 0.76 GB | 1,904 ms / 2.03 GB | 7,185 ms / 5.57 GB | - |
| v3_accurate | 45 ms / 0.07 GB | 106 ms / 0.22 GB | 252 ms / 0.37 GB | 822 ms / 0.97 GB | 2,470 ms / 3.19 GB | skipped |
| v3_fast | 32 ms / 0.07 GB | 68 ms / 0.18 GB | 146 ms / 0.34 GB | 390 ms / 0.75 GB | 1,172 ms / 2.16 GB | 3,691 ms / 6.84 GB |
| native_r8 | 31 ms / 0.07 GB | 54 ms / 0.12 GB | 94 ms / 0.26 GB | 210 ms / 0.68 GB | 589 ms / 1.78 GB | 1,608 ms / 4.97 GB |
| dense fp16 lower bound | 0.06 GB | 0.25 GB | 1.00 GB | 4.00 GB | 16.00 GB | 64.00 GB |

| ratio | N=256 | N=512 | N=1024 | N=2048 | N=4096 | N=8192 |
|---|---|---|---|---|---|---|
| v3_accurate | 0.15x speed, 0.36x mem vs dense; 0.7x speed, 0.31x mem vs v2 | 0.34x speed, 0.30x mem vs dense; 1.3x speed, 0.64x mem vs v2 | 0.57x speed, 0.21x mem vs dense; 1.9x speed, 0.49x mem vs v2 | 1.06x speed, 0.15x mem vs dense; 2.3x speed, 0.48x mem vs v2 | 0.199x mem vs dense LB; 2.9x speed, 0.57x mem vs v2 | - |
| v3_fast | 0.21x speed, 0.36x mem vs dense; 1.0x speed, 0.31x mem vs v2 | 0.53x speed, 0.25x mem vs dense; 2.0x speed, 0.52x mem vs v2 | 0.99x speed, 0.19x mem vs dense; 3.3x speed, 0.45x mem vs v2 | 2.24x speed, 0.12x mem vs dense; 4.9x speed, 0.37x mem vs v2 | 0.135x mem vs dense LB; 6.1x speed, 0.39x mem vs v2 | 0.107x mem vs dense LB |
| native_r8 | 0.22x speed, 0.35x mem vs dense; 1.0x speed, 0.31x mem vs v2 | 0.67x speed, 0.15x mem vs dense; 2.5x speed, 0.33x mem vs v2 | 1.53x speed, 0.15x mem vs dense; 5.2x speed, 0.35x mem vs v2 | 4.15x speed, 0.11x mem vs dense; 9.1x speed, 0.33x mem vs v2 | 0.111x mem vs dense LB; 12.2x speed, 0.32x mem vs v2 | 0.078x mem vs dense LB |

**48-block stacks (fp16, end to end incl. compression)**

| N | method | G, r, p | seconds | compress s | peak GB | guard max GB (incl. cache) | finite |
|---|---|---|---|---|---|---|---|
| 2048 | v3_accurate | 8, 16, 24 | 42.0 | 7.0 | 1.25 | 2.03 | True |
| 2048 | v3_fast | 1, 12, 12 | 25.9 | 6.9 | 0.96 | 1.89 | True |
| 4096 | v3_fast | 1, 12, 12 | 85.0 | 27.1 | 2.71 | 3.62 | True |
| 8192 | v3_fast | 1, 12, 12 | 302.1 | 108.0 | 8.47 | 9.34 | True |

**Stage breakdown (ms per block, fp16)**

- n = 2048, method = v2_r8, stage_a_ms = 934.6, contract_ms = 150.6, stage_c_ms = 711.2
- n = 2048, method = v3_fast, G = 1, r = 12, p = 12, fiber_bases_ms = 29.4, stage_ab_ms = 283.3, stage_c_ms = 64.0, near_ab_ms_all_groups = 29.2, near_t1_metal_ms_one_group = 33.6
- n = 4096, method = v2_r8, stage_a_ms = 3621.5, contract_ms = 390.0, stage_c_ms = 2782.6
- n = 4096, method = v3_fast, G = 1, r = 12, p = 12, fiber_bases_ms = 57.6, stage_ab_ms = 997.4, stage_c_ms = 168.8, near_ab_ms_all_groups = 86.1, near_t1_metal_ms_one_group = 70.7

