(c) 2026 Vlad-Andrei Pomirleanu

# Research record

## What the experiment can distinguish

The primary comparison uses the same N2 crops, charges, targets, update count, exposure sequence, parameter count and first-minimum selection rule as the earlier studies. The comparisons ask three questions.

1. Can a bounded short-range basis handle a much denser neighborhood than the training structures contain?
2. Can the potential and its differentiated force remain useful at radii outside the training range?
3. How much does a force obtained from the scalar energy improve directional energy consistency, and what is its computational cost?

The two 16-slot controls change the force rule and the partition, respectively. Neither control removes the spatial localization described below. Old checkpoints and targets were read in place. The three historical development checks and the one post-enrollment check test reproduction. Their times do not replace the earlier timings. The same population and update count do not imply equal computational work.

## Changes during development

### Radial representation

An unregularized radial inverse can produce large values at short distances. Softening the radius controls that limit. The smooth radial derivative goes to zero at contact for fixed screening. A spatially varying screening law contributes another term to the force. A finite local slope estimate is needed even where the radial contribution is small.

The projected kernels have broad support. Very few global pivots can represent a slowly varying field, but each pivot alone gives poor control of separation far from it. The implementation therefore adds eight compact spatial dressings of one projected constant mode. They integrate translates of a quadratic ball profile. The exact polynomial and support are in [the mathematical specification](MATHEMATICS.md). A small regularizer bounds the normalization of the projected mode. The same channel is counted once across the near and far sets.

This is an extension of a formulation with site-only scalar dressings. The matrix of pair overlaps generally has rank larger than the pivot count. A spatial index and support tests replace a stored pair matrix for this part. The computation can visit many pairs at high density. A comparison at matched parameter count measures the combined construction. It cannot establish the accuracy of the pivot expansion alone.

An early one-dimensional calculation used nonnegative least squares to examine the radial basis at a representative screening value and several rates. This calculation used the analytic radial profile without any structure labels. The frozen initialization uses a common offset of $-\\operatorname{atanh}(0.375)$ for the eight logits and a smooth bound $2.5/\\sqrt{R^2+1.5}$, with the sign convention in the mathematical specification. It contains no fitted radial lookup table. This is a physically informed initialization. Its initial scores are relevant when interpreting the changes after training. The zero-weight test gives zero potential and force.

### Conditioning of the differentiated loss

One early 100-update calculation had field discrepancies below about 0.4 ppm but missed the 5 ppm CPU gradient limit on the fitted labeled loss. The two largest discrepancies observed during that investigation were approximately 30.4 ppm on 1AON 512 and 11.8 ppm on 3WU2 512. Cancellation in a small supervised residual can make a relative loss-gradient test more sensitive than a field comparison. An output-norm test alone would conceal that failure.

The final network normalizes the scalar representation before the last projection, divides that projection by eight, and uses the initial offsets shown in the mathematical specification. This changes early optimization. Both labeled and output-norm witnesses remain in the final checks. The CPU tolerance stayed at 5 ppm. The exploratory figures above are development notes, separate from the archived [final numerical receipts](results/phase1/deterministic.json).

### Displacements and the discrete layout

Early displacement trials on halite showed that a change in the pivot set could change the energy even when the ordinary projected contribution to the force was small. Some settings met the three-case mean criterion at 250 updates and deteriorated later in development. The final implementation divides the ordinary projected coefficient bounds by eight and uses a squared regularizer of 0.0009 in the localized mode. These choices reduce the amplitude of the affected terms. They do not make a discrete partition continuously differentiable.

Every displacement probe rebuilds the layout and resamples the scalar screening values on the displaced points. The force computation sees only the observed samples at the central geometry. The three-direction residual includes effects of the unknown screening tangent, changes of discrete choices, roundoff and finite displacement. Its sources cannot be identified uniquely from the residual.

## Component check at fixed parameters

The [physical record](results/phase1/physical.json) separates three additive parts of the potential and differentiates each against half the charge. The descriptor network stays intact. The sum of the three predictions recovers the complete prediction within the registered relative tolerance of 2 ppm. The following entries are relative Euclidean errors at 250 development updates, seed 13.

