# PlanarTriMul on frozen Nucleo v1.0.4

© 2026 Vlad-Andrei Pomirleanu

**Do not deploy the zero-shot replacement under a zero-regression criterion.** Rank 16 was the strongest compressed arm. Across 30 matched draws its native TM-score changed by −0.00506 with a paired 95% interval of [−0.01646, +0.00042]. This interval does not establish equivalence. Four draws gained clashes. On 9YN7 draw 0, TM-score against stock fell to 0.59800 and C1′ RMSD reached 8.81 Å.

| Question | Decision | Main finding |
|---|---|---|
| Q1 · Compressibility | No-go for uniform low rank | At rank 12 and b = 32, dual-tree Z energy was 99.694%, yet mean update error was 19.424%. The spectral order also kept more tiles exact. |
| Q2 · IM-TriAttn | No-go for the tested scheme | At gap 8 and spread 1, 84.44% of starting and 79.10% of ending cases needed refinement. Even 24 oracle pivots per axis left 14.89% and 18.61% far-field errors. |
| Q3 · 3D retention | No-go for zero regressions | Rank 16 lost the least on average. Rank 8 fell from 0.5942 to 0.3074 native TM on 9K9G. No chain breaks or ring crossings were detected. |
| Q4 · CUDA scaling | Go for the isolated packed block only | Rank 12 first beat eager dense PyTorch on both FP16 time and memory at N = 1,024 on this A100. Some repeated FP16 stacks produced nonfinite values. |

The full-rank validation, frozen folding experiment and scaling benchmark answer different questions. The folded structures use dense pair storage with an H² contraction. The scaling benchmark starts in a compressed representation with fixed bases. Its peaks and speedups cannot be attributed to the whole Nucleo pipeline.

[Gate](results/gate.json) · [Real-weight audit](results/phase1_real_audit.json) · [Attention verdict](PHASE1_IM_TRIATTN_VERDICT.md) · [Folding data](results/phase2_folding.json) · [CUDA data](results/phase3_benchmark.json) · [Billing](results/modal_ledger.json)


## Phase 0 · Passed under the revised FP16 rule

![Full-rank error and recycle history](../figures/exactness_gate_light.png)

[Dark figure](../figures/exactness_gate_dark.png) · [Machine-readable checks](results/gate.json) · [Coordinate summary](results/coordinate_check.json)

### Paired full-rank control

One unconditioned 100-nt Mol9 RNA, seed 101, one draw, 10 recycles, 200 diffusion steps, dropout and TF32 disabled. NVIDIA L4 with 23,034 MiB. The checkpoint loaded with zero missing and zero unexpected keys. The two diffusion draws began with identical random tensors, SHA-256 `f57c05f374edb48a3dffbf412226e452c592396b5e37afadd639b227c5bb9599`.

The isolated tests use the stock inputs to block 0 in the last recycle. Each compares the update before residual addition, using the same mask. FP16 uses CUDA autocast and the stock operand normalization convention. The full paired runs use FP32. The revised rule accepts FP16 if relative Frobenius error is below 0.005 or every element lies within one binary16 step. The archived run passed via relative error in both directions. Its maximum ULP distance is unknown. The rerun code records both criteria. FP32 uses strict maximum absolute error.

| Update | Absolute error | Required | Relative Frobenius error | Entries outside old absolute limit | Result |
|---|---:|---:|---:|---:|---|
| Outgoing FP32 | 0.00000762939453125 | < 0.0001 | 3.3275196642534866e-7 | 0 | Pass |
| Incoming FP32 | 0.000019073486328125 | < 0.0001 | 2.4481806804033113e-7 | 0 | Pass |
| Outgoing FP16 | 0.00390625 | < 0.005 relative | 2.200373273808509e-5 | 0 | Pass |
| Incoming FP16 | 0.03125 | < 0.005 relative | 2.047829912044108e-5 | 17 | Pass |

At the worst incoming entry, stock produced 32.71875 and the full-rank operator produced 32.75. These are adjacent binary16 numbers. At this magnitude the original absolute tolerance required identical rounding. This observation does not isolate the first operation that diverged. The full-rank QR bases, permutation and separate near and far products change floating-point operation order. No dense fallback was used to force agreement.

| Recycle | Maximum absolute Z₄₈ error |
|---|---:|
| 1, 3, 9 | 0.0010986328125 |
| 2, 4, 5, 6 | 0.0008544921875 |
| 7, 8, 10 | 0.0009765625 |

The final recycle passed the strict 0.001 limit. Requiring every recycle to pass would add three failures. USalign matched all 100 C1′ positions with TM-score 1.00000 in both normalizations (required ≥ 0.999). Kabsch alignment of the unrounded arrays gave C1′ RMSD 0.00014530398293070753 Å. This measures agreement with stock on one draw. Native accuracy and stereochemical retention remain unknown.

## Provenance and implementation

The archived source in nucleo-crack comes from an earlier revision. The run used the clean nucleo-math-fixes/upstream_nucleo inference tree at `c48a9cb3f3f8977841b53160efa7352deb462c3e`. The worker verified the shared nucleo_post_casp.pt SHA-256 `88a1d8ff7ba7e40632434067745e6cd0446fb154c6deaeb09895a99870d57d51`. The 10ZT mapping comes from data/study_families.csv and the input from external/verified_inputs/mol9.json.

The wrapper uses the archived PlanarTriMul leaf H² operator for all 48 outgoing and 48 incoming updates. It keeps the frozen projections, normalization, gates and residuals. The gate uses r = b = 32, dual-tree order and all four near/far product terms. This tests the PyTorch leaf operator, without testing the persistent v5 implementation. The rank-reduced runs use a pooled basis across channels. The full-rank control retains the original per-channel QR construction.

ViennaRNA 2.8.0 McCaskill probabilities above 0.5 selected 35 zero-based pairs. Backbone edges and all selected pairs are protected. The four leaves gave 6 directed far blocks out of 16 for dual-tree, 2 for spectral, 4 for sequence and 0 for random. At b = 64 all four layouts gave 0. These counts describe geometry only. [Pairs](results/pairs.json) · [Permutations and masks](results/layouts.json) · [Source hashes](results/source_hashes.json)

The first run failed both FP16 checks (0.0078125 outgoing and 0.03125 incoming). A short diagnostic reached the worker time limit during initialization. The final run restored mask multiplication and operand scaling in stock order before moving the channel axis. The two complete runs differ in more than one measured value, so the improvement cannot be attributed uniquely to that change.

## Q1 · Frozen pair representations

**No-go for uniform low-rank substitution based on spectral energy alone.** The pair representation concentrates more energy than its gated operands. Low-rank errors grow after the two operands interact and the output passes through normalization and gating.

The following percentages are arithmetic means over targets with nonempty far fields. Coverage counts directed leaf pairs, including padding. Energy uses six measured layers and rank 12. Update error averages all 48 blocks and both directions. Each target has equal weight.

