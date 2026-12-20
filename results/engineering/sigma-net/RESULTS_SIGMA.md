# Σ-Net | M4 Pro numerical evaluation

(c) 2026 Vlad-Andrei Pomirleanu

Σ-Net ranks **2 of 10** on A RMSD with 4.42072. Mean agreement is 0.48564. It ranks **1 of 10** on D distance error with 0.232112. The two best mean errors do not both belong to Σ-Net.

The joint threshold result is **FAIL**. The first-place result on both errors is **FAIL**. These conditions are separate. Ranks use unrounded means.

At 32,768 vertices the median forward pass takes 713.27 ms. The optimizer step takes 2.478 s and reaches 7.395 GB.

R1 has 52 long-range reference pairs per seed. Σ-Net recovers 0, 0, 0 in seed order. The pooled result is 0 hits in 314 calls. After grouping, 0 hits are below the uniform expectation of 0.304. The count comparison is descriptive. Repeated inputs and seeds do not give independent trials.

## Decision table

| Condition | Observed | Criterion | Result |
| --- | --- | --- | --- |
| Public parameter counts | 749,207 to 762,049 | 740,000 to 765,000 | PASS |
| Cross-backend relative error | 7.779e-06 | < 1e-05 | PASS |
| Capped dense-reference error | 4.658e-08 | < 1e-06 | PASS |
| Longest timed partition call | 0.80354 ms | < 3 ms | PASS |
| A RMSD | 4.420723 | < 4.42 | FAIL |
| A design goal | 4.420723 | < 4.40 | FAIL |
| A RMSD rank | 2 | First | FAIL |
| A agreement | 0.485638 | > 0.48 | PASS |
| A joint condition | FAIL / FAIL / PASS | Agreement and either first RMSD or RMSD target | FAIL |
| D1 squared-distance violations | 0 | Zero | PASS |
| D2 distance error | 0.232112 | < 0.240 | PASS |
| D design goal | 0.232112 | < 0.236 | PASS |
| D distance rank | 1 | First | PASS |
| Unified accuracy | FAIL / PASS | A joint condition and D2 | FAIL |
| Leading mean errors | FAIL / PASS | First on A RMSD and D distance | FAIL |
| Forward time | 713.27 ms | < 1,100 ms | PASS |
| Optimizer peak memory | 7.3949 GB | < 9.5 GB | PASS |
| Grouped R1 recovery | 0 | At least one hit | FAIL |
| Grouped R1 count comparison | 0 | > 0.3044 expected hits | FAIL |

The two grouped R1 checks are descriptive diagnostics. The numerical and resource conditions use strict inequalities where shown.

## Numerical qualification

| Path | Inherited | Additional | Signed subnormals | Bit errors | Scramble cases | Changed bits | Capped error |
| --- | --- | --- | --- | --- | --- | --- | --- |
| M4 Pro Metal | 85 | 79 | 16,777,214 | 0 | 11 | 0 | 3.493e-08 |
| MLX CPU | 85 | 79 | 16,777,214 | 0 | 11 | 0 | 4.658e-08 |
| PyTorch CPU | 85 | 79 | 16,777,214 | 0 | 11 | 0 | 4.658e-08 |

The initial state and the state after 128 updates use the same network. The test compares 38 parameter gradients and all recorded outputs on task A. Each case has 3 repeats per path. There are 0 byte mismatches and 36 unordered backend comparisons. Each tensor uses its largest absolute difference divided by the largest absolute reference element. Both directions must pass. A zero reference requires exact equality. Integer arrays must agree.

Maximum relative output error is 2.58e-06. Maximum relative gradient error is 7.779e-06. Each cell below gives the worst pair of paths. These checks cover the stated finite cases.

| State | Set | Order | Output | Parameter gradient |
| --- | --- | --- | --- | --- |
| initial | val | 64 | 5.513e-07 | 2.068e-06 |
| initial | val | 128 | 1.408e-06 | 3.942e-06 |
| initial | val | 256 | 1.101e-06 | 2.879e-06 |
| initial | challenge | 64 | 6.137e-07 | 2.129e-06 |
| initial | challenge | 128 | 6.17e-07 | 1.508e-06 |
| initial | challenge | 256 | 1.877e-06 | 5.188e-06 |
| fitted | val | 64 | 1.458e-06 | 2.236e-06 |
| fitted | val | 128 | 1.435e-06 | 2.133e-06 |
| fitted | val | 256 | 1.421e-06 | 2.606e-06 |
| fitted | challenge | 64 | 1.437e-06 | 3.249e-06 |
| fitted | challenge | 128 | 1.393e-06 | 1.931e-06 |
| fitted | challenge | 256 | 2.58e-06 | 7.779e-06 |

### Capacity and hinge certificates

The four-sweep raw row sum reaches 0.51984371 at capacity 0.5. The interval for zero-based row 6 has lower numerator `1039687308977766474555573604142083113692562414648857648695689708388000000000000000000000000` and upper numerator `1039687308977766474555573605132688407518307746588014610472530123078000000000000000000000000` with denominator `2000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000`. The lower endpoint exceeds 0.5198. The projected maximum is 0.48420435. The reference uses the same symmetric capacity projection. The integer recurrence is in `MATHEMATICS_SIGMA.md`.

| Path | Case | Selected sheet | Initial gap, Å | Final gap, Å | Largest internal change, Å |
| --- | --- | --- | --- | --- | --- |
| M4 Pro Metal | joint | 1 | 24.0000 | 5.2991 | 7.73e-06 |
| M4 Pro Metal | impossible | 0 | 24.0000 | 24.0000 | 3.932e-06 |
| M4 Pro Metal | single | 1 | 24.0000 | 5.2991 | 3.597e-06 |
| MLX CPU | joint | 1 | 24.0000 | 5.2991 | 5.634e-06 |
| MLX CPU | impossible | 0 | 24.0000 | 24.0000 | 4.463e-06 |
| MLX CPU | single | 1 | 24.0000 | 5.2991 | 4.896e-06 |
| PyTorch CPU | joint | 1 | 24.0000 | 5.2991 | 4.258e-06 |
| PyTorch CPU | impossible | 0 | 24.0000 | 24.0000 | 4.001e-06 |
| PyTorch CPU | single | 1 | 24.0000 | 5.2991 | 3.688e-06 |

The gap is the same tracked corner pair in all rows. The impossible constraint is internal to one rigid body. The energy minimum rejects it. A feasible synthetic rotation gives no guarantee of a true public contact.

### Zero-weight ribbon proposals on R1

No fitted score enters this table. The uniform control samples the same number of eligible pairs for each record.

| Partition | Class | Hits | Calls | False positives | Precision | Recall | F1 | Cases with hits | Uniform hits | Ratio |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| train | core | 81 | 4390 | 4309 | 1.8451% | 5.0688% | 2.7054% | 40 | 19.514 | 4.151 |
| train | sibling | 30 | 5435 | 5405 | 0.5520% | 1.8773% | 0.8531% | 18 | 21.663 | 1.385 |
| train | groove | 692 | 169434 | 168742 | 0.4084% | 43.3041% | 0.8092% | 118 | 737.563 | 0.938 |
| train | union | 800 | 178627 | 177827 | 0.4479% | 50.0626% | 0.8878% | 126 | 776.015 | 1.031 |
| train | top20 | 60 | 2540 | 2480 | 2.3622% | 3.7547% | 2.9000% | 50 | 10.679 | 5.618 |
| train | disjoint | 7 | 381 | 374 | 1.8373% | 0.4380% | 0.7074% | 7 | 1.602 | 4.370 |
| val | core | 30 | 2873 | 2843 | 1.0442% | 2.5685% | 1.4848% | 20 | 7.620 | 3.937 |
| val | sibling | 4 | 5617 | 5613 | 0.0712% | 0.3425% | 0.1179% | 3 | 14.406 | 0.278 |
| val | groove | 624 | 218746 | 218122 | 0.2853% | 53.4247% | 0.5675% | 28 | 550.125 | 1.134 |
| val | union | 657 | 226958 | 226301 | 0.2895% | 56.2500% | 0.5760% | 28 | 571.451 | 1.150 |
| val | top20 | 1 | 560 | 559 | 0.1786% | 0.0856% | 0.1157% | 1 | 1.427 | 0.701 |
| val | disjoint | 0 | 84 | 84 | 0.0000% | 0.0000% | 0.0000% | 0 | 0.214 | 0.000 |

| Partition | Entries | Inputs | True pairs | Eligible pairs | Median, ms | Slowest median, ms | Slowest call, ms | Maximum thread time, ms |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| train | 127 | 74 | 1598 | 368049 | 0.04567 | 0.14492 | 0.66683 | 0.45025 |
| val | 28 | 14 | 1168 | 466719 | 0.20581 | 0.65292 | 0.80354 | 0.80471 |

