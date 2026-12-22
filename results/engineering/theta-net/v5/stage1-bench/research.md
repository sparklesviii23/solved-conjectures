# Research record

(c) 2026 Vlad-Andrei Pomirleanu

## Question

How much prediction quality does a two-level factorization retain at equal numbers of updates, and how much time and storage does it save? The comparison separates two effects. Retraining measures what each architecture learns. Reusing the same coefficients across arithmetic paths measures numerical and systems costs.

The source inventory has SHA-256 digest **6abb6395ce9dc2b28a8b79c979e3defffcd883792c451a826c2d4be4ce3a5272**. The first test decode followed enrollment. All learning and scoring paths, the input inventory, the numerical checks and the schedule are in the [source lock](results/code_lock/sha256_before_runs.txt). The reporting code is separate. Its outputs do not enter a model, select a checkpoint, define a split or change an observation.

## What entered each split

### N1

Each atom record uses the conformer of highest occupancy for its name. Water and hydrogen sites are omitted. For an amino acid, the representative is the alpha carbon when available. For a nucleotide the code prefers C4′ and then P. The first recorded heavy atom is the final choice if these are absent. An unknown monomer uses the 25th class.

| Source | Role | Heavy atoms | Polymer sites | Unique sequences in the assembly |
|---|---|---:|---:|---:|
| 1AON | Train | 58,870 | 8,015 | 2 |
| 1XCK | Train | 54,454 | 7,336 | 1 |
| 3WU2 | Validate | 50,708 | 5,241 | 29 |
| 7K00 | Test | 142,090 | 10,133 | 56 |
| 4V88 | Test | 208,282 | 16,870 | 83 |

The [sequence audit](results/split.json) compares whole chains within polymer type. Global alignment uses match 1, mismatch −1, gap opening −10 and extension −0.5. The denominator is the longer original length. Local sequence matches and the identities of cropped fragments can be higher. The criterion does not establish independence of related structures.

| Partitions | Comparisons | Maximum identity | Source pair at maximum |
|---|---:|---:|---|
| Train and validation | 87 | 11.8321% | 1XCK and 3WU2 |
| Train and test | 384 | 20.6186% | 1AON and 7K00 |
| Validation and test | 3,712 | 21.9512% | 3WU2 and 7K00 |

The registered rule preserves the two test assemblies. It discards a candidate development sequence when any cross-partition comparison reaches 25%. All primary PDB chains passed. The auxiliary sources did not supply a single eligible group. The following diagnostic takes each candidate's highest identity to any test chain and shows the minimum and maximum of those maxima.

| Requested auxiliary source | Distinct groups | Lowest best match | Highest best match | Retained |
|---|---:|---:|---:|---:|
| R1 training | 74 | 25.000% | 72.368% | 0 |
| Scratch training | 30 | 28.378% | 45.529% | 0 |
| R1 validation | 14 | 25.498% | 39.080% | 0 |

This is a material deviation from the requested data mixture. With a four-symbol alphabet, the cutoff can reject sequences even in the absence of a close structural relationship. The protocol gives the intact test assemblies and the identity rule priority. All models consequently use the same remaining PDB stratum. **No result in this study measures the effect of adding R1 or Scratch.**

The training split contains 80 non-overlapping intervals covering 15,247 sites. There are 27 intervals each of lengths 128 and 192, 25 of length 256 and one of length 207. The four validation intervals cover 832 sites. Test cases use the longest chain for orders 128 and 512 and a central chain boundary for 256, 1,024 and 2,048. The final case uses all 10,133 sites of 7K00. These nested or overlapping crops do not represent independent experimental samples. Noisy local channels are generated from the sequence, without an external alignment.

### N2

The 24 training graphs combine four sources, three orders and two draws. The sources are 1AON, 1XCK, diamond and silica. The six validation graphs use 3WU2 and halite. The sampling pattern assigns half the updates to order 512 and a quarter each to 1,024 and 2,048. Replicated crystal crops can have the same coordinates on two draws. The charge sequences remain distinct.

The test sweep contains 7K00, 4V88 and disordered silicon at each of five orders. A further 142,090-site 7K00 case supplies the full-assembly field map. The largest timing case uses a 1,048,576-point scan, uniformly sampled without replacement, with prescribed element number 14. It is not a measured silicon configuration.

The [reference inventory](results/targets/index.json) contains 53 N2 arrays and 10 training or validation banks for N3b. The N2 calculation visited 1,222,260,773,466 ordered, non-self terms. Of these, 1,099,510,579,200 belonged to the scan. The largest binary64 sum took 540.107 s. This is label preparation time and has no role in the neural latency. The original arrays remain in the protected directories. The local targets contain the computed responses and identifiers.

For interpretation, screening is an endpoint average and the kernel has finite softening. See [the field definition](MATHEMATICS.md). The labels are an exact direct-summation reference for that formula. They do not measure boundary conditions, solvent response or electronic accuracy.

### N3a

The molecular training partition contains 2,000 graphs and 35,183 sites. Validation takes every tenth frozen validation record in its original order, for 30 graphs and 527 sites. The entire test partition contains 500 graphs with 16 to 24 atoms each, totaling 8,880 sites. No test molecule contributes a fitted distance statistic.

The disordered silicon training region contains 320,030 sites, the validation region 119,972 and the test region 340,024. The gaps between them stay unused. The training collection takes six draws at each of 128, 256 and 512 sites. Validation takes one at each order. The sampling schedule uses three molecular graphs for each silicon graph. The test silicon crops reach 65,536 sites. They share the original sample, so an increase in crop size is a scale test within this material.

### N3b