| Layout | b | Targets | Far % | Z % | A out % | B out % | A in % | B in % | Y error r8 % | r12 % | r16 % |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| Dual tree | 32 | 5 | 64.043 | 99.694 | 95.981 | 95.726 | 97.087 | 96.842 | 25.754 | 19.424 | 14.727 |
| Dual tree | 64 | 4 | 42.882 | 99.471 | 92.900 | 92.605 | 94.478 | 93.821 | 23.438 | 19.618 | 16.873 |
| 2D spectral | 32 | 5 | 46.936 | 99.692 | 96.077 | 95.806 | 97.198 | 96.899 | 21.132 | 16.089 | 12.345 |
| 2D spectral | 64 | 3 | 39.120 | 99.517 | 94.011 | 93.587 | 95.465 | 94.842 | 20.857 | 17.599 | 15.264 |
| Sequence | 32 | 5 | 62.205 | 99.688 | 95.929 | 95.668 | 97.038 | 96.793 | 25.504 | 19.309 | 14.736 |
| Sequence | 64 | 4 | 47.049 | 99.456 | 92.591 | 92.319 | 94.232 | 93.556 | 25.589 | 21.433 | 18.463 |
| Random | 32 | 1 | 4.492 | 99.266 | 90.846 | 90.241 | 91.506 | 90.230 | 8.072 | 6.936 | 5.830 |
| Random | 64 | 0 | 0 | — | — | — | — | — | — | — | — |

### Rank-12 update errors at b = 32

Each cell gives percent error followed by the number of directed far tiles. A dash means no admissible far field.

| Input | N | Dual tree | 2D spectral | Sequence | Random |
|---|---:|---:|---:|---:|---:|
| 10ZT | 100 | 12.344 / 6 | 6.813 / 2 | 10.399 / 4 | — |
| 9YN7 | 242 | 16.360 / 34 | 14.571 / 26 | 16.928 / 34 | — |
| 9K9G | 334 | 20.460 / 80 | 15.047 / 50 | 21.264 / 84 | — |
| 4V9D_1 | 512 | 22.962 / 192 | 20.232 / 152 | 22.962 / 192 | — |
| 4V9D_25 | 1024 | 24.991 / 906 | 23.783 / 828 | 24.991 / 906 | 6.936 / 46 |

At b = 32 the spectral layout has lower mean whole-update error than sequence order, with fewer far tiles. Dual tree and sequence give similar mean errors. Random ordering leaves only one usable RNA and retains almost everything exactly. These experiments do not establish an equal-coverage advantage. At b = 64 the eligible sets differ further.

The schedule uses the last upper-quartile error block in the first half, plus one, as its cutoff. The mean rank-12 dual-tree errors were 10.891% in blocks 0–23 and 27.956% in blocks 24–47. The dense-first schedule compresses the harder half. A reverse schedule remains untested.

Spectra use all channels concatenated across far partners for each leaf. We diagonalize the row Gram matrix, sum squared singular values over leaves and divide by total far energy. This is the energy of the best one-sided shared leaf basis. Two-sided operator errors use separate left bases and a joint right basis from both operands. They include exact near entries. The reference for the local error is the isolated dense update before residual addition, on the same incoming features. Full-rank points at b = 32 use the identity projection by construction. The independent full-rank control is in Phase 0.

![Real spectra](../figures/real_nucleo_spectra_light.png)

[Dark figure](../figures/real_nucleo_spectra_dark.png)

## Q2 · Triangle attention

**NO-GO for a general replacement at these settings.** Even with access to the true output when selecting pivots, interpolation leaves substantial far-field error. The centroid bounds usually require refinement. The bias is a better candidate for a separate approximation study. Its spectral energy alone does not demonstrate accurate softmax weights.

### Interpolation and bias

Percentages are unweighted means over eligible target–layer pairs. Energy is at rank 12. QDEIM errors are relative Frobenius errors on far entries only. Pivots come from column-pivoted QR on the two output subspaces. The measured samples use full, untruncated softmax over all keys and stock output gating. The table uses tiled online FP32 softmax with pair bias over every key. An independent dense evaluation supplies the output bases and accuracy reference. This is an accuracy test with oracle bases. It provides no FlashAttention kernel timing or proof of deployable pivot selection.

| Order | b | Side | O energy % | exp(b) energy % | Error p12 % | p16 % | p24 % |
|---|---:|---|---:|---:|---:|---:|---:|
| Dual tree | 32 | start | 93.845 | 98.741 | 39.863 | 30.287 | 14.889 |
| Dual tree | 32 | end | 94.348 | 98.745 | 42.780 | 34.850 | 18.607 |
| Dual tree | 64 | start | 89.236 | 97.190 | 51.635 | 45.240 | 36.166 |
| Dual tree | 64 | end | 90.455 | 97.515 | 53.213 | 48.528 | 40.879 |
| 2D spectral | 32 | start | 93.823 | 98.859 | 39.987 | 30.726 | 14.858 |
| 2D spectral | 32 | end | 94.318 | 98.919 | 43.155 | 34.989 | 18.366 |
| 2D spectral | 64 | start | 89.532 | 97.897 | 51.574 | 45.063 | 37.024 |
| 2D spectral | 64 | end | 90.743 | 97.159 | 53.170 | 48.096 | 40.941 |
| Sequence | 32 | start | 93.789 | 98.737 | 40.024 | 30.976 | 14.664 |
| Sequence | 32 | end | 94.308 | 98.746 | 42.876 | 34.890 | 18.153 |
| Sequence | 64 | start | 88.934 | 96.874 | 51.846 | 46.157 | 36.898 |
| Sequence | 64 | end | 90.127 | 97.325 | 53.942 | 48.138 | 42.002 |
| Random | 32 | start | 89.378 | 96.766 | 54.547 | 46.804 | 29.255 |
| Random | 32 | end | 90.652 | 98.623 | 55.579 | 48.082 | 30.499 |

### Dual-tree bounds and mass

Counts pool all valid query–head–node triples over six layers, so longer inputs weigh more. Each head uses its exact key centroid and maximum Euclidean radius. The upper and lower bounds add the bias maximum and minimum to the center dot product plus or minus the scaled query norm times radius. The row maximum comes from the full logits. Tail takes precedence over bounded spread. A failure to certify a bound does not establish that the node is spiky.

| b | Side | Triples | Tail −6 % | Tail −8 % | Tail −10 % | Bounded δ0.5 % | δ1 % | δ2 % | Refine −8, δ1 % |
|---|---|---:|---:|---:|---:|---:|---:|---:|---:|
| 32 | start | 813,682,752 | 23.512 | 15.565 | 11.741 | 0.000 | 0.000 | 0.000 | 84.435 |
| 32 | end | 813,682,752 | 31.282 | 20.895 | 10.782 | 0.000 | 0.000 | 0.000 | 79.105 |
| 64 | start | 346,428,288 | 20.549 | 14.036 | 10.936 | 0.000 | 0.000 | 0.000 | 85.964 |
| 64 | end | 346,428,288 | 26.968 | 16.684 | 8.192 | 0.000 | 0.000 | 0.000 | 83.316 |

Near + Top-K takes every key in the query residue’s near field and the K largest remaining probabilities. Entries below average per-row mass within each target and layer, then weight those cells equally. A small per-key tail bound is insufficient to guarantee a small sum over the tail.

| b | Side | K8 % | K16 % | K32 % | K64 % |
|---|---|---:|---:|---:|---:|
| 32 | start | 77.138 | 81.150 | 85.510 | 90.028 |
| 32 | end | 78.618 | 82.258 | 86.525 | 91.037 |
| 64 | start | 83.623 | 86.222 | 89.122 | 92.242 |
| 64 | end | 84.763 | 87.099 | 89.911 | 92.981 |

