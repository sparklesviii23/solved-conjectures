# Θ-Net v3 | Measured results

(c) 2026 Vlad-Andrei Pomirleanu

## Decision

**The local scaling and replay checks passed. The five-task accuracy objective was not met.** A shape error and R2 bond error set new first-place values in their registered comparison groups. Each task also had at least one missed requirement. The largest shortfall was on R1. All 42 grouped true contacts remained live and none entered the recruited patches.

On the M4 Pro, the **1,048,576-site supervised step** took **649.214 ms** with **1.124 GB active** and **1.682 GB combined**. The **10,485,760-site forward** took **2.257 s** including preparation with **6.355 GB combined**. All coordinates were finite and repeated byte for byte within each inference mode. The larger forward used a 16-mode projection. The scale inputs were generated locally. The finite benchmark chart has different local operators, losses and observed inputs. No live RTX result is available.

The [frozen measurements](results/theta_v3_measurements.json) contain 44 scalar checks. All 20 local scaling, goal, ribbon and optional-lift checks passed. Eight of the 24 finite benchmark checks passed. That gives **28 passed and 16 missed**. The qualification and integrity checks are recorded separately. They do not offset a missed benchmark threshold.

| Task | Checks passed | Measured outcome | Missed requirements |
| --- | ---: | --- | --- |
| A | 2/3 | RMSD 4.204683, first of 13 | Agreement 0.491344 was below 0.492. |
| D | 1/3 | Zero rank-five violations | Error 0.230400 exceeded the strict 0.2303 limit and ranked second of 13. |
| R1 | 0/6 | 0 grouped hits in 798 calls | No hit or positive excess. No recruited true pair against a requirement of more than one. RMSD 15.849352 Å exceeded 14.95 Å and ranked fourth of seven. Reflections reached 65.69% against 18%. |
| R1-Scratch | 3/8 | 70 grouped hits, six dipole and 18 weld survivors. The raw F1 lower bound was positive. | F1 0.009315 was below 0.0125 and ranked second. RMSD 22.083104 Å ranked fifth. Reflections reached 44.93% against a strict 24% limit. The excess F1 lower bound was negative. |
| R2 · QM9 | 2/4 | Bond MAE 0.007829 Å, first of seven | RMSD 1.158761 Å exceeded 1.152 Å and ranked second of seven. |

The schedule ran once. Its 40 jobs completed with no failed slots. The 15 timed fits made 240,276 updates in 3,240.210 synchronized optimizer seconds. The evaluation recorded 1,983 seed-entry predictions. The largest combined peak of a scheduled process was 6.396 GB with the optional lift. The separate [replay](results/verification.json) used at most 6.4354 GB and reproduced every prediction. The receipts report zero network attempts and zero cloud spend.

See the [mathematical note](MATHEMATICS_THETA_V3.md) for proof domains, the [research note](research.md) for interpretation, and the [handoff](handoff.md) for custody, the historical BMH exception and verification commands.

## 1. Registration and mathematical checks

The [precheck](results/theta_v3_code_lock/precheck.json) passed before the [251-file source inventory](results/theta_v3_code_lock/sha256_before_runs.txt) was written. Its SHA-256 digest is `261af12d0c896cb6a554492d12868d55fb04c3999de7a37db32e428090ed6f98`. There were 325 distinct corruption labels, 325 attempted mutations and 325 rejections. The budget charged eight of twelve development starts, including one startup failure before numerical imports. Seven numerical receipts give a maximum combined peak of 3.4353 GB. The startup failure has no numerical memory receipt. The [enrollment](results/theta_v3_code_lock/enrollment.json) records zero assignment exposures and zero test reads before the lock.

The 748,160 trainable values and 5,974 registered controls give **754,134 scalars**. All three local implementations passed their tests. The CPU columns name the tensor library. Some native arithmetic witnesses are shared by all three runs.

| Local implementation | Unit cases | Signed subnormal inputs | Changed bits in sweep | Planted mirror pairs recovered | Worst matrix error, ppm |
| --- | ---: | ---: | ---: | ---: | ---: |
| M4 Pro Metal and Accelerate | 1,152 | 16,777,214 | 0 | 72/72 | 0.19144 |
| MLX CPU | 1,116 | 16,777,214 | 0 | 72/72 | 0.20001 |
| PyTorch CPU | 1,116 | 16,777,214 | 0 | 72/72 | 0.20001 |

