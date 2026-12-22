(c) 2026 Vlad-Andrei Pomirleanu

# SchurOp v3 results

**All five energy variants improved both relative field errors over the best eligible earlier family on every one of the 16 test cases.** The two-level control had the lowest mean potential error (0.052393). BF16 had the lowest mean force error (0.0259346), very close to the ordinary 16-slot model (0.0259350). The lowest mean energy–force residual was 0.044529 for the 32-slot variant. No variant kept every case below 0.05.

The most useful comparison for the million-site scan is between the 32-slot and two-level variants. The former had the lowest potential error and the latter the lowest force error. The two-level variant was also the fastest energy model on this input. Every new scan measurement met both memory thresholds. All six variants took longer than v2-32 for a scan forward and for a supervised update.

**Scope of the result.** The implementation augments the requested site-based charge dressings with eight spatially localized channels of a global projected mode. These increase effective rank and density-dependent work beyond a finite site-only pivot expansion. The [development decomposition](research.md) shows that the added terms dominate both checked predictions. The results describe this full construction. They do not establish an advantage from three tiers alone. The force uses the derivative of the energy for fixed discrete choices and an estimated screening tangent. The finite-displacement results qualify any claim of exact conservation.

[All 23 comparisons](COMPARISONS.md) · [Per-seed records](results/metrics.csv) · [Regional data](results/regions.csv) · [Figure index](README.md) · [Equations](MATHEMATICS.md)

## How to read the comparison

The [complete tables](COMPARISONS.md) include all 23 distinct inputs. The [seed records](results/metrics.csv) also include capacity exclusions. Each comparison uses the same inputs for every family in that table. The 16-case test set has five sizes each for 7K00, 4V88 and amorphous silicon, plus the 142,090-site 7K00 structure. The 12-point scaling sequence includes five of those silicon cases. The million-site scan is a separate scaling input. It has no displacement score.

The error columns use the following conventions.

- **u** is the relative Euclidean potential error. **F** is the corresponding force error over all three components. A zero prediction gives one for either relative error if the reference norm is nonzero.
- **Force MAE** is the mean absolute error per component. **Force RMSD** is the square root of the mean squared length of the force error per site. **Cosine** is the mean per-site cosine, with the original denominator floor of 10⁻¹⁶. Higher cosine is better.
- **Residual** or **res** is the norm of the mismatch between three energy slopes and the corresponding negative force projections, divided by the sum of their norms plus 10⁻¹⁵. The calculation uses centered displacements of 1/128 Å per site with the original random directions. Each displacement rebuilds the layout and resamples screening. The [measurement code](scripts/probe.py) evaluates the same finite-difference formula for the three seeds together.
- Each error is computed within an input and seed. Tables give the mean over seeds and then the unweighted mean over the named cases. Thus one 512-site case and one 142,090-site case have the same weight. Durations use medians over the three seeds unless stated otherwise. Bold entries compare unrounded values in the same column. A missing measurement never counts as a win.

The three seeds repeat optimization on the same examples. The cases include related crops, and the large scan is a single point set. No number here estimates population uncertainty across independent structures. In particular a small change of rank across three seeds does not establish a precision or hierarchy advantage.

## Matched fits and selection

All 18 new fits completed 4,000 AdamW updates each, giving 72,000 retained training updates. Each used the same 24 crops and six validation crops as Dense-TriMul. The 4,000 ordered draws and rate sequence match the earlier records seed by seed. The [handoff](handoff.md) gives the digests and the optimizer settings. A restart during fitting interrupted Det16 seed 29. The same frozen command checked the ten completed fits and restarted the incomplete seed at step zero.

The first strict minimum of 17 validation measurements selected each checkpoint. The loss is the mean squared potential error plus 12 times the mean squared force component error, averaged equally over validation crops. The three step columns identify the selection for seeds 13, 29 and 53. Initial, selected and final values average those seeds. SD is the sample standard deviation of the repeated selected losses.

| Family | Step 13 | Step 29 | Step 53 | Initial | Selected | Seed SD | Update 4,000 |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| Dense-TriMul | 4,000 | 3,000 | 3,750 | 0.22778000 | 0.03531274 | 0.00356644 | 0.03730129 |
| Pairmixer | 4,000 | 3,750 | 2,500 | 0.22055593 | 0.04800289 | 0.01408871 | 0.04883526 |
| PaiNN | 3,500 | 3,000 | 250 | 0.20333601 | 0.03475813 | 0.02115642 | 0.05116708 |
| GeoLinAttn | 3,250 | 2,000 | 2,500 | 0.22294114 | 0.03830520 | 0.00133154 | 0.04027601 |
| Point-FNO-3D | 500 | 1,500 | 2,750 | 0.21600159 | 0.06579291 | 0.00305029 | 0.07198152 |
| SchurOp-v1-16 | 3,500 | 750 | 500 | 0.19203210 | 0.07228726 | 0.00542463 | 0.07839785 |
| SchurOp-v1-32 | 2,250 | 750 | 2,250 | 0.19217772 | 0.06711384 | 0.00463660 | 0.07387638 |
| SchurOp-v2-16 | 3,750 | 3,750 | 3,250 | 0.19360786 | 0.01025378 | 0.00062452 | 0.01069529 |
| SchurOp-v2-32 | 3,000 | 3,750 | 4,000 | 0.19371005 | 0.00800946 | 0.00157069 | 0.00814055 |
| SchurOp-v2-BF16 | 3,750 | 4,000 | 2,750 | 0.19361081 | 0.01148737 | 0.00200198 | 0.01176998 |
| SchurOp-v2-Det16 | 2,250 | 4,000 | 3,250 | 0.19360786 | 0.00922376 | 0.00123678 | 0.00978394 |
| Global-v2-16 | 4,000 | 3,500 | 4,000 | 0.19348643 | 0.00875570 | 0.00161618 | 0.00877394 |
| Random-v2-16 | 3,750 | 2,750 | 2,000 | 0.19339896 | 0.01015383 | 0.00081621 | 0.01149410 |
| SchurOp-v3-16 | 3,250 | 2,750 | 2,750 | 0.01402178 | 0.00009383 | 0.00000105 | 0.00010028 |
| SchurOp-v3-32 | 3,250 | 2,750 | 2,750 | 0.01401776 | 0.00009464 | 0.00000186 | 0.00010037 |
| SchurOp-v3-BF16 | 3,250 | 2,750 | 2,750 | 0.01402169 | 0.00009379 | 0.00000106 | 0.00010028 |
| SchurOp-v3-Det16 | 3,250 | 2,750 | 2,750 | 0.01402178 | 0.00009383 | 0.00000105 | 0.00010028 |
| DirectForce-v3-16 | 750 | 750 | 1,000 | 0.04012009 | 0.00341302 | 0.00002777 | 0.00367526 |
| TwoLevelNoMeso-v3-16 | 3,250 | 2,750 | 2,750 | 0.01402013 | 0.00009404 | 0.00000153 | 0.00010003 |

These six rows give the selected validation losses by seed. Min and max are the smallest and largest sums of synchronized training-step times for a complete fit, excluding validation and layout preparation. The two memory columns give the largest step active allocation and the largest process-plus-device observation over those fits. They describe the original training crops. The large-order timing trials use a separate optimizer on a single input.