Timing covers the partition, reverse pass and ladder extraction. Each input has 13 timed calls. This measurement excludes the other feature maps and the geometry solve.

The first elapsed-only run recorded 2 calls at or above the limit among 2,015. The maximum was 5.422916 ms. This run failed the single-call target. The complete repeat above recorded both elapsed and thread time with cyclic garbage collection disabled. No observation was dropped from either run. The cause of the earlier spikes is unresolved. These records do not establish a worst-case latency guarantee.

| Partition | Matching | Rungs | Distance above 20 Å | Fraction | Distance below 8 Å |
| --- | --- | --- | --- | --- | --- |
| train | raw | 3683 | 1571 | 42.6554% | 9 |
| train | cooperative | 3399 | 736 | 21.6534% | 0 |
| val | raw | 1889 | 1029 | 54.4733% | 5 |
| val | cooperative | 1652 | 323 | 19.5521% | 0 |

The measured fractions apply to the stated cutoff and partition. The original aggregate noise estimate is not an assumption of this comparison.

### Conditional training diagnostic

The 5 folds group identical inputs. The fit uses the other folds only. This check compares candidate lists before the geometry update. It is exploratory. The uniform comparison in this table is restricted to the live shortlist.

| Training partition | Calls | Original hits | Conditional hits | Original inputs with hits | Conditional inputs with hits | Uniform hits |
| --- | --- | --- | --- | --- | --- | --- |
| R1 | 381 | 7 | 32 | 5 | 13 | 3.156 |
| R1-Scratch | 102 | 0 | 2 | 0 | 2 | 0.654 |

## Evaluation protocol

The shared network has 749,184 trainable scalars. The pair width is 64. The node width is 96. The two R1 tasks also fit 23 conditional prior coefficients. The first measured update includes this fit. The saved state includes the coefficients.

Each task and seed starts with fresh weights. The common architecture has task-specific observation maps, losses and readouts. Each model uses its own fitted checkpoint. The results do not describe transfer of one set of fitted weights between tasks.

One local process runs at a time. The seeds are 0, 1, 2. The clock includes transfer of prepared arrays, loss, reverse propagation, clipped Adam and the moving average. Preprocessing, validation, checkpoint output and test evaluation are outside this clock. Each update ends with synchronization. The last update crosses the specified time.

The learning rate has a 100-step warmup and a cosine decay from 0.001 to a fraction 0.05 of the peak. The norm limit is 1. The moving average coefficient has an upper limit of 0.998. The earliest best validation checkpoint is retained. The selection criteria are agreement on A and both R1 tasks, ordinary distance error on D and pair MAE on R2.

| Task | Train | Validation | Test | Distinct test inputs | Test orders | Seconds per seed | Training pairs | Positive pairs | Prior log odds |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| A | 190 | 48 | 72 | 72 | 64–256 | 600 | 2,432,700 | 715,727 | -0.87502 |
| D | 128 | 24 | 32 | 32 | 64–128 | 300 | 522,496 | 62,151 | -2.00240 |
| R1 | 127 | 28 | 34 | 9 | 45–52 | 60 | 368,049 | 1,598 | -5.43480 |
| R1-Scratch | 34 | 29 | 23 | 21 | 42–267 | 60 | 137,781 | 692 | -5.28808 |
| R2 | 2000 | 300 | 500 | 500 | 16–24 | 60 | 38,878 | 38,877 | 10.16271 |

R1 uses the archived RCSB PDB RNA coordinates as labels. Only the four categorical vertex features enter its predictors. R1-Scratch has the same observation rule. The three controls reconstruct the archived deterministic graph from these columns. R2 uses the local QM9 archive. R2 identifiers, scaffolds and exact SMILES have zero intersection across partitions.

The public comparison uses new local runs for Dense, Pairmixer, Ω-Net v0.1.2 and Σ-Net. All four share the same data, time rule and coordinate scorer. The scoring implementation is in `core/src/omega/scoring.py` and `scripts/evaluation.py`.

### Historical overlap of R1-Scratch

The archived survey contains 342 records. It has 257 complete records. The historical split has 189 entries and 97 distinct sequences. Of 144 distinct sequences in the union, 47 new sequences have an identity conflict. The count of eligible new sequences is 0.

The R1-Scratch test partition contains 23 entries and 21 distinct sequences. Of these, **9 sequences occur in historical R1**. The comparison measures a new assignment of the local pool. It cannot establish generalization to an independent external sample. Each assignment has its own training and selection pass.

Length counts use distinct sequences in half-open bins with edges 40, 67, 76, 95, 301. Each overlap cell gives sequences / entry identifiers.

| R1-Scratch | Entries | Sequences | Length counts | Old train | Old validation | Old test |
| --- | --- | --- | --- | --- | --- | --- |
| train | 34 | 30 | 2 / 2 / 16 / 10 | 28 / 32 | 0 / 0 | 0 / 0 |
| val | 29 | 8 | 1 / 1 / 1 / 5 | 1 / 8 | 5 / 19 | 0 / 0 |
| test | 23 | 21 | 7 / 3 / 4 / 7 | 2 / 2 | 6 / 6 | 1 / 2 |

The global alignment score gives +2 for a match and −1 for a mismatch. Gap opening costs 8. Extension costs 1. Identity is the fraction of identical columns in the archived alignment convention. Each cross-partition fraction is at most 40%.

| Assignment | Partitions | Identical columns | All columns | Maximum identity |
| --- | --- | --- | --- | --- |
| R1 | train / val | 63 | 161 | 39.1304% |
| R1 | train / test | 29 | 73 | 39.7260% |
| R1 | val / test | 38 | 161 | 23.6025% |
| R1-Scratch | train / val | 29 | 73 | 39.7260% |
| R1-Scratch | train / test | 38 | 95 | 40.0000% |
| R1-Scratch | val / test | 20 | 50 | 40.0000% |

## A and D on M4 Pro

Entries give the seed mean and the sample standard deviation. A single value has one seed. The nine previous methods use the archived M4 Pro records. The baseline source is `xi-net/results/measurements.json`. Its SHA-256 digest is `c17aadd13e8382070deaba2e71651ec660a6a8bf0447ff1a8626fd1b0f49ee9d`. The GMT-v1 and BMH-Net results on D each have one seed. The archive does not support a new matched three-seed claim for these two rows.

A uses the archived orthogonal alignment convention. It permits reflection. The public tasks use proper rotations. Agreement is the mean fraction of pair errors below 0.5, 1, 2 and 4 for target distances below 15. The diagonal is excluded.

| A model | Seeds | RMSD rank | RMSD | Agreement rank | Agreement | Overlap | Step ms | Updates |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| Dense | 3 | 5 | 4.66460 ± 0.23350 | 5 | 0.43857 ± 0.00202 | 230.670 ± 33.432% | 580.47 ± 342.09 | 1,254 ± 564 |
| Pairmixer | 3 | 3 | 4.44163 ± 0.12399 | 4 | 0.44172 ± 0.00443 | 207.594 ± 29.532% | 191.28 ± 2.32 | 3,138 ± 37 |
| EGNN | 3 | 10 | 7.51217 ± 1.41880 | 10 | 0.31748 ± 0.05771 | 42.565 ± 3.338% | 12.18 ± 0.00 | 49,243 ± 9 |
| GMT-v1 | 3 | 9 | 6.78075 ± 0.74867 | 9 | 0.36733 ± 0.05477 | 26.665 ± 13.345% | 84.63 ± 0.75 | 7,090 ± 63 |
| BMH-Net | 3 | 8 | 6.39980 ± 0.10852 | 8 | 0.37360 ± 0.02402 | 42.102 ± 20.387% | 95.48 ± 7.45 | 6,312 ± 516 |
| KBC-Net | 3 | 4 | 4.50965 ± 0.06002 | 1 | 0.49507 ± 0.00068 | 0.006 ± 0.005% | 171.10 ± 3.75 | 3,508 ± 76 |
| Ω-Net | 3 | 1 | 4.41987 ± 0.03220 | 3 | 0.48099 ± 0.00256 | 15.316 ± 0.696% | 100.59 ± 1.56 | 5,967 ± 92 |
| Ω²-Net | 3 | 6 | 4.69932 ± 0.02211 | 6 | 0.42753 ± 0.00261 | 0.878 ± 0.058% | 157.31 ± 1.04 | 3,815 ± 25 |
| Ξ-Net | 3 | 7 | 4.84520 ± 0.13264 | 7 | 0.42418 ± 0.00529 | 1.002 ± 0.081% | 32.49 ± 1.32 | 18,487 ± 770 |
| Σ-Net | 3 | 2 | 4.42072 ± 0.02503 | 2 | 0.48564 ± 0.00412 | 0.207 ± 0.008% | 18.15 ± 0.87 | 33,109 ± 1,545 |