The starting and ending orientations use their own projected inputs after the Pairformer transpose. Bias stabilization subtracts a global maximum per head. The sampled layers are 0, 5, 11, 23, 35, 47 of the first recycle. Empty far fields are excluded. [Counts and pooled spectra](results/phase1_real_audit.json) · [Audit figure](../figures/im_triattn_audit_light.png)

At gap 8 and spread limit 1, exactly zero query–node pairs qualify for Case 2. At limit 2, the 32-residue starting orientation certifies 39 of 813,682,752 pairs. All other orientations and sizes remain at zero.

The Triton Flash-style calculation checked 60 full outputs against explicit FP32 softmax. Maximum relative discrepancy was 9.4391874e-07. Across 972 pivot experiments the maximum absolute difference in reported interpolation error was 0.00025910512. All output positions were computed for validation before gathering pivot intersections.

![Attention audit](../figures/im_triattn_audit_light.png)

[Dark figure](../figures/im_triattn_audit_dark.png)

## Q3 · Matched 3D predictions

Five raw draws per target and arm, without ranking. The exact control uses 10ZT alone. Native TM and lDDT use the benchmark scoring package. RMSD values are in Å. The two agreement columns compare the draw to stock at the same index.

| Arm | Draws | Native TM | Native lDDT | Native C1′ RMSD | Stock TM | Stock C1′ RMSD | Inter-helix MAE |
|---|---:|---:|---:|---:|---:|---:|---:|
| stock_dense | 30 | 0.422107 | 0.625200 | 12.910167 | 1.000000 | 0.000000 | 3.880929 |
| h2_r16 | 30 | 0.417046 | 0.624600 | 13.112410 | 0.970025 | 0.944842 | 3.908606 |
| h2_r12 | 30 | 0.411749 | 0.623667 | 13.392147 | 0.944497 | 1.571780 | 3.984321 |
| h2_r8 | 30 | 0.371748 | 0.606833 | 15.939917 | 0.846907 | 6.497431 | 4.874969 |
| h2_adaptive | 30 | 0.408319 | 0.622167 | 13.667050 | 0.940226 | 1.875232 | 4.044647 |
| h2_exact | 5 | 0.474496 | 0.723200 | 6.604320 | 1.000000 | 0.000024 | 2.128889 |

### Paired differences

Arm minus stock, with 95% percentile intervals from 20,000 paired resamples of targets and then draws within target, seed 20261217. With six targets these intervals are descriptive. The exact control only reflects draw variability on 10ZT.

| Arm | Metric | Draws | Difference | Lower | Upper |
|---|---|---:|---:|---:|---:|
| h2_r16 | tm | 30 | -0.005060 | -0.016463 | +0.000419 |
| h2_r16 | lddt | 30 | -0.000600 | -0.004300 | +0.001600 |
| h2_r16 | rmsd | 30 | +0.202243 | -0.039394 | +0.661632 |
| h2_r16 | stock_tm | 30 | -0.029975 | -0.084391 | -0.000243 |
| h2_r16 | stock_rmsd | 30 | +0.944842 | +0.025811 | +2.307210 |
| h2_r16 | helix | 30 | +0.027677 | -0.064639 | +0.168626 |
| h2_r16 | clashes | 30 | -1.066667 | -3.133333 | +0.466667 |
| h2_r16 | breaks | 30 | +0.000000 | +0.000000 | +0.000000 |
| h2_r16 | crossings | 30 | +0.000000 | +0.000000 | +0.000000 |
| h2_r12 | tm | 30 | -0.010358 | -0.027245 | +0.000941 |
| h2_r12 | lddt | 30 | -0.001533 | -0.005733 | +0.001500 |
| h2_r12 | rmsd | 30 | +0.481980 | -0.020223 | +1.303268 |
| h2_r12 | stock_tm | 30 | -0.055503 | -0.130700 | -0.000478 |
| h2_r12 | stock_rmsd | 30 | +1.571780 | +0.041348 | +3.545035 |
| h2_r12 | helix | 30 | +0.103391 | -0.114098 | +0.365847 |
| h2_r12 | clashes | 30 | -0.366667 | -2.934167 | +1.966667 |
| h2_r12 | breaks | 30 | +0.000000 | +0.000000 | +0.000000 |
| h2_r12 | crossings | 30 | +0.000000 | +0.000000 | +0.000000 |
| h2_r8 | tm | 30 | -0.050359 | -0.145747 | +0.001043 |
| h2_r8 | lddt | 30 | -0.018367 | -0.053667 | +0.000933 |
| h2_r8 | rmsd | 30 | +3.029750 | -0.142781 | +9.157062 |
| h2_r8 | stock_tm | 30 | -0.153093 | -0.357419 | -0.003755 |
| h2_r8 | stock_rmsd | 30 | +6.497431 | +0.131343 | +16.975615 |
| h2_r8 | helix | 30 | +0.994039 | -0.279480 | +3.315630 |
| h2_r8 | clashes | 30 | -0.266667 | -2.733333 | +2.700000 |
| h2_r8 | breaks | 30 | +0.000000 | +0.000000 | +0.000000 |
| h2_r8 | crossings | 30 | +0.000000 | +0.000000 | +0.000000 |
| h2_adaptive | tm | 30 | -0.013788 | -0.035744 | +0.000478 |
| h2_adaptive | lddt | 30 | -0.003033 | -0.008500 | +0.001100 |
| h2_adaptive | rmsd | 30 | +0.756883 | -0.012277 | +2.058022 |
| h2_adaptive | stock_tm | 30 | -0.059774 | -0.136838 | -0.000444 |
| h2_adaptive | stock_rmsd | 30 | +1.875232 | +0.040136 | +4.314764 |
| h2_adaptive | helix | 30 | +0.163717 | -0.044071 | +0.453714 |
| h2_adaptive | clashes | 30 | -0.866667 | -3.600000 | +1.366667 |
| h2_adaptive | breaks | 30 | +0.000000 | +0.000000 | +0.000000 |
| h2_adaptive | crossings | 30 | +0.000000 | +0.000000 | +0.000000 |
| h2_exact | tm | 5 | +0.000000 | +0.000000 | +0.000000 |
| h2_exact | lddt | 5 | +0.000000 | +0.000000 | +0.000000 |
| h2_exact | rmsd | 5 | -0.000020 | -0.000060 | +0.000000 |
| h2_exact | stock_tm | 5 | +0.000000 | +0.000000 | +0.000000 |
| h2_exact | stock_rmsd | 5 | +0.000024 | +0.000018 | +0.000031 |
| h2_exact | helix | 5 | -0.000001 | -0.000002 | +0.000002 |
| h2_exact | clashes | 5 | +0.000000 | +0.000000 | +0.000000 |
| h2_exact | breaks | 5 | +0.000000 | +0.000000 | +0.000000 |
| h2_exact | crossings | 5 | +0.000000 | +0.000000 | +0.000000 |

### Geometry

Each cell gives the total number of events and the count of paired draws with more events than stock.

| Arm | Clashes | Breaks | Ring crossings |
|---|---:|---:|---:|
| stock_dense | 231 / 0 | 0 / 0 | 0 / 0 |
| h2_r16 | 199 / 4 | 0 / 0 | 0 / 0 |
| h2_r12 | 220 / 5 | 0 / 0 | 0 / 0 |
| h2_r8 | 223 / 6 | 0 / 0 | 0 / 0 |
| h2_adaptive | 205 / 3 | 0 / 0 | 0 / 0 |
| h2_exact | 12 / 0 | 0 / 0 | 0 / 0 |

