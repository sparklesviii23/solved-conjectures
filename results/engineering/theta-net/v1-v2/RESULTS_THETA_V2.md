# Θ-Net v2 · Measured results

## Frozen verification failure

The frozen command `./verify_release.py --replay` fails at line 317 of
`scripts/negatives.py`. All 188 altered records were rejected. The 188 labels
contain 187 distinct strings. Lines 179 and 304 both use `Wrong graph order`.
The first changes `n` to 16,000. The second changes `rank.graph.order` to 16,384.
The required equality of label counts is false. See `results/frozen_verifier.json`.

The frozen sources and the 34 execution records are unchanged. The separate
post-run command `./verify_evidence.py --replay` checks the evidence inventory.
It records the failure, compares the full rejection sequence with the declared
cases, and runs the remaining replay and publication checks. The command does
not certify a successful frozen release. The evidence inventory includes this
additional reporting program. The pre-run inventory excludes it.

(c) 2026 Vlad-Andrei Pomirleanu

Version 2.0.0 · Apple M4 Pro · FP32

## Main measurements

The implementation contains 758,128 trainable parameters and registered numeric controls in total. The qualification used 1,428 successful tests and 168 directional comparisons. The largest output and gradient errors were 4.6211e-06 and 2.9857e-06.

The mean A RMSD was 4.21244 with rank 1 of 12. The mean A agreement was 0.49156. The D relative distance error was 0.23037.

R1 had 0 grouped hits from 634 calls. The conditional expectation was 1.46. 0 hits belonged to imposed dipoles. 0 hits belonged to coaxial welds.

R1-Scratch had 67 grouped hits from 13,667 calls. The conditional expectation was 33.43. 4 hits belonged to imposed dipoles. 18 hits belonged to coaxial welds.

The proper R1 RMSD was 15.075 Å. Agreement was 0.56546. The reflection fractions were 27.45% for R1 and 31.88% for R1-Scratch. The R2 proper RMSD and bond MAE were 1.15403 Å and 0.01178 Å.

At order 32,768 the graph took 11.00 ms to prepare, 134.17 ms to evaluate and 544.31 ms per optimizer update. Peak active memory during the update was 1.286 GB. The 131,072-site update used 4.162 GB. The 262,144-site evaluation used 3.874 GB.

The four-sheet pipeline took 1,151.78 ms at order 32,768. The selected boundary distance was 5.900 Å. The number of nonbonded clashes per site was 0.0002136.

| Check set | Pass | Fail |
|:---|---:|---:|
| Qualification | 31 | 0 |
| Primary | 40 | 8 |
| Design | 8 | 0 |
| Diagnostics | 4 | 0 |
| Integrity | 8 | 2 |

## Scope of the result

The following required checks failed. The complete specification is therefore unproved.

| Quantity | Observed | Required |
|:---|---:|---:|
| R1 grouped hits | 0 | > 0 |
| R1 grouped hits over expectation | 0 | > 1.456743754 |
| R1 entry hits | 0 | > 0 |
| R1 entry hits over expectation | 0 | > 5.200352001 |
| R1 grouped hits on imposed dipoles | 0 | > 0 |
| R1 grouped hits on coaxial welds | 0 | > 0 |
| R1 reflection fraction | 0.2745098039 | ≤ 0.2 |
| R1-Scratch reflection fraction | 0.3188405797 | < 0.3 |
| Largest interrupted development sample in bytes | 10,714,600,512 | ≤ 10,500,000,000 |
| Distinct rejection labels in the frozen verifier | 187 | = 188 |

The 10.5 GB limit covers development as well as the timed schedule. Four development processes exceeded that limit and stopped. The highest sample was 10,714,600,512 bytes. The two memory checks use separate records.

The pre-run boundary protected target coordinates. A manual inspection of the Scratch assignment file exposed several held-out identifiers and symbol strings before enrollment. Those strings had no role in the fit or in selection of numerical controls. The metadata check used no coordinates. This rules out a claim of complete input blindness.

A finite bit comparison is evidence for its listed states and shapes. It does not bound all possible floating-point inputs. The planted matrix and corridor examples test specified families. An arbitrary unobserved matrix, a dense set of contacts or a spatial cell with unbounded occupancy requires a different bound.

The grouped intervals depend on the observed distinct sequences. A true contact recovered in several conformations can change several entry counts. Such counts must not be interpreted as independent evidence.

## Protocol and sample units

The host was an Apple M4 Pro with MLX 0.32.5. The fits used FP32. Each fit ran in a separate process under an exclusive file lock. The clock included synchronized transfers, forward evaluation, the loss, reverse propagation, gradient clipping, the Adam update and the exponential moving average. Preparation and validation had separate clocks. The budget ended at the first complete step at or after the stated limit.

| Task | Train | Validation | Test | Distinct test inputs | Test order | Seconds per seed |
|:---|---:|---:|---:|---:|---:|---:|
| A | 190 | 48 | 72 | 72 | 64–256 | 600 |
| D | 128 | 24 | 32 | 32 | 64–128 | 300 |
| R1 | 127 | 28 | 34 | 9 | 45–52 | 60 |
| R1-Scratch | 34 | 29 | 23 | 21 | 42–267 | 60 |
| R2 | 2000 | 300 | 500 | 500 | 16–24 | 60 |

An observed input defines a group. For the two sequence tasks only the four symbols define this input. All conformations of one input use the same predicted coordinates. The training groups were assigned to five folds within each length stratum. The short stratum ends at 85 sites. Training and validation records were available before enrollment. The archive readers skipped every held-out example before deserialization until enrollment.

A preliminary metadata check parsed the separate Scratch assignment manifest. Its opening text displayed several held-out identifiers and symbol strings. No coordinate record was exposed. No displayed string entered a model or calibration decision. The final reader also gates assignment manifests on the verified inventory. The boundary evidence establishes archive isolation. It does not establish complete blindness to sequence metadata.

The model has 754,176 trainable scalars. The register adds 3,952 numerical controls. Each method has its original evaluation budget. A single historical run has no estimate of dispersion. Only methods with published records for the specified task enter the comparison.

The numerical controls were fixed before the timed runs. Training of the auxiliary states, regressions on training examples and selection of the controls were separate development costs. The release replay reconstructs the six axis, 29 pair and 16 bond response coefficients using nine archived states and the corresponding training observations. It also recovers the 12 spectral terms from D training data. The separate finite-state comparison uses a saved D state from a failed development trial.

| Register entry | Scalars |
|:---|---:|
| bond centers | 25 |
| bond coefficients | 16 |
| completion weights | 8 |
| fixed shapes | 0 |
| interval sizes | 3 |
| kernel | 6 |
| log prior | 9 |
| numeric controls | 135 |
| optimizer controls | 13 |
| partition weights | 0 |
| prevalence | 5 |
| radial coefficients | 29 |
| radius | 3 |
| ribbon controls | 3682 |
| shape coefficients | 6 |
| spectral coefficients | 12 |

The checkpoint rule uses the earliest optimum on validation data. For A the objective is agreement minus 0.034 times RMSD. For each ribbon task it is agreement minus 0.0025 times RMSD minus 0.018 times the reflection fraction. D minimizes the relative distance error. R2 minimizes RMSD plus four times bond MAE.

The A fit allows an orthogonal alignment. The two sequence tasks and R2 require a proper rotation. A reflection is recorded when the unconstrained optimum has negative determinant. Agreement is the mean of four fractions over true distances below 15. The absolute error limits are 0.5, 1, 2 and 4. The geometric units for the ribbon and bond tasks are ångströms. A uses its reference length unit. The D errors are dimensionless Frobenius ratios.

The measured training clock was 3,240.119 s over 15 fits. The 34 processes took 3,578.599 s in total. In the registered schedule the largest sampled sum of resident, active and cached bytes was 6,458,445,144. Memory values in GB use 10⁹ bytes. The limit was 10.5 GB. The guard stops the run above 9.5 GB. The scaling runs limited the cache to 250 MB.

Four earlier development runs exceeded the combined limit. The guard stopped each run. The samples were 10,714,600,512, 10,530,108,458, 10,506,548,473 and 10,545,982,539 bytes. The interruption record in `protocol/limits.json` gives the resident and device terms. No stopped trial entered the schedule. The 5 ms sample interval permits short unobserved peaks.

## Qualification before the lock

| Backend | Base | Σ | Θ v1 | Θ v2 | Total | Target swaps | Subnormal errors |
|:---|---:|---:|---:|---:|---:|---:|---:|
| M4 Pro Metal | 85 | 79 | 61 | 251 | 476 | 18 | 0 |
| MLX CPU | 85 | 79 | 61 | 251 | 476 | 18 | 0 |
| PyTorch CPU | 85 | 79 | 61 | 251 | 476 | 18 | 0 |

The 23 files of the three inherited test suites have the same SHA-256 digests as the original source inventory. The exhaustive test covered both signs of each of the 8,388,607 nonzero FP32 subnormal significands per backend. The preparation checks compare raw output bits after replacement of the target coordinates. Nine additional tests per backend applied the same comparisons to R1 and Scratch intervals of 42, 48 and 54 symbols and to graph, R1 and Scratch inputs of 4,097 sites. These nine tests are in the test totals and separate from the target swap column.