| D model | Seeds | Distance rank | Relative distance | Relative squared distance | Step ms | Updates |
| --- | --- | --- | --- | --- | --- | --- |
| Dense | 3 | 8 | 0.398056 ± 0.025952 | 0.570117 ± 0.037165 | 101.25 ± 1.18 | 2,964 ± 34 |
| Pairmixer | 3 | 10 | 0.407343 ± 0.005615 | 0.584554 ± 0.006129 | 68.97 ± 0.13 | 4,350 ± 9 |
| EGNN | 3 | 6 | 0.392084 ± 0.005438 | 0.637407 ± 0.016748 | 10.04 ± 0.07 | 29,876 ± 213 |
| GMT-v1 | 1 | 9 | 0.401363 | 0.670759 | 64.44 | 4,656 |
| BMH-Net | 1 | 7 | 0.393532 | 0.628960 | 82.99 | 3,616 |
| KBC-Net | 3 | 3 | 0.240279 ± 0.000342 | 0.382409 ± 0.000590 | 113.75 ± 0.80 | 2,638 ± 18 |
| Ω-Net | 3 | 4 | 0.255493 ± 0.000798 | 0.409012 ± 0.001647 | 63.09 ± 2.92 | 4,762 ± 219 |
| Ω²-Net | 3 | 5 | 0.366173 ± 0.012039 | 0.581383 ± 0.016779 | 137.40 ± 0.52 | 2,184 ± 8 |
| Ξ-Net | 3 | 2 | 0.233653 ± 0.000102 | 0.388950 ± 0.000179 | 27.74 ± 2.28 | 10,861 ± 862 |
| Σ-Net | 3 | 1 | 0.232112 ± 0.000192 | 0.389105 ± 0.000827 | 11.51 ± 0.08 | 26,069 ± 171 |

D uses ten-dimensional labels. The target squared-distance matrices have numerical rank 12. A three-dimensional realization has squared-distance rank at most five. The normalized singular-value tail gives a lower bound on squared-distance error only. The mean bound is 0.17859111. The smallest Σ-Net margin is 0.18042434. The D2 test uses ordinary distance error.

| Σ-Net | Seed | Seconds | Updates | Selected update | Mean ms | Median ms | 95th percentile ms | Validation | Test RMSD or distance | Agreement or squared error |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| A | 0 | 600.012 | 31329 | 17991 | 19.152 | 19.562 | 27.806 | 0.489577 | 4.394712 | 0.490242 |
| A | 1 | 600.010 | 34104 | 30774 | 17.594 | 18.242 | 23.458 | 0.487436 | 4.422812 | 0.482306 |
| A | 2 | 600.004 | 33893 | 25331 | 17.703 | 18.398 | 23.505 | 0.489106 | 4.444646 | 0.484365 |
| D | 0 | 300.009 | 26146 | 7843 | 11.474 | 11.037 | 15.075 | 0.232852 | 0.231897 | 0.388153 |
| D | 1 | 300.007 | 26188 | 7850 | 11.456 | 10.274 | 15.019 | 0.233152 | 0.232174 | 0.389516 |
| D | 2 | 300.006 | 25873 | 7867 | 11.595 | 10.463 | 15.476 | 0.233150 | 0.232265 | 0.389646 |

## Symmetric public evaluations

RMSD uses translation and the best proper rotation. MAE uses each unordered pair once. Bond MAE uses consecutive indices on the two R1 tasks and the given edge set on R2. Units are Å. Clashes use nonconsecutive pairs below 3 Å on the two R1 tasks and nonbonded pairs below 1 Å on R2. Reflection frequency counts a negative determinant in the unconstrained orthogonal fit. This convention can be unstable for rank-deficient coordinates.

The contact rule requires a distance below 8 Å and an absolute index gap of at least 12. The R2 ordering is an index diagnostic. A high R2 contact fraction can follow from the distance cutoff alone. It does not show recovery of a long-range sequence interaction.

The uniform control draws the same number of calls without replacement from each eligible set. For E eligible pairs, T true pairs and C calls, the expected hit count is CT/E. The probability of any hit is one minus the ratio of the number of C-subsets of E−T to the number of C-subsets of E. Sum the expectations before calculation of the pooled rates. Undefined rates have a dash.

Each pooled table sums counts over seeds. The grouped evaluation counts the prediction once per distinct input per seed. It uses the union of the corresponding reference contact sets. This changes the denominator. The grouped rate is a separate diagnostic.

### R1

| Method | Parameters | SO(3) RMSD | Agreement | Pair MAE | Bond MAE | Clash | Reflection | Step ms | Updates |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| Dense | 762049 | 17.7949 ± 0.4509 | 0.2001 ± 0.0062 | 9.2455 ± 0.2489 | 2.3107 ± 0.0479 | 0.2770 ± 0.0432% | 75.49 ± 3.40% | 97.280 ± 1.399 | 617 ± 9 |
| Pairmixer | 752779 | 16.7200 ± 0.5708 | 0.2048 ± 0.0237 | 9.1569 ± 0.0935 | 2.3503 ± 0.1511 | 0.4084 ± 0.0473% | 35.29 ± 26.14% | 65.813 ± 0.520 | 913 ± 7 |
| Ω-Net | 756998 | 15.6779 ± 0.0244 | 0.3502 ± 0.0023 | 7.8651 ± 0.2591 | 1.3153 ± 0.1043 | 0.1004 ± 0.0581% | 51.96 ± 20.66% | 68.460 ± 0.649 | 877 ± 8 |
| Σ-Net | 749207 | 15.4395 ± 0.0492 | 0.4791 ± 0.0012 | 6.6822 ± 0.0313 | 0.5238 ± 0.0255 | 0.0420 ± 0.0184% | 15.69 ± 1.70% | 27.181 ± 0.145 | 2,208 ± 12 |

| Method | Seed | SO(3) RMSD | Agreement | Pair MAE | Bond MAE | Clash | Reflection | Elapsed s | Step ms | Updates | Selected step |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| Dense | 0 | 18.2364 | 0.2048 | 9.4928 | 2.3361 | 0.3237% | 79.4118% | 60.054 | 97.967 | 613 | 199 |
| Dense | 1 | 17.3353 | 0.1930 | 9.2486 | 2.3405 | 0.2383% | 73.5294% | 60.002 | 98.203 | 611 | 405 |
| Dense | 2 | 17.8129 | 0.2024 | 8.9951 | 2.2554 | 0.2689% | 73.5294% | 60.081 | 95.670 | 628 | 212 |
| Pairmixer | 0 | 17.1387 | 0.1782 | 9.1113 | 2.5124 | 0.4619% | 44.1176% | 60.098 | 66.187 | 908 | 302 |
| Pairmixer | 1 | 16.9516 | 0.2126 | 9.2645 | 2.2133 | 0.3913% | 55.8824% | 60.067 | 65.219 | 921 | 921 |
| Pairmixer | 2 | 16.0699 | 0.2237 | 9.0950 | 2.3253 | 0.3719% | 5.8824% | 60.090 | 66.033 | 910 | 910 |
| Ω-Net | 0 | 15.6535 | 0.3476 | 7.7081 | 1.2334 | 0.0839% | 50.0000% | 60.002 | 69.206 | 867 | 572 |
| Ω-Net | 1 | 15.7023 | 0.3512 | 7.7231 | 1.2799 | 0.0523% | 73.5294% | 60.034 | 68.143 | 881 | 587 |
| Ω-Net | 2 | 15.6778 | 0.3518 | 8.1641 | 1.4327 | 0.1650% | 32.3529% | 60.002 | 68.030 | 882 | 882 |
| Σ-Net | 0 | 15.4952 | 0.4779 | 6.7047 | 0.5462 | 0.0226% | 14.7059% | 60.024 | 27.346 | 2195 | 741 |
| Σ-Net | 1 | 15.4021 | 0.4803 | 6.6465 | 0.4961 | 0.0442% | 17.6471% | 60.004 | 27.127 | 2212 | 2212 |
| Σ-Net | 2 | 15.4212 | 0.4792 | 6.6954 | 0.5292 | 0.0592% | 14.7059% | 60.016 | 27.071 | 2217 | 745 |

#### R1 contacts | Individual entries | 34 per seed

