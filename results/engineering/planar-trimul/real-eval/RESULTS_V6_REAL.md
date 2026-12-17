# PlanarTriMul v6 on frozen Nucleo v1.0.4

© 2026 Vlad-Andrei Pomirleanu. All rights reserved where applicable.

## Decisions

| Question | Decision | Evidence |
|---|---|---|
| Zero-regression folding | **NO-GO** | The reverse schedule met the 0.50 Å mean target. Five of 30 draws gained clashes. |
| FP16 stack finiteness | **GO for finiteness only** | All 11 DC replays remained finite without external rescaling. Ten unmodified replays failed. |
| Dense stack accuracy | **NO-GO** | Three A100 comparisons exceeded 100% relative error. Finite output does not establish accuracy. |
| Split softmax accuracy | **NO-GO** | Some approximate normalization denominators became nonpositive. The combined run produced 144 chain breaks and eight ring crossings. |
| Split softmax CUDA speed | **NO-GO** | The shared-key slope was 1.9645. Flash was faster at every measured size. |

At leaf size 32, the first-recycle rank-12 baseline reproduced the prior 19.424% error.
Eight groups reduced the error to 16.859%.
DC separation and grouped balancing reduced it to 14.418%.
Promotion at block 24 with α = 2 reduced it to 8.890%.
The late-block error fell from 27.956% to 11.665%.

The reverse schedule gave the lowest mean C1′ RMSD against stock at 0.099166 Å.
It had no chain breaks or ring crossings.
On 9YN7 draw 0, RMSD fell from 8.810 Å to 1.035 Å.
On 9K9G, mean RMSD against stock was 0.281428 Å.
The uniform rank-16 arm with links produced a ring crossing on 9K9G draw 0.

Promotion left no far-field blocks on four targets.
Two of these targets already had no far-field blocks before promotion.
The six-target result therefore overstates the evidence for retention under sustained compression.


## Full-rank control

The 10ZT control used rank 32, leaf size 32, and all 100 attention keys.
The first three trials passed the isolated updates and structural comparison.
Their maximum pair errors exceeded 0.0001.
The successful run used deterministic PyTorch operations and the original projection and chunk order.
The test did not isolate the source of the earlier discrepancies.

The full-rank code uses identity projectors.
It recombines the DC terms in FP64 before the FP32 matrix product.
The all-key code computes the full softmax and omits the empty complement.
These specializations test integration. They do not measure truncated accuracy.

The [gate](results/v6_gate.json) recorded 1920 products and 960 attention calls.
Maximum FP32 errors were 0.0 outgoing, 0.0 incoming, and 0.0 across ten final pair tensors.
The initial noise hashes matched. USalign returned TM-score 1.00000.

## Single-block update error

The first recycle supplies the frozen inputs.
The metric divides the Frobenius norm of the update difference by the dense update norm.
It includes the output normalization, projection, and gate.
Each target and direction has equal weight.
The audit excludes targets without far-field blocks.

G1 and G8 use pooled self-Gramian bases within one or eight channel groups.
Hankel separates global row and column means and preserves their cross terms.
Each inner leaf uses the complete grouped Gram matrices.
The SVD of the product of their square-root factors determines dual projections.
The two outer bases use grouped self-Gramians.
This implementation balances each leaf. It does not truncate the entire product to one global rank.

The link variants select unordered leaf pairs by summed residual energy in both directions of the leaf graph.
Each multiplication direction maintains a separate mask.
The selection promotes up to αM pairs at the specified block and fits the bases again.
The mask remains fixed for the rest of the recycle.
These links use activation residuals. The algorithm does not observe native coordinates.

All errors use percent. A positive drop indicates improvement over G1 in percentage points.