| Backend | Shear words changed | Row bits changed | Shear gradient | Row gradient | Operator | Product exact | Product numerical | Corridor ms |
|:---|---:|---:|---:|---:|---:|---:|---:|---:|
| M4 Pro Metal | 0 | 0 | 7.3797e-07 | 4.4289e-07 | 2040 | 2032 | 2014 | 5.591 |
| MLX CPU | 0 | 0 | 4.4171e-07 | 4.3806e-07 | 2040 | 2032 | 2014 | 5.628 |
| PyTorch CPU | 0 | 0 | 4.4171e-07 | 4.1840e-07 | 2040 | 2032 | 2014 | 5.667 |

The row check used a 4,160-site graph and a 4,097-site four-sheet ribbon with tile sizes 64, 2,048 and 4,096. The table gives the worst error over both checks. The ribbon reference on MLX CPU used a full-width reverse pass with a boundary between the trunk and geometry to limit retained memory. The partial-leaf tests use 4,097 and 4,103 sites at the same three widths. The shear check included a four-layer direct reference, modular overflow and terminal reconstruction. The row derivative error divides the maximum absolute difference by the smaller of the two maximum absolute tensor values. The corridor time is the median after a warmup on a 10,000-symbol word.

The integer interval certificate for Sinkhorn row 6 has lower numerator `1039687308977766474555573604142083113692562414648857648695689708388000000000000000000000000` and upper numerator `1039687308977766474555573605132688407518307746588014610472530123078000000000000000000000000` over denominator `2000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000`. The cap test checks all rows after projection. The full integer endpoints are in the qualification record.

### Planted products and rank

The table gives relative Frobenius errors for order 2,048. Seeds 13, 29 and 79 use fixed pivots and identical active edges. Seeds 103, 107, 109, 113 and 127 use native pivoted Cholesky on features and a fixed budget of 28 slots per row in both methods. Operators are drawn after pivot selection. The ratio is the flat error divided by the two-level error. The last three columns give the largest normalized inner product between scales, the active interpolation error and the restricted product error. Two lower bounds divide a lower flat error by an upper two-level error. Both use an independent integer enclosure of the real target product. The first uses exact products of stored factors. The second uses the computed FP32 product. Each lower bound rounds down to the nearest 0.001. At order 32,768 the first rank bound uses the global and leaf sum. The next two bounds include active residuals in the full triangle product. The integer test counts nonzero determinants of restricted blocks modulo 65,521. The numerical test counts singular values above 0.00001 times the largest restricted value in each channel. Both product bounds deduct up to 16 ranks for global terms. Neither experiment gives a uniform approximation guarantee for unobserved matrix entries.

| Backend | Seed | Flat | Two levels | Ratio | Factor lower | FP32 lower | Correlation | Interpolation | Contraction |
|:---|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| M4 Pro Metal | 13 | 0.98826 | 0.09257 | 10.676 | 10.205 | 10.543 | 6.403e-09 | 9.537e-07 | 8.276e-07 |
| M4 Pro Metal | 29 | 0.98707 | 0.09565 | 10.320 | 9.857 | 10.189 | 2.733e-08 | 5.960e-07 | 8.236e-07 |
| M4 Pro Metal | 79 | 0.98261 | 0.09439 | 10.410 | 9.933 | 10.275 | 2.835e-08 | 4.768e-07 | 8.601e-07 |
| M4 Pro Metal | 103 | 0.16132 | 0.01562 | 10.325 | 10.034 | 10.247 | 2.468e-08 | 4.768e-07 | 9.995e-07 |
| M4 Pro Metal | 107 | 0.16956 | 0.01659 | 10.220 | 9.940 | 10.145 | 3.021e-08 | 4.768e-07 | 1.003e-06 |
| M4 Pro Metal | 109 | 0.15860 | 0.01638 | 9.685 | 9.425 | 9.616 | 3.309e-08 | 4.768e-07 | 1.176e-06 |
| M4 Pro Metal | 113 | 0.15533 | 0.01524 | 10.190 | 9.897 | 10.112 | 1.501e-08 | 4.768e-07 | 9.643e-07 |
| M4 Pro Metal | 127 | 0.15577 | 0.01504 | 10.356 | 10.051 | 10.275 | 5.669e-09 | 4.768e-07 | 1.042e-06 |
| MLX CPU | 13 | 0.98826 | 0.09257 | 10.676 | 10.205 | 10.543 | 6.071e-07 | 4.768e-07 | 8.293e-07 |
| MLX CPU | 29 | 0.98707 | 0.09565 | 10.320 | 9.857 | 10.189 | 2.770e-07 | 7.153e-07 | 8.213e-07 |
| MLX CPU | 79 | 0.98261 | 0.09439 | 10.410 | 9.933 | 10.275 | 4.637e-07 | 4.768e-07 | 8.570e-07 |
| MLX CPU | 103 | 0.16132 | 0.01562 | 10.325 | 10.034 | 10.247 | 5.026e-07 | 4.768e-07 | 1.002e-06 |
| MLX CPU | 107 | 0.16956 | 0.01659 | 10.220 | 9.940 | 10.145 | 2.970e-07 | 5.960e-07 | 1.004e-06 |
| MLX CPU | 109 | 0.15860 | 0.01638 | 9.685 | 9.425 | 9.616 | 1.483e-07 | 4.768e-07 | 1.174e-06 |
| MLX CPU | 113 | 0.15533 | 0.01524 | 10.190 | 9.897 | 10.112 | 2.769e-07 | 5.364e-07 | 9.643e-07 |
| MLX CPU | 127 | 0.15577 | 0.01504 | 10.356 | 10.051 | 10.275 | 2.661e-07 | 4.768e-07 | 1.054e-06 |
| PyTorch CPU | 13 | 0.98826 | 0.09257 | 10.676 | 10.205 | 10.543 | 7.064e-09 | 7.153e-07 | 8.269e-07 |
| PyTorch CPU | 29 | 0.98707 | 0.09565 | 10.320 | 9.857 | 10.189 | 4.730e-08 | 5.960e-07 | 8.219e-07 |
| PyTorch CPU | 79 | 0.98261 | 0.09439 | 10.410 | 9.933 | 10.275 | 2.921e-08 | 4.768e-07 | 8.595e-07 |
| PyTorch CPU | 103 | 0.16132 | 0.01562 | 10.325 | 10.034 | 10.247 | 3.209e-08 | 4.768e-07 | 9.944e-07 |
| PyTorch CPU | 107 | 0.16956 | 0.01659 | 10.220 | 9.940 | 10.145 | 3.052e-08 | 4.768e-07 | 1.006e-06 |
| PyTorch CPU | 109 | 0.15860 | 0.01638 | 9.685 | 9.425 | 9.616 | 2.538e-08 | 7.153e-07 | 1.178e-06 |
| PyTorch CPU | 113 | 0.15533 | 0.01524 | 10.190 | 9.897 | 10.112 | 1.210e-08 | 4.768e-07 | 9.627e-07 |
| PyTorch CPU | 127 | 0.15577 | 0.01504 | 10.356 | 10.051 | 10.275 | 5.359e-09 | 5.364e-07 | 1.054e-06 |

### First triangle of the initialized Graph A model

This test uses the first 32,768-site projection at three initializations. The first compression takes four anchor rows per leaf. The second keeps sixteen rows with no foreign residual per leaf. It includes the active residual inside each leaf. Each numerical cutoff refers to its own compression. The local count omits global and sparse terms. All counts take the minimum over four channels.

| Backend | Seed | Anchor exact | Anchor numerical | Local count | Interior rows | Interior bound |
|:---|---:|---:|---:|---:|---:|---:|
| M4 Pro Metal | 0 | 2032 | 1854 | 2047 | 8192 | 8041 |
| M4 Pro Metal | 1 | 2032 | 1697 | 2035 | 8192 | 7970 |
| M4 Pro Metal | 2 | 2032 | 1732 | 2048 | 8192 | 8111 |
| MLX CPU | 0 | 2032 | 1854 | 2047 | 8192 | 8041 |
| MLX CPU | 1 | 2032 | 1697 | 2035 | 8192 | 7971 |
| MLX CPU | 2 | 2032 | 1732 | 2048 | 8192 | 8111 |
| PyTorch CPU | 0 | 2032 | 1854 | 2047 | 8192 | 8041 |
| PyTorch CPU | 1 | 2032 | 1697 | 2035 | 8192 | 7970 |
| PyTorch CPU | 2 | 2032 | 1732 | 2048 | 8192 | 8111 |

### Sensitivity to model error

These development tests have no independent integer enclosure. Each cell below gives the smallest flat to two-level error ratio for five feature seeds. Leakage multiplies the local feature component at an interface. The noise column scales the dense perturbation. The first comparison uses the same active edge set at both depths. The second gives both representations the same number of stored slots. Strong interface mixing and high noise gave ratios below the required factor of 2.5. The result at zero leakage does not extend to an arbitrary input.

| Leakage | Noise | Common edges | Common width |
|:---|---:|---:|---:|
| 0.0 | 0.002 | 10.201 | 9.685 |
| 0.1 | 0.002 | 2.652 | 2.616 |
| 0.5 | 0.002 | 1.143 | 1.139 |
| 1.0 | 0.002 | 0.922 | 0.931 |
| 0.0 | 0.02 | 2.016 | 1.958 |

Two additional sets of seeds used zero leakage and a noise coefficient of 0.002. Their first runs informed development. The table gives repeated computations on the same seeds. A pass requires a ratio of at least 2.5.

