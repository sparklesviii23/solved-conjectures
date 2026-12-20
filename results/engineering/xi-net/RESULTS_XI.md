# Ξ-Net · Results at termination

(c) 2026 Vlad-Andrei Pomirleanu

Phase 1 passed all five paths. M4 Pro completed A, D and all eight scaling orders. The measured targets give **4 PASS and 3 FAIL**. Stopped comparisons have no verdict.

## Scope of the stop

The service stopped application ap-lALoVlTuGvDCCWeB2ACFEh at 2026-12-19 16:22:57-05:00. The process log records completion of A seed 0. The batch held its payload in memory. Termination returned no score, weights or checkpoint. No L4 or A100 results from Phase 2 enter these estimates.

The terminated application cost USD 0.20134237. All 9 applications cost USD 0.44773278 in this experiment. Open reservations total USD 0.00. The final container list is empty.

| Phase 2 workload | Status | Evidence |
| --- | --- | --- |
| L4 · A and D | unexecuted (stopped by user) | Stopped during A. One process finished without a returned payload. |
| L4 · R1 and R2 | unexecuted (stopped by user) | No launch |
| L4 · R1-Holdout | unexecuted (stopped by user) | No launch for any of the four methods |
| L4 · Fixed-weight interventions | unexecuted (stopped by user) | No returned measurements |
| L4 · Scaling | unexecuted (stopped by user) | No launch |
| A100 · Scaling to 65,536 | unexecuted (stopped by user) | No launch |

## M4 Pro targets

The rules use the original unrounded target values. Lower errors indicate better fits. D1 is a lower bound.

| Test | Criterion | Value | Rule | Verdict |
| --- | --- | --- | --- | --- |
| A | RMSD vs Ω-Net target | 4.8452020 | < 4.4140000 | FAIL |
| A | RMSD vs Pairmixer target | 4.8452020 | < 4.3030000 | FAIL |
| A | Agreement | 0.4241769 | > 0.4850000 | FAIL |
| D | D1 squared error floor | 0.3889499 | ≥ 0.1785911 | PASS |
| D | D2 distance error | 0.2336532 | ≤ 0.2773000 | PASS |
| D | D3 distance vs Dense | 0.2336532 | < 0.3980561 | PASS |
| D | Distance error target | 0.2336532 | < 0.2450000 | PASS |

A missed both RMSD targets and the agreement target. D passed all three falsification tests and the additional distance target. The D correction uses a complete observation-derived metric. The result gives no evidence of an improvement on the public tasks.

### A · 600 seconds per seed

The split has 190 training, 48 validation and 72 test records. The table gives means and sample standard deviations across available seeds. An em dash indicates missing evidence. The two single-seed D controls have no dispersion estimate.

| Method | Seeds | RMSD | Agreement | Recovered % | Overlap % | Reflected % | Updates | Update ms | Peak MiB |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| Dense | 3 | 4.6646 ± 0.2335 | 0.4386 ± 0.0020 | 96.258 ± 3.021 | 230.670 ± 33.432 | — | 1,254 ± 564 | 580.467 ± 342.086 | 2,887.96 ± 0.0034 |
| Pairmixer | 3 | 4.4416 ± 0.1240 | 0.4417 ± 0.0044 | 99.228 ± 0.406 | 207.594 ± 29.532 | — | 3,138 ± 37 | 191.277 ± 2.318 | 1,936.99 ± 3.97 |
| EGNN | 3 | 7.5122 ± 1.4188 | 0.3175 ± 0.0577 | 51.312 ± 12.414 | 42.565 ± 3.338 | — | 49,243 ± 9 | 12.185 ± 0.002 | 609.79 ± 1.33 |
| GMT-v1 | 3 | 6.7807 ± 0.7487 | 0.3673 ± 0.0548 | 49.807 ± 2.539 | 26.665 ± 13.345 | — | 7,090 ± 63 | 84.632 ± 0.753 | 1,013.87 ± 30.28 |
| BMH-Net | 3 | 6.3998 ± 0.1085 | 0.3736 ± 0.0240 | 48.380 ± 8.793 | 42.102 ± 20.387 | — | 6,312 ± 516 | 95.475 ± 7.450 | 1,572.40 ± 7.16 |
| KBC-Net | 3 | 4.5097 ± 0.0600 | 0.4951 ± 0.0007 | 99.035 ± 0.583 | 0.006 ± 0.005 | — | 3,508 ± 76 | 171.101 ± 3.754 | 3,000.02 ± 0.31 |
| Ω-Net v1 | 3 | 4.4199 ± 0.0322 | 0.4810 ± 0.0026 | 98.264 ± 0.000 | 15.316 ± 0.696 | 48.611 ± 4.811 | 5,967 ± 92 | 100.591 ± 1.560 | 920.36 ± 1.12 |
| Ω²-Net | 3 | 4.6993 ± 0.0221 | 0.4275 ± 0.0026 | 96.914 ± 0.928 | 0.878 ± 0.058 | 48.148 ± 2.122 | 3,815 ± 25 | 157.305 ± 1.039 | 501.07 ± 0.22 |
| Ξ-Net | 3 | 4.8452 ± 0.1326 | 0.4242 ± 0.0053 | 98.418 ± 0.267 | 1.002 ± 0.081 | 47.222 ± 6.8e-15 | 18,487 ± 770 | 32.493 ± 1.324 | 267.93 ± 0.14 |