| Family | Loss 13 | Loss 29 | Loss 53 | Min s | Max s | Active GB | Combined GB |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| SchurOp-v3-16 | 0.000094555 | 0.000094302 | 0.000092618 | 100.33 | 176.66 | 0.6744 | 1.1456 |
| SchurOp-v3-32 | 0.000094974 | 0.000096319 | 0.000092636 | 106.35 | 115.10 | 0.6898 | 1.1693 |
| SchurOp-v3-BF16 | 0.000094542 | 0.000094262 | 0.000092577 | 102.15 | 131.76 | 0.6961 | 1.1713 |
| SchurOp-v3-Det16 | 0.000094556 | 0.000094302 | 0.000092618 | 94.44 | 211.68 | 0.7129 | 1.1954 |
| DirectForce-v3-16 | 0.003406534 | 0.003389058 | 0.003443459 | 30.95 | 31.03 | 0.3253 | 0.7357 |
| TwoLevelNoMeso-v3-16 | 0.000094504 | 0.000095275 | 0.000092330 | 73.22 | 76.39 | 0.6844 | 1.1381 |

All five energy variants selected updates 3,250, 2,750 and 2,750 in seed order. DirectForce selected 750, 750 and 1,000. BF16 gave the smallest mean selected loss, 0.034% below v3-16. Det16 and v3-16 differed by less than one part per million of the mean loss. The 32-slot mean was 0.87% higher than the 16-slot mean. The two-level mean was 0.23% higher. These differences are small relative to the variation between seeds. DirectForce had 36.4 times the selected loss of v3-16. Its force rule changes the loss surface and the 26 auxiliary coefficients have a different role.

## Six common cases

Only the six 512-site and 2,048-site cases admit every model under the original pair-storage policy. This is the direct comparison with Dense-TriMul and Pairmixer. No extrapolation supplies their missing larger rows.

| Family | u | F | Force MAE | Cosine | Force RMSD | Residual |
| --- | ---: | ---: | ---: | ---: | ---: | ---: |
| Dense-TriMul | 0.303700 | 0.614785 | 0.0181583 | 0.653730 | 0.0448048 | 0.900096 |
| Pairmixer | 0.483466 | 0.629309 | 0.0185424 | 0.645520 | 0.0453845 | 0.932327 |
| PaiNN | 0.405704 | 0.348649 | 0.0109953 | 0.834053 | 0.0263080 | 0.792123 |
| GeoLinAttn | 0.387051 | 0.665449 | 0.0199275 | 0.603299 | 0.0483484 | 0.906063 |
| Point-FNO-3D | 0.549956 | 0.831139 | 0.0257325 | 0.458022 | 0.0613898 | 0.920188 |
| SchurOp-v1-16 | 0.583206 | 0.951812 | 0.0290304 | 0.202361 | 0.0722005 | 0.962185 |
| SchurOp-v1-32 | 0.525553 | 0.930034 | 0.0279499 | 0.350500 | 0.0680524 | 0.970715 |
| SchurOp-v2-16 | 0.175855 | 0.188663 | 0.0057501 | 0.926722 | 0.0142902 | 0.676147 |
| SchurOp-v2-32 | 0.168802 | 0.191157 | 0.0057692 | 0.927537 | 0.0144187 | 0.741605 |
| SchurOp-v2-BF16 | 0.198480 | 0.208913 | 0.0063291 | 0.924843 | 0.0159306 | 0.730169 |
| SchurOp-v2-Det16 | 0.192712 | 0.195268 | 0.0059101 | 0.931039 | 0.0149045 | 0.649175 |
| Global-v2-16 | 0.216463 | 0.199396 | 0.0060513 | 0.930743 | 0.0152331 | 0.637584 |
| Random-v2-16 | 0.214905 | 0.209716 | 0.0063962 | 0.924612 | 0.0160881 | 0.714514 |
| SchurOp-v3-16 | 0.015514 | 0.021528 | 0.0006385 | 0.998440 | 0.0016482 | 0.021846 |
| SchurOp-v3-32 | 0.015650 | 0.021676 | 0.0006415 | **0.998508** | 0.0016618 | 0.018787 |
| SchurOp-v3-BF16 | 0.015514 | **0.021528** | **0.0006385** | 0.998439 | **0.0016482** | 0.023827 |
| SchurOp-v3-Det16 | **0.015514** | 0.021528 | 0.0006385 | 0.998440 | 0.0016482 | 0.021855 |
| DirectForce-v3-16 | 0.020009 | 0.441520 | 0.0125666 | 0.850868 | 0.0327528 | 0.251052 |
| TwoLevelNoMeso-v3-16 | 0.015516 | 0.021605 | 0.0006398 | 0.998490 | 0.0016553 | **0.012312** |

Across these six tests, v3-16 reduced the mean potential error by 94.89% and the mean relative force error by 96.50% against Dense-TriMul. The ratios of the earlier dense time to v3-16 time ranged from 3.12 to 34.17 for forward and from 4.53 to 67.09 for a supervised step. With preparation included, the forward ratios ranged from 3.27 to 20.69. These are ratios within matched cases.

## Sixteen test cases

The 17 families with complete test coverage can be compared on the same set. The scan does not enter these averages.

| Family | u | F | Force MAE | Cosine | Force RMSD | Residual |
| --- | ---: | ---: | ---: | ---: | ---: | ---: |
| PaiNN | 0.471418 | 0.355538 | 0.0117009 | 0.828059 | 0.0282107 | 0.842998 |
| GeoLinAttn | 0.475282 | 0.672130 | 0.0211688 | 0.588925 | 0.0516081 | 0.913857 |
| Point-FNO-3D | 0.735620 | 0.993963 | 0.0337540 | 0.302937 | 0.0792131 | 0.927006 |
| SchurOp-v1-16 | 0.633153 | 0.944470 | 0.0302500 | 0.201905 | 0.0754247 | 0.972687 |
| SchurOp-v1-32 | 0.590716 | 0.915733 | 0.0290118 | 0.347480 | 0.0709188 | 0.968122 |
| SchurOp-v2-16 | 0.611981 | 0.337058 | 0.0115095 | 0.817915 | 0.0270575 | 0.818182 |
| SchurOp-v2-32 | 0.445520 | 0.337373 | 0.0112349 | 0.812620 | 0.0263721 | 0.866101 |
| SchurOp-v2-BF16 | 0.601266 | 0.346602 | 0.0117767 | 0.823155 | 0.0279677 | 0.816127 |
| SchurOp-v2-Det16 | 0.471775 | 0.358933 | 0.0123447 | 0.806183 | 0.0286306 | 0.818090 |
| Global-v2-16 | 0.582817 | 0.390909 | 0.0135667 | 0.786812 | 0.0313410 | 0.790265 |
| Random-v2-16 | 0.502536 | 0.351896 | 0.0120238 | 0.812317 | 0.0280537 | 0.817253 |
| SchurOp-v3-16 | 0.052562 | 0.025935 | 0.0008025 | 0.998021 | 0.0020692 | 0.076056 |
| SchurOp-v3-32 | 0.052494 | 0.025999 | 0.0008038 | **0.998074** | 0.0020740 | **0.044529** |
| SchurOp-v3-BF16 | 0.052563 | **0.025935** | 0.0008025 | 0.998021 | **0.0020692** | 0.076780 |
| SchurOp-v3-Det16 | 0.052562 | 0.025935 | 0.0008025 | 0.998021 | 0.0020692 | 0.076058 |
| DirectForce-v3-16 | 0.057603 | 0.476259 | 0.0141808 | 0.821661 | 0.0369082 | 0.328570 |
| TwoLevelNoMeso-v3-16 | **0.052393** | 0.025942 | **0.0008020** | 0.998062 | 0.0020695 | 0.047419 |