Training uses eight graph inputs from 1AON and 1XCK. Two validation graphs come from 3WU2. The two test assemblies each contribute a graph at orders 512 and 2,048. Both orders receive equal update counts. The target is a fixed, initialized two-layer teacher. This measures a particular mapping from site and pair fields to 64 output channels. The teacher has no fitted structural targets. Distillation error depends on the teacher seed, the query bank, the training budget and the graph distribution.

## Numerical verification

The three numerical backends are Metal, MLX on the CPU and PyTorch on the CPU. The [core comparison](results/phase1/comparisons.json) contains 412 distinct cases. Each contributes three pairwise comparisons around the three backends, for 1,236 tests. The cases vary task, graph order, rank budget, ordering, initialization and output cotangent. They include single-channel cotangents, coincident points, partial leaves and prime orders through 4,099.

| Check | Observation |
|---|---:|
| Largest core output difference | 0.4892 ppm |
| Largest core coefficient-gradient difference | 1.1761 ppm |
| Largest restricted product error against direct rows | 0.1761 ppm |
| Changed output, inverse or gradient bits at tile widths 64, 512 and 4,096 | 0 |
| Complete projection comparisons on independent validation examples | 32 |
| Largest validation output or gradient difference | 1.0714 ppm |
| Sequence geometry permutations across five sources and 12 model paths | 60 |
| Changed input or prediction bits under these permutations | 0 |
| Model and task combinations with a direct readout check | 48 |
| Largest difference to an explicit final projection | 0 ppm |
| Largest absolute error in eight reference energy derivatives | 6.89 × 10⁻¹² or less |
| Rejected alterations with different labels | 746 |

The [isolation record](results/phase1/isolation.json) includes the raw output digest, the common batch digest and the pair request digest. The [static audit](results/phase1/audit.json) traverses 2,731 calls and checks native source for forbidden routes. It inspects imports, direct calls, external data access inside the model, spatial allocation shapes and the projection definitions. The mutation checks change schedules, query strata, readouts, solver calls, parameter counts and graph axes. These checks cover the frozen implementations. They do not establish a formal property of arbitrary replacement programs.

The deterministic core, the full supervised loss and an output projection have different numerical conditioning. The [full comparison](results/phase1/projected.json) includes both independent validation and a separate stress test. The stress test takes 160 consecutive updates on one training example and evaluates the same example again. Small differences in the output change the loss derivative.

| Repeated training example | MLX CPU gradient difference | PyTorch CPU gradient difference | Metal gradient norm |
|---|---:|---:|---:|
| N1 | 1.962 ppm | 2.258 ppm | 0.39725 |
| N2 | 5.530 ppm | 5.709 ppm | 0.09932 |
| N3a | 2.951 ppm | 3.725 ppm | 2.31916 |
| N3b | 10.391 ppm | 10.412 ppm | 0.00650 |

**Two stress cases exceed 5 ppm.** The passing core and validation limits do not imply a uniform relative error bound near stationary points. During development, an absolute-difference pair channel also produced a gradient discontinuity when rounded endpoints crossed. The frozen implementation uses squared differences in the relevant pair heads. It keeps the stress results above separate from the independent validation grid. The N4 fitted-state data provide a further comparison at the selected states.

The [row tests](results/phase1/batches.json) compare direct and sliced implementations on the same weights. Across the two dense paths, the compiled row routines, the large-order domain routines and the floating Schur implementation, the largest output discrepancy is 0.781 ppm and the largest gradient discrepancy is 0.241 ppm or less. This small-order witness checks the algebra of the adjoint, including the global moments and cross-tile gathers.

## What a systems number includes

The M4 Pro has 12 CPU cores and 24 GiB of unified memory. The [machine record](results/phase1/machine.json) includes numerical package versions. The common input preparation includes the nearest-neighbor search. The model construction time includes any fixed factors, input conversions and initial representation materialization. A prepared timing keeps those arrays alive. For SchurOp this includes the two projected fields. Their construction is a substantial part of a cold call. Compare both costs when the point set changes.

A measured update includes the loss, reverse pass, gradient clipping, moment updates, weight decay and updated arrays. It excludes data reading, label construction and validation. The first state warms the path at each measured order and precision. The system sweep uses three timed repetitions at small orders, except the quadratic models above 512. The larger cases use one timed repetition per seed. The timing statistic is the mean across seeds of their within-seed medians. A study with three seeds and a small number of timing repetitions cannot isolate clock variation, operating temperature or contention.

Dense tables are limited by an explicit Metal heap allocation policy. The [allocation checks](results/phase1/heap.json) request the terminal admissible order and the next order separately for each model and precision.

| Inference route | Last accepted FP32 | First rejected FP32 | Last accepted FP16 and BF16 | First rejected FP16 and BF16 |
|---|---:|---:|---:|---:|
| Dense-TriMul | 4,392 | 4,393 | 6,280 | 6,281 |
| Pairmixer | 5,336 | 5,337 | 7,648 | 7,649 |

A separate eight-table provision bounds a gradient step. An excluded size is not a measured failure of the operating system. Forward-only endpoint costs and regular power-of-two costs are retained separately. The large linear operators still allocate order-dependent host buffers, and the large PaiNN path recomputes overlapping neighborhoods.

Peak accounting charges the process resident high-water mark, native buffers, active MLX arrays, the MLX cache and a parent-process allowance. It samples at 2 ms and at explicit boundaries. A short heap reservation can fall between samples. A development qualification observed 8.2034 GB combined during this probe. The enrollment qualification sampled a lower peak of 3.0724 GB. The explicit heap request of 7,999,995,904 bytes remains in the evidence. Neither a polling interval nor a peak active-array counter measures physical memory traffic.