| Model | Seed | True | Hits | Calls | FP | Precision | Recall | F1 | Cases with hits / cases | Uniform hits | Uniform precision | Uniform recall | Uniform F1 | Uniform cases |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| Dense | 0 | 52 | 0 | 328 | 328 | 0.0000% | 0.0000% | 0.0000% | 0 / 34 | 0.580 | 0.1769% | 1.1157% | 0.3054% | 0.556 |
| Dense | 1 | 52 | 0 | 358 | 358 | 0.0000% | 0.0000% | 0.0000% | 0 / 34 | 1.280 | 0.3575% | 2.4612% | 0.6243% | 1.168 |
| Dense | 2 | 52 | 0 | 233 | 233 | 0.0000% | 0.0000% | 0.0000% | 0 / 34 | 0.480 | 0.2060% | 0.9228% | 0.3368% | 0.471 |
| Dense | All | 156 | 0 | 919 | 919 | 0.0000% | 0.0000% | 0.0000% | 0 / 102 | 2.340 | 0.2546% | 1.4999% | 0.4353% | 2.195 |
| Pairmixer | 0 | 52 | 0 | 355 | 355 | 0.0000% | 0.0000% | 0.0000% | 0 / 34 | 1.194 | 0.3364% | 2.2969% | 0.5869% | 1.105 |
| Pairmixer | 1 | 52 | 0 | 321 | 321 | 0.0000% | 0.0000% | 0.0000% | 0 / 34 | 0.684 | 0.2132% | 1.3160% | 0.3669% | 0.667 |
| Pairmixer | 2 | 52 | 0 | 374 | 374 | 0.0000% | 0.0000% | 0.0000% | 0 / 34 | 1.055 | 0.2821% | 2.0289% | 0.4953% | 1.012 |
| Pairmixer | All | 156 | 0 | 1050 | 1050 | 0.0000% | 0.0000% | 0.0000% | 0 / 102 | 2.934 | 0.2794% | 1.8806% | 0.4865% | 2.783 |
| Ω-Net | 0 | 52 | 0 | 750 | 750 | 0.0000% | 0.0000% | 0.0000% | 0 / 34 | 2.087 | 0.2783% | 4.0137% | 0.5205% | 1.926 |
| Ω-Net | 1 | 52 | 0 | 490 | 490 | 0.0000% | 0.0000% | 0.0000% | 0 / 34 | 0.967 | 0.1974% | 1.8604% | 0.3570% | 0.943 |
| Ω-Net | 2 | 52 | 2 | 887 | 885 | 0.2255% | 3.8462% | 0.4260% | 2 / 34 | 1.115 | 0.1257% | 2.1437% | 0.2374% | 1.093 |
| Ω-Net | All | 156 | 2 | 2127 | 2125 | 0.0940% | 1.2821% | 0.1752% | 2 / 102 | 4.169 | 0.1960% | 2.6726% | 0.3652% | 3.963 |
| Σ-Net | 0 | 52 | 0 | 133 | 133 | 0.0000% | 0.0000% | 0.0000% | 0 / 34 | 0.478 | 0.3594% | 0.9193% | 0.5168% | 0.464 |
| Σ-Net | 1 | 52 | 0 | 86 | 86 | 0.0000% | 0.0000% | 0.0000% | 0 / 34 | 0.313 | 0.3639% | 0.6019% | 0.4536% | 0.308 |
| Σ-Net | 2 | 52 | 0 | 95 | 95 | 0.0000% | 0.0000% | 0.0000% | 0 / 34 | 0.299 | 0.3145% | 0.5746% | 0.4065% | 0.292 |
| Σ-Net | All | 156 | 0 | 314 | 314 | 0.0000% | 0.0000% | 0.0000% | 0 / 102 | 1.090 | 0.3471% | 0.6986% | 0.4638% | 1.063 |

#### R1 contacts | Distinct inputs | 9 per seed

| Model | Seed | True | Hits | Calls | FP | Precision | Recall | F1 | Cases with hits / cases | Uniform hits | Uniform precision | Uniform recall | Uniform F1 | Uniform cases |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| Dense | 0 | 14 | 0 | 58 | 58 | 0.0000% | 0.0000% | 0.0000% | 0 / 9 | 0.115 | 0.1990% | 0.8243% | 0.3206% | 0.111 |
| Dense | 1 | 14 | 0 | 80 | 80 | 0.0000% | 0.0000% | 0.0000% | 0 / 9 | 0.268 | 0.3354% | 1.9167% | 0.5709% | 0.246 |
| Dense | 2 | 14 | 0 | 53 | 53 | 0.0000% | 0.0000% | 0.0000% | 0 / 9 | 0.113 | 0.2140% | 0.8101% | 0.3385% | 0.112 |
| Dense | All | 42 | 0 | 191 | 191 | 0.0000% | 0.0000% | 0.0000% | 0 / 27 | 0.497 | 0.2603% | 1.1837% | 0.4267% | 0.468 |
| Pairmixer | 0 | 14 | 0 | 87 | 87 | 0.0000% | 0.0000% | 0.0000% | 0 / 9 | 0.240 | 0.2756% | 1.7124% | 0.4747% | 0.222 |
| Pairmixer | 1 | 14 | 0 | 90 | 90 | 0.0000% | 0.0000% | 0.0000% | 0 / 9 | 0.179 | 0.1989% | 1.2788% | 0.3443% | 0.175 |
| Pairmixer | 2 | 14 | 0 | 108 | 108 | 0.0000% | 0.0000% | 0.0000% | 0 / 9 | 0.286 | 0.2650% | 2.0446% | 0.4692% | 0.276 |
| Pairmixer | All | 42 | 0 | 285 | 285 | 0.0000% | 0.0000% | 0.0000% | 0 / 27 | 0.705 | 0.2474% | 1.6786% | 0.4312% | 0.673 |
| Ω-Net | 0 | 14 | 0 | 201 | 201 | 0.0000% | 0.0000% | 0.0000% | 0 / 9 | 0.542 | 0.2696% | 3.8709% | 0.5041% | 0.506 |
| Ω-Net | 1 | 14 | 0 | 150 | 150 | 0.0000% | 0.0000% | 0.0000% | 0 / 9 | 0.316 | 0.2103% | 2.2537% | 0.3848% | 0.308 |
| Ω-Net | 2 | 14 | 1 | 219 | 218 | 0.4566% | 7.1429% | 0.8584% | 1 / 9 | 0.365 | 0.1665% | 2.6042% | 0.3130% | 0.354 |
| Ω-Net | All | 42 | 1 | 570 | 569 | 0.1754% | 2.3810% | 0.3268% | 1 / 27 | 1.222 | 0.2144% | 2.9096% | 0.3994% | 1.168 |
| Σ-Net | 0 | 14 | 0 | 45 | 45 | 0.0000% | 0.0000% | 0.0000% | 0 / 9 | 0.137 | 0.3035% | 0.9755% | 0.4630% | 0.133 |
| Σ-Net | 1 | 14 | 0 | 38 | 38 | 0.0000% | 0.0000% | 0.0000% | 0 / 9 | 0.108 | 0.2845% | 0.7723% | 0.4158% | 0.106 |
| Σ-Net | 2 | 14 | 0 | 23 | 23 | 0.0000% | 0.0000% | 0.0000% | 0 / 9 | 0.060 | 0.2598% | 0.4268% | 0.3230% | 0.058 |
| Σ-Net | All | 42 | 0 | 106 | 106 | 0.0000% | 0.0000% | 0.0000% | 0 / 27 | 0.304 | 0.2872% | 0.7249% | 0.4114% | 0.298 |

### R1-Scratch

| Method | Parameters | SO(3) RMSD | Agreement | Pair MAE | Bond MAE | Clash | Reflection | Step ms | Updates |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| Dense | 762049 | 22.6067 ± 0.3029 | 0.1990 ± 0.0046 | 13.5817 ± 0.0695 | 2.2883 ± 0.0649 | 0.2296 ± 0.0599% | 47.83 ± 15.68% | 119.335 ± 0.873 | 504 ± 4 |
| Pairmixer | 752779 | 22.5234 ± 0.0992 | 0.2059 ± 0.0039 | 13.4224 ± 0.1316 | 2.2078 ± 0.0495 | 0.2220 ± 0.0307% | 40.58 ± 6.64% | 80.352 ± 1.640 | 748 ± 15 |
| Ω-Net | 756998 | 21.2870 ± 0.1531 | 0.2846 ± 0.0085 | 12.7400 ± 0.4108 | 1.9337 ± 0.0572 | 0.3047 ± 0.2640% | 44.93 ± 5.02% | 84.767 ± 0.678 | 708 ± 6 |
| Σ-Net | 749207 | 21.4469 ± 0.0265 | 0.3966 ± 0.0003 | 10.3496 ± 0.0589 | 0.5342 ± 0.0078 | 0.0500 ± 0.0021% | 73.91 ± 0.00% | 28.821 ± 0.180 | 2,082 ± 13 |