| Record | Control | Cases | Pass | Minimum | Median | Maximum |
|:---|---:|---:|---:|---:|---:|---:|
| extra5 | Common edges | 64 | 64 | 6.182 | 10.079 | 12.806 |
| extra5 | Common width | 64 | 64 | 6.074 | 9.934 | 12.496 |
| spread128b | Common edges | 128 | 128 | 6.043 | 10.107 | 12.050 |
| spread128b | Common width | 128 | 128 | 5.878 | 9.879 | 11.965 |

### Additional development checks of row widths

The Graph A check covers all final leaf sizes from 1 to 63. Orders run from 4,097 through 4,159. The four-sheet check uses 4,097 and 4,160 sites, with one and 64 sites in the last leaf. Every test compares three tile widths with full-width evaluation. The maximum gradient error is over every tensor, order and width in the row.

| Record | Backend | Task | Orders | Comparisons | Changed bits | Gradient error | Combined GB |
|:---|---:|---:|---:|---:|---:|---:|---:|
| tails4metal | M4 Pro Metal | A | 63 | 189 | 0 | 5.82214e-07 | 3.772 |
| tails4mlx | MLX CPU | A | 63 | 189 | 0 | 4.97371e-07 | 1.919 |
| tails4cpu | PyTorch CPU | A | 63 | 189 | 0 | 5.25190e-07 | 2.126 |
| ritile3metal | M4 Pro Metal | R1 | 2 | 6 | 0 | 4.42888e-07 | 4.672 |
| ritile3mlx | MLX CPU | R1 | 2 | 6 | 0 | 4.38060e-07 | 4.394 |
| ritile3cpu | PyTorch CPU | R1 | 2 | 6 | 0 | 4.18396e-07 | 2.187 |

The following Metal runs used the large graph generator and an analytic coordinate target. The reference used a single interval over all rows. Direct differentiation kept the entire graph. Staged differentiation released the trunk before the geometric pullback. Each order used widths 64, 2,048 and 4,096. Order 8,193 also compared the staged calculation at full width with direct differentiation. Changed bits include the loss. The maximum combined memory in GB covers the complete record, including the reference.

| Record | Sites | Reference | Widths | Changed bits | Gradient error | Combined GB |
|:---|---:|---:|---:|---:|---:|---:|
| longtiles11 | 4,097 | Direct | 3 | 0 | 3.69164e-07 | 6.811 |
| longtiles11 | 8,193 | Direct | 4 | 0 | 5.11376e-07 | 6.811 |
| longtiles11 | 12,288 | Staged | 3 | 0 | 5.96963e-07 | 6.811 |
| longtiles12 | 32,768 | Staged | 3 | 0 | 5.83969e-07 | 4.525 |
| longtiles12 | 65,536 | Staged | 3 | 0 | 5.47946e-07 | 4.525 |
| longtiles14 | 98,304 | Staged | 3 | 0 | 3.42751e-07 | 6.181 |
| longtiles15 | 131,072 | Staged | 3 | 0 | 3.03958e-07 | 8.072 |

The separate forward test used all fields of a prediction. It compared each of the same three widths with the stated reference width. A full-width comparison at 262,144 sites lay outside the memory plan.

| Task | Sites | Reference width | Fields | Changed bits |
|:---|---:|---:|---:|---:|
| R1 | 30,000 | 30,000 | 13 | 0 |
| R1 | 32,768 | 32,768 | 13 | 0 |
| A | 262,144 | 16,384 | 7 | 0 |

### Training folds and separate validation

The training controls used five grouped folds with seed zero. A separate fit on all training words evaluated the validation set. Each fit in `cv1200e.json` used 1,200 updates. The paired geometry studies `joint1.json` and `joint2.json` kept the state fixed for each set of interventions. The latter used the interval training states in `win1200a.json`. The short and medium strata meet at 85 sites. Internal windows have 45, 48 or 52 sites. The 5,000 resamples in `winboot1.json` kept the windows of each parent together. See the experimental record for the calibration values and differences. The timed R1 fit used an internally paired interval when available at every third update. R1-Scratch used complete words.

### Interval use in each timed fit

Counts for complete words and intervals refer to updates. Match counts compare the distinct intervals actually used with the observed sequences of complete validation and test inputs. The test comparison takes place after the source lock. These counts do not test partial sequence similarity.

| Seed | Complete | 42 | 48 | 54 | Distinct intervals | Validation matches | Test matches |
|:---|---:|---:|---:|---:|---:|---:|---:|
| 0 | 1135 | 180 | 154 | 200 | 159 | 0 | 0 |
| 1 | 1129 | 163 | 176 | 204 | 165 | 0 | 0 |
| 2 | 1106 | 167 | 154 | 203 | 155 | 0 | 0 |

### Directional parity

The common fitted state used 160 updates, with 32 updates per task. The tests compared 38 parameter tensors. Each backend repeated each case 3 times. The number of inconsistent signatures was 0. Each row reports the maximum of six directions.

The independent reconstruction repeated all 160 updates and compared the full training trace and final averaged state. A single additional pass per backend repeated the 84 combinations of state, input and backend. Across the saved weights, outputs, losses and gradients, 4,334 arrays contained 298,563,744 bytes. The changed byte count was 0.

| State | Case | Output | Parameter gradient |
|:---|---:|---:|---:|
| initial | val64 | 7.80140e-07 | 7.96880e-07 |
| initial | val128 | 7.89859e-07 | 1.49170e-06 |
| initial | val256 | 2.02230e-06 | 2.25209e-06 |
| initial | val600 | 1.74300e-06 | 1.16971e-06 |
| initial | challenge64 | 5.43252e-07 | 8.93923e-07 |
| initial | challenge128 | 7.80950e-07 | 4.08724e-07 |
| initial | challenge256 | 2.09633e-06 | 2.81257e-06 |
| initial | challenge600 | 9.86583e-07 | 7.19745e-07 |
| initial | D | 7.39009e-07 | 2.52466e-06 |
| initial | R1 | 3.20345e-06 | 1.83290e-06 |
| initial | Scratch | 3.41488e-06 | 5.73602e-07 |
| initial | R2 | 8.76359e-07 | 1.40174e-06 |
| initial | ribbon600 | 2.42906e-06 | 1.17092e-06 |
| initial | duplex600 | 4.62115e-06 | 1.78073e-06 |
| fitted | val64 | 1.59182e-06 | 9.81378e-07 |
| fitted | val128 | 1.44083e-06 | 7.16791e-07 |
| fitted | val256 | 1.03176e-06 | 2.06962e-06 |
| fitted | val600 | 1.12553e-06 | 5.27292e-07 |
| fitted | challenge64 | 8.41361e-07 | 8.67617e-07 |
| fitted | challenge128 | 1.09124e-06 | 8.76014e-07 |
| fitted | challenge256 | 3.29893e-06 | 8.92817e-07 |
| fitted | challenge600 | 2.03311e-06 | 1.94324e-06 |
| fitted | D | 1.29891e-06 | 2.98574e-06 |
| fitted | R1 | 4.01633e-06 | 9.69124e-07 |
| fitted | Scratch | 3.91189e-06 | 4.63517e-07 |
| fitted | R2 | 1.06761e-06 | 2.43653e-06 |
| fitted | ribbon600 | 3.46861e-06 | 1.74302e-06 |
| fitted | duplex600 | 4.26421e-06 | 1.12603e-06 |

## Accuracy

### A and D

Values give the mean and sample standard deviation over available seeds. Ranks use the unrounded means. Lower RMSD and lower distance error have better ranks.

| Method | A rank | A RMSD | Agreement | Overlap | D rank | D distance | D squared distance |
|:---|---:|---:|---:|---:|---:|---:|---:|
| Dense | 7 | 4.66460 ± 0.23350 | 0.43857 ± 0.00202 | 2.30670 ± 0.33432 | 10 | 0.39806 ± 0.02595 | 0.57012 ± 0.03717 |
| Pairmixer | 5 | 4.44163 ± 0.12399 | 0.44172 ± 0.00443 | 2.07594 ± 0.29532 | 12 | 0.40734 ± 0.00562 | 0.58455 ± 0.00613 |
| EGNN | 12 | 7.51217 ± 1.41880 | 0.31748 ± 0.05771 | 0.42565 ± 0.03338 | 8 | 0.39208 ± 0.00544 | 0.63741 ± 0.01675 |
| GMT-v1 | 11 | 6.78075 ± 0.74867 | 0.36733 ± 0.05477 | 0.26665 ± 0.13345 | 11 | 0.40136 (1 run) | 0.67076 (1 run) |
| BMH-Net | 10 | 6.39980 ± 0.10852 | 0.37360 ± 0.02402 | 0.42102 ± 0.20387 | 9 | 0.39353 (1 run) | 0.62896 (1 run) |
| KBC-Net | 6 | 4.50965 ± 0.06002 | 0.49507 ± 0.00068 | 0.00006 ± 0.00005 | 5 | 0.24028 ± 0.00034 | 0.38241 ± 0.00059 |
| Ω-Net | 3 | 4.41987 ± 0.03220 | 0.48099 ± 0.00256 | 0.15316 ± 0.00696 | 6 | 0.25549 ± 0.00080 | 0.40901 ± 0.00165 |
| Ω²-Net | 8 | 4.69932 ± 0.02211 | 0.42753 ± 0.00261 | 0.00878 ± 0.00058 | 7 | 0.36617 ± 0.01204 | 0.58138 ± 0.01678 |
| Ξ-Net | 9 | 4.84520 ± 0.13264 | 0.42418 ± 0.00529 | 0.01002 ± 0.00081 | 4 | 0.23365 ± 0.00010 | 0.38895 ± 0.00018 |
| Σ-Net | 4 | 4.42072 ± 0.02503 | 0.48564 ± 0.00412 | 0.00207 ± 0.00008 | 3 | 0.23211 ± 0.00019 | 0.38911 ± 0.00083 |
| Θ-Net v1 | 2 | 4.26610 ± 0.01197 | 0.48322 ± 0.00281 | 0.00509 ± 0.00020 | 2 | 0.23202 ± 0.00018 | 0.38915 ± 0.00035 |
| Θ-Net v2 | 1 | 4.21244 ± 0.00414 | 0.49156 ± 0.00095 | 0.00258 ± 0.00012 | 1 | 0.23037 ± 0.00001 | 0.38757 ± 0.00004 |

