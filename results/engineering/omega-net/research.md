# Omega-Net development record

Vlad-Andrei Pomirleanu

## Scope

The model represents an ordered pair state on a fixed-width cross with a dense branch. Tests use the archived A, D, R1 and R2 data. The reference package stays separate. The project reads the frozen input files only after SHA-256 verification. The model accepts only node features, sample fields and the original edge list. All coordinate supervision stays in the objective.

## Initial tests

The first shared-exponent control failed to preserve the unit term in a sum with cancelling large terms. The full-range bin control preserves this term. The augmented QR diagnostic for a nearly rank-deficient three by three block showed excessive error with a native solve. Small systems now use explicit reflectors. The first CUDA attempt failed four tests on a strided query. Contiguous query, key and value arrays fixed this issue.

The original trained KBC configuration differs from this model. The observed contact failure does not identify a cause. The earlier pool already depends on the evolving pair state. Orthogonal alignment picks a reflection only when it reduces error. The frequency is an empirical quantity.

## Numerical changes

The training distance penalty uses a smooth absolute value. The original evaluation metrics remain unchanged. The projected metric uses a diagonal shift in the subspace iteration. Local frames use regularized lengths at nearly collinear sites. Derivatives of tall projections use blocked inner products. Separate graph distance bands calibrate the three metric channels. The volume force uses a smooth norm bound before preconditioning.

The aligned L4 run established exact repeatability for the tested arrays. A sharp absolute-value derivative produced a large cross-device discrepancy. One pair at order 128 had an absolute error near one millionth. The smooth development variants reduced the discrepancy. The first fused low-memory implementation stayed above the requested cross-device gradient threshold for three tensors. The bounded-force variant passed every local CPU comparison. Four CUDA gradients still missed the threshold. The original results remain under results and the threshold stays fixed.

## Systems checks

Each cloud application uses one worker, zero retries and an explicit timeout. Each job requires a zero-container check. Unposted charges count against the budget at their reserved amount. The historical ledger and old score summaries are in protocol. The active ledger is results/modal_ledger.json. A fixed-shape CUDA replay excludes input transfer and capture. The variable-input runs use a fresh graph record for each example.

## Verification

Run the test suite for each selected engine. Inspect the JSON per size, seed and backend. Repeat measurements use identical FP32 arrays and parameters. Cross-backend checks compare each tensor by its maximum absolute deviation divided by the maximum absolute reference entry. A zero denominator requires exact equality. All gate decisions use the unrounded values.


## Execution details

The numerical implementation uses two fixed-drive sections. A change of edge support separates them. A custom backward traversal reconstructs integer states inside each section. The large-order PyTorch branch checkpoints the first conditional output and the context calculations. MLX uses the same discrete update with a separate vector-Jacobian product. The allocated peak includes framework temporaries. A reversible state bound gives no guarantee about that peak.

At order at most 80, the pair array includes every directed entry. The upper bounds for the cross branch are 24 pivots and 32 neighbor entries. A reciprocal update can replace up to eight slots. A separate proposal path carries directed soft scores. The reciprocal rule applies to live sparse edges. It does not imply a bijection for arbitrary candidate lists. The ordered products for the tree use pointer doubling. The candidate search uses projected spatial order with deterministic ties. The resulting list is bounded and approximate.

The dense CUDA stress core uses the three-dimensional cofactor formula. The generic small positive-definite core uses a fixed Newton–Schulz iteration. The low-rank inverse applies to the chosen tridiagonal approximation. It does not solve the full nonlinear objective. The conformal volume term uses ordered local triples. Its derivative includes the force on the central vertex. A proper optimal rotation appears in the training loss. The reported rigid error uses an independent singular value decomposition. The evaluation retains the original convention for A, including reflections.