The 3,384 cases clear the 1,620 minimum. Each implementation produced the same H64 signed-code product digest. The Sinkhorn interval uses an integer unit of 10³⁰. The signed 32-bit bound leaves 2,085,072,395 positive words of headroom after four outward-rounded bounds. The measured change of the gauged bilinear product was zero. The largest relative Hankel sum discrepancy was 5.18 × 10⁻¹⁶.

| State | Ordered comparisons | Worst output, ppm | Worst gradient, ppm | Repeat differences |
| --- | ---: | ---: | ---: | ---: |
| Initial | 84 | 4.11594 | 5.62971 | 0 |
| After 160 interleaved updates | 84 | 5.85591 | 4.89865 | 0 |

All 168 checks passed the strict 10 ppm criterion. The largest fitted output difference was on R1-Scratch. The largest gradient difference was on D at initialization. The [individual cases](results/development/run07) retain the array names, directions and relative errors. The fitted checkpoint for parity is distinct from the 15 timed benchmark checkpoints.

### Boundary identity

The field comparison covers 30 scalar words per logical slot, including the prior and the local term. It uses two expressions of the v3 germ formula. The reference keeps bounded materialized slabs. The following entries are ordered by tile width.

| Sites | Field words | Changed field words | Tile widths | Changed forward words | Relative full gradient difference | Reference gradient norm |
| ---: | ---: | ---: | --- | --- | --- | ---: |
| [4,160](results/development/run07/section4160.json) | 1,996,800 | 0 | 64, 1,024, 4,096 | 0, 0, 0 | 0, 0, 0 | 0.575381 |
| [8,255](results/development/run07/section8255.json) | 3,962,400 | 0 | 64, 1,024, 4,096 | 0, 0, 0 | 0, 0, 0 | 0.471150 |

The second order ends in a 63-site leaf. Both nonzero derivatives agree with the reference at all three widths. The stricter 0.5 ppm limit applies to this comparison. The [independent 256-site unrolled CPU calculation](results/development/run07/cpu_reference.json) measured 0.02761 ppm forward and 1.10662 ppm gradient difference. Its independently implemented arithmetic gives a separate check.

## 2. Generated-graph scaling on Apple M4 Pro

Each time below is the median of three synchronized repetitions after one warmup. The figures use decimal GB and milliseconds. Forward and update timings exclude preparation. Gross forward includes preparation and the finite-output check. The update includes the loss, reverse derivative, Adam and one Eigen-SWA readout. The active columns include native section buffers and the library active peak. Combined includes host RSS and cache. The guard stops at 9.25 GB for a 9.50 GB ceiling. A dash means that the schedule has no such measurement.

| Sites | Prep ms | Forward ms | Gross ms | Forward active GB | Forward combined GB | Update ms | Update active GB | Update combined GB |
| ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| 256 | 0.185 | 3.560 | 3.745 | 0.0483 | 0.1930 | 7.319 | 0.1842 | 0.3545 |
| 512 | 0.196 | 4.085 | 4.281 | 0.0486 | 0.1919 | 7.758 | 0.1894 | 0.3556 |
| 1,024 | 0.312 | 4.145 | 4.456 | 0.0490 | 0.1932 | 7.951 | 0.1849 | 0.3528 |
| 2,048 | 0.360 | 5.130 | 5.445 | 0.0499 | 0.1946 | 8.358 | 0.1858 | 0.3545 |
| 4,096 | 0.424 | 7.302 | 7.717 | 0.0517 | 0.1968 | 9.650 | 0.1876 | 0.3580 |
| 8,192 | 1.059 | 3.745 | 4.775 | 0.0553 | 0.2024 | 12.057 | 0.1913 | 0.3825 |
| 16,384 | 1.098 | 6.051 | 7.165 | 0.0625 | 0.2135 | 17.784 | 0.1986 | 0.3965 |
| 32,768 | 2.020 | 9.146 | 11.273 | 0.0769 | 0.2341 | 27.540 | 0.2133 | 0.4211 |
| 65,536 | 3.870 | 16.115 | 20.566 | 0.1057 | 0.2724 | 48.984 | 0.2426 | 0.4708 |
| 131,072 | 7.641 | 30.353 | 37.914 | 0.1634 | 0.3536 | 91.033 | 0.3014 | 0.5760 |
| 262,144 | 13.388 | 58.462 | 72.000 | 0.2788 | 0.5149 | 166.743 | 0.4188 | 0.7823 |
| 524,288 | 28.599 | 115.082 | 143.681 | 0.5095 | 0.8379 | 327.053 | 0.6537 | 1.2016 |
| [1,048,576](results/locked/scale_1048576/result.json) | 54.064 | 229.013 | 282.915 | 0.9709 | 1.4839 | 649.214 | 1.1235 | 1.6817 |
| 2,097,152 | 57.004 | 373.014 | 430.611 | 0.9584 | 1.4371 | — | — | — |
| 4,194,304 | 123.214 | 759.472 | 880.770 | 1.8687 | 2.6816 | — | — | — |
| [10,485,760](results/locked/scale_10485760/result.json) | 343.373 | 1,918.300 | 2,257.455 | 4.5994 | 6.3545 | — | — | — |