Clashes count heavy-atom pairs closer than 2 Å with at least one intervening residue. Chain breaks count adjacent O3′–P distances over 2.2 Å. Ring crossings count nonincident bond segments intersecting centroid-triangulated sugar or base rings. These geometric screens use the predicted coordinates before relaxation. They are separate from OpenStructure stereochecks.

Inter-helix MAE uses uninterrupted predicted stems of at least two base pairs. For each stem with at least four matched C1′ positions, compare its centroid distances to the other stems against the corresponding native distances. Inputs without two such stems have no score. The per-metric denominators are in the paired table.

### Per-target stock agreement and final drift

Each cell gives mean TM-score against stock and the relative Z₄₈ drift in the final recycle. The number of directed far tiles matters. The 47- and 52-nt inputs have no far tiles at b = 32 and are controls for numerical variation.

| Target | Far tiles | Rank 16 | Rank 12 | Rank 8 | Adaptive |
|---|---:|---:|---:|---:|---:|
| 10ZT | 6 | 0.99986 / 3.493% | 0.99907 / 5.725% | 0.98472 / 9.386% | 0.99913 / 5.664% |
| 11EH | 6 | 0.99691 / 3.496% | 0.99751 / 5.380% | 0.99241 / 8.733% | 0.99760 / 5.318% |
| 9G4Q | 0 | 1.00000 / 0.000% | 1.00000 / 0.000% | 1.00000 / 0.000% | 1.00000 / 0.000% |
| 9G4R | 0 | 1.00000 / 0.000% | 1.00000 / 0.000% | 1.00000 / 0.000% | 1.00000 / 0.000% |
| 9YN7 | 34 | 0.86821 / 7.299% | 0.81377 / 11.383% | 0.73054 / 19.318% | 0.84756 / 10.477% |
| 9K9G | 80 | 0.95517 / 10.655% | 0.85664 / 20.821% | 0.37378 / 55.308% | 0.79707 / 19.185% |

### Sensitivity to the two all-near controls

These estimates use the four RNAs with admissible far tiles. Each row has 20 matched draws. The bootstrap resamples targets then draws with a common paired index. The minimum stock agreement is the worst individual draw.

| Arm | Native TM change [95% CI] | Native lDDT change [95% CI] | Stock TM mean | Stock TM min | Stock C1′ RMSD mean | Maximum |
|---|---|---|---:|---:|---:|---:|
| h2_r16 | -0.00759 [-0.02315, +0.00066] | -0.00090 [-0.00630, +0.00245] | 0.95504 | 0.59800 | 1.41725 | 8.80980 |
| h2_r12 | -0.01554 [-0.03861, +0.00123] | -0.00230 [-0.00830, +0.00230] | 0.91675 | 0.53773 | 2.35766 | 9.94115 |
| h2_r8 | -0.07554 [-0.21638, +0.00142] | -0.02755 [-0.07855, +0.00145] | 0.77036 | 0.31458 | 9.74614 | 36.47293 |
| h2_adaptive | -0.02068 [-0.05073, +0.00076] | -0.00455 [-0.01200, +0.00170] | 0.91034 | 0.59700 | 2.81284 | 10.86902 |

The rank-8 mean native TM loss was concentrated in 9K9G. Its mean native C1′ RMSD increased from 18.51 to 36.48 Å. The dense-first schedule did not improve mean native TM or lDDT over uniform rank 12. Comparing individual paired draws is essential because fewer total clashes can coincide with more clashes on particular draws.

All arms use seed 101 with 10 recycles and 200 diffusion steps. The initial five-draw noise tensors have matching SHA-256 digests within each target. Drift is measured on the tenth recycle. Earlier recycles can carry adaptive-arm deviations into its dense prefix. The phase uses b = 32 and dual-tree geometry. The adaptive arm retains dense updates in blocks 0–23 and switches to rank 12 in blocks 24–47. USalign version 20241108 and OpenStructure 2.11.1 score raw outputs. No draw was selected by native performance.

![3D retention](../figures/end2end_3d_retention_light.png)

[Dark figure](../figures/end2end_3d_retention_dark.png)

## Q4 · CUDA scaling

![Hardware benchmark](../figures/a100_l4_m4_benchmark_light.png)

[Dark figure](../figures/a100_l4_m4_benchmark_dark.png)


The table gives median CUDA-event milliseconds and peak allocated GB for a warmed FP16 outgoing block. The M4 Pro column reproduces the [v5A-fast measurements](../RESULTS_V5.md) from the M4 Pro with 24 GB unified memory. The CUDA cards are an A100-SXM4-80GB and L4 running PyTorch 2.7.1+cu128. Dense uses eager gated projections, channel-first batched matrix products and a gated residual update. These measurements do not establish the performance of a fused dense implementation. Its compressed representation, basis updates, implementation and timing backend differ. Ratios across these platforms cannot isolate a hardware effect.

| N | A100 dense | A100 r12 | A100 r16 | L4 dense | L4 r12 | L4 r16 | M4 Pro v5A-fast |
|---:|---|---|---|---|---|---|---|
| 256 | 1.242 / 0.168 | 14.632 / 0.152 | 14.695 / 0.152 | 2.425 / 0.168 | 27.914 / 0.152 | 27.720 / 0.152 | — |
| 512 | 6.441 / 0.571 | 14.887 / 0.271 | 14.866 / 0.273 | 17.155 / 0.571 | 29.039 / 0.271 | 28.585 / 0.273 | 31.9 / 0.3 |
| 1024 | 29.936 / 2.181 | 15.677 / 0.530 | 15.726 / 0.537 | 131.684 / 2.181 | 31.786 / 0.530 | 32.309 / 0.537 | 78.0 / 0.41 |
| 2048 | 123.719 / 8.624 | 27.833 / 1.179 | 30.107 / 1.208 | 566.563 / 8.624 | 82.721 / 1.179 | 93.213 / 1.208 | 215.0 / 0.74 |
| 4096 | 499.502 / 34.393 | 63.692 / 2.500 | 71.767 / 3.050 | OOM | 207.127 / 2.500 | 255.647 / 3.050 | 565.0 / 1.71 |
| 8192 | OOM | 145.902 / 6.533 | 180.478 / 10.291 | OOM | 529.906 / 6.533 | 697.592 / 10.291 | 1759.0 / 4.49 |
| 16384 | OOM | 435.308 / 22.702 | 601.175 / 37.735 | OOM | OOM | OOM | — |

### Crossover and savings

Only successful pairs enter the comparisons below. OOM establishes feasibility limits for this implementation. It does not supply a denominator for a speed or memory ratio. Crossover means the first tested size with both lower median event time and lower peak allocation.

| Card | Precision | Rank | First joint win | First dense OOM | Largest compressed success |
|---|---|---|---:|---:|---:|
| A100 | float16 | 12 | 1024 | 8192 | 16384 |
| A100 | float16 | 16 | 1024 | 8192 | 16384 |
| A100 | bfloat16 | 12 | 1024 | 8192 | 16384 |
| A100 | bfloat16 | 16 | 1024 | 8192 | 16384 |
| L4 | float16 | 12 | 1024 | 4096 | 8192 |
| L4 | float16 | 16 | 1024 | 4096 | 8192 |
| L4 | bfloat16 | 12 | 1024 | 4096 | 8192 |
| L4 | bfloat16 | 16 | 1024 | 4096 | 8192 |