| Leaf | Rank | Method | RNAs | 0–23 | 24–47 | All | Early drop | Late drop |
|---|---|---|---|---|---|---|---|---|
| 32 | 12 | g1 | 5 | 10.8911 | 27.9562 | 19.4236 | 0.0000 | 0.0000 |
| 32 | 12 | g8 | 5 | 8.2778 | 25.4401 | 16.8590 | 2.6133 | 2.5161 |
| 32 | 12 | hankel | 5 | 6.1158 | 22.7202 | 14.4180 | 4.7752 | 5.2361 |
| 32 | 12 | w20_1 | 5 | 4.9808 | 16.0004 | 10.4906 | 5.9102 | 11.9559 |
| 32 | 12 | w20_2 | 5 | 4.3603 | 12.0895 | 8.2249 | 6.5307 | 15.8667 |
| 32 | 12 | w24_1 | 5 | 6.1158 | 15.5626 | 10.8392 | 4.7752 | 12.3936 |
| 32 | 12 | w24_2 | 5 | 6.1158 | 11.6648 | 8.8903 | 4.7752 | 16.2915 |
| 32 | 16 | g1 | 5 | 7.8044 | 21.6502 | 14.7273 | 0.0000 | 0.0000 |
| 32 | 16 | g8 | 5 | 5.7674 | 19.5598 | 12.6636 | 2.0371 | 2.0904 |
| 32 | 16 | hankel | 5 | 4.4324 | 17.6533 | 11.0428 | 3.3721 | 3.9968 |
| 32 | 16 | w20_1 | 5 | 3.5740 | 12.5701 | 8.0720 | 4.2304 | 9.0801 |
| 32 | 16 | w20_2 | 5 | 3.0850 | 9.5819 | 6.3334 | 4.7195 | 12.0682 |
| 32 | 16 | w24_1 | 5 | 4.4324 | 12.2298 | 8.3311 | 3.3721 | 9.4203 |
| 32 | 16 | w24_2 | 5 | 4.4324 | 9.2198 | 6.8261 | 3.3721 | 12.4304 |
| 32 | 24 | g1 | 5 | 3.4184 | 11.2066 | 7.3125 | 0.0000 | 0.0000 |
| 32 | 24 | g8 | 5 | 2.4677 | 9.9770 | 6.2223 | 0.9507 | 1.2296 |
| 32 | 24 | hankel | 5 | 1.9793 | 9.1018 | 5.5405 | 1.4391 | 2.1048 |
| 32 | 24 | w20_1 | 5 | 1.6143 | 6.8841 | 4.2492 | 1.8042 | 4.3225 |
| 32 | 24 | w20_2 | 5 | 1.3555 | 5.2111 | 3.2833 | 2.0629 | 5.9954 |
| 32 | 24 | w24_1 | 5 | 1.9793 | 6.6499 | 4.3146 | 1.4391 | 4.5567 |
| 32 | 24 | w24_2 | 5 | 1.9793 | 5.0557 | 3.5175 | 1.4391 | 6.1509 |
| 64 | 12 | g1 | 4 | 9.6387 | 29.5973 | 19.6180 | 0.0000 | 0.0000 |
| 64 | 12 | g8 | 4 | 7.3595 | 26.9469 | 17.1532 | 2.2792 | 2.6504 |
| 64 | 12 | hankel | 4 | 5.3998 | 23.8143 | 14.6071 | 4.2389 | 5.7830 |
| 64 | 12 | w20_1 | 4 | 3.8332 | 12.0585 | 7.9458 | 5.8055 | 17.5388 |
| 64 | 12 | w20_2 | 4 | 3.2215 | 7.5430 | 5.3822 | 6.4172 | 22.0543 |
| 64 | 12 | w24_1 | 4 | 5.3998 | 11.6394 | 8.5196 | 4.2389 | 17.9580 |
| 64 | 12 | w24_2 | 4 | 5.3998 | 7.1604 | 6.2801 | 4.2389 | 22.4369 |
| 64 | 16 | g1 | 4 | 7.8545 | 25.8916 | 16.8730 | 0.0000 | 0.0000 |
| 64 | 16 | g8 | 4 | 5.8473 | 23.4151 | 14.6312 | 2.0071 | 2.4765 |
| 64 | 16 | hankel | 4 | 4.4606 | 20.9395 | 12.7001 | 3.3939 | 4.9521 |
| 64 | 16 | w20_1 | 4 | 3.1040 | 10.6437 | 6.8738 | 4.7505 | 15.2479 |
| 64 | 16 | w20_2 | 4 | 2.5579 | 6.6582 | 4.6081 | 5.2966 | 19.2334 |
| 64 | 16 | w24_1 | 4 | 4.4606 | 10.3859 | 7.4233 | 3.3939 | 15.5057 |
| 64 | 16 | w24_2 | 4 | 4.4606 | 6.3788 | 5.4197 | 3.3939 | 19.5128 |
| 64 | 24 | g1 | 4 | 5.5303 | 20.2576 | 12.8940 | 0.0000 | 0.0000 |
| 64 | 24 | g8 | 4 | 3.9812 | 18.0854 | 11.0333 | 1.5491 | 2.1722 |
| 64 | 24 | hankel | 4 | 3.1821 | 16.3971 | 9.7896 | 2.3482 | 3.8605 |
| 64 | 24 | w20_1 | 4 | 2.1578 | 8.7561 | 5.4570 | 3.3725 | 11.5015 |
| 64 | 24 | w20_2 | 4 | 1.7288 | 5.3411 | 3.5350 | 3.8015 | 14.9165 |
| 64 | 24 | w24_1 | 4 | 3.1821 | 8.3287 | 5.7554 | 2.3482 | 11.9289 |
| 64 | 24 | w24_2 | 4 | 3.1821 | 5.1171 | 4.1496 | 2.3482 | 15.1404 |