The forward timings at 4,096 and 8,192 are nonmonotone. The table retains both measurements. The full 64-mode chart runs through 1,048,576 sites. The next three orders use the 16-mode projection and rounded 16-bit halo. The latter accounts for the discontinuity in memory. All coordinates at every order were finite. Every repeated forward agreed byte for byte within its mode.

At 32,768 sites the v2 record has 11.003 ms preparation, 134.165 ms forward, 544.309 ms per update and 1.2862 GB active for the update. The new job clears 5, 55 and 220 ms and 0.45 GB, including the 35 and 160 ms time goals. At 262,144 sites it clears 1,800 ms and 1.30 GB. These are comparisons of the two registered workloads. They use different section operators.

### The two largest target orders

At **1,048,576** sites the three measured update times were 651.522, 649.214 and 647.256 ms. Including preparation, the median was 703.859 ms. The median synchronized readout cost was 0.973 ms. The losses across warmup and three successive updates were 48.19253, 48.17887, 48.16796 and 48.15950. All four parameter digests differ. Active storage was 1,123,536,908 bytes. The monitored combined peak was 1,681,712,674 bytes. Both the 6.80 GB gate and the 2.50 GB active goal passed on this Mac.

At **10,485,760** sites, 2,560 tiles made 5,120 visits. The two arenas occupied 33,554,432 bytes. There were zero new native buffer reservations during application. The two-engine run wrote 31,457,280 finite coordinate components. Its three gross times ranged from 2.248 to 2.262 s. The median of 2.257 s clears the 25 s gate. Arena setup took a separate 24.104 ms. The recorded sum of 1,752,743,936 host bytes and 4,601,789,404 active and cache bytes was 6,354,533,340 bytes. This clears the 9.50 GB limit.

The implicit domains at the second order have 109,951,162,777,600 ordered pairs and 1,152,921,504,606,846,976,000 ordered triples. The implementation evaluates a sparse section of this domain. Counting the whole Cartesian product as executed work would overstate throughput.

### Optional pointwise lift

The base path uses Metal and the CPU. The optional path requests CPU and Neural Engine execution for a Core ML pointwise operation on the next tile. Its output changes the head input. The output digest is therefore specific to a mode. The measurements below are medians, with memory peaks in the final two columns.

| Sites | Core ML | Forward ms | Gross ms | Active GB | Combined GB |
| ---: | --- | ---: | ---: | ---: | ---: |
| 32,768 | Off | 9.146 | 11.273 | 0.0769 | 0.2341 |
| 32,768 | On | 10.655 | 12.586 | 0.0767 | 0.4211 |
| 1,048,576 | Off | 229.013 | 282.915 | 0.9709 | 1.4839 |
| 1,048,576 | On | 265.198 | 327.809 | 0.9707 | 1.7065 |
| 10,485,760 | Off | 1,918.300 | 2,257.455 | 4.5994 | 6.3545 |
| 10,485,760 | On | 2,269.836 | 2,620.520 | 4.5996 | 6.3960 |