SchurOp-v3-16 averaged 0.052562 for potential and 0.025935 for force. These are reductions of 88.20% against the previous lowest potential mean (v2-32, 0.445520) and 92.31% against the previous lowest force mean (v2-16, 0.337058). Against the same v2-32 model, the reductions in u, F and residual were 88.20%, 92.31% and 91.22%, respectively.

### Dependence on size

Small denotes nine tests through 8,192 sites. Large denotes the seven tests from 32,768 through 142,090. Only cases from the test set enter these two groups.

| Family | Small u | Small F | Small res | Large u | Large F | Large res |
| --- | ---: | ---: | ---: | ---: | ---: | ---: |
| PaiNN | 0.417087 | 0.349759 | 0.832776 | 0.541272 | 0.362967 | 0.856142 |
| GeoLinAttn | 0.412944 | 0.670162 | 0.913367 | 0.555431 | 0.674660 | 0.914486 |
| Point-FNO-3D | 0.599521 | 0.857238 | 0.933426 | 0.910604 | 1.169751 | 0.918752 |
| SchurOp-v1-16 | 0.597074 | 0.950404 | 0.968338 | 0.679539 | 0.936841 | 0.978278 |
| SchurOp-v1-32 | 0.550360 | 0.926500 | 0.959698 | 0.642602 | 0.901889 | 0.978952 |
| SchurOp-v2-16 | 0.227600 | 0.215330 | 0.747739 | 1.106186 | 0.493565 | 0.908751 |
| SchurOp-v2-32 | 0.241681 | 0.228475 | 0.798370 | 0.707598 | 0.477384 | 0.953184 |
| SchurOp-v2-BF16 | 0.264881 | 0.240755 | 0.788322 | 1.033761 | 0.482690 | 0.851875 |
| SchurOp-v2-Det16 | 0.257867 | 0.242095 | 0.750039 | 0.746800 | 0.509153 | 0.905586 |
| Global-v2-16 | 0.278668 | 0.244027 | 0.719389 | 0.973866 | 0.579758 | 0.881391 |
| Random-v2-16 | 0.271261 | 0.240246 | 0.794654 | 0.799889 | 0.495446 | 0.846307 |
| SchurOp-v3-16 | 0.024197 | 0.022524 | 0.056977 | 0.089031 | 0.030320 | 0.100585 |
| SchurOp-v3-32 | 0.024280 | 0.022661 | **0.037070** | 0.088769 | 0.030291 | **0.054121** |
| SchurOp-v3-BF16 | 0.024198 | **0.022524** | 0.056480 | 0.089032 | 0.030319 | 0.102879 |
| SchurOp-v3-Det16 | 0.024197 | 0.022524 | 0.056982 | 0.089031 | 0.030320 | 0.100585 |
| DirectForce-v3-16 | 0.028454 | 0.455366 | 0.297277 | 0.095081 | 0.503120 | 0.368804 |
| TwoLevelNoMeso-v3-16 | **0.024127** | 0.022605 | 0.041269 | **0.088735** | **0.030233** | 0.055325 |

Across the nine smaller cases, v3-16 reduced mean potential and force error by 89.37% and 89.54% relative to v2-16. At 32,768 sites the v3-16 force error was 0.02495 on 4V88, 0.02676 on 7K00 and 0.03911 on silicon. Across the seven large tests the v3-16 means were 0.08903 for potential and 0.03032 for force, compared with 0.70760 and 0.47738 for v2-32. The earlier leader on the seven cases alone was PaiNN with 0.54127 and 0.36297. On the full 142,090-site 7K00 case, u fell from 0.80566 to 0.09126 and F fell from 0.41650 to 0.02782 relative to v2-32.

There is still size dependence. On the 131,072- and 262,144-site silicon scaling cases, v3-16 potential errors were 0.13611 and 0.16522 and force errors were 0.04461 and 0.04846. At 262,144 the corresponding v2-32 errors were 1.05002 and 0.80522. These scaling cases do not enter the 16-case mean.

### Variation by seed and case

For each seed the 16 test errors are averaged equally. Values show the arithmetic mean and sample standard deviation over these three means. Each win counts a strictly best three-seed case mean among eligible families. The [case tables](COMPARISONS.md) identify each winning measurement.

| Family | u ± SD | F ± SD | res ± SD | u wins | F wins | res wins |
| --- | ---: | ---: | ---: | ---: | ---: | ---: |
| PaiNN | 0.47142 ± 0.08225 | 0.35554 ± 0.16555 | 0.84300 ± 0.02713 | 0 | 0 | 0 |
| GeoLinAttn | 0.47528 ± 0.01317 | 0.67213 ± 0.01406 | 0.91386 ± 0.01937 | 0 | 0 | 0 |
| Point-FNO-3D | 0.73562 ± 0.03007 | 0.99396 ± 0.06990 | 0.92701 ± 0.01331 | 0 | 0 | 0 |
| SchurOp-v1-16 | 0.63315 ± 0.01532 | 0.94447 ± 0.15224 | 0.97269 ± 0.02993 | 0 | 0 | 0 |
| SchurOp-v1-32 | 0.59072 ± 0.01312 | 0.91573 ± 0.10774 | 0.96812 ± 0.01713 | 0 | 0 | 0 |
| SchurOp-v2-16 | 0.61198 ± 0.18907 | 0.33706 ± 0.02473 | 0.81818 ± 0.03041 | 0 | 0 | 0 |
| SchurOp-v2-32 | 0.44552 ± 0.09471 | 0.33737 ± 0.00998 | 0.86610 ± 0.02271 | 0 | 0 | 0 |
| SchurOp-v2-BF16 | 0.60127 ± 0.28488 | 0.34660 ± 0.05905 | 0.81613 ± 0.04950 | 0 | 0 | 0 |
| SchurOp-v2-Det16 | 0.47178 ± 0.03511 | 0.35893 ± 0.02164 | 0.81809 ± 0.01803 | 0 | 0 | 0 |
| Global-v2-16 | 0.58282 ± 0.12916 | 0.39091 ± 0.05554 | 0.79026 ± 0.02458 | 0 | 0 | 0 |
| Random-v2-16 | 0.50254 ± 0.08080 | 0.35190 ± 0.04733 | 0.81725 ± 0.02141 | 0 | 0 | 0 |
| SchurOp-v3-16 | 0.05256 ± 0.00023 | 0.02593 ± 0.00014 | 0.07606 ± 0.01690 | 1 | 0 | 1 |
| SchurOp-v3-32 | 0.05249 ± 0.00031 | 0.02600 ± 0.00016 | 0.04453 ± 0.00181 | 3 | 1 | 8 |
| SchurOp-v3-BF16 | 0.05256 ± 0.00023 | 0.02593 ± 0.00014 | 0.07678 ± 0.01727 | 0 | 7 | 0 |
| SchurOp-v3-Det16 | 0.05256 ± 0.00023 | 0.02593 ± 0.00014 | 0.07606 ± 0.01690 | 1 | 2 | 1 |
| DirectForce-v3-16 | 0.05760 ± 0.00129 | 0.47626 ± 0.00223 | 0.32857 ± 0.00526 | 1 | 0 | 0 |
| TwoLevelNoMeso-v3-16 | 0.05239 ± 0.00029 | 0.02594 ± 0.00019 | 0.04742 ± 0.01800 | 10 | 6 | 6 |