| Ξ-Net seed | RMSD | Agreement | Recovered % | Overlap % | Reflected % | Updates | Update ms | Peak MiB | Clock s | Selected | Prediction ms |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| 0 | 4.8769 | 0.4197 | 98.264 | 1.089 | 47.222 | 17,924 | 33.476 | 267.84 | 600.01988 | 5,309 | 10.741 |
| 1 | 4.9591 | 0.4228 | 98.727 | 0.987 | 47.222 | 18,173 | 33.017 | 267.85 | 600.01193 | 18,173 | 11.519 |
| 2 | 4.6996 | 0.4300 | 98.264 | 0.930 | 47.222 | 19,364 | 30.987 | 268.09 | 600.02932 | 11,387 | 9.938 |

### D · 300 seconds per seed

The split has 128 training, 24 validation and 32 test records. The table gives means and sample standard deviations across available seeds. An em dash indicates missing evidence. The two single-seed D controls have no dispersion estimate.

| Method | Seeds | Distance | Squared | Updates | Update ms | Peak MiB |
| --- | --- | --- | --- | --- | --- | --- |
| Dense | 3 | 0.3981 ± 0.0260 | 0.5701 ± 0.0372 | 2,964 ± 34 | 101.251 ± 1.183 | 1,754.43 ± 0.0034 |
| Pairmixer | 3 | 0.4073 ± 0.0056 | 0.5846 ± 0.0061 | 4,350 ± 9 | 68.969 ± 0.135 | 1,503.09 ± 0.0014 |
| EGNN | 3 | 0.3921 ± 0.0054 | 0.6374 ± 0.0167 | 29,876 ± 213 | 10.042 ± 0.072 | 288.23 ± 0.13 |
| GMT-v1 | 1 | 0.4014 | 0.6708 | 4,656 | 64.439 | 423.63 |
| BMH-Net | 1 | 0.3935 | 0.6290 | 3,616 | 82.987 | 660.23 |
| KBC-Net | 3 | 0.2403 ± 0.0003 | 0.3824 ± 0.0006 | 2,638 ± 18 | 113.754 ± 0.799 | 1,777.01 ± 24.26 |
| Ω-Net v1 | 3 | 0.2555 ± 0.0008 | 0.4090 ± 0.0016 | 4,762 ± 219 | 63.091 ± 2.925 | 476.94 ± 3.96 |
| Ω²-Net | 3 | 0.3662 ± 0.0120 | 0.5814 ± 0.0168 | 2,184 ± 8 | 137.403 ± 0.517 | 257.52 ± 0.03 |
| Ξ-Net | 3 | 0.2337 ± 0.0001 | 0.3889 ± 0.0002 | 10,861 ± 862 | 27.744 ± 2.279 | 247.97 ± 0.02 |

| Ξ-Net seed | Distance | Squared | Updates | Update ms | Peak MiB | Clock s | Selected | Prediction ms | Min. margin | Below floor |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| 0 | 0.2336 | 0.3891 | 11,570 | 25.930 | 247.95 | 300.01104 | 3,517 | 9.381 | 0.1912 | 0 |
| 1 | 0.2338 | 0.3890 | 11,112 | 27.000 | 247.97 | 300.02133 | 3,289 | 10.085 | 0.1907 | 0 |
| 2 | 0.2336 | 0.3888 | 9,901 | 30.302 | 247.98 | 300.01614 | 3,321 | 10.267 | 0.1896 | 0 |