The notation w20_1 selects links at block 20 with α = 1. The other link labels follow the same rule.

## Matched folding

The comparison uses archived Phase 2 stock coordinates and five draws per target.
The six targets are 10ZT, 11EH, 9G4Q, 9G4R, 9YN7, and 9K9G.
The runner checks the initial diffusion noise hashes before it saves each arm.
The [per-draw scores](results/v6_scores.json) cover 90 multiplication-only predictions and 15 combined predictions.
USalign and OpenStructure supply the official scores.
The geometry checks use the Phase 2 distance and ring intersection rules.

Hankel uses eight groups and rank 16.
The second arm adds links at block 24 with α = 2.
The reverse arm uses rank 12 before block 24 and rank 24 thereafter with the same link budget.
The L4 run saved the first five targets.
The 9K9G check combined noise equality and coordinate finiteness. It failed before saving coordinates.
The failure does not identify which condition failed.
The A100 rerun passed both checks on 9K9G. All arms use that rerun for this target.

| Target | Directed far-field blocks before promotion | After promotion |
|---|---:|---:|
| 10ZT | 6 | 0 |
| 11EH | 6 | 0 |
| 9G4Q | 0 | 0 |
| 9G4R | 0 | 0 |
| 9YN7 | 34 | 2 |
| 9K9G | 80 | 36 |

The combined test uses a three-target subset. Its mean is not directly comparable with six-target means.

The reverse schedule had the lowest mean RMSD and no ring crossings.
The combined test used this arm.
The shared-key trial failed on 10ZT during randomized bias factorization.
The SVD did not converge. That trial produced no structures.
The completed trial used the rank-4 proxy, 64 exact keys, Taylor features, and a full bias SVD truncated to rank 12.
It used explicit complementary weights and cubic selection.
These predictions do not test the speed implementation.
All 15 predictions passed the noise check. Fourteen gained clashes.

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="../figures/v6_real_folding_dark.png">
  <img src="../figures/v6_real_folding_light.png" alt="Matched folding accuracy and geometry">
</picture>

| Arm | Draws | Native TM | Native lDDT | Stock TM | Stock RMSD Å | Helix MAE Å | Clashes | Worse draws | Breaks | Crossings |
|---|---|---|---|---|---|---|---|---|---|---|
| Stock | 30 | 0.422107 | 0.625200 | 1.000000 | 0.000000 | 3.880929 | 231 | 0 | 0 | 0 |
| Phase 2 rank-16 | 30 | 0.417046 | 0.624600 | 0.970025 | 0.944842 | 3.908606 | 199 | 4 | 0 | 0 |
| Hankel | 30 | 0.417013 | 0.626033 | 0.976203 | 0.799755 | 3.924691 | 219 | 6 | 0 | 0 |
| Hankel with links | 30 | 0.422251 | 0.625900 | 0.999363 | 0.102442 | 3.873146 | 241 | 5 | 0 | 1 |
| Reverse with links | 30 | 0.422242 | 0.624900 | 0.999278 | 0.099166 | 3.876004 | 235 | 5 | 0 | 0 |
| Combined | 15 | 0.332785 | 0.318400 | 0.334645 | 25.087112 | 10.011423 | 747 | 14 | 144 | 8 |

Worse draws have more clashes than stock. The helix metric excludes inputs without two eligible stems.

### Paired differences

Each difference subtracts stock. The 95% percentile intervals use 20,000 paired bootstrap resamples with seed 20261217.
The procedure samples targets first and draws second. The intervals do not establish equivalence.