TwoLevelNoMeso had the lowest potential error on ten of the 16 inputs. BF16 had the lowest force error on seven. The 32-slot variant had the lowest residual on eight. The small mean force difference between BF16 and v3-16 (3.83 × 10⁻⁷) is much smaller than the variation across the three seed means.

### Comparison with the best earlier result for each case

For each input and each measure, the reference is the lowest three-seed mean of any eligible earlier family. The reference may change with the input and measure. A joint win requires both lower potential and lower force errors on the same input. The three denominators are 16 test, seven large and six common cases.

| Family | Test u | Test F | Joint | Large u | Large F | Common u | Common F | Common joint |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| SchurOp-v3-16 | 16 | 16 | 16 | 7 | 7 | 6 | 6 | 6 |
| SchurOp-v3-32 | 16 | 16 | 16 | 7 | 7 | 6 | 6 | 6 |
| SchurOp-v3-BF16 | 16 | 16 | 16 | 7 | 7 | 6 | 6 | 6 |
| SchurOp-v3-Det16 | 16 | 16 | 16 | 7 | 7 | 6 | 6 | 6 |
| DirectForce-v3-16 | 16 | 0 | 0 | 7 | 0 | 6 | 0 | 0 |
| TwoLevelNoMeso-v3-16 | 16 | 16 | 16 | 7 | 7 | 6 | 6 | 6 |

Each of the five energy variants had lower potential error, force error and displacement residual than any earlier eligible family on every test case. DirectForce also beat every earlier potential and residual mean on each case, but never had a lower force error than the best earlier family for that case. These are comparisons of case means. They are separate from the seed-by-seed comparisons below.

## Energy consistency

The 0.05 criterion applied to the three-case development mean. The columns below also use 0.05 as a diagnostic threshold for test cases and individual seed observations. There are 16 case means and 48 individual observations per family. The worst seed column identifies the input and seed with the highest residual. The [directional decomposition](research.md) examines the stored energy slopes and force projections.

| Family | Mean | Case median | Worst case | Worst mean | Cases > 0.05 | Seed rows > 0.05 | Worst seed | Worst value |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| PaiNN | 0.842998 | 0.885974 | aSi · 8,192 | 0.970295 | 16 | 48 | 4V88 · 65,536 / 13 | 0.999180 |
| SchurOp-v2-16 | 0.818182 | 0.889578 | 7K00 · 8,192 | 0.993899 | 16 | 48 | aSi · 32,768 / 29 | 0.999037 |
| SchurOp-v2-32 | 0.866101 | 0.938813 | 7K00 · 142,090 | 0.993534 | 16 | 48 | 7K00 · 142,090 / 53 | 0.998894 |
| SchurOp-v3-16 | 0.076056 | 0.044449 | aSi · 8,192 | 0.222974 | 7 | 23 | aSi · 32,768 / 29 | 0.264150 |
| SchurOp-v3-32 | 0.044529 | 0.023523 | 7K00 · 142,090 | 0.142802 | 6 | 16 | aSi · 8,192 / 29 | 0.183765 |
| SchurOp-v3-BF16 | 0.076780 | 0.046333 | aSi · 8,192 | 0.212833 | 7 | 24 | aSi · 32,768 / 29 | 0.268649 |
| SchurOp-v3-Det16 | 0.076058 | 0.044448 | aSi · 8,192 | 0.222973 | 7 | 23 | aSi · 32,768 / 29 | 0.264146 |
| DirectForce-v3-16 | 0.328570 | 0.325453 | aSi · 8,192 | 0.483240 | 16 | 48 | 4V88 · 65,536 / 29 | 0.516887 |
| TwoLevelNoMeso-v3-16 | 0.047419 | 0.027923 | aSi · 8,192 | 0.190366 | 6 | 15 | aSi · 8,192 / 13 | 0.230507 |

SchurOp-v3-16 averaged 0.076056 across the test set. Seven of the 16 case means and 23 of the 48 seed observations exceeded 0.05. Its mean rose from 0.056977 across the nine smaller cases to 0.100585 across the seven larger ones. The full 7K00 residual was 0.188425 even though its relative force error was 0.027821.

For v3-16, all three 8,192-site case means exceeded 0.05. On silicon at 8,192 sites the mean ratio of energy-slope to force-projection norms was 0.979, but the mean directional cosine was only 0.898. At 32,768 sites the same quantities were 1.463 and 0.988. The two failures have different numerical signatures. The stored probe values do not isolate the effect of changes in neighbor order, pivots or screening.

Doubling the pivot capacity lowered the test mean residual to 0.044529. All three seed means were below 0.05 (0.04272, 0.04633, 0.04454), but six of the 16 case means still exceeded that value. The largest mean residual for v3-32 was 0.142802 on the full 7K00 structure. The mean over the seven large tests, 0.054121, also exceeded 0.05.

## Controlled changes

Each difference subtracts the v3-16 value from the named alternative. Negative differences favor the alternative. The last three columns count lower three-seed case means for that alternative. All rows use the same seed IDs, draws, inputs and reference values.

| Compared with v3-16 | Set | Δu | ΔF | Δres | Lower u | Lower F | Lower res |
| --- | --- | ---: | ---: | ---: | ---: | ---: | ---: |
| DirectForce-v3-16 | All | +0.00504098 | +0.45032360 | +0.25251450 | 1 / 16 | 0 / 16 | 0 / 16 |
| DirectForce-v3-16 | Large | +0.00605004 | +0.47280006 | +0.26821891 | 0 / 7 | 0 / 7 | 0 / 7 |
| TwoLevelNoMeso-v3-16 | All | -0.00016917 | +0.00000730 | -0.02863714 | 13 / 16 | 7 / 16 | 13 / 16 |
| TwoLevelNoMeso-v3-16 | Large | -0.00029667 | -0.00008682 | -0.04526065 | 7 / 7 | 3 / 7 | 5 / 7 |
| SchurOp-v3-32 | All | -0.00006855 | +0.00006398 | -0.03152638 | 13 / 16 | 4 / 16 | 13 / 16 |
| SchurOp-v3-32 | Large | -0.00026247 | -0.00002933 | -0.04646481 | 7 / 7 | 2 / 7 | 6 / 7 |
| SchurOp-v3-BF16 | All | +0.00000088 | -3.834e-07 | +0.00072408 | 5 / 16 | 12 / 16 | 5 / 16 |
| SchurOp-v3-BF16 | Large | +0.00000088 | -0.00000069 | +0.00229368 | 1 / 7 | 6 / 7 | 1 / 7 |
| SchurOp-v3-Det16 | All | -3.321e-10 | -9.196e-10 | +0.00000260 | 8 / 16 | 12 / 16 | 7 / 16 |
| SchurOp-v3-Det16 | Large | +3.134e-09 | +4.243e-11 | +1.424e-07 | 3 / 7 | 4 / 7 | 4 / 7 |

**The trial did not establish an advantage for the middle tier.** The 16-slot two-level variant reduced the v3-16 mean potential error by 0.32% and its mean residual by 37.65%. Mean force error increased by 0.028%. It had the lowest mean errors on the seven large tests, u 0.088735 and F 0.030233. Its 0.055325 residual on those seven exceeded 0.05. Its residual on all 16 was 0.047419, including one seed mean of 0.066419. Replacing the intermediate slots also doubles global capacity, so their separate effects remain unresolved.