Squared distances for points in three dimensions have rank at most five. The tail of the target singular spectrum bounds the relative squared-distance error from below. The bound concerns the squared-distance matrix only.

| Seed | Target rank | Mean lower bound | Smallest margin | Violations |
|:---|---:|---:|---:|---:|
| 0 | 12 | 0.17859111 | 0.17417514 | 0 |
| 1 | 12 | 0.17859111 | 0.17390703 | 0 |
| 2 | 12 | 0.17859111 | 0.17392855 | 0 |

### R1

| Method | Proper RMSD (Å) | Agreement | Distance MAE (Å) | Bond MAE (Å) | Reflections | Overlap |
|:---|---:|---:|---:|---:|---:|---:|
| Dense | 17.79488 ± 0.45087 | 0.20010 ± 0.00624 | 9.24553 ± 0.24887 | 2.31068 ± 0.04792 | 0.75490 ± 0.03396 | 0.00277 ± 0.00043 |
| Pairmixer | 16.72004 ± 0.57079 | 0.20479 ± 0.02372 | 9.15695 ± 0.09354 | 2.35034 ± 0.15114 | 0.35294 ± 0.26142 | 0.00408 ± 0.00047 |
| Ω-Net | 15.67789 ± 0.02437 | 0.35020 ± 0.00229 | 7.86509 ± 0.25906 | 1.31532 ± 0.10426 | 0.51961 ± 0.20658 | 0.00100 ± 0.00058 |
| Σ-Net | 15.43951 ± 0.04919 | 0.47914 ± 0.00124 | 6.68217 ± 0.03128 | 0.52384 ± 0.02549 | 0.15686 ± 0.01698 | 0.00042 ± 0.00018 |
| Θ-Net v1 | 16.02970 ± 0.51376 | 0.46082 ± 0.00582 | 7.03662 ± 0.08410 | 0.47986 ± 0.05239 | 0.45098 ± 0.11135 | 0.00058 ± 0.00031 |
| Θ-Net v2 | 15.07463 ± 0.46716 | 0.56546 ± 0.00422 | 7.83640 ± 0.37731 | 0.44648 ± 0.02207 | 0.27451 ± 0.10329 | 0.00141 ± 0.00030 |

### R1-Scratch

| Method | Proper RMSD (Å) | Agreement | Distance MAE (Å) | Bond MAE (Å) | Reflections | Overlap |
|:---|---:|---:|---:|---:|---:|---:|
| Dense | 22.60675 ± 0.30291 | 0.19904 ± 0.00457 | 13.58173 ± 0.06953 | 2.28831 ± 0.06489 | 0.47826 ± 0.15676 | 0.00230 ± 0.00060 |
| Pairmixer | 22.52335 ± 0.09921 | 0.20595 ± 0.00385 | 13.42243 ± 0.13160 | 2.20782 ± 0.04955 | 0.40580 ± 0.06641 | 0.00222 ± 0.00031 |
| Ω-Net | 21.28696 ± 0.15315 | 0.28463 ± 0.00851 | 12.74003 ± 0.41084 | 1.93371 ± 0.05718 | 0.44928 ± 0.05020 | 0.00305 ± 0.00264 |
| Σ-Net | 21.44685 ± 0.02650 | 0.39663 ± 0.00027 | 10.34957 ± 0.05892 | 0.53421 ± 0.00775 | 0.73913 ± 0.00000 | 0.00050 ± 0.00002 |
| Θ-Net v1 | 19.96818 ± 0.05658 | 0.40389 ± 0.00250 | 10.45638 ± 0.03181 | 0.52189 ± 0.02258 | 0.26087 ± 0.08696 | 0.00044 ± 0.00008 |
| Θ-Net v2 | 20.78965 ± 0.26324 | 0.47382 ± 0.00020 | 12.48785 ± 0.07103 | 0.48273 ± 0.00706 | 0.31884 ± 0.10942 | 0.00127 ± 0.00009 |

### R2

| Method | Proper RMSD (Å) | Agreement | Distance MAE (Å) | Bond MAE (Å) | Reflections | Overlap |
|:---|---:|---:|---:|---:|---:|---:|
| Dense | 1.18399 ± 0.00397 | 0.91596 ± 0.00100 | 0.37964 ± 0.00230 | 0.27846 ± 0.00278 | 0.52267 ± 0.01172 | 0.03917 ± 0.00009 |
| Pairmixer | 1.18314 ± 0.02989 | 0.91698 ± 0.00230 | 0.37657 ± 0.00706 | 0.27641 ± 0.00409 | 0.51733 ± 0.02318 | 0.03881 ± 0.00061 |
| Ω-Net | 1.18332 ± 0.00922 | 0.92168 ± 0.00115 | 0.37119 ± 0.00171 | 0.15445 ± 0.00548 | 0.33733 ± 0.01858 | 0.00010 ± 0.00003 |
| Σ-Net | 1.17827 ± 0.00424 | 0.92896 ± 0.00003 | 0.30569 ± 0.00065 | 0.01460 ± 0.00042 | 0.30667 ± 0.00503 | 0.00006 ± 0.00000 |
| Θ-Net v1 | 1.17932 ± 0.00493 | 0.92891 ± 0.00010 | 0.30580 ± 0.00070 | 0.01462 ± 0.00053 | 0.30800 ± 0.00529 | 0.00006 ± 0.00000 |
| Θ-Net v2 | 1.15403 ± 0.00144 | 0.92915 ± 0.00041 | 0.31188 ± 0.00090 | 0.01178 ± 0.00007 | 0.29733 ± 0.00416 | 0.00000 ± 0.00000 |

### Selected states and clocked updates

The seed table shows the total number of completed updates and the validation checkpoint used for scoring. The median and 95th percentile are calculated from each synchronized update trace.

| Task | Seed | Updates | Selected | Budget used (s) | Mean (ms) | Median (ms) | p95 (ms) | Validation score |
|:---|---:|---:|---:|---:|---:|---:|---:|---:|
| A | 0 | 43042 | 3400 | 600.008 | 13.940 | 13.411 | 20.168 | 0.359405 |
| A | 1 | 46873 | 872 | 600.008 | 12.801 | 12.291 | 17.907 | 0.357315 |
| A | 2 | 46231 | 917 | 600.001 | 12.978 | 12.415 | 18.259 | 0.358703 |
| D | 0 | 37972 | 3775 | 300.007 | 7.901 | 6.591 | 9.938 | 0.230759 |
| D | 1 | 37935 | 3763 | 300.003 | 7.908 | 6.937 | 10.087 | 0.230741 |
| D | 2 | 36636 | 3724 | 300.001 | 8.189 | 7.317 | 10.876 | 0.230755 |
| R1 | 0 | 1669 | 1669 | 60.005 | 35.953 | 33.765 | 44.942 | 0.393084 |
| R1 | 1 | 1672 | 280 | 60.015 | 35.894 | 33.778 | 44.804 | 0.393546 |
| R1 | 2 | 1630 | 1361 | 60.005 | 36.813 | 34.282 | 46.319 | 0.395581 |
| R1-Scratch | 0 | 1359 | 246 | 60.001 | 44.151 | 43.437 | 50.595 | 0.431740 |
| R1-Scratch | 1 | 1386 | 1386 | 60.043 | 43.321 | 43.378 | 50.142 | 0.429579 |
| R1-Scratch | 2 | 1374 | 231 | 60.009 | 43.675 | 44.026 | 49.933 | 0.429899 |
| R2 | 0 | 10349 | 10349 | 60.005 | 5.798 | 5.659 | 6.645 | 1.206922 |
| R2 | 1 | 10593 | 10593 | 60.005 | 5.665 | 5.571 | 6.359 | 1.203486 |
| R2 | 2 | 10559 | 10559 | 60.002 | 5.683 | 5.577 | 6.431 | 1.212575 |

### Paired uncertainty

Each of 5,000 draws resamples the distinct observed inputs with replacement. All seeds, entries and method pairs for a sampled input remain together. Linear empirical quantiles at 2.5% and 97.5% give a percentile interval. A difference is the Θ-Net v2 value minus the comparison value. A smaller error or reflection fraction favors Θ-Net v2 when this difference is negative. These intervals describe input sampling conditional on the fitted states. They do not measure variation over new training runs.