The synchronized clocks include observation transfer, the gradient and the optimizer. Host preparation and validation are separate. A selects maximum validation agreement. D selects minimum validation distance error. A permits an orthogonal alignment. Its contact rate uses the supplied center pairs. The reflected percentage describes unrestricted fits.

D compares relative Frobenius errors of distances and squared distances. Each reference squared distance matrix has rank 12. The 3D approximation has rank at most five. No measured margin breached the singular-value lower bound.

## M4 Pro scaling

Each row gives the median of three synchronized samples after warmup. The update uses the gradient of the mean square coordinate output and Adam. The memory unit is decimal GB. The scaling objective differs from the supervised loss.

| Order | Host ms | Forward ms | Update ms | Forward GB | Update GB |
| --- | --- | --- | --- | --- | --- |
| 256 | 8.460 | 13.547 | 32.389 | 0.07436 | 0.16326 |
| 512 | 22.441 | 16.996 | 48.916 | 0.15228 | 0.39437 |
| 1024 | 28.196 | 32.801 | 110.284 | 0.28941 | 0.50709 |
| 2048 | 63.855 | 64.686 | 197.532 | 0.49272 | 0.96584 |
| 4096 | 118.155 | 115.438 | 401.022 | 0.78748 | 1.58680 |
| 8192 | 253.962 | 248.953 | 836.254 | 1.31898 | 2.81359 |
| 16384 | 543.579 | 492.525 | 1,906.503 | 2.09856 | 4.91910 |
| 32768 | 1,125.438 | 964.671 | 3,954.304 | 2.84570 | 8.49070 |

The log-log fits start at order 2,048 and end at order 32,768. Each fit uses the same five orders.

| Quantity | Slope | R² |
| --- | --- | --- |
| Forward time | 0.98901 | 0.99863 |
| Update time | 1.08957 | 0.99937 |
| Forward memory | 0.64740 | 0.99281 |
| Update memory | 0.79043 | 0.99953 |
| Preparation time | 1.04809 | 0.99867 |

## Numerical qualification

Ξ-Net uses 748,797 trainable scalars. The fitted snapshot uses 128 updates. M4 Pro Metal supplies the reference. Each relative error is the largest absolute difference in one tensor divided by that tensor's maximum absolute reference value. An integer or zero-scale tensor requires exact equality. All repeat comparisons use the entire byte signature.

| Path | Inherited | Ξ tests | Initial output | Initial gradient | Fitted output | Fitted gradient | Repeat failures |
| --- | --- | --- | --- | --- | --- | --- | --- |
| M4 Pro Metal | 85 | 40 | 0.00000 | 0.00000 | 0.00000 | 0.00000 | 0 |
| PyTorch CPU | 85 | 40 | 1.28765 | 9.56289 | 2.10257 | 4.20462 | 0 |
| MLX CPU | 85 | 40 | 1.27856 | 7.77599 | 2.44324 | 6.57431 | 0 |
| L4 | 85 | 40 | 1.18432 | 5.46582 | 1.52703 | 5.82178 | 0 |
| A100 80 GB | 85 | 40 | 1.07188 | 6.35820 | 1.85813 | 6.03740 | 0 |

The table gives errors in millionths. The strict limit is 10 millionths. The primary result is 36/36 PASS. The separate MLX CPU result is 12/12 PASS. The validation and challenge series each use orders 64, 128 and 256. The tests include all 16,777,214 nonzero binary32 subnormal patterns.

The next table gives the largest absolute error across orders and tensors. Complete support uses orders 20, 32, 48 and 57. Padding also uses order 81. Coordinate corruption and permutation must leave every observed bit unchanged.