| GPU | Precision | N | Method | Time ratio | GB saved | Allocation reduction |
|---|---|---:|---|---:|---:|---:|
| A100 | float16 | 256 | h2_r12 | 0.0849× | 0.01618 | 9.632% |
| A100 | float16 | 512 | h2_r12 | 0.4327× | 0.29962 | 52.507% |
| A100 | float16 | 1024 | h2_r12 | 1.9095× | 1.65149 | 75.714% |
| A100 | float16 | 2048 | h2_r12 | 4.4451× | 7.44485 | 86.330% |
| A100 | float16 | 4096 | h2_r12 | 7.8425× | 31.89341 | 92.731% |
| A100 | float16 | 256 | h2_r16 | 0.0845× | 0.01572 | 9.359% |
| A100 | float16 | 512 | h2_r16 | 0.4333× | 0.29778 | 52.186% |
| A100 | float16 | 1024 | h2_r16 | 1.9036× | 1.64415 | 75.377% |
| A100 | float16 | 2048 | h2_r16 | 4.1093× | 7.41549 | 85.990% |
| A100 | float16 | 4096 | h2_r16 | 6.9601× | 31.34396 | 91.133% |
| A100 | bfloat16 | 256 | h2_r12 | 0.0737× | 0.01618 | 9.632% |
| A100 | bfloat16 | 512 | h2_r12 | 0.3874× | 0.29962 | 52.507% |
| A100 | bfloat16 | 1024 | h2_r12 | 1.8877× | 1.65149 | 75.714% |
| A100 | bfloat16 | 2048 | h2_r12 | 3.7560× | 7.44485 | 86.330% |
| A100 | bfloat16 | 4096 | h2_r12 | 6.5129× | 31.89341 | 92.731% |
| A100 | bfloat16 | 256 | h2_r16 | 0.0741× | 0.01572 | 9.359% |
| A100 | bfloat16 | 512 | h2_r16 | 0.3748× | 0.29778 | 52.186% |
| A100 | bfloat16 | 1024 | h2_r16 | 1.8633× | 1.64415 | 75.377% |
| A100 | bfloat16 | 2048 | h2_r16 | 3.5037× | 7.41549 | 85.990% |
| A100 | bfloat16 | 4096 | h2_r16 | 5.8478× | 31.34396 | 91.133% |
| L4 | float16 | 256 | h2_r12 | 0.0869× | 0.01618 | 9.632% |
| L4 | float16 | 512 | h2_r12 | 0.5908× | 0.29962 | 52.507% |
| L4 | float16 | 1024 | h2_r12 | 4.1428× | 1.65149 | 75.714% |
| L4 | float16 | 2048 | h2_r12 | 6.8491× | 7.44485 | 86.330% |
| L4 | float16 | 256 | h2_r16 | 0.0875× | 0.01572 | 9.359% |
| L4 | float16 | 512 | h2_r16 | 0.6001× | 0.29778 | 52.186% |
| L4 | float16 | 1024 | h2_r16 | 4.0758× | 1.64415 | 75.377% |
| L4 | float16 | 2048 | h2_r16 | 6.0782× | 7.41549 | 85.990% |
| L4 | bfloat16 | 256 | h2_r12 | 0.0976× | 0.01618 | 9.632% |
| L4 | bfloat16 | 512 | h2_r12 | 0.5987× | 0.29962 | 52.507% |
| L4 | bfloat16 | 1024 | h2_r12 | 4.1460× | 1.65149 | 75.714% |
| L4 | bfloat16 | 2048 | h2_r12 | 6.6225× | 7.44485 | 86.330% |
| L4 | bfloat16 | 256 | h2_r16 | 0.0995× | 0.01572 | 9.359% |
| L4 | bfloat16 | 512 | h2_r16 | 0.6012× | 0.29778 | 52.186% |
| L4 | bfloat16 | 1024 | h2_r16 | 4.0306× | 1.64415 | 75.377% |
| L4 | bfloat16 | 2048 | h2_r16 | 5.9569× | 7.41549 | 85.990% |

### Measured roofline

The GEMM columns show TFLOPS for square 1,024 and 4,096 matrices in that order. Memory probes use 2²⁶ elements. Copy measures a near-identity scale with one read and one write. Addition counts two reads and one write.

| Device | FP16 | BF16 | FP32 | Copy GB/s | Add GB/s |
|---|---|---|---|---:|---:|
| A100 | 28.340 / 202.899 | 28.728 / 202.135 | 10.180 / 15.262 | 1718.98 | 2536.88 |
| L4 | 14.769 / 71.203 | 14.821 / 73.625 | 8.372 / 14.340 | 229.15 | 345.38 |
| M4 Pro | 4.06 / 6.06 | 4.07 / 5.96 | 3.75 / 5.37 | 217 | 308 |

### Stack

Each CUDA stack chains 48 outgoing and 48 incoming updates with residuals. The table gives one synchronized elapsed measurement in milliseconds and peak allocated GB. These synthetic stacks exclude attention, diffusion and initialization. Adaptive runs include conversion to packed storage after the dense prefix. The Mac reference uses 48 individual updates with quantized near tiles and excludes compression, so it is recorded separately in the JSON.

| GPU | Precision | N | Dense | r12 | r16 | Adaptive |
|---|---|---:|---|---|---|---|
| A100 | float16 | 2048 | 11883.505 / 9.716 | 2733.914 / 1.374 | 2956.847 / 1.432 | Nonfinite |
| A100 | float16 | 4096 | 47907.867 / 38.707 | Nonfinite | Nonfinite | Nonfinite |
| A100 | float16 | 8192 | OOM | Nonfinite | Nonfinite | OOM |
| A100 | bfloat16 | 2048 | 11906.812 / 9.716 | 3266.937 / 1.374 | 3532.788 / 1.432 | 7618.835 / 9.716 |
| A100 | bfloat16 | 4096 | 47677.621 / 38.707 | 7620.315 / 2.959 | 8595.110 / 3.626 | 27662.988 / 38.707 |
| A100 | bfloat16 | 8192 | OOM | 17058.295 / 7.711 | 20503.725 / 11.939 | OOM |
| L4 | float16 | 2048 | 54519.414 / 9.716 | 8224.708 / 1.374 | 9243.229 / 1.432 | Nonfinite |
| L4 | float16 | 4096 | OOM | Nonfinite | Nonfinite | OOM |
| L4 | float16 | 8192 | OOM | Nonfinite | Nonfinite | OOM |
| L4 | bfloat16 | 2048 | 55048.031 / 9.716 | 8628.731 / 1.374 | 9560.652 / 1.432 | 31719.924 / 9.716 |
| L4 | bfloat16 | 4096 | OOM | 22100.873 / 2.959 | 26173.584 / 3.626 | OOM |
| L4 | bfloat16 | 8192 | OOM | 54682.266 / 7.711 | 70284.250 / 11.939 | OOM |

### Interpretation

A nonfinite output disqualifies a run. Failed runs have no reported timing or throughput.

The CUDA path stores exact near tiles and QDEIM samples for the far representation. Its fixed orthonormal cosine basis makes basis maintenance inexpensive. Near products restore omitted inner coordinates and cross terms. Full-rank and reduced-rank identities are tested against explicit products in double precision. The synthetic family A layout measures execution cost. Basis quality on RNA remains untested for this fixed-basis variant. The folding wrapper materializes full tensors and learns channel-shared bases from current inputs. Its timings cannot be inferred from these measurements.

