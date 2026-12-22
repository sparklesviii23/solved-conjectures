(c) 2026 Vlad-Andrei Pomirleanu
# SchurOp v2 results on N2 screened electrostatics

**The four-layer operator improves force prediction on every held-out case relative to v1 at the same nominal slot count. Its advantage over PaiNN depends on size.** At 32 slots the mean relative force error fell from 0.91573 to 0.33737. Mean relative potential error fell from 0.59072 to 0.44552. PaiNN gave a lower relative force error than every v2 variant on all seven held-out cases with at least 32,768 sites. On the separate million-site scan every v2 force prediction was worse in relative norm than a zero field.

The million-site system did fit in memory. A 32-slot forward call took 3.107 s after 1.222 s of preparation. A supervised AdamW update took 16.510 s. The median peak device allocation was 0.259 GB. The combined process and device charge was 6.040 GB. The update was a timing experiment. The fitted states come from the original small-crop schedule.

[All 23 input tables](COMPARISONS.md) · [Individual measurements and digests](results/metrics.csv) · [Definitions](MATHEMATICS.md) · [Qualification](research.md) · [Figures in both themes](README.md#inspect-the-figures)

## Comparison contract

The comparison uses 13 model families and seeds 13, 29 and 53. Seven families use their existing checkpoints. The six new families use four interactions with extensive global sums, five radial scales, a 16-neighbor operator and a scalar and polar vector state. Each model has 750,657 trainable scalars. Each v2 prediction is a linear readout with no added reference solution, correction solver, learned control scalars or dense fallback.

Two details of the original files affect the interpretation.

- The original training mark and update sequence specify **24 training crops**. The requested count of 18 is inconsistent with those files. Keeping the original 24 and six validation crops preserved the exact schedule and exposure digests for every seed and new fit.
- The direct sums used binary64 for 1,222,260,773,466 ordered terms. The archives retain **binary32 target values** and binary64 digests. All scores use the same stored values. The unrounded arrays cannot be recovered from their digests. No reference was regenerated.

The [execution record](results/execution.json) accounts for 897 model, input and seed combinations. Of these, 813 yielded predictions and 84 exceeded the pair allocation policy. The 16 held-out cases contributed 564 predictions. The 12 sizes contributed 426 predictions. Five silicon inputs appear in both sets, so 177 predictions serve both comparisons. The 807 permitted timed updates use disposable states. The other six measurements contain only the forward evaluation of the two pair models at 4,096 sites.

The first two plates show [validation and accuracy](presentation/plates/plate_1_head_to_head_accuracy_light.pdf) and [the ablations](presentation/plates/plate_2_ablation_and_bugfix_attribution_light.pdf). Three-seed means are descriptive. Validation selected the states before the test comparisons. No seed, structure or extreme prediction was removed.

## Matched validation

The selection metric is the potential mean squared error plus twelve times the componentwise force mean squared error. The reported value is the average across the six validation examples at each seed's selected step. Lower values are better. The standard deviation describes the three selected values. The last column follows seed order 13, 29, 53.

| Model | 13 | 29 | 53 | Mean | Sample SD | Selected updates |
|---|---:|---:|---:|---:|---:|---:|
| Dense-TriMul | 0.031195 | 0.037402 | 0.037342 | 0.035313 | 0.003566 | 4000 / 3000 / 3750 |
| Pairmixer | 0.063246 | 0.045305 | 0.035458 | 0.048003 | 0.014089 | 4000 / 3750 / 2500 |
| PaiNN | 0.022280 | 0.022809 | 0.059186 | 0.034758 | 0.021156 | 3500 / 3000 / 250 |
| GeoLinAttn | 0.038568 | 0.036862 | 0.039486 | 0.038305 | 0.001332 | 3250 / 2000 / 2500 |
| Point-FNO-3D | 0.066594 | 0.062422 | 0.068363 | 0.065793 | 0.003050 | 500 / 1500 / 2750 |
| SchurOp-v1-16 | 0.067647 | 0.070964 | 0.078251 | 0.072287 | 0.005425 | 3500 / 750 / 500 |
| SchurOp-v1-32 | 0.062557 | 0.071826 | 0.066958 | 0.067114 | 0.004637 | 2250 / 750 / 2250 |
| SchurOp-v2-16 | 0.010933 | 0.010125 | 0.009704 | 0.010254 | 0.000625 | 3750 / 3750 / 3250 |
| SchurOp-v2-32 | 0.009113 | 0.006211 | 0.008704 | 0.008009 | 0.001571 | 3000 / 3750 / 4000 |
| SchurOp-v2-BF16 | 0.010593 | 0.013781 | 0.010089 | 0.011487 | 0.002002 | 3750 / 4000 / 2750 |
| SchurOp-v2-Det16 | 0.010460 | 0.007986 | 0.009226 | 0.009224 | 0.001237 | 2250 / 4000 / 3250 |
| Global-v2-16 | 0.010596 | 0.007569 | 0.008102 | 0.008756 | 0.001616 | 4000 / 3500 / 4000 |
| Random-v2-16 | 0.010988 | 0.010116 | 0.009357 | 0.010154 | 0.000816 | 3750 / 2750 / 2000 |

Relative to their same-width v1 counterparts, v2-16 and v2-32 reduced mean validation loss by 85.82% and 88.07%. V2-32 also reduced the loss by 76.96% relative to PaiNN. PaiNN's seed 53 selected a much earlier checkpoint than its other seeds. Its higher loss at that seed contributes to the difference between the two means. No seed was removed.

The 16-slot result does not establish a general advantage for Morton leaves. With all 16 pivots global, validation loss was 14.61% lower than with 12 global and four local pivots. Random leaves reduced the mean by 0.97%. BF16 increased it by 12.03% and Det16 reduced it by 10.05%. These are comparisons of separately fitted states. They do not measure rounding error in a fixed state.

The 18 new fits completed 72,000 updates with 678.92 seconds in their measured update intervals. The total excludes preparation, validation, process startup and evaluation. The original 36 fits were loaded in place. The other five prior validation means were 0.072249 for BF16-16, 0.072287 for Standard-16, 0.072287 for Fast-16, 0.077736 for Global-16 and 0.081756 for Random-16. These five serve only as historical context.

## Held-out evaluation

Each entry is the arithmetic mean of the three seed scores, then the arithmetic mean over the indicated cases. All cases get equal weight. A relative error of one is the error of the zero prediction when the reference norm is positive. Force cosine is the mean of the per-site cosines. Larger values are better only in that column. The residual is the finite-difference energy and force check. Bold marks the best unrounded value in each column. The comparison does not imply statistical significance.

### Six cases shared by all families

Each of 7K00, 4V88 and amorphous silicon contributes one 512-site and one 2,048-site case.

| Model | u rel. | F rel. | MAE | Cosine | RMSD | Residual |
|---|---:|---:|---:|---:|---:|---:|
| Dense-TriMul | 0.30370 | 0.61479 | 0.01816 | 0.65373 | 0.04480 | 0.90010 |
| Pairmixer | 0.48347 | 0.62931 | 0.01854 | 0.64552 | 0.04538 | 0.93233 |
| PaiNN | 0.40570 | 0.34865 | 0.01100 | 0.83405 | 0.02631 | 0.79212 |
| GeoLinAttn | 0.38705 | 0.66545 | 0.01993 | 0.60330 | 0.04835 | 0.90606 |
| Point-FNO-3D | 0.54996 | 0.83114 | 0.02573 | 0.45802 | 0.06139 | 0.92019 |
| SchurOp-v1-16 | 0.58321 | 0.95181 | 0.02903 | 0.20236 | 0.07220 | 0.96219 |
| SchurOp-v1-32 | 0.52555 | 0.93003 | 0.02795 | 0.35050 | 0.06805 | 0.97071 |
| SchurOp-v2-16 | 0.17585 | **0.18866** | **0.00575** | 0.92672 | **0.01429** | 0.67615 |
| SchurOp-v2-32 | **0.16880** | 0.19116 | 0.00577 | 0.92754 | 0.01442 | 0.74160 |
| SchurOp-v2-BF16 | 0.19848 | 0.20891 | 0.00633 | 0.92484 | 0.01593 | 0.73017 |
| SchurOp-v2-Det16 | 0.19271 | 0.19527 | 0.00591 | **0.93104** | 0.01490 | 0.64917 |
| Global-v2-16 | 0.21646 | 0.19940 | 0.00605 | 0.93074 | 0.01523 | **0.63758** |
| Random-v2-16 | 0.21490 | 0.20972 | 0.00640 | 0.92461 | 0.01609 | 0.71451 |

V2-32 has the lowest mean potential error, 0.16880 against 0.30370 for Dense-TriMul. V2-16 has the lowest force error, 0.18866 against 0.34865 for PaiNN. Compared with v2-16, Det16 has better mean force direction and a lower conservation residual. It also has larger potential and force errors.

### Sixteen cases at full test coverage

This table includes the six small cases. Each of the same three structures also contributes 8,192, 32,768 and 65,536 sites. The last case is the full 142,090-site 7K00 structure. The heap policy excludes Dense-TriMul and Pairmixer above their limits. The million-site scan is outside this table.

| Model | u rel. | F rel. | MAE | Cosine | RMSD | Residual |
|---|---:|---:|---:|---:|---:|---:|
| PaiNN | 0.47142 | 0.35554 | 0.01170 | **0.82806** | 0.02821 | 0.84300 |
| GeoLinAttn | 0.47528 | 0.67213 | 0.02117 | 0.58892 | 0.05161 | 0.91386 |
| Point-FNO-3D | 0.73562 | 0.99396 | 0.03375 | 0.30294 | 0.07921 | 0.92701 |
| SchurOp-v1-16 | 0.63315 | 0.94447 | 0.03025 | 0.20190 | 0.07542 | 0.97269 |
| SchurOp-v1-32 | 0.59072 | 0.91573 | 0.02901 | 0.34748 | 0.07092 | 0.96812 |
| SchurOp-v2-16 | 0.61198 | **0.33706** | 0.01151 | 0.81791 | 0.02706 | 0.81818 |
| SchurOp-v2-32 | **0.44552** | 0.33737 | **0.01123** | 0.81262 | **0.02637** | 0.86610 |
| SchurOp-v2-BF16 | 0.60127 | 0.34660 | 0.01178 | 0.82315 | 0.02797 | 0.81613 |
| SchurOp-v2-Det16 | 0.47178 | 0.35893 | 0.01234 | 0.80618 | 0.02863 | 0.81809 |
| Global-v2-16 | 0.58282 | 0.39091 | 0.01357 | 0.78681 | 0.03134 | **0.79026** |
| Random-v2-16 | 0.50254 | 0.35190 | 0.01202 | 0.81232 | 0.02805 | 0.81725 |

V2-32 has the lowest mean potential error, force MAE and force RMSD. V2-16 has the lowest mean relative force error. The difference between the two relative force errors is only 0.00031. PaiNN has the best force direction. Its conservation residual is lower than that of v2-32, although Global-v2-16 has the lowest overall residual. Even the lowest mean residual is 0.79026. These direct vector estimates do not show close agreement with an energy gradient.

At 16 slots the global-only variant has lower potential error and a better conservation score than v2-16. The Morton variant has lower force error and higher force cosine. Random leaves also improve mean potential error over Morton leaves while increasing force error. The trace reduction from local pivots therefore does not guarantee better scores in every metric. The v1-to-v2 comparison changes multiple parts of the model together.

### Matched changes in relative error

For each pair the change is 100 times one minus the ratio of the two unrounded mean errors. Positive values denote error reduction. The counts give the number of cases on which the v2 member had the smaller error after averaging the three seeds. The dense comparisons use six cases. All others use 16.

| V2 model | Compared with | Potential change | Cases | Force change | Cases |
|---|---|---:|---:|---:|---:|
| v2-16 | v1-16 | +3.34% | 9/16 | +64.31% | 16/16 |
| v2-32 | v1-32 | +24.58% | 11/16 | +63.16% | 16/16 |
| v2-16 | PaiNN | −29.82% | 9/16 | +5.20% | 9/16 |
| v2-32 | PaiNN | +5.49% | 10/16 | +5.11% | 8/16 |
| v2-16 | GeoLinAttn | −28.76% | 9/16 | +49.85% | 16/16 |
| v2-32 | GeoLinAttn | +6.26% | 10/16 | +49.81% | 16/16 |
| v2-16 | Dense-TriMul | +42.10% | 6/6 | +69.31% | 6/6 |
| v2-32 | Dense-TriMul | +44.42% | 6/6 | +68.91% | 6/6 |

### Where the relative ranking changes

The next table separates the nine cases through 8,192 sites from the seven starting at 32,768. This split describes the observed reversal. It is not a fitted cutoff or a new selection rule. The columns give the relative potential error, relative force error and force cosine.

| Model | u ≤8,192 | F ≤8,192 | cos ≤8,192 | u ≥32,768 | F ≥32,768 | cos ≥32,768 |
|---|---:|---:|---:|---:|---:|---:|
| PaiNN | 0.41709 | 0.34976 | 0.83108 | 0.54127 | 0.36297 | 0.82417 |
| GeoLinAttn | 0.41294 | 0.67016 | 0.59618 | 0.55543 | 0.67466 | 0.57960 |
| Point-FNO-3D | 0.59952 | 0.85724 | 0.42669 | 0.91060 | 1.16975 | 0.14383 |
| SchurOp-v1-16 | 0.59707 | 0.95040 | 0.20187 | 0.67954 | 0.93684 | 0.20194 |
| SchurOp-v1-32 | 0.55036 | 0.92650 | 0.34881 | 0.64260 | 0.90189 | 0.34578 |
| SchurOp-v2-16 | 0.22760 | 0.21533 | 0.90957 | 1.10619 | 0.49357 | 0.70008 |
| SchurOp-v2-32 | 0.24168 | 0.22847 | 0.89773 | 0.70760 | 0.47738 | 0.70320 |
| SchurOp-v2-BF16 | 0.26488 | 0.24076 | 0.89958 | 1.03376 | 0.48269 | 0.72489 |
| SchurOp-v2-Det16 | 0.25787 | 0.24209 | 0.89192 | 0.74680 | 0.50915 | 0.69596 |
| Global-v2-16 | 0.27867 | 0.24403 | 0.89382 | 0.97387 | 0.57976 | 0.64923 |
| Random-v2-16 | 0.27126 | 0.24025 | 0.90331 | 0.79989 | 0.49545 | 0.69532 |

A v2 model has the smallest relative force error on each of the first nine cases. PaiNN has the smallest relative force error, MAE and RMSD and the highest cosine on each of the last seven. It also has the smallest large-case mean potential error. The strongest 32-slot aggregate therefore does not imply reliable extrapolation to large structures. V2-16's potential error exceeds one on average in the large group.

### How much the seed matters

The following columns average each seed over all 16 test cases before combining seeds. The two sets of columns give relative errors.

| Model | u 13 | u 29 | u 53 | F 13 | F 29 | F 53 |
|---|---:|---:|---:|---:|---:|---:|
| PaiNN | 0.41706 | 0.43115 | 0.56605 | 0.26162 | 0.25830 | 0.54669 |
| GeoLinAttn | 0.48350 | 0.48225 | 0.46009 | 0.67245 | 0.65791 | 0.68603 |
| Point-FNO-3D | 0.70101 | 0.75541 | 0.75043 | 1.07210 | 0.97244 | 0.93735 |
| SchurOp-v1-16 | 0.62232 | 0.65069 | 0.62645 | 0.76869 | 1.03138 | 1.03334 |
| SchurOp-v1-32 | 0.58563 | 0.60562 | 0.58090 | 0.91189 | 1.02534 | 0.80996 |
| SchurOp-v2-16 | 0.67699 | 0.39899 | 0.75997 | 0.31402 | 0.33397 | 0.36319 |
| SchurOp-v2-32 | 0.40302 | 0.37951 | 0.55403 | 0.34886 | 0.33241 | 0.33085 |
| SchurOp-v2-BF16 | 0.41851 | 0.92952 | 0.45577 | 0.29806 | 0.41234 | 0.32941 |
| SchurOp-v2-Det16 | 0.47466 | 0.43531 | 0.50536 | 0.34842 | 0.38382 | 0.34455 |
| Global-v2-16 | 0.43480 | 0.67265 | 0.64100 | 0.33359 | 0.44448 | 0.39466 |
| Random-v2-16 | 0.43957 | 0.59364 | 0.47440 | 0.32531 | 0.32384 | 0.40654 |

V2-32 reduces potential error relative to PaiNN at all three seeds. The force comparison depends on seed 53. PaiNN's lower force errors at seeds 13 and 29 are offset by its much larger error at seed 53. Using all three preselected seeds prevents that result from being hidden. V2-32 has a narrower observed spread in force error, but three seeds give little information about the tails of the distribution.

## Full 7K00 and the million-site scan

The [field maps](presentation/plates/plate_4_ribosome_and_million_site_fields_light.pdf) use seed 13 and average sites within projected cells. The tables below use all three seeds in the first five numeric columns. The last three columns report relative force error separately for each seed. The maps share fixed color limits within each structure. Values beyond those limits use the endpoint color. The tables use the original predictions.

### 7K00 at 142,090 sites

| Model | u rel. | F rel. | MAE | Cosine | RMSD | F 13 | F 29 | F 53 |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| PaiNN | 0.50475 | 0.32774 | 0.01333 | 0.84940 | 0.03252 | 0.238 | 0.237 | 0.508 |
| GeoLinAttn | 0.49803 | 0.57299 | 0.02293 | 0.65325 | 0.05686 | 0.561 | 0.584 | 0.574 |
| Point-FNO-3D | 0.96458 | 1.27799 | 0.05507 | 0.04802 | 0.12682 | 1.143 | 1.317 | 1.375 |
| SchurOp-v1-16 | 0.63400 | 0.88391 | 0.03432 | 0.23448 | 0.08771 | 0.640 | 1.005 | 1.007 |
| SchurOp-v1-32 | 0.59690 | 0.78997 | 0.03103 | 0.40379 | 0.07839 | 0.711 | 1.005 | 0.654 |
| SchurOp-v2-16 | 1.34606 | 0.53085 | 0.02294 | 0.67932 | 0.05268 | 0.465 | 0.526 | 0.601 |
| SchurOp-v2-32 | 0.80566 | 0.41650 | 0.01785 | 0.73569 | 0.04133 | 0.459 | 0.356 | 0.434 |
| SchurOp-v2-BF16 | 1.27283 | 0.51488 | 0.02193 | 0.71797 | 0.05109 | 0.338 | 0.848 | 0.359 |
| SchurOp-v2-Det16 | 0.82603 | 0.51216 | 0.02159 | 0.73143 | 0.05082 | 0.593 | 0.430 | 0.513 |
| Global-v2-16 | 1.18871 | 0.62114 | 0.02707 | 0.62390 | 0.06164 | 0.392 | 0.906 | 0.566 |
| Random-v2-16 | 1.18527 | 0.52245 | 0.02285 | 0.66927 | 0.05184 | 0.414 | 0.554 | 0.599 |

GeoLinAttn has the lowest potential error at 0.49803. PaiNN has the lowest force error at 0.32774 and the best direction at 0.84940. V2-32 improves the force error to 0.41650 from 0.78997 for v1-32, but the potential error increases from 0.59690 to 0.80566. GeoLinAttn also has the smallest potential error on 4V88 at 65,536 sites. See [the case tables](COMPARISONS.md) for all metric leaders.

### Scan at 1,048,576 sites

| Model | u rel. | F rel. | MAE | Cosine | RMSD | F 13 | F 29 | F 53 |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| PaiNN | 0.98646 | 1.00865 | 0.25261 | 0.08157 | 0.72761 | 1.001 | 1.027 | 0.998 |
| GeoLinAttn | 0.93251 | 1.00326 | 0.25103 | 0.03358 | 0.72372 | 1.006 | 1.002 | 1.002 |
| Point-FNO-3D | 0.99457 | 1.01129 | 0.25353 | 0.00680 | 0.72951 | 1.005 | 1.013 | 1.016 |
| SchurOp-v1-16 | 0.90452 | 0.99719 | 0.24743 | 0.03551 | 0.71934 | 0.987 | 1.003 | 1.002 |
| SchurOp-v1-32 | 0.88916 | 1.00377 | 0.24976 | 0.02804 | 0.72408 | 0.992 | 1.004 | 1.016 |
| SchurOp-v2-16 | 0.80374 | 3.42250 | 0.49825 | 0.52064 | 2.46888 | 1.274 | 4.943 | 4.050 |
| SchurOp-v2-32 | 0.85600 | 2.23848 | 0.53284 | 0.43967 | 1.61477 | 1.205 | 3.015 | 2.495 |
| SchurOp-v2-BF16 | 0.79830 | 1.91988 | 0.35449 | 0.54052 | 1.38494 | 1.605 | 1.321 | 2.833 |
| SchurOp-v2-Det16 | 0.83732 | 7.12987 | 0.53431 | 0.51917 | 5.14326 | 2.022 | 2.363 | 17.005 |
| Global-v2-16 | 1.09089 | 4.47390 | 0.72051 | 0.42669 | 3.22733 | 4.690 | 4.140 | 4.592 |
| Random-v2-16 | 0.85974 | 2.82616 | 0.48312 | 0.45850 | 2.03870 | 2.423 | 2.005 | 4.050 |

BF16 has the smallest potential error and the highest force cosine on the scan. V1-16 has the smallest relative force error, MAE and RMSD. Its mean force error of 0.99719 is close to the zero-field value. Each of the 18 new states has a relative force error above one. The Det16 seed-53 error is 17.00507. The large value remains in all summaries. Repeatability is a separate property from accuracy.

### Short-distance diagnostic

After scoring, an independent nearest-neighbor query on the original positions was compared with the saved seed-13 fields. It used the nearest other site and Euclidean distance. The reference length 0.4 is the square root of the softening constant 0.16. This analysis changed no weights or predictions.

| Input | Minimum distance | Median distance | Sites below 0.4 | Fraction |
|---|---:|---:|---:|---:|
| 7K00 | 1.19281 | 1.41116 | 0 / 142,090 | 0.00% |
| Scan | 0.04421 | 0.34311 | 1,027,481 / 1,048,576 | 97.99% |

For v2-32 on the scan the sites below 0.4 account for 99.674% of the squared force error and 98.722% of the squared reference force. Their relative error is 1.21094. The 21,040 sites with nearest distance from 0.4 up to 1 have a relative error of 0.60862. Because most of the reference magnitude also lies in the first group, the concentration of error alone gives limited evidence about the mechanism.

At seed 13 the ratio of predicted to reference force norm is 1.68737 for v2-32, 0.12501 for v1-16 and 0.25455 for PaiNN. For v2-32 the cosine between the two complete flattened fields is 0.70964. This global cosine differs from the mean of per-site cosines. The relative error follows from the norm ratio $r$ and the global cosine $c$ as $\sqrt{1+r^2-2rc}=1.20514$. The model overestimates the field norm while retaining some directional information. The very short spacings make the inverse-distance and inverse-square filters a plausible source of error under a softened reference law. The measurements do not identify a cause.

## Computational cost

The [scaling plate](presentation/plates/plate_3_million_site_scaling_and_memory_light.pdf) uses amorphous silicon through 262,144 sites and the scan at 1,048,576. The last two points change the input distribution as well as size. Even on the largest silicon input, PaiNN has smaller relative errors in both potential and force, 0.6302 and 0.4309, than v2-32, 1.0500 and 0.8052.

### Million-site measurements

The times are in seconds. Preparation is shared over three seeds. Forward and step times are medians of synchronized calls. A step includes a new forward evaluation, the supervised loss, backpropagation, clipping and AdamW. The timers exclude preparation, scoring, energy probes and optimizer construction. A timed step cannot affect the saved states.

For each seed the memory columns first take the higher of the forward and step peaks. Active is the median device allocation in decimal GB. Combined is the median of the process resident high-water charge plus current device allocations and cache. The last column gives the highest combined step charge over the seeds. On unified memory the combined calculation can count the same physical page twice.

| Model | Prep s | Forward s | Step s | Active GB | Combined GB | Max step GB |
|---|---:|---:|---:|---:|---:|---:|
| PaiNN | 1.725 | 29.468 | 107.021 | 2.341 | 4.225 | 4.225 |
| GeoLinAttn | 2.783 | 8.019 | 27.767 | 1.096 | 5.928 | 5.930 |
| Point-FNO-3D | 1.958 | 4.830 | 12.216 | 0.833 | 4.064 | 4.128 |
| SchurOp-v1-16 | 2.643 | 1.913 | 9.115 | 2.011 | 5.095 | 5.121 |
| SchurOp-v1-32 | 3.177 | 2.055 | 9.530 | 2.011 | 5.093 | 5.120 |
| SchurOp-v2-16 | 0.986 | 3.002 | 16.456 | 0.257 | 5.092 | 5.107 |
| SchurOp-v2-32 | 1.222 | 3.107 | 16.510 | 0.259 | 6.040 | 6.040 |
| SchurOp-v2-BF16 | 0.983 | 3.438 | 18.619 | 0.305 | 4.831 | 4.842 |
| SchurOp-v2-Det16 | 1.009 | 2.982 | 24.179 | 0.470 | 4.917 | 4.947 |
| Global-v2-16 | 1.031 | 3.518 | 16.993 | 0.250 | 5.063 | 5.063 |
| Random-v2-16 | 1.797 | 5.734 | 22.484 | 0.257 | 4.932 | 4.962 |

For v2-32 the forward alone reached a median 0.099 GB active and 5.875 GB combined. The 1.297 GB host layout and the compact per-layer states explain why active device memory by itself understates the required capacity. The largest v2-32 combined worker charge at this size was 6,040,281,852 bytes. No new variant exceeded 0.471 GB of active memory during a million-site update.

V1-16 is fastest for the fixed-geometry forward and step. Point-FNO-3D also has a faster step than v2-16. PaiNN is much slower at this size, yet it has a lower combined charge than v2-16. The v2-16 update takes 15.38% of the time of the PaiNN update. These values apply to the stated implementations on the same local M4 Pro.

The first GeoLinAttn worker stopped before an update when the memory guard rejected a reservation. The unchanged worker completed with a different host allocation policy. The [operating record](handoff.md#recorded-allocation-retry) lists the settings and measured peak. Its timing comparison is conditional on those settings.

### Cost relative to the original single-site trunk

The table gives milliseconds and ratios of v2 to v1 at the same nominal slot count. V1 counts selected neighbors among its slots. V2 uses a separate neighbor pass. The [operator comparison](research.md#what-changed-in-the-operator) gives both allocations. A ratio above one means v2 took longer. Every row uses the same input for both versions. The measurements compare whole implementations. They cannot isolate the time of a single contraction.

| Sites | v1-16 fwd | v2-16 fwd | × | v1-16 step | v2-16 step | × | v1-32 fwd | v2-32 fwd | × | v1-32 step | v2-32 step | × |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| 256 | 2.22 | 4.19 | 1.89 | 6.56 | 12.81 | 1.95 | 2.75 | 4.07 | 1.48 | 6.07 | 13.58 | 2.24 |
| 512 | 2.98 | 2.75 | 0.92 | 8.17 | 8.95 | 1.10 | 2.65 | 3.56 | 1.34 | 7.87 | 10.38 | 1.32 |
| 1,024 | 2.88 | 2.68 | 0.93 | 11.26 | 9.83 | 0.87 | 3.20 | 2.78 | 0.87 | 10.48 | 10.92 | 1.04 |
| 2,048 | 5.40 | 4.03 | 0.75 | 21.17 | 15.96 | 0.75 | 5.22 | 4.42 | 0.85 | 19.92 | 16.53 | 0.83 |
| 4,096 | 8.74 | 25.05 | 2.87 | 37.10 | 66.90 | 1.80 | 8.93 | 24.02 | 2.69 | 37.43 | 70.52 | 1.88 |
| 8,192 | 16.58 | 26.71 | 1.61 | 71.17 | 122.79 | 1.73 | 16.93 | 28.68 | 1.69 | 71.30 | 124.93 | 1.75 |
| 16,384 | 31.49 | 54.75 | 1.74 | 140.76 | 246.94 | 1.75 | 31.58 | 55.49 | 1.76 | 141.95 | 252.53 | 1.78 |
| 32,768 | 61.63 | 103.26 | 1.68 | 279.95 | 494.23 | 1.77 | 62.70 | 112.95 | 1.80 | 291.11 | 502.74 | 1.73 |
| 65,536 | 119.47 | 202.12 | 1.69 | 561.01 | 984.24 | 1.75 | 125.57 | 211.75 | 1.69 | 593.78 | 1000.47 | 1.68 |
| 131,072 | 261.19 | 396.14 | 1.52 | 1208.90 | 1946.69 | 1.61 | 251.54 | 421.17 | 1.67 | 1166.74 | 1990.43 | 1.71 |
| 262,144 | 533.51 | 771.44 | 1.45 | 2358.64 | 3861.72 | 1.64 | 500.12 | 919.11 | 1.84 | 2334.42 | 4177.28 | 1.79 |
| 1,048,576 | 1912.60 | 3001.68 | 1.57 | 9114.83 | 16456.05 | 1.81 | 2054.97 | 3106.99 | 1.51 | 9530.48 | 16510.33 | 1.73 |

On the million-site scan the 16-slot forward took 56.94% longer and its step took 80.54% longer. At 32 slots the increases were 51.19% and 73.24%. When each call requires a fresh graph, preparation plus forward fell from 4.556 to 3.987 s at 16 slots and from 5.232 to 4.329 s at 32 slots. Preparation is specific to the implementation. A repeated forward on a fixed graph cannot claim that saving.

The transition above 2,048 sites changes execution from one slab to a tiled sweep. The first tiled point has higher overhead. At smaller sizes a single call is sensitive to dispatch and compilation. Each seed has one measurement. The three observations do not constitute a steady-state throughput distribution.

### Arithmetic and ordering

Relative to v2-16 on the scan, BF16 increased the median forward time by 14.52% and the median step time by 13.14%. The hidden products use reduced precision while the main reductions and master state use FP32. That choice provided no speed advantage in these measurements.

Det16 took 0.67% less forward time and 46.93% more step time than v2-16. The preparation plus forward difference is only 0.08%. The small forward difference is not evidence of a speed advantage. The cost of the fixed-grid gradient accumulation is visible in the step time and in the active allocation. The numerical tests and replay check different properties. Width tests compare computations with different tile boundaries. Replay checks predictions from the same fitted states.

Increasing the pivot count from 16 to 32 raised the median forward time by 3.51% and the step time by 0.33%. The combined charge rose by 18.63%. The random partition also cost more time than the spatial partition, with a 5.734 s forward and a 22.484 s step. Its lower mean potential error on the 16-case suite comes with higher mean force error.

### Pair capacity

The Metal heap budget is 7,999,995,904 bytes. Each forward limit was checked by allocating the required buffers at that order and testing its successor. The lower-precision limits describe storage. The reused Dense-TriMul and Pairmixer scores use FP32.

| Pair model | FP32 forward | BF16 forward | FP16 forward | FP32 step |
|---|---:|---:|---:|---:|
| Dense-TriMul | 4,392 | 6,280 | 6,280 | 2,728 |
| Pairmixer | 5,336 | 7,648 | 7,648 | 2,728 |

The [heap records](results/phase1/capacity.json) give the native allocation checks. Each excluded combination has its own [table row](results/metrics.csv). The per-input records also give required bytes, policy and limits. Exclusions have no imputed time or score.

## Replay and integrity

The [replay record](results/reproduction.json) covers all 813 eligible predictions, 4,629 individual scores and 1,692 directional probes. No training was repeated. The maximum relative score difference was zero. There were 0 changed array digests overall and 0 among the 69 Det16 predictions. The Det16 seed-53 scan force error reproduced at 17.005066. This establishes repeatability of a large error.

The [source enrollment](results/code_lock/sha256_before_runs.txt) covers 66 files and still has SHA-256 `20bde1a9c37d328442efee7fb5a337c26d843e4f8e48ce413a11f336d315ae2b`. The final comparison of the 12 read-only trees with [the initial inventory](protocol/custody.json) found no additions, deletions or changes to file bytes or link targets. The 53 reference inputs and 36 prior fitted states remained in place.

| Phase | Highest combined worker charge in GB |
|---|---:|
| Qualification, including pair heap checks | 8.0806 |
| New fits | 0.9050 |
| Timed evaluation | 7.8357 |
| Replay | 7.8184 |

The stop threshold was 8.925 GB. The largest recorded workspace charge through replay was 130.36 MB and the lowest recorded free space was 7.303 GiB. The limits were 400 MB and 6.5 GiB. The offline records show zero network requests and zero external charges. The [operating notes](handoff.md) describe the checks, the stopped allocation attempt and the figure inspection.

## Conclusion

The new operator substantially reduces the force error of its predecessor. Its best mean potential error on the 16 cases comes from 32 slots. For force error the difference between 16 and 32 slots is small relative to the differences between structures and seeds. PaiNN remains stronger on large held-out forces. Large energy consistency residuals and the failure of every v2 state on the scan preclude a claim of reliable force prediction across the full size range. The million-site result establishes bounded execution of the specified computations on this machine.