| Path | Explicit jet | Padding | Scramble differences | Raw mass | Capped mass | Capped error |
| --- | --- | --- | --- | --- | --- | --- |
| M4 Pro Metal | 0.000000119 | 0.000000715 | 0 | 0.51984371 | 0.48420434 | 0.0000000349 |
| PyTorch CPU | 0.000000119 | 0.000000477 | 0 | 0.51984370 | 0.48420435 | 0.0000000466 |
| MLX CPU | 0.000000179 | 0.000000715 | 0 | 0.51984370 | 0.48420435 | 0.0000000466 |
| L4 | 0.000000119 | 0.000000477 | 0 | 0.51984370 | 0.48420436 | 0.0000000208 |
| A100 80 GB | 0.000000119 | 0.000000715 | 0 | 0.51984370 | 0.48420435 | 0.0000000466 |

The four raw normalizations fail the capacity bound of 0.5. Integer intervals prove that row 6 exceeds 0.5198. Symmetric scaling restores the bound. The numerical comparison uses the capped dense reference. The absolute limit for the capped comparison, the jet identity and padding is 0.000001.

### Small-order CUDA updates

Reported times use 5 eager samples and 41 graph replays per bucket. The speed limit applies to the L4 replay median. It excludes capture. The state comparison includes the objective, parameters, both moments and the moving mean.

| Device | Order | Bucket | Eager ms | Replay ms | P95 ms | Maximum ms | Peak MiB | Max. state error |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| L4 | 20 | 32 | 136.58641 | 6.40497 | 6.43766 | 6.57792 | 168.48828 | 0.00000 |
| L4 | 48 | 64 | 138.64403 | 7.64370 | 7.71400 | 7.74122 | 173.94580 | 0.00000 |
| A100 80 GB | 20 | 32 | 90.88980 | 7.91498 | 9.70784 | 10.65312 | 168.48828 | 0.00000 |
| A100 80 GB | 48 | 64 | 94.88162 | 9.44259 | 9.47272 | 9.50398 | 173.94580 | 0.00000 |

The two replay timings do not determine the update count on a mixed-order training split.

## Independent split check

The A and D splits reproduce their registered individual digests. The original R1 maximum cross-split identity is 39.72603%. The R2 splits share no identifiers, scaffolds or canonical strings.