A single adaptive update after the cutoff is rank 12. Before the cutoff it is dense. Separate late-stage timings use fresh random inputs. One-block runs use two warm-ups and ten measured trials. Throughput counts executed matrix products, including projections, with two operations per multiply-add. Lower arithmetic work can lower measured TFLOPS while reducing latency. Wall medians include synchronization. Standalone Triton near and far kernels are checked separately because they emit dense outputs.

[Full precision data, samples, roofline and memory savings](results/phase3_benchmark.json)

### Single-update detail

| GPU | Type | N | Method | Event ms | Wall ms | GB | TFLOPS |
|---|---|---:|---|---:|---:|---:|---:|
| A100 | float16 | 256 | dense | 1.241600 | 1.259910 | 0.167969 | 13.836879 |
| A100 | float16 | 256 | h2_r12 | 14.631936 | 14.653351 | 0.151790 | 1.218423 |
| A100 | float16 | 256 | h2_r16 | 14.695424 | 14.718498 | 0.152249 | 1.327183 |
| A100 | float16 | 256 | h2_adaptive | 14.608896 | 14.630152 | 0.151790 | 1.220345 |
| A100 | float16 | 512 | dense | 6.440960 | 6.459887 | 0.570622 | 13.336419 |
| A100 | float16 | 512 | h2_r12 | 14.886912 | 14.908601 | 0.271003 | 2.400603 |
| A100 | float16 | 512 | h2_r16 | 14.866432 | 14.888520 | 0.272839 | 2.694930 |
| A100 | float16 | 512 | h2_adaptive | 14.820864 | 14.841701 | 0.271003 | 2.411301 |
| A100 | float16 | 1024 | dense | 29.935616 | 29.959814 | 2.181235 | 16.069031 |
| A100 | float16 | 1024 | h2_r12 | 15.677440 | 15.699345 | 0.529745 | 5.027031 |
| A100 | float16 | 1024 | h2_r16 | 15.726080 | 15.748174 | 0.537086 | 5.903894 |
| A100 | float16 | 1024 | h2_adaptive | 15.565312 | 15.589035 | 0.529745 | 5.063244 |
| A100 | float16 | 2048 | dense | 123.718655 | 123.741381 | 8.623686 | 24.439782 |
| A100 | float16 | 2048 | h2_r12 | 27.832831 | 27.862695 | 1.178834 | 7.479094 |
| A100 | float16 | 2048 | h2_r16 | 30.107136 | 30.129395 | 1.208195 | 8.849695 |
| A100 | float16 | 2048 | h2_adaptive | 27.709952 | 27.733849 | 1.178834 | 7.512260 |
| A100 | float16 | 4096 | dense | 499.502075 | 499.530022 | 34.393489 | 41.823091 |
| A100 | float16 | 4096 | h2_r12 | 63.691776 | 63.720346 | 2.500076 | 9.177566 |
| A100 | float16 | 4096 | h2_r16 | 71.766529 | 71.792789 | 3.049530 | 12.185402 |
| A100 | float16 | 4096 | h2_adaptive | 63.114752 | 63.144814 | 2.500076 | 9.261472 |
| A100 | float16 | 8192 | dense | OOM | — | — | — |
| A100 | float16 | 8192 | h2_r12 | 145.901566 | 145.927678 | 6.532957 | 14.276410 |
| A100 | float16 | 8192 | h2_r16 | 180.477951 | 180.511204 | 10.291054 | 21.182824 |
| A100 | float16 | 8192 | h2_adaptive | 145.902588 | 145.928746 | 6.532957 | 14.276310 |
| A100 | float16 | 16384 | dense | OOM | — | — | — |
| A100 | float16 | 16384 | h2_r12 | 435.307526 | 435.350653 | 22.702121 | 24.688926 |
| A100 | float16 | 16384 | h2_r16 | 601.175049 | 601.217596 | 37.734507 | 37.752382 |
| A100 | float16 | 16384 | h2_adaptive | 435.421173 | 435.468309 | 22.702121 | 24.682482 |
| A100 | bfloat16 | 256 | dense | 1.084416 | 1.102993 | 0.167969 | 15.842508 |
| A100 | bfloat16 | 256 | h2_r12 | 14.715904 | 14.748029 | 0.151790 | 1.211471 |
| A100 | bfloat16 | 256 | h2_r16 | 14.629376 | 14.651983 | 0.152249 | 1.333175 |
| A100 | bfloat16 | 256 | h2_adaptive | 14.715392 | 14.737003 | 0.151790 | 1.211513 |
| A100 | bfloat16 | 512 | dense | 5.667328 | 5.688046 | 0.570622 | 15.156939 |
| A100 | bfloat16 | 512 | h2_r12 | 14.630912 | 14.652128 | 0.271003 | 2.442607 |
| A100 | bfloat16 | 512 | h2_r16 | 15.119872 | 15.146950 | 0.272839 | 2.649757 |
| A100 | bfloat16 | 512 | h2_adaptive | 15.054336 | 15.076762 | 0.271003 | 2.373905 |
| A100 | bfloat16 | 1024 | dense | 29.911040 | 29.933986 | 2.181235 | 16.082234 |
| A100 | bfloat16 | 1024 | h2_r12 | 15.845376 | 15.873202 | 0.529745 | 4.973752 |
| A100 | bfloat16 | 1024 | h2_r16 | 16.052736 | 16.082983 | 0.537086 | 5.783756 |
| A100 | bfloat16 | 1024 | h2_adaptive | 15.843328 | 15.866460 | 0.529745 | 4.974395 |
| A100 | bfloat16 | 2048 | dense | 123.689472 | 123.712191 | 8.623686 | 24.445548 |
| A100 | bfloat16 | 2048 | h2_r12 | 32.930815 | 32.955077 | 1.178834 | 6.321263 |
| A100 | bfloat16 | 2048 | h2_r16 | 35.302401 | 35.332027 | 1.208195 | 7.547333 |
| A100 | bfloat16 | 2048 | h2_adaptive | 32.926208 | 32.951386 | 1.178834 | 6.322148 |
| A100 | bfloat16 | 4096 | dense | 497.653763 | 497.684784 | 34.393489 | 41.978425 |
| A100 | bfloat16 | 4096 | h2_r12 | 76.410366 | 76.440632 | 2.500076 | 7.649950 |
| A100 | bfloat16 | 4096 | h2_r16 | 85.101570 | 85.131835 | 3.049530 | 10.276003 |
| A100 | bfloat16 | 4096 | h2_adaptive | 75.627007 | 75.657887 | 2.500076 | 7.729190 |
| A100 | bfloat16 | 8192 | dense | OOM | — | — | — |
| A100 | bfloat16 | 8192 | h2_r12 | 170.679810 | 170.712992 | 6.532957 | 12.203849 |
| A100 | bfloat16 | 8192 | h2_r16 | 205.785599 | 205.829978 | 10.291054 | 18.577746 |
| A100 | bfloat16 | 8192 | h2_adaptive | 170.608643 | 170.644482 | 6.532957 | 12.208940 |
| A100 | bfloat16 | 16384 | dense | OOM | — | — | — |
| A100 | bfloat16 | 16384 | h2_r12 | 493.047302 | 493.095812 | 22.702121 | 21.797656 |
| A100 | bfloat16 | 16384 | h2_r16 | 661.121033 | 661.166176 | 37.734507 | 34.329251 |
| A100 | bfloat16 | 16384 | h2_adaptive | 492.883972 | 492.935960 | 22.702121 | 21.804879 |
| L4 | float16 | 256 | dense | 2.425344 | 2.460764 | 0.167969 | 7.083477 |
| L4 | float16 | 256 | h2_r12 | 27.914240 | 27.987114 | 0.151790 | 0.638666 |
| L4 | float16 | 256 | h2_r16 | 27.719680 | 27.759693 | 0.152249 | 0.703598 |
| L4 | float16 | 256 | h2_adaptive | 27.517440 | 27.546840 | 0.151790 | 0.647876 |
| L4 | float16 | 512 | dense | 17.155072 | 17.194156 | 0.570622 | 5.007227 |
| L4 | float16 | 512 | h2_r12 | 29.038592 | 29.070665 | 0.271003 | 1.230692 |
| L4 | float16 | 512 | h2_r16 | 28.584960 | 28.616884 | 0.272839 | 1.401576 |
| L4 | float16 | 512 | h2_adaptive | 28.184064 | 28.221940 | 0.271003 | 1.268006 |
| L4 | float16 | 1024 | dense | 131.683838 | 131.753192 | 2.181235 | 3.652964 |
| L4 | float16 | 1024 | h2_r12 | 31.786496 | 31.826350 | 0.529745 | 2.479385 |
| L4 | float16 | 1024 | h2_r16 | 32.308735 | 32.341080 | 0.537086 | 2.873685 |
| L4 | float16 | 1024 | h2_adaptive | 31.852032 | 31.891275 | 0.529745 | 2.474284 |
| L4 | float16 | 2048 | dense | 566.563324 | 566.746725 | 8.623686 | 5.336839 |
| L4 | float16 | 2048 | h2_r12 | 82.720768 | 82.771793 | 1.178834 | 2.516470 |
| L4 | float16 | 2048 | h2_r16 | 93.212673 | 93.279066 | 1.208195 | 2.858399 |
| L4 | float16 | 2048 | h2_adaptive | 82.593792 | 82.645588 | 1.178834 | 2.520339 |
| L4 | float16 | 4096 | dense | OOM | — | — | — |
| L4 | float16 | 4096 | h2_r12 | 207.126526 | 207.203224 | 2.500076 | 2.822118 |
| L4 | float16 | 4096 | h2_r16 | 255.647232 | 255.712630 | 3.049530 | 3.420745 |
| L4 | float16 | 4096 | h2_adaptive | 208.073730 | 208.143777 | 2.500076 | 2.809271 |
| L4 | float16 | 8192 | dense | OOM | — | — | — |
| L4 | float16 | 8192 | h2_r12 | 529.905670 | 529.995373 | 6.532957 | 3.930795 |
| L4 | float16 | 8192 | h2_r16 | 697.592316 | 697.695613 | 10.291054 | 5.480325 |
| L4 | float16 | 8192 | h2_adaptive | 529.627136 | 529.708984 | 6.532957 | 3.932862 |
| L4 | float16 | 16384 | dense | OOM | — | — | — |
| L4 | float16 | 16384 | h2_r12 | OOM | — | — | — |
| L4 | float16 | 16384 | h2_r16 | OOM | — | — | — |
| L4 | float16 | 16384 | h2_adaptive | OOM | — | — | — |
| L4 | bfloat16 | 256 | dense | 2.729472 | 2.764421 | 0.167969 | 6.294210 |
| L4 | bfloat16 | 256 | h2_r12 | 27.964928 | 28.001905 | 0.151790 | 0.637509 |
| L4 | bfloat16 | 256 | h2_r16 | 27.418113 | 27.460667 | 0.152249 | 0.711337 |
| L4 | bfloat16 | 256 | h2_adaptive | 27.068928 | 27.101812 | 0.151790 | 0.658611 |
| L4 | bfloat16 | 512 | dense | 17.214464 | 17.260112 | 0.570622 | 4.989952 |
| L4 | bfloat16 | 512 | h2_r12 | 28.754432 | 28.790813 | 0.271003 | 1.242854 |
| L4 | bfloat16 | 512 | h2_r16 | 28.634111 | 28.669644 | 0.272839 | 1.399170 |
| L4 | bfloat16 | 512 | h2_adaptive | 28.323328 | 28.365077 | 0.271003 | 1.261771 |
| L4 | bfloat16 | 1024 | dense | 132.064255 | 132.141438 | 2.181235 | 3.642442 |
| L4 | bfloat16 | 1024 | h2_r12 | 31.853056 | 31.896697 | 0.529745 | 2.474204 |
| L4 | bfloat16 | 1024 | h2_r16 | 32.765440 | 32.805182 | 0.537086 | 2.833629 |
| L4 | bfloat16 | 1024 | h2_adaptive | 31.839232 | 31.876668 | 0.529745 | 2.475279 |
| L4 | bfloat16 | 2048 | dense | 571.398132 | 571.476344 | 8.623686 | 5.291682 |
| L4 | bfloat16 | 2048 | h2_r12 | 86.281731 | 86.350836 | 1.178834 | 2.412612 |
| L4 | bfloat16 | 2048 | h2_r16 | 95.921665 | 95.979525 | 1.208195 | 2.777672 |
| L4 | bfloat16 | 2048 | h2_adaptive | 86.550526 | 86.609376 | 1.178834 | 2.405119 |
| L4 | bfloat16 | 4096 | dense | OOM | — | — | — |
| L4 | bfloat16 | 4096 | h2_r12 | 223.141373 | 223.215637 | 2.500076 | 2.619575 |
| L4 | bfloat16 | 4096 | h2_r16 | 264.081406 | 264.156552 | 3.049530 | 3.311494 |
| L4 | bfloat16 | 4096 | h2_adaptive | 221.686272 | 221.760040 | 2.500076 | 2.636769 |
| L4 | bfloat16 | 8192 | dense | OOM | — | — | — |
| L4 | bfloat16 | 8192 | h2_r12 | 551.123444 | 551.200776 | 6.532957 | 3.779463 |
| L4 | bfloat16 | 8192 | h2_r16 | 715.815430 | 715.897921 | 10.291054 | 5.340808 |
| L4 | bfloat16 | 8192 | h2_adaptive | 549.119476 | 549.192951 | 6.532957 | 3.793256 |
| L4 | bfloat16 | 16384 | dense | OOM | — | — | — |
| L4 | bfloat16 | 16384 | h2_r12 | OOM | — | — | — |
| L4 | bfloat16 | 16384 | h2_r16 | OOM | — | — | — |
| L4 | bfloat16 | 16384 | h2_adaptive | OOM | — | — | — |