| Arm | Metric | Draws | Difference | Lower | Upper |
|---|---|---|---|---|---|
| Phase 2 rank-16 | tm | 30 | -0.005060 | -0.016463 | 0.000419 |
| Phase 2 rank-16 | lddt | 30 | -0.000600 | -0.004300 | 0.001600 |
| Phase 2 rank-16 | rmsd | 30 | 0.202243 | -0.039394 | 0.661632 |
| Phase 2 rank-16 | stock_tm | 30 | -0.029975 | -0.084391 | -0.000243 |
| Phase 2 rank-16 | stock_rmsd | 30 | 0.944842 | 0.025811 | 2.307210 |
| Phase 2 rank-16 | helix | 30 | 0.027677 | -0.064639 | 0.168626 |
| Phase 2 rank-16 | clashes | 30 | -1.066667 | -3.133333 | 0.466667 |
| Phase 2 rank-16 | breaks | 30 | 0.000000 | 0.000000 | 0.000000 |
| Phase 2 rank-16 | crossings | 30 | 0.000000 | 0.000000 | 0.000000 |
| Hankel | tm | 30 | -0.005094 | -0.016460 | 0.000200 |
| Hankel | lddt | 30 | 0.000833 | -0.002868 | 0.004333 |
| Hankel | rmsd | 30 | 0.185197 | -0.060977 | 0.639250 |
| Hankel | stock_tm | 30 | -0.023797 | -0.071370 | -0.000628 |
| Hankel | stock_rmsd | 30 | 0.799755 | 0.046333 | 1.982226 |
| Hankel | helix | 30 | 0.043761 | -0.032947 | 0.188547 |
| Hankel | clashes | 30 | -0.400000 | -2.233333 | 1.266667 |
| Hankel | breaks | 30 | 0.000000 | 0.000000 | 0.000000 |
| Hankel | crossings | 30 | 0.000000 | 0.000000 | 0.000000 |
| Hankel with links | tm | 30 | 0.000145 | -0.000291 | 0.000664 |
| Hankel with links | lddt | 30 | 0.000700 | -0.000067 | 0.002367 |
| Hankel with links | rmsd | 30 | -0.030803 | -0.097290 | 0.010030 |
| Hankel with links | stock_tm | 30 | -0.000637 | -0.001704 | -0.000002 |
| Hankel with links | stock_rmsd | 30 | 0.102442 | 0.002748 | 0.237034 |
| Hankel with links | helix | 30 | -0.007783 | -0.033217 | 0.008153 |
| Hankel with links | clashes | 30 | 0.333333 | -0.800000 | 1.900000 |
| Hankel with links | breaks | 30 | 0.000000 | 0.000000 | 0.000000 |
| Hankel with links | crossings | 30 | 0.033333 | 0.000000 | 0.133333 |
| Reverse with links | tm | 30 | 0.000135 | -0.000107 | 0.000598 |
| Reverse with links | lddt | 30 | -0.000300 | -0.001300 | 0.000200 |
| Reverse with links | rmsd | 30 | -0.024540 | -0.081920 | 0.007863 |
| Reverse with links | stock_tm | 30 | -0.000722 | -0.002122 | -0.000004 |
| Reverse with links | stock_rmsd | 30 | 0.099166 | 0.004202 | 0.241018 |
| Reverse with links | helix | 30 | -0.004926 | -0.024543 | 0.004591 |
| Reverse with links | clashes | 30 | 0.133333 | -1.100000 | 1.300000 |
| Reverse with links | breaks | 30 | 0.000000 | 0.000000 | 0.000000 |
| Reverse with links | crossings | 30 | 0.000000 | 0.000000 | 0.000000 |
| Combined | tm | 15 | -0.154564 | -0.315177 | 0.033528 |
| Combined | lddt | 15 | -0.357600 | -0.501067 | -0.241867 |
| Combined | rmsd | 15 | 9.649993 | -1.014562 | 18.042704 |
| Combined | stock_tm | 15 | -0.665355 | -0.724915 | -0.599157 |
| Combined | stock_rmsd | 15 | 25.087112 | 19.510479 | 33.561106 |
| Combined | helix | 15 | 5.043477 | 0.225398 | 8.312230 |
| Combined | clashes | 15 | 37.000000 | 8.066667 | 83.466667 |
| Combined | breaks | 15 | 9.600000 | 9.000000 | 10.266667 |
| Combined | crossings | 15 | 0.533333 | 0.000000 | 1.400000 |

### Results by target