| Method | Seed | SO(3) RMSD | Agreement | Pair MAE | Bond MAE | Clash | Reflection | Elapsed s | Step ms | Updates | Selected step |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| Dense | 0 | 22.9466 | 0.2027 | 13.5159 | 2.2927 | 0.1993% | 52.1739% | 60.177 | 119.161 | 505 | 505 |
| Dense | 1 | 22.3654 | 0.1939 | 13.6544 | 2.3509 | 0.2986% | 30.4348% | 60.141 | 120.282 | 500 | 500 |
| Dense | 2 | 22.5082 | 0.2005 | 13.5749 | 2.2213 | 0.1909% | 60.8696% | 60.111 | 118.563 | 507 | 507 |
| Pairmixer | 0 | 22.6023 | 0.2060 | 13.2836 | 2.2053 | 0.2574% | 47.8261% | 60.044 | 81.470 | 737 | 737 |
| Pairmixer | 1 | 22.4120 | 0.2021 | 13.5453 | 2.2586 | 0.2021% | 39.1304% | 60.029 | 78.470 | 765 | 765 |
| Pairmixer | 2 | 22.5557 | 0.2098 | 13.4384 | 2.1596 | 0.2067% | 34.7826% | 60.107 | 81.117 | 741 | 741 |
| Ω-Net | 0 | 21.1136 | 0.2880 | 12.4332 | 1.8788 | 0.2116% | 39.1304% | 60.036 | 84.557 | 710 | 475 |
| Ω-Net | 1 | 21.3436 | 0.2749 | 13.2068 | 1.9929 | 0.6026% | 47.8261% | 60.039 | 85.525 | 702 | 231 |
| Ω-Net | 2 | 21.4038 | 0.2909 | 12.5800 | 1.9294 | 0.0999% | 47.8261% | 60.048 | 84.219 | 713 | 713 |
| Σ-Net | 0 | 21.4734 | 0.3969 | 10.3911 | 0.5424 | 0.0478% | 73.9130% | 60.013 | 29.020 | 2068 | 2068 |
| Σ-Net | 1 | 21.4467 | 0.3965 | 10.3755 | 0.5333 | 0.0520% | 73.9130% | 60.015 | 28.770 | 2086 | 1396 |
| Σ-Net | 2 | 21.4204 | 0.3964 | 10.2821 | 0.5269 | 0.0502% | 73.9130% | 60.009 | 28.672 | 2093 | 702 |

#### R1-Scratch contacts | Individual entries | 23 per seed

| Model | Seed | True | Hits | Calls | FP | Precision | Recall | F1 | Cases with hits / cases | Uniform hits | Uniform precision | Uniform recall | Uniform F1 | Uniform cases |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| Dense | 0 | 453 | 9 | 7069 | 7060 | 0.1273% | 1.9868% | 0.2393% | 3 / 23 | 16.227 | 0.2296% | 3.5821% | 0.4315% | 6.447 |
| Dense | 1 | 453 | 15 | 6649 | 6634 | 0.2256% | 3.3113% | 0.4224% | 4 / 23 | 15.449 | 0.2324% | 3.4104% | 0.4351% | 6.453 |
| Dense | 2 | 453 | 9 | 6250 | 6241 | 0.1440% | 1.9868% | 0.2685% | 5 / 23 | 14.698 | 0.2352% | 3.2446% | 0.4385% | 6.655 |
| Dense | All | 1359 | 33 | 19968 | 19935 | 0.1653% | 2.4283% | 0.3095% | 12 / 69 | 46.374 | 0.2322% | 3.4124% | 0.4349% | 19.555 |
| Pairmixer | 0 | 453 | 16 | 6081 | 6065 | 0.2631% | 3.5320% | 0.4897% | 6 / 23 | 14.273 | 0.2347% | 3.1507% | 0.4369% | 6.747 |
| Pairmixer | 1 | 453 | 11 | 6626 | 6615 | 0.1660% | 2.4283% | 0.3108% | 5 / 23 | 15.408 | 0.2325% | 3.4014% | 0.4353% | 6.347 |
| Pairmixer | 2 | 453 | 10 | 4913 | 4903 | 0.2035% | 2.2075% | 0.3727% | 6 / 23 | 11.874 | 0.2417% | 2.6211% | 0.4426% | 6.305 |
| Pairmixer | All | 1359 | 37 | 17620 | 17583 | 0.2100% | 2.7226% | 0.3899% | 17 / 69 | 41.555 | 0.2358% | 3.0577% | 0.4379% | 19.399 |
| Ω-Net | 0 | 453 | 19 | 6088 | 6069 | 0.3121% | 4.1943% | 0.5810% | 6 / 23 | 14.333 | 0.2354% | 3.1641% | 0.4383% | 7.105 |
| Ω-Net | 1 | 453 | 37 | 13277 | 13240 | 0.2787% | 8.1678% | 0.5390% | 6 / 23 | 31.607 | 0.2381% | 6.9772% | 0.4604% | 7.411 |
| Ω-Net | 2 | 453 | 9 | 4816 | 4807 | 0.1869% | 1.9868% | 0.3416% | 6 / 23 | 11.726 | 0.2435% | 2.5885% | 0.4451% | 6.624 |
| Ω-Net | All | 1359 | 65 | 24181 | 24116 | 0.2688% | 4.7829% | 0.5090% | 18 / 69 | 57.666 | 0.2385% | 4.2433% | 0.4516% | 21.140 |
| Σ-Net | 0 | 453 | 1 | 1311 | 1310 | 0.0763% | 0.2208% | 0.1134% | 1 / 23 | 3.054 | 0.2329% | 0.6741% | 0.3462% | 2.470 |
| Σ-Net | 1 | 453 | 1 | 1300 | 1299 | 0.0769% | 0.2208% | 0.1141% | 1 / 23 | 3.058 | 0.2353% | 0.6751% | 0.3489% | 2.469 |
| Σ-Net | 2 | 453 | 3 | 1350 | 1347 | 0.2222% | 0.6623% | 0.3328% | 2 / 23 | 3.214 | 0.2381% | 0.7096% | 0.3566% | 2.577 |
| Σ-Net | All | 1359 | 5 | 3961 | 3956 | 0.1262% | 0.3679% | 0.1880% | 4 / 69 | 9.326 | 0.2355% | 0.6863% | 0.3506% | 7.517 |

#### R1-Scratch contacts | Distinct inputs | 21 per seed

| Model | Seed | True | Hits | Calls | FP | Precision | Recall | F1 | Cases with hits / cases | Uniform hits | Uniform precision | Uniform recall | Uniform F1 | Uniform cases |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| Dense | 0 | 449 | 9 | 7022 | 7013 | 0.1282% | 2.0045% | 0.2409% | 3 / 21 | 16.155 | 0.2301% | 3.5981% | 0.4325% | 6.376 |
| Dense | 1 | 449 | 15 | 6599 | 6584 | 0.2273% | 3.3408% | 0.4257% | 4 / 21 | 15.362 | 0.2328% | 3.4214% | 0.4359% | 6.367 |
| Dense | 2 | 449 | 9 | 6192 | 6183 | 0.1453% | 2.0045% | 0.2710% | 5 / 21 | 14.582 | 0.2355% | 3.2476% | 0.4391% | 6.541 |
| Dense | All | 1347 | 33 | 19813 | 19780 | 0.1666% | 2.4499% | 0.3119% | 12 / 63 | 46.099 | 0.2327% | 3.4223% | 0.4357% | 19.283 |
| Pairmixer | 0 | 449 | 16 | 6031 | 6015 | 0.2653% | 3.5635% | 0.4938% | 6 / 21 | 14.193 | 0.2353% | 3.1610% | 0.4381% | 6.668 |
| Pairmixer | 1 | 449 | 11 | 6593 | 6582 | 0.1668% | 2.4499% | 0.3124% | 5 / 21 | 15.342 | 0.2327% | 3.4168% | 0.4357% | 6.281 |
| Pairmixer | 2 | 449 | 10 | 4863 | 4853 | 0.2056% | 2.2272% | 0.3765% | 6 / 21 | 11.771 | 0.2421% | 2.6217% | 0.4432% | 6.204 |
| Pairmixer | All | 1347 | 37 | 17487 | 17450 | 0.2116% | 2.7468% | 0.3929% | 17 / 63 | 41.306 | 0.2362% | 3.0665% | 0.4386% | 19.153 |
| Ω-Net | 0 | 449 | 19 | 6005 | 5986 | 0.3164% | 4.2316% | 0.5888% | 6 / 21 | 14.202 | 0.2365% | 3.1630% | 0.4401% | 6.975 |
| Ω-Net | 1 | 449 | 37 | 13222 | 13185 | 0.2798% | 8.2405% | 0.5413% | 6 / 21 | 31.501 | 0.2382% | 7.0159% | 0.4608% | 7.308 |
| Ω-Net | 2 | 449 | 9 | 4749 | 4740 | 0.1895% | 2.0045% | 0.3463% | 6 / 21 | 11.605 | 0.2444% | 2.5845% | 0.4465% | 6.504 |
| Ω-Net | All | 1347 | 65 | 23976 | 23911 | 0.2711% | 4.8255% | 0.5134% | 18 / 63 | 57.308 | 0.2390% | 4.2545% | 0.4526% | 20.787 |
| Σ-Net | 0 | 449 | 1 | 1307 | 1306 | 0.0765% | 0.2227% | 0.1139% | 1 / 21 | 3.049 | 0.2333% | 0.6790% | 0.3472% | 2.466 |
| Σ-Net | 1 | 449 | 1 | 1296 | 1295 | 0.0772% | 0.2227% | 0.1146% | 1 / 21 | 3.054 | 0.2356% | 0.6801% | 0.3500% | 2.464 |
| Σ-Net | 2 | 449 | 3 | 1346 | 1343 | 0.2229% | 0.6682% | 0.3343% | 2 / 21 | 3.209 | 0.2384% | 0.7148% | 0.3576% | 2.572 |
| Σ-Net | All | 1347 | 5 | 3949 | 3944 | 0.1266% | 0.3712% | 0.1888% | 4 / 63 | 9.312 | 0.2358% | 0.6913% | 0.3517% | 7.502 |

