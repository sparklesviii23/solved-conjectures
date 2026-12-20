# Θ-Net research record

(c) 2026 Vlad-Andrei Pomirleanu

## Goal and scope

Measure whether an oriented two-scale chain model recovers long-range contacts while a shared spectral solver reduces A error. Preserve the D certificate, local numerical reproducibility and the one-process memory bound.

Each development record uses training or validation observations. A registered checksum permits verification of the full file. No development trial is a held-out result. Changes to the implementation invalidate the use of earlier timings as final benchmarks. Earlier records include the program digest at collection. Later records use the digest at startup.

## Complete development chronology

| Receipt | Observation | Decision or interpretation |
| --- | --- | --- |
| [elastic](results/development/elastic.json) | 150 diagnostic cells. | Screened the elastic prior and covariance powers on A. The shape score suggested a separate radius fit. |
| [radius](results/development/radius.json) | 30 records or split tables. | Compared radius models by length class. The selected rule uses three training coefficients and covariance power 0.625. |
| [spectral01](results/development/spectral01.json) | 1,750 of 3,500 steps. RMSD 4.213808. Agreement 0.493372. | The first low-rank flow improved the A baseline estimate. Subsequent arithmetic tests found sensitivity in the backward pass. |
| [a600_01](results/development/a600_01.json) | 3,162 of 21,058 steps. RMSD 4.211046. Agreement 0.492532. | The early agreement checkpoint led the final update. The first implementation failed the precision screen. |
| [audit01](results/development/audit01.json) | 126 task and input combinations. | A direct self-affinity at zero lag was null. The observed mode rank lost one direction. |
| [parity01](results/development/parity01.json) | 46 of 144 directions failed. Output 6.3604098e-05. Gradient 0.00058141385. | The first force and spectral implementation failed the fitted derivative tolerance. |
| [parity02](results/development/parity02.json) | 46 of 144 directions failed. Output 0.00012326124. Gradient 0.0003550997. | A scalar shift preserved the spectral subspace. This change alone was insufficient. |
| [spectral_issue](results/development/spectral_issue.json) | 12 records or split tables. | Separated the operator, block powers, alignment and force errors. Near-zero displacements and weak subspace directions amplified FP32 differences. |
| [chain_metric01](results/development/chain_metric01.json) | 9 settings. 0 updates per fit. | An unrestricted duplex field constrained too many weak spans. It degraded the scaffold. |
| [parity03](results/development/parity03.json) | 6 of 144 directions failed. Output 5.1741467e-06. Gradient 1.5059969e-05. | Bounded the force ratio and composed the proper frame analytically. Some comparisons still exceeded the threshold. |
| [chain_reference](results/development/chain_reference.json) | 1 settings. Stored updates per fit. | Restored the three preceding states on the permitted observations. Training scores are in sample. They cannot replace held-fold controls. |
| [parity04](results/development/parity04.json) | 16 of 144 directions failed. Output 4.1268442e-06. Gradient 7.3173683e-05. | Reduced duplex pressure. A low-temperature sheet mixture retained unstable derivatives. |
| [parity05](results/development/parity05.json) | 4 of 144 directions failed. Output 4.4406567e-06. Gradient 1.1520771e-05. | Used a discrete energy minimizer in both modes. Normalized the long support. Residual errors still crossed the limit. |
| [spectral02](results/development/spectral02.json) | 2,100 of 2,100 steps. RMSD 4.182670. Agreement 0.493842. | Tested a bounded distance ratio and a smaller spectral blend. The results motivated the longer clock check. |
| [audit02](results/development/audit02.json) | 126 task and input combinations. | Substituted the local occupancy variance and a conditional fluctuation. Recomputed all ranks, timing and shift diagnostics. |
| [chain_metric02](results/development/chain_metric02.json) | 9 settings. 0 updates per fit. | Reserved a single duplex valence in supported runs. Compared bridge lengths, stack sizes, face weights and orientation. |
| [parity06](results/development/parity06.json) | 4 of 144 directions failed. Output 6.8179429e-06. Gradient 1.3727612e-05. | Reduced the blend and adjusted the tether. The bias reduction still exceeded the limit. |
| [chain_cv01](results/development/chain_cv01.json) | 1 settings. 320 updates per fit. | Fitted each of five complementary folds and one full training set for each task. Saved states for paired parameter changes. |
| [parity07](results/development/parity07.json) | 0 of 144 directions failed. Output 6.8179429e-06. Gradient 4.8555544e-06. | Reduced the broadcast adjoint in a fixed order on a 30-bit grid. This two-repeat screen preceded the three-repeat qualification. |
| [distance01](results/development/distance01.json) | 2 records or split tables. | Checked alternative D shrinkage strengths. The validation difference was small and the training order differed. Retain the registered coefficient. |
| [chain_barrier01](results/development/chain_barrier01.json) | 14 settings. 320 updates per fit. | A long-tailed repulsion displaced too many unsupported pairs. The term was rejected. |
| [chain_energy01](results/development/chain_energy01.json) | 18 settings. 320 updates per fit. | Varied the two Ising coefficients, recruitment threshold, sheet binding and compliance. High binding often increased false calls. |
| [chain_barrier02](results/development/chain_barrier02.json) | 14 settings. 320 updates per fit. | Restricted repulsion to a compact interval and tested centroid weights. Long-range precision and the number of short calls traded off. |
| [chain_cv02](results/development/chain_cv02.json) | 8 settings. 320 updates per fit. | Fixed-state checks removed each geometry component separately. Some removals improved one stratum. No component has a universal empirical dominance claim. |
| [scale01](results/development/scale01.json) | Forward 672.819 ms. Step 2610.741 ms. Peak 8.2307 GB. | Tested the largest order with a full supervised step. The result is a memory preflight only. |
| [a600_02](results/development/a600_02.json) | 3,002 of 20,472 steps. RMSD 4.167272. Agreement 0.494421. | The revised blend used 0.03 and the tether used 0.29. The fixed-weight zero-blend control had lower RMSD and lower agreement. |
| [chain_pressure01](results/development/chain_pressure01.json) | 20 settings. 320 updates per fit. | Crossed clearance, force, log-odds slope and orientation controls on fixed states. |
| [chain_sigmaCV](results/development/chain_sigmaCV.json) | 1 settings. 320 updates per fit. | Fitted a separate matched Σ-Net control on each permitted training complement. Official historical rows remain unchanged. |
| [phasecheck01](results/development/phasecheck01.json) | MLX CPU exceeded the projection tolerance by 0.00000009944. One polar correction retained the original threshold. | The full record gives the numerical checks. |
| [phasecheck02](results/development/phasecheck02.json) | All three suites passed. Three repeats matched. Maximum output and gradient errors were 0.000005861043 and 0.000004437205. | The full record gives the numerical checks. |
| [chain_cv03](results/development/chain_cv03.json) | 1 settings. 800 updates per fit. | Increased the fit to 800 updates. The strongest pressure eliminated the few short Scratch hits. |
| [chain_balance01](results/development/chain_balance01.json) | 31 settings. 800 updates per fit. | Reused the 800-update states for the pressure and centroid grid. A compact, weaker penalty retained short contacts in both tasks. |
| [chain_sigma800](results/development/chain_sigma800.json) | 1 settings. 800 updates per fit. | Repeated the matched control with 800 updates, identical folds, deterministic sampling and fold-only calibration. |
| [sheet_precision](results/development/sheet_precision.json) | Direct evaluation on Metal detected a one-bit background change on the independent patch. Sheet-specific reductions restored exact equality. All original tolerances remained in force. | Independent dyadic scales removed a one-bit background dependence on other sheet forces. |
| [orientation01](results/development/orientation01.json) | 2 state families. 72 orientation settings. | Evaluated the two proper charts separately for each input at both fit lengths. The initial distortion margin could cause a second preference for the same sign. |
| [orientation60](results/development/orientation60.json) | Complete measurements in the linked record. | Measured both possible chart outcomes at the selected timed states. A repeated input changed the entry-weighted reflection diagnostic. |
| [rehearsal02](results/development/rehearsal02.json) | 90 rejected faults. 771 restored predictions. | Recomputed every development score and restored the selected state. Integer division removed a rounding error in the development budget check. |
| [orientation02](results/development/orientation02.json) | Downweight the centroid vote. A repeated input with twelve realizations changed the validation fraction by twelve entries. Retain the distinct-input counts. | Compared the two sign decisions on the stored charts and retained the small centroid weight. |
| [chain_cv04](results/development/chain_cv04.json) | 1 settings. 800 updates per fit. | Repeated the 800-update grouped comparison with a smaller centroid term, separate sheet exponents and compact pressure. |
| [rehearsal03](results/development/rehearsal03.json) | 105 rejected faults. 771 restored predictions. | Repeated each validation trial with the final chart and verified the criterion at every saved state. |
| [phasecheck03](results/development/phasecheck03.json) | All 672 tests passed. The initialized R1 polarity error between the CPU paths reached 1.17759661e-5. Subtraction of two mean square costs lost precision. Factor the difference before reduction and keep the original limit. | The full record gives the numerical checks. |
| [phasecheck04](results/development/phasecheck04.json) | All 675 tests passed. Factored orientation costs preserved the local margin. All 144 comparison directions passed. Maximum output error was 5.86104211e-6. Maximum parameter-gradient error was 4.70481097e-6. Three repeats had zero byte differences. | The full record gives the numerical checks. |
| [chain_cv05](results/development/chain_cv05.json) | 8 settings. 800 updates per fit. | Repeated the grouped 800-update comparison with factored orientation differences and eight fixed-state conditions. |
| [a600_03](results/development/a600_03.json) | 3,207 of 21,376 steps. RMSD 4.172587. Agreement 0.493144. | Repeated the complete training clock with the corrected Householder frame. |
| [scale02](results/development/scale02.json) | Forward 632.649 ms. Step 2444.893 ms. Peak 8.2307 GB. | Repeated the largest-order preflight on the final model. The registered schedule uses an independent clock. |

Development logs for incomplete unit checks remain outside the enrolled outputs. The chronology includes the numerical failures, corrections and successive screens. A measurement at a fixed state gives a conditional difference. A change to a fitting parameter requires a new state for confirmation.

## Spectral initialization and checkpoint selection

The covariance fit estimates a shape and a separate norm. The norm parameters use only training observations. The held validation score controls checkpoint choice. The final update is included for each full clock.

| Study | Elapsed (s) | Update | Validation RMSD | Agreement | Selected |
| --- | --- | --- | --- | --- | --- |
| spectral01 | — | 0 | 4.4344176 | 0.4796360 |  |
| spectral01 | — | 875 | 4.2147907 | 0.4882681 |  |
| spectral01 | — | 1,750 | 4.2138085 | 0.4933716 | Yes |
| spectral01 | — | 2,625 | 4.2272538 | 0.4932829 |  |
| spectral01 | — | 3,500 | 4.2511765 | 0.4918903 |  |
| a600_01 | 90.012 | 3,162 | 4.2110456 | 0.4925319 | Yes |
| a600_01 | 180.033 | 6,328 | 4.3048190 | 0.4896406 |  |
| a600_01 | 270.059 | 9,513 | 4.3709754 | 0.4857930 |  |
| a600_01 | 360.076 | 12,688 | 4.3957193 | 0.4862325 |  |
| a600_01 | 450.083 | 15,836 | 4.4129419 | 0.4856806 |  |
| a600_01 | 540.099 | 19,029 | 4.4267811 | 0.4854605 |  |
| a600_01 | 600.010 | 21,058 | 4.4315063 | 0.4854647 |  |
| spectral02 | — | 0 | 4.2730195 | 0.4713492 |  |
| spectral02 | — | 525 | 4.2080800 | 0.4897717 |  |
| spectral02 | — | 1,050 | 4.1816842 | 0.4906488 |  |
| spectral02 | — | 1,575 | 4.1706577 | 0.4927115 |  |
| spectral02 | — | 2,100 | 4.1826702 | 0.4938420 | Yes |
| a600_02 | 90.010 | 3,002 | 4.1672725 | 0.4944210 | Yes |
| a600_02 | 180.026 | 6,017 | 4.2045650 | 0.4909973 |  |
| a600_02 | 270.087 | 9,068 | 4.3285351 | 0.4842592 |  |
| a600_02 | 360.096 | 12,151 | 4.3688454 | 0.4820183 |  |
| a600_02 | 450.110 | 15,289 | 4.3755775 | 0.4801162 |  |
| a600_02 | 540.140 | 18,416 | 4.3845900 | 0.4803993 |  |
| a600_02 | 600.019 | 20,472 | 4.3906867 | 0.4800191 |  |
| a600_03 | 90.004 | 3,207 | 4.1725867 | 0.4931442 | Yes |
| a600_03 | 180.020 | 6,436 | 4.2579494 | 0.4873712 |  |
| a600_03 | 270.050 | 9,657 | 4.3768401 | 0.4830403 |  |
| a600_03 | 360.057 | 12,872 | 4.4172682 | 0.4800967 |  |
| a600_03 | 450.072 | 16,103 | 4.4306474 | 0.4781273 |  |
| a600_03 | 540.085 | 19,274 | 4.4365427 | 0.4779490 |  |
| a600_03 | 600.008 | 21,376 | 4.4370659 | 0.4777811 |  |