| Arm | RNA | Native TM | Native lDDT | Stock TM | Stock RMSD Å | Helix MAE Å | Worse draws |
|---|---|---|---|---|---|---|---|
| Stock | 10ZT | 0.474496 | 0.723200 | 1.000000 | 0.000000 | 2.128890 | 0 |
| Stock | 11EH | 0.251410 | 0.558800 | 1.000000 | 0.000000 | 6.221619 | 0 |
| Stock | 9G4Q | 0.252896 | 0.444200 | 1.000000 | 0.000000 | 1.321421 | 0 |
| Stock | 9G4R | 0.566286 | 0.720200 | 1.000000 | 0.000000 | 0.838700 | 0 |
| Stock | 9YN7 | 0.393324 | 0.647600 | 1.000000 | 0.000000 | 5.017455 | 0 |
| Stock | 9K9G | 0.594228 | 0.657200 | 1.000000 | 0.000000 | 7.757492 | 0 |
| Phase 2 rank-16 | 10ZT | 0.475316 | 0.723200 | 0.999858 | 0.033474 | 2.129072 | 0 |
| Phase 2 rank-16 | 11EH | 0.251560 | 0.559200 | 0.996908 | 0.177246 | 6.234899 | 2 |
| Phase 2 rank-16 | 9G4Q | 0.252896 | 0.444200 | 1.000000 | 0.000031 | 1.321431 | 0 |
| Phase 2 rank-16 | 9G4R | 0.566284 | 0.720200 | 1.000000 | 0.000009 | 0.838699 | 0 |
| Phase 2 rank-16 | 9YN7 | 0.373760 | 0.641800 | 0.868214 | 3.393633 | 5.144053 | 2 |
| Phase 2 rank-16 | 9K9G | 0.582462 | 0.659000 | 0.955172 | 2.064660 | 7.783484 | 0 |
| Hankel | 10ZT | 0.472134 | 0.723200 | 0.999254 | 0.069171 | 2.143512 | 0 |
| Hankel | 11EH | 0.251456 | 0.561800 | 0.995500 | 0.253580 | 6.240897 | 1 |
| Hankel | 9G4Q | 0.252896 | 0.444200 | 1.000000 | 0.000032 | 1.321412 | 0 |
| Hankel | 9G4R | 0.566284 | 0.720200 | 1.000000 | 0.000009 | 0.838700 | 0 |
| Hankel | 9YN7 | 0.373464 | 0.643200 | 0.901146 | 2.565126 | 5.206388 | 2 |
| Hankel | 9K9G | 0.585844 | 0.663600 | 0.961316 | 1.910612 | 7.797236 | 3 |
| Hankel with links | 10ZT | 0.474426 | 0.723200 | 0.999988 | 0.011106 | 2.130466 | 0 |
| Hankel with links | 11EH | 0.251422 | 0.558800 | 1.000000 | 0.004540 | 6.221939 | 0 |
| Hankel with links | 9G4Q | 0.252896 | 0.444200 | 1.000000 | 0.000021 | 1.321416 | 0 |
| Hankel with links | 9G4R | 0.566286 | 0.720200 | 1.000000 | 0.000009 | 0.838703 | 0 |
| Hankel with links | 9YN7 | 0.393032 | 0.647600 | 0.997794 | 0.278190 | 5.033647 | 2 |
| Hankel with links | 9K9G | 0.595446 | 0.661400 | 0.998398 | 0.320787 | 7.692708 | 3 |
| Reverse with links | 10ZT | 0.474358 | 0.723200 | 0.999974 | 0.016114 | 2.130697 | 0 |
| Reverse with links | 11EH | 0.251382 | 0.558800 | 0.999998 | 0.007340 | 6.220978 | 0 |
| Reverse with links | 9G4Q | 0.252896 | 0.444200 | 1.000000 | 0.000030 | 1.321418 | 0 |
| Reverse with links | 9G4R | 0.566284 | 0.720200 | 1.000000 | 0.000008 | 0.838700 | 0 |
| Reverse with links | 9YN7 | 0.393486 | 0.645400 | 0.997376 | 0.290076 | 5.026863 | 4 |
| Reverse with links | 9K9G | 0.595046 | 0.657600 | 0.998322 | 0.281428 | 7.717367 | 1 |
| Combined | 10ZT | 0.290536 | 0.216800 | 0.324320 | 20.713309 | 9.560064 | 5 |
| Combined | 9YN7 | 0.437960 | 0.407000 | 0.404898 | 20.325734 | 5.150039 | 4 |
| Combined | 9K9G | 0.269860 | 0.331400 | 0.274716 | 34.222294 | 15.324166 | 5 |

### 9YN7 draw 0

| Arm | Stock TM | Stock RMSD Å | Clashes |
|---|---|---|---|
| Stock | 1.000000 | 0.000000 | 4 |
| Phase 2 rank-16 | 0.598000 | 8.809800 | 9 |
| Hankel | 0.599670 | 8.776795 | 9 |
| Hankel with links | 0.991240 | 0.859720 | 6 |
| Reverse with links | 0.987870 | 1.035306 | 11 |
| Combined | 0.465150 | 15.691273 | 29 |

## Unscaled FP16 stacks

Each replay uses the Phase 3 sensitivity seed and the same weights and initial state for both paths.
The original benchmark used a sequential random stream. The sensitivity seeds reproduce the case definitions, not that stream.
Each stack has 48 outgoing and incoming pairs.
The adaptive case shares a dense prefix of 24 blocks.
The timing excludes the shared prefix.