For R2 the original full edge list determines adjacency. The nonadjacent cutoff uses a factor of 0.65 on the sum of the tabulated radii. The input order is H, C, N, O and F. The values follow the [Bondi radii comparison](https://chemistry-europe.onlinelibrary.wiley.com/doi/full/10.1002/cphc.201901083). The cutoff factor is a model setting. The score for an overlap still uses the original threshold. The R1 pair inputs use sequence indicators and generated sample fields. The transport hypotheses augment the input graph. No multiple sequence alignment enters this experiment.

The validation studies used only the development observations and validation labels for tuning. The second set of numerical inputs was held back for the locked comparison. The earlier published test summaries were available during design. The existing public split is therefore an external comparison with known historical scores. It cannot provide a blinded independent replication. The omission series uses the selected weights. A new training run with the component removed would answer a different question.

## Failed development trials

The first stream trial failed a parameter update test. Later capture experiments exposed invalid CUDA accesses with changed input shapes. A shape signature and explicit buffer copies separate the graph variants. The kernel trial also failed update comparisons. The frozen suite includes repeated input changes and optimizer comparisons. The failed output records remain with their plan and source digests. The development digests identify earlier revisions. The package contains source for the locked revision only.

The short R1 example has a strong imbalance between positive and negative pairs. A valid comparison requires the positive count, the number of predictions, true positives, false positives and coverage by case. The supplementary uniform calculation conditions on the observed number of calls in each case. It does not model graph geometry or the dependence of the calls. No significance level applies to this diagnostic.

## Evidence procedure

Run `scripts/certificate.py --check` with the verified inputs and the documented numerical libraries. It checks every input with only the allowed fields, computes each cross-split identity, checks R2 edge preservation and recomputes the target rank bounds. The self-contained numerical replay verifies the generated validation examples against the bundled reference arrays. The implementation and cloud plans were locked before the reported jobs. The reporting code and the independent certificate were written after that lock. The package manifest covers both groups.

The original reference data, criteria and code stay outside the writable project. The original snapshots were checked before the first run, before each cloud application and after evaluation. The original suite ran in a temporary directory. The report lists each historical decision under its original threshold. The current charge file retains each resource line. The final amount uses posted charges. The reserve is a conservative execution guard.


## Supplemental checks after the primary lock

The primary R1 results exposed a lower bound on the intermediate lengths. For an eligible off-diagonal slot the persistent-arc prior has minimum $P(12,1)$. The bounded negative residual multiplies the prior by at least $\sqrt{1+0.88^2}-0.88$. The product exceeds the positive cutoff. The algebra and finite controls are in [the mathematical specification](MATHEMATICS.md) and [the range tests](range_study/checks.py). The constraint applies before recovery. It cannot require zero final hits.

The [separate plan](range_study/plan.json) fixes the replacement for the contracting branch, the original clocks and the unchanged decision rule. The operator uses the exponential continuation only on negative residuals of long-range entries. The additive source change has a separate [implementation manifest](range_study/lock/before.sha256). The first study still supplies every primary comparison. The repeated test is exploratory. The held-out structures were known before this correction. No score from the second study replaces an earlier score.

The cross-device comparison at initialization does not address optimization-induced changes in the condition of the computation. A second [checkpoint design](example/training.json) specifies one additional validation fit on A. It freezes the same parameter arrays for both numerical cohorts. The probe changes only the weight loader in the separately materialized source tree. It carries the file digest in that loader. The output comparison also checks the digest of all arrays in canonical order. This experiment supplies a local prediction example and separate numerical results. It contributes no independent test estimate.

## Repetition and numerical controls

The R1 input audit groups exact byte strings for the feature, field and edge arrays before examining the test labels. It reports distinct input groups and a histogram of the label patterns across repeated cases. Each histogram determines the exact minimum binary error count under a shared prediction. The grouped uniform control draws once per input. The case control draws separately for each structure. Both comparisons use the existing labels and the observed call counts. Neither is a prospective significance test.

The arithmetic review found that a block of small subnormal values can require a larger integer shift than a block with a normal maximum. The smallest positive value supplied a direct counterexample. An initial repair passed the new boundary checks and failed the existing scalar cancellation check on Metal. The complete failure trace is in [the archived test result](precision/attempt/tests_metal.json). The subsequent release has a new implementation manifest and two extra scalar checks. The benchmark implementation stays immutable. Two import ordering warnings remain in the copied scoring and scaling routines. The reproducibility checks compare the original file bytes.

## Interpretation of the comparison

The A generator adds correlated random components to samples on paired spans. The model computes a thresholded covariance estimate on the supplied fields. Removal at inference suppresses much of the contact signal. The field is an allowed observation. Dependence on the observation model limits the generality of the result. The D estimator also uses known projection and noise scales. Both priors must be considered when comparing complete methods.

The ordinary small-order probes use a coordinate norm objective. The CUDA graph probes eliminate repeated host dispatch and hold the input fixed. The actual R2 optimizer updates replace input buffers and evaluate the full loss. The actual R1 updates use variable shapes and ordinary dispatch. Their times cannot be inferred from fixed-input graph replay. The full tape comparison changes the storage policy within Ω-Net. The historical KBC-Net ratio includes the entire old implementation, including its input storage.

## Locked results and development trace

The primary evaluation began after the lock at 2026-12-18T20:53:32.901242+00:00. The post-run comparison was recorded at 2026-12-18T23:24:13.300043+00:00. The two manifests have digest `5ad44c00e45a6d63c5494b5a0ac8504476d5b1dffdfefe6351f879f5ab5af482`. The original manifest matched on 101 entries. The legacy suite reported 42 passed in 13.90s.

### Implementation checks

| Execution path | Tests passed |
| --- | --- |
| M4/cpu | 73 |
| M4/mlx | 73 |
| M4/metal | 73 |
| L4/cuda | 73 |
| A100/cuda | 73 |

### Primary outcomes

| Group | Measure | Mean ± sample SD | Update ms | Peak MiB | Selected steps |
| --- | --- | --- | --- | --- | --- |
| M4_A | rmsd | 4.41987 ± 0.03220 | 100.591 ± 1.560 | 920.36 ± 1.12 | 5,861, 3,568, 4,576 |
| M4_D | dist | 0.25549 ± 0.0007976 | 63.091 ± 2.925 | 476.94 ± 3.96 | 2,788, 4,456, 1,429 |
| L4_A | rmsd | 4.41391 ± 0.04470 | 33.331 ± 0.332 | 323.05 ± 1.81 | 7,769, 8,081, 8,070 |
| L4_D | dist | 0.25355 ± 0.00174 | 19.293 ± 0.139 | 232.14 ± 1.44 | 9,241, 13,896, 15,675 |
| L4_R1 | rmsd | 15.64171 ± 0.16002 | 246.797 ± 37.534 | 245.74 ± 3.66 | 112, 251, 281 |
| L4_R2 | rmsd | 1.14980 ± 0.02901 | 7.041 ± 0.405 | 203.73 ± 0.001761 | 7,992, 8,834, 8,797 |

### Numerical errors

| Weights | Largest output error | Largest gradient error | Byte-stable cases | Strict passes | CUDA cases |
| --- | --- | --- | --- | --- | --- |
| Initialization | 0.000002348 | 0.000007389 | 12 | 12 | 12 |
| Fitted A | 0.000004946 | 0.000008212 | 12 | 12 | 12 |

The repeat columns refer to byte comparisons within a path. The cross-device comparison uses the norm of the error relative to the Metal reference. Each input and each parameter array defines a finite check. A universal cross-device error bound remains unproved.

### R1 range comparison

| Study | Hits by seed | Calls by seed | Precision | RMSD (Å) |
| --- | --- | --- | --- | --- |
| Primary | 0, 0, 0 | 579, 422, 285 | 0 ± 0 | 15.64171 ± 0.16002 |
| Corrected range | 0, 0, 0 | 799, 637, 411 | 0 ± 0 | 16.36399 ± 0.33422 |

The additional study has digest `67e66d920b5f105d6570f3a61e7ca6b6838b7f67a9612659b851d101cad6733f`. The checkpoint study has digest `45a55297453e73753435d51b27accdba0f5c478e0704e733e550151f22eef792`. The [main report](RESULTS_OMEGA.md) supplies the raw range diagnostics, resource record and original KBC-Net decisions.

### Repeated R1 observations

The 34 test structures used 9 distinct inputs. Of 14 distinct input and pair combinations with a positive label, 1 had both labels. The [grouped control](RESULTS_OMEGA.md#repeated-inputs-and-order-ranges) reuses the same hypothetical calls on identical inputs. It leaves the official score unchanged. All validation cases used the sparse path. All test cases used the dense path.

### Smallest positive input

The original CPU conversion produced code 128 for a required code of 536,870,912. The separate version 0.1.2 has digest `45e7d06311029df69976cf600ddf5c9c95c8f89ac64d497d9b54d5beb329b737`. Its tests include all 16,777,214 signed nonzero subnormal patterns. The least-input check passed on 5 of 5 paths. The [comparison with the original Metal arrays](RESULTS_OMEGA.md#full-exponent-correction) covers both parameter sets. A previous correction failed to compile for a scalar Metal input. The released kernel receives a one-element array for that case. The primary measurements and their decisions remain unchanged.

### Development trace

The following rows use development inputs. A failure count sums the failed derivative arrays over validation orders. The entries do not enter a test mean. A dash indicates that the application did not supply the value. Each application directory contains its plan and source digests.

| Application | Tests passed | Failed processes | Failed derivative arrays | Maximum error | USD |
| --- | --- | --- | --- | --- | --- |
| initial-l4 | 35 | tests | — | — | 0.00594216 |
| aligned-l4 | 39 | — | 97 | 0.01739844 | 0.00778941 |
| tiles-l4 | 39 | — | 3 | 0.00005513 | 0.01647484 |
| fused-l4 | 39 | — | 3 | 0.00001768 | 0.02099530 |
| bounded-l4 | 45 | — | 4 | 0.00001267 | 0.01912906 |
| pcr-l4 | 45 | — | 4 | 0.00001299 | 0.02068008 |
| sites-l4 | 45 | — | 21 | 0.00001739 | 0.02016368 |
| landmark-l4 | 45 | — | 8 | 0.00001609 | 0.02282964 |
| stream-l4 | 53 | tests | — | — | 0.00723796 |
| replay-l4 | 54 | — | 0 | 0.000005238 | 0.03981112 |
| volume-l4 | 56 | trainingA, trainingD | 0 | 0.000005997 | 0.02396424 |
| implicit-l4 | 61 | tests | — | — | 0.00878895 |
| masks-l4 | 62 | — | 0 | 0.000005997 | 0.03305593 |
| kernels-l4 | 59 | tests | — | — | 0.00930592 |
| gauge-l4 | 62 | — | 0 | 0.000004229 | 0.04911716 |
| regen-l4 | 64 | — | 0 | 0.000004229 | 0.03360575 |
| dense-l4 | 72 | — | 0 | 0.000005427 | 0.02259758 |

### Accounting and replay

The cumulative expenditure was USD 7.10637207. The original and incremental amounts were USD 5.21316850 and USD 1.89320357. The last resource check at 2026-12-19T00:05:39.962074+00:00 found 0 running containers. The [reproduction guide](README.md) lists the commands and the software versions.