The following fixed-weight interventions use each clock's selected state. The same coefficient can be present at more than one grid position. Identical settings appear once.

| Study | Blend | Tether | RMSD | Agreement |
| --- | --- | --- | --- | --- |
| a600_01 | 0.000 | 0.000 | 4.2545795 | 0.4985812 |
| a600_01 | 0.000 | 0.160 | 4.2135542 | 0.4940337 |
| a600_01 | 0.000 | 0.260 | 4.1960628 | 0.4906563 |
| a600_01 | 0.000 | 0.330 | 4.1866537 | 0.4878516 |
| a600_01 | 0.030 | 0.000 | 4.2611970 | 0.4998398 |
| a600_01 | 0.030 | 0.160 | 4.2204122 | 0.4951200 |
| a600_01 | 0.030 | 0.260 | 4.2029149 | 0.4917508 |
| a600_01 | 0.030 | 0.330 | 4.1934396 | 0.4891410 |
| a600_01 | 0.060 | 0.000 | 4.2695531 | 0.5006390 |
| a600_01 | 0.060 | 0.160 | 4.2287558 | 0.4959003 |
| a600_01 | 0.060 | 0.260 | 4.2110456 | 0.4925319 |
| a600_01 | 0.060 | 0.330 | 4.2013792 | 0.4900100 |
| a600_01 | 0.120 | 0.000 | 4.2885016 | 0.5011638 |
| a600_01 | 0.120 | 0.160 | 4.2478081 | 0.4968986 |
| a600_01 | 0.120 | 0.260 | 4.2297960 | 0.4935454 |
| a600_01 | 0.120 | 0.330 | 4.2198067 | 0.4910235 |
| a600_02 | 0.000 | 0.000 | 4.2476910 | 0.4965610 |
| a600_02 | 0.000 | 0.160 | 4.1886596 | 0.4961523 |
| a600_02 | 0.000 | 0.290 | 4.1553689 | 0.4938035 |
| a600_02 | 0.000 | 0.330 | 4.1471996 | 0.4926296 |
| a600_02 | 0.030 | 0.000 | 4.2618877 | 0.4968467 |
| a600_02 | 0.030 | 0.160 | 4.2015692 | 0.4968252 |
| a600_02 | 0.030 | 0.290 | 4.1672725 | 0.4944210 |
| a600_02 | 0.030 | 0.330 | 4.1588026 | 0.4935762 |
| a600_02 | 0.120 | 0.000 | 4.3069138 | 0.4971137 |
| a600_02 | 0.120 | 0.160 | 4.2433474 | 0.4976392 |
| a600_02 | 0.120 | 0.290 | 4.2064355 | 0.4962569 |
| a600_02 | 0.120 | 0.330 | 4.1971738 | 0.4954334 |
| a600_03 | 0.000 | 0.000 | 4.2483794 | 0.4962567 |
| a600_03 | 0.000 | 0.160 | 4.1924280 | 0.4952578 |
| a600_03 | 0.000 | 0.290 | 4.1607552 | 0.4924589 |
| a600_03 | 0.000 | 0.330 | 4.1529686 | 0.4913768 |
| a600_03 | 0.015 | 0.000 | 4.2552439 | 0.4963170 |
| a600_03 | 0.015 | 0.160 | 4.1986867 | 0.4954607 |
| a600_03 | 0.015 | 0.290 | 4.1665356 | 0.4927974 |
| a600_03 | 0.015 | 0.330 | 4.1586056 | 0.4917818 |
| a600_03 | 0.030 | 0.000 | 4.2623252 | 0.4964292 |
| a600_03 | 0.030 | 0.160 | 4.2051943 | 0.4958376 |
| a600_03 | 0.030 | 0.290 | 4.1725867 | 0.4931442 |
| a600_03 | 0.030 | 0.330 | 4.1645191 | 0.4922072 |
| a600_03 | 0.120 | 0.000 | 4.3064709 | 0.4966804 |
| a600_03 | 0.120 | 0.160 | 4.2464337 | 0.4967639 |
| a600_03 | 0.120 | 0.290 | 4.2114411 | 0.4948497 |
| a600_03 | 0.120 | 0.330 | 4.2026448 | 0.4939486 |

### Shrinkage for D

| Split | Shrinkage | Relative distance | Relative squared error |
| --- | --- | --- | --- |
| train | 128.0 | 0.23328975 | 0.39204710 |
| train | 176.0 | 0.23309689 | 0.39167252 |
| train | 208.0 | 0.23303375 | 0.39162792 |
| train | 240.0 | 0.23302067 | 0.39162611 |
| train | 256.0 | 0.23301971 | 0.39164430 |
| train | 288.0 | 0.23301530 | 0.39171457 |
| train | 344.0 | 0.23305264 | 0.39185589 |
| train | 416.0 | 0.23308249 | 0.39203365 |
| val | 128.0 | 0.23283051 | 0.39004328 |
| val | 176.0 | 0.23270873 | 0.38984590 |
| val | 208.0 | 0.23271558 | 0.38991386 |
| val | 240.0 | 0.23274002 | 0.38997775 |
| val | 256.0 | 0.23275876 | 0.39002628 |
| val | 288.0 | 0.23289628 | 0.39069434 |
| val | 344.0 | 0.23293449 | 0.39078871 |
| val | 416.0 | 0.23294934 | 0.39097888 |

## Chain calibration

Five folds use disjoint observable digests within each task. A separate permutation for each size stratum assigns fold numbers cyclically. The short stratum has at most 85 sites. The full fit uses the training partition and evaluates validation once per candidate. Multiple comparisons use the same validation register. They can overestimate transfer.

| Task | Fold | Short digests | Medium digests |
| --- | --- | --- | --- |
| R1 | Validation | 0 | 14 |
| R1 | 0 | 6 | 10 |
| R1 | 1 | 6 | 9 |
| R1 | 2 | 6 | 9 |
| R1 | 3 | 5 | 9 |
| R1 | 4 | 5 | 9 |
| Scratch | Validation | 2 | 6 |
| Scratch | 0 | 1 | 6 |
| Scratch | 1 | 1 | 5 |
| Scratch | 2 | 1 | 5 |
| Scratch | 3 | 1 | 5 |
| Scratch | 4 | 0 | 5 |

Only four short Scratch training digests exist. One held fold therefore has no short group. The short Scratch comparison can change when a single contact changes. The Scratch validation register includes more than one length stratum.

### Field diagnostics

| Task | Stratum | Min mode rank | Min row rank | Old exclusions | Shared hits | True pairs | Median bond | Median rung | Duplex hits / calls | Information | Permuted |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| R1 | short | 64 | 67 | 75 | 162 | 202 | 6.1010 | 15.0463 | 0 / 71 | 0.00036279 | 0.00013334 |
| R1 | medium | 64 | 86 | 529 | 879 | 906 | 6.1239 | 15.1667 | 0 / 103 | 0.00033147 | 0.00003154 |
| R1 | val | 64 | 161 | 328 | 641 | 683 | 6.1286 | 15.1529 | 0 / 72 | 0.00005989 | 0.00003159 |
| Scratch | short | 64 | 71 | 17 | 23 | 29 | 6.0816 | 15.1086 | 1 / 9 | 0.00145491 | 0.00176390 |
| Scratch | medium | 64 | 94 | 355 | 570 | 583 | 6.1124 | 15.3104 | 0 / 62 | 0.00044597 | 0.00006128 |
| Scratch | val | 64 | 69 | 64 | 142 | 157 | 6.1233 | 15.0825 | 0 / 31 | 0.00014598 | 0.00008500 |

The first rank uses 64 mode columns. The second uses one row per site. The minima use lengths of at least 64. Information uses the binned Frobenius norm against the contact indicator. A within-input random permutation gives the control. The statistics measure association. They do not prove a sufficient statistic for distance. A duplex target is a prior. The short Scratch sample contains an exception.

### Half-pitch control

The score-only check selects the first twelve proposals from each field. Folds fit the nonnegative shift weights on their complements. The validation fold uses the full training partition. The final kernel uses equal weights. The fitted kernel did not show a stable advantage.

| Task | Fold | Training groups | Held groups | Center hits | Equal shifts | Fitted shifts | Uniform |
| --- | --- | --- | --- | --- | --- | --- | --- |
| R1 | -1 | 74 | 14 | 0 | 2 | 2 | 0.3991 |
| R1 | 0 | 58 | 16 | 0 | 0 | 0 | 0.9052 |
| R1 | 1 | 59 | 15 | 2 | 1 | 1 | 0.7811 |
| R1 | 2 | 59 | 15 | 0 | 0 | 0 | 0.8113 |
| R1 | 3 | 60 | 14 | 1 | 0 | 0 | 0.8075 |
| R1 | 4 | 60 | 14 | 0 | 0 | 0 | 0.7067 |
| Scratch | -1 | 30 | 8 | 0 | 2 | 2 | 0.3401 |
| Scratch | 0 | 23 | 7 | 0 | 0 | 0 | 0.4882 |
| Scratch | 1 | 24 | 6 | 0 | 0 | 0 | 0.3642 |
| Scratch | 2 | 24 | 6 | 0 | 0 | 0 | 0.3429 |
| Scratch | 3 | 24 | 6 | 1 | 0 | 0 | 0.4423 |
| Scratch | 4 | 25 | 5 | 0 | 0 | 0 | 0.2933 |

### Training complements and validation

Each entry below is a contact count on distinct inputs. Geometry retains entry weights. The earlier stored states include three seeds. The matched controls use one independent fit per fold. Quantities from the two control designs have different denominators.