### Triton checks

The reference kernels were exercised separately at N = 256 and eight channels. Errors compare against their PyTorch component references.

| GPU | Component | Relative error | Median ms |
|---|---|---:|---:|
| A100 | near_field | 0 | 0.054272 |
| A100 | far_expand | Failed | — |
| A100 | far_expand_fp32 | 0 | 0.093184 |
| L4 | near_field | 0 | 0.100352 |
| L4 | far_expand | Failed | — |
| L4 | far_expand_fp32 | 0 | 0.215552 |

### Stack range diagnostic

For each packed FP16 configuration that returned nonfinite values, a separate paired test uses a new deterministic synthetic input and the same weights in the two runs. Divide both operands by eight before the contraction and divide the following normalization epsilon by 4,096. This leaves the normalized value invariant in real arithmetic. The test only checks finiteness. It does not certify accuracy or replace any original failed measurement.

| GPU | N | Method | Unscaled finite | Rescaled finite |
|---|---:|---|---|---|
| A100-80GB | 2048 | h2_adaptive | False | True |
| A100-80GB | 4096 | h2_r12 | False | True |
| A100-80GB | 4096 | h2_r16 | True | True |
| A100-80GB | 4096 | h2_adaptive | False | True |
| A100-80GB | 8192 | h2_r12 | False | True |
| A100-80GB | 8192 | h2_r16 | False | True |
| L4 | 2048 | h2_adaptive | False | True |
| L4 | 4096 | h2_r12 | False | True |
| L4 | 4096 | h2_r16 | False | True |
| L4 | 8192 | h2_r12 | False | True |
| L4 | 8192 | h2_r16 | False | True |