| Sites | Lift | Metal ms | CPU ms | Metal ∩ CPU ms | Core ML ms | Metal ∩ Core ML ms | All three ms |
| ---: | --- | ---: | ---: | ---: | ---: | ---: | ---: |
| 32,768 | Off | 7.089 | 0.234 | 0.170 | — | — | — |
| 32,768 | On | 7.084 | 0.374 | 0.020 | 2.372 | 1.511 | 0.020 |
| 1,048,576 | Off | 223.576 | 6.200 | 5.103 | — | — | — |
| 1,048,576 | On | 223.710 | 8.332 | 0.207 | 70.324 | 53.664 | 0.207 |
| 10,485,760 | Off | 1,875.250 | 61.161 | 53.182 | — | — | — |
| 10,485,760 | On | 1,857.018 | 123.233 | 24.495 | 817.806 | 641.590 | 24.495 |

The lift increased gross latency by 11.65%, 15.87% and 16.08% in ascending order. Core ML reported a Neural Engine preference. Timing intervals give evidence of concurrent dispatch. They cannot establish physical Neural Engine occupancy, the use of particular SME instructions or the fraction of peak throughput. The auxiliary BF16 distance calculation is outside the coordinate derivative. The lift is outside training and the parity test.

The largest two-engine coordinate digest is `668da42189a33948c04256d8cea87dfb624f592ad30207fcf381e718f576d06d`. With the lift it is `cc6fb0f43bb791c722cc36d007f14e2fabe24bc05267a9d8abc4faf5e17a32c2`. Both modes passed their repeat checks independently.

### Long-span four-sheet ribbon

The fold includes antiparallel convolution, corridor search, the section, the sheet lift, cell exclusion and energy selection. All nine orders recovered both planted boundary stacks of 18 and 15 pairs. Each selected sheet 3 with indices starting at zero. These observations refer to one generated word per order.

| Symbols | Fold ms | Active GB | Combined GB | Recovered pairs |
| ---: | ---: | ---: | ---: | ---: |
| 512 | 5.948 | 0.0486 | 0.1954 | 33/33 |
| 1,024 | 6.913 | 0.0490 | 0.1964 | 33/33 |
| 2,048 | 8.725 | 0.0499 | 0.1976 | 33/33 |
| 4,096 | 13.416 | 0.0517 | 0.2019 | 33/33 |
| 8,192 | 18.637 | 0.0553 | 0.2105 | 33/33 |
| 16,384 | 35.972 | 0.0625 | 0.2304 | 33/33 |
| [32,768](results/locked/ribbon_32768/result.json) | 68.971 | 0.0770 | 0.2691 | 33/33 |
| 65,536 | 137.921 | 0.1058 | 0.3482 | 33/33 |
| [131,072](results/locked/ribbon_131072/result.json) | 314.673 | 0.1635 | 0.5038 | 33/33 |

The 32,768-site time is below 500 ms. At 131,072 sites the time is below 2.30 s and active storage is below 2.50 GB. The four energies at that order were 46,261.629, 46,249.480, 46,237.510 and 46,225.354. The boundary recovery criterion checks the paired indices. It makes no claim that every Cartesian coordinate is known or that every internal pair is correct.

### Turing status

The [SM75 source](src/theta3/cuda_sm75.cu), [launcher](run_rtx2060.sh) and [verifier](verify_rtx2060.py) are included. The [four host fixtures](results/development/run07/portable.json) cover initial and fitted states at 256 and 1,024 sites. The largest relative parameter pullback difference using saved Metal cotangents was 0.26719 ppm. The local machine has no Turing device or CUDA compiler. A live build, device parity, memory limits and timing on an RTX 2060 or 2060 Super remain unverified. Mac memory figures do not certify either device.

## 3. Five frozen benchmarks

Each task used seeds 0, 1 and 2. The synchronized optimizer budgets per seed were 600 s for A, 300 s for D and 60 s for each remaining task. Preparation, validation and the held-out calculation were outside these budgets. The last update could end just after the limit. The schedule gave A 18 validation checkpoints per seed, D seven and the other tasks six each.