### R2

| Method | Parameters | SO(3) RMSD | Agreement | Pair MAE | Bond MAE | Clash | Reflection | Step ms | Updates |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| Dense | 762049 | 1.1840 ± 0.0040 | 0.9160 ± 0.0010 | 0.3796 ± 0.0023 | 0.2785 ± 0.0028 | 3.9172 ± 0.0086% | 52.27 ± 1.17% | 36.382 ± 1.008 | 1,650 ± 45 |
| Pairmixer | 752779 | 1.1831 ± 0.0299 | 0.9170 ± 0.0023 | 0.3766 ± 0.0071 | 0.2764 ± 0.0041 | 3.8814 ± 0.0614% | 51.73 ± 2.32% | 24.399 ± 0.179 | 2,460 ± 18 |
| Ω-Net | 756998 | 1.1833 ± 0.0092 | 0.9217 ± 0.0012 | 0.3712 ± 0.0017 | 0.1545 ± 0.0055 | 0.0100 ± 0.0034% | 33.73 ± 1.86% | 32.613 ± 0.859 | 1,841 ± 49 |
| Σ-Net | 749184 | 1.1783 ± 0.0042 | 0.9290 ± 0.0000 | 0.3057 ± 0.0007 | 0.0146 ± 0.0004 | 0.0064 ± 0.0000% | 30.67 ± 0.50% | 10.950 ± 0.125 | 5,481 ± 62 |

| Method | Seed | SO(3) RMSD | Agreement | Pair MAE | Bond MAE | Clash | Reflection | Elapsed s | Step ms | Updates | Selected step |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| Dense | 0 | 1.1885 | 0.9171 | 0.3770 | 0.2807 | 3.9269% | 53.6000% | 60.011 | 37.531 | 1599 | 1599 |
| Dense | 1 | 1.1814 | 0.9153 | 0.3812 | 0.2793 | 3.9140% | 51.8000% | 60.008 | 35.976 | 1668 | 1668 |
| Dense | 2 | 1.1821 | 0.9155 | 0.3808 | 0.2754 | 3.9107% | 51.4000% | 60.019 | 35.641 | 1684 | 1684 |
| Pairmixer | 0 | 1.1550 | 0.9196 | 0.3684 | 0.2719 | 3.8105% | 50.2000% | 60.026 | 24.591 | 2441 | 2441 |
| Pairmixer | 1 | 1.2145 | 0.9158 | 0.3806 | 0.2775 | 3.9165% | 54.4000% | 60.021 | 24.369 | 2463 | 2463 |
| Pairmixer | 2 | 1.1799 | 0.9155 | 0.3807 | 0.2799 | 3.9172% | 50.6000% | 60.011 | 24.237 | 2476 | 2476 |
| Ω-Net | 0 | 1.1888 | 0.9211 | 0.3714 | 0.1543 | 0.0109% | 33.2000% | 60.011 | 33.358 | 1799 | 1799 |
| Ω-Net | 1 | 1.1727 | 0.9210 | 0.3728 | 0.1491 | 0.0062% | 32.2000% | 60.005 | 32.808 | 1829 | 627 |
| Ω-Net | 2 | 1.1885 | 0.9230 | 0.3694 | 0.1600 | 0.0129% | 35.8000% | 60.021 | 31.674 | 1895 | 1895 |
| Σ-Net | 0 | 1.1807 | 0.9290 | 0.3062 | 0.0151 | 0.0064% | 30.6000% | 60.005 | 11.094 | 5409 | 5409 |
| Σ-Net | 1 | 1.1734 | 0.9289 | 0.3050 | 0.0143 | 0.0064% | 30.2000% | 60.007 | 10.881 | 5515 | 5515 |
| Σ-Net | 2 | 1.1807 | 0.9290 | 0.3059 | 0.0145 | 0.0064% | 31.2000% | 60.009 | 10.875 | 5518 | 5518 |

#### R2 contacts | Individual entries | 500 per seed

| Model | Seed | True | Hits | Calls | FP | Precision | Recall | F1 | Cases with hits / cases | Uniform hits | Uniform precision | Uniform recall | Uniform F1 | Uniform cases |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| Dense | 0 | 10438 | 10438 | 10438 | 0 | 100.0000% | 100.0000% | 100.0000% | 500 / 500 | 10,438.000 | 100.0000% | 100.0000% | 100.0000% | 500.000 |
| Dense | 1 | 10438 | 10438 | 10438 | 0 | 100.0000% | 100.0000% | 100.0000% | 500 / 500 | 10,438.000 | 100.0000% | 100.0000% | 100.0000% | 500.000 |
| Dense | 2 | 10438 | 10438 | 10438 | 0 | 100.0000% | 100.0000% | 100.0000% | 500 / 500 | 10,438.000 | 100.0000% | 100.0000% | 100.0000% | 500.000 |
| Dense | All | 31314 | 31314 | 31314 | 0 | 100.0000% | 100.0000% | 100.0000% | 1500 / 1500 | 31,314.000 | 100.0000% | 100.0000% | 100.0000% | 1,500.000 |
| Pairmixer | 0 | 10438 | 10438 | 10438 | 0 | 100.0000% | 100.0000% | 100.0000% | 500 / 500 | 10,438.000 | 100.0000% | 100.0000% | 100.0000% | 500.000 |
| Pairmixer | 1 | 10438 | 10438 | 10438 | 0 | 100.0000% | 100.0000% | 100.0000% | 500 / 500 | 10,438.000 | 100.0000% | 100.0000% | 100.0000% | 500.000 |
| Pairmixer | 2 | 10438 | 10438 | 10438 | 0 | 100.0000% | 100.0000% | 100.0000% | 500 / 500 | 10,438.000 | 100.0000% | 100.0000% | 100.0000% | 500.000 |
| Pairmixer | All | 31314 | 31314 | 31314 | 0 | 100.0000% | 100.0000% | 100.0000% | 1500 / 1500 | 31,314.000 | 100.0000% | 100.0000% | 100.0000% | 1,500.000 |
| Ω-Net | 0 | 10438 | 10437 | 10437 | 0 | 100.0000% | 99.9904% | 99.9952% | 500 / 500 | 10,437.000 | 100.0000% | 99.9904% | 99.9952% | 500.000 |
| Ω-Net | 1 | 10438 | 10438 | 10438 | 0 | 100.0000% | 100.0000% | 100.0000% | 500 / 500 | 10,438.000 | 100.0000% | 100.0000% | 100.0000% | 500.000 |
| Ω-Net | 2 | 10438 | 10438 | 10438 | 0 | 100.0000% | 100.0000% | 100.0000% | 500 / 500 | 10,438.000 | 100.0000% | 100.0000% | 100.0000% | 500.000 |
| Ω-Net | All | 31314 | 31313 | 31313 | 0 | 100.0000% | 99.9968% | 99.9984% | 1500 / 1500 | 31,313.000 | 100.0000% | 99.9968% | 99.9984% | 1,500.000 |
| Σ-Net | 0 | 10438 | 10438 | 10438 | 0 | 100.0000% | 100.0000% | 100.0000% | 500 / 500 | 10,438.000 | 100.0000% | 100.0000% | 100.0000% | 500.000 |
| Σ-Net | 1 | 10438 | 10438 | 10438 | 0 | 100.0000% | 100.0000% | 100.0000% | 500 / 500 | 10,438.000 | 100.0000% | 100.0000% | 100.0000% | 500.000 |
| Σ-Net | 2 | 10438 | 10438 | 10438 | 0 | 100.0000% | 100.0000% | 100.0000% | 500 / 500 | 10,438.000 | 100.0000% | 100.0000% | 100.0000% | 500.000 |
| Σ-Net | All | 31314 | 31314 | 31314 | 0 | 100.0000% | 100.0000% | 100.0000% | 1500 / 1500 | 31,314.000 | 100.0000% | 100.0000% | 100.0000% | 1,500.000 |