| Study | Task | Group | Hits | Calls | Uniform | Precision | Recall | RMSD | Agreement | Reflections |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| chain_metric01 | R1 | short | 12 | 402 | 1.594 | 2.99% | 5.94% | 17.5553 | 0.43139 | 66.67% |
| chain_metric01 | R1 | medium | 20 | 2,862 | 12.149 | 0.70% | 2.21% | 20.0236 | 0.39566 | 39.06% |
| chain_metric01 | R1 | val | 53 | 7,275 | 17.649 | 0.73% | 7.76% | 27.9570 | 0.39742 | 75.00% |
| chain_metric01 | Scratch | short | 1 | 30 | 0.126 | 3.33% | 3.45% | 16.6848 | 0.38816 | 75.00% |
| chain_metric01 | Scratch | medium | 5 | 2,066 | 8.974 | 0.24% | 0.86% | 20.9201 | 0.36318 | 46.67% |
| chain_metric01 | Scratch | val | 18 | 1,393 | 2.759 | 1.29% | 11.46% | 22.9069 | 0.42653 | 55.17% |
| chain_reference | R1 | short | 34 | 324 | 1.364 | 10.49% | 5.61% | 18.9510 | 0.38660 | 69.31% |
| chain_reference | R1 | medium | 35 | 1,879 | 8.103 | 1.86% | 1.29% | 19.9974 | 0.36541 | 51.04% |
| chain_reference | R1 | val | 6 | 5,740 | 13.425 | 0.10% | 0.29% | 28.3155 | 0.37436 | 89.29% |
| chain_reference | Scratch | short | 0 | 41 | 0.116 | 0.00% | 0.00% | 18.9394 | 0.36740 | 100.00% |
| chain_reference | Scratch | medium | 30 | 1,272 | 5.435 | 2.36% | 1.72% | 20.3595 | 0.33209 | 28.89% |
| chain_reference | Scratch | val | 9 | 894 | 1.582 | 1.01% | 1.91% | 23.3602 | 0.40225 | 87.36% |
| chain_metric02 | R1 | short | 6 | 221 | 0.844 | 2.71% | 2.97% | 18.7014 | 0.41414 | 69.84% |
| chain_metric02 | R1 | medium | 28 | 1,286 | 5.894 | 2.18% | 3.09% | 20.0515 | 0.37962 | 32.81% |
| chain_metric02 | R1 | val | 35 | 2,765 | 6.838 | 1.27% | 5.12% | 27.5200 | 0.38703 | 35.71% |
| chain_metric02 | Scratch | short | 1 | 24 | 0.079 | 4.17% | 3.45% | 18.1921 | 0.38979 | 75.00% |
| chain_metric02 | Scratch | medium | 14 | 886 | 4.039 | 1.58% | 2.40% | 21.2061 | 0.34368 | 36.67% |
| chain_metric02 | Scratch | val | 13 | 578 | 1.336 | 2.25% | 8.28% | 21.9334 | 0.41974 | 13.79% |
| chain_cv01 | R1 | short | 28 | 544 | 2.142 | 5.15% | 13.86% | 18.1128 | 0.40797 | 55.56% |
| chain_cv01 | R1 | medium | 34 | 1,906 | 8.920 | 1.78% | 3.75% | 20.9475 | 0.37460 | 67.19% |
| chain_cv01 | R1 | val | 26 | 2,856 | 6.932 | 0.91% | 3.81% | 26.4769 | 0.38251 | 57.14% |
| chain_cv01 | Scratch | short | 3 | 50 | 0.256 | 6.00% | 10.34% | 17.4251 | 0.38083 | 50.00% |
| chain_cv01 | Scratch | medium | 18 | 1,240 | 5.673 | 1.45% | 3.09% | 22.3432 | 0.34300 | 80.00% |
| chain_cv01 | Scratch | val | 14 | 682 | 1.510 | 2.05% | 8.92% | 21.8732 | 0.41456 | 58.62% |
| chain_barrier01 | R1 | short | 28 | 544 | 2.142 | 5.15% | 13.86% | 18.1128 | 0.40797 | 55.56% |
| chain_barrier01 | R1 | medium | 34 | 1,906 | 8.920 | 1.78% | 3.75% | 20.9475 | 0.37460 | 67.19% |
| chain_barrier01 | R1 | val | 26 | 2,856 | 6.932 | 0.91% | 3.81% | 26.4769 | 0.38251 | 57.14% |
| chain_barrier01 | Scratch | short | 3 | 50 | 0.256 | 6.00% | 10.34% | 17.4251 | 0.38083 | 50.00% |
| chain_barrier01 | Scratch | medium | 18 | 1,240 | 5.673 | 1.45% | 3.09% | 22.3432 | 0.34300 | 80.00% |
| chain_barrier01 | Scratch | val | 14 | 682 | 1.510 | 2.05% | 8.92% | 21.8732 | 0.41456 | 58.62% |
| chain_energy01 | R1 | short | 28 | 544 | 2.142 | 5.15% | 13.86% | 18.1128 | 0.40797 | 55.56% |
| chain_energy01 | R1 | medium | 34 | 1,906 | 8.920 | 1.78% | 3.75% | 20.9475 | 0.37460 | 67.19% |
| chain_energy01 | R1 | val | 26 | 2,856 | 6.932 | 0.91% | 3.81% | 26.4769 | 0.38251 | 57.14% |
| chain_energy01 | Scratch | short | 3 | 50 | 0.256 | 6.00% | 10.34% | 17.4251 | 0.38083 | 50.00% |
| chain_energy01 | Scratch | medium | 18 | 1,240 | 5.673 | 1.45% | 3.09% | 22.3432 | 0.34300 | 80.00% |
| chain_energy01 | Scratch | val | 14 | 682 | 1.510 | 2.05% | 8.92% | 21.8732 | 0.41456 | 58.62% |
| chain_barrier02 | R1 | short | 27 | 449 | 1.758 | 6.01% | 13.37% | 18.4509 | 0.41079 | 69.84% |
| chain_barrier02 | R1 | medium | 24 | 1,588 | 7.372 | 1.51% | 2.65% | 19.9745 | 0.37249 | 34.38% |
| chain_barrier02 | R1 | val | 30 | 2,654 | 6.568 | 1.13% | 4.39% | 26.4741 | 0.38165 | 17.86% |
| chain_barrier02 | Scratch | short | 2 | 36 | 0.108 | 5.56% | 6.90% | 17.7843 | 0.38909 | 75.00% |
| chain_barrier02 | Scratch | medium | 16 | 1,032 | 4.753 | 1.55% | 2.74% | 20.9734 | 0.34189 | 43.33% |
| chain_barrier02 | Scratch | val | 7 | 584 | 1.291 | 1.20% | 4.46% | 21.1688 | 0.41173 | 0.00% |
| chain_cv02 | R1 | short | 27 | 449 | 1.758 | 6.01% | 13.37% | 18.4509 | 0.41079 | 69.84% |
| chain_cv02 | R1 | medium | 24 | 1,588 | 7.372 | 1.51% | 2.65% | 19.9745 | 0.37249 | 34.38% |
| chain_cv02 | R1 | val | 30 | 2,654 | 6.568 | 1.13% | 4.39% | 26.4741 | 0.38165 | 17.86% |
| chain_cv02 | Scratch | short | 2 | 36 | 0.108 | 5.56% | 6.90% | 17.7843 | 0.38909 | 75.00% |
| chain_cv02 | Scratch | medium | 16 | 1,032 | 4.753 | 1.55% | 2.74% | 20.9734 | 0.34189 | 43.33% |
| chain_cv02 | Scratch | val | 7 | 584 | 1.291 | 1.20% | 4.46% | 21.1688 | 0.41173 | 0.00% |
| chain_pressure01 | R1 | short | 27 | 449 | 1.758 | 6.01% | 13.37% | 18.4509 | 0.41079 | 69.84% |
| chain_pressure01 | R1 | medium | 24 | 1,588 | 7.372 | 1.51% | 2.65% | 19.9745 | 0.37249 | 34.38% |
| chain_pressure01 | R1 | val | 30 | 2,654 | 6.568 | 1.13% | 4.39% | 26.4741 | 0.38165 | 17.86% |
| chain_pressure01 | Scratch | short | 2 | 36 | 0.108 | 5.56% | 6.90% | 17.7843 | 0.38909 | 75.00% |
| chain_pressure01 | Scratch | medium | 16 | 1,032 | 4.753 | 1.55% | 2.74% | 20.9734 | 0.34189 | 43.33% |
| chain_pressure01 | Scratch | val | 7 | 584 | 1.291 | 1.20% | 4.46% | 21.1688 | 0.41173 | 0.00% |
| chain_sigmaCV | R1 | short | 7 | 77 | 0.306 | 9.09% | 3.47% | 19.2591 | 0.38679 | 68.25% |
| chain_sigmaCV | R1 | medium | 11 | 706 | 3.084 | 1.56% | 1.21% | 20.3170 | 0.36856 | 48.44% |
| chain_sigmaCV | R1 | val | 2 | 2,055 | 4.845 | 0.10% | 0.29% | 28.2901 | 0.37361 | 89.29% |
| chain_sigmaCV | Scratch | short | 0 | 9 | 0.034 | 0.00% | 0.00% | 19.4888 | 0.36749 | 100.00% |
| chain_sigmaCV | Scratch | medium | 7 | 462 | 2.047 | 1.52% | 1.20% | 20.5521 | 0.33224 | 30.00% |
| chain_sigmaCV | Scratch | val | 2 | 345 | 0.620 | 0.58% | 1.27% | 23.1600 | 0.39739 | 75.86% |
| chain_cv03 | R1 | short | 14 | 85 | 0.334 | 16.47% | 6.93% | 18.2689 | 0.40654 | 60.32% |
| chain_cv03 | R1 | medium | 12 | 397 | 1.645 | 3.02% | 1.32% | 20.2940 | 0.36902 | 39.06% |
| chain_cv03 | R1 | val | 9 | 938 | 2.183 | 0.96% | 1.32% | 25.8856 | 0.36444 | 14.29% |
| chain_cv03 | Scratch | short | 0 | 5 | 0.024 | 0.00% | 0.00% | 17.6298 | 0.37793 | 50.00% |
| chain_cv03 | Scratch | medium | 9 | 283 | 1.222 | 3.18% | 1.54% | 22.4364 | 0.33153 | 86.67% |
| chain_cv03 | Scratch | val | 3 | 193 | 0.400 | 1.55% | 1.91% | 21.8302 | 0.40381 | 55.17% |
| chain_balance01 | R1 | short | 14 | 85 | 0.334 | 16.47% | 6.93% | 18.2689 | 0.40654 | 60.32% |
| chain_balance01 | R1 | medium | 12 | 397 | 1.645 | 3.02% | 1.32% | 20.2940 | 0.36902 | 39.06% |
| chain_balance01 | R1 | val | 9 | 938 | 2.183 | 0.96% | 1.32% | 25.8856 | 0.36444 | 14.29% |
| chain_balance01 | Scratch | short | 0 | 5 | 0.024 | 0.00% | 0.00% | 17.6298 | 0.37793 | 50.00% |
| chain_balance01 | Scratch | medium | 9 | 283 | 1.222 | 3.18% | 1.54% | 22.4364 | 0.33153 | 86.67% |
| chain_balance01 | Scratch | val | 3 | 193 | 0.400 | 1.55% | 1.91% | 21.8302 | 0.40381 | 55.17% |
| chain_sigma800 | R1 | short | 5 | 75 | 0.280 | 6.67% | 2.48% | 19.2478 | 0.38521 | 68.25% |
| chain_sigma800 | R1 | medium | 15 | 693 | 3.025 | 2.16% | 1.66% | 20.2047 | 0.36670 | 50.00% |
| chain_sigma800 | R1 | val | 2 | 1,994 | 4.668 | 0.10% | 0.29% | 28.3038 | 0.37310 | 89.29% |
| chain_sigma800 | Scratch | short | 0 | 11 | 0.034 | 0.00% | 0.00% | 19.3608 | 0.36812 | 100.00% |
| chain_sigma800 | Scratch | medium | 7 | 447 | 1.944 | 1.57% | 1.20% | 20.3986 | 0.33144 | 30.00% |
| chain_sigma800 | Scratch | val | 5 | 302 | 0.565 | 1.66% | 3.18% | 23.1354 | 0.40359 | 79.31% |
| chain_cv04 | R1 | short | 31 | 240 | 0.921 | 12.92% | 15.35% | 17.9294 | 0.40592 | 39.68% |
| chain_cv04 | R1 | medium | 15 | 1,000 | 4.492 | 1.50% | 1.66% | 19.8580 | 0.37457 | 28.12% |
| chain_cv04 | R1 | val | 18 | 1,926 | 4.612 | 0.93% | 2.64% | 25.7214 | 0.37336 | 14.29% |
| chain_cv04 | Scratch | short | 1 | 24 | 0.079 | 4.17% | 3.45% | 17.5391 | 0.38278 | 50.00% |
| chain_cv04 | Scratch | medium | 10 | 628 | 2.841 | 1.59% | 1.72% | 20.7056 | 0.33863 | 43.33% |
| chain_cv04 | Scratch | val | 9 | 435 | 0.875 | 2.07% | 5.73% | 21.1427 | 0.40444 | 13.79% |
| chain_cv05 | R1 | short | 31 | 240 | 0.921 | 12.92% | 15.35% | 17.9294 | 0.40592 | 39.68% |
| chain_cv05 | R1 | medium | 15 | 1,000 | 4.492 | 1.50% | 1.66% | 19.8580 | 0.37457 | 28.12% |
| chain_cv05 | R1 | val | 18 | 1,926 | 4.612 | 0.93% | 2.64% | 25.7214 | 0.37336 | 14.29% |
| chain_cv05 | Scratch | short | 1 | 24 | 0.079 | 4.17% | 3.45% | 17.5391 | 0.38278 | 50.00% |
| chain_cv05 | Scratch | medium | 10 | 628 | 2.841 | 1.59% | 1.72% | 20.7056 | 0.33863 | 43.33% |
| chain_cv05 | Scratch | val | 9 | 435 | 0.875 | 2.07% | 5.73% | 21.1427 | 0.40444 | 13.79% |