| Readout retained | Surface potential | Surface force | 3WU2 2,048 potential | 3WU2 2,048 force |
|---|---:|---:|---:|---:|
| Full | 0.037611 | 0.096094 | 0.091867 | 0.062875 |
| Localized global only | 0.039880 | 0.066093 | 0.078337 | 0.054414 |
| Ordinary projected only | 0.999927 | 1.000055 | 0.999926 | 1.000027 |
| Directed neighbors only | 0.993526 | 0.979519 | 0.978765 | 0.961663 |
| Omit localized global | 0.993452 | 0.979542 | 0.978689 | 0.961686 |
| Omit ordinary projected | 0.037708 | 0.096365 | 0.091821 | 0.062958 |
| Omit directed neighbors | 0.039792 | 0.066201 | 0.078396 | 0.054408 |

The localized terms supply most of the prediction on both witnesses. They alone reduce force error relative to the full readout here. The full readout gives the lowest surface potential error of these rows. The relative importance of ordinary projection in these sums does not measure its effect through the descriptor network. There was no separate training run for a model without localization. These observations concern two development cases at one checkpoint.

## Numerical scope

The output-width checks compare the bytes of all four components in input order. The gradient metric instead divides the Euclidean norm of the concatenated difference by the norm of the reference gradient. A small global discrepancy can coexist with a large relative error in a small component. The binary64 CPU calculation uses the same discrete layout as Metal. Its independent continuous calculations do not test whether two independent layout builders choose the same pivots at a tie.

The 127, 1,031 and 4,160 site derivative witnesses use a zero target for an output-norm loss. The 512 and 2,048 site witnesses use the stored targets. The 4,160 site supplementary comparison crosses a 4,096 row boundary. The BF16 gradient discrepancy of 3.465 ppm and the direct-vector discrepancy of 0.505 ppm there both exceed 0.5 ppm. That number is the limit for the five conservative single-slab comparisons through 2,048 sites. No such bound was established across arbitrary slab decompositions. See [the full measurements](results/phase1/numerics.json).

## Test boundary and interruption

Before enrollment the custody scan hashed bytes and the archive check verified identifiers. Only the 24 training and six validation records were decoded for development. The binary64 development reference was limited to a new corrugated surface and a new silica supercell. Neither had an existing benchmark target. The screening derivative used to construct these two diagnostic references was kept out of the model.

The host restarted during the locked fitting sequence. Ten completed fits had been saved. The log had reached the initial validation for Det16, seed 29. The same enrolled runner verified the saved fits and started that incomplete fit again at update zero. No partial optimizer state was retained. The source inventory was unchanged. Elapsed times for completed jobs exclude the interruption. The interrupted process has no completed resource receipt. Its last logged validation and the restarted initial validation were both 0.014045546762645245.


## Directional consistency on the test set

The following diagnostic is an arithmetic decomposition of the stored displacement terms. It uses no new predictions. For a single input and seed, let $d\in\mathbb R^3$ contain the three energy differences divided by twice the step. Let $f$ contain the three force projections on the realized displacements, measured in the same units. If $a=\|d\|$, $b=\|f\|$ and $c=-d^\mathsf T f/(ab)$, the squared numerator of the residual is

$$
\|d+f\|^2=(a-b)^2+2ab(1-c).
$$

Thus similar slope norms can still give a large residual when the directions disagree. The ratio column is $a/b$. Each quantity is computed for each seed before averaging. A ratio of displayed means need not equal the displayed ratio. The first six numerical columns all concern v3-16. The other columns compare alternative readouts or layouts on the same inputs.