The packed cosine basis represents a constant with the first mode of each leaf.
The implementation separates the global constant direction before the FP16 core product.
It adds the mean contributions and decodes the core in FP32.
The stored state remains FP16.
The replay keeps the core sum in FP32 through reconstruction.
The control uses FP16 throughout the packed product.
The experiment cannot attribute the improvement to DC separation alone. No external scale factor applies.
The timing difference includes the precision change.
One paired replay measures cost. It does not estimate run-to-run variance.

The reference starts from the decoded packed state or the original dense input for adaptive runs.
It uses FP32 dense updates and the same quantized weights converted to FP32.
The metric compares decoded final states by relative Frobenius error.
Recovery runs split the dense reference into row or channel groups.
They use fresh executions with the same seeds. The table retains the original paired timings.
An allocation failure supplies no accuracy value.
The 8,192 reference needs 34.36 GB for one dense FP32 state alone.
The L4 cannot hold that state. The original A100 reference also exceeded available memory.
The remaining budget did not support two full 8,192 dense stack reruns.
The L4 recovery job reached its internal timeout during the 4,096 rank-16 reference.
It returned the completed 2,048 adaptive and 4,096 rank-12 comparisons.
The OOM entries refer to the original dense allocations.
Six of eleven comparisons have measured FP32 error.
Their relative errors range from 94.48% to 122.94%.
The comparison includes state compression and 96 updates. It does not isolate DC rounding error.
The finiteness check examines both tensors in the final packed state.

| GPU | N | Arm | Base finite | DC finite | Base ms | DC ms | Base GB | DC GB | Δ ms | Δ GB | FP32 error |
|---|---|---|---|---|---|---|---|---|---|---|---|
| A100-80GB | 2048 | h2_adaptive | False | True | 1379.399658 | 1565.107788 | 2.447453 | 2.447453 | 185.708130 | 0.000000 | 1.1265789270401 |
| A100-80GB | 4096 | h2_r12 | False | True | 6248.031250 | 7324.426758 | 2.959230 | 3.056312 | 1076.395508 | 0.097082 | 1.0928003787994385 |
| A100-80GB | 4096 | h2_r16 | True | True | 7073.649902 | 8528.461914 | 3.626125 | 3.757083 | 1454.812012 | 0.130957 | 1.2294281721115112 |
| A100-80GB | 4096 | h2_adaptive | False | True | 3132.143555 | 3661.583496 | 7.254197 | 7.350755 | 529.439941 | 0.096558 | 0.9447838068008423 |
| A100-80GB | 8192 | h2_r12 | False | True | 14523.894531 | 18257.525391 | 7.711492 | 7.711492 | 3733.630859 | 0.000000 | OOM |
| A100-80GB | 8192 | h2_r16 | False | True | 18603.878906 | 22908.361328 | 11.939352 | 11.939352 | 4304.482422 | 0.000000 | OOM |
| L4 | 2048 | h2_adaptive | False | True | 3944.834961 | 5025.549805 | 2.447453 | 2.447453 | 1080.714844 | 0.000000 | 1.1127171516418457 |
| L4 | 4096 | h2_r12 | False | True | 19818.908203 | 25046.310547 | 2.959230 | 3.056312 | 5227.402344 | 0.097082 | 1.1088637113571167 |
| L4 | 4096 | h2_r16 | False | True | 24309.406250 | 31718.585938 | 3.626125 | 3.757083 | 7409.179688 | 0.130957 | OOM |
| L4 | 8192 | h2_r12 | False | True | 47518.871094 | 67369.445312 | 7.711492 | 7.711492 | 19850.574219 | 0.000000 | OOM |
| L4 | 8192 | h2_r16 | False | True | 62581.195312 | 91454.406250 | 11.939352 | 11.939352 | 28873.210938 | 0.000000 | OOM |

Recovered FP32 comparisons: A100-80GB 4096 h2_adaptive, L4 2048 h2_adaptive, L4 4096 h2_r12.

## Split softmax triangle attention

The reference uses tiled FP32 online softmax with the pair bias.
The audit measures the attention values before output projection.
It samples blocks 0, 5, 11, 23, 35, and 47 in both orientations.
Each target and sampled block has equal weight.
The bias approximation uses a rank-12 SVD of the stabilized exponential.
Taylor uses four principal axes and all second-order products.
The positive map uses 16 orthogonal random features.
The proxy selects keys from rank-4 projected logits. The oracle uses the full logits.
Both selectors require cubic work. The shared selector uses the bias alone.