Relative to DirectForce, v3-16 reduced the mean test force error by 94.55% and the mean displacement residual by 76.85%. Its force error and residual were lower on all 48 matched observations. The DirectForce residual averaged 0.328570, well below the v2-32 value of 0.866101. Its relative force error averaged 0.476259, worse than v2-32 (0.337373), v2-16 (0.337058) and PaiNN (0.355538). It beat v2-32 on force in only two cases. The control reallocates 26 coefficients to the force gates and selected much earlier checkpoints. The comparison concerns this particular head and fitting rule.

Doubling the pivot capacity reduced the mean residual by 41.45% relative to v3-16. The v3-32 potential mean was 0.13% lower, and its force mean was 0.25% higher. It improved potential on all seven large cases but improved force on only two of them. The 16-case field comparisons therefore do not support a blanket accuracy gain from more slots.

BF16 increased mean potential error by 0.00000088 and reduced mean force error by 0.00000038 relative to v3-16. The largest absolute changes of case means were 0.00000372 and 0.00000253 for the two field errors, both at 4V88 8,192. The largest residual change was 0.01033 at 7K00 142,090. Small differences in the field errors do not imply the same agreement in a difference of two nearly equal energies.

Det16 and standard v3-16 were very close numerically. Their largest absolute differences in the 16 case means were 1.88 × 10⁻⁸ for u, 6.67 × 10⁻⁹ for F and 1.90 × 10⁻⁵ for residual. None of the 69 Det16 predictions had the same digest as the corresponding ordinary v3-16 prediction. The determinism requirement concerns repeated evaluations of Det16 itself.

## The million-site scan

This input was reserved for field accuracy and systems measurements. It is absent from the model selection, test averages and conservation probes. The individual seed values matter because the earlier force errors have large dispersion.

| Family | u 13 | u 29 | u 53 | u mean | F 13 | F 29 | F 53 | F mean |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| PaiNN | 0.970996 | 1.008478 | 0.979919 | 0.986465 | 1.001300 | 1.026989 | 0.997660 | 1.008649 |
| SchurOp-v1-16 | 0.899510 | 0.902072 | 0.911986 | 0.904523 | 0.986691 | 1.002533 | 1.002351 | 0.997191 |
| SchurOp-v2-16 | 0.850322 | 0.769970 | 0.790929 | 0.803740 | 1.273945 | 4.943247 | 4.050308 | 3.422500 |
| SchurOp-v2-32 | 0.893358 | 0.827520 | 0.847121 | 0.856000 | 1.205138 | 3.015074 | 2.495240 | 2.238484 |
| SchurOp-v2-BF16 | 0.792401 | 0.778723 | 0.823773 | 0.798299 | 1.605424 | 1.321325 | 2.832897 | 1.919882 |
| SchurOp-v2-Det16 | 0.869922 | 0.797199 | 0.844835 | 0.837319 | 2.021798 | 2.362737 | 17.005066 | 7.129867 |
| SchurOp-v3-16 | 0.125417 | 0.130259 | 0.132162 | 0.129279 | 0.120311 | 0.124531 | 0.125456 | 0.123433 |
| SchurOp-v3-32 | 0.045410 | 0.044477 | 0.044188 | **0.044691** | 0.061204 | 0.049801 | 0.049534 | 0.053513 |
| SchurOp-v3-BF16 | 0.125424 | 0.130263 | 0.132162 | 0.129283 | 0.120314 | 0.124531 | 0.125459 | 0.123435 |
| SchurOp-v3-Det16 | 0.125417 | 0.130259 | 0.132162 | 0.129279 | 0.120311 | 0.124531 | 0.125456 | 0.123433 |
| DirectForce-v3-16 | 0.127306 | 0.134996 | 0.132216 | 0.131506 | 0.776741 | 0.768028 | 0.773890 | 0.772886 |
| TwoLevelNoMeso-v3-16 | 0.045461 | 0.044588 | 0.044368 | 0.044805 | 0.060699 | 0.049899 | 0.049225 | **0.053274** |

At 1,048,576 sites v3-16 averaged 0.129279 for potential and 0.123433 for force. Against v2-32, the reductions were 84.90% and 94.49%. The v2-32 relative force error ranged from 1.20514 to 3.01507, compared with 0.12031 to 0.12546 for v3-16. Mean force cosine increased from 0.43967 to 0.99062. The similarity of three new seed results on this scan is evidence about optimization variation on this point set. It gives no estimate of variation across different scans.

The 32-slot result was materially different on the scan. Its mean potential error was 0.044691 and force error was 0.053513. Relative to v3-16, the decreases were 65.43% and 56.65%. Against v2-32, they were 94.78% and 97.61%. Each of the three v3-32 scan force errors was lower than every corresponding v3-16 value. The comparison changes all three pivot capacities at once.

TwoLevelNoMeso had the smallest scan force error, 0.053274, and slightly higher potential error than v3-32, 0.044805. Both have 12 global pivots. The scan comparison provides no evidence that the extra 1,024-site partition is necessary for the improvement at this density. No conservation residual was measured for this scaling-only input.

### Spatial subsets at seed 13

For 7K00 at 142,090 sites, the inner set contains the 106,567 sites below the 75th percentile of radius about the centroid (97.298470 Å). The outer set contains 35,523 sites at or above that radius. For the scan, 1,027,481 of 1,048,576 sites (97.99%) have their nearest other site closer than 0.4 Å. The other 21,095 sites form the second set. The minimum spacing is 0.044209 Å and the median is 0.343115 Å.

Each relative error uses its own subset reference norm. Population-weighting these ratios does not give the global relative norm. Earlier comparisons use the only shared seed with retained fields. This is a comparison of sites classified by spacing. It does not isolate pairwise force contributions.

| Family | 7K00 inner u | Inner F | Outer u | Outer F | Scan < 0.4 u | < 0.4 F | ≥ 0.4 u | ≥ 0.4 F |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| SchurOp-v1-16 | 0.622310 | 0.646211 | 0.621235 | 0.617639 | 0.899319 | 0.986725 | 0.910868 | 0.984052 |
| PaiNN | 0.465024 | 0.241637 | 0.451910 | 0.224802 | 0.970981 | 1.001353 | 0.971863 | 0.997129 |
| SchurOp-v2-32 | 0.603862 | 0.454930 | 0.601645 | 0.473169 | 0.892604 | 1.210936 | 0.937313 | 0.608642 |
| SchurOp-v3-16 | 0.092725 | 0.027411 | 0.086663 | 0.026519 | 0.125322 | 0.120268 | 0.130983 | 0.123580 |
| SchurOp-v3-32 | **0.092481** | 0.026935 | 0.087023 | 0.026066 | **0.045390** | 0.061077 | **0.046549** | 0.070361 |
| SchurOp-v3-BF16 | 0.092726 | 0.027413 | **0.086663** | 0.026521 | 0.125329 | 0.120271 | 0.130990 | 0.123585 |
| SchurOp-v3-Det16 | 0.092725 | 0.027411 | 0.086663 | 0.026519 | 0.125322 | 0.120268 | 0.130983 | 0.123580 |
| DirectForce-v3-16 | 0.096803 | 0.438836 | 0.093084 | 0.406494 | 0.127213 | 0.777040 | 0.132769 | 0.753272 |
| TwoLevelNoMeso-v3-16 | 0.092620 | **0.026836** | 0.087106 | **0.025944** | 0.045441 | **0.060570** | 0.046631 | **0.069922** |

