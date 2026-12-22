(c) 2026 Vlad-Andrei Pomirleanu
# Experimental record

## Question

Does a four-layer scalar and vector operator with a global charge gather and a local Schur correction improve the screened-field prediction at a fixed parameter and exposure budget? The experiment separates that broad comparison from four narrower comparisons. The narrower changes concern pivot allocation, ordering, arithmetic and pivot count. A change from the original trunk to v2 changes several mechanisms together. It cannot identify an independent effect size for each mechanism.

## What changed in the operator

A slot in the original implementation could hold a pivot or a neighbor. In v2 the slot count refers to pivots. The 16-neighbor path is separate. The table gives the actual allocations in the compared implementations.

| Model | Global pivots | Leaf pivots | Neighbor indices in the factor sum | Updated neighbor messages per layer |
|---|---:|---:|---:|---:|
| v1-16 | 8 | 4 | 4 | 0 |
| v1-32 | 16 | 8 | 8 | 0 |
| v2-16 | 12 | 4 | 0 | 16 |
| v2-32 | 24 | 8 | 0 | 16 |

In [the v1 factor](native/factor.cpp), the direct feature sums fetch the selected rows, multiply by group weights and divide by the sum of absolute weights plus 0.001. The off-diagonal kernel averages a squared feature similarity and a single spatial Gaussian with exponent $-r^2/128$. Other sites can affect the pivot choice, Gram matrix and features indirectly. Counting the selected rows alone cannot determine what fraction of total charge was ignored.

In [the v1 trunk](src/schur/coupling.py), the 183 learned 64 by 64 matrices contain 749,568 scalars. Subsequent nonlinear transformations act on a single row at a time after the initial spatial features have been formed. Zero hops refers to this part of the calculation. The [v1 readout](src/schur/models.py) combines 16 fixed neighbor directions using learned scalar coefficients, although the v1-16 factor sum itself selects only four neighbor rows.

In [the v2 trunk](src/v2/operator.py), every site contributes scalar and directional moments at every layer. The global and local products are extensive. The model also propagates polar vector states along neighbor edges after the first layer has generated those states. See [the derivation](MATHEMATICS.md) and [the tiled derivative](src/v2/stream.py). The comparisons hold the number of learned parameters and observations fixed. They do not hold the number of spatial operations fixed.

The global-only control reallocates four local pivots to the global set. This changes two ranks together. The random control holds both ranks fixed and changes leaf membership. The 32-slot model increases both ranks. These distinctions limit causal claims about the individual changes.

## Custody and opening of the evaluation partition

The initial inventory covers 12 trees, 133,816 files, 12,398,799,134 file bytes, 9,665 directories below the tree roots and 108 link targets. Each binary inventory entry records tree number, kind, size, a SHA-256 digest of the relative name and a SHA-256 digest of the bytes or link text. The record begins with an attribution line. The final custody pass compares the individual tree digests, counts, byte totals and concatenated inventory digest. The reference checkpoint and target locations stay in their original tree.

| Record | SHA-256 |
|---|---|
| Reference source enrollment | `6abb6395ce9dc2b28a8b79c979e3defffcd883792c451a826c2d4be4ce3a5272` |
| Protected tree inventory | `94c21a85a1e85ab20e8ec55d9f49847366ad22a0ddc1d8b54203b72b421bd1e4` |
| Current source and qualification enrollment | `20bde1a9c37d328442efee7fb5a337c26d843e4f8e48ce413a11f336d315ae2b` |
| Ordered reference identity collection | `31d9b7585a2bafaaafd3b4a3dcd9ef6a81d961c99fb143f003555205f3036c53` |

Before enrollment, the verifier read the registered identifiers and hashed the target archives as opaque bytes. It reconstructed only the 30 development observations. After enrollment and before the first locked update it reconstructed all 53 observations, compared the archive input fingerprints with those reconstructions, and verified the stored reference array digests. The same 53 reference records represent 1,222,260,773,466 ordered terms. The reference code retained binary32 values and the digest of each original binary64 sum. The latter is not a recoverable double-precision array. This study scores the retained values without recomputing any target.

