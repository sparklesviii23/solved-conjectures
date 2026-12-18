# KBC-Net evaluation

Vlad-Andrei Pomirleanu

**Revised parity — PASS. Original parity — FAIL. CUDA invariants — PASS.**

## Main results

KBC-Net has the highest mean distance agreement on the L4. KBC-Net leads on the M4 Pro. Pairmixer has the lowest mean RMSD on the M4 Pro. Pairmixer leads on the L4.

At N = 4,096, KBC-Net is 24.58 times as fast as Dense on the same A100. The forward pass uses 98.04% less peak memory.

At N = 65,536, the A100 forward pass takes 36.856 s for KBC-Net and 0.278 s for EGNN. The corresponding peak allocations are 13.224 GB and 3.338 GB.

KBC-Net has the lowest mean falsifier error. Its peak training memory on the L4 exceeds that of each comparison method.

The primary comparisons contain 72 seed results. The final CUDA rerun passed the revised gate. The original gradient test remains a failure.

None of the methods recovered a long-range pair on the RNA test set. There were 52 eligible pairs across 18 cases.

KBC-Net has the highest mean distance agreement on the experimental RNA set. It also has the smallest QM9 bond error. It does not have the lowest mean RMSD on either public set.

## Approval and numerical limits

The revised criterion received approval after the first parity results. It retains the CUDA invariants and changes the numerical limits. Gradient disclosure replaces the gradient threshold.

The pair distance errors range from 3.30117e-05 to 0.000141044. The new limit is 0.0002. The coordinate and all-pair errors range from 0.00119826 to 0.00362088. The new limit is 0.005.

The maximum gradient errors on repeated MLX runs range from 0.00379739 to 0.0136466. The original limit was 0.0001. The limits for a common gradient are incompatible for the measured repeat pairs.

The regularized pivot inverse is sensitive to rounding in the CPU control. This control does not isolate every source of error on CUDA.

## Validation protocol

The comparison uses the first valid example of each size in the validation set. Both implementations use the same checkpoint and inputs. The spectral probes are identical.

The precision is float32. The original limit for each tensor was strictly below 0.0001.

Each error is the maximum absolute difference divided by the maximum absolute reference value. A zero reference requires exact equality.

X gives the coordinates without alignment. The pivot and edge columns give the predicted distances. The next column uses all coordinate pairs.

| N | X | Pivot | Edge | All pairs | Maximum gradient error | Failed gradients | Original verdict |
| --- | --- | --- | --- | --- | --- | --- | --- |
| 64 | 0.001327026 | 4.946625e-05 | 3.822285e-05 | 0.001198259 | 0.02335737 | 375/375 | FAIL |
| 128 | 0.002767819 | 3.301167e-05 | 3.649337e-05 | 0.002069578 | 0.06410536 | 375/375 | FAIL |
| 256 | 0.003620882 | 8.8491e-05 | 0.0001410439 | 0.002684612 | 0.2020525 | 375/375 | FAIL |

Each gradient uses the full training objective. The comparison uses the same preprocessed tensors. It does not certify preprocessing parity.

## Reference repeatability

The checkpoint and all input arrays are identical across the repeat runs. The coordinates agree. The gradients vary.

Let a and b be two measured reference gradients. The triangle inequality gives a lower bound for the larger relative error of any common candidate.

$$\frac{|a_j-b_j|}{\lVert a\rVert_\infty+\lVert b\rVert_\infty}.$$

| N | Repeat | Tensor | Flat index | X error | Gradient error | Lower bound |
| --- | --- | --- | --- | --- | --- | --- |
| 64 | repeat | blocks.3.0.bg.bias | 35 | 0 | 0.00803763 | 0.00400273 |
| 64 | repeat_b | blocks.3.0.bg.bias | 35 | 0 | 0.00584256 | 0.00292984 |
| 64 | repeat_c | blocks.3.0.bg.bias | 35 | 0 | 0.00926015 | 0.00460874 |
| 128 | repeat | condense.pool.bias | 1 | 0 | 0.00872396 | 0.00434303 |
| 128 | repeat_b | condense.pool.bias | 1 | 0 | 0.0136466 | 0.00677708 |
| 128 | repeat_c | blocks.2.0.gate.weight | 2770 | 0 | 0.00534749 | 0.0026721 |
| 256 | repeat | blocks.0.2.norm.weight | 18 | 0 | 0.0092777 | 0.00463726 |
| 256 | repeat_b | blocks.0.2.norm.weight | 18 | 0 | 0.00379739 | 0.00190017 |
| 256 | repeat_c | blocks.0.2.norm.weight | 18 | 0 | 0.00740345 | 0.00369948 |

The bounds apply to these pairs of measurements. They do not exclude agreement with a single frozen reference. They do not explain the forward error.

The file `results/sensitivity.json` contains the scalar values and norm sums. A separate control increases each input feature by one representable step.

## Solver control

The CPU control uses the reference distances, weights, support and probes. It bypasses the pair operations. The first spectral coordinates already exceed the limit.

| N | Pivot error | Edge error | Spectral coordinate error | Final coordinate error |
| --- | --- | --- | --- | --- |
| 64 | 0.0 | 0.0 | 0.0008767474 | 0.001203519 |
| 128 | 0.0 | 0.0 | 0.001298827 | 0.00159968 |
| 256 | 0.0 | 0.0 | 0.001730371 | 0.005641167 |

| N | Pivot inverse error | Centered product error |
| --- | --- | --- |
| 64 | 0.001139849191531539 | 0.0016084025846794248 |
| 128 | 0.0009930531959980726 | 0.0011550886556506157 |
| 256 | 0.0009004564490169287 | 0.0010905908420681953 |

The control does not measure CUDA performance. The file `results/solver_control.json` contains the intermediate errors.

## CUDA invariants

The initial run passed 3 of 13 tests. A projection matrix remained on the host. The sample decomposition took 5.2321 ms.

The revised implementation places the projection matrix on the input device. Parallel threads share each Jacobi rotation. The decomposition took 2.2862 ms at N = 32,768. The limit is 5 ms.

The final run passed 13 of 13 tests on NVIDIA L4. The file `results/invariants_cuda.json` contains the measurements.