For v2-32 at seed 13 the 7K00 outer force error (0.47317) was modestly higher than the inner error (0.45493). Its outer relative potential error (0.60165) was slightly lower than the inner error (0.60386). These aggregated values do not demonstrate a universal increase in potential error at the rim. V3-16 gave 0.02652 outer force error and 0.02741 inner force error on the same seed.

At seed 13 the scan force error of v2-32 was 1.21094 below 0.4 Å and 0.60864 at or above 0.4 Å. The corresponding v3-16 errors were 0.12027 and 0.12358. The sharp escalation on the densely spaced sites disappeared on this input. This comparison combines the new short-range basis, localization, screening derivative and other changes. It cannot attribute the improvement uniquely to softening.

### Spatial subsets over all three new seeds

Each cell averages the three within-region ratios. The [regional records](results/regions.csv) retain the separate MAE, cosine and RMSD as well.

| Family | 7K00 inner u | Inner F | Outer u | Outer F | Scan < 0.4 u | < 0.4 F | ≥ 0.4 u | ≥ 0.4 F |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| SchurOp-v3-16 | 0.092598 | 0.028049 | **0.086724** | 0.027057 | 0.129191 | 0.123410 | 0.134446 | 0.125189 |
| SchurOp-v3-32 | **0.092213** | 0.027410 | 0.087027 | 0.026500 | **0.044652** | 0.053374 | **0.046994** | 0.063317 |
| SchurOp-v3-BF16 | 0.092599 | 0.028048 | 0.086725 | 0.027056 | 0.129195 | 0.123412 | 0.134450 | 0.125192 |
| SchurOp-v3-Det16 | 0.092598 | 0.028049 | 0.086724 | 0.027057 | 0.129191 | 0.123410 | 0.134446 | 0.125189 |
| DirectForce-v3-16 | 0.096600 | 0.438865 | 0.092934 | 0.407266 | 0.131416 | 0.773183 | 0.136747 | 0.749634 |
| TwoLevelNoMeso-v3-16 | 0.092393 | **0.027360** | 0.087145 | **0.026389** | 0.044766 | **0.053135** | 0.047098 | **0.063098** |

For v3-16 the below-threshold force error averaged 0.12341, versus 0.12519 on the other sites. Potential error remained lower below the spacing threshold, 0.12919 versus 0.13445. For v3-32, the force errors were 0.05337 and 0.06332, respectively. On the full 7K00 structure, v3-32 also had slightly lower relative force error in the outer region than the inner one, 0.02650 versus 0.02741.

## Coverage and timing conventions

The 57 selected states comprise 39 archived and 18 new fits. Across 19 families, 23 distinct inputs and three seeds there are 1,311 possible predictions. The earlier capacity rules exclude 84. Of the 1,227 measured predictions, 813 are preserved measurements and 414 are new. The 852 test predictions and 642 scaling predictions share 267 records. There are 1,221 measured update times, including all 414 new calls. Dense-TriMul and Pairmixer lack the three 4,096-site updates each. The [execution record](results/execution.json) binds these counts to the underlying files.

Preparation constructs a layout once for the three seeds. Forward uses that layout and returns the four values per site. The timed step includes a new prediction and differentiation of the supervised loss, gradient clipping and the first AdamW update using separate optimizer state. It does not modify the selected weights. Each sample synchronizes the device. Preparation and data loading are outside the step timer. The measured program may incur compilation, allocation and cache costs. Historical times were recorded earlier. The shared hardware, operating system load, cache state and the host restart can affect differences in elapsed time.

A device peak is the maximum active allocation. Combined memory is a conservative accounting sum of the process resident high-water mark and device allocation including cache. Shared pages can be counted twice. The monitor samples at a nominal 2 ms interval and also checks explicit boundaries. It does not provide a continuous trace. The hard process limit was 9.00 GB with a stop at 8.925 GB. Decimal GB and MB use powers of 1,000. The disk reserve uses GiB.

### Measured scan costs

Time columns are medians over the three seeds in seconds. Sum is preparation plus forward. Memory columns are the largest forward or update observations over those seeds in decimal GB. They therefore differ from the median peaks shown on plate 3.

| Family | Prep s | Forward s | Sum s | Step s | Fwd active | Step active | Fwd combined | Step combined |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| PaiNN | 1.7246 | 29.4681 | 31.1928 | 107.0210 | 1.1231 | 2.3412 | 3.0064 | 4.2253 |
| GeoLinAttn | 2.7830 | 8.0191 | 10.8021 | 27.7674 | 0.7375 | 1.0962 | 5.5545 | 5.9299 |
| Point-FNO-3D | 1.9576 | 4.8303 | 6.7878 | 12.2162 | 0.8611 | 0.8818 | 4.0821 | 4.1280 |
| SchurOp-v1-16 | 2.6432 | **1.9126** | 4.5558 | **9.1148** | 0.8880 | 2.0109 | 4.0163 | 5.1212 |
| SchurOp-v1-32 | 3.1767 | 2.0550 | 5.2317 | 9.5305 | 0.8880 | 2.0109 | 4.0156 | 5.1205 |
| SchurOp-v2-16 | 0.9857 | 3.0017 | **3.9874** | 16.4560 | 0.0980 | 0.2573 | 4.9419 | 5.1066 |
| SchurOp-v2-32 | 1.2224 | 3.1070 | 4.3294 | 16.5103 | 0.1557 | 0.2588 | 5.8753 | 6.0403 |
| SchurOp-v2-BF16 | **0.9826** | 3.4376 | 4.4202 | 18.6187 | 0.1211 | 0.3047 | 4.6484 | 4.8419 |
| SchurOp-v2-Det16 | 1.0088 | 2.9817 | 3.9905 | 24.1794 | 0.0981 | 0.4705 | 4.5878 | 4.9474 |
| Global-v2-16 | 1.0308 | 3.5179 | 4.5488 | 16.9928 | 0.0954 | 0.2497 | 4.9158 | 5.0629 |
| Random-v2-16 | 1.7969 | 5.7336 | 7.5305 | 22.4841 | 0.0980 | 0.2573 | 4.7868 | 4.9624 |
| SchurOp-v3-16 | 4.2629 | 25.3458 | 29.6087 | 46.3417 | 0.4571 | 0.6423 | 2.9944 | 3.1833 |
| SchurOp-v3-32 | 6.3662 | 27.1981 | 33.5644 | 49.7948 | 0.4571 | 0.6426 | 2.9687 | 3.1506 |
| SchurOp-v3-BF16 | 3.9394 | 25.1806 | 29.1200 | 46.4678 | 0.5468 | 0.6936 | 3.0184 | 3.1887 |
| SchurOp-v3-Det16 | 4.0234 | 26.9098 | 30.9332 | 49.5916 | 0.5380 | 0.7023 | 3.0365 | 3.2030 |
| DirectForce-v3-16 | 4.0564 | 16.6674 | 20.7237 | 32.3669 | 0.1732 | 0.2765 | 2.9446 | 3.0486 |
| TwoLevelNoMeso-v3-16 | 3.6216 | 18.6715 | 22.2931 | 39.6083 | 0.4570 | 0.6422 | 3.1473 | 3.3447 |

For v3-16 the median forward took 8.16 times the earlier v2-32 time. The ratio including preparation was 6.84 and the supervised update ratio was 2.81. Its maximum active step memory also increased, from 0.259 to 0.642 GB. The largest combined step observation decreased from 6.040 to 3.183 GB. The active allocation and the combined measure therefore support different conclusions.

