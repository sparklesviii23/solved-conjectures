# Θ-Net v3 | Experimental design and interpretation

(c) 2026 Vlad-Andrei Pomirleanu

## Two questions

1. Can a section on a million vertices support a complete supervised update on this machine? Can its reduced form return coordinates on ten million vertices with a small resident set?
2. Do the new finite-graph and four-symbol chain operators improve the five frozen scores?

These questions require separate experiments. The large sections use a deterministic generated graph and a known target. The five finite problems have their own inputs, losses, solvers and validation criteria. The [measurement report](RESULTS_THETA_V3.md) gives the two sets of results separately. The [mathematical note](MATHEMATICS_THETA_V3.md) gives the domains of the identities.

## What changes with order

The [parameter inventory](protocol/parameters.json) records 748,160 trainable values in 41 arrays and 5,974 registered controls. The 754,134 total includes the calibration entries and the fixed pointwise map. The two charts share the parameter shapes. They evaluate different functions.

For a finite observation, the local state depends on the individual graph or chain. The finite path accepts up to 512 sites. Its support is dense through 80 sites. Thereafter it uses pivots and a sparse remainder. Two structured stages replace the former dense banks. The products in these banks alone fall from 319,488 to 24,576 per site and stage. Two 71 by 4,096 dictionaries receive most of the released capacity. They account for 581,632 scalar entries, or 77.74% of the trainable vector.

For a generated section, a 64 by 48 graph descriptor conditions the shared transport. The parameter map returns a 48 by 32 panel, eight 16-component drives, two 64 by 64 maps and a 64 by 3 head. The sum is 10,048 coefficients. The local calculation evaluates all 16 logical slots at each site. A second visit regenerates the anchor part and consumes the reciprocal boundary. Each terminal derivative contributes to the coefficient cotangent. One reverse derivative of the conditioning map then returns a gradient in the full 748,160-dimensional parameter space. A full-size gradient need not have independent variation in every direction for a given section. With fixed inputs, the Jacobian through this map has rank at most 10,048.

The target at site `i` has components `5 sin(0.29 i)`, `6 cos(0.17 i)` and `10 sin(0.043 i)`. The loss uses all sites. The target is independent of the current weights. This is a supervised computation and memory test. It gives no estimate of the held-out accuracy of a million-site chain. The conditional maps, arithmetic and objective all differ from the historical large-order routine. A quotient of two elapsed times therefore describes the recorded jobs. It cannot isolate the effect of a kernel substitution.

At orders above 1,048,576, the forward calculation keeps 16 Walsh components and rounds the reciprocal terminals. There is a visible storage discontinuity at the first such order. Doubling the site count from 1,048,576 to 2,097,152 changes active memory from 0.971 to 0.958 GB. The terminal and mode representation changed at that boundary. The reduction has no full-width error certificate at ten million sites.

## Evidence for exactness

The identity for two endpoints is a statement about recoverable fields. A symmetric nonzero distance fails antisymmetry, so it cannot be the ordinary real coboundary of a scalar vertex function. The alternating coordinate differences do have that property. The field witnesses compare two implementations of the registered v3 formulas. They do not establish numerical equivalence with every historical preprocessing feature.

The inverse for a signed modular shear follows by cancellation. The signed interval bound has a different purpose. It ensures the chosen real lift stays inside the represented range. The integer product bound of 1,032,256 applies after quantization. It gives order-independent accumulation for identical codes. Quantization, a truncated Walsh projection and binary16 slicing each introduce a distinct approximation.

The materialized witness writes bounded slabs to a temporary stream. No in-memory slab exceeds 4,096 rows. This preserves a first-stage value for reference transposition without allocating the complete global pair tensor. The forward and reverse checks use two orders, three tile widths, a full final leaf and a 63-site final leaf. The reference and streamed paths share low-level arithmetic. An independent unrolled 256-site derivative therefore has special value. It measured a relative gradient difference of 1.107 ppm despite zero measured difference between the two slab arrangements.