| Task | Groups | Quantity | Θ-Net v2 interval | Difference from Θ-Net v1 |
|:---|---:|---:|---:|---:|
| A | 72 | rmsd | [3.85316, 4.58161] | [-0.10189, -0.00719] |
| A | 72 | agreement | [0.47181, 0.51268] | [0.00452, 0.01232] |
| D | 32 | dist | [0.22615, 0.23453] | [-0.00224, -0.00110] |
| D | 32 | sq | [0.38068, 0.39413] | [-0.00287, -0.00038] |
| R1 | 9 | rmsd | [13.67585, 17.62192] | [-2.51425, 0.73030] |
| R1 | 9 | agreement | [0.51272, 0.61302] | [0.08699, 0.11671] |
| R1 | 9 | reflected | [0.05263, 0.60000] | [-0.59140, 0.30316] |
| R1 | 9 | hits | [0.00000, 0.00000] | [0.00000, 0.00000] |
| R1 | 9 | excess | [-2.67191, -0.39655] | [-2.25259, -0.39229] |
| R1 | 9 | f1 | [0.00000, 0.00000] | [0.00000, 0.00000] |
| R1 | 9 | excess f1 | [-0.00735, -0.00140] | [-0.00240, 0.00052] |
| R1 | 9 | entry hits | [0.00000, 0.00000] | [0.00000, 0.00000] |
| R1 | 9 | entry excess | [-11.28507, -1.01952] | [-9.28337, -0.90896] |
| R1-Scratch | 21 | rmsd | [18.07365, 23.89389] | [0.01639, 1.66227] |
| R1-Scratch | 21 | agreement | [0.43811, 0.50980] | [0.05872, 0.08198] |
| R1-Scratch | 21 | reflected | [0.15278, 0.50794] | [-0.12826, 0.25758] |
| R1-Scratch | 21 | hits | [25.97500, 119.00000] | [14.00000, 64.00000] |
| R1-Scratch | 21 | excess | [-3.96635, 78.80145] | [-9.55819, 37.84367] |
| R1-Scratch | 21 | f1 | [0.00403, 0.01670] | [-0.00868, 0.00260] |
| R1-Scratch | 21 | excess f1 | [-0.00057, 0.01203] | [-0.00985, 0.00136] |
| R1-Scratch | 21 | entry hits | [25.97500, 119.00000] | [14.00000, 64.00000] |
| R1-Scratch | 21 | entry excess | [-4.63512, 78.70827] | [-10.32260, 37.47326] |
| R2 | 500 | rmsd | [1.12015, 1.18708] | [-0.03453, -0.01639] |
| R2 | 500 | bond | [0.01146, 0.01212] | [-0.00305, -0.00263] |
| R2 | 500 | mae | [0.30498, 0.31867] | [0.00467, 0.00752] |

The unqualified hit, excess and F1 rows use grouped inputs. Excess subtracts the expectation at the observed call count. Each hit total pools all three seeds. The measurement record contains all paired differences.

## Long-range contacts

A contact requires index separation of at least 12 and a distance strictly below 8.0 Å. Each grouped truth set is the union over all conformations for that input. The entry analysis uses each conformation separately. One call set is counted for each group and seed in the grouped analysis. All counts pool the three seeds. A dash denotes an undefined ratio.

The control samples the observed number of pairs uniformly without replacement within each input. For Q calls and H true pairs among P possible pairs the expected hit count is QH/P. Expected F1 uses the sum of those expectations and the fixed pooled denominator. The tail probability for each seed follows from the convolution of the input hypergeometric laws. The three probabilities are separate because seeds share the same inputs.

### R1

#### Grouped inputs

| Set | Hits | Calls | True pairs | Expected hits | Precision | Recall | F1 | Expected F1 |
|:---|---:|---:|---:|---:|---:|---:|---:|---:|
| Dense | 0 | 191 | 42 | 0.497 | 0.00000 | 0.00000 | 0.00000 | 0.00427 |
| Pairmixer | 0 | 285 | 42 | 0.705 | 0.00000 | 0.00000 | 0.00000 | 0.00431 |
| Ω-Net | 1 | 570 | 42 | 1.222 | 0.00175 | 0.02381 | 0.00327 | 0.00399 |
| Σ-Net | 0 | 106 | 42 | 0.304 | 0.00000 | 0.00000 | 0.00000 | 0.00411 |
| Θ-Net v1 | 0 | 69 | 42 | 0.205 | 0.00000 | 0.00000 | 0.00000 | 0.00369 |
| Θ-Net v2 | 0 | 634 | 42 | 1.457 | 0.00000 | 0.00000 | 0.00000 | 0.00431 |

#### Individual entries

| Set | Hits | Calls | True pairs | Expected hits | Precision | Recall | F1 | Expected F1 |
|:---|---:|---:|---:|---:|---:|---:|---:|---:|
| Dense | 0 | 919 | 156 | 2.340 | 0.00000 | 0.00000 | 0.00000 | 0.00435 |
| Pairmixer | 0 | 1050 | 156 | 2.934 | 0.00000 | 0.00000 | 0.00000 | 0.00487 |
| Ω-Net | 2 | 2127 | 156 | 4.169 | 0.00094 | 0.01282 | 0.00175 | 0.00365 |
| Σ-Net | 0 | 314 | 156 | 1.090 | 0.00000 | 0.00000 | 0.00000 | 0.00464 |
| Θ-Net v1 | 0 | 205 | 156 | 0.742 | 0.00000 | 0.00000 | 0.00000 | 0.00411 |
| Θ-Net v2 | 0 | 2231 | 156 | 5.200 | 0.00000 | 0.00000 | 0.00000 | 0.00436 |

#### Upper-tail probabilities for grouped hits

| Method | Seed 0 | Seed 1 | Seed 2 |
|:---|---:|---:|---:|
| Dense | 1.000000 | 1.000000 | 1.000000 |
| Pairmixer | 1.000000 | 1.000000 | 1.000000 |
| Ω-Net | 1.000000 | 1.000000 | 0.310629 |
| Σ-Net | 1.000000 | 1.000000 | 1.000000 |
| Θ-Net v1 | 1.000000 | 1.000000 | 1.000000 |
| Θ-Net v2 | 1.000000 | 1.000000 | 1.000000 |

#### Five-stage contact record

Stages 1 to 3 trace support and recruitment. Stage 2 counts eligible pairs after site decoding and the removal of central duplex rungs and welded pairs. For short words each candidate must also have a represented pair slot. Stage 4 intersects the imposed pairs with the final distance calls. Stage 5 includes all calls, including those outside the patches. The four following rows measure support and overlap. The rows are not additive.

| Grouped | Hits | Calls | True pairs | Expected hits | Precision | Recall | F1 | Expected F1 |
|:---|---:|---:|---:|---:|---:|---:|---:|---:|
| 1 · Geometric support | 42 | 17556 | 42 | 38.650 | 0.00239 | 1.00000 | 0.00477 | 0.00439 |
| 2 · Live support | 42 | 17520 | 42 | 38.614 | 0.00240 | 1.00000 | 0.00478 | 0.00440 |
| 3 · Recruited patches | 1 | 640 | 42 | 1.233 | 0.00156 | 0.02381 | 0.00293 | 0.00362 |
| 4 · Imposed and below 8 Å | 0 | 177 | 42 | 0.441 | 0.00000 | 0.00000 | 0.00000 | 0.00402 |
| 5 · All pairs below 8 Å | 0 | 634 | 42 | 1.457 | 0.00000 | 0.00000 | 0.00000 | 0.00431 |
| Imposed on selected sheet | 1 | 561 | 42 | 1.233 | 0.00178 | 0.02381 | 0.00332 | 0.00409 |
| Weld support | 0 | 0 | 42 | 0.000 | — | 0.00000 | 0.00000 | 0.00000 |
| All recruited pairs below 8 Å | 0 | 177 | 42 | 0.441 | 0.00000 | 0.00000 | 0.00000 | 0.00402 |
| Welds below 8 Å | 0 | 0 | 42 | 0.000 | — | 0.00000 | 0.00000 | 0.00000 |

| Entry | Hits | Calls | True pairs | Expected hits | Precision | Recall | F1 | Expected F1 |
|:---|---:|---:|---:|---:|---:|---:|---:|---:|
| 1 · Geometric support | 156 | 69057 | 156 | 145.829 | 0.00226 | 1.00000 | 0.00451 | 0.00421 |
| 2 · Live support | 156 | 68940 | 156 | 145.768 | 0.00226 | 1.00000 | 0.00452 | 0.00422 |
| 3 · Recruited patches | 2 | 2485 | 156 | 4.744 | 0.00080 | 0.01282 | 0.00151 | 0.00359 |
| 4 · Imposed and below 8 Å | 0 | 641 | 156 | 1.836 | 0.00000 | 0.00000 | 0.00000 | 0.00461 |
| 5 · All pairs below 8 Å | 0 | 2231 | 156 | 5.200 | 0.00000 | 0.00000 | 0.00000 | 0.00436 |
| Imposed on selected sheet | 2 | 1990 | 156 | 4.744 | 0.00101 | 0.01282 | 0.00186 | 0.00442 |
| Weld support | 0 | 0 | 156 | 0.000 | — | 0.00000 | 0.00000 | 0.00000 |
| All recruited pairs below 8 Å | 0 | 641 | 156 | 1.836 | 0.00000 | 0.00000 | 0.00000 | 0.00461 |
| Welds below 8 Å | 0 | 0 | 156 | 0.000 | — | 0.00000 | 0.00000 | 0.00000 |

#### Fixed-state comparisons

Each comparison uses the same fitted parameters and seed. The four sheet counts are in order from zero to three. A change to the flat representation has no effect on a dense quotient.