### Fixed-state variations

In each cell, the first two counts are hits and calls. The next values are RMSD and the reflection fraction. The linked records give every fold, entry count, individual input and parameter dictionary. The background controls in early pilots also changed the attenuation field. The enrolled sheet-zero control isolates the sheet.

#### chain_metric01

| Task | Setting | Short | Medium | Validation |
| --- | --- | --- | --- | --- |
| R1 | full | 12 / 402 · 17.555 · 66.67% | 20 / 2862 · 20.024 · 39.06% | 53 / 7275 · 27.957 · 75.00% |
| R1 | large | 13 / 402 · 17.558 · 66.67% | 20 / 2862 · 20.024 · 39.06% | 53 / 7275 · 27.957 · 75.00% |
| R1 | light | 12 / 416 · 17.570 · 66.67% | 20 / 2897 · 20.017 · 39.06% | 54 / 7284 · 27.957 · 75.00% |
| R1 | long_bridge | 19 / 465 · 17.191 · 52.38% | 22 / 2949 · 20.510 · 53.12% | 55 / 7511 · 27.913 · 75.00% |
| R1 | no_chiral | 14 / 456 · 17.036 · 34.92% | 23 / 3079 · 19.647 · 21.88% | 45 / 7675 · 27.702 · 71.43% |
| R1 | no_lam | 10 / 209 · 17.381 · 68.25% | 20 / 2446 · 20.148 · 54.69% | 40 / 7239 · 27.851 · 75.00% |
| R1 | no_weld | 8 / 384 · 17.778 · 69.84% | 8 / 2556 · 19.815 · 37.50% | 54 / 7099 · 27.803 · 75.00% |
| R1 | short | 12 / 402 · 17.555 · 66.67% | 21 / 2854 · 20.059 · 34.38% | 53 / 7275 · 27.957 · 75.00% |
| R1 | stiff | 12 / 394 · 17.553 · 66.67% | 20 / 2833 · 20.030 · 39.06% | 53 / 7266 · 27.955 · 75.00% |
| Scratch | full | 1 / 30 · 16.685 · 75.00% | 5 / 2066 · 20.920 · 46.67% | 18 / 1393 · 22.907 · 55.17% |
| Scratch | large | 1 / 30 · 16.685 · 75.00% | 5 / 2066 · 20.920 · 46.67% | 18 / 1393 · 22.907 · 55.17% |
| Scratch | light | 1 / 30 · 16.675 · 75.00% | 5 / 2089 · 20.918 · 46.67% | 18 / 1390 · 22.895 · 55.17% |
| Scratch | long_bridge | 1 / 32 · 16.631 · 75.00% | 5 / 2102 · 21.210 · 53.33% | 11 / 1479 · 23.285 · 58.62% |
| Scratch | no_chiral | 1 / 44 · 16.550 · 50.00% | 5 / 2139 · 19.627 · 23.33% | 17 / 1664 · 23.082 · 65.52% |
| Scratch | no_lam | 0 / 13 · 16.653 · 75.00% | 4 / 1857 · 20.694 · 46.67% | 11 / 1444 · 23.251 · 82.76% |
| Scratch | no_weld | 1 / 26 · 17.467 · 100.00% | 5 / 1906 · 20.363 · 40.00% | 14 / 1450 · 22.924 · 58.62% |
| Scratch | short | 1 / 30 · 16.685 · 75.00% | 5 / 2066 · 20.920 · 46.67% | 18 / 1393 · 22.907 · 55.17% |
| Scratch | stiff | 1 / 30 · 16.692 · 75.00% | 5 / 2043 · 20.924 · 46.67% | 18 / 1396 · 22.917 · 55.17% |

#### chain_metric02

| Task | Setting | Short | Medium | Validation |
| --- | --- | --- | --- | --- |
| R1 | full | 6 / 221 · 18.701 · 69.84% | 28 / 1286 · 20.052 · 32.81% | 35 / 2765 · 27.520 · 35.71% |
| R1 | large | 5 / 220 · 18.705 · 69.84% | 28 / 1286 · 20.052 · 32.81% | 35 / 2765 · 27.520 · 35.71% |
| R1 | light | 6 / 234 · 18.719 · 69.84% | 28 / 1325 · 20.046 · 32.81% | 34 / 2788 · 27.538 · 42.86% |
| R1 | long_bridge | 7 / 260 · 18.317 · 69.84% | 30 / 1397 · 21.060 · 53.12% | 25 / 2817 · 27.164 · 32.14% |
| R1 | no_chiral | 8 / 253 · 18.581 · 58.73% | 18 / 1430 · 20.439 · 35.94% | 29 / 2946 · 26.975 · 35.71% |
| R1 | no_lam | 3 / 75 · 18.642 · 69.84% | 17 / 808 · 20.314 · 51.56% | 10 / 2436 · 26.796 · 28.57% |
| R1 | no_weld | 2 / 193 · 19.025 · 76.19% | 6 / 1024 · 19.782 · 31.25% | 15 / 2316 · 27.790 · 67.86% |
| R1 | short | 6 / 221 · 18.701 · 69.84% | 28 / 1295 · 20.100 · 32.81% | 35 / 2765 · 27.520 · 35.71% |
| R1 | stiff | 6 / 217 · 18.685 · 69.84% | 28 / 1252 · 20.061 · 32.81% | 33 / 2727 · 27.504 · 35.71% |
| Scratch | full | 1 / 24 · 18.192 · 75.00% | 14 / 886 · 21.206 · 36.67% | 13 / 578 · 21.933 · 13.79% |
| Scratch | large | 1 / 24 · 18.192 · 75.00% | 14 / 886 · 21.206 · 36.67% | 13 / 578 · 21.933 · 13.79% |
| Scratch | light | 1 / 28 · 18.167 · 75.00% | 14 / 908 · 21.202 · 36.67% | 13 / 580 · 21.943 · 20.69% |
| Scratch | long_bridge | 1 / 30 · 18.086 · 75.00% | 14 / 937 · 21.905 · 50.00% | 6 / 570 · 23.170 · 41.38% |
| Scratch | no_chiral | 0 / 26 · 17.544 · 25.00% | 4 / 972 · 20.829 · 30.00% | 18 / 690 · 23.259 · 55.17% |
| Scratch | no_lam | 0 / 4 · 18.303 · 75.00% | 9 / 637 · 21.178 · 36.67% | 4 / 464 · 21.641 · 31.03% |
| Scratch | no_weld | 1 / 23 · 18.184 · 75.00% | 3 / 721 · 20.581 · 23.33% | 6 / 444 · 22.514 · 55.17% |
| Scratch | short | 1 / 24 · 18.192 · 75.00% | 14 / 886 · 21.206 · 36.67% | 13 / 578 · 21.933 · 13.79% |
| Scratch | stiff | 1 / 23 · 18.211 · 75.00% | 15 / 864 · 21.214 · 36.67% | 11 / 566 · 21.932 · 13.79% |

#### chain_barrier01

| Task | Setting | Short | Medium | Validation |
| --- | --- | --- | --- | --- |
| R1 | clear 11.0/0.5 | 16 / 178 · 18.859 · 55.56% | 22 / 615 · 21.764 · 67.19% | 8 / 774 · 28.136 · 57.14% |
| R1 | clear 11.0/1.2 | 8 / 73 · 20.340 · 57.14% | 17 / 293 · 23.619 · 67.19% | 4 / 455 · 32.223 · 57.14% |
| R1 | clear 11.0/2.4 | 3 / 33 · 24.602 · 57.14% | 13 / 145 · 28.423 · 65.62% | 3 / 207 · 43.133 · 57.14% |
| R1 | clear 8.5/0.5 | 23 / 319 · 18.692 · 55.56% | 25 / 1002 · 21.616 · 67.19% | 20 / 1255 · 27.870 · 57.14% |
| R1 | clear 8.5/1.2 | 15 / 166 · 20.069 · 57.14% | 22 / 564 · 23.141 · 67.19% | 15 / 685 · 31.683 · 57.14% |
| R1 | clear 8.5/2.4 | 6 / 64 · 23.424 · 58.73% | 15 / 261 · 27.422 · 65.62% | 7 / 362 · 42.562 · 57.14% |
| R1 | clear 9.5/0.5 | 22 / 260 · 18.720 · 55.56% | 24 / 817 · 21.672 · 67.19% | 16 / 1052 · 27.966 · 57.14% |
| R1 | clear 9.5/1.2 | 14 / 130 · 20.184 · 57.14% | 19 / 418 · 23.354 · 67.19% | 9 / 579 · 31.862 · 57.14% |
| R1 | clear 9.5/2.4 | 4 / 53 · 23.694 · 58.73% | 15 / 204 · 27.825 · 65.62% | 5 / 294 · 42.710 · 57.14% |
| R1 | coarse 0.0 | 26 / 581 · 18.328 · 68.25% | 34 / 1726 · 20.000 · 34.38% | 32 / 2752 · 26.530 · 17.86% |
| R1 | coarse 0.2 | 26 / 572 · 18.372 · 68.25% | 34 / 1781 · 19.994 · 34.38% | 29 / 2760 · 26.302 · 14.29% |
| R1 | coarse 10.0 | 29 / 555 · 17.985 · 46.03% | 31 / 1956 · 20.884 · 60.94% | 26 / 2856 · 26.477 · 57.14% |
| R1 | coarse 3.0 | 29 / 561 · 18.024 · 53.97% | 33 / 1924 · 20.989 · 64.06% | 26 / 2856 · 26.477 · 57.14% |
| R1 | full | 28 / 544 · 18.113 · 55.56% | 34 / 1906 · 20.948 · 67.19% | 26 / 2856 · 26.477 · 57.14% |
| Scratch | clear 11.0/0.5 | 0 / 4 · 18.520 · 50.00% | 9 / 321 · 23.711 · 83.33% | 2 / 141 · 22.894 · 58.62% |
| Scratch | clear 11.0/1.2 | 0 / 2 · 20.404 · 50.00% | 6 / 175 · 26.314 · 83.33% | 0 / 73 · 26.119 · 55.17% |
| Scratch | clear 11.0/2.4 | 0 / 2 · 24.490 · 50.00% | 4 / 113 · 32.403 · 80.00% | 0 / 20 · 35.010 · 58.62% |
| Scratch | clear 8.5/0.5 | 3 / 13 · 18.392 · 50.00% | 14 / 488 · 23.447 · 83.33% | 10 / 270 · 22.832 · 58.62% |
| Scratch | clear 8.5/1.2 | 0 / 4 · 19.820 · 50.00% | 11 / 303 · 25.444 · 83.33% | 6 / 151 · 25.560 · 55.17% |
| Scratch | clear 8.5/2.4 | 0 / 2 · 23.675 · 50.00% | 5 / 168 · 31.264 · 80.00% | 4 / 80 · 34.125 · 55.17% |
| Scratch | clear 9.5/0.5 | 2 / 7 · 18.435 · 50.00% | 10 / 407 · 23.568 · 83.33% | 6 / 208 · 22.861 · 58.62% |
| Scratch | clear 9.5/1.2 | 0 / 4 · 19.941 · 50.00% | 8 / 236 · 25.809 · 83.33% | 5 / 120 · 25.750 · 55.17% |
| Scratch | clear 9.5/2.4 | 0 / 2 · 23.980 · 50.00% | 5 / 142 · 31.667 · 80.00% | 3 / 44 · 34.431 · 55.17% |
| Scratch | coarse 0.0 | 3 / 34 · 17.430 · 75.00% | 19 / 1132 · 20.819 · 36.67% | 6 / 601 · 21.216 · 3.45% |
| Scratch | coarse 0.2 | 3 / 50 · 17.425 · 50.00% | 18 / 1218 · 21.013 · 43.33% | 14 / 682 · 21.873 · 58.62% |
| Scratch | coarse 10.0 | 0 / 68 · 17.324 · 0.00% | 18 / 1251 · 22.371 · 80.00% | 14 / 682 · 21.873 · 58.62% |
| Scratch | coarse 3.0 | 0 / 68 · 17.324 · 0.00% | 18 / 1251 · 22.371 · 80.00% | 14 / 682 · 21.873 · 58.62% |
| Scratch | full | 3 / 50 · 17.425 · 50.00% | 18 / 1240 · 22.343 · 80.00% | 14 / 682 · 21.873 · 58.62% |