| Structure | ‖d‖ | ‖f‖ | Ratio | cos(d, −f) | ‖d + f‖ | v3-16 res | Two-level res | v3-32 res | Direct res |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| 4V88 · 512 | 4.73354 | 4.50270 | 1.05128 | 0.99867 | 0.32490 | 0.03510 | 0.01456 | 0.01392 | 0.13167 |
| 7K00 · 512 | 2.75754 | 2.75696 | 1.00021 | 1.00000 | 0.00217 | 0.00039 | 0.00226 | 0.00291 | 0.07831 |
| aSi · 512 | 0.76927 | 0.75431 | 1.01983 | 0.99953 | 0.02736 | 0.01796 | 0.01595 | 0.01514 | 0.40527 |
| 4V88 · 2,048 | 2.63851 | 2.68681 | 0.98202 | 0.99694 | 0.20931 | 0.03930 | 0.02628 | 0.06900 | 0.32810 |
| 7K00 · 2,048 | 1.92982 | 1.96450 | 0.98234 | 0.99805 | 0.12671 | 0.03254 | 0.01156 | 0.00864 | 0.24950 |
| aSi · 2,048 | 2.28740 | 2.29581 | 0.99633 | 0.99994 | 0.02652 | 0.00579 | 0.00326 | 0.00311 | 0.31346 |
| 4V88 · 8,192 | 3.14670 | 3.46849 | 0.90718 | 0.99315 | 0.48795 | 0.07412 | 0.04168 | 0.02204 | 0.36313 |
| 7K00 · 8,192 | 5.39846 | 6.09981 | 0.88499 | 0.99236 | 0.96800 | 0.08462 | 0.06551 | 0.07823 | 0.32281 |
| aSi · 8,192 | 1.39473 | 1.42519 | 0.97863 | 0.89843 | 0.62907 | 0.22297 | 0.19037 | 0.12063 | 0.48324 |
| 4V88 · 32,768 | 24.32384 | 24.26047 | 1.00261 | 0.99614 | 2.07439 | 0.04267 | 0.05876 | 0.01298 | 0.26623 |
| 7K00 · 32,768 | 16.97938 | 16.89272 | 1.00513 | 0.99547 | 1.56768 | 0.04622 | 0.00660 | 0.02073 | 0.38234 |
| aSi · 32,768 | 11.29696 | 7.72227 | 1.46276 | 0.98765 | 3.83293 | 0.19652 | 0.11629 | 0.04234 | 0.48324 |
| 4V88 · 65,536 | 13.41010 | 11.36218 | 1.18017 | 0.99422 | 2.40780 | 0.09659 | 0.02414 | 0.07637 | 0.43716 |
| 7K00 · 65,536 | 19.64265 | 19.47071 | 1.00880 | 0.99971 | 0.62551 | 0.01599 | 0.02956 | 0.02500 | 0.28559 |
| aSi · 65,536 | 15.52695 | 14.17148 | 1.09554 | 0.97489 | 3.52252 | 0.11768 | 0.05393 | 0.05862 | 0.25447 |
| 7K00 · 142,090 | 9.89861 | 8.56218 | 1.15584 | 0.93914 | 3.48629 | 0.18843 | 0.09799 | 0.14280 | 0.47261 |

The group summaries use the same nine smaller and seven larger tests as the main results. Each entry is an arithmetic mean of the case diagnostics.

| Family | Small ratio | Small cosine | Small res | Large ratio | Large cosine | Large res |
| --- | ---: | ---: | ---: | ---: | ---: | ---: |
| SchurOp-v2-32 | 16.97989 | 0.10750 | 0.79837 | 55.59903 | -0.18389 | 0.95318 |
| SchurOp-v3-16 | 0.97809 | 0.98634 | 0.05698 | 1.13012 | 0.98389 | 0.10059 |
| SchurOp-v3-32 | 0.99495 | 0.99385 | 0.03707 | 1.01539 | 0.99194 | 0.05412 |
| SchurOp-v3-BF16 | 0.98038 | 0.98712 | 0.05648 | 1.12963 | 0.98243 | 0.10288 |
| SchurOp-v3-Det16 | 0.97809 | 0.98634 | 0.05698 | 1.13012 | 0.98389 | 0.10059 |
| DirectForce-v3-16 | 1.22976 | 0.86211 | 0.29728 | 1.25821 | 0.81176 | 0.36880 |
| TwoLevelNoMeso-v3-16 | 1.01487 | 0.99249 | 0.04127 | 1.01756 | 0.99343 | 0.05532 |