The [RCSB search service](https://search.rcsb.org/) supplied the experimental entry list. The query requires one deposited polymer chain, RNA, length 40 through 300 and resolution at most 3.5 Å. The completeness check requires C4′ and C1′ at every position. The metadata pass used the sequence and atom identifiers. The first coordinate extraction for the new test assignment followed the source and split lock.

The query returned 342 entries. The completeness check retained 257. The historical R1 set has 189 entries and 97 distinct sequences. The union has 144 distinct sequences. Each of the 47 remaining sequences has an explicit conflict with a historical sequence. There are 0 eligible sequences outside R1. This upper bound also applies to the number of eligible independent clusters.

The global alignment uses a match score of 2, a mismatch score of −1, a gap opening score of −8 and a gap extension score of −1. Sequence order is lexicographic. The first optimum supplies the alignment. An edge indicates that five times the number of identities exceeds twice the aligned length. The integer witnesses are in pool.json and partition.json. This proof applies only to the query snapshot and the stated alignment convention.

The fallback uses a separate three-way assignment. Identical sequences stay together. The identity bound applies between partitions. Distinct sequences within one partition can share more than 40% identity. The assignment is feasible. Optimality is unproved.

| Set | Entries | Sequences | Also in R1 | 40–66 | 67–75 | 76–94 | 95–300 |
| --- | --- | --- | --- | --- | --- | --- | --- |
| train | 34 | 30 | 28 | 2 | 2 | 16 | 10 |
| val | 29 | 8 | 6 | 1 | 1 | 1 | 5 |
| test | 23 | 21 | 9 | 7 | 3 | 4 | 7 |

| Partitions | Maximum identity % |
| --- | --- |
| train and val | 39.726027 |
| train and test | 40.000000 |
| val and test | 40.000000 |

The test set has 12 distinct sequences absent from R1. The input constructor uses the sequence and order alone. The scratch manifest SHA-256 is 6ee758d7117d3ba742525a2153ef3d6aeb76d110f0543143697bac770767e030. The coordinate archive SHA-256 is 5a18661bd1d38e7bd4b6fc6d214425b93d64599d2dfa4b287021153e244c416a.

### Training graph check

Of 1,598 nonlocal positive pairs in the R1 training split, 1,399 touch a vertex with at least one supplied chord (87.55%). Of 3,683 supplied chords, 1,571 exceed 20 Å (42.66%). There are 934 isolated chords. Only 528 satisfy both conditions (14.34%). The retained graph still has 1,043 chords above 20 Å among 2,749 retained chords. A ladder is insufficient to identify a short distance.

The scratch split was prepared and checked. No scratch test scores were obtained. The contact counts in the training check are input diagnostics.

## Development record

These checks preceded the lock. The tables exclude development measurements from the test estimates. The first graph capture failed in an indexed derivative. A second fault stopped the sparse scatter. The first large M4 Pro backward pass reached the watchdog at order 4,096. Deferred evaluation exposed the same limit at 32,768. Checkpointing and slot kernels reduced active storage. The upper bound stayed fixed.

### L4 development checks

| Run | Operation | State | Order | Eager ms | Replay ms |
| --- | --- | --- | --- | --- | --- |
| preflight-01 | capture | Error | — | — | — |
| preflight-02 | capture | Measured | 20 | 165.4281 | 9.8345 |
| preflight-02 | capture | Measured | 48 | 164.6652 | 11.4537 |
| preflight-02 | large | Error | — | — | — |
| preflight-03 | capture | Measured | 20 | 133.6532 | 7.4025 |
| preflight-03 | capture | Measured | 48 | 133.0744 | 9.0008 |
| preflight-04 | capture | Measured | 20 | 140.0189 | 6.7545 |
| preflight-04 | capture | Measured | 48 | 141.5004 | 8.0419 |
| preflight-05 | capture | Measured | 20 | 147.8261 | 6.4527 |
| preflight-05 | capture | Measured | 48 | 144.3645 | 7.6811 |

### Local numerical variants

The values are maxima over the available development cases. The failures count rejected relative comparisons. Repeat failures use a separate count. The absolute column covers the tested dense and padded representations. The sets of cases differ by variant.

| Variant | Cases | Failed | Repeat failures | Relative output | Relative gradient | Absolute |
| --- | --- | --- | --- | --- | --- | --- |
| bounded | 36 | 6 | 0 | 0.000002057 | 0.000017358 | 0.000000715 |
| calib-pow | 36 | 0 | 0 | 0.000002298 | 0.000006451 | 0.000000715 |
| calibration | 36 | 0 | 0 | 0.000002298 | 0.000006451 | 0.000000715 |
| condition | 18 | 1 | 0 | 0.000001386 | 0.000012175 | — |
| corrected | 18 | 4 | 0 | 0.000001338 | 0.000014928 | 0.000000715 |
| cuda3 | 36 | 0 | 0 | 0.000002298 | 0.000006451 | 0.000000715 |
| damped | 18 | 8 | 0 | 0.000003339 | 0.000036743 | — |
| diagonal0 | 36 | 5 | 0 | 0.000002336 | 0.000018731 | 0.000000715 |
| diagonal1 | 36 | 5 | 0 | 0.000001880 | 0.000017420 | 0.000000715 |
| diagonal2 | 36 | 6 | 0 | 0.000002494 | 0.000014726 | 0.000000715 |
| first | 18 | 11 | 4 | 0.000005270 | 0.000046430 | — |
| lattice | 18 | 5 | 0 | 0.000001389 | 0.000118558 | 0.000006676 |
| ortho | 18 | 5 | 0 | 0.000001427 | 0.000024789 | 0.000002861 |
| power | 36 | 4 | 0 | 1.000000000 | 0.000014049 | 0.000000715 |
| power2 | 36 | 3 | 0 | 0.000001954 | 0.000011369 | 0.000000715 |
| power3 | 36 | 2 | 0 | 0.000002482 | 0.000014353 | 0.000000715 |
| projector | 36 | 8 | 0 | 0.000003148 | 0.001486971 | — |
| sketch | 36 | 3 | 0 | 0.000002027 | 0.000018593 | 0.000000715 |
| skip | 18 | 2 | 0 | 0.000001319 | 0.000015702 | — |
| smooth | 18 | 8 | 0 | 0.000003383 | 0.000035985 | 0.000007629 |
| smooth2 | 36 | 4 | 0 | 0.000001750 | 0.000032480 | 0.000000715 |
| split | 18 | 2 | 0 | 0.000001363 | 0.000013575 | 0.000004768 |
| stable01 | 36 | 0 | 0 | 0.000002298 | 0.000006451 | 0.000000715 |

### Validation calibration

Calibration used no test objective. A stress correction improved the validation distance score on D. The R1 and R2 changes increased validation RMSD in the second series. An additional A stress correction was rejected after it increased validation RMSD.

| Version | Task | Budget s | Updates | RMSD | Agreement | Distance | Pair MAE | Bond MAE | Reflected % | Hits | Calls | FP | Precision % | Recall % | Prevalence % | E hits |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| val01 | A | 60.0 | 1802 | 5.3749 | 0.3732 | — | — | — | 58.333 | — | — | — | — | — | — | — |
| val01 | D | 60.0 | 2499 | — | — | 0.2691 | — | — | — | — | — | — | — | — | — | — |
| val01 | R1 | 60.0 | 1741 | 27.6702 | 0.2017 | — | — | — | 85.714 | 144 | 21,280 | 21,136 | 0.677 | 12.329 | 0.250 | 53.5219 |
| val01 | R2 | 60.0 | 2462 | 1.1351 | — | — | 0.4231 | 0.1434 | 37.333 | — | — | — | — | — | — | — |
| val02 | D | 60.0 | 2205 | — | — | 0.2353 | — | — | — | — | — | — | — | — | — | — |
| val02 | R1 | 60.0 | 1903 | 28.1419 | 0.2436 | — | — | — | 21.429 | 23 | 11,385 | 11,362 | 0.202 | 1.969 | 0.250 | 28.7749 |
| val02 | R2 | 60.0 | 2366 | 1.2006 | — | — | 0.3850 | 0.1381 | 37.000 | — | — | — | — | — | — | — |
| val03 | A | 60.0 | 2012 | 4.9896 | 0.4246 | — | — | — | 56.250 | — | — | — | — | — | — | — |

## Verification scope

The frozen verifier ran in precheck mode. Its full run requires the cancelled cloud results. The separate closeout verifier uses the locked scoring, split, timing, parity and account functions. It verifies all returned measurements and rejects fabricated cloud rows. The presentation code in closeout is separate from the original lock.

## Cost and reproducibility

Each cloud run allows one active container, zero minimum containers and zero retries. The scale-down interval is two seconds. Each reservation covers the timeout, startup, an additional interval and a fixed reserve. Posted costs come from the individual billing rows in modal_ledger.json.

| Run | Device | State | Reservation USD | Posted USD | Containers after |
| --- | --- | --- | --- | --- | --- |
| preflight-01 | L4 | completed-with-errors | 0.22240 | 0.01868789 | 0 |
| preflight-02 | L4 | completed-with-errors | 0.24480 | 0.02119681 | 0 |
| preflight-03 | L4 | completed | 0.28960 | 0.02326491 | 0 |
| preflight-04 | L4 | completed | 0.26720 | 0.02171415 | 0 |
| preflight-05 | L4 | completed | 0.31840 | 0.02688387 | 0 |
| qualification-l4-01 | L4 | completed | 0.34080 | 0.03308806 | 0 |
| qualification-a100-01 | A100-80GB | completed | 0.88600 | 0.07518768 | 0 |
| preflight-synthetic | L4 | completed | 0.33600 | 0.02636704 | 0 |
| locked-ad-l4 | L4 | interrupted | 1.41280 | 0.20134237 | 0 |

The lock covers 158 files. The SHA-256 of sha256_before_runs.txt is 9529b61591b925fbe6afebc7831daf98861d2ec129f7d45cb8f059a8a1743db8. The evidence inventory binds the prior local checks. The coordinate archive has a separate seal. The verifier recalculates the split, each new score, the validation selections, the clocks, the reference transcription and the ledger.

The finite checks do not prove equality on arbitrary inputs. The validation interventions do not establish which historical change caused a regression. The public inputs use synthetic sample features. No result here establishes performance with empirical multiple sequence alignments.

## Final checks

| Check | Result |
| --- | --- |
| Modal containers after reconciliation | 0 |
| Incremental Modal cost (USD) | 0.44773278 of 5.00 |
| Unsettled reservations (USD) | 0 |
| Protected prior digests | 663/663 |
| Ω²-Net file inventory | 487/487 |
| Undetected corruption cases | 0/29 |
| Prohibited terms | 0 |
| Missing source headers | 0 |
| PNG and embedded-font PDF checks | 12 |