#### chain_energy01

| Task | Setting | Short | Medium | Validation |
| --- | --- | --- | --- | --- |
| R1 | Ising 0.0 | 28 / 568 · 18.115 · 55.56% | 30 / 1829 · 20.911 · 67.19% | 27 / 2933 · 26.478 · 57.14% |
| R1 | Ising 0.12 | 29 / 538 · 18.133 · 55.56% | 33 / 1870 · 20.949 · 67.19% | 26 / 2849 · 26.476 · 57.14% |
| R1 | Ising 0.35 | 30 / 564 · 18.113 · 55.56% | 33 / 1916 · 20.983 · 67.19% | 25 / 2879 · 26.503 · 57.14% |
| R1 | binding 1.0 | 32 / 453 · 18.220 · 55.56% | 29 / 1714 · 20.989 · 67.19% | 26 / 2857 · 26.485 · 57.14% |
| R1 | binding 13.0 | 27 / 615 · 18.110 · 55.56% | 39 / 2160 · 20.845 · 67.19% | 26 / 2901 · 26.461 · 57.14% |
| R1 | binding 20.0 | 27 / 656 · 18.099 · 55.56% | 37 / 2226 · 20.824 · 67.19% | 26 / 2914 · 26.467 · 57.14% |
| R1 | binding 7.0 | 25 / 566 · 18.092 · 55.56% | 38 / 2052 · 20.873 · 67.19% | 26 / 2891 · 26.466 · 57.14% |
| R1 | compliance 0.03 | 28 / 548 · 18.109 · 55.56% | 31 / 1864 · 21.000 · 67.19% | 27 / 2851 · 26.479 · 57.14% |
| R1 | compliance 0.22 | 28 / 553 · 18.111 · 55.56% | 36 / 1918 · 20.921 · 67.19% | 25 / 2870 · 26.468 · 57.14% |
| R1 | compliance 0.45 | 30 / 538 · 18.106 · 55.56% | 38 / 1900 · 20.881 · 67.19% | 29 / 2886 · 26.461 · 57.14% |
| R1 | disjoint | 29 / 376 · 18.168 · 55.56% | 30 / 1636 · 20.937 · 64.06% | 27 / 2866 · 26.434 · 57.14% |
| R1 | full | 28 / 544 · 18.113 · 55.56% | 34 / 1906 · 20.948 · 67.19% | 26 / 2856 · 26.477 · 57.14% |
| R1 | sheet0 | 9 / 191 · 18.294 · 57.14% | 23 / 1362 · 21.039 · 65.62% | 24 / 2690 · 26.471 · 57.14% |
| R1 | threshold 0.15 | 32 / 537 · 18.127 · 55.56% | 33 / 1935 · 20.965 · 67.19% | 26 / 2884 · 26.478 · 57.14% |
| R1 | threshold 0.45 | 29 / 537 · 18.122 · 55.56% | 33 / 1951 · 20.947 · 67.19% | 26 / 2882 · 26.479 · 57.14% |
| R1 | threshold 1.25 | 30 / 526 · 18.126 · 55.56% | 31 / 1865 · 20.957 · 65.62% | 26 / 2889 · 26.510 · 57.14% |
| R1 | threshold 1.65 | 28 / 510 · 18.110 · 55.56% | 31 / 1845 · 20.935 · 65.62% | 27 / 2879 · 26.495 · 57.14% |
| R1 | threshold 2.1 | 25 / 475 · 18.152 · 57.14% | 28 / 1804 · 20.914 · 65.62% | 26 / 2879 · 26.378 · 57.14% |
| Scratch | Ising 0.0 | 3 / 40 · 17.261 · 50.00% | 15 / 1184 · 22.367 · 83.33% | 14 / 694 · 21.888 · 58.62% |
| Scratch | Ising 0.12 | 3 / 40 · 17.261 · 50.00% | 17 / 1209 · 22.365 · 83.33% | 14 / 682 · 21.873 · 58.62% |
| Scratch | Ising 0.35 | 2 / 47 · 17.905 · 50.00% | 18 / 1234 · 22.344 · 80.00% | 14 / 728 · 21.932 · 58.62% |
| Scratch | binding 1.0 | 2 / 37 · 17.691 · 50.00% | 15 / 1157 · 22.378 · 83.33% | 14 / 669 · 21.778 · 58.62% |
| Scratch | binding 13.0 | 3 / 50 · 17.499 · 50.00% | 26 / 1369 · 22.102 · 80.00% | 14 / 729 · 21.972 · 55.17% |
| Scratch | binding 20.0 | 3 / 50 · 17.499 · 50.00% | 26 / 1373 · 22.110 · 80.00% | 15 / 716 · 21.666 · 55.17% |
| Scratch | binding 7.0 | 3 / 50 · 17.499 · 50.00% | 24 / 1327 · 22.182 · 80.00% | 14 / 683 · 21.912 · 55.17% |
| Scratch | compliance 0.03 | 2 / 49 · 17.416 · 50.00% | 18 / 1228 · 22.348 · 80.00% | 14 / 684 · 21.867 · 58.62% |
| Scratch | compliance 0.22 | 3 / 37 · 17.342 · 50.00% | 17 / 1236 · 22.347 · 80.00% | 14 / 685 · 21.886 · 58.62% |
| Scratch | compliance 0.45 | 2 / 38 · 17.337 · 50.00% | 16 / 1231 · 22.371 · 80.00% | 14 / 684 · 21.927 · 55.17% |
| Scratch | disjoint | 1 / 36 · 17.741 · 50.00% | 8 / 1119 · 22.375 · 80.00% | 14 / 675 · 21.816 · 58.62% |
| Scratch | full | 3 / 50 · 17.425 · 50.00% | 18 / 1240 · 22.343 · 80.00% | 14 / 682 · 21.873 · 58.62% |
| Scratch | sheet0 | 1 / 32 · 17.956 · 50.00% | 10 / 953 · 22.464 · 83.33% | 14 / 625 · 21.740 · 55.17% |
| Scratch | threshold 0.15 | 1 / 35 · 17.300 · 50.00% | 16 / 1228 · 22.192 · 80.00% | 14 / 682 · 22.008 · 58.62% |
| Scratch | threshold 0.45 | 1 / 48 · 17.376 · 50.00% | 17 / 1234 · 22.311 · 80.00% | 14 / 684 · 21.919 · 55.17% |
| Scratch | threshold 1.25 | 2 / 45 · 17.645 · 50.00% | 17 / 1206 · 22.351 · 80.00% | 14 / 685 · 21.886 · 58.62% |
| Scratch | threshold 1.65 | 2 / 40 · 17.721 · 50.00% | 16 / 1192 · 22.359 · 80.00% | 14 / 672 · 21.833 · 58.62% |
| Scratch | threshold 2.1 | 0 / 47 · 17.457 · 50.00% | 17 / 1182 · 22.389 · 80.00% | 14 / 681 · 21.730 · 55.17% |

#### chain_barrier02

| Task | Setting | Short | Medium | Validation |
| --- | --- | --- | --- | --- |
| R1 | clear 11.0/0.5 | 15 / 204 · 18.499 · 69.84% | 15 / 792 · 20.050 · 34.38% | 14 / 1118 · 26.479 · 17.86% |
| R1 | clear 11.0/1.2 | 12 / 153 · 18.517 · 69.84% | 16 / 555 · 20.093 · 34.38% | 12 / 857 · 26.526 · 14.29% |
| R1 | clear 11.0/2.4 | 10 / 119 · 18.503 · 69.84% | 14 / 407 · 20.128 · 35.94% | 9 / 763 · 26.567 · 14.29% |
| R1 | clear 8.5/0.5 | 22 / 344 · 18.461 · 69.84% | 23 / 1277 · 20.021 · 34.38% | 25 / 1900 · 26.429 · 17.86% |
| R1 | clear 8.5/1.2 | 21 / 293 · 18.483 · 69.84% | 18 / 1052 · 20.016 · 34.38% | 19 / 1523 · 26.410 · 17.86% |
| R1 | clear 8.5/2.4 | 19 / 257 · 18.498 · 69.84% | 16 / 904 · 20.026 · 34.38% | 17 / 1319 · 26.414 · 17.86% |
| R1 | clear 9.5/0.5 | 20 / 282 · 18.480 · 69.84% | 21 / 1031 · 20.038 · 34.38% | 18 / 1497 · 26.428 · 17.86% |
| R1 | clear 9.5/1.2 | 17 / 223 · 18.501 · 69.84% | 14 / 802 · 20.032 · 34.38% | 14 / 1170 · 26.434 · 17.86% |
| R1 | clear 9.5/2.4 | 16 / 182 · 18.511 · 69.84% | 16 / 640 · 20.061 · 34.38% | 10 / 977 · 26.450 · 14.29% |
| R1 | coarse 0.0 | 27 / 449 · 18.451 · 69.84% | 24 / 1588 · 19.975 · 34.38% | 30 / 2654 · 26.474 · 17.86% |
| R1 | coarse 0.2 | 30 / 445 · 18.486 · 69.84% | 25 / 1625 · 19.969 · 34.38% | 26 / 2705 · 26.245 · 14.29% |
| R1 | coarse 10.0 | 28 / 434 · 18.093 · 46.03% | 23 / 1717 · 20.942 · 60.94% | 25 / 2829 · 26.475 · 57.14% |
| R1 | coarse 3.0 | 31 / 446 · 18.140 · 55.56% | 24 / 1693 · 21.038 · 64.06% | 25 / 2829 · 26.475 · 57.14% |
| R1 | full | 27 / 449 · 18.451 · 69.84% | 24 / 1588 · 19.975 · 34.38% | 30 / 2654 · 26.474 · 17.86% |
| Scratch | clear 11.0/0.5 | 0 / 9 · 17.841 · 75.00% | 9 / 443 · 21.089 · 43.33% | 0 / 189 · 21.089 · 0.00% |
| Scratch | clear 11.0/1.2 | 0 / 4 · 17.842 · 75.00% | 10 / 333 · 21.150 · 40.00% | 0 / 143 · 21.146 · 0.00% |
| Scratch | clear 11.0/2.4 | 0 / 4 · 17.843 · 75.00% | 10 / 275 · 21.206 · 40.00% | 0 / 117 · 21.200 · 0.00% |
| Scratch | clear 8.5/0.5 | 1 / 20 · 17.839 · 75.00% | 14 / 728 · 21.013 · 43.33% | 2 / 370 · 21.138 · 0.00% |
| Scratch | clear 8.5/1.2 | 0 / 13 · 17.832 · 75.00% | 10 / 610 · 21.031 · 43.33% | 2 / 304 · 21.128 · 0.00% |
| Scratch | clear 8.5/2.4 | 0 / 9 · 17.827 · 75.00% | 9 / 509 · 21.048 · 43.33% | 1 / 248 · 21.137 · 0.00% |
| Scratch | clear 9.5/0.5 | 0 / 11 · 17.836 · 75.00% | 12 / 581 · 21.035 · 43.33% | 1 / 283 · 21.155 · 0.00% |
| Scratch | clear 9.5/1.2 | 0 / 9 · 17.831 · 75.00% | 9 / 444 · 21.068 · 43.33% | 0 / 206 · 21.041 · 0.00% |
| Scratch | clear 9.5/2.4 | 0 / 4 · 17.828 · 75.00% | 10 / 372 · 21.090 · 40.00% | 0 / 175 · 21.068 · 0.00% |
| Scratch | coarse 0.0 | 2 / 36 · 17.784 · 75.00% | 16 / 1028 · 20.922 · 40.00% | 7 / 584 · 21.169 · 0.00% |
| Scratch | coarse 0.2 | 2 / 37 · 17.691 · 50.00% | 16 / 1076 · 21.122 · 46.67% | 14 / 674 · 21.834 · 55.17% |
| Scratch | coarse 10.0 | 0 / 30 · 17.167 · 0.00% | 14 / 1156 · 22.419 · 83.33% | 14 / 674 · 21.834 · 55.17% |
| Scratch | coarse 3.0 | 0 / 30 · 17.167 · 0.00% | 14 / 1156 · 22.419 · 83.33% | 14 / 674 · 21.834 · 55.17% |
| Scratch | full | 2 / 36 · 17.784 · 75.00% | 16 / 1032 · 20.973 · 43.33% | 7 / 584 · 21.169 · 0.00% |