The audit evaluates the complementary weights explicitly to measure approximation error.
The scaling test uses factorized sums and subtracts the approximate selected contributions.
It uses randomized bias factorization, shared top-32 keys, and Taylor features.
The accuracy table does not measure additional error from the FP16 timing implementation.

The rank-4 proxy with Taylor features and 64 keys gave a median starting-node error of 5.29%.
The corresponding mean reached 1,015.89%.
The signed bias approximation can produce a negative weight even when the feature map is positive.
Small denominators can amplify the output error.
The audit records nonpositive denominators without clipping their values.

Errors are relative Frobenius norms. The final column counts nonpositive approximate denominators.

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="../figures/v6_real_fb_triattn_dark.png">
  <img src="../figures/v6_real_fb_triattn_light.png" alt="Split attention errors and CUDA scaling">
</picture>

| Orientation | Selection | Features | K | Valid | Invalid | Mean | Median | Nonpositive |
|---|---|---|---|---|---|---|---|---|
| end | oracle | positive | 16 | 30 | 0 | 0.136744 | 0.094366 | 262 |
| end | oracle | positive | 32 | 30 | 0 | 0.159606 | 0.087604 | 234 |
| end | oracle | positive | 64 | 30 | 0 | 0.119971 | 0.072678 | 239 |
| end | oracle | taylor | 16 | 30 | 0 | 0.185238 | 0.080481 | 188 |
| end | oracle | taylor | 32 | 30 | 0 | 0.096109 | 0.067937 | 124 |
| end | oracle | taylor | 64 | 30 | 0 | 0.344888 | 0.050928 | 74 |
| end | proxy | positive | 16 | 30 | 0 | 0.252257 | 0.102029 | 285 |
| end | proxy | positive | 32 | 30 | 0 | 0.316295 | 0.092938 | 254 |
| end | proxy | positive | 64 | 30 | 0 | 0.356287 | 0.075922 | 257 |
| end | proxy | taylor | 16 | 30 | 0 | 0.159288 | 0.086381 | 231 |
| end | proxy | taylor | 32 | 30 | 0 | 0.108342 | 0.068352 | 143 |
| end | proxy | taylor | 64 | 30 | 0 | 0.174270 | 0.054285 | 88 |
| end | shared | positive | 16 | 30 | 0 | 0.365580 | 0.365750 | 603 |
| end | shared | positive | 32 | 30 | 0 | 0.342881 | 0.341305 | 461 |
| end | shared | positive | 64 | 30 | 0 | 0.280876 | 0.279793 | 356 |
| end | shared | taylor | 16 | 30 | 0 | 0.346156 | 0.232667 | 1220 |
| end | shared | taylor | 32 | 30 | 0 | 0.289388 | 0.221787 | 804 |
| end | shared | taylor | 64 | 30 | 0 | 0.271064 | 0.183902 | 503 |
| start | oracle | positive | 16 | 30 | 0 | 4.578030 | 0.151919 | 76964 |
| start | oracle | positive | 32 | 30 | 0 | 6.994830 | 0.117372 | 72368 |
| start | oracle | positive | 64 | 30 | 0 | 7.208665 | 0.088665 | 69041 |
| start | oracle | taylor | 16 | 30 | 0 | 9.000826 | 0.077222 | 204877 |
| start | oracle | taylor | 32 | 30 | 0 | 27.775380 | 0.063576 | 193804 |
| start | oracle | taylor | 64 | 30 | 0 | 6.162729 | 0.052939 | 181978 |
| start | proxy | positive | 16 | 30 | 0 | 11.625669 | 0.151117 | 77926 |
| start | proxy | positive | 32 | 30 | 0 | 4.980129 | 0.119788 | 72764 |
| start | proxy | positive | 64 | 30 | 0 | 31.936191 | 0.101579 | 69175 |
| start | proxy | taylor | 16 | 30 | 0 | 14.618402 | 0.088601 | 206479 |
| start | proxy | taylor | 32 | 30 | 0 | 12.006428 | 0.067967 | 194177 |
| start | proxy | taylor | 64 | 30 | 0 | 10.158949 | 0.052860 | 181332 |
| start | shared | positive | 16 | 30 | 0 | 8.937300 | 0.978052 | 138669 |
| start | shared | positive | 32 | 30 | 0 | 6.098932 | 0.856514 | 129132 |
| start | shared | positive | 64 | 30 | 0 | 20.555959 | 0.766158 | 120089 |
| start | shared | taylor | 16 | 30 | 0 | 18.917903 | 0.985076 | 286071 |
| start | shared | taylor | 32 | 30 | 0 | 23.202614 | 1.046389 | 280777 |
| start | shared | taylor | 64 | 30 | 0 | 8.522055 | 1.049197 | 291300 |