| Group | Result |
| --- | --- |
| 1_full_rank | PASS |
| 2_residual | PASS |
| 3_sample_modes | PASS |
| 4_krein | PASS |
| 5_geometry | PASS |
| 6_gpu | PASS |
| 6b_chunked | PASS |
| 7_gradients/KBC-Full | PASS |
| 7_gradients/KBC-NoCondense | PASS |
| 7_gradients/KBC-NoTriAtt | PASS |
| 7_gradients/KBC-NoSMACOF | PASS |
| 7_gradients/KBC-NoKreinMDS | PASS |
| 7_gradients/KBC-NoSparse | PASS |

## Benchmark A

The time budget is 600 s per seed. The fixed splits contain 190 train, 48 val, 72 test cases.

Each entry gives the mean and sample standard deviation over seeds. The unit of observation is the seed. A single run has no error estimate.

The benchmark uses orthogonal Kabsch alignment with reflections. Near-pair recovery uses the middle vertices of the marked segments. Latency includes coordinate recovery. It excludes preprocessing.

The Dense and Pairmixer implementations predict distances. Classical multidimensional scaling gives their coordinates. Pairmixer retains triangle products and transitions. It removes triangle attention.

The EGNN uses chain edges, chords, sample correlations and dynamic neighbors. Its initial coordinates form a helix. The correlation search uses blocked exact products. Its preprocessing cost can grow quadratically.

The baselines use Adam with a warm-up schedule. KBC-Net also uses cosine decay and exponential weight averaging. Equal training time does not imply equal update counts.

The KBC-Net figures for Metal use the archived runs. The comparison also reuses the archived BMH-Net runs and the first GMT-v1 run. The file `frozen.json` identifies each source.