| Variant | RMSD (Å) | Agreement | Reflections | Group hits | Group calls | Group F1 | Entry hits | Sheet counts |
|:---|---:|---:|---:|---:|---:|---:|---:|---:|
| Full | 15.075 | 0.56546 | 27.45% | 0 | 634 | 0.00000 | 0 | 0 / 27 / 3 / 72 |
| 27 × 27 contact matrix | 14.669 | 0.54677 | 48.04% | 0 | 250 | 0.00000 | 0 | 87 / 14 / 1 / 0 |
| No flanking relief | 15.082 | 0.56327 | 27.45% | 0 | 615 | 0.00000 | 0 | 0 / 27 / 13 / 62 |
| Flat P = 8 | 15.075 | 0.56546 | 27.45% | 0 | 634 | 0.00000 | 0 | 0 / 27 / 3 / 72 |
| No coaxial holonomy | 15.075 | 0.56546 | 27.45% | 0 | 634 | 0.00000 | 0 | 0 / 27 / 3 / 72 |
| Sheet zero | 14.666 | 0.54502 | 48.04% | 0 | 207 | 0.00000 | 0 | 102 / 0 / 0 / 0 |

| Full minus variant | RMSD (Å) | Agreement | Group hits | Group F1 |
|:---|---:|---:|---:|---:|
| 27 × 27 contact matrix | [-1.03307, 1.68067] | [-0.00101, 0.04368] | [0.00000, 0.00000] | [0.00000, 0.00000] |
| No flanking relief | [-0.01550, 0.00333] | [-0.00252, 0.01010] | [0.00000, 0.00000] | [0.00000, 0.00000] |
| Flat P = 8 | [0.00000, 0.00000] | [0.00000, 0.00000] | [0.00000, 0.00000] | [0.00000, 0.00000] |
| No coaxial holonomy | [0.00000, 0.00000] | [0.00000, 0.00000] | [0.00000, 0.00000] | [0.00000, 0.00000] |
| Sheet zero | [-1.06430, 1.68947] | [0.00015, 0.04483] | [0.00000, 0.00000] | [0.00000, 0.00000] |

### R1-Scratch

#### Grouped inputs

| Set | Hits | Calls | True pairs | Expected hits | Precision | Recall | F1 | Expected F1 |
|:---|---:|---:|---:|---:|---:|---:|---:|---:|
| Dense | 33 | 19813 | 1347 | 46.099 | 0.00167 | 0.02450 | 0.00312 | 0.00436 |
| Pairmixer | 37 | 17487 | 1347 | 41.306 | 0.00212 | 0.02747 | 0.00393 | 0.00439 |
| Ω-Net | 65 | 23976 | 1347 | 57.308 | 0.00271 | 0.04826 | 0.00513 | 0.00453 |
| Σ-Net | 5 | 3949 | 1347 | 9.312 | 0.00127 | 0.00371 | 0.00189 | 0.00352 |
| Θ-Net v1 | 30 | 3628 | 1347 | 8.395 | 0.00827 | 0.02227 | 0.01206 | 0.00338 |
| Θ-Net v2 | 67 | 13667 | 1347 | 33.434 | 0.00490 | 0.04974 | 0.00893 | 0.00445 |

#### Individual entries

| Set | Hits | Calls | True pairs | Expected hits | Precision | Recall | F1 | Expected F1 |
|:---|---:|---:|---:|---:|---:|---:|---:|---:|
| Dense | 33 | 19968 | 1359 | 46.374 | 0.00165 | 0.02428 | 0.00309 | 0.00435 |
| Pairmixer | 37 | 17620 | 1359 | 41.555 | 0.00210 | 0.02723 | 0.00390 | 0.00438 |
| Ω-Net | 65 | 24181 | 1359 | 57.666 | 0.00269 | 0.04783 | 0.00509 | 0.00452 |
| Σ-Net | 5 | 3961 | 1359 | 9.326 | 0.00126 | 0.00368 | 0.00188 | 0.00351 |
| Θ-Net v1 | 30 | 3638 | 1359 | 8.411 | 0.00825 | 0.02208 | 0.01201 | 0.00337 |
| Θ-Net v2 | 67 | 13962 | 1359 | 33.978 | 0.00480 | 0.04930 | 0.00875 | 0.00444 |

#### Upper-tail probabilities for grouped hits

| Method | Seed 0 | Seed 1 | Seed 2 |
|:---|---:|---:|---:|
| Dense | 0.981671 | 0.573684 | 0.956435 |
| Pairmixer | 0.348370 | 0.901886 | 0.740955 |
| Ω-Net | 0.124427 | 0.169229 | 0.821256 |
| Σ-Net | 0.953310 | 0.953552 | 0.623454 |
| Θ-Net v1 | 0.001666 | 0.011764 | 0.000005 |
| Θ-Net v2 | 0.001556 | 0.003446 | 0.000965 |

#### Five-stage contact record

Stages 1 to 3 trace support and recruitment. Stage 2 counts eligible pairs after site decoding and the removal of central duplex rungs and welded pairs. For short words each candidate must also have a represented pair slot. Stage 4 intersects the imposed pairs with the final distance calls. Stage 5 includes all calls, including those outside the patches. The four following rows measure support and overlap. The rows are not additive.

| Grouped | Hits | Calls | True pairs | Expected hits | Precision | Recall | F1 | Expected F1 |
|:---|---:|---:|---:|---:|---:|---:|---:|---:|
| 1 · Geometric support | 1329 | 548682 | 1347 | 1,320.890 | 0.00242 | 0.98664 | 0.00483 | 0.00480 |
| 2 · Live support | 1272 | 543222 | 1347 | 1,289.641 | 0.00234 | 0.94432 | 0.00467 | 0.00474 |
| 3 · Recruited patches | 36 | 1598 | 1347 | 4.792 | 0.02253 | 0.02673 | 0.02445 | 0.00325 |
| 4 · Imposed and below 8 Å | 4 | 459 | 1347 | 1.127 | 0.00871 | 0.00297 | 0.00443 | 0.00125 |
| 5 · All pairs below 8 Å | 67 | 13667 | 1347 | 33.434 | 0.00490 | 0.04974 | 0.00893 | 0.00445 |
| Imposed on selected sheet | 36 | 1403 | 1347 | 4.243 | 0.02566 | 0.02673 | 0.02618 | 0.00309 |
| Weld support | 18 | 111 | 1347 | 0.301 | 0.16216 | 0.01336 | 0.02469 | 0.00041 |
| All recruited pairs below 8 Å | 4 | 466 | 1347 | 1.164 | 0.00858 | 0.00297 | 0.00441 | 0.00128 |
| Welds below 8 Å | 18 | 111 | 1347 | 0.301 | 0.16216 | 0.01336 | 0.02469 | 0.00041 |

| Entry | Hits | Calls | True pairs | Expected hits | Precision | Recall | F1 | Expected F1 |
|:---|---:|---:|---:|---:|---:|---:|---:|---:|
| 1 · Geometric support | 1341 | 555126 | 1359 | 1,331.560 | 0.00242 | 0.98675 | 0.00482 | 0.00479 |
| 2 · Live support | 1284 | 549654 | 1359 | 1,300.282 | 0.00234 | 0.94481 | 0.00466 | 0.00472 |
| 3 · Recruited patches | 36 | 1742 | 1359 | 5.069 | 0.02067 | 0.02649 | 0.02322 | 0.00327 |
| 4 · Imposed and below 8 Å | 4 | 503 | 1359 | 1.215 | 0.00795 | 0.00294 | 0.00430 | 0.00130 |
| 5 · All pairs below 8 Å | 67 | 13962 | 1359 | 33.978 | 0.00480 | 0.04930 | 0.00875 | 0.00444 |
| Imposed on selected sheet | 36 | 1524 | 1359 | 4.492 | 0.02362 | 0.02649 | 0.02497 | 0.00312 |
| Weld support | 18 | 114 | 1359 | 0.305 | 0.15789 | 0.01325 | 0.02444 | 0.00041 |
| All recruited pairs below 8 Å | 4 | 510 | 1359 | 1.252 | 0.00784 | 0.00294 | 0.00428 | 0.00134 |
| Welds below 8 Å | 18 | 114 | 1359 | 0.305 | 0.15789 | 0.01325 | 0.02444 | 0.00041 |

#### Fixed-state comparisons

Each comparison uses the same fitted parameters and seed. The four sheet counts are in order from zero to three. A change to the flat representation has no effect on a dense quotient.

| Variant | RMSD (Å) | Agreement | Reflections | Group hits | Group calls | Group F1 | Entry hits | Sheet counts |
|:---|---:|---:|---:|---:|---:|---:|---:|---:|
| Full | 20.790 | 0.47382 | 31.88% | 67 | 13667 | 0.00893 | 67 | 2 / 6 / 10 / 51 |
| 27 × 27 contact matrix | 20.433 | 0.47245 | 42.03% | 69 | 13065 | 0.00958 | 69 | 38 / 10 / 4 / 17 |
| No flanking relief | 20.786 | 0.47354 | 31.88% | 67 | 13546 | 0.00900 | 67 | 2 / 6 / 9 / 52 |
| Flat P = 8 | 20.724 | 0.47367 | 31.88% | 73 | 13689 | 0.00971 | 73 | 2 / 6 / 8 / 53 |
| No coaxial holonomy | 21.007 | 0.46631 | 50.72% | 44 | 12688 | 0.00627 | 44 | 7 / 3 / 11 / 48 |
| Sheet zero | 20.406 | 0.47195 | 42.03% | 64 | 12617 | 0.00917 | 64 | 69 / 0 / 0 / 0 |