### CUDA scaling

The synthetic timing test uses one head of width 32 with FP16 inputs and FP32 reductions.
At 8,192 positions, the shared method took 7,009.575 ms. Flash took 2,087.072 ms.
The fitted slopes describe the measured range. They do not prove an asymptotic bound.
Each median uses three CUDA-event trials after one warm-up. Peak allocation includes inputs.

| GPU | N | Method | Median ms | Peak GB | Finite |
|---|---|---|---|---|---|
| A100-80GB | 256 | flash | 0.142336 | 0.016908 | True |
| A100-80GB | 256 | shared | 7.590912 | 0.624969 | True |
| A100-80GB | 512 | flash | 0.736256 | 0.101188 | True |
| A100-80GB | 512 | shared | 25.487871 | 0.851215 | True |
| A100-80GB | 1024 | flash | 4.230144 | 0.304087 | True |
| A100-80GB | 1024 | shared | 79.901505 | 1.054934 | True |
| A100-80GB | 2048 | flash | 32.787457 | 1.115685 | True |
| A100-80GB | 2048 | shared | 330.025970 | 1.867384 | True |
| A100-80GB | 4096 | flash | 261.803009 | 4.362076 | True |
| A100-80GB | 4096 | shared | 1438.858276 | 5.116790 | True |
| A100-80GB | 8192 | flash | 2087.071777 | 17.347641 | True |
| A100-80GB | 8192 | shared | 7009.574707 | 18.104976 | True |

A100-80GB flash log-log latency slope over 6 sizes was 2.7879.
A100-80GB shared log-log latency slope over 6 sizes was 1.9645.


## Records and reproduction

[Summary](results/v6_summary.json) · [Ledger](results/modal_ledger.json) · [Operations](src/v6_real_ops.py) · [Experiment](experiments/exp4_v6_real_eval.py)

Each job uses one worker, an explicit timeout, and zero retries.
The ledger includes failed gate attempts.
The original job directories stored input hashes, commands, settings, and source snapshots.
The first three gate runs failed the numerical criterion despite successful worker exits.
The failed 9K9G and shared-key jobs returned nonzero exit codes.
The last recovery job returned exit code −9 after the internal timer stopped the subprocess.
The incremental cost includes every attempt.

| Job | GPU | Seconds allowed | Exit code | USD | Containers after exit |
|---|---|---|---|---|---|
| planar-real-p6-11 | L4 | 360 | 0 | 0.05325530 | 0 |
| planar-real-p6-12 | L4 | 480 | 0 | 0.05274206 | 0 |
| planar-real-p6-13 | L4 | 455 | 0 | 0.05531884 | 0 |
| planar-real-p6-14 | L4 | 455 | 0 | 0.05273386 | 0 |
| planar-real-p6-15 | L4 | 2450 | 0 | 0.50459602 | 0 |
| planar-real-p6-16 | L4 | 2600 | 1 | 0.22437798 | 0 |
| planar-real-p6-17 | A100-80GB | 540 | 0 | 0.21058911 | 0 |
| planar-real-p6-18 | L4 | 1380 | 0 | 0.11425706 | 0 |
| planar-real-p6-19 | A100-80GB | 1270 | 0 | 0.42293138 | 0 |
| planar-real-p6-20 | L4 | 1020 | 0 | 0.10892865 | 0 |
| planar-real-p6-21 | A100-80GB | 925 | 1 | 0.10215560 | 0 |
| planar-real-p6-22 | A100-80GB | 820 | 0 | 0.35444996 | 0 |
| planar-real-p6-23 | A100-80GB | 350 | 0 | 0.15843358 | 0 |
| planar-real-p6-24 | L4 | 1390 | -9 | 0.35104759 | 0 |

Incremental cost was USD 2.76581699. The limit was USD 3.00.

The offline checks use the parent Python environment from the real-eval directory.

```sh
export PYTHONPATH=.:..
../.venv/bin/python -B -m pytest -q -p no:cacheprovider tests/test_v6*.py
../.venv/bin/python -B verify.py
../.venv/bin/python -B v6_figures.py
```

The archive includes noise identifiers for 21 target and method combinations.
The archive excludes worker directories, checkpoints, prediction files, and external scoring tools.
Fresh scoring requires the stock output directory as the first argument to `v6_score.py`.
The remaining arguments specify the new prediction directories.
The summary script requires the job directories from the ledger.