The finite parity test covers 14 observations at each of two states and six ordered implementation pairs. The fitted state comes from one interleaved sequence of 160 training updates. Repeat comparisons use identical arithmetic. Cross-implementation comparisons use the infinity norm of the difference divided by the reference infinity norm. A zero reference requires zero difference. The matrix witness uses a Frobenius ratio. Neither test bounds an arbitrary product close to cancellation.

## Memory and time accounting

A complete leaf contributes four bytes per site of context. With the germ, mode codes, reciprocal terminals, wedge summaries, coordinates, target and loss, the variable part is 896 bytes per site for a full training section. The reduced forward section uses 434. The corresponding terms at the two largest target orders are 939,524,096 and 4,550,819,840 bytes. The two 16 MiB working areas add 33,554,432 bytes at either order. The rest includes alignment, fixed cross data, conditional coefficients, derivative storage and the arithmetic runtime.

The first visit retains the four reciprocal slots plus their wedge summaries. The other twelve slots can be regenerated because their transposition is local. The register calculation reads each pair of sorted four-neighbour lists to form the residual intersection. This support restriction is essential. A dense interaction with an unrestricted third vertex would have a different memory and work bound.

The active figure counts the native device buffers and the arithmetic library peak. The combined figure is the largest monitored sum of host RSS and active storage with the cache. It can count unified pages twice. The host high-water mark persists across modes in the same process. The maximum of a sum can also differ from the sum of separately reported peaks. The monitor samples at a nominal 2 ms and observes explicit allocation boundaries. Very short internal library allocations can escape sampling. The native allocation counter covers buffer reservations during a sweep. Command submission and framework bookkeeping still have a cost.

Timing starts after arena construction. Each mode has one warmup and three measured repetitions. Gross forward time covers preparation, execution, the output array and the finite-value test through synchronization. Digest calculation follows the timer. The published medians for different columns are independent. Their sum need not equal the median of a complete repetition. Three measurements describe a local run and support a repeatability check. They are insufficient to estimate the tail of a latency distribution.

The training timer includes a synchronized Adam update and a curvature-conditioned readout. The shorter benchmark update between validation checkpoints omits the readout. The second moment is a diagonal proxy. No Hessian spectrum was measured. Gauge transport preserves a bilinear product within the representable range. It changes the parameterization seen by the next Adam step. The experiment has no separately timed training control without gauge transport or readout.

## Calibration and finite measurements

The [contact calibration](protocol/contacts.json) uses five folds over distinct training words. The R1 fit used 74 groups with 1,099 positive closures. R1-Scratch used 30 groups with 608 positive closures. Both selected a strength of 0.75 from five values. The recorded radial 97th percentiles were 5.19649 and 5.10747. Adding the same spring allowance gave rewards of 32.00019 and 31.91117. The short-chain rule multiplies the registered reward by 0.78 through 85 sites. This gives 24.96015 and 24.89071 before the evidence term. The molecular graph calibration has 23 bond-response classes.

The new recruitment rule takes up to three disjoint patches from the eligible set, even when all raw scores are low. Median centering and median absolute deviation remove the dependence on one absolute cutoff. A sigmoid of a triangle slack contributes to ranking. A single such factor cannot prove that all triangle inequalities hold. Recruiting a patch does not guarantee its selection by the four-sheet energy or its survival after geometric closure.

The signed volume reverses under a mirror. A degenerate quadruple or a cancellation between rungs can produce a weak vote. Incorrectly paired stems can also yield a strong vote of the wrong sign. For fewer than three stacks the finite solver adds 0.009 times the handedness difference of the two proposed scaffolds to the orientation score. The planted mirror tests isolate a known support. Real reflection rates also depend on how the support and the final sheet are chosen.

For the chain tasks, a positive pair has separation at least 12 and distance strictly below 8 Å. Entries sharing an observed word form one cluster. The grouped truth is the union within that cluster. A seed contributes one call set per cluster. If a cluster has `P` positives in `L` eligible positions and the method makes `q` calls, the conditional uniform expectation is `qP/L`. The table pools the numerators and denominators before division. Its rank uses the pooled grouped F1.