## Fixed-checkpoint validation ablations

The raw comparison replaces the cooperative assignment with single-edge matching. The proposal removal disables the face and handle slots. Sheet zero disables the asymmetric cavity and contact drive. The orientation removal suppresses the screw asymmetry, template fit and chiral torque. All variants retain the same selected weights and prior coefficients. The results measure sensitivity without retraining. The variants are coupled changes where stated.

### R1 validation

| Variant | SO(3) RMSD | Agreement | Pair MAE | Bond MAE | Clash | Reflection | Sheets 0 / 1 / 2 / 3 | Active constraints |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| Full | 28.3155 ± 0.0458 | 0.3744 ± 0.0015 | 13.7785 ± 0.0930 | 0.4893 ± 0.0127 | 0.0330 ± 0.0016% | 89.29 ± 0.00% | 38 / 17 / 25 / 4 | 79 |
| Raw matching | 29.2866 ± 0.0879 | 0.2796 ± 0.0029 | 15.5601 ± 0.0666 | 0.5118 ± 0.0299 | 0.0964 ± 0.0065% | 35.71 ± 0.00% | 77 / 3 / 3 / 1 | 12 |
| No proposals | 28.3349 ± 0.0640 | 0.3737 ± 0.0011 | 13.7651 ± 0.1069 | 0.4760 ± 0.0132 | 0.0320 ± 0.0010% | 88.10 ± 2.06% | 84 / 0 / 0 / 0 | 0 |
| Sheet zero | 28.3964 ± 0.0752 | 0.3723 ± 0.0006 | 13.7067 ± 0.1287 | 0.4764 ± 0.0096 | 0.0352 ± 0.0031% | 88.10 ± 2.06% | 84 / 0 / 0 / 0 | 0 |
| No screw or torque | 28.7116 ± 0.1044 | 0.2884 ± 0.0016 | 14.1430 ± 0.1014 | 0.7026 ± 0.0215 | 0.0502 ± 0.0035% | 89.29 ± 0.00% | 48 / 7 / 24 / 5 | 70 |

| Model | Seed | True | Hits | Calls | FP | Precision | Recall | F1 | Cases with hits / cases | Uniform hits | Uniform precision | Uniform recall | Uniform F1 | Uniform cases |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| Full | All | 3504 | 6 | 7422 | 7416 | 0.0808% | 0.1712% | 0.1098% | 6 / 84 | 17.989 | 0.2424% | 0.5134% | 0.3293% | 15.277 |
| Raw matching | All | 3504 | 146 | 6169 | 6023 | 2.3667% | 4.1667% | 3.0187% | 47 / 84 | 15.371 | 0.2492% | 0.4387% | 0.3178% | 13.046 |
| No proposals | All | 3504 | 6 | 7002 | 6996 | 0.0857% | 0.1712% | 0.1142% | 6 / 84 | 16.822 | 0.2403% | 0.4801% | 0.3202% | 14.316 |
| Sheet zero | All | 3504 | 6 | 6576 | 6570 | 0.0912% | 0.1712% | 0.1190% | 6 / 84 | 15.751 | 0.2395% | 0.4495% | 0.3125% | 13.469 |
| No screw or torque | All | 3504 | 35 | 8831 | 8796 | 0.3963% | 0.9989% | 0.5675% | 32 / 84 | 21.493 | 0.2434% | 0.6134% | 0.3485% | 17.934 |

The full model has 6 hits against 17.989 expected. The largest pooled validation F1 is 3.0187% for the variant **Raw matching**. This comparison does not select a new test checkpoint.

### R1-Scratch validation

| Variant | SO(3) RMSD | Agreement | Pair MAE | Bond MAE | Clash | Reflection | Sheets 0 / 1 / 2 / 3 | Active constraints |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| Full | 23.3602 ± 0.0970 | 0.4023 ± 0.0014 | 11.3917 ± 0.0621 | 0.4687 ± 0.0137 | 0.0274 ± 0.0051% | 87.36 ± 3.98% | 29 / 9 / 32 / 17 | 124 |
| Raw matching | 24.0496 ± 0.0559 | 0.3059 ± 0.0007 | 12.9101 ± 0.0752 | 0.4717 ± 0.0115 | 0.0569 ± 0.0057% | 13.79 ± 0.00% | 77 / 1 / 9 / 0 | 19 |
| No proposals | 23.4067 ± 0.0464 | 0.4024 ± 0.0015 | 11.3677 ± 0.0901 | 0.4688 ± 0.0097 | 0.0274 ± 0.0053% | 89.66 ± 0.00% | 87 / 0 / 0 / 0 | 0 |
| Sheet zero | 23.4475 ± 0.0628 | 0.4008 ± 0.0010 | 11.3378 ± 0.1077 | 0.4780 ± 0.0087 | 0.0324 ± 0.0060% | 89.66 ± 0.00% | 87 / 0 / 0 / 0 | 0 |
| No screw or torque | 24.1610 ± 0.0697 | 0.2916 ± 0.0011 | 11.8050 ± 0.1050 | 0.7435 ± 0.0100 | 0.0568 ± 0.0076% | 89.66 ± 0.00% | 54 / 14 / 16 / 3 | 55 |

| Model | Seed | True | Hits | Calls | FP | Precision | Recall | F1 | Cases with hits / cases | Uniform hits | Uniform precision | Uniform recall | Uniform F1 | Uniform cases |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| Full | All | 2217 | 57 | 2977 | 2920 | 1.9147% | 2.5710% | 2.1948% | 41 / 87 | 7.272 | 0.2443% | 0.3280% | 0.2800% | 6.842 |
| Raw matching | All | 2217 | 144 | 2090 | 1946 | 6.8900% | 6.4953% | 6.6868% | 36 / 87 | 5.383 | 0.2576% | 0.2428% | 0.2500% | 5.147 |
| No proposals | All | 2217 | 3 | 2542 | 2539 | 0.1180% | 0.1353% | 0.1261% | 3 / 87 | 6.131 | 0.2412% | 0.2765% | 0.2576% | 5.834 |
| Sheet zero | All | 2217 | 2 | 2315 | 2313 | 0.0864% | 0.0902% | 0.0883% | 2 / 87 | 5.542 | 0.2394% | 0.2500% | 0.2446% | 5.298 |
| No screw or torque | All | 2217 | 30 | 3657 | 3627 | 0.8203% | 1.3532% | 1.0215% | 24 / 87 | 9.292 | 0.2541% | 0.4191% | 0.3164% | 8.623 |

The full model has 57 hits against 7.272 expected. The largest pooled validation F1 is 6.6868% for the variant **Raw matching**. This comparison does not select a new test checkpoint.

## M4 Pro scaling

The graph series uses seed 0. The Σ-Net series uses 1 warmup and 3 timed runs per operation. Times are synchronized medians. Preprocessing is separate. The step computes the coordinate mean square, the full reverse pass, gradient clipping, both Adam moments, the parameter update and the moving average. This scalar objective avoids a square target tensor at large order. The scaling result applies to graph A. It gives no large-order guarantee for the four-sheet solver.

Peaks are MLX active memory in decimal GB. The active-plus-cache guard and the process resident guard use the same limit. The scale series uses a smaller cache. The older measurements retain their original protocols. A preflight limit can apply to the step when a forward value exists. A dash means no recorded measurement.

| Σ-Net order | Slots | Preprocess ms | Forward ms | Forward GB | Step ms | Step GB |
| --- | --- | --- | --- | --- | --- | --- |
| 256 | 32 | 8.820 | 8.508 | 0.123 | 20.438 | 0.227 |
| 512 | 32 | 24.778 | 14.856 | 0.231 | 40.844 | 0.672 |
| 1,024 | 32 | 15.047 | 20.884 | 0.423 | 75.988 | 0.587 |
| 2,048 | 32 | 28.613 | 37.409 | 0.755 | 153.343 | 1.097 |
| 4,096 | 32 | 55.480 | 72.318 | 1.366 | 296.038 | 1.756 |
| 8,192 | 32 | 113.973 | 145.992 | 1.921 | 563.785 | 2.519 |
| 16,384 | 32 | 233.895 | 301.410 | 2.243 | 1,161.999 | 4.214 |
| 32,768 | 32 | 478.472 | 713.274 | 3.532 | 2,477.766 | 7.395 |

The slopes below are ordinary least-squares slopes of log response against log order from 2,048. At least three positive measured points are required. Parentheses give the point count. These fits are empirical.