See [the precheck contract](results/phase1/contract.json), [the post-enrollment input check](results/target_inputs.json), [the initial inventory](protocol/custody.json) and [the source manifest](results/code_lock/sha256_before_runs.txt).

## Matching the original experiment

The authoritative training mark contains **24** crops. There are four training sources, three sizes and two draws per size. The count 18 is inconsistent with the recorded training mark and batch sequence. The six validation crops come from two sources at three sizes with one draw per size. The matched input digests are

- Training  `7d019eecc013399c94ccbd771cff7acc329e891ab0d6f06aaacaf4ed87a2fb16`
- Validation  `ab12fd964e0e7cb04cad597a3b6b8d0cb04b06d01c5225f3e46f8b88294e4e9d`

The training inputs come from 1AON, 1XCK, diamond and silica. Validation uses 3WU2 and halite. The sealed evaluation has six 7K00 cases, five 4V88 cases and five amorphous silicon cases. The scaling series adds seven new cases after deduplication. No score enters the source features. The three seeds are 13, 29 and 53. One example is consumed per update. A cycle uses 512, 1,024, 512 and 2,048 sites. The sequence digest covers both the example index and the original draw identifier. The exposure digest starts with the task, input marks, seed and schedule. It then receives each binary64 learning rate in update order.

The 4,000 AdamW updates use a peak rate of 0.00028, a 100-step linear warmup, a cosine decay to 5% of the peak, decoupled weight decay 0.01, moment coefficients 0.9 and 0.99, epsilon $10^{-8}$ and a global gradient norm limit of one. The selection rule uses the earliest strict validation minimum over steps 0, 250, …, 4,000. The [criteria](protocol/criteria.json) and the per-fit receipts give the full update and digest contract.

All 36 prior states passed the enrollment, archive, selected array and validation checks. Recalculation of the 216 validation predictions reproduced all 36 stored average losses exactly. Seven prior families enter the main comparison. The other five supply validation context only. A timed step on a prior state starts from a separate optimizer instance. Its updated coefficients are discarded. No baseline is fitted again.

## Regression evidence before enrollment

The [physical checks](results/phase1/physical.json) include 100 source and target pairs on a 2,048-site training crop. Every source was over 35 angstroms from all ten query sites, outside their leaf and nearest-neighbor lists, and outside the global pivot set. Perturbing its charge left the target input features unchanged.

| Quantity | At initialization | After 50 updates |
|---|---:|---:|
| Minimum absolute potential response | 0.00241846 | 0.00831103 |
| Minimum force response norm | 0.00263662 | 0.00022233 |
| Two-hop derivative norm | 0.00041002 | 0.12398134 |
| Three-hop derivative norm | 0.00000683 | 0.00229438 |
| Four-hop derivative norm | 0.00000000499 | 0.00001083 |

The neighbor derivative test removes both pivot paths and differentiates a scalar functional of the readout with respect to the embedded features. It found zero derivative at the 411 sites beyond four hops. The first and fiftieth update each had 750,657 finite, nonzero scalar gradients. The raw global and local monopole and dipole lift ratios were exactly two after doubling all source charges. The maximum relative error for uniform background addition was $1.70\times10^{-7}$ or less. Through the initialized learned projection, doubling the observed charge changed monopole and dipole sums by a factor of two within 0.43 parts per million.

The coordinate checks used 12 orthogonal transformations and 12 translations at each of 127, 512 and 1,031 sites. Half of the orthogonal transformations were reflections. Pure translations and input permutations changed zero bytes. Maximum relative error was zero for the potential and $7.25\times10^{-8}$ or less for the force. These checks transport the screening values as scalar observations.

For 1AON at 2,048 sites, the trace residuals divided by the kernel trace were

| Length in angstroms | 12 global | 12 + 4 | 24 global | 24 + 8 |
|---:|---:|---:|---:|---:|
| 1.5 | 0.993220 | 0.918718 | 0.985798 | 0.834986 |
| 4.5 | 0.970333 | 0.778828 | 0.937289 | 0.602725 |
| 13.5 | 0.733287 | 0.404459 | 0.594708 | 0.265502 |
| 40 | 0.335293 | 0.162808 | 0.243907 | 0.102249 |
| 120 | 0.131124 | 0.062600 | 0.089003 | 0.036701 |