Ten of eleven unscaled repeat cases produced nonfinite outputs. All eleven returned finite values after rescaling. A100 rank 16 at 4,096 was finite even without scaling in the new draw. The result is consistent with sensitivity to FP16 range. It does not identify a unique failing operation. The original FP16 benchmark rows remain disqualified.

BF16 rank 12 completed the 8,192 stack in 17.058 s on A100 and 54.682 s on L4, both with 7.711 GB peak allocation. Dense prefixes make the adaptive arm infeasible at this size. These results support testing range-safe kernels and validating their accuracy before drawing conclusions about whole-model throughput.

## Modal charges and shutdown

All dollar amounts below come from the Modal billing report by application ID. Phase 0 uses the Phase 1 allowance. The diagnostic that reached its time limit is included.

| Job | Device | Timeout s | Reserved USD | Billed USD | Containers on exit |
|---|---|---:|---:|---:|---:|
| planar-real-p0-1 | L4 | 420 | 0.2322 | 0.07713021 | 0 |
| planar-real-p0-2 | L4 | 150 | 0.1458 | 0.03050480 | 0 |
| planar-real-p0-3 | L4 | 420 | 0.2322 | 0.07858385 | 0 |
| planar-real-p1-4 | A100-80GB | 1650 | 1.7898 | 0.37927947 | 0 |
| planar-real-p2-5 | A100-80GB | 3500 | 3.4918 | 0.67778515 | 0 |
| planar-real-p1-6 | A100-80GB | 350 | 0.5938 | 0.14009952 | 0 |
| planar-real-p3-7 | A100-80GB | 1200 | 1.3758 | 0.32214183 | 0 |
| planar-real-p3-8 | L4 | 1450 | 0.5618 | 0.17035934 | 0 |
| planar-real-p3-9 | A100-80GB | 420 | 0.6582 | 0.11549343 | 0 |
| planar-real-p3-10 | L4 | 870 | 0.3762 | 0.09357707 | 0 |

Phase 1 including the gate cost $0.70559785 of $3. Phase 2 cost $0.67778515 of $4. Phase 3 cost $0.70157167 of $3. **Total $2.08495467**. The final workspace check returned 0 running containers at 2026-12-17T13:33:27.895695+00:00. [Ledger and receipts](results/modal_ledger.json)

## Reproduction and data provenance

The [input panel](results/panel.json) includes sequences, predicted pairs, pair probabilities and accession identifiers. All six folding inputs are the RNA-only single chains in the read-only five-model input collection. The 9G4Q input is the monomer. For the long probes use residues 1–512 of [4V9D entity 1](https://www.rcsb.org/structure/4V9D) and 1–1,024 of entity 25, the 16S and 23S rRNAs from the same ribosome. [RCSB source](https://www.rcsb.org/fasta/entry/4V9D/display). These fragments test length sensitivity. They do not establish whole-ribosome performance.

### Published evidence

The compact archive preserves all reported table entries. In the audit JSON, `singular_rss` pools each singular-value index over leaves by root sum of squares. The spectra retain the energy curves but omit individual leaf vectors. The panel retains the input sequences and selected pairs. Full probability matrices, predictions, checkpoints, logs and intermediate arrays are excluded. The billing ledger describes the original run.

From `real-eval/`, the following commands validate the recorded gate and local numerical controls using Python 3.12, PyTorch, NumPy, SciPy and pytest. No GPU service is invoked. The gate test rechecks stored metrics. Fresh USalign scoring requires the two coordinate arrays generated by the full-rank job.

```sh
PYTHONPATH=.:.. python3 -B -m pytest -q tests
python3 -B verify.py
```

### Original cloud procedure

The full run requires a separate evaluation copy with an empty `results/` directory, a configured Modal workspace with access to the cached image and the checkpoint identified above, and the original RNA inputs and scoring tools. Place the reference checkouts at `../nucleo-crack` and `../nucleo-math-fixes` relative to this directory. The image working directory must contain `release_data/` with the CCD cache and checkpoint. The local preparation and scoring steps additionally require ViennaRNA 2.8.0, the benchmark scoring dependencies, USalign and OpenStructure. The original workspace image is an external dependency, so the public archive alone supports offline verification only.

Each invocation uses one single-use worker with zero automatic retries. The runner reserves the full timeout plus 200 seconds of startup, 90 seconds of shutdown and a transfer allowance. It checks for zero containers before launch and after return. Completed jobs retain their gross reservations in the budget checks. The archived ledger intentionally prevents another complete series under this allocation.

The following is the procedure for a separately budgeted fresh reproduction, in a clean evaluation copy containing the same code, parent PlanarTriMul package, FASTA and read-only sibling references. These commands create new billable jobs. The cached image is `im-g6gTxQYkWF6DbO6Z2HiWEk`. Job numbers in a fresh copy start at 1. The offline commands below assume this fresh numbering. Run the later jobs only after the revised gate passes.

```sh
set -e
export PY=python3 PYTHONPATH=.:.. PYTHONDONTWRITEBYTECODE=1
mkdir -p results
curl -fsSL https://www.rcsb.org/fasta/entry/4V9D/display -o results/4V9D.fasta
"$PY" -B prepare.py
"$PY" -B panel.py
"$PY" -Bu cloud.py gate
"$PY" -B tests/test_nucleo_exact_dropin.py results/planar-real-p0-1/out
"$PY" -Bu cloud.py audit 1650
"$PY" -B summarize_audit.py results/planar-real-p1-2/out
"$PY" -Bu cloud.py fold A100-80GB 3500
"$PY" -Bu cloud.py flash
"$PY" -Bu cloud.py bench A100-80GB 1200
"$PY" -Bu cloud.py bench L4 1450
"$PY" -Bu cloud.py scale A100-80GB 420 results/planar-real-p3-5/out
"$PY" -Bu cloud.py scale L4 870 results/planar-real-p3-6/out
"$PY" -B cloud.py billing
```

For each run, request.json records the frozen checkpoint, source digests and command. Each returned directory contains the outputs and worker log. The ledger contains actual hardware identifiers, per-application billing and receipt checksums. GPU reductions can differ slightly across runs.

After a fresh run, the following commands process the returned files in the separate evaluation copy.

```sh
"$PY" -B validate_flash.py results/planar-real-p1-4/out
"$PY" -B score_folds.py results/planar-real-p2-3/out
"$PY" -B fold_summary.py results/planar-real-p2-3/out
"$PY" -B fold_sensitivity.py
"$PY" -B bench_summary.py results/planar-real-p3-5/out results/planar-real-p3-6/out
```