#### chain_cv02

| Task | Setting | Short | Medium | Validation |
| --- | --- | --- | --- | --- |
| R1 | disjoint | 23 / 346 · 18.398 · 69.84% | 28 / 1500 · 19.967 · 32.81% | 29 / 2660 · 26.496 · 17.86% |
| R1 | full | 27 / 449 · 18.451 · 69.84% | 24 / 1588 · 19.975 · 34.38% | 30 / 2654 · 26.474 · 17.86% |
| R1 | no_chiral | 25 / 478 · 18.326 · 58.73% | 20 / 1662 · 20.367 · 37.50% | 27 / 2844 · 26.931 · 35.71% |
| R1 | no_lam | 17 / 210 · 18.075 · 65.08% | 18 / 939 · 20.028 · 46.88% | 11 / 2331 · 26.529 · 21.43% |
| R1 | no_shift | 24 / 468 · 18.473 · 69.84% | 24 / 1581 · 19.935 · 32.81% | 33 / 2679 · 26.672 · 21.43% |
| R1 | no_weld | 18 / 414 · 18.737 · 77.78% | 13 / 1315 · 19.691 · 32.81% | 12 / 2291 · 25.482 · 10.71% |
| R1 | old_modes | 27 / 488 · 18.605 · 68.25% | 27 / 1519 · 19.886 · 29.69% | 29 / 2686 · 27.083 · 28.57% |
| R1 | sheet0 | 6 / 205 · 18.511 · 69.84% | 27 / 1251 · 19.976 · 32.81% | 26 / 2556 · 26.514 · 17.86% |
| Scratch | disjoint | 1 / 35 · 17.834 · 75.00% | 10 / 984 · 20.974 · 43.33% | 7 / 562 · 21.117 · 3.45% |
| Scratch | full | 2 / 36 · 17.784 · 75.00% | 16 / 1032 · 20.973 · 43.33% | 7 / 584 · 21.169 · 0.00% |
| Scratch | no_chiral | 0 / 29 · 17.260 · 25.00% | 9 / 1125 · 20.535 · 30.00% | 18 / 695 · 23.218 · 55.17% |
| Scratch | no_lam | 0 / 15 · 17.731 · 75.00% | 15 / 708 · 20.835 · 36.67% | 4 / 458 · 21.665 · 31.03% |
| Scratch | no_shift | 1 / 33 · 17.888 · 75.00% | 12 / 1001 · 20.991 · 43.33% | 7 / 580 · 20.997 · 0.00% |
| Scratch | no_weld | 2 / 35 · 17.773 · 75.00% | 13 / 855 · 20.167 · 20.00% | 7 / 470 · 20.673 · 3.45% |
| Scratch | old_modes | 5 / 42 · 17.767 · 75.00% | 11 / 980 · 20.978 · 40.00% | 7 / 591 · 20.991 · 0.00% |
| Scratch | sheet0 | 1 / 31 · 18.064 · 75.00% | 12 / 883 · 21.016 · 40.00% | 7 / 533 · 21.037 · 0.00% |

#### chain_pressure01

| Task | Setting | Short | Medium | Validation |
| --- | --- | --- | --- | --- |
| R1 | binding -0.5 | 15 / 119 · 18.284 · 60.32% | 10 / 479 · 20.203 · 42.19% | 6 / 1093 · 25.877 · 10.71% |
| R1 | binding -1.5 | 4 / 69 · 18.326 · 60.32% | 10 / 441 · 20.205 · 40.62% | 6 / 1093 · 25.877 · 10.71% |
| R1 | binding 0.0 | 15 / 134 · 18.286 · 60.32% | 10 / 485 · 20.203 · 42.19% | 6 / 1093 · 25.877 · 10.71% |
| R1 | binding 2.0 | 20 / 189 · 18.264 · 58.73% | 15 / 629 · 20.195 · 42.19% | 6 / 1132 · 25.875 · 10.71% |
| R1 | contact 10.0/0.0 | 18 / 154 · 18.291 · 60.32% | 11 / 392 · 20.243 · 42.19% | 8 / 927 · 25.941 · 10.71% |
| R1 | contact 10.0/0.4 | 18 / 151 · 18.298 · 60.32% | 12 / 409 · 20.236 · 42.19% | 7 / 909 · 25.927 · 10.71% |
| R1 | contact 10.0/0.85 | 18 / 159 · 18.295 · 60.32% | 13 / 470 · 20.238 · 42.19% | 7 / 924 · 25.911 · 10.71% |
| R1 | contact 11.0/0.0 | 14 / 110 · 18.293 · 60.32% | 11 / 344 · 20.294 · 42.19% | 7 / 799 · 26.021 · 10.71% |
| R1 | contact 11.0/0.4 | 15 / 115 · 18.304 · 60.32% | 12 / 365 · 20.280 · 42.19% | 7 / 812 · 26.008 · 10.71% |
| R1 | contact 11.0/0.85 | 15 / 128 · 18.298 · 60.32% | 12 / 392 · 20.270 · 42.19% | 8 / 822 · 25.992 · 10.71% |
| R1 | contact 9.5/0.0 | 19 / 179 · 18.282 · 60.32% | 13 / 538 · 20.226 · 42.19% | 6 / 1100 · 25.892 · 10.71% |
| R1 | contact 9.5/0.4 | 18 / 179 · 18.282 · 60.32% | 12 / 557 · 20.210 · 42.19% | 6 / 1093 · 25.877 · 10.71% |
| R1 | contact 9.5/0.85 | 19 / 189 · 18.287 · 60.32% | 14 / 633 · 20.198 · 42.19% | 6 / 1115 · 25.866 · 10.71% |
| R1 | full | 27 / 449 · 18.451 · 69.84% | 24 / 1588 · 19.975 · 34.38% | 30 / 2654 · 26.474 · 17.86% |
| R1 | pole 0.0 | 15 / 174 · 18.507 · 69.84% | 13 / 575 · 20.075 · 34.38% | 9 / 954 · 26.461 · 14.29% |
| R1 | pole 0.2 | 17 / 182 · 18.536 · 69.84% | 13 / 561 · 20.080 · 34.38% | 5 / 996 · 26.247 · 14.29% |
| R1 | pole 0.85 | 18 / 174 · 18.231 · 57.14% | 12 / 580 · 20.884 · 60.94% | 7 / 1113 · 25.942 · 14.29% |
| R1 | pole 1.3 | 17 / 180 · 18.282 · 58.73% | 12 / 582 · 21.130 · 70.31% | 7 / 1107 · 26.485 · 57.14% |
| R1 | pole 1.8 | 18 / 179 · 18.170 · 55.56% | 11 / 584 · 21.144 · 68.75% | 7 / 1107 · 26.485 · 57.14% |
| R1 | pole 2.5 | 18 / 179 · 18.170 · 55.56% | 11 / 582 · 21.137 · 64.06% | 7 / 1107 · 26.485 · 57.14% |
| Scratch | binding -0.5 | 0 / 4 · 17.740 · 50.00% | 4 / 354 · 22.106 · 70.00% | 3 / 220 · 21.827 · 55.17% |
| Scratch | binding -1.5 | 0 / 4 · 17.740 · 50.00% | 4 / 354 · 22.106 · 70.00% | 3 / 220 · 21.827 · 55.17% |
| Scratch | binding 0.0 | 0 / 4 · 17.740 · 50.00% | 5 / 357 · 22.102 · 70.00% | 3 / 223 · 21.849 · 55.17% |
| Scratch | binding 2.0 | 0 / 4 · 17.740 · 50.00% | 8 / 372 · 22.094 · 70.00% | 3 / 238 · 21.947 · 55.17% |
| Scratch | contact 10.0/0.0 | 0 / 4 · 17.745 · 50.00% | 6 / 296 · 22.152 · 70.00% | 3 / 204 · 21.894 · 55.17% |
| Scratch | contact 10.0/0.4 | 0 / 4 · 17.744 · 50.00% | 8 / 293 · 22.150 · 70.00% | 3 / 190 · 21.898 · 55.17% |
| Scratch | contact 10.0/0.85 | 0 / 4 · 17.743 · 50.00% | 8 / 302 · 22.144 · 70.00% | 2 / 190 · 21.901 · 55.17% |
| Scratch | contact 11.0/0.0 | 0 / 4 · 17.757 · 50.00% | 8 / 262 · 22.205 · 70.00% | 2 / 174 · 21.967 · 55.17% |
| Scratch | contact 11.0/0.4 | 0 / 4 · 17.755 · 50.00% | 6 / 248 · 22.203 · 70.00% | 2 / 170 · 21.973 · 55.17% |
| Scratch | contact 11.0/0.85 | 0 / 4 · 17.755 · 50.00% | 6 / 253 · 22.197 · 70.00% | 2 / 166 · 21.976 · 55.17% |
| Scratch | contact 9.5/0.0 | 0 / 5 · 17.742 · 50.00% | 7 / 364 · 22.095 · 70.00% | 4 / 243 · 21.819 · 55.17% |
| Scratch | contact 9.5/0.4 | 0 / 4 · 17.740 · 50.00% | 8 / 372 · 22.094 · 70.00% | 3 / 237 · 21.824 · 55.17% |
| Scratch | contact 9.5/0.85 | 0 / 4 · 17.738 · 50.00% | 6 / 368 · 22.088 · 70.00% | 3 / 229 · 21.827 · 55.17% |
| Scratch | full | 2 / 36 · 17.784 · 75.00% | 16 / 1032 · 20.973 · 43.33% | 7 / 584 · 21.169 · 0.00% |
| Scratch | pole 0.0 | 0 / 4 · 17.830 · 75.00% | 12 / 380 · 21.046 · 36.67% | 0 / 175 · 21.061 · 0.00% |
| Scratch | pole 0.2 | 0 / 4 · 17.740 · 50.00% | 10 / 353 · 21.281 · 46.67% | 3 / 237 · 21.824 · 55.17% |
| Scratch | pole 0.85 | 0 / 4 · 17.740 · 50.00% | 8 / 379 · 22.533 · 83.33% | 3 / 237 · 21.824 · 55.17% |
| Scratch | pole 1.3 | 0 / 4 · 17.263 · 25.00% | 8 / 379 · 22.533 · 83.33% | 3 / 237 · 21.824 · 55.17% |
| Scratch | pole 1.8 | 0 / 4 · 17.263 · 25.00% | 7 / 386 · 22.559 · 80.00% | 3 / 237 · 21.824 · 55.17% |
| Scratch | pole 2.5 | 0 / 11 · 17.270 · 0.00% | 7 / 386 · 22.559 · 80.00% | 3 / 237 · 21.824 · 55.17% |

#### chain_balance01