Selection used the earliest optimum on validation. A maximized agreement minus 0.034 times RMSD. D minimized relative distance error. R1 and R1-Scratch maximized agreement minus 0.0025 times RMSD minus 0.018 times the reflection fraction. R2 minimized RMSD plus four times bond MAE. The selected weights were restored before the held-out calculation.

A allows orthogonal alignment. R1, R1-Scratch and R2 require proper rotations. Agreement averages the fractions of off-diagonal target distances below 15 with absolute errors below 0.5, 1, 2 and 4. D uses the unsquared distance matrix. The rank-five certificate applies to the separate squared-distance matrix. The contact F1 and call-matched expectation use pooled counts. Other headline scores use arithmetic means of the three seed means. The spread is the sample standard deviation over three seeds. Thresholds use the stored precision.

### Training and checkpoint selection

| Task | Seed | Held-out entries | Total updates | Selected update | Selected s | Total s | Combined peak GB |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| A | 0 | 72 | 35,781 | 3,685 | 60.005 | 600.021 | 1.3448 |
| A | 1 | 72 | 35,908 | 1,247 | 20.009 | 600.021 | 1.3339 |
| A | 2 | 72 | 37,155 | 1,224 | 20.003 | 600.009 | 1.3493 |
| D | 0 | 32 | 31,601 | 3,011 | 30.002 | 300.008 | 0.7693 |
| D | 1 | 32 | 32,459 | 3,228 | 30.011 | 300.006 | 0.7541 |
| D | 2 | 32 | 32,531 | 3,244 | 30.001 | 300.003 | 0.7479 |
| R1 | 0 | 34 | 1,375 | 230 | 10.010 | 60.051 | 1.9909 |
| R1 | 1 | 34 | 1,383 | 233 | 10.005 | 60.015 | 1.9549 |
| R1 | 2 | 34 | 1,406 | 1,406 | 60.002 | 60.002 | 1.9463 |
| R1-Scratch | 0 | 23 | 1,204 | 211 | 10.020 | 60.041 | 1.5959 |
| R1-Scratch | 1 | 23 | 1,209 | 394 | 20.032 | 60.011 | 1.5891 |
| R1-Scratch | 2 | 23 | 1,273 | 213 | 10.013 | 60.009 | 1.6267 |
| R2 | 0 | 500 | 8,992 | 8,992 | 60.002 | 60.002 | 0.7038 |
| R2 | 1 | 500 | 8,956 | 8,956 | 60.005 | 60.005 | 0.7045 |
| R2 | 2 | 500 | 9,043 | 7,585 | 50.002 | 60.005 | 0.7005 |

### Seed scores

| Quantity | Seed 0 | Seed 1 | Seed 2 | Mean or pooled | Seed SD | Rank |
| --- | ---: | ---: | ---: | ---: | ---: | ---: |
| A RMSD | 4.203306 | 4.204794 | 4.205949 | 4.204683 | 0.001325 | 1/13 |
| A agreement | 0.491216 | 0.489659 | 0.493156 | 0.491344 | 0.001752 | 3/13 |
| D relative error | 0.230402 | 0.230397 | 0.230401 | 0.230400 | 0.000003 | 2/13 |
| R1 RMSD, Å | 15.716663 | 15.855547 | 15.975847 | 15.849352 | 0.129703 | 4/7 |
| R1 reflected | 58.82% | 73.53% | 64.71% | 65.69% | 7.40 pp | 6/7 |
| R1 grouped F1 | 0 | 0 | 0 | 0 | 0 | 2/7 tied |
| R1-Scratch RMSD, Å | 22.101084 | 22.170097 | 21.978132 | 22.083104 | 0.097237 | 5/7 |
| R1-Scratch reflected | 43.48% | 47.83% | 43.48% | 44.93% | 2.51 pp | 4/7 |
| R1-Scratch grouped F1 | 0.010010 | 0.008952 | 0.008943 | 0.009315 | 0.000613 | 2/7 |
| R2 RMSD, Å | 1.158694 | 1.158659 | 1.158929 | 1.158761 | 0.000147 | 2/7 |
| R2 bond MAE, Å | 0.007849 | 0.007795 | 0.007844 | 0.007829 | 0.000030 | 1/7 |