With 32 slots the median increased to 27.198 s for forward and 49.795 s for a step, 7.31% and 7.45% higher than v3-16. Including preparation, a forward took 33.564 s. These are 8.75, 3.02 and 7.75 times the corresponding v2-32 durations for forward, step and preparation plus forward. Peak active memory on the step was 0.643 GB and the maximum combined value was 3.151 GB.

On the scan, the v3-16 forward took 1.52 times the DirectForce duration and the update took 1.43 times as long. DirectForce used 0.27649 GB of active memory at its highest measured step, with relative scan force error 0.77289. Its lower cost does not generalize to a model that differentiates through the energy.

TwoLevelNoMeso was the fastest of the five energy variants on this scan. It took 18.672 s after preparation, 22.293 s with preparation, and 39.608 s for a supervised step. All 18 new scan observations stayed below 0.75 GB active and 8.00 GB combined. The largest measured active value was 0.70231 GB for Det16. The largest combined value was 3.34471 GB for TwoLevelNoMeso. The higher combined peak of this control illustrates that the number of pivot slots does not determine the resident working set.

### Individual new scan observations

Layout is the reported host layout size in MB. Prep GB includes the device cache and resident process peak for the preparation interval. The worker peak in GB covers the complete measurement process, including any earlier case in the same size band. The two sets of three durations show the effect of run order and variability.

| Family | Layout MB | Prep GB | Fwd 13 s | Fwd 29 s | Fwd 53 s | Step 13 s | Step 29 s | Step 53 s | Worker GB |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| SchurOp-v3-16 | 119.78 | 1.0048 | 25.038 | 25.891 | 25.346 | 46.342 | 46.101 | 47.107 | 3.1833 |
| SchurOp-v3-32 | 163.74 | 1.2920 | 27.198 | 34.412 | 26.312 | 55.423 | 46.372 | 49.795 | 3.1506 |
| SchurOp-v3-BF16 | 119.78 | 1.0053 | 25.181 | 24.919 | 25.219 | 47.082 | 46.468 | 45.704 | 3.1887 |
| SchurOp-v3-Det16 | 119.78 | 1.0060 | 26.984 | 26.910 | 26.815 | 49.694 | 49.592 | 49.425 | 3.2030 |
| DirectForce-v3-16 | 119.78 | 1.0071 | 16.584 | 17.336 | 16.667 | 32.009 | 32.798 | 32.367 | 3.0486 |
| TwoLevelNoMeso-v3-16 | 115.67 | 1.2582 | 18.429 | 18.672 | 25.658 | 35.398 | 39.608 | 44.537 | 3.3447 |

On the scan, BF16 reduced the median v3-16 forward duration by 0.65% but increased the step duration by 0.27%. Across the 16 tests, the median of the individual BF16 to FP32 step-time ratios was 1.034. Its maximum active scan step allocation was 0.694 GB, about 8% above FP32. These observations give no consistent time or memory advantage for this reduced-precision implementation. Det16 increased the median forward and step durations on the scan by 6.17% and 7.01% relative to v3-16. Its largest measured step allocation was 0.70231 GB.

### Scaling timings in milliseconds

The last point changes the distribution as well as the site count. A change from a compiled slab through 2,048 sites to streaming above it also affects the slope. The complete results include the other variants and all preparation times.

| Input | v2-32 fwd | Direct fwd | v3-16 fwd | Det16 fwd | v2-32 step | Direct step | v3-16 step | Det16 step |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| aSi · 256 | 4.069 | 5.954 | 7.595 | 8.085 | 13.584 | 8.414 | 13.795 | 14.162 |
| aSi · 512 | 3.561 | 3.850 | 7.246 | 7.867 | 10.383 | 6.564 | 15.800 | 16.336 |
| aSi · 1,024 | 2.781 | 4.663 | 10.906 | 9.948 | 10.924 | 8.565 | 19.759 | 21.250 |
| aSi · 2,048 | 4.418 | 7.907 | 16.061 | 18.427 | 16.530 | 11.853 | 34.481 | 38.520 |
| aSi · 4,096 | 24.020 | 65.894 | 110.383 | 105.461 | 70.519 | 119.659 | 187.828 | 199.376 |
| aSi · 8,192 | 28.675 | 126.576 | 209.490 | 213.289 | 124.926 | 229.176 | 367.533 | 389.250 |
| aSi · 16,384 | 55.488 | 255.365 | 415.028 | 435.605 | 252.531 | 458.737 | 717.962 | 780.576 |
| aSi · 32,768 | 112.949 | 521.331 | 840.850 | 893.734 | 502.745 | 930.991 | 1438.262 | 1577.301 |
| aSi · 65,536 | 211.754 | 1127.465 | 1703.163 | 1800.253 | 1000.467 | 1951.598 | 2913.305 | 3198.412 |
| aSi · 131,072 | 421.170 | 2383.956 | 3440.209 | 3620.035 | 1990.432 | 4185.405 | 5943.183 | 6495.872 |
| aSi · 262,144 | 919.107 | 4535.046 | 7298.580 | 7366.103 | 4177.278 | 8209.548 | 12522.655 | 13154.789 |
| scan · 1,048,576 | 3106.989 | 16667.353 | 25345.847 | 26909.820 | 16510.330 | 32366.943 | 46341.671 | 49591.626 |

The accuracy change has a measurable cost. On the seven large test structures the v3-16 forward took 7.20–8.22 times the recorded v2-32 time. The ratio including preparation was 6.24–6.87, and the step ratio was 2.77–2.91. On 7K00 at 142,090 sites, the v3-16 median forward and step were 3.472 s and 6.124 s, compared with 0.433 s and 2.207 s for v2-32. At 262,144 silicon sites, v3-16 took 7.299 s and 12.523 s.

The [candidate counts](research.md) give a separate measure of the work in the spatial part. On the scan, one complete application considers 61,540,135,208 directed off-diagonal candidates before distance rejection. It does not store a matrix of that size.

## Development qualification

The [pre-enrollment record](results/phase1/qualification.json) binds all 12 stages to the same implementation. The thresholds below apply to these specific tests. The 16 held-out cases and the scan are separate measurements.

### Density, radius and displacement

The corrugated 2,048-site surface has nearest-neighbor spacings from 0.045756 to 0.140395 Å, with median 0.118392 Å. Every site has a nearest neighbor below 0.4 Å and 99.8047% of the directed 16-neighbor edges are below that distance. This percentage concerns selected neighbor pairs. It does not describe the set of all unordered pairs. Two observed sites of the silica supercell are 268.083 Å apart, a lower bound on its diameter. Both geometries use fresh binary64 sums. Neither is among the 53 stored inputs.

| v3-16, seed 13 | Surface u | Surface F | Silica 32,768 u | Silica 32,768 F | 3WU2 512 res | Halite 512 res | 3WU2 2,048 res | Mean res |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| Initial | 0.302559 | 0.281375 | 0.282912 | 0.329851 | 0.000611 | 0.007078 | 0.001183 | 0.002958 |
| 250 updates | 0.037611 | 0.096094 | 0.080656 | 0.068023 | 0.000955 | 0.018931 | 0.001830 | 0.007239 |

The surface force limit was 0.85 at both steps. The fitted crystal limits were 0.40 on each error. The three-case mean residual stayed below 0.05, although it increased after fitting. A shift of the internal origin by (1,200, −2,400, 3,600) Å gave a maximum relative difference of 0.003944 ppm for the raw binary64 origin calculation across levels and scales. The compensated live features and outputs had zero measured difference. [Physical checks](results/phase1/physical.json) include all three signed directional terms and the component decomposition at both checkpoints.