| Task | Setting | Short | Medium | Validation |
| --- | --- | --- | --- | --- |
| R1 | field 0.04/0.0 | 23 / 405 · 18.406 · 69.84% | 30 / 1488 · 19.892 · 31.25% | 27 / 2660 · 26.248 · 17.86% |
| R1 | field 0.04/0.75 | 24 / 220 · 18.451 · 69.84% | 19 / 1014 · 19.936 · 31.25% | 20 / 1678 · 26.244 · 17.86% |
| R1 | field 0.04/1.5 | 18 / 129 · 18.462 · 69.84% | 16 / 641 · 19.926 · 32.81% | 17 / 1219 · 26.252 · 17.86% |
| R1 | field 0.04/2.4 | 14 / 100 · 18.469 · 69.84% | 16 / 498 · 19.969 · 32.81% | 10 / 938 · 26.282 · 14.29% |
| R1 | field 0.04/3.2 | 9 / 75 · 18.472 · 69.84% | 16 / 394 · 20.001 · 32.81% | 8 / 815 · 26.320 · 14.29% |
| R1 | field 0.15/0.0 | 26 / 405 · 18.375 · 68.25% | 27 / 1527 · 19.885 · 31.25% | 28 / 2644 · 25.930 · 10.71% |
| R1 | field 0.15/0.75 | 26 / 223 · 18.421 · 68.25% | 17 / 1022 · 19.931 · 31.25% | 20 / 1717 · 25.909 · 10.71% |
| R1 | field 0.15/1.5 | 20 / 132 · 18.433 · 68.25% | 13 / 631 · 19.924 · 31.25% | 16 / 1230 · 25.905 · 10.71% |
| R1 | field 0.15/2.4 | 16 / 102 · 18.440 · 68.25% | 13 / 481 · 19.969 · 31.25% | 8 / 970 · 25.933 · 10.71% |
| R1 | field 0.15/3.2 | 11 / 77 · 18.444 · 68.25% | 13 / 377 · 20.004 · 31.25% | 8 / 829 · 25.968 · 10.71% |
| R1 | field 0.32/0.0 | 28 / 378 · 18.411 · 66.67% | 26 / 1544 · 19.860 · 29.69% | 26 / 2752 · 25.982 · 14.29% |
| R1 | field 0.32/0.75 | 26 / 222 · 18.460 · 66.67% | 16 / 1011 · 19.910 · 29.69% | 18 / 1849 · 25.967 · 14.29% |
| R1 | field 0.32/1.5 | 22 / 136 · 18.471 · 66.67% | 12 / 639 · 19.929 · 29.69% | 15 / 1331 · 25.964 · 14.29% |
| R1 | field 0.32/2.4 | 20 / 111 · 18.476 · 66.67% | 12 / 483 · 19.976 · 29.69% | 9 / 1057 · 25.994 · 14.29% |
| R1 | field 0.32/3.2 | 14 / 86 · 18.474 · 65.08% | 12 / 392 · 20.010 · 29.69% | 9 / 895 · 26.032 · 14.29% |
| R1 | field 0.45/0.0 | 28 / 369 · 18.200 · 61.90% | 26 / 1552 · 20.138 · 39.06% | 25 / 2836 · 25.832 · 14.29% |
| R1 | field 0.45/0.75 | 26 / 217 · 18.252 · 61.90% | 16 / 1015 · 20.190 · 39.06% | 17 / 1938 · 25.818 · 14.29% |
| R1 | field 0.45/1.5 | 22 / 133 · 18.264 · 61.90% | 12 / 652 · 20.211 · 39.06% | 14 / 1404 · 25.815 · 14.29% |
| R1 | field 0.45/2.4 | 20 / 110 · 18.270 · 61.90% | 12 / 495 · 20.258 · 39.06% | 8 / 1129 · 25.845 · 14.29% |
| R1 | field 0.45/3.2 | 14 / 85 · 18.269 · 60.32% | 12 / 397 · 20.294 · 39.06% | 9 / 938 · 25.886 · 14.29% |
| R1 | field 0.65/0.0 | 28 / 355 · 18.152 · 58.73% | 26 / 1578 · 20.347 · 43.75% | 25 / 2843 · 26.369 · 57.14% |
| R1 | field 0.65/0.75 | 26 / 213 · 18.203 · 58.73% | 16 / 1025 · 20.393 · 43.75% | 18 / 1915 · 26.397 · 57.14% |
| R1 | field 0.65/1.5 | 22 / 130 · 18.215 · 58.73% | 12 / 663 · 20.412 · 43.75% | 15 / 1380 · 26.412 · 57.14% |
| R1 | field 0.65/2.4 | 20 / 108 · 18.220 · 58.73% | 12 / 501 · 20.457 · 43.75% | 9 / 1109 · 26.458 · 57.14% |
| R1 | field 0.65/3.2 | 14 / 84 · 18.218 · 57.14% | 12 / 400 · 20.492 · 43.75% | 10 / 925 · 26.509 · 57.14% |
| R1 | field 1.0/0.0 | 29 / 373 · 18.169 · 57.14% | 24 / 1616 · 20.946 · 60.94% | 25 / 2843 · 26.369 · 57.14% |
| R1 | field 1.0/0.75 | 26 / 227 · 18.228 · 57.14% | 16 / 1065 · 20.985 · 60.94% | 18 / 1915 · 26.397 · 57.14% |
| R1 | field 1.0/1.5 | 22 / 137 · 18.246 · 58.73% | 13 / 711 · 21.019 · 60.94% | 15 / 1380 · 26.412 · 57.14% |
| R1 | field 1.0/2.4 | 18 / 111 · 18.252 · 58.73% | 12 / 543 · 21.061 · 60.94% | 9 / 1109 · 26.458 · 57.14% |
| R1 | field 1.0/3.2 | 12 / 85 · 18.251 · 57.14% | 12 / 435 · 21.089 · 60.94% | 10 / 925 · 26.509 · 57.14% |
| R1 | full | 14 / 85 · 18.269 · 60.32% | 12 / 397 · 20.294 · 39.06% | 9 / 938 · 25.886 · 14.29% |
| Scratch | field 0.04/0.0 | 1 / 30 · 17.729 · 75.00% | 12 / 930 · 20.794 · 40.00% | 7 / 600 · 21.031 · 0.00% |
| Scratch | field 0.04/0.75 | 1 / 27 · 17.496 · 75.00% | 9 / 646 · 20.849 · 43.33% | 2 / 348 · 21.008 · 3.45% |
| Scratch | field 0.04/1.5 | 0 / 11 · 17.706 · 75.00% | 12 / 454 · 20.896 · 43.33% | 0 / 234 · 21.028 · 3.45% |
| Scratch | field 0.04/2.4 | 0 / 5 · 17.709 · 75.00% | 12 / 352 · 20.948 · 43.33% | 0 / 182 · 21.073 · 3.45% |
| Scratch | field 0.04/3.2 | 0 / 5 · 17.716 · 75.00% | 12 / 288 · 21.004 · 43.33% | 0 / 150 · 21.066 · 0.00% |
| Scratch | field 0.15/0.0 | 1 / 31 · 17.639 · 50.00% | 11 / 966 · 20.956 · 46.67% | 11 / 678 · 21.211 · 10.34% |
| Scratch | field 0.15/0.75 | 1 / 28 · 17.407 · 50.00% | 9 / 638 · 21.010 · 46.67% | 6 / 428 · 21.186 · 13.79% |
| Scratch | field 0.15/1.5 | 0 / 11 · 17.618 · 50.00% | 9 / 431 · 21.064 · 46.67% | 5 / 300 · 21.206 · 13.79% |
| Scratch | field 0.15/2.4 | 0 / 5 · 17.622 · 50.00% | 9 / 327 · 21.124 · 46.67% | 2 / 231 · 21.278 · 13.79% |
| Scratch | field 0.15/3.2 | 0 / 5 · 17.630 · 50.00% | 9 / 266 · 21.184 · 46.67% | 2 / 189 · 21.273 · 10.34% |
| Scratch | field 0.32/0.0 | 1 / 31 · 17.639 · 50.00% | 13 / 999 · 21.762 · 70.00% | 14 / 719 · 21.645 · 55.17% |
| Scratch | field 0.32/0.75 | 1 / 28 · 17.407 · 50.00% | 10 / 660 · 21.806 · 70.00% | 8 / 451 · 21.695 · 58.62% |
| Scratch | field 0.32/1.5 | 0 / 11 · 17.618 · 50.00% | 9 / 462 · 21.846 · 70.00% | 8 / 311 · 21.739 · 58.62% |
| Scratch | field 0.32/2.4 | 0 / 5 · 17.622 · 50.00% | 9 / 346 · 21.891 · 70.00% | 4 / 234 · 21.828 · 58.62% |
| Scratch | field 0.32/3.2 | 0 / 5 · 17.630 · 50.00% | 9 / 280 · 21.935 · 70.00% | 3 / 193 · 21.830 · 55.17% |
| Scratch | field 0.45/0.0 | 1 / 31 · 17.639 · 50.00% | 13 / 998 · 22.272 · 86.67% | 14 / 719 · 21.645 · 55.17% |
| Scratch | field 0.45/0.75 | 1 / 28 · 17.407 · 50.00% | 10 / 665 · 22.319 · 86.67% | 8 / 451 · 21.695 · 58.62% |
| Scratch | field 0.45/1.5 | 0 / 11 · 17.618 · 50.00% | 9 / 465 · 22.357 · 86.67% | 8 / 311 · 21.739 · 58.62% |
| Scratch | field 0.45/2.4 | 0 / 5 · 17.622 · 50.00% | 9 / 350 · 22.398 · 86.67% | 4 / 234 · 21.828 · 58.62% |
| Scratch | field 0.45/3.2 | 0 / 5 · 17.630 · 50.00% | 9 / 283 · 22.436 · 86.67% | 3 / 193 · 21.830 · 55.17% |
| Scratch | field 0.65/0.0 | 1 / 31 · 17.639 · 50.00% | 13 / 1009 · 22.240 · 83.33% | 14 / 719 · 21.645 · 55.17% |
| Scratch | field 0.65/0.75 | 1 / 28 · 17.407 · 50.00% | 8 / 672 · 22.289 · 83.33% | 8 / 451 · 21.695 · 58.62% |
| Scratch | field 0.65/1.5 | 0 / 11 · 17.618 · 50.00% | 7 / 464 · 22.332 · 83.33% | 8 / 311 · 21.739 · 58.62% |
| Scratch | field 0.65/2.4 | 0 / 5 · 17.622 · 50.00% | 7 / 349 · 22.375 · 83.33% | 4 / 234 · 21.828 · 58.62% |
| Scratch | field 0.65/3.2 | 0 / 5 · 17.630 · 50.00% | 8 / 282 · 22.416 · 83.33% | 3 / 193 · 21.830 · 55.17% |
| Scratch | field 1.0/0.0 | 0 / 44 · 17.237 · 25.00% | 13 / 1009 · 22.240 · 83.33% | 14 / 719 · 21.645 · 55.17% |
| Scratch | field 1.0/0.75 | 0 / 17 · 17.117 · 25.00% | 8 / 672 · 22.289 · 83.33% | 8 / 451 · 21.695 · 58.62% |
| Scratch | field 1.0/1.5 | 0 / 11 · 17.116 · 25.00% | 7 / 464 · 22.332 · 83.33% | 8 / 311 · 21.739 · 58.62% |
| Scratch | field 1.0/2.4 | 0 / 6 · 17.120 · 25.00% | 7 / 349 · 22.375 · 83.33% | 4 / 234 · 21.828 · 58.62% |
| Scratch | field 1.0/3.2 | 0 / 5 · 17.125 · 25.00% | 8 / 282 · 22.416 · 83.33% | 3 / 193 · 21.830 · 55.17% |
| Scratch | full | 0 / 5 · 17.630 · 50.00% | 9 / 283 · 22.436 · 86.67% | 3 / 193 · 21.830 · 55.17% |

#### chain_cv05