Here pp means percentage points. Tied ranks count the methods with strictly better scores and add one. Six methods tied at zero for R1 grouped F1. The R1 agreement mean was 0.557463, compared with 0.565464 for v2. The R1-Scratch agreement mean was 0.472472.

### Thirteen-method comparison

The first twelve rows come from the digest-checked v2 aggregate. These rows were not retrained. The 2,048-site times are historical method-specific scaling measurements, with dashes for unavailable updates. They are separate from the finite accuracy runs. The accuracy estimates use the same test partitions. Smaller values are better except for agreement.

| Method | A RMSD | A agreement | D relative error | 2,048 forward ms | 2,048 update ms |
| --- | ---: | ---: | ---: | ---: | ---: |
| Dense | 4.664601 | 0.438569 | 0.398056 | 97,587.308 | — |
| Pairmixer | 4.441626 | 0.441716 | 0.407343 | 11,953.680 | — |
| EGNN | 7.512172 | 0.317476 | 0.392084 | 30.023 | 108.962 |
| GMT-v1 | 6.780747 | 0.367335 | 0.401363 | 597.098 | — |
| BMH-Net | 6.399805 | 0.373601 | 0.393532 | 282.777 | — |
| KBC-Net | 4.509652 | 0.495066 | 0.240279 | 777.460 | — |
| Ω-Net | 4.419874 | 0.480993 | 0.255493 | 367.602 | — |
| Ω²-Net | 4.699321 | 0.427531 | 0.366173 | 104.843 | 714.867 |
| Ξ-Net | 4.845202 | 0.424177 | 0.233653 | 64.686 | 197.532 |
| Σ-Net | 4.420723 | 0.485638 | 0.232112 | 37.409 | 153.343 |
| Θ-Net | 4.266102 | 0.483219 | 0.232022 | 38.947 | 159.557 |
| Θ-Net v2 | 4.212440 | 0.491562 | 0.230366 | 16.152 | 50.771 |
| **Θ-Net v3** | **4.204683** | **0.491344** | **0.230400** | **5.130** | **8.358** |

D had zero rank-five floor violations in 96 seed-entry comparisons. All 32 target squared-distance matrices had numerical rank 12. The mean lower bound was 0.178591. The mean relative squared-distance error was 0.388143. The smallest individual margin above its bound was 0.173903. These bounds apply to squared distances. They cannot establish the registered 0.2303 threshold for unsquared distances.

### Seven-method comparison

All three RMSDs and the R2 bond error use Å. The two reflection columns give the percentage of entries for which the unrestricted least-squares alignment is improper. S denotes R1-Scratch. Both F1 columns pool the calls after grouping by observed input.

| Method | R1 RMSD | R1 mirror | R1 F1 | S RMSD | S mirror | S F1 | R2 RMSD | R2 bond MAE |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| Dense | 17.794882 | 75.49% | 0.000000 | 22.606749 | 47.83% | 0.003119 | 1.183986 | 0.278459 |
| Pairmixer | 16.720039 | 35.29% | 0.000000 | 22.523351 | 40.58% | 0.003929 | 1.183141 | 0.276413 |
| Ω-Net | 15.677887 | 51.96% | 0.003268 | 21.286964 | 44.93% | 0.005134 | 1.183321 | 0.154453 |
| Σ-Net | 15.439509 | 15.69% | 0.000000 | 21.446850 | 73.91% | 0.001888 | 1.178269 | 0.014596 |
| Θ-Net | 16.029697 | 45.10% | 0.000000 | 19.968182 | 26.09% | 0.012060 | 1.179317 | 0.014616 |
| Θ-Net v2 | 15.074629 | 27.45% | 0.000000 | 20.789646 | 31.88% | 0.008925 | 1.154030 | 0.011777 |
| **Θ-Net v3** | **15.849352** | **65.69%** | **0.000000** | **22.083104** | **44.93%** | **0.009315** | **1.158761** | **0.007829** |

## 4. Contact recruitment and survival