The implementations follow the [Pairmixer ablation](https://proceedings.iclr.cc/paper_files/paper/2026/hash/b7fd4aa7246ccfe46e61b52884bf1d11-Abstract-Conference.html) and the [EGNN update](https://proceedings.mlr.press/v139/satorras21a.html). These are task adaptations.

### M4

| Method | Seeds | RMSD | Agreement | Recovery | Overlap (%) | Latency at N = 256 (ms) | Peak (MiB) | Updates |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| Dense | 3 | 4.6646 ± 0.2335 | 0.4386 ± 0.0020 | 0.9626 ± 0.0302 | 2.306696 ± 0.334319 | 317.51 ± 218.46 | 2,887.96 ± 0.00 | 1,253.67 ± 563.98 |
| Pairmixer | 3 | 4.4416 ± 0.1240 | 0.4417 ± 0.0044 | 0.9923 ± 0.0041 | 2.075935 ± 0.295323 | 98.54 ± 0.82 | 1,936.99 ± 3.97 | 3,138.33 ± 37.23 |
| EGNN | 3 | 7.5122 ± 1.4188 | 0.3175 ± 0.0577 | 0.5131 ± 0.1241 | 0.425647 ± 0.033383 | 5.49 ± 0.14 | 609.79 ± 1.33 | 49,243.33 ± 9.07 |
| KBC-Net | 3 | 4.5097 ± 0.0600 | 0.4951 ± 0.0007 | 0.9904 ± 0.0058 | 0.000057 ± 0.000050 | 76.69 ± 4.44 | 3,000.02 ± 0.31 | 3,508.33 ± 76.17 |
| GMT-v1 | 3 | 6.7807 ± 0.7487 | 0.3673 ± 0.0548 | 0.4981 ± 0.0254 | 0.266652 ± 0.133447 | 69.55 ± 1.07 | 1,013.87 ± 30.28 | 7,090.33 ± 63.07 |
| BMH-Net | 3 | 6.3998 ± 0.1085 | 0.3736 ± 0.0240 | 0.4838 ± 0.0879 | 0.421023 ± 0.203873 | 36.23 ± 5.67 | 1,572.40 ± 7.16 | 6,311.67 ± 515.89 |

The ratio of mean Dense overlap to mean KBC-Net overlap is 40,339.27.

### L4

| Method | Seeds | RMSD | Agreement | Recovery | Overlap (%) | Latency at N = 256 (ms) | Peak (MiB) | Updates |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| Dense | 3 | 4.3654 ± 0.0545 | 0.4523 ± 0.0018 | 0.9811 ± 0.0201 | 2.013507 ± 0.348212 | 98.53 ± 0.51 | 1,196.19 ± 0.00 | 2,439.67 ± 47.75 |
| Pairmixer | 3 | 4.3025 ± 0.0541 | 0.4512 ± 0.0080 | 0.9934 ± 0.0027 | 2.230243 ± 0.290118 | 103.18 ± 0.57 | 1,113.22 ± 0.58 | 3,555.67 ± 41.86 |
| EGNN | 3 | 6.3133 ± 0.1694 | 0.3747 ± 0.0067 | 0.6157 ± 0.0391 | 0.557840 ± 0.026500 | 36.36 ± 1.47 | 227.15 ± 0.01 | 10,622.00 ± 61.00 |
| KBC-Net | 3 | 4.6040 ± 0.0521 | 0.4874 ± 0.0003 | 0.9842 ± 0.0079 | 0.000014 ± 0.000025 | 136.92 ± 3.12 | 4,951.08 ± 1.41 | 1,102.00 ± 2.00 |

The ratio of mean Dense overlap to mean KBC-Net overlap is 140,848.07.

![Benchmark A](figures/fig2_symmetric_baselines_benchA_light.png)

## Metric falsifier

The squared target distances have rank 12. The training budget is 300 s per seed.

D1 requires a relative squared-distance error of at least 0.178591. D2 limits the distance error to 1.25 times the SMACOF reference of 0.221853.

D3 requires a lower mean error than the corresponding Dense mean after coordinate recovery. The table also gives the original comparison with the frozen Dense run. A method cannot improve on itself in the same comparison.

The SMACOF value is a numerical reference. Its global optimality has no certificate. The archived GMT-v1 and BMH-Net results have a single seed.

### M4

| Method | Seeds | Relative distance error | Relative squared error | D1 | D2 | D3 | D3 vs frozen Dense |
| --- | --- | --- | --- | --- | --- | --- | --- |
| Dense | 3 | 0.3981 ± 0.0260 | 0.5701 ± 0.0372 | PASS | FAIL | Self | PASS |
| Pairmixer | 3 | 0.4073 ± 0.0056 | 0.5846 ± 0.0061 | PASS | FAIL | FAIL | PASS |
| EGNN | 3 | 0.3921 ± 0.0054 | 0.6374 ± 0.0167 | PASS | FAIL | PASS | PASS |
| KBC-Net | 3 | 0.2403 ± 0.0003 | 0.3824 ± 0.0006 | PASS | PASS | PASS | PASS |
| GMT-v1 | 1 | 0.4014 | 0.6708 | PASS | FAIL | FAIL | PASS |
| BMH-Net | 1 | 0.3935 | 0.6290 | PASS | FAIL | PASS | PASS |

### L4

| Method | Seeds | Relative distance error | Relative squared error | D1 | D2 | D3 | D3 vs frozen Dense |
| --- | --- | --- | --- | --- | --- | --- | --- |
| Dense | 3 | 0.4142 ± 0.0174 | 0.5943 ± 0.0230 | PASS | FAIL | Self | PASS |
| Pairmixer | 3 | 0.4079 ± 0.0050 | 0.5840 ± 0.0052 | PASS | FAIL | PASS | PASS |
| EGNN | 3 | 0.3873 ± 0.0022 | 0.6334 ± 0.0077 | PASS | FAIL | PASS | PASS |
| KBC-Net | 3 | 0.2418 ± 0.0001 | 0.3851 ± 0.0006 | PASS | PASS | PASS | PASS |

![Falsifier and resource comparisons](figures/fig4_falsifier_and_pareto_light.png)

## Public data

Both tests use the L4. The time limit excludes data preparation, validation and test scoring. The comparisons use proper rotations. All coordinates and distances use ångströms.

The input fields use Gaussian samples from the regularized graph Laplacian. Independent Gaussian noise perturbs each field. No feature uses a target coordinate. The sequence graph determines the RNA samples. Bond order determines the QM9 graph weights.

### Experimental RNA

The [RCSB search](https://search.rcsb.org/) supplies the identifiers. The first experimental model must contain both C4′ and C1′ coordinates at every position. C4′ is the target.

The search retained 189 structures against a target of approximately 220. The maximum resolution value is 3.46 Å.

The split uses global sequence alignments. global +2/-1, gap open -8, extension -1. Identical columns divided by alignment length. The largest cross-split identity is 39.7260%. The file `data/pdb_rna_splits.json` lists the entries.

The partition excludes conflicting structures. It also separates the length ranges. Sequence identity alone cannot guarantee independence at the family level.

The chords maximize the weight of noncrossing canonical pairs from the sequence. The samples are synthetic. They do not come from an alignment or measured restraints.

The TM column uses the fixed correspondence and the Kabsch fit. No search for the maximum TM-score occurs. Recovery pools the eligible long-range pairs. Other metrics average over structures.

### Equilibrium coordinates

The [QM9 archive](https://deepchemdata.s3-us-west-1.amazonaws.com/datasets/gdb9.tar.gz) contains calculated equilibrium coordinates. These are computational targets.

The [DeepChem loader](https://github.com/deepchem/deepchem/blob/master/deepchem/molnet/load_function/qm9_datasets.py) identifies the dataset. The file `data/mol3d_splits.json` gives the record numbers and scaffolds.

The split excludes duplicate molecular graphs and empty scaffolds. The graph order and size filters restrict the evaluation population. Each scaffold occurs in one split only. The sample uses a size filter and a bounded source prefix.

The scaffold counts are 173 in test, 99 in val, 525 in train.

The inputs encode element, degree and bond order. The sample field uses the full bond graph. The KBC sparse chord table uses a greedy matching. The fixed vertex order and sparse neighborhoods differ across methods.

### R1 measurements

Each run uses 60 s. C4 prime, rigid Kabsch, distance agreement, TM normalized by length after rigid fit, long-range pair recall at 8 A and separation >=12, clash below 3 at separation >=2, latency ms.

| Split | Cases | Minimum N | Maximum N |
| --- | --- | --- | --- |
| train | 127 | 53 | 128 |
| val | 28 | 161 | 267 |
| test | 34 | 45 | 52 |

| Method | Seeds | RMSD | Agreement | TM | Recovery | Clashes (%) | Latency (ms) |
| --- | --- | --- | --- | --- | --- | --- | --- |
| Dense | 3 | 16.8012 ± 0.5376 | 0.1672 ± 0.0143 | 0.0416 ± 0.0031 | 0.0000 ± 0.0000 | 0.247026 ± 0.018543 | 22.25 ± 1.09 |
| Pairmixer | 3 | 16.7048 ± 0.7927 | 0.1688 ± 0.0129 | 0.0462 ± 0.0084 | 0.0000 ± 0.0000 | 0.243883 ± 0.059253 | 11.87 ± 0.11 |
| EGNN | 3 | 24.3801 ± 1.4760 | 0.0971 ± 0.0174 | 0.0225 ± 0.0031 | 0.0000 ± 0.0000 | 0.132859 ± 0.094718 | 36.91 ± 0.23 |
| KBC-Net | 3 | 18.9587 ± 0.5839 | 0.2895 ± 0.0338 | 0.0349 ± 0.0027 | 0.0000 ± 0.0000 | 0.004168 ± 0.007220 | 142.07 ± 3.37 |

Pairmixer has the lowest mean RMSD.

### R2 measurements

Each run uses 60 s. rigid Kabsch, all unique distance MAE, bond MAE, nonbonded overlap below 1 A, latency ms.

| Split | Cases | Minimum N | Maximum N |
| --- | --- | --- | --- |
| test | 500 | 16 | 24 |
| val | 300 | 16 | 22 |
| train | 2000 | 16 | 22 |

| Method | Seeds | RMSD | Distance MAE | Bond MAE | Overlap (%) | Latency (ms) |
| --- | --- | --- | --- | --- | --- | --- |
| Dense | 3 | 1.1979 ± 0.0228 | 0.4647 ± 0.0271 | 0.3233 ± 0.0350 | 3.899119 ± 0.155281 | 21.56 ± 0.88 |
| Pairmixer | 3 | 1.2038 ± 0.0355 | 0.3870 ± 0.0172 | 0.2544 ± 0.0373 | 3.689712 ± 0.111289 | 11.32 ± 0.30 |
| EGNN | 3 | 1.7656 ± 0.0217 | 0.6196 ± 0.0160 | 0.3271 ± 0.0037 | 0.563306 ± 0.078456 | 36.89 ± 0.26 |
| KBC-Net | 3 | 1.6078 ± 0.0254 | 0.5085 ± 0.0083 | 0.2231 ± 0.0117 | 0.024664 ± 0.013506 | 141.44 ± 1.98 |

Dense has the lowest mean RMSD.

![Public data](figures/fig3_real_public_benchmarks_light.png)

## Scaling

Each process measures a synchronized forward pass after warm-up. The peak includes resident inputs and weights. The Metal guard counts active and cached buffers. CUDA uses peak allocated bytes.

The step uses a quadratic output objective, backward propagation, gradient clipping and an Adam update. This diagnostic excludes validation. It does not measure a full training epoch.

The comparison uses FP32 on all devices. The additional mixed-precision runs use FP16 on Metal and BF16 on CUDA. KBC-Net keeps the sensitive spectral calculations in FP32.

The initial Metal half-precision optimizer produced nonfinite values. The repeat uses FP32 master weights and optimizer state. The original measurements remain in `results/half_initial/`.

An allocation failure applies only to the tested size and implementation. A preflight limit prevents a launch. It gives no measured out-of-memory boundary.

The exponent is the least-squares slope on logarithmic axes for successful measurements at N ≥ 2,048. A fit needs at least two sizes.

| Device / method / precision | Forward α | Preprocessing α | Memory β | Forward sizes | First forward OOM | First step OOM |
| --- | --- | --- | --- | --- | --- | --- |
| M4/Dense/FP32 | — | — | — | 2,048 | — | — |
| M4/Dense/FP16 mixed | — | — | — | 2,048 | — | — |
| M4/Pairmixer/FP32 | — | — | — | 2,048 | — | — |
| M4/Pairmixer/FP16 mixed | — | — | — | 2,048 | — | — |
| M4/EGNN/FP32 | 0.9741 | 1.9058 | 0.5479 | 2,048, 4,096, 8,192, 16,384, 32,768 | — | — |
| M4/EGNN/FP16 mixed | 0.9926 | 2.0207 | 0.5764 | 2,048, 4,096, 8,192, 16,384, 32,768 | — | — |
| M4/KBC-Net/FP32 | 1.0109 | 0.9924 | 0.6846 | 2,048, 4,096, 8,192, 16,384, 32,768 | — | — |
| L4/Dense/FP32 | — | 1.1747 | — | 2,048 | 4,096 | 2,048 |
| L4/Dense/BF16 mixed | — | 1.0215 | — | 2,048 | 4,096 | 2,048 |
| L4/Pairmixer/FP32 | — | 1.1770 | — | 2,048 | 4,096 | 2,048 |
| L4/Pairmixer/BF16 mixed | — | 1.0055 | — | 2,048 | 4,096 | 2,048 |
| L4/EGNN/FP32 | 0.8126 | 1.6090 | 0.9585 | 2,048, 4,096, 8,192, 16,384, 32,768 | — | — |
| L4/EGNN/BF16 mixed | 0.6844 | 1.7299 | 0.9288 | 2,048, 4,096, 8,192, 16,384, 32,768 | — | — |
| L4/KBC-Net/FP32 | 0.9686 | 0.9664 | 0.7409 | 2,048, 4,096, 8,192, 16,384, 32,768 | — | 2,048 |
| A100/Dense/FP32 | 2.7576 | 0.6927 | 1.9990 | 2,048, 4,096 | 8,192 | 4,096 |
| A100/Dense/BF16 mixed | 2.8257 | 0.5050 | 1.9974 | 2,048, 4,096 | 8,192 | 4,096 |
| A100/Pairmixer/FP32 | — | 0.7327 | — | 2,048 | 4,096 | — |
| A100/Pairmixer/BF16 mixed | 2.0642 | 0.5338 | 1.9979 | 2,048, 4,096 | 8,192 | 4,096 |
| A100/EGNN/FP32 | 0.6188 | 1.3459 | 0.9669 | 2,048, 4,096, 8,192, 16,384, 32,768, 65,536 | — | — |
| A100/EGNN/BF16 mixed | 0.4540 | 1.3677 | 0.9422 | 2,048, 4,096, 8,192, 16,384, 32,768, 65,536 | — | — |
| A100/KBC-Net/FP32 | 0.9692 | 0.8634 | 0.8082 | 2,048, 4,096, 8,192, 16,384, 32,768, 65,536 | — | 4,096 |

The Metal run uses a 5 ms watchdog. The memory and cache limits are 10.5 GiB and 2 GiB.

The Metal preprocessing times include host setup. The large forward measurements use a single timed sample. Timing uncertainty is unknown. The training methods, device libraries, allocation counters and kernels differ. The measurements do not identify a device-only speed advantage.

The first A100 Dense measurement at the largest successful size exceeded its time limit. A longer run supplied the forward value. This row uses SXM4. The other A100 scaling rows use PCIe.

The largest A100 run uses a process allocation limit below 65 GB. The KBC-Net forward pass completed. The training step hit the limit. The EGNN step completed.

### Matched FP32 comparisons

Speedup divides baseline time by KBC-Net time. Memory savings use the baseline peak as the denominator. A dash indicates missing paired measurements.

| Device | Baseline | N | Speedup | Memory savings (%) |
| --- | --- | --- | --- | --- |
| M4 | Dense | 2,048 | 125.5207 | 86.8388 |
| M4 | Dense | 4,096 | — | — |
| M4 | Dense | 8,192 | — | — |
| M4 | Dense | 16,384 | — | — |
| M4 | Dense | 32,768 | — | — |
| M4 | Pairmixer | 2,048 | 15.3753 | 82.3120 |
| M4 | Pairmixer | 4,096 | — | — |
| M4 | Pairmixer | 8,192 | — | — |
| M4 | Pairmixer | 16,384 | — | — |
| M4 | Pairmixer | 32,768 | — | — |
| L4 | Dense | 2,048 | 13.4257 | 93.8903 |
| L4 | Dense | 4,096 | — | — |
| L4 | Dense | 8,192 | — | — |
| L4 | Dense | 16,384 | — | — |
| L4 | Dense | 32,768 | — | — |
| L4 | Pairmixer | 2,048 | 5.8206 | 94.9648 |
| L4 | Pairmixer | 4,096 | — | — |
| L4 | Pairmixer | 8,192 | — | — |
| L4 | Pairmixer | 16,384 | — | — |
| L4 | Pairmixer | 32,768 | — | — |
| A100 | Dense | 2,048 | 6.2151 | 93.8903 |
| A100 | Dense | 4,096 | 24.5789 | 98.0449 |
| A100 | Dense | 8,192 | — | — |
| A100 | Dense | 16,384 | — | — |
| A100 | Dense | 32,768 | — | — |
| A100 | Pairmixer | 2,048 | 2.8932 | 94.9648 |
| A100 | Pairmixer | 4,096 | — | — |
| A100 | Pairmixer | 8,192 | — | — |
| A100 | Pairmixer | 16,384 | — | — |
| A100 | Pairmixer | 32,768 | — | — |

The paired A100 repeat uses both implementations on the same allocation. The independent timings remain in the full scaling table.

| Baseline | Device | N | Baseline (ms) | KBC-Net (ms) | Baseline (GB) | KBC-Net (GB) |
| --- | --- | --- | --- | --- | --- | --- |
| Dense | NVIDIA A100 80GB PCIe | 4096 | 60,476.809 | 2,460.521 | 57.1929 | 1.1182 |

![Device scaling](figures/fig1_cross_hardware_scaling_light.png)

### Measured rows

The file `scaling.json` includes the locked Metal reference and the current measurements. Each JSON row identifies its source file. The step column includes the optimizer update.

| Device / method / precision | N | Prep (ms) | Forward (ms) | Peak (GB) | Step (ms) | Status | Stage |
| --- | --- | --- | --- | --- | --- | --- | --- |
| M4/Dense/FP32 | 256 | 0.046 | 236.181 | 0.164 | 804.220 | complete | step |
| M4/Dense/FP32 | 512 | 0.059 | 1,272.534 | 0.529 | — | preflight limit | step |
| M4/Dense/FP32 | 1,024 | 0.307 | 8,400.578 | 2.005 | — | preflight limit | step |
| M4/Dense/FP32 | 2,048 | 0.567 | 97,587.308 | 7.807 | — | preflight limit | step |
| M4/Dense/FP32 | 4,096 | — | — | — | — | preflight limit | forward |
| M4/Dense/FP32 | 8,192 | — | — | — | — | preflight limit | forward |
| M4/Dense/FP32 | 16,384 | — | — | — | — | preflight limit | forward |
| M4/Dense/FP32 | 32,768 | — | — | — | — | preflight limit | forward |
| M4/Dense/FP16 mixed | 256 | 0.049 | 169.046 | 0.082 | 561.553 | complete | step |
| M4/Dense/FP16 mixed | 512 | 0.065 | 875.554 | 0.265 | — | preflight limit | step |
| M4/Dense/FP16 mixed | 1,024 | 0.146 | 5,557.911 | 1.005 | — | preflight limit | step |
| M4/Dense/FP16 mixed | 2,048 | 0.557 | 37,818.656 | 3.912 | — | preflight limit | step |
| M4/Dense/FP16 mixed | 4,096 | — | — | — | — | preflight limit | forward |
| M4/Dense/FP16 mixed | 8,192 | — | — | — | — | preflight limit | forward |
| M4/Dense/FP16 mixed | 16,384 | — | — | — | — | preflight limit | forward |
| M4/Dense/FP16 mixed | 32,768 | — | — | — | — | preflight limit | forward |
| M4/Pairmixer/FP32 | 256 | 0.051 | 143.985 | 0.117 | 390.728 | complete | step |
| M4/Pairmixer/FP32 | 512 | 0.067 | 568.510 | 0.435 | 1,729.823 | complete | step |
| M4/Pairmixer/FP32 | 1,024 | 0.202 | 2,384.766 | 1.476 | — | preflight limit | step |
| M4/Pairmixer/FP32 | 2,048 | 0.661 | 11,953.680 | 5.809 | — | preflight limit | step |
| M4/Pairmixer/FP32 | 4,096 | — | — | — | — | preflight limit | forward |
| M4/Pairmixer/FP32 | 8,192 | — | — | — | — | preflight limit | forward |
| M4/Pairmixer/FP32 | 16,384 | — | — | — | — | preflight limit | forward |
| M4/Pairmixer/FP32 | 32,768 | — | — | — | — | preflight limit | forward |
| M4/Pairmixer/FP16 mixed | 256 | 0.044 | 112.851 | 0.058 | 344.399 | complete | step |
| M4/Pairmixer/FP16 mixed | 512 | 0.067 | 408.193 | 0.218 | 1,323.455 | complete | step |
| M4/Pairmixer/FP16 mixed | 1,024 | 0.224 | 1,832.917 | 0.845 | — | preflight limit | step |
| M4/Pairmixer/FP16 mixed | 2,048 | 0.674 | 8,939.807 | 2.913 | — | preflight limit | step |
| M4/Pairmixer/FP16 mixed | 4,096 | — | — | — | — | preflight limit | forward |
| M4/Pairmixer/FP16 mixed | 8,192 | — | — | — | — | preflight limit | forward |
| M4/Pairmixer/FP16 mixed | 16,384 | — | — | — | — | preflight limit | forward |
| M4/Pairmixer/FP16 mixed | 32,768 | — | — | — | — | preflight limit | forward |
| M4/EGNN/FP32 | 256 | 1.382 | 7.269 | 0.090 | 18.907 | complete | step |
| M4/EGNN/FP32 | 512 | 1.717 | 11.006 | 0.174 | 27.745 | complete | step |
| M4/EGNN/FP32 | 1,024 | 2.494 | 16.101 | 0.343 | 54.481 | complete | step |
| M4/EGNN/FP32 | 2,048 | 5.324 | 30.023 | 0.680 | 108.962 | complete | step |
| M4/EGNN/FP32 | 4,096 | 13.726 | 61.171 | 1.084 | 223.976 | complete | step |
| M4/EGNN/FP32 | 8,192 | 50.296 | 114.167 | 1.480 | 459.418 | complete | step |
| M4/EGNN/FP32 | 16,384 | 219.615 | 230.720 | 2.205 | — | preflight limit | step |
| M4/EGNN/FP32 | 32,768 | 983.363 | 452.256 | 3.186 | — | preflight limit | step |
| M4/EGNN/FP16 mixed | 256 | 1.382 | 5.676 | 0.068 | 16.801 | complete | step |
| M4/EGNN/FP16 mixed | 512 | 1.201 | 8.809 | 0.160 | 28.956 | complete | step |
| M4/EGNN/FP16 mixed | 1,024 | 2.666 | 18.622 | 0.314 | 54.691 | complete | step |
| M4/EGNN/FP16 mixed | 2,048 | 3.703 | 29.129 | 0.623 | 108.725 | complete | step |
| M4/EGNN/FP16 mixed | 4,096 | 13.793 | 56.645 | 1.087 | 216.715 | complete | step |
| M4/EGNN/FP16 mixed | 8,192 | 50.657 | 112.341 | 1.486 | 434.821 | complete | step |
| M4/EGNN/FP16 mixed | 16,384 | 229.350 | 227.232 | 2.222 | — | preflight limit | step |
| M4/EGNN/FP16 mixed | 32,768 | 999.001 | 453.668 | 3.210 | — | preflight limit | step |
| M4/KBC-Net/FP32 | 256 | 16.574 | 236.686 | 0.131 | 262.043 | complete | step |
| M4/KBC-Net/FP32 | 512 | 29.468 | 314.507 | 0.260 | 503.167 | complete | step |
| M4/KBC-Net/FP32 | 1,024 | 55.166 | 479.566 | 0.515 | 1,003.349 | complete | step |
| M4/KBC-Net/FP32 | 2,048 | 110.251 | 777.460 | 1.027 | — | preflight limit | step |
| M4/KBC-Net/FP32 | 4,096 | 218.042 | 1,467.116 | 1.271 | — | preflight limit | step |
| M4/KBC-Net/FP32 | 8,192 | 431.025 | 2,956.421 | 1.761 | — | preflight limit | step |
| M4/KBC-Net/FP32 | 16,384 | 857.817 | 6,041.175 | 3.517 | — | preflight limit | step |
| M4/KBC-Net/FP32 | 32,768 | 1,732.320 | 12,732.534 | 6.626 | — | preflight limit | step |
| L4/Dense/FP32 | 256 | 0.989 | 85.180 | 0.236 | 441.277 | complete | — |
| L4/Dense/FP32 | 512 | 1.154 | 523.524 | 0.906 | 2,415.130 | complete | — |
| L4/Dense/FP32 | 1,024 | 1.239 | 3,301.863 | 3.586 | 16,574.436 | complete | — |
| L4/Dense/FP32 | 2,048 | 1.602 | 23,629.178 | 14.308 | — | OOM | step |
| L4/Dense/FP32 | 4,096 | 2.556 | — | — | — | OOM | forward |
| L4/Dense/FP32 | 8,192 | 5.067 | — | — | — | OOM | forward |
| L4/Dense/FP32 | 16,384 | 11.882 | — | — | — | OOM | forward |
| L4/Dense/FP32 | 32,768 | 43.564 | — | — | — | OOM | forward |
| L4/Dense/BF16 mixed | 256 | 0.786 | 42.258 | 0.193 | 274.246 | complete | — |
| L4/Dense/BF16 mixed | 512 | 0.903 | 258.243 | 0.706 | 1,236.956 | complete | — |
| L4/Dense/BF16 mixed | 1,024 | 2.764 | 1,632.049 | 2.757 | 8,734.947 | complete | — |
| L4/Dense/BF16 mixed | 2,048 | 2.724 | 8,575.830 | 10.963 | — | OOM | step |
| L4/Dense/BF16 mixed | 4,096 | 4.494 | — | — | — | OOM | forward |
| L4/Dense/BF16 mixed | 8,192 | 8.687 | — | — | — | OOM | forward |
| L4/Dense/BF16 mixed | 16,384 | 20.878 | — | — | — | OOM | forward |
| L4/Dense/BF16 mixed | 32,768 | 43.568 | — | — | — | OOM | forward |
| L4/Pairmixer/FP32 | 256 | 1.048 | 92.999 | 0.288 | 356.290 | complete | — |
| L4/Pairmixer/FP32 | 512 | 1.227 | 442.322 | 1.096 | 1,607.081 | complete | — |
| L4/Pairmixer/FP32 | 1,024 | 1.336 | 2,359.567 | 4.350 | 9,889.895 | complete | — |
| L4/Pairmixer/FP32 | 2,048 | 1.637 | 10,244.144 | 17.361 | — | OOM | step |
| L4/Pairmixer/FP32 | 4,096 | 2.622 | — | — | — | OOM | forward |
| L4/Pairmixer/FP32 | 8,192 | 5.170 | — | — | — | OOM | forward |
| L4/Pairmixer/FP32 | 16,384 | 13.394 | — | — | — | OOM | forward |
| L4/Pairmixer/FP32 | 32,768 | 42.801 | — | — | — | OOM | forward |
| L4/Pairmixer/BF16 mixed | 256 | 0.807 | 65.750 | 0.234 | 239.117 | complete | — |
| L4/Pairmixer/BF16 mixed | 512 | 0.840 | 337.039 | 0.856 | 1,138.700 | complete | — |
| L4/Pairmixer/BF16 mixed | 1,024 | 2.484 | 1,840.162 | 3.345 | 7,680.477 | complete | — |
| L4/Pairmixer/BF16 mixed | 2,048 | 2.811 | 7,442.987 | 13.303 | — | OOM | step |
| L4/Pairmixer/BF16 mixed | 4,096 | 4.490 | — | — | — | OOM | forward |
| L4/Pairmixer/BF16 mixed | 8,192 | 8.691 | — | — | — | OOM | forward |
| L4/Pairmixer/BF16 mixed | 16,384 | 20.829 | — | — | — | OOM | forward |
| L4/Pairmixer/BF16 mixed | 32,768 | 42.572 | — | — | — | OOM | forward |
| L4/EGNN/FP32 | 256 | 3.167 | 36.080 | 0.026 | 63.009 | complete | — |
| L4/EGNN/FP32 | 512 | 3.345 | 35.763 | 0.039 | 63.070 | complete | — |
| L4/EGNN/FP32 | 1,024 | 4.038 | 36.598 | 0.065 | 75.260 | complete | — |
| L4/EGNN/FP32 | 2,048 | 4.603 | 40.269 | 0.118 | 103.464 | complete | — |
| L4/EGNN/FP32 | 4,096 | 7.178 | 61.059 | 0.222 | 197.352 | complete | — |
| L4/EGNN/FP32 | 8,192 | 17.465 | 103.731 | 0.429 | 365.663 | complete | — |
| L4/EGNN/FP32 | 16,384 | 75.309 | 188.799 | 0.845 | 731.581 | complete | — |
| L4/EGNN/FP32 | 32,768 | 375.317 | 382.763 | 1.675 | 1,464.971 | complete | — |
| L4/EGNN/BF16 mixed | 256 | 2.652 | 38.819 | 0.034 | 69.842 | complete | — |
| L4/EGNN/BF16 mixed | 512 | 2.606 | 38.059 | 0.045 | 65.080 | complete | — |
| L4/EGNN/BF16 mixed | 1,024 | 3.027 | 38.215 | 0.068 | 72.196 | complete | — |
| L4/EGNN/BF16 mixed | 2,048 | 3.772 | 38.150 | 0.114 | 91.275 | complete | — |
| L4/EGNN/BF16 mixed | 4,096 | 6.119 | 46.268 | 0.205 | 148.127 | complete | — |
| L4/EGNN/BF16 mixed | 8,192 | 18.219 | 74.737 | 0.390 | 283.272 | complete | — |
| L4/EGNN/BF16 mixed | 16,384 | 89.839 | 124.304 | 0.755 | 557.172 | complete | — |
| L4/EGNN/BF16 mixed | 32,768 | 395.274 | 249.483 | 1.484 | 1,108.013 | complete | — |
| L4/KBC-Net/FP32 | 256 | 5.711 | 669.452 | 0.122 | 809.919 | complete | — |
| L4/KBC-Net/FP32 | 512 | 6.749 | 855.093 | 0.227 | 1,457.731 | complete | — |
| L4/KBC-Net/FP32 | 1,024 | 9.801 | 1,146.438 | 0.443 | 3,185.956 | complete | — |
| L4/KBC-Net/FP32 | 2,048 | 15.704 | 1,759.995 | 0.874 | — | OOM | step |
| L4/KBC-Net/FP32 | 4,096 | 28.105 | 3,280.308 | 1.118 | — | OOM | step |
| L4/KBC-Net/FP32 | 8,192 | 56.166 | 6,486.927 | 1.663 | — | OOM | step |
| L4/KBC-Net/FP32 | 16,384 | 112.640 | 12,753.770 | 3.315 | — | OOM | step |
| L4/KBC-Net/FP32 | 32,768 | 223.441 | 25,619.841 | 6.618 | — | OOM | step |
| A100/Dense/FP32 | 256 | 0.768 | 49.241 | 0.236 | 226.659 | complete | — |
| A100/Dense/FP32 | 512 | 0.919 | 236.236 | 0.906 | 943.888 | complete | — |
| A100/Dense/FP32 | 1,024 | 1.068 | 1,304.313 | 3.586 | 5,403.641 | complete | — |
| A100/Dense/FP32 | 2,048 | 1.291 | 8,442.368 | 14.308 | 35,772.494 | complete | — |
| A100/Dense/FP32 | 4,096 | 1.169 | 57,093.011 | 57.193 | — | OOM | step |
| A100/Dense/FP32 | 8,192 | 1.943 | — | — | — | OOM | forward |
| A100/Dense/FP32 | 16,384 | 3.431 | — | — | — | OOM | forward |
| A100/Dense/FP32 | 32,768 | 8.314 | — | — | — | OOM | forward |
| A100/Dense/BF16 mixed | 256 | 0.609 | 35.387 | 0.193 | 195.478 | complete | — |
| A100/Dense/BF16 mixed | 512 | 1.370 | 96.243 | 0.706 | 476.766 | complete | — |
| A100/Dense/BF16 mixed | 1,024 | 1.890 | 520.365 | 2.757 | 2,549.641 | complete | — |
| A100/Dense/BF16 mixed | 2,048 | 2.556 | 3,016.782 | 10.963 | 15,026.688 | complete | — |
| A100/Dense/BF16 mixed | 4,096 | 3.722 | 21,386.983 | 43.773 | — | OOM | step |
| A100/Dense/BF16 mixed | 8,192 | 6.410 | — | — | — | OOM | forward |
| A100/Dense/BF16 mixed | 16,384 | 11.995 | — | — | — | OOM | forward |
| A100/Dense/BF16 mixed | 32,768 | 8.194 | — | — | — | OOM | forward |
| A100/Pairmixer/FP32 | 256 | 0.860 | 45.852 | 0.288 | 169.099 | complete | — |
| A100/Pairmixer/FP32 | 512 | 1.059 | 197.780 | 1.096 | 677.793 | complete | — |
| A100/Pairmixer/FP32 | 1,024 | 1.033 | 878.538 | 4.350 | 3,131.618 | complete | — |
| A100/Pairmixer/FP32 | 2,048 | 1.050 | 3,930.018 | 17.361 | 14,213.691 | complete | — |
| A100/Pairmixer/FP32 | 4,096 | 1.241 | — | — | — | OOM | forward |
| A100/Pairmixer/FP32 | 8,192 | 2.040 | — | — | — | OOM | forward |
| A100/Pairmixer/FP32 | 16,384 | 3.254 | — | — | — | OOM | forward |
| A100/Pairmixer/FP32 | 32,768 | 8.218 | — | — | — | OOM | forward |
| A100/Pairmixer/BF16 mixed | 256 | 0.808 | 29.441 | 0.234 | 115.444 | complete | — |
| A100/Pairmixer/BF16 mixed | 512 | 1.434 | 120.235 | 0.856 | 422.981 | complete | — |
| A100/Pairmixer/BF16 mixed | 1,024 | 2.382 | 522.961 | 3.345 | 1,991.501 | complete | — |
| A100/Pairmixer/BF16 mixed | 2,048 | 2.570 | 2,119.901 | 13.311 | 8,077.209 | complete | — |
| A100/Pairmixer/BF16 mixed | 4,096 | 3.697 | 8,865.539 | 53.168 | — | OOM | step |
| A100/Pairmixer/BF16 mixed | 8,192 | 6.245 | — | — | — | OOM | forward |
| A100/Pairmixer/BF16 mixed | 16,384 | 11.833 | — | — | — | OOM | forward |
| A100/Pairmixer/BF16 mixed | 32,768 | 9.138 | — | — | — | OOM | forward |
| A100/EGNN/FP32 | 256 | 2.881 | 32.085 | 0.026 | 67.190 | complete | — |
| A100/EGNN/FP32 | 512 | 2.714 | 36.659 | 0.039 | 61.910 | complete | — |
| A100/EGNN/FP32 | 1,024 | 2.991 | 31.250 | 0.065 | 67.300 | complete | — |
| A100/EGNN/FP32 | 2,048 | 3.956 | 32.890 | 0.118 | 96.197 | complete | — |
| A100/EGNN/FP32 | 4,096 | 5.667 | 39.219 | 0.222 | 153.312 | complete | — |
| A100/EGNN/FP32 | 8,192 | 9.889 | 53.174 | 0.429 | 273.430 | complete | — |
| A100/EGNN/FP32 | 16,384 | 32.155 | 79.590 | 0.845 | 509.873 | complete | — |
| A100/EGNN/FP32 | 32,768 | 105.627 | 145.979 | 1.675 | 1,005.236 | complete | — |
| A100/EGNN/FP32 | 65,536 | 370.378 | 277.592 | 3.338 | 2,070.055 | complete | — |
| A100/EGNN/BF16 mixed | 256 | 2.094 | 34.920 | 0.034 | 65.517 | complete | — |
| A100/EGNN/BF16 mixed | 512 | 2.337 | 34.584 | 0.045 | 65.065 | complete | — |
| A100/EGNN/BF16 mixed | 1,024 | 2.185 | 33.019 | 0.068 | 70.483 | complete | — |
| A100/EGNN/BF16 mixed | 2,048 | 4.052 | 32.729 | 0.114 | 105.909 | complete | — |
| A100/EGNN/BF16 mixed | 4,096 | 6.370 | 32.833 | 0.205 | 173.356 | complete | — |
| A100/EGNN/BF16 mixed | 8,192 | 13.326 | 39.529 | 0.390 | 304.385 | complete | — |
| A100/EGNN/BF16 mixed | 16,384 | 40.837 | 51.593 | 0.755 | 572.265 | complete | — |
| A100/EGNN/BF16 mixed | 32,768 | 125.099 | 86.642 | 1.484 | 1,135.402 | complete | — |
| A100/EGNN/BF16 mixed | 65,536 | 413.549 | 156.918 | 2.944 | 2,337.444 | complete | — |
| A100/KBC-Net/FP32 | 256 | 5.143 | 593.709 | 0.122 | 829.317 | complete | — |
| A100/KBC-Net/FP32 | 512 | 5.623 | 670.610 | 0.227 | 1,572.943 | complete | — |
| A100/KBC-Net/FP32 | 1,024 | 7.449 | 967.848 | 0.443 | 3,192.388 | complete | — |
| A100/KBC-Net/FP32 | 2,048 | 10.545 | 1,358.359 | 0.874 | 6,802.434 | complete | — |
| A100/KBC-Net/FP32 | 4,096 | 16.589 | 2,289.922 | 1.118 | — | OOM | step |
| A100/KBC-Net/FP32 | 8,192 | 29.472 | 4,722.125 | 1.663 | — | OOM | step |
| A100/KBC-Net/FP32 | 16,384 | 54.362 | 9,344.309 | 3.315 | — | OOM | step |
| A100/KBC-Net/FP32 | 32,768 | 104.181 | 18,865.624 | 6.618 | — | OOM | step |
| A100/KBC-Net/FP32 | 65,536 | 204.388 | 36,855.959 | 13.224 | — | limit | step |

## Cloud ledger

| Application | Task | Device | Runtime (s) | Cost (USD) | Containers after exit |
| --- | --- | --- | --- | --- | --- |
| ap-4GrgR9rzTVq75QADDLPSQS | validation | L4 | 25.128402465 | 0.00884040 | 0 |
| ap-LMY2ksHVrFKuUSG3Vxmw46 | validation | L4 | 28.292158631 | 0.00698915 | 0 |
| ap-BlGcWsaa7RQK6qht8ui993 | smoke | L4 | 61.408741463 | 0.01602709 | 0 |
| ap-fICmprcKe06okS49tKPrkR | smoke | L4 | 27.639063472 | 0.01033990 | 0 |
| ap-xtNXEOOKZ6ZvrrzeXV9Ep9 | AD | L4 | unavailable | 0.17888475 | 0 |
| ap-MQjmOHfYi5UGEzRxagAvxi | AD | L4 | 11517.039695181 | 2.97886506 | 0 |
| ap-ubo4CdLhoerdpkj99tD12c | public | L4 | 2721.230597411 | 0.70520692 | 0 |
| ap-L435E8iaH0Ei3SKmjvnQqp | scaleL4 | L4 | 628.328930518 | 0.16285507 | 0 |
| ap-Qa2qq76sA8iln0ZfBwVCnu | scale80 | A100-80GB | 889.984704680 | 0.71816605 | 0 |
| ap-7ukHGed49DSoqMsla6gR0M | scale80 | A100-80GB | 244.674353423 | 0.19684089 | 0 |
| ap-FRrGhS20a8yr0qlKT1of7W | audit | L4 | 31.085521795 | 0.00930709 | 0 |
| ap-lJBi6kE3C3O8k70gwGiAHM | pair80 | A100-80GB | 276.927975895 | 0.22084613 | 0 |

The public data job cost USD 0.70520692. Its limit is USD 5.

The provider report gives a total of USD 5.21316850. The limit is USD 12. The final container count is 0.

Runtime measures the function body. The interrupted application lost the local heartbeat. No exact function duration returned for that attempt. The ledger includes its provider charges.

The first CUDA invariant run failed. A diagnostic EGNN backward pass also failed during device recomputation. The timed EGNN implementation uses direct propagation. The cloud worker runs each method in a separate process.

## Reproduction

The reference check covers 8 locked files and 93 protected files. The split digests are in `results/protocol.json`, `results/design.json` and `results/public.json`.

Use the saved validation arrays. A new export can change the reference gradients. The local report commands read existing measurements.

```bash
source env.sh
"$PY" scripts/verify.py
"$PY" scripts/aggregate.py
.venv/bin/python scripts/check_public.py
"$PY" scripts/figures.py
"$PY" scripts/audit.py
"$PY" scripts/make_neurips_report.py
```

The following commands use the saved splits. The RCSB query is in `data/raw/pdb/query.json`. The two public manifests determine split membership. The cloud commands incur charges. Use an isolated copy for new measurements. Existing results prevent duplicate timed runs.

```bash
source env.sh
bash scripts/apple.sh
bash scripts/apple_scale.sh
bash scripts/extend.sh
.venv/bin/python scripts/cloud.py AD 13800
bash scripts/queue.sh
.venv/bin/python scripts/cloud.py pair80 1320
.venv/bin/python scripts/cloud.py audit 240
.venv/bin/python scripts/ledger.py
```