| Task | Setting | Short | Medium | Validation |
| --- | --- | --- | --- | --- |
| R1 | disjoint | 23 / 192 · 17.917 · 39.68% | 16 / 975 · 19.858 · 29.69% | 15 / 1887 · 25.780 · 14.29% |
| R1 | full | 31 / 240 · 17.929 · 39.68% | 15 / 1000 · 19.858 · 28.12% | 18 / 1926 · 25.721 · 14.29% |
| R1 | no_chiral | 24 / 251 · 18.347 · 58.73% | 14 / 1081 · 20.334 · 35.94% | 18 / 1948 · 26.828 · 35.71% |
| R1 | no_lam | 20 / 137 · 18.079 · 60.32% | 18 / 642 · 20.617 · 62.50% | 6 / 1503 · 26.280 · 17.86% |
| R1 | no_shift | 31 / 249 · 17.927 · 39.68% | 14 / 1006 · 19.867 · 28.12% | 16 / 1874 · 25.751 · 14.29% |
| R1 | no_weld | 23 / 232 · 18.210 · 44.44% | 7 / 714 · 19.774 · 23.44% | 7 / 1356 · 25.602 · 21.43% |
| R1 | old_modes | 19 / 231 · 18.617 · 53.97% | 13 / 1132 · 19.841 · 26.56% | 16 / 1911 · 25.756 · 14.29% |
| R1 | sheet0 | 12 / 123 · 18.016 · 39.68% | 14 / 911 · 19.864 · 28.12% | 16 / 1864 · 25.752 · 14.29% |
| Scratch | disjoint | 1 / 15 · 17.650 · 50.00% | 7 / 628 · 20.705 · 43.33% | 9 / 428 · 21.146 · 13.79% |
| Scratch | full | 1 / 24 · 17.539 · 50.00% | 10 / 628 · 20.706 · 43.33% | 9 / 435 · 21.143 · 13.79% |
| Scratch | no_chiral | 0 / 32 · 17.195 · 25.00% | 6 / 689 · 20.448 · 26.67% | 9 / 446 · 23.110 · 55.17% |
| Scratch | no_lam | 0 / 6 · 18.166 · 50.00% | 13 / 462 · 21.996 · 76.67% | 1 / 235 · 21.768 · 34.48% |
| Scratch | no_shift | 1 / 19 · 17.730 · 50.00% | 10 / 603 · 20.724 · 43.33% | 10 / 418 · 21.253 · 10.34% |
| Scratch | no_weld | 1 / 23 · 17.530 · 50.00% | 4 / 456 · 20.677 · 36.67% | 7 / 283 · 20.525 · 13.79% |
| Scratch | old_modes | 0 / 14 · 17.475 · 25.00% | 7 / 601 · 21.630 · 36.67% | 10 / 376 · 21.400 · 13.79% |
| Scratch | sheet0 | 1 / 15 · 17.650 · 50.00% | 6 / 616 · 20.709 · 43.33% | 9 / 411 · 21.260 · 13.79% |

### Fit and chart evidence

The first orientation pass minimizes the residual of a proper screw fit. The second pass compares the local and coarse signed-volume predictions on two fitted charts. The final weight of the coarse term is 0.01. The weight for the raw correlation is 0.18. The repeated fit-margin weight is 0.0. The compact pressure uses a cutoff of 8.5 Å and a coefficient of 0.75. The full orientation grid stores both candidate outcomes for each input. A second use of the local fit margin favored one orientation even when the predicted volumes opposed it.

| Study | Task | Group | Hits | Calls | Uniform | Precision | Recall | RMSD | Agreement | Reflections |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| chain_cv01 · 0.04/0.18/0.0 | R1 | medium | 17 | 1,197 | 5.538 | 1.42% | 1.88% | 20.1069 | 0.37196 | 34.38% |
| chain_cv01 · 0.04/0.18/0.0 | R1 | short | 31 | 319 | 1.221 | 9.72% | 15.35% | 17.8687 | 0.40210 | 38.10% |
| chain_cv01 · 0.04/0.18/0.0 | R1 | val | 17 | 1,903 | 4.521 | 0.89% | 2.49% | 25.7712 | 0.37564 | 14.29% |
| chain_cv01 · 0.15/0.18/0.15 | R1 | medium | 19 | 1,137 | 5.193 | 1.67% | 2.10% | 20.0062 | 0.37225 | 34.38% |
| chain_cv01 · 0.15/0.18/0.15 | R1 | short | 21 | 309 | 1.190 | 6.80% | 10.40% | 18.4782 | 0.40834 | 69.84% |
| chain_cv01 · 0.15/0.18/0.15 | R1 | val | 21 | 1,725 | 4.165 | 1.22% | 3.07% | 26.2320 | 0.37523 | 14.29% |
| chain_cv01 · 0.04/0.18/0.0 | Scratch | medium | 8 | 684 | 3.038 | 1.17% | 1.37% | 20.7782 | 0.33735 | 40.00% |
| chain_cv01 · 0.04/0.18/0.0 | Scratch | short | 0 | 17 | 0.070 | 0.00% | 0.00% | 17.2510 | 0.37455 | 25.00% |
| chain_cv01 · 0.04/0.18/0.0 | Scratch | val | 8 | 439 | 0.876 | 1.82% | 5.10% | 21.3832 | 0.40694 | 13.79% |
| chain_cv01 · 0.15/0.18/0.15 | Scratch | medium | 8 | 667 | 2.997 | 1.20% | 1.37% | 21.0342 | 0.33856 | 43.33% |
| chain_cv01 · 0.15/0.18/0.15 | Scratch | short | 1 | 20 | 0.076 | 5.00% | 3.45% | 17.7460 | 0.38157 | 50.00% |
| chain_cv01 · 0.15/0.18/0.15 | Scratch | val | 6 | 417 | 0.848 | 1.44% | 3.82% | 21.3218 | 0.40692 | 10.34% |
| chain_cv03 · 0.04/0.18/0.0 | R1 | medium | 16 | 1,051 | 4.592 | 1.52% | 1.77% | 19.9239 | 0.37500 | 32.81% |
| chain_cv03 · 0.04/0.18/0.0 | R1 | short | 30 | 227 | 0.896 | 13.22% | 14.85% | 17.8471 | 0.40624 | 36.51% |
| chain_cv03 · 0.04/0.18/0.0 | R1 | val | 17 | 1,913 | 4.587 | 0.89% | 2.49% | 25.6907 | 0.37268 | 14.29% |
| chain_cv03 · 0.15/0.18/0.15 | R1 | medium | 17 | 1,022 | 4.544 | 1.66% | 1.88% | 19.9305 | 0.37199 | 31.25% |
| chain_cv03 · 0.15/0.18/0.15 | R1 | short | 26 | 223 | 0.856 | 11.66% | 12.87% | 18.4214 | 0.41065 | 68.25% |
| chain_cv03 · 0.15/0.18/0.15 | R1 | val | 20 | 1,717 | 4.204 | 1.16% | 2.93% | 25.9089 | 0.37232 | 10.71% |
| chain_cv03 · 0.04/0.18/0.0 | Scratch | medium | 8 | 644 | 2.897 | 1.24% | 1.37% | 21.5884 | 0.33697 | 66.67% |
| chain_cv03 · 0.04/0.18/0.0 | Scratch | short | 1 | 28 | 0.089 | 3.57% | 3.45% | 17.4072 | 0.37794 | 50.00% |
| chain_cv03 · 0.04/0.18/0.0 | Scratch | val | 8 | 453 | 0.897 | 1.77% | 5.10% | 21.2488 | 0.40885 | 17.24% |
| chain_cv03 · 0.15/0.18/0.15 | Scratch | medium | 9 | 638 | 2.862 | 1.41% | 1.54% | 21.0100 | 0.33898 | 46.67% |
| chain_cv03 · 0.15/0.18/0.15 | Scratch | short | 1 | 28 | 0.089 | 3.57% | 3.45% | 17.4072 | 0.37794 | 50.00% |
| chain_cv03 · 0.15/0.18/0.15 | Scratch | val | 6 | 428 | 0.866 | 1.40% | 3.82% | 21.1857 | 0.40871 | 13.79% |

### Validation rehearsal rehearsal02

| Task | Variant | Grouped hits | Calls | Uniform | Precision | Recall | RMSD | Agreement | Reflections |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| R1 | disjoint | 16 | 1,857 | 4.428 | 0.86% | 2.34% | 25.7662 | 0.37807 | 10.71% |
| R1 | full | 16 | 1,864 | 4.466 | 0.86% | 2.34% | 25.7643 | 0.37816 | 10.71% |
| R1 | no_shift | 16 | 1,881 | 4.486 | 0.85% | 2.34% | 25.6972 | 0.37643 | 10.71% |
| R1 | no_weld | 7 | 1,286 | 3.111 | 0.54% | 1.02% | 25.8749 | 0.36789 | 32.14% |
| R1 | old_modes | 16 | 1,925 | 4.597 | 0.83% | 2.34% | 26.0327 | 0.37609 | 21.43% |
| R1 | sheet_zero | 16 | 1,840 | 4.391 | 0.87% | 2.34% | 25.6952 | 0.37666 | 10.71% |
| Scratch | disjoint | 8 | 423 | 0.868 | 1.89% | 5.10% | 21.6831 | 0.41077 | 55.17% |
| Scratch | full | 8 | 431 | 0.868 | 1.86% | 5.10% | 21.6788 | 0.41043 | 55.17% |
| Scratch | no_shift | 8 | 422 | 0.846 | 1.90% | 5.10% | 21.6693 | 0.41055 | 55.17% |
| Scratch | no_weld | 7 | 281 | 0.485 | 2.49% | 4.46% | 20.5981 | 0.40180 | 13.79% |
| Scratch | old_modes | 9 | 407 | 0.781 | 2.21% | 5.73% | 21.7953 | 0.41010 | 55.17% |
| Scratch | sheet_zero | 8 | 423 | 0.868 | 1.89% | 5.10% | 21.6904 | 0.41105 | 55.17% |

### Validation rehearsal rehearsal03

| Task | Variant | Grouped hits | Calls | Uniform | Precision | Recall | RMSD | Agreement | Reflections |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| R1 | disjoint | 17 | 1,852 | 4.428 | 0.92% | 2.49% | 25.7735 | 0.37746 | 14.29% |
| R1 | full | 19 | 1,901 | 4.572 | 1.00% | 2.78% | 25.8057 | 0.37542 | 14.29% |
| R1 | no_shift | 20 | 1,880 | 4.526 | 1.06% | 2.93% | 25.8620 | 0.37848 | 14.29% |
| R1 | no_weld | 10 | 1,365 | 3.287 | 0.73% | 1.46% | 25.6378 | 0.36949 | 25.00% |
| R1 | old_modes | 17 | 2,037 | 4.877 | 0.83% | 2.49% | 25.7620 | 0.37733 | 14.29% |
| R1 | sheet_zero | 16 | 1,842 | 4.398 | 0.87% | 2.34% | 25.7541 | 0.37682 | 14.29% |
| Scratch | disjoint | 8 | 447 | 0.952 | 1.79% | 5.10% | 21.3158 | 0.40966 | 17.24% |
| Scratch | full | 8 | 443 | 0.888 | 1.81% | 5.10% | 21.2929 | 0.41009 | 17.24% |
| Scratch | no_shift | 8 | 439 | 0.881 | 1.82% | 5.10% | 21.2123 | 0.41082 | 13.79% |
| Scratch | no_weld | 7 | 271 | 0.474 | 2.58% | 4.46% | 20.6745 | 0.40266 | 13.79% |
| Scratch | old_modes | 8 | 406 | 0.791 | 1.97% | 5.10% | 21.3389 | 0.41102 | 13.79% |
| Scratch | sheet_zero | 8 | 429 | 0.871 | 1.86% | 5.10% | 21.2238 | 0.41101 | 13.79% |

## Enrollment and final interpretation

The full training archives supplied the prevalence intercepts. The same six operators acted in the matched configurations. The tests separated mathematical identities, finite-precision checks and empirical forecasts. The complete historical comparison uses the original budgets and the immutable snapshots.

The enrollment digest is `032786fef8f99c27d76af89895498ebcd0db8833601cc10cac75e506ee90b265`. The held-out schedule completed 23 jobs with USD 0.00 remote spend. All 3,009 restored predictions matched. See [the main results](RESULTS_THETA.md) for all thresholds, per-seed scores, confidence intervals, source paths and exceptions.

## Remaining uncertainty

Use new independent sequence groups. Register the orientation and sheet controls before fitting. Measure true contacts at recruitment and after relaxation separately. Compare the spectral blend and a zero-blend control on independent training folds. Keep the agreement criterion and record the RMSD at each checkpoint. Measure the angular and signed-volume residuals on a separate R2 training fold. Record bond error and proper RMSD together.

A surrogate sign decision does not prove global recovery. Training-set optimization and finite validation reuse can induce a selection effect. New validation data and additional groups are necessary to test stability across different input lengths.

## Replay

```sh
.cache/env/bin/python -B verify_release.py --replay
```