Each cell in the five-stage table gives **true hits / calls**, summed over the three seeds. Proposals are eligible pairs. Live pairs pass the support mask. Recruited pairs belong to any of the three disjoint patches. Reached pairs belong to a patch imposed by the selected sheet and close to less than 8 Å. Final calls include every pair at least 12 indices apart with distance below 8 Å. The final set can gain pairs outside the imposed patches. The stages therefore do not form five nested sets.

Entry rows retain every labeled example. Group rows merge repeated observations and take the union of truth. There are 52 R1 positives per seed at entry level and 14 per seed after grouping. The grouped denominator over the three seeds is 42. The registered recruitment check uses entry counts. The historical 42 to 1 to 0 comparison uses grouped counts.

| Task | Unit | Version | Proposals | Live | Recruited | Reached | Final |
| --- | --- | --- | ---: | ---: | ---: | ---: | ---: |
| R1 | Entry | v2 | 156/69,057 | 156/68,940 | 2/2,485 | 0/641 | 0/2,231 |
| R1 | Entry | v3 | 156/69,057 | 156/68,940 | 0/2,662 | 0/880 | 0/3,094 |
| R1 | Group | v2 | 42/17,556 | 42/17,520 | 1/640 | 0/177 | 0/634 |
| R1 | Group | v3 | 42/17,556 | 42/17,520 | 0/713 | 0/232 | 0/798 |
| R1-Scratch | Entry | v2 | 1,341/555,126 | 1,284/549,654 | 36/1,742 | 4/503 | 67/13,962 |
| R1-Scratch | Entry | v3 | 1,341/555,126 | 1,284/549,654 | 29/1,820 | 6/652 | 70/13,971 |
| R1-Scratch | Group | v2 | 1,329/548,682 | 1,272/543,222 | 36/1,598 | 4/459 | 67/13,667 |
| R1-Scratch | Group | v3 | 1,329/548,682 | 1,272/543,222 | 29/1,660 | 6/603 | 70/13,683 |

All 102 R1 seed-entry predictions had three nonempty patches. Seven chose sheet 2 and 95 chose sheet 3. Of 42 true grouped live pairs, zero appeared in the recruited set. The call count at this stage rose from 640 to 713 while correct recruitment fell from one to zero. The selected sheets imposed 686 calls. Of those, 232 closed and none was true. More closures alone would not have recovered a true recruited pair from these same patches.

In R1-Scratch all 69 seed-entry predictions also had three nonempty patches. Sheets 1, 2 and 3 won 3, 10 and 56 times. The 1,347 pooled grouped positives include 18 outside the proposal set. A further 57 dropped out between the proposal and live masks. Among the 1,272 true live pairs, 29 entered patches and six survived on a selected sheet. Across all final calls the method gained three correct contacts over v2 while adding 16 calls.

### Grouped attribution of final contacts

A dipole survivor lies in a recruited patch and in the final distance set. A weld survivor lies in the coaxial support and in the final distance set. Imposed pairs are the prefix of patches enabled on the chosen sheet. These are intersections with different support sets. The final set may also contain calls outside both.

| Task | Version | Imposed hits/calls | Dipole survivors/calls | Weld survivors/calls | Final hits/calls |
| --- | --- | ---: | ---: | ---: | ---: |
| R1 | v2 | 1/561 | 0/177 | 0/0 | 0/634 |
| R1 | v3 | 0/686 | 0/232 | 0/0 | 0/798 |
| R1-Scratch | v2 | 36/1,403 | 4/466 | 18/111 | 67/13,667 |
| R1-Scratch | v3 | 29/1,534 | 6/611 | 18/111 | 70/13,683 |

The notation 0/0 means no observed calls on that support. All table entries are counts. A zero denominator has no defined precision.

### Matched uniform calls and uncertainty

The uniform expectation is calculated separately for each input at its observed number of calls. Excess is the observed hit count minus the sum of those expectations. Neither the number of ordered sites nor a pooled prevalence across unequal chain lengths is an appropriate denominator for this control.