### Equivariance and mixed derivatives

Each family had 36 orthogonal transformations, including 18 reflections. All 216 checks gave zero changed bytes for translation and relabeling on the tested points. The screening-slope maximum was 0.341 ppm. Potential and force columns below give the largest relative change under the orthogonal transformations, after applying the corresponding vector transformation. The mixed column gives the maximum gradient discrepancy against direct second differentiation, taking both compiled and uncompiled values at 127, 512, 1,031 and 2,048 sites. Repeated compiled results agreed. The last column changes the arithmetic order across a slab boundary and is supplementary.

| Family | u ppm | F ppm | Mixed ppm | 4,160 gradient ppm |
|---|---:|---:|---:|---:|
| SchurOp-v3-16 | 0.328 | 0.893 | 0.0440 | 0.0946 |
| SchurOp-v3-32 | 0.333 | 0.888 | 0.0665 | 0.0663 |
| SchurOp-v3-BF16 | 0.792 | 0.968 | 0.0713 | 3.4648 |
| SchurOp-v3-Det16 | 0.318 | 0.888 | 0.0712 | See below |
| DirectForce-v3-16 | 0.327 | 0.740 | — | 0.5048 |
| TwoLevelNoMeso-v3-16 | 0.323 | 0.888 | 0.0557 | 0.0564 |

All 20 registered mixed checks were below 0.5 ppm. The BF16 and DirectForce supplementary gradient discrepancies were above 0.5 ppm. DirectForce uses first derivatives of a separate force output. [Motion records](results/phase1/symmetry.json) and [gradient records](results/phase1/numerics.json) retain the separate measurements.

The [Det16 comparison](results/phase1/deterministic.json) uses 1AON at 127, 512, 1,031, 2,048 and 4,160 sites, plus 3WU2 at 512 and 2,048. At each of two checkpoints, all four widths (64, 256, 512 and 4,096) produced the same output bytes within each case. The 56 evaluations gave zero byte changes. The table gives maxima in ppm. The slab reference uses direct second differentiation. The CPU reference uses independently coded binary64 equations for the given layout.

| Updates | One slab gradient | Tiled gradient | Tiled fields | CPU u | CPU F | CPU vs tiled gradient | CPU vs slab gradient |
|---|---:|---:|---:|---:|---:|---:|---:|
| 0 | 0.0712 | 0.1075 | 0.0431 | 0.2616 | 0.3195 | 0.3736 | 0.4169 |
| 100 | 0.0664 | 0.1286 | 0.0277 | 0.2460 | 0.2840 | 2.5827 | 2.5704 |

The tiled comparison limit was 1 ppm and the CPU limit was 5 ppm. Byte equality across widths is separate from numerical agreement with the single-slab implementation. See [research.md](research.md) for the labeled and output-norm objectives.

### Operator and resource checks

- The [algebra checks](results/phase1/algebra.json) observed a maximum softened basis value of 4 and zero slope at coalescence. The maximum measured errors for the inverse, its first derivative and its second derivative were 0.0884, 0.1205 and 0.2967 ppm. The adjugate solve discrepancy was 0.170 ppm.
- The four impulse tests gave maximum superposition and reciprocity discrepancies of 0.406 and 0.120 ppm. Scaling the charges by two gave zero measured discrepancy. All six zero-parameter outputs vanished. Each family had a nonzero gradient on all 750,657 scalars in the activity witness.
- [Small input checks](results/phase1/small.json) cover 54 combinations, including 16 sites, incomplete blocks and lengths immediately below and above 64. Static inspection and runtime allocation checks found no site-by-site matrix in the new paths. The old dense witness uses its original storage.
- The [corruption checks](results/phase1/traps.json) rejected 1,190 cases with 1,190 distinct labels. The inventory includes 13 protected roots. [Contract checks](results/phase1/contract.json) verified the 487 files in the prior manifest, 39 earlier fits and 53 target identities. Thirty training and validation inputs were reconstructed before enrollment. All 53 identities were [reconstructed after enrollment](results/target_inputs.json).
- Seed 13 validation losses for Dense-TriMul (0.031194711725), PaiNN (0.022279745123) and SchurOp-v2-32 (0.009113255655) agreed exactly with the [six-crop records](results/phase1/legacy.json). On aSi 512, the [single later check](results/spot_check.json) matched the v2-32 prediction digest and physical scores, including u 0.242473 and F 0.227146.

The synthetic million-site test uses a perturbed 128 × 128 × 64 lattice with 5 Å grid spacing. Its target is a manufactured trigonometric field. Each job evaluated a forward and a complete supervised AdamW update at initialization. The gradient was nonzero and the state changed. The active limit was 0.75 GB and the combined limit 8 GB. These timings do not estimate the cost of the much denser scan.

| Family | Prep s | Forward s | Step s | Forward GB | Active peak GB | Combined peak GB |
|---|---:|---:|---:|---:|---:|---:|
| [SchurOp-v3-16](results/phase1/million_16.json) | 4.405 | 27.561 | 66.988 | 0.4509 | 0.6382 | 2.6493 |
| [SchurOp-v3-32](results/phase1/million_32.json) | 7.560 | 34.312 | 48.689 | 0.4509 | 0.6382 | 2.8167 |
| [SchurOp-v3-Det16](results/phase1/million_det.json) | 4.475 | 31.606 | 54.314 | 0.5318 | 0.6934 | 3.1429 |

## Replay and custody

The [reproduction record](results/reproduction.json) and [24 replay files](results/replay) cover the full six-family calculation. The frozen command `./verify_release.py --replay` exited with status zero. Each family contributed 69 predictions. All 414 output digests matched, including all 69 Det16 outputs. The maximum relative score discrepancy was zero against the required bound of 2 ppm.

An independent check paired the replay with the [individual measurements](results/metrics.csv) by model, structure, order and seed. All 2,358 score comparisons agreed exactly. They comprised five field scores per prediction and one displacement residual for each of the 288 new test predictions. The replay repeats prediction and displacement checks. It does not claim bitwise equality of a second training run, update timings or raw allocations.

The [source enrollment](results/code_lock/sha256_before_runs.txt) covers 66 entries. Its SHA-256 is `01eae4e4e1d60db9f3afe6b880f4b16c8bcf4f32a5fc1c39bd92e262a391230a`. The joint digest of the 57 fit and 437 evaluation records is `fa5d56b1a61663449d2a3928ab49ec2ee8f0f7cc5dbc52e7124c1b26df174df7` in both execution and replay.

The earlier [inventory](protocol/custody.json) and the final replay inventory agree on all 13 trees. The comparison covers 134,313 regular files totaling 12,523,688,351 bytes, 9,741 directories and 108 link targets. No added, removed or altered entries were detected. Archived N2 targets, raw structures and the 39 earlier selected weight archives stayed in place.

Across 199 recorded resource observations, the largest process-plus-device high-water mark was 4,446,318,654 bytes during development parity testing. The smallest recorded free space was 7.10648 GiB against the 6.2 GiB floor. The release tree including working files occupied about 94.5 MB before publication, against a 350 MB limit. The workspace holds no separate data cache. The records show zero network attempts and zero external computing charges. These bounds describe the available measurements. The interrupted process left no complete receipt.

The [handoff](handoff.md) describes the independent arithmetic and figure checks. Use [the manifest](RELEASE.sha256) and `./verify_published.py` to check the published files against their sealed values and repeat the protected inventory comparison.