The cluster interval resamples whole observed words 10,000 times with seed 5943. It carries the three predictions together. It describes uncertainty from the observed cluster population under this resampling rule. It has only nine distinct R1 words and 21 R1-Scratch words to draw from. It cannot convert three predictions of one word into three independent examples. The measurement table reports both absolute and excess F1 intervals.

## Implementation boundaries

| Requested property | Implementation and evidence boundary |
| --- | --- |
| Endpoint encoding | A 64-byte germ stores four edge classes in two bits per logical slot. Contour and relative-position predicates are recomputed. Arbitrary four-bit class values are outside this representation. |
| Input contraction | A threadgroup stages one site's 16 by 48 input panel and 16 by 32 projected panel. There is no global edge table. The staging arrays use threadgroup storage. The six-stage Walsh butterfly itself uses registers and lane exchanges. |
| Signed lattice | The native CPU calculation uses a signed byte dot intrinsic. Metal expands signed byte vectors to integer lanes. The CUDA path uses four-byte dot instructions. The local equality certificate covers the measured implementations only. |
| Sliced arithmetic | The two metric and contact contractions use three half-input products with FP32 sums on Metal. Input projection, selected adjoints, reductions and optimizer state use FP32. The BF16 Gram calculation is auxiliary. |
| Sparse boundary | The theorem uses the restricted character triangle and reciprocity of the prescribed support. The slab comparison checks the same support. Unrestricted dense triangles are outside this identity. |
| Storage | A reusable arena is 16 MiB. Two arenas require 32 MiB before the global boundary and remaining buffers. The optional encoder uses its own backings. |
| Timing | The scale test uses a supervised update with one readout. The finite tasks compute readouts at the registered validation points. A zero elapsed readout is not an observed result. |
| Hardware | Accelerate is free to select its own microkernels. Core ML may use the CPU. Execution intervals and program preference cannot count physical SME, GPU or Neural Engine instructions. |
| Transfer | The generated section shares the parameter vector with the finite problems. Equivalence of the two objectives, generalization to natural million-site inputs and a full-precision bound on the reduced section remain open. |

## What the selected checkpoints show

### A

The best registered validation objective occurred at 60.005, 20.009 and 20.003 optimizer seconds. All three seeds continued to 600 seconds. The selected objective exceeded the terminal objective by 0.000691, 0.001562 and 0.001888. At 18 validation points per seed, the median costs of each synchronized readout were 1.830, 1.888 and 1.835 ms. These traces show why replacing the selected checkpoint by the last update would change the experiment. They do not measure the effect of the averaging rule in isolation.

The mean RMSD improved on v2 by 0.007758 and cleared the target by 0.000317. The latter margin is smaller than the sample standard deviation of 0.001325 across seeds. Two individual RMSDs cleared 4.205. One individual agreement cleared 0.492. The mean agreement fell by 0.000218 relative to v2 and missed the threshold by 0.000656. A global least-squares alignment and the fraction of pairwise distance errors inside four bands can order the same predictions differently. The first-place RMSD does not imply a joint win on the two metrics.

### D

Every seed selected the first validation point at approximately 30 optimizer seconds. The selected validation errors were 0.2308136, 0.2308158 and 0.2308166. The terminal checkpoints had slightly larger validation errors. The test mean was 0.23040022. It exceeded v2 by 0.00003400 and the strict limit by 0.00010022. All three seed errors lay in the narrow range 0.23039732 to 0.23040237.

The target squared-distance matrices have numerical rank 12 at a relative singular-value cutoff of 10⁻⁹. Each three-dimensional prediction gives a squared-distance matrix of rank at most five. The smallest observed gap to the individual rank bound was 0.173903. Thus there was no violation. This gap also rules out interpreting the nearly equal seed scores as saturation of the stated lower bound. That bound only constrains the squared-distance objective.

### R1

All nine observed words reached the three-patch limit in each seed. The 34 entries per seed gave 102 predictions. Across those 102, all three patches were nonempty every time. Sheet 2 won seven times and sheet 3 won 95 times. The recorded difference between the energy of sheet 0 and the chosen energy was positive in every case, with a median of 91.128 and a range from 48.407 to 111.443. The design successfully made nonzero sheets competitive. Its ranking failed to put a true contact into any chosen patch.