| Full minus variant | RMSD (Å) | Agreement | Group hits | Group F1 |
|:---|---:|---:|---:|---:|
| 27 × 27 contact matrix | [-0.12691, 0.88364] | [-0.00491, 0.00803] | [-9.00000, 6.00000] | [-0.00285, 0.00061] |
| No flanking relief | [-0.02301, 0.02184] | [-0.00040, 0.00110] | [-3.00000, 3.00000] | [-0.00046, 0.00031] |
| Flat P = 8 | [-0.02113, 0.21468] | [-0.00092, 0.00105] | [-18.00000, 2.00000] | [-0.00312, 0.00026] |
| No coaxial holonomy | [-0.67931, 0.22921] | [-0.00104, 0.01687] | [2.00000, 48.00000] | [-0.00013, 0.00853] |
| Sheet zero | [-0.10041, 0.91621] | [-0.00457, 0.00851] | [-5.00000, 12.00000] | [-0.00221, 0.00105] |

## Graph scaling

Each order uses a fresh process. One warmup precedes three timed observations per phase. The table gives median times and peak active device allocations. Each step includes the loss, reverse pass, clipping, both moments and the exponential moving average. The largest order uses an evaluation only.

| Order | Slots | Prepare (ms) | Forward (ms) | Step (ms) | Forward (GB) | Step (GB) |
|:---|---:|---:|---:|---:|---:|---:|
| 256 | 36 | 10.048 | 9.818 | 20.773 | 0.1379 | 0.2310 |
| 512 | 36 | 29.542 | 18.729 | 46.172 | 0.2869 | 0.6891 |
| 1,024 | 16 | 0.620 | 13.917 | 37.958 | 0.0708 | 0.1578 |
| 2,048 | 16 | 0.885 | 16.152 | 50.771 | 0.1325 | 0.3113 |
| 4,096 | 16 | 1.728 | 20.731 | 70.529 | 0.2556 | 0.6221 |
| 8,192 | 16 | 2.923 | 40.953 | 172.576 | 0.3185 | 0.4657 |
| 16,384 | 16 | 5.538 | 73.046 | 294.307 | 0.4906 | 0.6493 |
| 32,768 | 16 | 11.003 | 134.165 | 544.309 | 0.8784 | 1.2862 |
| 65,536 | 16 | 22.005 | 270.811 | 1,053.029 | 1.6458 | 2.4321 |
| 131,072 | 16 | 52.829 | 528.087 | 2,144.434 | 2.4972 | 4.1624 |
| 262,144 | 16 | 123.737 | 1,044.246 | — | 3.8743 | — |

The fitted exponent is the least-squares slope of log time or log bytes against log order. The lower order is 2,048. At least three measurements are required. Each fit uses available points only. The largest graph has 68,719,476,736 ordered positions. Its pair operator is implicit. There is no measured training step at that order.

### Historical measurements at 32,768 and fitted exponents

| Method | Prepare (ms) | Forward (ms) | Step (ms) | Step (GB) | Forward α | Step α | Step memory α |
|:---|---:|---:|---:|---:|---:|---:|---:|
| Dense | — | — | — | — | — | — | — |
| Pairmixer | — | — | — | — | — | — | — |
| EGNN | 983.363 | 452.256 | — | — | 0.9741 | 1.0380 | 0.7236 |
| GMT-v1 | — | 19,072.829 | — | — | 1.2498 | — | — |
| BMH-Net | — | 3,663.107 | — | — | 0.9269 | — | — |
| KBC-Net | 1,732.320 | 12,732.534 | — | — | 1.0109 | — | — |
| Ω-Net | 309.055 | 5,968.135 | — | — | 1.0098 | — | — |
| Ω²-Net | 625.440 | 1,668.320 | — | — | 0.9922 | — | — |
| Ξ-Net | 1,125.438 | 964.671 | 3,954.304 | 8.491 | 0.9890 | 1.0896 | 0.7904 |
| Σ-Net | 478.472 | 713.274 | 2,477.766 | 7.395 | 1.0565 | 1.0001 | 0.6770 |
| Θ-Net v1 | 485.637 | 641.896 | 2,404.331 | 8.231 | 1.0081 | 0.9829 | 0.7135 |
| Θ-Net v2 | 11.003 | 134.165 | 544.309 | 1.286 | 0.8870 | 0.9164 | 0.5936 |

The historical curves stop at the last available measurement. The timing comparisons are conditional on the recorded hardware and software. A fitted exponent is an empirical statistic. The complexity proof and the storage assumptions appear in `MATHEMATICS_THETA_V2.md`.

## Four-sheet ribbon scaling

One deterministic four-symbol word is used at each order. Times include partitioning, ribbon construction, the mode field, preparation, the trunk and all four geometric sheets. The planted first ladder has 18 rungs. The boundary distance joins the first and last symbols at the coaxial seam. A clash is a nonconsecutive pair below 3.6 Å. The reported rate divides the count by the number of sites.

| Order | Genus | Span | Rungs | Prepare (ms) | Total (ms) | Peak (GB) | Sheet | Seam (Å) | Clashes | Rate |
|:---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| 512 | 0 | 457 | 18 | 543.51 | 620.76 | 0.827 | 3 | 6.009 | 409 | 79.88281% |
| 1,024 | 0 | 969 | 18 | 12.10 | 43.51 | 0.071 | 0 | 5.900 | 0 | 0.00000% |
| 2,048 | 0 | 1993 | 18 | 21.40 | 61.95 | 0.133 | 0 | 5.900 | 0 | 0.00000% |
| 4,096 | 0 | 4041 | 18 | 42.19 | 123.93 | 0.257 | 0 | 5.900 | 0 | 0.00000% |
| 8,192 | 0 | 8137 | 18 | 79.33 | 220.33 | 0.323 | 0 | 5.900 | 0 | 0.00000% |
| 16,384 | 0 | 16329 | 18 | 158.01 | 514.67 | 0.500 | 0 | 5.900 | 0 | 0.00000% |
| 30,000 | 0 | 29945 | 18 | 297.25 | 1,059.28 | 0.924 | 0 | 5.900 | 8 | 0.02667% |
| 32,768 | 0 | 32713 | 18 | 322.96 | 1,151.78 | 0.885 | 0 | 5.900 | 7 | 0.02136% |

| Order | Sheet 0 (Å) | Sheet 1 (Å) | Sheet 2 (Å) | Sheet 3 (Å) | Clashes by sheet |
|:---|---:|---:|---:|---:|---:|
| 30,000 | 5.9000 | 5.9000 | 5.9001 | 5.9000 | 8 / 2 / 1 / 1 |
| 32,768 | 5.9001 | 5.9000 | 5.9000 | 5.9000 | 7 / 11 / 13 / 10 |

The selected boundary contact was recovered on 2 of the two largest words. The repeated timings reuse each word. The table gives no population recovery rate for unplanted sequences.

### Additional boundary words

This development calculation used word seeds 0 through 23 at each order. The model seed was the word seed modulo three. Each order used one warmup, followed by one complete forward calculation per word. The timing column is the median across words. The memory column is the largest active peak. Neither statistic replaces the three-repeat measurement on the registered word.

| Sites | Words | Long rungs | Short rungs | Selected hits | All sheet hits | Max selected Å | Max clashes | Clash passes | Median ms | Peak GB |
|:---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| 30,000 | 24 | 432/432 | 360/360 | 24/24 | 96/96 | 5.900 | 0.04% | 24/24 | 1,084.06 | 0.957 |
| 32,768 | 24 | 432/432 | 360/360 | 24/24 | 96/96 | 5.900 | 0.07% | 24/24 | 1,162.84 | 0.903 |

The two rung columns count the expected primary partners on the 18- and 15-site strands. A hit requires a distance below 8 Å between the first and last site. A clash pass requires fewer than 0.001 nonconsecutive pairs per site within 3.6 Å on the selected sheet. An independent spatial tree bracketed the reported clash counts on every sheet with radii 3.59999 Å and 3.60001 Å. The tree ran after the forward clock.

## Decision register

Each comparison uses the unrounded value. The design objectives have separate rows. A failed performance check remains in the record. The inventory and replay checks test reproducibility.

### Qualification

| Quantity | Value | Rule | Limit | Result |
|:---|---:|---:|---:|---:|
| Parameters and numeric controls | 758,128 | ≥ | 740,000 | PASS |
| Parameters and numeric controls | 758,128 | ≤ | 765,000 | PASS |
| Successful cases | 1,428 | ≥ | 780 | PASS |
| Smallest backend test count | 476 | ≥ | 260 | PASS |
| Directional comparisons | 168 | ≥ | 168 | PASS |
| Repeated evaluations | 3 | ≥ | 3 | PASS |
| Joint fit updates | 160 | ≥ | 160 | PASS |
| Unequal repeat signatures | 0 | = | 0 | PASS |
| Maximum relative output error | 4.62114683e-06 | < | 1e-05 | PASS |
| Maximum relative gradient error | 2.985739511e-06 | < | 1e-05 | PASS |
| Minimum subnormal pattern count | 16,777,214 | = | 16,777,214 | PASS |
| Subnormal errors | 0 | = | 0 | PASS |
| Target replacements per backend | 18 | ≥ | 18 | PASS |
| Changed observation bits | 0 | = | 0 | PASS |
| Changed shear words | 0 | = | 0 | PASS |
| Changed row output bits | 0 | = | 0 | PASS |
| Maximum row gradient error | 4.428878086e-07 | < | 1e-06 | PASS |
| Maximum shear derivative error | 7.37974203e-07 | < | 1e-06 | PASS |
| Minimum certified global and local rank | 2,040 | > | 2,000 | PASS |
| Triangle rank from dyadic determinants | 2,032 | > | 2,000 | PASS |
| Triangle count from restricted singular values | 2,014 | > | 2,000 | PASS |
| Graph A anchor rank from exact determinants | 2,032 | > | 2,000 | PASS |
| Graph A restricted interior count | 7,970 | > | 2,000 | PASS |
| Minimum Frobenius error ratio | 9.684770213 | ≥ | 2.5 | PASS |
| Smallest integer lower bound for stored factors | 9.425 | ≥ | 2.5 | PASS |
| Smallest integer lower bound for computed products | 9.616 | ≥ | 2.5 | PASS |
| Maximum scale correlation | 6.070714525e-07 | < | 1e-05 | PASS |
| Changed qualification array bytes | 0 | = | 0 | PASS |
| Slowest median corridor time in ms | 5.666667 | < | 25 | PASS |
| Minimum recovered ladder span | 9,945 | > | 9,900 | PASS |
| Largest shared-patch distance in Å | 7.473142203 | < | 7.5 | PASS |

