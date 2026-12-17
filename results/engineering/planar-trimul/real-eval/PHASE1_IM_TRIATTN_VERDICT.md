# IM-TriAttn decision on frozen Nucleo v1.0.4

© 2026 Vlad-Andrei Pomirleanu

**NO-GO for a general replacement at these settings.** Even with access to the true output when selecting pivots, interpolation leaves substantial far-field error. The centroid bounds usually require refinement. The bias is a better candidate for a separate approximation study. Its spectral energy alone does not demonstrate accurate softmax weights.

## Interpolation and bias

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

## Dual-tree bounds and mass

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