The two silicon cases illustrate different causes of a high residual in this decomposition. At 8,192 sites the mean ratio for v3-16 was close to one, yet the mean cosine was only 0.898. At 32,768 sites the cosine was close to one and the ratio increased to 1.463. The full 7K00 case had discrepancies in both. These measurements do not separate the physical screening tangent from changes in the discrete layout.

## Interpreting the controls

The matched two-level variant outperformed the three-tier 16-slot variant in mean potential and residual. It also improved both mean field errors over the seven large tests. Its 12 global pivots replace six global and six intermediate slots. Two configurations, the 32-slot and two-level variants, both have 12 global pivots and far lower scan errors than the variants with six. This pattern is consistent with sensitivity to the global representation. It cannot distinguish that effect from a change in the partition itself. The 50 Å projected mode enters the localized terms in every configuration.

The direct readout has the lowest computational cost among the six new variants on the scan. Its potential remains competitive with the energy variants. Its force error and displacement residual are much higher. The initial weights, loss and gradient paths through the output rule affect the subsequent optimized states. The observed difference does not imply a lower bound for all possible direct vector heads.

A discriminating follow-up would hold global capacity fixed while varying only the intermediate partition and include a separately trained version without the localized terms. A separate displacement study could compare fixed and rebuilt geometry and independently vary the screening tangent. Neither study was included in the matched six-family experiment. No test-set result was used to alter parameters, add fits or select a new checkpoint.

## Candidate counts and the cost of spatial localization

These descriptive counts use the observed coordinates after enrollment. Each input fingerprint matched its archived evaluation record. They come from the [canonical order and cell index](src/v3/geometry.py) prior to the 40 Å distance test, independently checked by summing occupancies of adjacent cubes. They require no new evaluation of the potential. For a cube $a$ of occupancy $n_a$, sum the occupancies of cubes $b$ with $\\|a-b\\|_\\infty\\le 1$. Multiply by $n_a$, sum over $a$ and subtract the number of sites. This counts directed candidates excluding the diagonal for one full application. At or below 4,096 sites the implementation uses one cell.

| Input | Sites | Cells | Directed candidates | Mean per row | Maximum per row | % of possible |
|---|---:|---:|---:|---:|---:|---:|
| aSi | 2,048 | 1 | 4,192,256 | 2,047.00 | 2,047 | 100.0000 |
| aSi | 4,096 | 1 | 16,773,120 | 4,095.00 | 4,095 | 100.0000 |
| aSi | 8,192 | 16 | 65,195,990 | 7,958.49 | 8,191 | 97.1615 |
| aSi | 32,768 | 32 | 795,485,672 | 24,276.30 | 29,202 | 74.0876 |
| aSi | 65,536 | 53 | 2,190,696,110 | 33,427.37 | 56,608 | 51.0069 |
| aSi | 262,144 | 170 | 13,258,236,650 | 50,576.16 | 84,252 | 19.2933 |
| 7K00 | 142,090 | 153 | 4,330,089,384 | 30,474.27 | 54,262 | 21.4473 |
| scan | 1,048,576 | 252 | 61,540,135,208 | 58,689.25 | 68,117 | 5.5970 |

The scan has about 61.54 billion directed candidates per full spatial application. This is 5.597% of all ordered off-diagonal site pairs. Many fail the distance test. A full forward or derivative computation uses more than one such application. A candidate count is neither a count of nonzero interactions nor a device operation count. The algorithm keeps ranges and indices, and streams candidates without saving that many entries.

This calculation explains why active memory can stay nearly constant across orders while time increases. At 8,192 silicon sites almost all ordered pairs still reach the distance test. Space usage alone would therefore be a poor measure of arithmetic sparsity. The count depends on cell placement and density. No complexity estimate linear in the site count holds uniformly for this implementation.