The trace fell at every scale on all six development structures with leaf pivots. A separate triangular solve checked the full and partial leaf columns at 127 sites. The strong residual at the shortest scale motivates the independent short-range filters.

## Arithmetic and resource evidence

| Check | Largest observed discrepancy |
|---|---:|
| Streamed v2-16 gradient versus one slab | 0.208 ppm |
| Streamed v2-32 gradient at 2,048 sites | 0.129 ppm |
| Streamed BF16 gradient at 2,048 sites | 0.138 ppm |
| Det16 streamed gradient versus one slab | 0.411 ppm |
| Det16 Metal versus MLX CPU output | 0.227 ppm |
| Det16 Metal versus MLX CPU gradient | 1.356 ppm |
| Det16 Metal versus PyTorch CPU output | 0.220 ppm |
| Det16 Metal versus PyTorch CPU gradient | 1.633 ppm |

Values are rounded up to 0.001 ppm. The [width tests](results/phase1/numerics.json) and [Det16 tests](results/phase1/deterministic.json) include 64, 256, 512 and 4,096 rows. Det16 used five input sizes at initialization and after 100 matched development updates. Its output and gradient hashes agreed across tile widths. A separate test compared signed integer sums of 4,160 products per entry against a CPU calculation. The largest absolute accumulator was 2,962,809,226,816 and zero entries changed. Non-schedule sizes use a zero-target output norm for differentiation. No additional reference calculations were made.

The final 1,000-update development check on seed 13 gave 0.01610073 validation loss. The matched v1-16 validation value was 0.07220588. The value 0.08870862 in the reference trace describes the preceding training window. The development reduction was 77.7%. Only the fresh locked fits enter the test results.

The [allocation witness](results/phase1/bounds.json) used synthetic positions at 1,048,576 sites, a zero target and the 32-slot model. It recorded 1,296,576,436 bytes of host layout and a 6.069 GB combined process peak, including the small-size checks in that process. The [pair heap measurements](results/phase1/capacity.json) used real Metal allocations at each last permissible size and its successor. The [corruption tests](results/phase1/traps.json) rejected 694 distinct alterations in memory. The original files remained read-only.

## Interpretation

The six small held-out cases support a direct comparison across all 13 model families. The 16-case comparison is available to the 11 families without pair-heap exclusions. The five overlapping amorphous silicon cases use the same measured predictions in both series. The 3D scan is a different geometry from the smaller silicon systems. Scaling across that boundary combines a size change with a distribution change. Three seeds quantify sensitivity to the specified training schedule. They do not establish population-level confidence intervals across structures.

## Distance analysis after scoring

The short-distance comparison in [the results](RESULTS.md#short-distance-diagnostic) uses two of the original observations and six saved predictions. Each of the two observations has three corresponding seed-13 archives under [the field directory](results/predictions/). For each archive the array hash was first compared to the evaluation record. No new state was selected or fitted.

To reproduce the grouping, build a SciPy `cKDTree` from the observed positions in input order. Query each position for two neighbors with the exact Euclidean distance and take the second distance. The first is zero for the query site. Compare the second distance with 0.4 and 1 using half-open intervals. Use binary64 for this analysis of the retained values.

For an index set $I$, let $D_I$ be the sum of squared lengths of the force errors over the set and let $Y_I$ be the sum of squared reference force lengths. For the entire structure use $D$ and $Y$. Report $D_I/D$, $Y_I/Y$ and $\sqrt{D_I/Y_I}$ when the denominators are positive. If $P$ is the total predicted squared norm, the prediction norm ratio is $\sqrt{P/Y}$. The global cosine uses the sum of all vector dot products divided by the product of the two full field norms. No center subtraction, rescaling or change of site order is applied.

The groups were defined to examine an observed failure on one scan. This descriptive comparison does not separate spatial density from other differences between structures. It has no effect on the reported size and seed averages.