| Task | Unit | Positives | Hits | Calls | Uniform hits | Excess hits | Precision | Recall | Micro-F1 |
| --- | --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| R1 | Entry | 156 | 0 | 3,094 | 6.864 | −6.864 | 0 | 0 | 0 |
| R1 | Group | 42 | 0 | 798 | 1.849 | −1.849 | 0 | 0 | 0 |
| R1-Scratch | Entry | 1,359 | 70 | 13,971 | 34.487 | 35.513 | 0.005010 | 0.051508 | 0.009132 |
| R1-Scratch | Group | 1,347 | 70 | 13,683 | 33.888 | 36.112 | 0.005116 | 0.051967 | 0.009315 |

The 95% percentile intervals use 10,000 resamples of entire observed-word clusters with the three predictions kept together. The resampling seed was 5943. The last column gives the fraction of resamples with more hits than the matched uniform expectation.

| Task | Words | Grouped micro-F1 interval | Excess F1 interval | Excess hit interval | Positive fraction |
| --- | ---: | ---: | ---: | ---: | ---: |
| R1 | 9 | [0, 0] | [−0.007879, −0.001155] | [−3.708, −0.427] | 0.00% |
| R1-Scratch | 21 | [0.004199, 0.016288] | [−0.000379, 0.011615] | [−2.687, 80.346] | 96.54% |

The R1-Scratch point estimate of excess F1 was 0.004805. Its lower percentile crosses zero. The raw F1 lower bound passes. The separate excess bound fails. The 44.93% reflection fraction also exceeds the more ambitious 22% design goal. In both chain tasks the unrestricted RMSD still exceeded the target or the best prior proper RMSD. A sign correction alone could not close the shape gap on these coordinates.

## 5. Publication plates

| Plate | Dark raster | Light raster | Light vector |
| --- | --- | --- | --- |
| 1 · Generated sections and historical coverage | [PNG](figures/fig1_ten_million_token_scaling_dark.png) | [PNG](figures/fig1_ten_million_token_scaling_light.png) | [PDF](figures/fig1_ten_million_token_scaling_light.pdf) |
| 2 · Shape, distance and latency frontiers | [PNG](figures/fig2_lineage_pareto_v3_dark.png) | [PNG](figures/fig2_lineage_pareto_v3_light.png) | [PDF](figures/fig2_lineage_pareto_v3_light.pdf) |
| 3 · Boundary support, orientation and contacts | [PNG](figures/fig3_cohomology_chirality_contacts_dark.png) | [PNG](figures/fig3_cohomology_chirality_contacts_light.png) | [PDF](figures/fig3_cohomology_chirality_contacts_light.pdf) |
| 4 · Geometry, numerical parity and overlap | [PNG](figures/fig4_public_and_heterogeneous_silicon_dark.png) | [PNG](figures/fig4_public_and_heterogeneous_silicon_light.png) | [PDF](figures/fig4_public_and_heterogeneous_silicon_light.pdf) |

The [physical audit](results/plates.json) covers eight RGB images at 5,000 by 3,400 pixels and 300 DPI, with backgrounds #141618 and #FFFFFF. The four single-page, 1,200 by 816 point vector PDFs use embedded Helvetica Neue faces and contain zero raster images. The two colour layouts have 86, 158, 85 and 141 checked labels per plate respectively, with zero label collisions.

All eight raster editions and four independently rendered PDF pages were inspected. The large-order endpoints, packed row connections, mirrored rung labels, tabulated contact counts, parity cells and hardware intervals remained legible. In plate 2 the v2 and v3 points nearly coincide in the A–D plane at full lineage scale. The separate identifiers and numerical rows resolve their values. Plate 3 uses entry counts in the five-stage table and grouped counts in its two concluding lines. Plate 4 shows interval overlap, without attributing occupancy to a compute unit.

## 6. Reproduction

From the release directory run `./verify_release.py --replay`. The program checks the frozen source, protected inventories and data digests. It verifies all 40 job receipts, repeats 16 base forwards, three optional forwards and nine ribbons, and restores 15 selected checkpoints for validation and held-out predictions. It also checks the published files. The timed fits are single-use. The historical aggregate used for the comparisons has SHA-256 digest `ee83ef1aa5cb87739857209f1cf0991ad078bcba351a8022c35c606050bd62b2`.

The [file inventory](RELEASE.sha256) and [verification guide](README.md) identify the original local dependencies. Keep all aggregate and per-seed records together. The conclusions above refer only to this registered run.