### Primary

| Quantity | Value | Rule | Limit | Result |
|:---|---:|---:|---:|---:|
| A RMSD | 4.212440404 | < | 4.35 | PASS |
| A RMSD against pre-Θ minimum | 4.212440404 | < | 4.41987438 | PASS |
| A RMSD rank | 1 | = | 1 | PASS |
| A agreement | 0.4915619623 | ≥ | 0.485 | PASS |
| A mean full step in ms | 13.23970304 | < | 19 | PASS |
| D distance error | 0.2303662172 | ≤ | 0.2325 | PASS |
| D violations of rank bound | 0 | = | 0 | PASS |
| R1 grouped hits | 0 | > | 0 | FAIL |
| R1 grouped hits over expectation | 0 | > | 1.456743754 | FAIL |
| R1 entry hits | 0 | > | 0 | FAIL |
| R1 entry hits over expectation | 0 | > | 5.200352001 | FAIL |
| R1 grouped hits on imposed dipoles | 0 | > | 0 | FAIL |
| R1 grouped hits on coaxial welds | 0 | > | 0 | FAIL |
| R1-Scratch grouped hits | 67 | > | 0 | PASS |
| R1-Scratch grouped hits over expectation | 67 | > | 33.43372396 | PASS |
| R1-Scratch grouped F1 over expectation | 0.00892500333 | > | 0.0044536731 | PASS |
| R1-Scratch grouped HITS over pre-Θ maximum | 67 | > | 65 | PASS |
| R1-Scratch grouped F1 over pre-Θ maximum | 0.00892500333 | > | 0.005133672946 | PASS |
| R1-Scratch grouped hits on imposed dipoles | 4 | > | 0 | PASS |
| R1-Scratch grouped hits on coaxial welds | 18 | > | 0 | PASS |
| R1 proper RMSD in Å | 15.07462903 | ≤ | 15.44 | PASS |
| R1 agreement | 0.5654644358 | ≥ | 0.48 | PASS |
| R1 reflection fraction | 0.2745098039 | ≤ | 0.2 | FAIL |
| R1-Scratch reflection fraction | 0.3188405797 | < | 0.3 | FAIL |
| R2 proper RMSD in Å | 1.154029844 | ≤ | 1.18 | PASS |
| R2 bond MAE in Å | 0.01177688212 | ≤ | 0.01465 | PASS |
| Graph 32,768 preparation in ms | 11.002667 | < | 60 | PASS |
| Graph 32,768 forward in ms | 134.165292 | < | 240 | PASS |
| Graph 32,768 Adam and EMA in ms | 544.308667 | < | 900 | PASS |
| Graph 32,768 step in bytes | 1,286,207,930 | < | 2,200,000,000 | PASS |
| Graph 131,072 step in bytes | 4,162,368,844 | < | 9,000,000,000 | PASS |
| Graph 262,144 inference in bytes | 3,874,279,288 | < | 9,000,000,000 | PASS |
| Forward time exponent | 0.8870173726 | ≤ | 1.06 | PASS |
| Step time exponent | 0.9163902494 | ≤ | 1.06 | PASS |
| L 30,000 end-to-end time in ms | 1059.281666 | < | 2000 | PASS |
| L 30,000 peak in bytes | 924,492,676 | < | 3,000,000,000 | PASS |
| L 30,000 genus | 0 | = | 0 | PASS |
| L 30,000 outer span | 29,945 | > | 29,920 | PASS |
| L 30,000 planted ladder matches | 18 | = | 18 | PASS |
| L 30,000 selected boundary distance in Å | 5.900044524 | < | 8 | PASS |
| L 30,000 clash fraction | 0.0002666666667 | < | 0.001 | PASS |
| L 32,768 end-to-end time in ms | 1151.776209 | < | 2000 | PASS |
| L 32,768 peak in bytes | 884,904,692 | < | 3,000,000,000 | PASS |
| L 32,768 genus | 0 | = | 0 | PASS |
| L 32,768 outer span | 32,713 | > | 32,688 | PASS |
| L 32,768 planted ladder matches | 18 | = | 18 | PASS |
| L 32,768 selected boundary distance in Å | 5.900096204 | < | 8 | PASS |
| L 32,768 clash fraction | 0.0002136230469 | < | 0.001 | PASS |

### Design

| Quantity | Value | Rule | Limit | Result |
|:---|---:|---:|---:|---:|
| Graph 32,768 preparation in ms | 11.002667 | < | 25 | PASS |
| Graph 32,768 forward in ms | 134.165292 | < | 150 | PASS |
| Graph 32,768 Adam and EMA in ms | 544.308667 | < | 550 | PASS |
| Graph 32,768 step in bytes | 1,286,207,930 | < | 1,300,000,000 | PASS |
| A RMSD | 4.212440404 | < | 4.266 | PASS |
| A lower RMSD target | 4.212440404 | < | 4.26 | PASS |
| R2 proper RMSD in Å | 1.154029844 | ≤ | 1.1783 | PASS |
| R2 bond MAE in Å | 0.01177688212 | ≤ | 0.0146 | PASS |

### Diagnostics

| Quantity | Value | Rule | Limit | Result |
|:---|---:|---:|---:|---:|
| R1-Scratch entry hits | 67 | > | 0 | PASS |
| R1-Scratch entry hits over expectation | 67 | > | 33.97828164 | PASS |
| L 30,000 largest boundary distance on any sheet in Å | 5.900089912 | < | 8 | PASS |
| L 32,768 largest boundary distance on any sheet in Å | 5.900096204 | < | 8 | PASS |

### Integrity

| Quantity | Value | Rule | Limit | Result |
|:---|---:|---:|---:|---:|
| Historical inventory entries | 2,665 | = | 2,665 | PASS |
| First edition source entries | 316 | = | 316 | PASS |
| First edition published entries | 400 | = | 400 | PASS |
| External cost in USD | 0 | = | 0 | PASS |
| Network attempts | 0 | = | 0 | PASS |
| Largest sampled combined schedule allocation in bytes | 6,458,445,144 | ≤ | 10,500,000,000 | PASS |
| Largest interrupted development sample in bytes | 10,714,600,512 | ≤ | 10,500,000,000 | FAIL |
| Rejected corruptions | 188 | ≥ | 110 | PASS |
| Changed prediction bytes | 0 | = | 0 | PASS |
| Distinct rejection labels in the frozen verifier | 187 | = | 188 | FAIL |

## Integrity and replay

The source inventory includes 623 entries. The SHA-256 digest of `results/theta_v2_code_lock/sha256_before_runs.txt` is `3b417a0d233b3e731fe6d37b7fa102584d2902758d9c634432b3cf28fb0ad310`. The protected inventory contained 2,665 historical entries, 316 first-edition source entries and 400 first-edition release entries. The final comparison required equality with the initial digest inventory.

The verifier rejected 188 controlled corruptions. The restore check covered 34 execution records and 3,883 predictions. The recorded byte difference was 0. Network events were 0. The external charge was USD 0.00.

| Historical directory | Release SHA-256 |
|:---|---:|
| sigma-net | `b3b8a0c799bd621e1c27b272b13e3032e47c2b8269f1696a90ff9f9a775c2bda` |
| theta-net | `fd61ee577f4a5b0db64d5cf5a8ae49e9d955f211f975dbfca4e5f4387c637fff` |
| xi-net | `40c3383529c4e8bc151735f132204ad8fa131842c8a4bd5df93cf59311b246da` |

The numerical source is `results/theta_v2_measurements.json`. The independent verification record is `results/verification.json`. The release inventory is `RELEASE.sha256`. Run the following command in the release directory.

```sh
./verify_release.py --replay
```

## Figures

1. [Graph scaling and device memory](figures/fig1_v2_scaling_262k_light.pdf)
2. [Ribbon scaling, products and contact dipoles](figures/fig2_large_ribbon_multigrid_light.pdf)
3. [Accuracy and contact survival](figures/fig3_twelve_model_accuracy_light.pdf)
4. [Parity, repeatability and reconstruction](figures/fig4_parity_determinism_light.pdf)

## Evidence replay

The original command reproduces the label failure. Use the separate command below to check the subsequent measurements and the evidence inventory.

```sh
./verify_evidence.py --replay
```