Grouping reveals the failure before sheet selection. Five of the nine independent words have a positive pair. One word contributes seven of the fourteen positives per seed. The live set retained all 42 pooled positives. Recruitment covered 713 grouped pair calls, compared with 640 in v2. Counts of correct recruited pairs fell from one to zero. The selected sheets imposed 686 calls. Of these, 232 reached the distance threshold. None was correct. The final coordinates produced 798 calls and zero hits. Changing only the selection among these same patches cannot create a correct recruited pair.

The synthetic orientation certificate did not transfer to the measured reflection fraction. The unrestricted alignment was improper on 20, 25 and 22 entries respectively. Four of the nine words changed the sign of their orientation score across seeds. Proper RMSD averaged 15.84935 Å and unrestricted RMSD averaged 15.47014 Å. The latter is a lower bound for any procedure restricted to a mirror and a rigid motion of these same predicted coordinates. Even a perfect choice of sign could recover at most 0.37921 Å on this sample and would leave the mean 0.52014 Å above 14.95 Å. A rigid reflection also preserves all pairwise distances. It cannot change the contact count.

The sheet frequencies, energy differences, sign stability and unrestricted lower bound are descriptive diagnostics of the recorded coordinates and traces. They were calculated after enrollment. They were not used for model selection.

### R1-Scratch

This task had 21 distinct observed words. Eighteen contained at least one positive pair. Nine contributed at least one correct final pair across the three seeds. Eight exceeded their own pooled call-matched expectation. Two words supplied 17 and 16 of the 70 hits. Resampling individual pairs would ignore that concentration.

Across the 69 seed-entry predictions, sheet 0 was never chosen. The median difference between its energy and the minimum was 91.933. The solver recruited fewer correct grouped pairs than v2, 29 versus 36. Of those, six survived the chosen dipoles compared with four previously. The weld contribution stayed at 18. The 70 pooled hits exceeded the conditional uniform expectation of 33.888 by 36.112. Micro-F1 rose by about 0.00039 over v2 but stayed below the earlier Θ-Net value of 0.01206.

The unrestricted alignment was improper on 31 of 69 predictions. The polarity sign changed across seeds for five of 21 words. Proper RMSD averaged 22.08310 Å. Unrestricted RMSD averaged 21.16386 Å, a difference of 0.91924 Å. Even the unrestricted value exceeds the best earlier proper RMSD of 19.96818 Å. This separates the orientation problem from the remaining error in the shape.

### R2

The QM9 task separates the local bond geometry from the full registered shape. The mean bond MAE of 0.00782936 Å was lower by 0.00394752 Å, or 33.52%, than v2. Each of the three runs was below 0.0116 Å. The proper RMSD moved in the opposite direction. Its mean increased by 0.004731 Å to 1.158761 Å. Each run was above 1.152 Å. The selected validation points occurred near 60, 60 and 50 seconds.

The [covalent calculation](src/theta3/covalent.py) combines a symmetric local neighbourhood description with restoring steps on the graph edges. The local score concerns only those edges. Even exact lengths along a path with at least four vertices generally leave torsional degrees of freedom. Small edge error alone does not determine the full embedding. There was no matched removal experiment for the bond correction, so the change in either score cannot be assigned uniquely to it.

## Conclusions for a separate experiment

The storage result is strongest where its assumptions are explicit. The compact support, regenerable anchors and bounded working areas held on the measured graph family. The finite accuracy evidence is mixed. The best two results concern A shape and R2 local edges. The calibration and planted chirality witnesses supplied insufficient information to solve R1.

An informative new experiment would first measure contact ranking before geometric relaxation on separate training folds. At fixed candidate count it could distinguish failure to rank a true pair from failure to close a correct patch. For orientation, comparing the signed votes with unrestricted and proper alignment errors on those folds would separate ambiguity in the support from ambiguity in the sign. Any such change needs its own registration and independent evaluation. The held-out measurements here have already served as an evaluation and cannot serve as new calibration data for a repeat of this experiment.