| Model | Preprocess | Forward | Forward memory | Step | Step memory |
| --- | --- | --- | --- | --- | --- |
| Dense | — | — | — | — | — |
| Pairmixer | — | — | — | — | — |
| EGNN | 1.906 (5) | 0.974 (5) | 0.548 (5) | 1.038 (3) | 0.724 (3) |
| GMT-v1 | — | 1.250 (5) | 0.406 (5) | — | — |
| BMH-Net | — | 0.927 (5) | 0.932 (5) | — | — |
| KBC-Net | 0.992 (5) | 1.011 (5) | 0.685 (5) | — | — |
| Ω-Net | 1.064 (5) | 1.010 (5) | 0.973 (5) | — | — |
| Ω²-Net | 0.811 (5) | 0.992 (5) | 0.652 (5) | — | — |
| Ξ-Net | 1.048 (5) | 0.989 (5) | 0.647 (5) | 1.090 (5) | 0.790 (5) |
| Σ-Net | 1.020 (5) | 1.057 (5) | 0.517 (5) | 1.000 (5) | 0.677 (5) |

### Forward time in ms

| Model | 256 | 512 | 1,024 | 2,048 | 4,096 | 8,192 | 16,384 | 32,768 |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| Dense | 236.181 | 1,272.534 | 8,400.578 | 97,587.308 | — | — | — | — |
| Pairmixer | 143.985 | 568.510 | 2,384.766 | 11,953.680 | — | — | — | — |
| EGNN | 7.269 | 11.006 | 16.101 | 30.023 | 61.171 | 114.167 | 230.720 | 452.256 |
| GMT-v1 | 64.528 | 117.918 | 252.387 | 597.098 | 1,495.771 | 3,540.944 | 8,480.495 | 19,072.829 |
| BMH-Net | 125.016 | 142.491 | 182.639 | 282.777 | 491.465 | 933.560 | 1,807.192 | 3,663.107 |
| KBC-Net | 236.686 | 314.507 | 479.566 | 777.460 | 1,467.116 | 2,956.421 | 6,041.175 | 12,732.534 |
| Ω-Net | 53.864 | 99.072 | 194.112 | 367.602 | 710.789 | 1,428.982 | 2,955.402 | 5,968.135 |
| Ω²-Net | 33.573 | 41.805 | 61.541 | 104.843 | 197.277 | 375.931 | 756.059 | 1,668.320 |
| Ξ-Net | 13.547 | 16.996 | 32.801 | 64.686 | 115.438 | 248.953 | 492.525 | 964.671 |
| Σ-Net | 8.508 | 14.856 | 20.884 | 37.409 | 72.318 | 145.992 | 301.410 | 713.274 |

### Forward peak in GB

| Model | 256 | 512 | 1,024 | 2,048 | 4,096 | 8,192 | 16,384 | 32,768 |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| Dense | 0.164 | 0.529 | 2.005 | 7.807 | — | — | — | — |
| Pairmixer | 0.117 | 0.435 | 1.476 | 5.809 | — | — | — | — |
| EGNN | 0.090 | 0.174 | 0.343 | 0.680 | 1.084 | 1.480 | 2.205 | 3.186 |
| GMT-v1 | 0.102 | 0.246 | 0.598 | 1.382 | 2.299 | 2.799 | 3.680 | 4.460 |
| BMH-Net | 0.028 | 0.053 | 0.107 | 0.210 | 0.419 | 0.833 | 1.661 | 2.666 |
| KBC-Net | 0.131 | 0.260 | 0.515 | 1.027 | 1.271 | 1.761 | 3.517 | 6.626 |
| Ω-Net | 0.424 | 0.843 | 0.295 | 0.419 | 0.826 | 1.690 | 3.132 | 6.262 |
| Ω²-Net | 0.174 | 0.374 | 0.858 | 1.561 | 2.016 | 2.734 | 4.830 | 9.656 |
| Ξ-Net | 0.074 | 0.152 | 0.289 | 0.493 | 0.787 | 1.319 | 2.099 | 2.846 |
| Σ-Net | 0.123 | 0.231 | 0.423 | 0.755 | 1.366 | 1.921 | 2.243 | 3.532 |

### Optimizer step in ms

| Model | 256 | 512 | 1,024 | 2,048 | 4,096 | 8,192 | 16,384 | 32,768 |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| Dense | 804.220 | — | — | — | — | — | — | — |
| Pairmixer | 390.728 | 1,729.823 | — | — | — | — | — | — |
| EGNN | 18.907 | 27.745 | 54.481 | 108.962 | 223.976 | 459.418 | — | — |
| GMT-v1 | — | — | — | — | — | — | — | — |
| BMH-Net | — | — | — | — | — | — | — | — |
| KBC-Net | 262.043 | 503.167 | 1,003.349 | — | — | — | — | — |
| Ω-Net | 144.598 | 242.092 | — | — | — | — | — | — |
| Ω²-Net | 175.649 | 247.457 | 443.176 | 714.867 | 1,309.254 | — | — | — |
| Ξ-Net | 32.389 | 48.916 | 110.284 | 197.532 | 401.022 | 836.254 | 1,906.503 | 3,954.304 |
| Σ-Net | 20.438 | 40.844 | 75.988 | 153.343 | 296.038 | 563.785 | 1,161.999 | 2,477.766 |

### Optimizer peak in GB

| Model | 256 | 512 | 1,024 | 2,048 | 4,096 | 8,192 | 16,384 | 32,768 |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| Dense | 2.903 | — | — | — | — | — | — | — |
| Pairmixer | 1.900 | 5.104 | — | — | — | — | — | — |
| EGNN | 0.504 | 0.998 | 1.912 | 2.954 | 4.368 | 8.055 | — | — |
| GMT-v1 | — | — | — | — | — | — | — | — |
| BMH-Net | — | — | — | — | — | — | — | — |
| KBC-Net | 2.438 | 4.383 | 7.279 | — | — | — | — | — |
| Ω-Net | 0.978 | 1.722 | — | — | — | — | — | — |
| Ω²-Net | 0.510 | 1.014 | 1.903 | 3.228 | 5.778 | — | — | — |
| Ξ-Net | 0.163 | 0.394 | 0.507 | 0.966 | 1.587 | 2.814 | 4.919 | 8.491 |
| Σ-Net | 0.227 | 0.672 | 0.587 | 1.097 | 1.756 | 2.519 | 4.214 | 7.395 |

Only measured points enter the figures. The source record retains the status and the stage at which a limit was applied.

## Verification and provenance

42 timed fits and 8 scaling processes completed on the local Apple M4 Pro. The summed training clocks are 4,861.444 s. The sum of instrumented process intervals is 5,182.518 s. The MLX version is 0.32.5. The highest resident measurement is 0.938 GB.

The memory limit is 10.5 GB. The standard cache cap is 2 GB. The scale cache cap is 0.25 GB. The local execution guard blocks network calls and external compute imports. The worker records contain 0 blocked events. The recorded external charge is **USD 0.00**. This audit uses local execution records. No remote account query was made.

The code lock has 190 entries. Its SHA-256 digest is `781baf45d6b327fad73a78d25534c46d1fab96af139f7a73b61a1ebfc354dcd2`. The file is `results/sigma_code_lock/sha256_before_runs.txt`. The protected counts before and after the runs are 663 + 487 + 158. The previous Ξ-Net release inventory also passed. Overlapping inventories are checked separately.

The independent restore loaded 42 selected checkpoints. It recomputed 7,851 predictions including validation ablations. The count of changed coordinate arrays is 0. The verifier rejected 65 deliberate corruptions. The final scan and inventory are in `results/verification.json`.

### Files

The numerical inputs are `results/sigma_measurements.json`, `results/qualification.json`, `results/enrichment.json` and `results/locked/progress.json`. The individual coordinates, selected parameters and training traces are in `results/locked/`. Development pilots are excluded from the locked statistics.

| Figure | Light | Dark | Vector |
| --- | --- | --- | --- |
| Local scaling | [PNG](figures/sigma_scaling_light.png) | [PNG](figures/sigma_scaling_dark.png) | [PDF](figures/sigma_scaling_light.pdf) |
| A and D | [PNG](figures/sigma_unified_light.png) | [PNG](figures/sigma_unified_dark.png) | [PDF](figures/sigma_unified_light.pdf) |
| Public comparison | [PNG](figures/sigma_public_light.png) | [PNG](figures/sigma_public_dark.png) | [PDF](figures/sigma_public_light.pdf) |
| Geometry and parity | [PNG](figures/sigma_geometry_light.png) | [PNG](figures/sigma_geometry_dark.png) | [PDF](figures/sigma_geometry_light.pdf) |

Replay the local verification from the project root with `.cache/env/bin/python -B scripts/verify_sigma.py`. Add `--replay` to restore and rerun all selected checkpoints in serial order.
