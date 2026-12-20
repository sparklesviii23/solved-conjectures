# Θ-Net v2 experimental record

## Frozen verification failure

The frozen command `./verify_release.py --replay` fails at line 317 of
`scripts/negatives.py`. All 188 altered records were rejected. The 188 labels
contain 187 distinct strings. Lines 179 and 304 both use `Wrong graph order`.
The first changes `n` to 16,000. The second changes `rank.graph.order` to 16,384.
The required equality of label counts is false. See `results/frozen_verifier.json`.

The frozen sources and the 34 execution records are unchanged. The separate
post-run command `./verify_evidence.py --replay` checks the evidence inventory.
It records the failure, compares the full rejection sequence with the declared
cases, and runs the remaining replay and publication checks. The command does
not certify a successful frozen release. The evidence inventory includes this
additional reporting program. The pre-run inventory excludes it.

(c) 2026 Vlad-Andrei Pomirleanu

## Scope and host

The target is a two-level reversible pair operator on the local Apple M4 Pro with 25,769,803,776 bytes of unified memory. FP32 is the model precision. An exclusive file lock serializes numerical work. A Python audit hook rejects network calls. The archive reader cuts each development stream before the held-out records. For R2 it seeks past the held-out prefix and supplies only schema constants. Raw archive digests require no decoding.

The directory contained a partial implementation at the start of this continuation. Its original receipt in `results/start.json` matched a new bytewise check. The first six inventory lengths are 663, 487, 158, 809, 190 and 358. The two Θ-Net source and publication lengths are 316 and 400. The separate Scratch archive digest is checked explicitly. The source and release pins are in `scripts/protect.py`. The external charge is USD 0.00.

## Development observations

Numbers in this section are exploratory. Use the enrolled measurements for decisions. Timings use synchronization before and after each operation.

1. Direct Schur subtraction does not imply orthogonality. For one block and one scalar, three nonzero real factors cannot be mutually orthogonal. The implementation removes the remaining local component along the restricted global action. A two-column least-squares fit then makes the exact active residual orthogonal to both factors. Each fitted amplitude is constant over a channel. Disjoint leaf supports preserve the first orthogonality after fitting.
2. At order 32,768 the first native graph preparation used 12.7 to 15.0 ms after warmup. The eight pivots matched a normalized double-precision reference. The spectral filter uses three applications of a tridiagonal inverse with an eight-column Woodbury correction. The trajectory depends on the observations only.
3. At order 8,192 the first 32-slot forward used 167.6 ms. The full step used 775.1 ms and 2.71 GB of active memory. The modified large-order quotient uses 16 slots. A stored anchor carries distinct row and column features. Each direction has four channels for a triangle operand. A residual slot has an explicit transpose partner.
4. An attempted eager evaluation inside one outer differentiation trace retained the intermediates. The memory monitor stopped this experiment. A separate tape now evaluates the interfaces and calls a local vector-Jacobian product per tile. The first 32,768-row step used 1.998 GB. The time was 1,420 ms. A fused pair of integer shears then reduced that time to 1,064 ms. The fused operation uses eight slot vectors per SIMD group and reverses the word sequence in registers.
5. The first 64-row tile comparison failed. The reduction over 2,496 bank columns and the 160-column shape projection used different reduction trees at small row counts. Separate 64-column bank products and separate node and summary projections removed this difference. At order 4,160 all seven output fields had zero changed bits with tiles of 64, 2,048 and 4,096 rows. The maximum relative parameter-gradient difference was 5.16 × 10⁻⁷ in this development check.

6. The first large graph sweep used 5.216 GB of active memory for one 131,072-row Adam step. A 262,144-row forward used 6.414 GB. Both values are development observations. They predate the final endpoint calculation. A large-order graph stores every residual edge in both directions. The row adjoint uses the reciprocal edge and a separate reduction for repeated anchors.
7. For 2,048 rows, three pairs of planted operators gave a relative product-error ratio between 9.1 and 10.3. The same support served both methods. A separate missing-entry witness gives different dense products from identical sampled data. No uniform error ratio follows for unobserved completions.
8. The 210 s A pilot with tether 0.20 and decay 0.02 reached validation RMSD 4.17623 and agreement 0.49451 at 3,380 steps. At 15,637 steps those values were 4.40078 and 0.47806. A check at the end of the budget alone would miss the earlier optimum. The R2 pilot gave 1.17244 Å and 0.014537 Å at 32 bond steps. The states are fixed during a geometric intervention. See `results/development/a210c1.json` and `results/development/r2grid1.json`.
9. The 900-update R1 training folds gave 7.9% short-chain reflections for a gap of at most two sites, against 34.9% for adjacent ends only. The corresponding RMSD values were 17.095 and 17.705 Å. At medium order the extended seam reduced neither validation RMSD nor reflection frequency. Initial short-chain recruitment reached 14 of 40 true patch members in the final coordinates. The validation partition contained only medium chains and had no true patch members in this run.

10. The shared-endpoint witness exposed a residual error. Applying relief only to candidates left ordinary background forces on both moving arcs. The largest distance was 7.573 Å for a required value below 7.5 Å in the original regression test. The active hinge now attenuates all unsupported background springs in the width-three corridor. Bond, stack and weld springs retain their strength. The witness then passed. The transport uses one contact column per patch and a common drive coefficient of 0.82.
11. In the first CPU comparison, the bank modulation changed at tile boundaries. The number of leaves changed the multiplication algorithm. One leaf per CPU bank evaluation fixed the primal mismatch. The MLX CPU reduction of 260 partial parameter products then gave a maximum relative difference of 1.26423 × 10⁻⁶. A balanced reduction of consecutive blocks gave 5.103 × 10⁻⁷. The corresponding PyTorch CPU comparison gave 3.552 × 10⁻⁷. The CPU reference no longer requests early evaluation within an outer derivative trace. That request had caused a memory stop in one development run.
12. For the 4,160-site Metal witness, the seven forward fields and the loss had identical bytes. The maximum relative gradient error was 3.872 × 10⁻⁷. This check uses the entire row path, including the two local metric corrections. Eager evaluation within each geometry derivative increased the 32,768-site step peak to 5.99 GB. Deferring the geometry kernels and evaluating at the interface reduced this peak to 1.71 GB. The two measured step times were 753 and 762 ms.
13. An unregularized A fit selected 3,780 updates at 48.04 s of its 96 s budget. RMSD was 4.16909 with agreement 0.49444. The schedule for a 600 s cosine horizon gave 4.33979 at 96 s. A second fit with decay 0.04, tether 0.16 and spectral blend 0.045 selected 2,568 updates at 36.01 s. The selected RMSD was 4.16748 with agreement 0.49489. Neither fit supports a claim that decay alone prevents late drift. The sampling rule includes the earlier transient in the set of possible validation checkpoints.
14. In the initial three-backend probe, four of 168 directional comparisons exceeded 10⁻⁵. The largest discrepancy was 1.1010 × 10⁻⁵ for the metric input projection of the 256-site A case. Replacing the thin QR alone did not remove the discrepancy. In the subsequent calibrated configuration all 168 comparisons passed with a maximum of 6.152 × 10⁻⁶. This probe uses one evaluation per backend. The full qualification uses three.
15. A free-arc constraint before scaffold orientation increased agreement but frequently changed the sign decision. An eight-step projected stress correction after orientation gave 35 hits from 1,120 calls on the short R1 folds. The uniform expectation was 4.41 hits. It retained 18 hits in imposed patches. The projection preserves rigid cylinder distances. The validation agreement changed from 0.3770 to 0.4001. The validation RMSD increased from 25.78 to 26.34 Å. The records are `arc1.json` and `contour01.json` in the development directory.

16. The median R2 distances of 25 sufficiently sampled bond classes were computed on training examples only. A 0.35 blend with the predicted metric gave a validation RMSD of 1.17757 Å and bond MAE of 0.011227 Å after 60 seconds. The record is `r2blend1.json`. Counts and lengths are reproducible from `scripts/bond_control.py`.
17. A screened A contour correction increased validation agreement for both stored training states in `spans1.json`. A four-step correction raised the derivative discrepancy to 1.72 × 10⁻⁴ at order 256. A soft radius of 0.8 in both numerator and denominator preserves the zero-stress radius and reduces the local derivative. Three such corrections passed the 168-direction probe in `diag04.json`. The two subsequent pilot selections had RMSD 4.21506 and 4.21889 with agreement 0.49904 and 0.49689. Both trajectories had later drift.
18. The first complete qualification rehearsal passed all 840 unit cases. Repeat signatures then differed in the Metal node, residual and endpoint gradients at five orders and input combinations. The cause was a repeated-index broadcast of leaf endpoints. A single gather per leaf followed by a fixed reduction over its sites removed the discrepancy. In an independent development check all 336 R1 and 348 R1-Scratch validation predictions replayed exactly. The same check rejected 137 corruptions. See `rehearse01.json`. These measurements precede enrollment.

19. The local grammar preserves the comparison ordering with a bounded integer predecessor index. Six finite controls match the full probability band, open marginal, long-range probabilities, mate table and both log normalizers byte for byte. The cases include a periodic word and a 32,768-site boundary ladder. A second check reconstructs the final ribbon feature basis before global pivot selection. The initial prototype selected pivots before writing the last eight cut and site coordinates.
20. In the 120 s D fit, the original twelve-step projection gave validation error 0.2327156. The same fitted state with 64 overrelaxed steps gave 0.2311893. The projection relaxation was 1.65. The maximum directional gradient differences were below 4 × 10⁻⁶ in the focused check for both weight states. The development table is `stress1.json`.
21. The A time multiplier used a positive floor plus an inverse cubic transition. Over 180 s with a 600 s horizon the first candidate with transition time 39 s reached RMSD 4.33418 at 156.11 s. A second candidate with transition time 13.8 s reached 4.24115 at 156.11 s. The selected checkpoints occurred earlier in both runs. The stronger reduction reduced drift. It did not remove the need for a validation criterion. See `a180calm.json` and `a180calm2.json`.
22. On the fixed 900-update states the conditional exponential family increased short R1 true plaque members from 40 to 62 and surviving imposed hits from 18 to 30. The same trial increased surviving hits on medium Scratch folds from 10 to 22. The short and medium strata use disjoint group identifiers. The training sample for one fold excludes both that fold and validation. The validation results differ from the fold estimates. In particular the first intensity fit retained one true Scratch validation hit and no true R1 validation hit inside an imposed plaque. The records are `contacts1.json`, `sheets1.json` and `fusion1.json`.
23. A free fit to all measured within-stem spans overemphasized rare long offsets on Scratch. It reached its lower pitch bound. The bounded fit uses up to four same-strand steps and up to two offsets between antiparallel strands. On R1 the short-fold agreement increased from 0.4234 to 0.4829. The corresponding reflection fraction increased from 0.079 to 0.222. The geometry and the sign rule therefore require a joint check. The records are `shape1.json`, `shape2.json`, `shapehelix1.json` and `shapehelix2.json`.

24. The 1,200-update training-fold comparison used 12 independent fits. The state for a held-out training fold excluded both that fold and validation. The validation state used all training groups. On the short R1 folds, the 27-column control retained 12 true imposed pairs. The dipole retained 23. The two-level fit produced 36 total hits against 5.52 expected hits. On R1 validation the 38 total hits included no surviving recruited member. This was a transfer failure. The data are in `cv1200b.json`.
25. The initial fitted geometry gave a reflection fraction of 0.7931 on Scratch validation. A half interpolation of the reference and fitted screw parameters before projection reduced this value to 0.0690. The comparison used the final fitted shape for the local star tests. On short R1 folds the same intervention gave a reflection fraction of 0.1746 and agreement of 0.4756. The intervention held the original fitted intensity and each weight state fixed. See `gauge1.json`.
26. The original complete training groups had few short examples with fewer than three stems. A secondary experiment cut 279 distinct R1 and 113 distinct Scratch windows from training groups. Every input had a unique word at the selected length in its training partition. The window inherited its parent fold. In the 65 R1 windows with one or two stems, the initial model reached agreement 0.5231 and a reflection fraction 0.3729. The low stem count disables the far vote. It does not resolve global handedness. See `frag1.json`.
27. With intensity fitted again for the half-interpolated scaffold, sixteen contour iterations at ridge 0.20 and translation multiplier 0.76 gave short-fold R1 agreement 0.4844, reflection fraction 0.1905 and proper RMSD 17.067 Å. A stronger contraction raised agreement and increased RMSD. The shortest R1 training word had 53 symbols. Fold and independent validation errors have different length distributions. See `arc2.json`.
28. The seam comparison fixed the fit and changed only the junction rules. On the short R1 folds a two-position bridge with asymmetric bulges reduced the RMSD relative to a unit gap. In the medium R1 stratum, that larger bridge increased the reflection count. On the Scratch validation set this family produced no true weld hit. See `weld2.json`.

29. The next comparison recorded every output and gradient on all three devices. An index check expected 32-bit columns. PyTorch returned its native 64-bit index representation. The values were between 0 and 599. The certificate rejected this format. The exporter now casts all reported indices, including sparse columns, to a common 32-bit representation. The checker retained the original strict type test.
30. An expanded support study used the low-rank vertex decoder outside the pair cross for orders through 512. The stored residuals remained restricted to the represented entries. On medium Scratch folds a conditional penalty of 0.4 and a trunk coefficient of 1.3 increased true recruited pairs from 54 to 222. Only 14 reached the distance threshold. See `support1.json`.
31. In a separate geometric experiment the inverse on the admissible translation subspace supplied the three Schur columns. With a normalized radial correction of 0.98, ridge 0.015 and binding 42, 93 imposed hits survived on medium Scratch folds. This intervention increased the reflection fraction to 0.467. The stored summaries in `coupled1.json` include the displacement from sheet zero. The change did not have a uniform benefit.
32. The development sweep ran all eleven graph orders and eight planted words with one warmup and three measured repetitions. Graph order 32,768 used 11.659 ms to prepare, 178.122 ms to evaluate and 734.027 ms to train. Peak active device memory was 1,712,617,067 bytes for that step. The 131,072-site step and 262,144-site evaluation used 5,285,905,687 and 6,449,392,696 active bytes. The two largest words retained the boundary contact. The clock series is `graphpilot1.json`. These trials preceded the frozen runs.
33. Three stored A states gave the data for an orthogonally equivariant response fitted to training coordinates after alignment. A direct six-coefficient response reduced validation RMSD to 4.0299 and agreement to 0.43824. Smoothing with a screened path inverse only partly recovered agreement. A correction at three quarters strength followed by eight short-distance restoration steps gave 4.14138 and 0.49623. See `axes1.json`, `smooth1.json` and `elastic1.json`.

34. An eight-step correction with expansion 0.035 at a length of six gave 4.15696 Å and 0.49810 agreement on two held validation state evaluations (`radial1.json`). With expansion 0.032 applied during fitting, seeds 1 and 2 reached 4.20200 Å and 4.20575 Å by 132 s. A learning rate multiplier with transition at 9.6 s and floor 0.0015 reduced late drift. The 180 s seed 1 observation was 4.18074 Å with agreement 0.49890 (`gentle1.json`).
35. In the fixed 1,200-update geometry study (`bound1.json`), a binding coefficient of 28 on the full support gave 85 grouped medium Scratch hits, 57 surviving imposed hits, F1 0.0299 and reflection fraction 0.233. At binding 3.6 these counts were 30 and 17. The validation set had 26 hits with one surviving imposed hit at the larger coefficient. The combined profile was less useful on the short R1 training folds. A larger radial update with a small ridge could improve the number of imposed contacts on the medium folds but increased the reflection count.
36. A Metal permutation combined the slot reversal and channel swap. At order 32,768 it reduced the forward peak from 1.22 GB to 1.09 GB in a development profile. A compiled product adjoint increased the step peak to 1.93 GB. Separate differentiation of the two pivot factors reduced the same peak to 1.53 GB but sometimes exceeded 900 ms. Combining the 224-column projection with attention in one threadgroup increased warm forward times from 176–184 ms to 194–199 ms. These timings used the 16-vector implementation and a separate warmup. They are diagnostic values.


37. The paired chart reduces the 16 physical positions to eight canonically conjugate vectors without discarding any of the 16 observation slots. In a 32,768-site development test the warm graph passes used 132.1 and 135.2 ms. The two update times were 550.3 and 544.8 ms. The 168 directional comparisons in `diag08.json` had maximum relative error 6.528 × 10⁻⁶ after rounding upward. The additional position and momentum checks covered zero masks, asymmetric residual reversal and the exponent of the greatest finite binary32 value.
38. On the 300 R2 validation structures, the paired covariance response with coefficients 0.08 and 0.20 followed by 16 local steps reduced the mean RMSD over three stored states from 1.17812 to 1.17499 Å. All three states used seed 0. The independent 60 s runs `covbond1.json`, `covbond2.json` and `covbond3.json` used seeds 1, 2 and 0. Their means were 1.17963 Å and 0.011320 Å for proper RMSD and bond MAE.

39. Twelve new 1,200-update fits used the revised geometric field (`cv1200c.json`). The five held folds for short R1 words gave 31 grouped hits against 4.80 expected. Eighteen were reached on imposed pairs. The entry means were 17.208 Å, 0.4807 agreement and 0.127 reflection fraction. The matrix comparison retained four imposed hits. Removing the seams increased RMSD to 17.9 Å and the reflection fraction to 0.29. The separate medium Scratch folds retained 47 imposed hits. These are development observations.
40. The rank check now includes the full triangle. All 512 blocks in each channel had nonzero determinant residues on each backend. The guaranteed product rank was at least 2,032. The smallest numerical count after the same deduction was 2,018. The separate local operator check gave the lower bound 2,040 after the global term. See `scripts/two_scale.py` and the independent small determinants in `tests/test_v2_rank.py`.
41. Additional fields encoded 149 partition features, 183 surface features and 256 symbol triplets. Using all three increased the short training-fold conditional gain from 1.432 to 1.778 natural units per contact. The gain for the R1 validation groups decreased from −0.414 to −0.855. The same direction occurred on Scratch validation. A regional improvement in the training folds did not persist at larger orders (`basis1.json`).
42. In the disjoint fragment study (`frag2.json`), the short R1 windows with fewer than three rigid stems had agreement 0.5244 but reflection fraction 0.398. The local rule and the full rule selected the same results in this stratum. A unit weight on the raw volume reduced this fraction to 0.373. A window cut from a larger word can omit long-range partners. Its label does not represent an independently folded short word.
43. The paired chart was tested again with synchronization of all output fields (`graphpilot2.json`). At order 32,768 the graph median preparation, forward and step times were 11.559, 128.018 and 506.221 ms. The active step peak was 1.182 GB. The active peaks for training at 131,072 and evaluation at 262,144 were 3.751 and 3.977 GB. The fitted forward exponent was 0.8703 for orders from 2,048. At 30,000 and 32,768 the complete four-sheet medians were 1,077.981 and 1,184.358 ms. The selected configurations had zero and two nonbond clashes. All 19 cases included the warm pass and three timed passes. Each had a separate replay on the same host.
44. The normalized symbol-diversity weights and stronger ridge raised the validation conditional gain on Scratch from −0.206 to 0.342 natural units in the base design. The best R1 validation gain among the same settings was 0.164 at ridge 32. The number of surviving contacts was small for both settings. A conditional likelihood improvement alone did not establish a geometric improvement (`concentration1.json`).
45. The fields were combined at fixed trunk states (`mixture1.json`). With short coefficients 0.75 and 3, the R1 short training folds gave 39 hits, 26 surviving imposed hits, agreement 0.4875 and reflection fraction 0.175. With coefficients 1.5 and 2, the medium Scratch folds gave 61 hits and 40 surviving hits. The Scratch validation set gave 26 and 7. These values use the earlier sign margin. On R1 validation the second setting gave 38 grouped hits and zero on imposed dipoles.
46. The three 60 s R2 pilots `r2fitb0.json` to `r2fitb2.json` gave mean RMSD 1.17708 Å and mean bond error 0.01233 Å. The individual RMSDs were 1.17806, 1.17184 and 1.18134 Å. A response fitted to 2,000 training structures for each state gave 1.16750 Å with only three columns. Unrestricted fits of local displacements reduced RMSD further but violated local distances. The follow-up (`screen1.json`) measured coupling, the number of steps and a nonbond floor at fixed states. At 16 columns, ridge 0.1, amplitude 0.7, 14 steps and a floor of 1.36 Å, the validation means were 1.16219 Å for RMSD and 0.01165 Å for bonds. No nonbond pair had distance below 1 Å. The mean absolute error over all pair distances was 0.32353 Å.
47. For D the validation distance error with 64 overrelaxed steps and no momentum was 0.231189. On the observed metric alone, the error fell to 0.23085 with momentum 0.85 and 64 steps. At 192 steps it was 0.23073. With twelve possible starting powers it was 0.23061. The retained set has four starts. See `dseries1momentum.json`, `dseries1shrinkage.json` and `dseries1angles.json`.
48. The window study `gaugebook1.json` chose lengths 45, 48 and 52. The score for a possible interval counts internal matched sites with a penalty of two for each external mate. It uses no target coordinates. The sign predictions came from states trained without any member of the parent group. In the 56 R1 window entries with at most two stems, the earlier local score gave 15.61 Å and 26.8% reflections. At raw correlation weight ten, the corresponding values were 15.38 Å and 17.9%. In 293 windows with more stems, emphasis on the centroid vote lowered the reflection fraction from 50.9% to approximately 40%. The same preference gave 9.5% for complete short R1 training entries. Cutting windows and observing complete words are distinct experiments.
49. With tether 0.24 and spectral coefficient 0.006, the 160 s trial reached validation RMSD 4.18088 and agreement 0.49805 at the selected checkpoint. The final RMSD was near 4.178. The mean step took 14.8 ms. With tether 0.22 and coefficient 0.015, the earlier trial on the same seed gave 4.18074 and 0.49890 (`astead1.json` and `gentle1.json`).
50. A longer advance of the D starts exposed nearly tied stresses. The two lowest fitted stresses in the older control were 6.3026786 and 6.3026780 on Metal. Rounding changed their order on the other backends (`diag10.json`). The registered small index term fixed the frame ambiguity. The 32-step unrolled derivative still exceeded the relative bound (`diag11.json`). With 192 preparatory steps, an independent twelve-step fit gave one relative gradient difference of 0.0000102074. At four fitted steps, the worst discrepancy across five D states was below 0.0000045 (`condition4.json`).
51. A change of the ridge alone failed to stabilize the sparse triangle derivatives (`condition2.json`). Scaling the contraction as an empirical mean, with weight one over the number of sites, reduced the discrepancy on the two affected stored states from 0.00001664 and 0.00001366 to less than 0.0000021 (`condition3.json`). The fitted and initial comparisons then passed in all 168 directions. The largest relative discrepancy in this rehearsal was 0.000007986 (`diag13.json`). The subsequent independent qualification uses three fresh repeats per case.

52. The three 60 s R2 pilots with the bounded 16-term strain response gave mean selected validation RMSD 1.16408 Å, agreement 0.92617 and bond error 0.011862 Å. At fixed states, 32 initial bond updates reduced the latter value to 0.011719 Å with little change in RMSD. Seven updates specified the retained initial solve (`r2fitc0.json`, `r2fitc1.json` and `r2fitc2.json`).
53. The initialized order-32,768 graph had at least 24 rows per leaf with no active residual outside that leaf. The first 16 such rows on each side gave a numerical triangle count of at least 7,999 before subtracting the rank allowance of 16. The pure leaf factors gave a minimum of 2,007 singular values above the relative cutoff. Using only the four leaf anchors on each side lowered the numerical bound to 1,558. All 512 of the four-by-four determinants were nonzero for every channel pair under exact dyadic evaluation. This gives an algebraic lower bound of 2,032. The qualification program repeats these calculations on each backend.


54. Boundary exception for metadata. A manual check of public split sizes also parsed the separate `protocol/scratch.json` assignment file. The opening 400 characters contained held-out group identifiers and symbol strings. This exposed sequence metadata. It did not decode an example in a frozen data archive or reveal any coordinate target. No string from the display entered a fit, a hyperparameter, a split choice or a scoring rule. The subsequent reader requires the complete source inventory for all three sequence or structure assignment manifests. The preliminary inventory uses only their digests. The distinction between archive isolation and metadata visibility applies to this study.


55. The 12 fits in `cv1200d.json` used a fresh 1,200-update state for each fold and each sequence family. The R1 short training folds gave 35 grouped hits against 5.84 expected for a matched call count. Of these, 25 were imposed contacts. The matrix control retained six imposed contacts. Proper RMSD was 17.203 Å, agreement was 0.4867 and the reflection fraction was 0.111. Disabling welds raised the reflection fraction to 0.317. The longer R1 validation groups had 36 hits against 16.87 expected, with no surviving imposed hit. The medium Scratch folds gave 43 hits, 34 imposed. The matrix control gave 74 hits, 60 imposed. The independent Scratch validation score gave 22 hits, six imposed, compared with 24 and six for the matrix control. Thus the dipole construction did not dominate that control on all splits.
56. The training replay in `responses1.json` reconstructed the six graph coefficients and all sixteen R2 response coefficients. Each fit used three stored training states from `controls/states/`. The maximum absolute coefficient difference was zero. In particular, the stored numerical responses can be reconstructed without validation or held-out coordinates. The training of the auxiliary states and the statistical fits are development costs outside the final training clocks.
57. The graph study `strain1.json` fitted nine robust regressions on 798,000 sampled training pairs across three stored states. On validation, a half-strength 29-coefficient response with radius parameter 4.5 gave 4.18795 and 0.50472 agreement after six screening steps. The same six-step procedure without the learned response gave 4.14903 and 0.49697. The study distinguishes the local agreement objective from aligned coordinate error.
58. In the first test with a single site on the last leaf (`tails1mlx.json` and `tails1cpu.json`) the forward fields changed by 24,326 and 27,838 bits. The changes first occurred in the paired input projection on MLX CPU and the stage mixture on PyTorch CPU. Keeping the last batch of slot projections, attention and the chunked shear at a fixed width eliminated those changes. The test with seven valid final sites still failed in the site head (`tails2mlx.json` and `tails2cpu.json`). The implemented padding extends each CPU panel to the next multiple of 64, including a partial panel in the untiled reference. Only the valid sites enter the mean, the exponent reduction and the returned arrays.


59. After padding, the graph tests at orders 4,097, 4,098, 4,099, 4,103, 4,111, 4,127, 4,133 and 4,159 gave zero changed bits in the seven output fields and the objective. Across 72 comparisons the maximum relative tensor errors were 4.763 × 10⁻⁷ on Metal, 4.718 × 10⁻⁷ on MLX CPU and 5.182 × 10⁻⁷ on PyTorch CPU. Each comparison covered 38 parameter tensors. See `tails3metal.json`, `tails3mlx.json` and `tails3cpu.json`.


60. The joint fixed-state study `balance1.json` combined the six coordinate columns and the 29 pair columns on the same three A predictors. With gain 1.35, five relaxation steps and pair weight 0.35, the validation scores were 4.13765 and 0.49858. Increasing the pair weight to 0.70 gave 4.16048 and 0.50189. Removing two relaxation steps at weight 0.35 gave 4.08596 and 0.48573. A low coordinate error alone was insufficient for the joint objective.
61. Adding this response to the training path exposed a numerical failure. The first 168 directional trials in `diag14.json` had six failures at the strict \(10^{-5}\) limit. The largest error was \(2.4903\times10^{-5}\) in the metric output gradient on the order-256 A validation graph. Decreasing the spectral coefficient to 0.006 left four failures with a new fitted state in `diag15.json`. The decomposition in `gradient1.json` identified the bond term as the largest contributor. For the dense A objective, use the same softened chord on each side of the bond residual. Increase the direct latent distance weight from 0.25 to 2. The tests with fixed predictors in `condition8.json` then gave a maximum error of \(6.02\times 10^{-6}\) or less on the two order-256 controls at spectral coefficient 0.006. With a fresh 160-update state, `diag16.json` passed all 168 comparisons. The largest error was \(4.622\times10^{-6}\) or less. The scoring code still uses ordinary distances.


62. The 180 s A trial `acurve1.json` used tether 0.22, spectral coefficient 0.006, decoupled weight decay 0.04 and the two changes in the loss. It completed 12,497 updates in 180.016505886 s on the synchronized clock. The mean step took 14.405 ms. The earliest maximum of agreement minus 0.034 times RMSD occurred at update 5,877. The validation scores were 4.16540 and 0.50171. The last checkpoint gave 4.16943 and 0.50138. The decay clock had a 600 s horizon. This truncated trial gives no observation of the last 420 s.


63. The replay of the three coordinate or length regressions used all nine saved training states. It reproduced 51 of 51 coefficients exactly. The pair fit used seven weighted normal equations with a positive ridge. The coefficient check compares the serialized numerical values. A separate digest check covers all nine training states.
64. For the selected state of `acurve1.json`, the fixed-state grid `trade1.json` gave 4.15056 and 0.50018 at gain 1.5, pair weight 0.35, expansion 0.032 and five steps. With expansion 0.018 the scores were 4.13833 and 0.49909. With four steps, gain 1.35 and expansion 0.032 they were 4.13396 and 0.49869. A second grid over the kernel width and exponent (`trade2.json`) gave no clear simultaneous improvement.
65. On D, a training regression for ten eigenvalues used 128 examples with ten responses each (`shrink1.json`). With 22 columns and ridge 0.01, the validation relative distance error before the rank restriction was 0.04115 compared with 0.04160 for scalar shrinkage. After the four-start projection the errors were 0.23062 and 0.23073. The best sheet chosen with reference distances would have given 0.23045 and 0.23052, respectively. That comparison was a diagnostic bound. Inference uses only observed stress.


66. The D comparison in `frames1.json` used 128 held training cases across five folds and 24 validation cases. The spectral fit excluded the current fold. At 192 steps and four starts the errors on these two samples were 0.231434 and 0.230729 with scalar shrinkage, 0.231479 and 0.230619 with 22 fitted terms, and 0.231337 and 0.230677 with 12 terms. In the 12-term case, adding 20 other starting frames gave 0.231240 and 0.230729. The ranking of starts by stress on the observed metric did not generally match the ranking by error on the true metric.
67. With the same 1,200-update states as `cv1200d.json`, a projected contour target of 5.82 Å for immediate neighbors and a factor of 0.97 on the next three chord lengths gave 38 grouped hits, 27 surviving imposed hits, RMSD 17.15 Å and agreement 0.491 on the short R1 training folds. The change gave 23 hits on Scratch validation. A stronger drive of 1 in place of 0.18 gave 56 hits on the medium Scratch folds and 45 surviving imposed hits. On short R1 the stronger drive increased the reflection fraction. See `translation3.json`.
68. For the input partition in `seams1.json`, the short and medium R1 folds contained two and five true continuations, respectively, and R1 validation contained three. Every one occurred at gap one. Before the weld matching step, Scratch had zero true continuations at gap at most two on all 38 training or validation groups. Raising the diagnostic gap bound to eight left the count at zero, even when shorter stems were eligible. A more favorable energy assigned to this set of candidates cannot create a true continuation within the set. This statement concerns the available samples only.


69. The joint geometric intervention in `translation4.json` used contraction 0.80, trace-free moment coefficient 1.25, immediate chord 5.82 Å, extension 0.90 and drive 0.18. On short R1 training folds it gave 39 hits against 4.659 expected, with 30 surviving imposed members. The coordinate scores were 17.01274 Å, 0.48695 agreement and 0.12698 reflections. The 39 short windows with at most two rigid stems gave 14.65641 Å, 0.51872 agreement, 0.17857 reflections and seven surviving imposed hits. The other 170 windows gave 16.84729 Å, 0.50721 agreement, 0.45734 reflections and 24 surviving imposed hits. These windows are overlapping subsets of training examples. They do not represent 209 independent trials. On medium Scratch the settings 0.72, 0.75, 5.82 Å, 0.97 and 0.60 gave 56 hits against 20.48 expected and 46 surviving imposed hits. The same intervention without a size change on validation gave 22 hits and six surviving imposed hits.
70. The 78 perturbations of the discrete stack weights in `partition1.json` had a union of 356 candidate seams on the medium Scratch folds and 290 on Scratch validation. Two members of each union were true. With a fixed setting, the maximum number of matching true seams on either set was one. The candidate matching used a minimum stem length of two and admitted a single intervening site and asymmetric degree-two bulges. On short R1 training folds the count reached five with at least one perturbation. An alteration to the partition affects the whole coordinate estimate. The union of the proposed seams can contain incompatible junctions and cannot itself serve as a prediction.


71. A D trial with a 300 s objective stopped with a nonfinite update after a validation score of 0.2308365 at 45 s. A repeat with additional controls (`traced1.json`) captured the input of update 7,208 at 60.824535893 s. Training example 108 gave finite outputs and loss 1.82385993. Both compiled and ordinary differentiation gave nonfinite entries in eight parameter gradients. The four affected columns of the first attention derivative were 4 to 7, inclusive.
72. For the corresponding detail channel the squared norm after restriction and removal of the global column was \(2.1451\times10^{-20}\) on Metal. On MLX CPU it was \(1.2538\times10^{-9}\). The global squared norm was 483.48 in both cases (`tracegeo1.json` and `tracegeo1m.json`). The derivative of the direct quotient involved a squared denominator in the binary32 subnormal range. Scaling numerator and denominator by the same power of two eliminated the nonfinite derivative (`tracegeo2.json`). The relative gradient discrepancy still exceeded 2,200 (`traces1.json`). Suppressing the small direction below relative norm \(2^{-16}\) reduced the maximum output discrepancy to \(1.90\times10^{-6}\) and the maximum gradient discrepancy to \(5.01\times10^{-5}\) (`traces2.json`). This was still a failed gradient comparison.


73. With the new projection rule a 100 s D run completed 11,752 updates with finite states (`traces3.json`). The shorter decay horizon prevents a direct comparison of the update trajectories. The sensitivity grid in `limit1.json` then compared the same state that caused the derivative failure in trial 71. A gain of 1/8 before both uses of the 224-column attention input and the 12 fitted spectral terms gave maximum output and gradient discrepancies of \(9.48\times10^{-7}\) and \(7.72\times10^{-6}\) or less in `traces4.json`. The saved state is in `controls/finite_state.npz`. The replay check differentiates the complete loss again on each of the three devices. The finite-state test concerns that earlier state, with the corrected forward and reverse operations.
74. With five A relaxation steps and coordinate gain 1.5, `diag17.json` gave a metric derivative discrepancy \(1.00483\times10^{-5}\) at order 256. The strict limit excluded this setting. With four steps, gain 1.35 and pair strength 0.35, `diag18.json` passed all 168 comparisons with a maximum below \(4.622\times10^{-6}\). A separate repeat on the exceptional D case in `traces5.json` reproduced all six directional comparisons exactly.


75. The 18 candidate geometries in `modes1.json` used the same saved fold states and the same base intensities. On the short R1 training folds, a wobble weight 0.50, initiation factor 0.005 and stack factor 2.8 raised agreement from 0.4869 to 0.5133. The grouped hit count increased from 39 to 60. Surviving imposed hits increased from 30 to 45. The two weld hits increased to four. Proper RMSD increased from 17.013 to 17.073 Å. The fraction of reflections increased from 0.127 to 0.143. The same change was unfavorable on the longer R1 folds. It also gave a high reflection fraction on Scratch validation.
76. The mode with pair weights 2.0, 4.4 and 0, minimum stem length two and the extended junction rule gave one true weld in the medium Scratch folds and one in Scratch validation. The validation score fell from 22 total hits to five. The reflection fraction rose from 0.138 to 0.517. The same geometry had no surviving imposed hit on validation. A weld hit alone did not justify this substitution.


77. The 300 s D trial `d300c.json` used 12 fitted spectral terms, attention gain 1/8, a peak rate of 0.0002, a decay transition at 18 s, and a tail multiplier of 0.015. All 35,218 updates were finite. The mean step took 8.519 ms. The 45 s validation checkpoint gave distance error 0.2307371. The 300 s checkpoint gave 0.2307509.
78. An extra streaming comparison (`ritile1metal.json`) measured the four-sheet calculation at 4,097 and 4,160 sites with seeds 42 for the word and 1 for the weights. All 14 returned arrays, including the loss, were bit-identical at widths 64, 2,048 and 4,096. The largest relative gradient error on Metal was below \(4.184\times10^{-7}\). The subsequent MLX CPU reference process reached a sampled high-water sum of 10,530,108,458 bytes. The two components were 5,197,804,586 bytes of active and cached arrays and 5,332,303,872 bytes of resident memory. The guard terminated the process with status three. This exploratory measurement exceeded the combined limit by 30,108,458 bytes. No result or score from that stopped process was accepted.
79. The change to a proper alignment in the large-order ribbon training loss was tested in `diag19.json`. All 168 comparisons passed. In `seamconf1.json`, two of three additional true candidate seams on the Scratch training set were compatible with all the reference pairs and welds. On Scratch validation, neither of the two additional true seams satisfied this condition. The smaller of the two conflicts required removing eleven original rungs.


80. The monitor recorded four combined resident and device samples above 10,500,000,000 bytes before it stopped the corresponding development processes. In tag order the readings were 10,714,600,512 (`packed01`), 10,530,108,458 (`ritile1`), 10,506,548,473 (`trace01`) and 10,545,982,539 (`v2mlx0`). The first excess was 214,600,512 bytes. `protocol/limits.json` records each diagnostic and its file digest. None contributes a timed result. The sample period is 5 ms. A hard bound between observations does not follow from these samples.
81. The direct full-width reverse trace on MLX CPU retained about 3.40 GB at 2,048 ribbon sites. Separate traces for the trunk and geometry reduced this to about 1.01 GB (`mr1mlx2048.json`). With the same inputs `ritualmlx.json` compared the direct result against the separate traces and the three row widths. No bit changed. The maximum relative derivative error was below \(2.685\times10^{-7}\). At orders 4,097 and 4,160 the MLX CPU reference used those separate full-width traces. `ritile2mlx.json` and `ritile2cpu.json` gave maxima below \(4.59\times10^{-7}\) and \(4.43\times10^{-7}\), respectively. Both comparisons gave zero bit changes. Qualification includes the partial leaf of order 4,097 on all backends.
82. The 180 s A trial in `acurve2.json` completed 12,794 updates at 14.07 ms per step. The fitted length response and four strain updates used the controls in `Config`. The maximum validation merit at 6,030 updates gave 4.13278 RMSD and 0.49932 agreement. At 12,794 updates the measures were 4.13483 and 0.49936. The separate sensitivity grid did not select the validation state. All 63 fitted coefficients for A, D and R2 reproduced from training observations and retained states.
83. In `gauref.json` the 209 distinct R1 windows gave 16.4957 Å, 0.5091 agreement, 0.4126 reflections and 54 hits against a matched expectation of 20.45. For the 39 windows with fewer than three stems, the corresponding values were 14.6564 Å, 0.5187, 0.1786 and 12 against 3.75. Seven hits involved an imposed patch and two involved a weld. Counts of stems depend on the pairing rule. A paired test therefore kept the reference window membership fixed. The same 39 windows in `gaul2.json`, `gaul3.json`, `gauh2.json` and `gaul4.json` gave RMSD above 15.36 Å and at least 0.3214 reflections in each case. The low initiation model improved the complete short group, but the paired window test did not support a change for all short inputs. The parent of each window stayed outside its training fold. Window statistics can depend on the crop and do not estimate results on independent short molecules.


84. The sparse destination sum now uses the three possible source rows of each plaque. Integer sums at \(c-1,c,c+1\) replace a sorted reduction over all column indices. Tests with repeated column destinations, empty patches and clipped endpoints used orders 1, 4, 19, 600 and 4,097. The sums and their incidence adjoints agreed exactly with the sorted reference on each of the three backends. The guard now stops a process when a sample exceeds 9,500,000,000 bytes. This leaves 1,000,000,000 bytes below the requested combined ceiling.
85. In `completion1.json` the proposed scaffold used stack multiplier 5. Each added seam required four supported rungs, at least two at each of its ends. The candidate could only add free pairs. No old pair or opposing seam could be lost. A minimum marginal probability of 0.20 gave 41 short R1 hits, three from welds, and 64 medium Scratch hits, one from a weld. Scratch validation went from 22 hits to 12. Requiring a mean probability of 0.60 and a minimum of 0.30 in the medium regime gave 58 medium Scratch hits and restored all 22 validation hits (`completion2.json`). The respective R1 medium counts were 70 and 35. This trial reused the intensity estimates and screw fits of the primary ensemble.
86. Re-estimation of the screw and intensity on the completed discrete folds in `gaucomp1.json` gave 72 hits in medium Scratch training folds but only one surviving imposed hit on validation. The same calculation with primary-ensemble control fitting in `gaucomp2.json` gave 44 surviving imposed hits in the medium Scratch folds and six on validation. It used the same fold states. Short R1 gave 41 total hits, 31 imposed and three from welds. On the 39 few-stem R1 windows the result remained 14.6564 Å, 0.5187 agreement and 0.1786 reflections. The family of 170 windows with three or more stems remained difficult at 16.8473 Å and 0.4573 reflections.
87. The comparison in `diag20.json` included the endpoint sums, the seam completion and the primary-ensemble controls. The 168 initialized and fitted comparisons passed with maximum error \(4.622\times10^{-6}\) rounded up. The eight additional scalar controls for completing the short and medium terminations brought the registered count to 758,047. The completion tests check the preservation of every selected rung, marginal probability, opposite seam and genus, the addition of a new pair, and the disabled path at large orders.


88. In `cv1200e.json`, five new training folds and one training-only validation fit per sequence task used 1,200 updates each. The 28 short R1 training groups gave 44 hits (4.6312 expected), 33 surviving imposed hits, three welds, 17.0844 Å RMSD, agreement 0.48494 and reflection fraction 0.1111. The 27-dimensional extension retained nine imposed hits. Zero relief gave 46 total hits and 17.006 Å. The two-position linker improved RMSD relative to a unit gap. Disabling welds raised RMSD to 17.826 Å. The longer R1 validation groups gave 40 hits (15.2750 expected) with three welds but zero imposed hits at the final radius.
89. In that run the medium Scratch folds gave 62 hits (19.6420 expected), of which 43 were on imposed contacts and one on a weld. The Scratch validation groups gave 22 hits (3.6901 expected), of which six were imposed. Agreement was 0.48240 and the reflection fraction was 0.13793. Four hits on short Scratch words included one weld but no imposed hit. The adverse short Scratch reflection fraction of 0.50 did not recur on the medium or validation groups. In the high binding control the medium folds gave 64 hits, with validation reflection fraction 0.10345. This control also reduced the short Scratch hit count to three.
90. In `interior1.json`, 24 independent synthetic words had nested and disjoint interior ladders. The orders were 513, 1,025, 4,097, 10,000, 16,384, 30,000, 32,768 and 32,867. The seeds were 2, 11 and 101. Every one of the 1,761 planted rungs was present. The longest exact separation was 32,768. The maximum genus was zero. The two implementations gave equal partition logs and equal counts. Five arrays per word had zero byte differences. Each optimized run used a warmup and three timings. The slowest median was 19.545708 ms. The result is a finite test of long-span support and tie ordering.


91. The contact support check in `catalog1.json` enumerated local completions with two consecutive pairs at each of two ends, minimum rung marginal 0.015 and a one- or two-position join. Each trial preserved existing welds. Loss of primary rung mass was limited to 1.5. Deletion of isolated single rungs was included in this loss. The short complete R1 words admitted 40 additional opposing pairs without deletion, of which four were true. In 209 R1 windows none of 75 such candidates was true. All five additional true window choices in the wider search required loss of at least three original rungs. On Scratch validation the one compatible true extension ranked sixteenth in its word and its smallest marginal was 0.023. This comparison did not support relaxing the posterior guard. A true coaxial continuation cannot be assumed for every input.


92. The paired test `flanks2.json` used the states in `cv1200e.json`. At relief 0.96 the few-stem windows gave 14.999 Å RMSD, agreement 0.5183 and 0.2143 reflections. At relief 0.20 with unchanged binding the values were 14.862 Å, 0.5200 and 0.1786. The complete short R1 groups gave 45 hits with 34 surviving imposed hits. At relief 0.50 the medium Scratch groups gave 66 hits and 46 surviving imposed hits. Scratch validation gave 23 hits, six surviving imposed hits and 0.1034 reflections. The control changed the local release factor only on enabled sheets. Holding weights fixed does not measure a change after refitting.
93. The body translation calculation in `motion1.json` used 30 vector fields, groupwise proper fits to both scaffold signs and a ridge penalty on the change of adjacent translations. The response from the full basis at gain 0.80 gave 14 few-stem hits with 1,320 calls. Their matched expectation was about 6.4. The F1 score increased from 0.014 to 0.019. Short R1 on the complete groups had a lower F1 of 0.037 against 0.063. Excluding the first three columns and reducing the gain to 0.35 gave 49 complete short hits, with 37 imposed. Restriction to four local chord scales at gain 0.35 gave 76 medium Scratch hits, 53 surviving imposed hits, 19.22 Å RMSD and F1 about 0.032. A separate control solves each recorded normal system from its three stored sufficient statistics.


94. In `win1200a.json` every third R1 update used an interval of length 42, 48 or 54 if available. Each interval was unique within the training pool. Its score was the count of internally matched sites minus twice the number of external mates. The held windows were scored independently. No derived training digest matched a scored word in that fold. On the 39 few-stem windows there were 15 hits against 4.66 expected, including ten imposed hits, with RMSD 14.422 Å, agreement 0.5260 and 0.1964 reflections. Many-stem windows still gave 16.695 Å and 0.413 reflections. On complete short R1 there were 46 hits and 30 surviving imposed hits. On medium R1 the corresponding values were 60 and 16.
95. In `winboot1.json`, 5,000 paired resamples of the 19 parents of the few-stem windows gave an RMSD change of −0.5775 Å with a 95% percentile interval from −1.0830 to −0.0611 Å. Changes in agreement and F1 were 0.0078 and 0.0131. The corresponding intervals were [0.0029, 0.0134] and [0.0041, 0.0243]. The 46 complete medium parents lost 13 surviving imposed hits with interval [−22, −4]. The resampling unit was the parent. All its selected windows had one multiplicity. These are exploratory intervals conditional on the fitted states, cohort and selection criterion.


96. In `joint1.json` the short R1 training folds gave 47 hits and 35 hits from imposed contacts with relief 0.20 and response gain 0.35 after excluding the first three columns. The base values were 44 and 33. RMSD was 17.08 Å for both cases to two decimals. The 39 few-stem windows changed from 7 to 12 hits and from 15.00 to 14.89 Å. The 170 other windows changed from 45 to 53 hits and from 16.70 to 16.68 Å. On medium Scratch chains a response from the 24 chord columns with gain 0.80 and relief 0.50 gave 76 hits and 50 imposed hits. The base values were 62 and 43. The same coefficient choice gave 24 hits and six imposed hits in Scratch validation.
97. `joint2.json` retained the states from `win1200a.json`. The 24 chord columns with gain 0.80 and relief 0.50 gave 20 hits on few-stem windows and 57 on the other windows. In those two sets, 13 and 37 hits remained on imposed contacts. The reflection fractions were 0.214 and 0.426. The full short chains gave 40 hits and a reflection fraction of 0.079. This dependence on the length and type of support limits the use of cut intervals as substitutes for complete chains. All ensembles remained disjoint by parent.


98. `win1200b.json` substituted one interval at every sixth step if a unique interval existed. Each training fold completed 1,200 updates. The few-stem windows gave 14.626 Å, agreement 0.5253, reflections 0.125 and 16 hits, nine from imposed contacts. The complete short chains gave 17.271 Å, agreement 0.4878 and reflections 0.286. Relative to full-word training, `winboot2.json` gave a gain of nine few-stem hits with a 95% parent interval of four to 15. The corresponding change in the medium group was −11 with an interval of −22 to zero. The change in medium imposed hits was −8.
99. `gauwin1.json` and `gauwin2.json` give both proper fits and the two reflection votes per validation or training-fold input. For training with every sixth step eligible for an interval, the complete short group changed from 0.286 to 0.127 reflections when the far weight decreased from 0.25 to 0.01. For every third step, the same change increased reflections from 0.111 to 0.222. The near rule kept its coefficient on the raw scaffold at eight on inputs with fewer than three stems. These observations show sensitivity to the training sequence.
100. The first independent integer check of the product ratio used the damped pivot solve. It gave a minimum lower ratio of 8.774 for exact products of stored factors and 9.038 for computed FP32 products at seeds 13, 29 and 79. Seven small tests include direct arbitrary precision products for signed inputs, an overflow rejection, native matrix multiplication and both norm bounds. The small test compares squared errors before taking any square root.
101. `pivots1.json` used native pivot selection before drawing the two random skew operators. The two-level advantage was small. For zero leakage and noise 0.002, the minimum gain at equal storage was 1.0305. A cross with a large spread in its singular values retained a large ridge bias even at full numerical rank. A polynomial in the damped inverse residual gave regular and continuous corrections while preserving the original damped solve on deficient blocks. Degrees 8, 16, 32 and 64 were compared on the two scales in `refine1d8.json` through `refine1d64.json`. At degree 16 the minimum gain at equal storage reached 3.0719.
102. Uniform correction of all orders had adverse effects. In `diag21.json` the largest parity error was below \(8.615\times10^{-6}\). A separate repeat on the earlier D failure state gave \(2.0564\times10^{-5}\) for the largest gradient discrepancy. The local count of the first graph projection also decreased to 1,952 at order 32,768. The correction was restricted to the large-order path above 512. The stored training-response controls use the damped solve of the original calibration. The earlier finite state recovered the same six discrepancies as in `traces4.json`. An extra test of the transition on an eight-column diagonal block detected absolute error above \(6\times10^{-6}\). One residual correction of the damped normal equations reduced this error. The seven derivative and endpoint tests passed on each backend.
103. In `refine2d16l0.json`, `refine2d16l4.json`, `refine2d16l8.json` and `refine2d32l0.json` the leaf correction varied independently of the global correction. With the leaf correction off, the weakest gain at equal storage was 2.25 for global degree 16. A separate control at leaf degree four and gate 0.0625 restored the scheduled local count of 2,007, but the same count at initializations one and two was 1,214 and 2,031. All three full-product counts exceeded 7,800.
104. A trace-normalized polynomial raised the weak directions of each factor without adding columns. Re-apply the orthogonal projection after this operation. With five matrix squarings and gain four, the local counts were 2,048, 2,044 and 2,048. `diag23.json` gave a maximum discrepancy below \(4.622\times10^{-6}\) on the four sparse probes at order 600. With identical storage at the five feature-selected seeds, the minimum computed ratio was 2.8107 and the integer lower ratio for the represented product was 2.784. See `refine3.json`. With an additional 64 seeds in `extra1.json`, 57 gains were at least 2.5 at equal storage. The seven failures preclude a general lower bound.


105. With global degree 32, leaf degree eight, a gate of 0.25, six squarings and gain five, `extra2.json` gave 62 gains of at least 2.5 in 64 cases. The median gain was 6.103 at equal storage. The new state failed the initial sparse ribbon comparison in `diag24.json`, with a derivative discrepancy of \(2.986\times10^{-5}\) rounded up. Across 15 choices in `condition10.json`, degree 16 passed both states on the two sparse ribbon probes. Degree 32 failed on the second initial word for each choice of detail controls.
106. At seed 1,018 the active least-squares fit gave global amplitudes 1.0493 and 1.0388. Its product error was 0.0896. Holding both amplitudes at one without another correction gave 0.0170, but lost orthogonality. Projecting the restriction of the global field back through the leaf factor supplies a second direction. A scalar quadratic then gives orthogonality and exact interpolation at unit global amplitude when feasible. With this adjustment the same case gave 0.0202. See `extra3.json` and `refine5.json`. The 64 additional pairs gave 63 gains above 2.5. All 48 directions on the four sparse probes in `diag25.json` passed.
107. `condition11.json` tested 14 residual bounds and powers in the global pivot map on the second initial word. A degree of 32 with a squared norm threshold of 1/64 passed this one probe. The corresponding experiment in `extra4.json` gave 64 gains above 2.5. All 128 subsequent pairs in `spread128.json` also met that level. However, the full comparison in `diag26.json` gave eight derivative discrepancies above \(10^{-5}\) on two fitted sparse examples. The largest was \(1.8521\times10^{-5}\) rounded up.
108. `condition12.json` evaluated the fixed fitted state on all four sparse examples. A squared residual bound of 1/256 with degree 32 retained the global correction only below residual norm 1/16. This choice passed all 24 directed comparisons. The normal equation correction and squaring of the final two residuals reduced the influence of cancellation in the small diagonal tests. The 32 tests in `test_v2_polynomial.py`, `test_v2_constrained.py` and `test_v2_integer_product.py` passed on each backend. These include transition derivatives, a null direction, a deficient pivot, a redundant direction, a constrained adjoint and independent singular value responses.


109. At the selected settings, `diag27.json` gave 168 passing directions with largest error \(4.622\times10^{-6}\) rounded up. The full integer product replay matched all 24 cases. At the three original seeds the lower ratios were at least 9.857 for the factors and 10.189 for the computed outputs. At the five equal-storage seeds the corresponding bounds were 9.425 and 9.616. The full-product interior count exceeded 7,900 in every graph test. The minimum local counts at initializations zero, one and two were 2,047, 2,035 and 2,048 on each processor.
110. `extra5.json` and `spread128b.json` re-evaluated both development sets. All 64 and 128 equal-storage comparisons exceeded 2.5. The minimum ratios were 6.0744 and 5.8784. The second sample was first inspected for `spread128.json`. Its repeat is a sensitivity test. In `refine7.json` the weakest of five equal-storage ratios at interface amplitude 0.1 was above 2.61. At amplitude 0.5 the weakest ratio was about 1.14. At unit amplitude a case dropped below one. At noise 0.02 and zero leakage the weakest gain was below 1.96.
111. A direct, unpartitioned differentiation trace at 12,288 graph sites reached a combined sample of 9,707,884,892 bytes in `longtiles1`. The 9.5 GB early stop took effect. In `longtiles2.json` at 8,193 sites the staged terminal derivative at full width had no changed entry. The three tiled variants had zero changed output bits. The maximum relative derivative discrepancy was below \(5.264\times10^{-7}\). `longtiles3.json` extended the comparison with a full-width staged reference through 16,384 sites.
112. In `longtiles4.json` at 32,768 sites, plain sequential accumulation at width 64 gave relative discrepancies of \(1.1451\times10^{-6}\) on `c2` and \(1.016\times10^{-6}\) on `attend0`. Compensated summation gave a worst discrepancy below \(4.938\times10^{-7}\) at this width in `longtiles5.json`. The worst across all three widths and 65,536 sites was below \(5.48\times10^{-7}\) in `longtiles6.json`.
113. At 131,072 sites, a width of 64 exhausted the Metal limit of 499,000 resources in the endpoint pullback. Asynchronous evaluation inside a graph transformation was invalid. Synchronous evaluation after every tile increased time and memory. Evaluation after a group of tiles reached the same resource limit at smaller order. The endpoint tape now schedules one operation at a time outside graph transformations. On 8,193 graph sites in `longtiles11.json` its full-width derivative differed from the direct trace by at most \(2.273\times10^{-7}\). The largest discrepancy through 65,536 sites was below \(5.84\times10^{-7}\) in `longtiles12.json`.
114. At 131,072 sites and reference width 32,768, `longtiles13.json` gave zero changed bits and a worst relative discrepancy below \(2.829\times10^{-7}\). The combined sample maximum was 5.9881 GB. `width1.json` compared thirteen forward fields of the 30,000- and 32,768-site words against full-width execution. It also compared all seven fields on the 262,144-site graph against width 16,384. No bit changed at widths 64, 2,048 and 4,096. The maximum combined reading was 6.7293 GB.

115. The staged reference at full width reached 98,304 graph sites in `longtiles14.json` and 131,072 sites in `longtiles15.json`. At 131,072, the largest relative parameter derivative error was \(3.040\times10^{-7}\) rounded up. There were no changed output or loss bits. The largest observed sum of resident, active and cached bytes was 8,071,885,574, with peak active memory of 6,885,356,294 bytes. These high-water marks include the reference. They do not measure an isolated optimization step.

116. The third paired shift study, `joint3.json`, used the one-in-six interval schedule. At relief 0.50 and chord gain 0.80 the few-stem windows gave 14.74 Å RMSD, agreement 0.529 and reflection fraction 0.161. There were 19 hits against 5.2 in expectation. Fifteen survived on imposed contacts. The complete short group gave 17.29 Å, agreement 0.489 and reflections 0.254. The same geometry with the one-in-three schedule in `joint2.json` gave 17.06 Å, agreement 0.487 and reflections 0.079 on that group. The two schedules did not give a common ordering of the orientation errors.

117. In `win1200c.json` every third training step used a unique interval, when available. Lexicographic minimization of external mates and center offset preceded the internal rung count. The short complete words gave 17.013 Å, agreement 0.4875, 0.127 reflections, 46 hits and 32 imposed hits. On the few-stem windows, 17 hits included 12 imposed hits. RMSD was 14.652 Å and the reflection fraction was 0.232. On the remaining windows the reflection fraction was 0.464. The next comparison kept the internally paired criterion from `win1200a.json`.
118. The normalized determinant of the cross covariance with a training target provides a smooth orientation label for the two initial fields. The determinant is proportional to a sum of products of signed tetrahedral volumes. Ten controls in `tests/test_v2_polarity.py` checked this identity, both orientation signs and the vote derivative. Nine other tests in `tests/test_v2_targets.py` extended target replacement to six training intervals and three 4,097-site inputs. All 19 passed on each backend.

119. At weight 0.015, `sign1200a.json` gave 14.930 Å and 0.179 reflections in the few-stem windows. The complete short group gave 17.247 Å, agreement 0.4829 and 0.175 reflections. Both the complete medium group and the separate validation group lost orientation accuracy relative to `win1200a.json`. The paired coordinates in `margins1.json` permit a diagnostic that uses the target sign of the initial fields. This diagnostic gives reflections 0.071 on few-stem windows, 0.160 on other windows, 0.079 on short words and 0.047 on medium words. It cannot be used for prediction. The sign of the starting field is informative. Supervision through the scalar margin did not transfer to all groups. The extra weight was set to zero.
120. The next controlled comparison fixed relief at 0.50. It retained only the 24 chord columns of the body displacement design. The short gain was 0.35 to limit the cost in RMSD against the gain in survival. The medium gain was 0.80. In `joint1.json` the latter choice gave 76 hits on complete medium Scratch words, of which 50 were on imposed contacts. The validation words gave 24 hits, including six on imposed contacts. The selected geometric controls require 3,682 stored scalars for both tasks together. Independent recomputation reproduced the serialized table. The complete numerical count was 758,128.

121. The preliminary 160-update comparison in `diag28.json` passed all 168 directed checks. The largest relative discrepancy was \(4.622\times10^{-6}\) rounded up. The full correction replay reproduced six axis terms, 29 distance response terms, 16 bond response terms and 12 spectral terms. For the difficult D state, the maximum discrepancy over six directions was \(7.718\times10^{-6}\) rounded up. This calculation used the archived training states, independently of the timed fits.
122. With the new flanking coefficient, `ritile3metal.json`, `ritile3mlx.json` and `ritile3cpu.json` compared two four-sheet orders at all three tile widths. There were no changed bits. The largest relative errors over parameter tensors were at most \(4.429\times10^{-7}\), \(4.381\times10^{-7}\) and \(4.184\times10^{-7}\), respectively. The MLX CPU reference separated the trunk and geometric derivatives at full width. The peak combined samples were 4.672, 4.394 and 2.187 GB rounded up.

123. The 63 graph orders 4,097 through 4,159 cover each nonempty partial leaf once. At the widths 64, 2,048 and 4,096 the 567 comparisons across all three backends gave zero changed bits in output and loss. The worst relative tensor errors were \(5.823\times10^{-7}\) at 4,155 sites on Metal, \(4.974\times10^{-7}\) at 4,156 sites on MLX CPU and \(5.252\times10^{-7}\) at 4,141 sites on PyTorch CPU, all rounded up. The Metal and PyTorch CPU maxima used width 64. The MLX CPU maximum used width 2,048. The records are `tails4metal.json`, `tails4mlx.json` and `tails4cpu.json`.

124. The additional word study `boundaries1.json` used 24 random backgrounds at each of orders 30,000 and 32,768. Model initialization cycled over the three seeds. All 1,584 planted rungs occurred in the primary matchings. All 192 sheet endpoints were within 8 Å. The largest selected distance was 5.900116 Å rounded up. At the two orders the maximum selected clash fractions were 11/30,000 and 22/32,768. The independent single-thread tree count bracketed each count using radii 3.59999 and 3.60001 Å. The median forward times were 1,084.062 and 1,162.840 ms. The two maximum active peaks were 0.958 and 0.904 GB rounded up. Input generation, the independent search and statistical analysis followed separate clocks. The registered timing experiment retained its original word seed of 42.

125. On three stored A states, the additional stiffness regressions in `gresponse1.json` reduced the validation mean RMSD from 4.12906 to 4.03765 in the lowest RMSD case. Agreement fell from 0.49726 to 0.43608. In `gproject1.json`, restoring local lengths gave 4.12351 and 0.49788 after twelve extra steps in one case. The largest joint merit gave 4.16415 and 0.50143. These exploratory corrections were excluded from the model. The selected controls remained unchanged.
126. Training-only exploration ended before the official three-backend qualification. The frozen procedure uses the measured controls of items 120 and 121. The five-fold interval studies used seed zero. The timed schedule uses three separate seeds.

## Final enrollment and observations

The development inventory has 229 records. The pre-run inventory was `3b417a0d233b3e731fe6d37b7fa102584d2902758d9c634432b3cf28fb0ad310`. It includes the mathematical specification, code, tests, native libraries, development records, qualification results and protocol.

The implementation contains 758,128 trainable parameters and registered numeric controls in total. The qualification used 1,428 successful tests and 168 directional comparisons. The largest output and gradient errors were 4.6211e-06 and 2.9857e-06.

The mean A RMSD was 4.21244 with rank 1 of 12. The mean A agreement was 0.49156. The D relative distance error was 0.23037.

R1 had 0 grouped hits from 634 calls. The conditional expectation was 1.46. 0 hits belonged to imposed dipoles. 0 hits belonged to coaxial welds.

R1-Scratch had 67 grouped hits from 13,667 calls. The conditional expectation was 33.43. 4 hits belonged to imposed dipoles. 18 hits belonged to coaxial welds.

The proper R1 RMSD was 15.075 Å. Agreement was 0.56546. The reflection fractions were 27.45% for R1 and 31.88% for R1-Scratch. The R2 proper RMSD and bond MAE were 1.15403 Å and 0.01178 Å.

At order 32,768 the graph took 11.00 ms to prepare, 134.17 ms to evaluate and 544.31 ms per optimizer update. Peak active memory during the update was 1.286 GB. The 131,072-site update used 4.162 GB. The 262,144-site evaluation used 3.874 GB.

The four-sheet pipeline took 1,151.78 ms at order 32,768. The selected boundary distance was 5.900 Å. The number of nonbonded clashes per site was 0.0002136.

| Check set | Pass | Fail |
|:---|---:|---:|
| Qualification | 31 | 0 |
| Primary | 40 | 8 |
| Design | 8 | 0 |
| Diagnostics | 4 | 0 |
| Integrity | 8 | 2 |

## Scope of the result

The following required checks failed. The complete specification is therefore unproved.

| Quantity | Observed | Required |
|:---|---:|---:|
| R1 grouped hits | 0 | > 0 |
| R1 grouped hits over expectation | 0 | > 1.456743754 |
| R1 entry hits | 0 | > 0 |
| R1 entry hits over expectation | 0 | > 5.200352001 |
| R1 grouped hits on imposed dipoles | 0 | > 0 |
| R1 grouped hits on coaxial welds | 0 | > 0 |
| R1 reflection fraction | 0.2745098039 | ≤ 0.2 |
| R1-Scratch reflection fraction | 0.3188405797 | < 0.3 |
| Largest interrupted development sample in bytes | 10,714,600,512 | ≤ 10,500,000,000 |
| Distinct rejection labels in the frozen verifier | 187 | = 188 |

The 10.5 GB limit covers development as well as the timed schedule. Four development processes exceeded that limit and stopped. The highest sample was 10,714,600,512 bytes. The two memory checks use separate records.

The pre-run boundary protected target coordinates. A manual inspection of the Scratch assignment file exposed several held-out identifiers and symbol strings before enrollment. Those strings had no role in the fit or in selection of numerical controls. The metadata check used no coordinates. This rules out a claim of complete input blindness.

A finite bit comparison is evidence for its listed states and shapes. It does not bound all possible floating-point inputs. The planted matrix and corridor examples test specified families. An arbitrary unobserved matrix, a dense set of contacts or a spatial cell with unbounded occupancy requires a different bound.

The grouped intervals depend on the observed distinct sequences. A true contact recovered in several conformations can change several entry counts. Such counts must not be interpreted as independent evidence.

## Integrity and replay

The source inventory includes 623 entries. The SHA-256 digest of `results/theta_v2_code_lock/sha256_before_runs.txt` is `3b417a0d233b3e731fe6d37b7fa102584d2902758d9c634432b3cf28fb0ad310`. The protected inventory contained 2,665 historical entries, 316 first-edition source entries and 400 first-edition release entries. The final comparison required equality with the initial digest inventory.

The verifier rejected 188 controlled corruptions. The restore check covered 34 execution records and 3,883 predictions. The recorded byte difference was 0. Network events were 0. The external charge was USD 0.00.

| Historical directory | Release SHA-256 |
|:---|---:|
| sigma-net | `b3b8a0c799bd621e1c27b272b13e3032e47c2b8269f1696a90ff9f9a775c2bda` |
| theta-net | `fd61ee577f4a5b0db64d5cf5a8ae49e9d955f211f975dbfca4e5f4387c637fff` |
| xi-net | `40c3383529c4e8bc151735f132204ad8fa131842c8a4bd5df93cf59311b246da` |

The numerical source is `results/theta_v2_measurements.json`. The independent verification record is `results/verification.json`. The release inventory is `RELEASE.sha256`. Run the following command in the release directory.

```sh
./verify_release.py --replay
```

## Development index

The following records are in `results/development/`. Each record contains its source digest, run time stamp, host, partition and measured data. An exploratory trial is evidence for that state only. The final test estimates use only the enrolled implementation.

| Record | SHA-256 |
|:---|---:|
| `a180calm.json` | `c0b7d0c257e61a84c83fdc7bf42d86f4bab8a4d8a10235bb127609a69e7ed225` |
| `a180calm2.json` | `8b76de3b69d5b85e6eba937ed0a215aab7e8d31d00fb759b285233bfe318eba5` |
| `a210c1.json` | `1bd9933c2d95e46b3bbbf00e8685a40a68e93ac73adf5407d6bead79991693e0` |
| `a96d0.json` | `fd39c237151c2ef382e2d386f4f8cafe1e639c7edc61392bca3ae1710bae783f` |
| `a96d4.json` | `7a959007a084fa3c32a638a67fde0b750fbf292250acf7a317effd98498e4bd5` |
| `a96seed1.json` | `330f42488f8b6ffc3c0f9edddd8710e426662d3b9294608be786c257bcb36157` |
| `a96soft.json` | `e07afef383bc3450aa9ca5bb50c60f628142f639c3326871575f6987e59c173e` |
| `a96soft1.json` | `ab25a3927b608f171b589b66f4bf640914021c3d2131e5aa64f37291d7d31a10` |
| `a96span1.json` | `e30e74e447137b44b1d43a8170e9d66a294d4cfe237c1b45f74511b091951dc1` |
| `acurve1.json` | `6419e1082310ddabfa14707be5e9d081964dcaf0c3041ad44f77b9f3f89db41a` |
| `acurve2.json` | `6cd4d34e3f3ea7fd2e1e6fd890f005216305409e3303983f339f5a0c55d1809f` |
| `angle1.json` | `425be9a504d6982e8b9b96e4c56c431845039a269488ae5efdba064a5670ebab` |
| `arc1.json` | `4e4b1ef38bacced85ee22efc16d439cd9f0769963ddebf0c471fadf9a8f033c4` |
| `arc2.json` | `e2e2dc64e2953c3b267e81679d6deab9c25e22af0f2ac8f9af0d9116d0629680` |
| `astead1.json` | `47893617f2131bc23c498aef6af5cde6b2fe35d383f578cdea246b4ce1c0c4bf` |
| `axes1.json` | `87325a52f69dd69df4b17c7ddf10791b02632518e2bd73bcccedf1d9ec48e068` |
| `axisfit1.json` | `4cc30d6536a3e9f381c754a2f9f1e379003d6783cf223e0b8a13500283c94d4e` |
| `axisfit2.json` | `87ba91eb0f4998d233b3469ea0751c403ce27d97ea4a137d1df5e5c4d1a5c9af` |
| `balance1.json` | `b8002f687fbdbae4bdfd237da3621a069cb332d18cfb3c4c852769b506ac8471` |
| `basis1.json` | `a9adfc5f56e3bc332a008c71bc7875a91dda975cdaed92999c62624cc4f06b73` |
| `bondang1.json` | `547a14534e81322169771d6872163102c7caa5ba75bbc6269750be96f5632128` |
| `bondiso1.json` | `63257201f5b6737b2ff6fbe1a3cf58dd9bf3118627c2c28b7b363484a5445e64` |
| `bonds1.json` | `954a0679f6f98e7207e9fc2d82841caa0a19e24fdb4792f96dffcbbd42f7e66f` |
| `bound1.json` | `daff5b483fda2e2e3660a680ec2a0d26c1da7f6bfea4f1d24964639cbca72492` |
| `boundaries1.json` | `ab8e8ab423d59f9afcc0da5af6d514f7b88fe2509f7283b361d43fba83eff9cd` |
| `catalog1.json` | `28dcbc101c51632e91f202089cd1faa15055350210a451e36411b1b4d6e5acf4` |
| `completion1.json` | `7e6bcd4b84ec5507f66f6e2805e6c033492f871845d78d17c6d13d0a4b565a71` |
| `completion2.json` | `5b957c54ee635fccd9a753e53f253caee210be06ee8d920765141c7a59dfb822` |
| `concentration1.json` | `995199fc05a33cac6491809c1609026f4df32f312031d6b6574d85a246665a23` |
| `condition1.json` | `95a09a59a7ed90cb6a315ede425fec70e39b280b765125239c22b389f485112e` |
| `condition10.json` | `12703d5575879e52f5b6f95ae4ca0d009171969a2d68c130d096702949a71c0a` |
| `condition11.json` | `41945e105388a8a91b9346bea2e598512146f9943a9f1ebd75b93f8436c3336f` |
| `condition12.json` | `bc01bff20a542e9dfb9732be1cc9d39f71cfd475c10f94e0fdc150514e78a53e` |
| `condition2.json` | `519f16a1a6bcb753af4755f41a5390a502939d67c8560f7a69c076420bbd3496` |
| `condition3.json` | `47a7917ff6caee788515a345b9b9007fd3b9d1564036aa5c3d1102842673c8fd` |
| `condition4.json` | `51d414df1ee0b7db00786fae8a2baf2115cfc4dc2defb15a171785db733249ec` |
| `condition5.json` | `ab5f1786728f01305b70b6f87fbcf3d19cd05dd1559f997f05cee185d92fa847` |
| `condition6.json` | `a1422bf390a2595e61ba7cf4f039d46e49832757fcc49fcd708f0fa4c01a8e88` |
| `condition7.json` | `034fce03dd9b9ba2a2881426f8d54273bf320ea219ac30a0ea4f5cd8d2e66c52` |
| `condition8.json` | `ad7141c328bdec4ff023b5f914cc1e12c41d3493ea32bbf35dd1c7902a858f2e` |
| `contacts1.json` | `adfdf83ac2bbce746b930ee2e1957a3588302e73e9081ee2b08371495ac39558` |
| `contour01.json` | `a9ae21176841f5ac07498f8f96007cf92a7f6fd0f6d4e2a3e3b847319b3c4e90` |
| `coupled1.json` | `bdfd702c596c40f0a2c457f22a31d3eb0dafcb1cdf6a77ae03dc6be506753309` |
| `covbond1.json` | `35df522e41b9625757306fa8a69b94628544545c9cc2dd7dc6920b6cc7520fc7` |
| `covbond2.json` | `71d2c7758c9d209514de30f6a7589869b9c6570615b00a2537bfeedd7dfcdcbc` |
| `covbond3.json` | `3ec4429080393104bc7e0b803a7b3b6c65c80fa6e2746b926b4b86ff37033d3b` |
| `covcheck.json` | `1bb24cc59558d0beb00ca8e5406b97ade5a5591af747fe26f29dce878abc6a23` |
| `cv1200b.json` | `c0915bcb7492ca9b1d69ef39d47ba3044823933745c83b58211e0192c9f75f99` |
| `cv1200c.json` | `4f2641fea8969861d78ee963c17c241c013601a0580b21dcd42d918be81671b8` |
| `cv1200d.json` | `dc9840a4e7a926caaa3347c65c3d04f1a9af9c45abf8e7775bb0b91811680170` |
| `cv1200e.json` | `9dbbf5162f639315c65ac7cf2d708955326bcda23526c0fd94aaf24f17c9f6e3` |
| `cv900a.json` | `cd7f08c83a9bfb0d512d86572e16a1e740e8a340735cd4dae5eaf1413d042f26` |
| `cvfit1.json` | `28feda9629d4bfc4853c052dc4000b9c49befac6407d6a7dd0527428741b897d` |
| `d120a.json` | `b847c9a3b25fd40dd824843a166610e40714cc5dbcbffd0a28547fa328309f15` |
| `d300c.json` | `3408e550c8b6d9ea5668a59c75ea6fd9352651387bad77bbf6cf33cfac20ae8c` |
| `diag01.json` | `cac111b26a6c687849eff91ad51d4e4c2013df3fc137774f8d7ff7f7dc70c263` |
| `diag02.json` | `0c67e3ea664abb93d20c23f2077ad1b901082039f434ec44d78f35eb3d27d8a3` |
| `diag03.json` | `7ad86ca3899b6d02c017583b07c07ce1f60d776505f1814c690ef8dee9832e1f` |
| `diag04.json` | `7aa4236b50e5b46530c1df5285d394655954e2c94c3acdd6bbe4513f90d24df6` |
| `diag05.json` | `6e69e3b8efa201fff687000350484a176ed23df3648c81ba2143b94568f1bb34` |
| `diag06.json` | `37567120acb62d9270aa3fb1c00ad1e852fb6faad50fa90259da90a55c2e33a8` |
| `diag07.json` | `4251341f9a319073ee035e97da6ac47a5343a8e9436e9705d655f9e444371b37` |
| `diag08.json` | `cfff62c125c1360be2f41bfb6dd6be0d4d4aa3d68f9fc5570fea78784b42e199` |
| `diag09.json` | `6c947cd326cb4f427e080fa80ebbec1c393a51c8f1695717a882c309032d60e0` |
| `diag10.json` | `913e14237566fc7b4bfcddeb2d1fb54f93e7298e3a7cac6e554d3a9368abec70` |
| `diag11.json` | `72bd3f3beff70283e2a4cd036c356aa96f596c7600c4e7cf5ffc625f0a342d45` |
| `diag12.json` | `d07891db35e1796965774161904905752c8962768983d2a4bbbf2fa0da55a4ce` |
| `diag13.json` | `31744cdc8237a63e082644f01b679731ba156fd55d66a1cc705e4605bf58db72` |
| `diag14.json` | `e55888a715d07efb85e37af12f2d07539f47ed69612a554d7bb690ec47aeee1b` |
| `diag15.json` | `610965951ce763bab19e74170acfac47ec2723a1812fc89a78d8cae142aeb487` |
| `diag16.json` | `e9dfba222e26fdc101acc2c4c6022911a7e99bf660d70baea6bd997d0905ea4e` |
| `diag17.json` | `2b8610e96384d0d11ad8d0225fdfb6fdc31eca5fdc13ae8112ab88d5a8758de4` |
| `diag18.json` | `9c8244533d1a6e00547497148a1b762869d5b2bc4cf2d2ef57da84693261aa7d` |
| `diag19.json` | `d3c660c86b93db6ed4edb93aa93e44d55928bb4d9bc4c59848c48aa5c039a70c` |
| `diag20.json` | `b7a1de78fcbc7480a6c914970871568133b7ef4cee66c9892aa48eec24a29917` |
| `diag21.json` | `6221d4854706af1edeadb0f88b19853dcddc7d98f338912a1c48bce19e4d4ae8` |
| `diag22.json` | `33011555bfd7c02af988d1adddea5b1e289c576252f3d89d9b0c7e761482c278` |
| `diag23.json` | `d00bb91871ab649dabf7d5a1391837b66b4e04cde4c3d6bdf464ba8d2c4de7c4` |
| `diag24.json` | `3098f2517f831ffbda3c29ade6c40f5caa06e98983dc0f86125ce52050e76d2f` |
| `diag25.json` | `69891dcf33294271348477ec8556ac3c367db7a9ab7714578b10ba6e41b4d80c` |
| `diag26.json` | `4a817cebe8e877dc54278c96891bef8514910b8abe75ba436ef522afb4d553a7` |
| `diag27.json` | `7c3ce7a603380c7ee8ceae990de31d5cc0ab5da3fa4293ffbb269e1560a01ba4` |
| `diag28.json` | `300590ca579517924611b71ce1847b9f36f288d76887568979b5306467c04840` |
| `dseries1angles.json` | `4e2accf031100ba45cd6628db9ba990f71a830935e655b123c4614d94fd1917e` |
| `dseries1momentum.json` | `f2ad579ea9cfb3bb46aa0895662c464ecae45b8d0e2b96b9540ec673083c513b` |
| `dseries1shrinkage.json` | `dbc43b37576af81082345cbd5463606e23a8f6a4c204580e082e5e7db16530d9` |
| `effort1.json` | `714b5133355924313086752bfb1d8181047510a4a34145ad6bcc78383060aaef` |
| `elastic1.json` | `259cde1d3c1a2d2d9205a8f8a9009efcbf256daff6a888a34701190af47570cd` |
| `extra1.json` | `dc837222485129b60c0d77149ea29a1b198d5e277b1861713ce4e91bd05ab197` |
| `extra2.json` | `c518166e263679e8f6c3c6b67ace713cd5d3b9469282eb39040d30a59db920b5` |
| `extra3.json` | `09a4757d35fc6b946b1216510f79d46454580a952397e997fb5d2f6740525def` |
| `extra4.json` | `5f884c6495bc22b40afdf734e1de664ccae82948490350360d81d5f00cbe5270` |
| `extra5.json` | `f107d089800aa388961a133bc6e4911589d3b0edda0b352f9b716633ab09cb2b` |
| `flanks2.json` | `3f1072e54290d60ceb9476ea86fa838a5a48c46debea3d37ea617e8b890a7001` |
| `frag1.json` | `6e9cffa91ca135ff04c3a7e092c8f2d768c0c3e81437c032ac4ab3c790ca5593` |
| `frag2.json` | `afb2ebb83143c4638e63c285c47abbded3fc2eb8ccda8b2fd7584deca8ca2443` |
| `frames1.json` | `81f216467aa3fa04548e6726b046886ba070058f220dae4240640e35f5b22ae1` |
| `fusion1.json` | `cbe3fe93046cc6abeb572ba7b72e9eb219e0dd472339411ac6422805c1626cfd` |
| `gaucomp1.json` | `5d35a9e21f9457d456cd4e913974b987f93f8e8a4f384ceb9971d8f97e7b93ff` |
| `gaucomp2.json` | `4cf8670cc0f51a27a06734b7187b193d48e119781a357a8cb2b6542bbada19a5` |
| `gauge1.json` | `704cc820e06de6984e41e2d19fa8077717988b42fffa0a61ac258cdd150973ab` |
| `gaugebook1.json` | `300e3d71eb915778b85ccb80b99d8003d1f6a2b4a27a7dfc1673c63b751e82f0` |
| `gaugebook2.json` | `75c8726f92cf6062ad18e57f0320b733dd93a572a67903def10811127230bebc` |
| `gauh2.json` | `658d2023f24b4b255c41079e91b9191775f217bd1e2073e626d80c8b98cc0fc3` |
| `gaul2.json` | `45dc946b2795b958e765113c963f0fc18dc4c9bded4966bb849a315123cacfb9` |
| `gaul3.json` | `fda5378a08a000e0150b5d805ae1560aa4abec1304f09b55c7151f8ccacc08fe` |
| `gaul4.json` | `4318d87e3a694ec11a079fe63f2410bc0b9ea57c8077ecc8f1518c0c3d48cb50` |
| `gauref.json` | `aee0f4e408a4cb5aa1bf4843682a36fe2319d118b6f11a2d81e39a11fc7d5980` |
| `gauwin1.json` | `bc4ff42061d343eda41b4d811a5e34e098dabc74ad51ca35a4f3727f270bf13b` |
| `gauwin2.json` | `216d5cee41271e86fc551bc37ac0a41d007ddb95870e8437e44c0068d281c8f9` |
| `gentle1.json` | `99b41ba718e1069069631597e429cbe177f62215ebae3bfab1e6649de8cae1f5` |
| `gentle2.json` | `9561a1f261b6e5ac186d4c2b4ecaed5196de22fb984f4059658bd199a244032e` |
| `gproject1.json` | `56e9eed55ed714574b7b4a4098fd36efa9917cac7d37c3fe118a7baf00980d10` |
| `gradient1.json` | `2ddd1d8caf8f02dcbafc210f7fc2deb82aa4be58960b66f82ec16eb132bf85ef` |
| `graphpilot1.json` | `b35e227a3f832c8228b04c441c2b575032ed7dab4c167494bf8e400bb4db28ed` |
| `graphpilot2.json` | `cd00afccfc19e3eb1635478eb8a7dbd8af99066efabc79c359c3dc03d92cad87` |
| `gresponse1.json` | `ed32ebcb150d6159983d7c8c595c5d5371a371831a180a2debbaa65563949bf3` |
| `interior1.json` | `a61506f5cf432de1989552a3691341b16a62df7370e7bb7c359d054252c0e724` |
| `joint1.json` | `ae56aa8954190832204c9655467a0a620157445e1dd33b8763713284aee11268` |
| `joint2.json` | `54fd9789f3be7c9dd4a67769bd39b342add962e95a6cbf00758989ac3446db69` |
| `joint3.json` | `4e5877d4847895e534052007c0ec00d5d73b76baef985c70f279bf84806d2b2b` |
| `limit1.json` | `9f7d898a49ea3f79bc74e4a60c2c3fea17daa04cf9f00fb426b44a6b57284f5d` |
| `longtiles11.json` | `5f83d5c4af4dfcb6fa4b4f472fe9b33b71e0b3835b956b180c319738ac3f6804` |
| `longtiles12.json` | `19ef3561614faf05dca22a6771f5b6ae67ef7aca9ee60f3818dd98a66cd598fa` |
| `longtiles13.json` | `de7f55c5dc72ba06ecdc5cebe8463721e98465ee00eab94c112be663f31dfd71` |
| `longtiles14.json` | `71421b04fcc9dc046294ae8cc812d9c0c950fe41341d648ca6bcb2756d6d6696` |
| `longtiles15.json` | `0469c38a63bae041b02d38f60485c05b22985445a48752b8bf70cda1f201f5f3` |
| `longtiles2.json` | `ce5230e5ab3744f5e9a97808ee8aad6b0693ca7eeba951f1355e1b87b4f0e7e7` |
| `longtiles3.json` | `8f87eb907e269a4c662b7f76c3c7e4863b48c2316c3ac54f2803eeeafd2e3a66` |
| `longtiles4.json` | `0d7ed5a78e9a9efd809beaeda9607b0bdf57a40e70476f21775479f761579631` |
| `longtiles5.json` | `47855c021c61553b1c93dbf842c12e43eedb0d6a90ce16411dfbbcb9622b8da6` |
| `longtiles6.json` | `40bbe34905f3c2920ca07cb8d775399927496cd8e6714a7d233a1c598c3936af` |
| `longtiles9.json` | `c798523af0fbc12d607b2875e626269003f4b17395d8cab4f6655b0160ee58bf` |
| `margins1.json` | `6f7a402b54c117ca55c694608e8b32efd5e4e2a321f90692f32a9722daca613a` |
| `mixture1.json` | `f1389787324af7ac7d082931029811317cae1e81367e276e1093a98fbc0f2bfd` |
| `modes1.json` | `9f35613b10369ee4509b8b2904883da9e743874d5b67f33504d0605dfc6c5902` |
| `motion1.json` | `b36120a8b8bf6dac45f11ac36ac59f46c636950582e11b5c44b07839e2e0759a` |
| `mr1mlx1024.json` | `44b22ec869bab6a9e897caefae90655b1512562371026a18b16cd65efa086d83` |
| `mr1mlx2048.json` | `626497e71eaaa22b062d16374ac42d2de5482c486bb86f8817ed691493309bbf` |
| `partition1.json` | `9fc32507d98f7b264613b77699370d66ee78f50b2f41815153ecddd647fce198` |
| `pivots1.json` | `2c879518469a87e4d2f640e224a68fa4139566883f83ed7f0351d1776398e8a4` |
| `r2blend1.json` | `9bf4f44aaf707b41b6d3b9511ea375c42149d629df65793cffbd53e1cd68a62a` |
| `r2fitb0.json` | `ec17cacb63364360f09f85aa35642520571470730f0b3acd4d681d635c6aa666` |
| `r2fitb1.json` | `40c4ed74f72b9e55f057fb5c1ae5ac0dc35d06e47dfb0046b65519e610b66620` |
| `r2fitb2.json` | `d7eac1dfdf25e5d44419fc43d5b436bba268effc56c1deaccdd206c4fa1841fb` |
| `r2fitc0.json` | `6224ab4161fdacc25bd13c963505f44647b046c58d2973674670030b9dfa67f6` |
| `r2fitc1.json` | `3e9c8df7dc53e1da26b148c7246912ccdf50d6a1742dd39894914acae10bcda5` |
| `r2fitc2.json` | `329bd655daefc478e70d55f3d218e023b17ea21a8a0179d7621aa4a9bd3ed9a8` |
| `r2grid1.json` | `a908a2dea6a318f53e55fa193a383b4401bdcd433427442af0b9cae3423bd9e4` |
| `r2grid2.json` | `b1348dc6b1c47e07a70e0374703eb562b61fd090516ea69a986f8f5347427be0` |
| `radial1.json` | `73105daf93f5ccce7546c82c49c7493bfef9e9fbb624a78da7505055d19ed64f` |
| `refine1d16.json` | `c4035b555a371d2b99c527a17ce26be8c4662bc838f37d2d777ce35494c65d7b` |
| `refine1d32.json` | `e9c9483f3ebc0b71defe5aebc85049cfd9465ba6276e116d9fbae3ec204f8111` |
| `refine1d64.json` | `a35c39aea2c7c36bb70d27fd0c326d5ef4d0b46b448aed45ebebd75db22884d5` |
| `refine1d8.json` | `88ff5e5efda687a16e2698f7a459a559544ae761d5d4aa3f4617dc39ad3a76c6` |
| `refine2d16l0.json` | `31e01aba4103c99218589d29d8f4e2a43c125c1a64b12c19df7ecfaedf075f7d` |
| `refine2d16l4.json` | `f08b6a5c5edad76a7465e64bbb257bd966622bfc0302e4eddf283b4dac165bbd` |
| `refine2d16l8.json` | `ba0dc2916e1fe9461dac4b51c70f293dc09466127b5e65b0ec74de30505ab708` |
| `refine2d32l0.json` | `ed8ce959b2bbc74cc579d95a14ea1953b6c3ef081af8c244c660742855f9edef` |
| `refine3.json` | `051c4efbedd8ec960d479640b1e3f725639a78fd1b6f219a5b74303ad053a928` |
| `refine4.json` | `d1529f0967e535b99448c2b2ab2373426f1e08fddf1d624c8406a779962d0abd` |
| `refine5.json` | `9813c2508ae8c3e52f95660494a8253840b2450d0f2cd8be2a94c76653b5d68c` |
| `refine6.json` | `c855ab21077a1ef310ef3203511c2790403ad10ba078452c711bf9ea9a638957` |
| `refine7.json` | `bddf4db854a3b76340c0eed9e8d7427c1b2284641165f1e09210bf2b366eba8b` |
| `rehearse01.json` | `42015acaf0324bb24b81c81806c6c50ca71ef4b43c5664132b9cd0c83ef46940` |
| `rehearse02.json` | `a197a1adf9899f5d7ad0d6e8a59f49e3f7e047939ee491699030e7c4685431ba` |
| `responses1.json` | `a196ff5f2a4b980a93c2ac0ab09ba897a5aa2f9c85652b48a95cb5b1f2470a96` |
| `ritile1metal.json` | `0020c90e8c2b91e43f26cf6d6eede2dc3ca12d96169e0e065a3dbf188ef3ec36` |
| `ritile2cpu.json` | `ed6790a382f92f0f7fe7603f2d26c44fbc8fdb1694b00b2db1264ed90ec64fbb` |
| `ritile2mlx.json` | `de1248d75e847ae4d3d6711ff6e38c625ae93c306184e694837f22ef946f4055` |
| `ritile3cpu.json` | `7c505113608484280299dfc77732bed26b468776fc324c3c9f980ac9b8af897e` |
| `ritile3metal.json` | `8be3d1c6f261f3cc4e287de929211b81a95655bac269efde43bd0f3f16e69d31` |
| `ritile3mlx.json` | `2baf195741ecd34cfcd34c675d90098665bf6f204396d47aeecd51433cfc0b4a` |
| `ritualmlx.json` | `fea87f1ea375390019d6f590f7b2a6c8267f0a58944b9bc734168cf621d00349` |
| `screen1.json` | `9f504cab3711c8df0ba9d38c5c502ef308abe67406f7b6a06e3223f045907d10` |
| `seamconf1.json` | `5a105b2abd3471416abdaa17f9b5aa947d3c08389fef4fa6298d9526baf302cb` |
| `seams1.json` | `6321e236194eff8de1f8600ef0332e1da501544838b72bbd987f4decdff91689` |
| `shape1.json` | `a00019c01faaa7a6d3cafedaa8ca82be35cb93cd4fec476b68ad6ab65e717ee4` |
| `shape2.json` | `3ce49752bd8bd1da30b4f25d73d360ddb75ea498db26ba66ce21139013d637a0` |
| `shapehelix1.json` | `9a01f1849cd707ec4f80192cde425b8664b3151238c44b005782bc214cf1fbdd` |
| `shapehelix2.json` | `bd23c5043bb6ceceeca368f8adbfde0a997afd73819c71138777936f1dbf003d` |
| `sheets1.json` | `d6539b72a79106359eeed19879fe51cbee992f543f0fb0285a9579b61df659d0` |
| `shrink1.json` | `f5038c31fc3f3c07e1790d4d0f789e56afe85574777967d86809daece1a28967` |
| `sign1200a.json` | `bdd3cf2aaf472faf009804d8aaeeeecebbc7442f51aed8b8ae2eb914648ff911` |
| `smooth1.json` | `79831db551f5ed2c0c77d8a9acca2800e52a6a6ae663b9a33ac844c66e9c5842` |
| `spans1.json` | `336e164cb80bb9f092d62dd4ad3cceccf25712a6c4aef957829789f7a7353ae3` |
| `spanstats1.json` | `472f6028f959aa44047beb05c46a60cf7780c668d77b9c6768e64bbc661590d5` |
| `spread128.json` | `e23392d886c82547bd67959943034bfc636e07c53461d2074de77e7b2234143b` |
| `spread128b.json` | `b0d3887ac6795f42778d257a1a6d47522eacf29a4b87a7d8244770cd279098b6` |
| `strain1.json` | `9f5b2d0cd88b83007ec55c1e7bcfd0d9093a8ad62d6752b7a3358c45bed33faf` |
| `stress1.json` | `4d32245a83ac950edb9d966cb9ca60c6b825d8a7a407936e9e6b59668146c4ac` |
| `support1.json` | `0d70c49667607a33490df58895a7d8161ccb2d223a09c93b107d0bb52fa8948c` |
| `tails1cpu.json` | `4e5ff90dfbcc808f9fc2346133588ff40811c36950a60b2d37c92eb646617a64` |
| `tails1metal.json` | `a4a6c5436c337a75dd5aa8f3df817e344dcf04804629e7424236b972fa375d8e` |
| `tails1mlx.json` | `b137b4d572e0dd5bf4c7054ecc1fec3c453ed7438cb04a4ed3e8c376914de35b` |
| `tails2cpu.json` | `9392867b61adeafc430aa7e5e5b22e0b03c494334fd2e328aa67d709af5daa34` |
| `tails2metal.json` | `02feca7c809090b20e47473405a1d4d83fece78954f1f77f5985a72285732ff1` |
| `tails2mlx.json` | `b185cca2996658d54be24547e6e9d5de8fff69e2f9612828c0b934189654fc15` |
| `tails3cpu.json` | `874f9a9e03f50c8ecf92de10eab94451674c064c5373664f6e6bc8dca74f558b` |
| `tails3metal.json` | `f0f019f96a52b8b5d377ea7a34c40c4bd705bcdb6319c1c0b78a3afbbe9b1b1f` |
| `tails3mlx.json` | `4d6250da83aa370cde12d0456d32afa586e7986d7e1960f3dd646d56a8c7d2ba` |
| `tails4cpu.json` | `97c696278fa3f383a9ad079620bcd4da87ccbd3a142736d18fe71b5315b358b8` |
| `tails4metal.json` | `b0edf80e86fef21fd78a62b0cbbbb16a2680887def865c37bd3ce960ab0ee5e9` |
| `tails4mlx.json` | `cf539a1aaf93f8952722013d306a648f0fc16df96441dc32428692b481a97a0d` |
| `tangent1.json` | `a73098d09f8d49fdc04cec14f4f3092d3a19a420f7d06f61b13ddbb8273c3b73` |
| `temp1.json` | `c966a20c0502e588188fb074f12f02443aad9c9a7797b120dcc587d09d58c0e7` |
| `traced1.json` | `6738646376549cf180edb82d923b96914f660719299a13097362caf4a83ec4ee` |
| `tracegeo1.json` | `d12eef23e02eb61746ccc24c9194f1ec3b2169e15a4585f125c456456f27c3b7` |
| `tracegeo1m.json` | `cd269d5dd0668f0329e6273908e6f7115ed07cdc83bc1da712605d45d7ffbb32` |
| `tracegeo2.json` | `fa8236a713dfa6f98400c4c81c6181c09fb1b8c6f9f8adccc5bcae41cf94ce72` |
| `tracegeo2m.json` | `1fca478a1ad8210d3234ad2904d3ead57b244cb0eee512a68b41ef10086f9dc8` |
| `traces1.json` | `3df74b981cdd8673cf47430fb09a2b8ac5132642291189082d532eb19fac5838` |
| `traces2.json` | `75f139eba3054009da3c620d60f32eb2e7e490c53c1cf23a8eaa672749b1b5e4` |
| `traces3.json` | `ccb2442317dc01f2033fc4fc72ab26ca8e1d3b977b757bcfc18392ab85ccf6e7` |
| `traces4.json` | `9a51d50c6daad18f9dd7ce10aedb85f656d9ad2d7eba0678a833bd6396dab9d9` |
| `traces5.json` | `3feb9ce6c610819b1251781de91b3e8e1aab7a41b74dcd86d168cef51fd77584` |
| `trade1.json` | `b74281bf6eb6775c82ad51e9b0b9cbb79620daeaa29fad3ec52948f5cdc03924` |
| `trade2.json` | `db5c02bf1508fbfb314dd08260955fa7779302ca7cfc471469f07dac9cd11793` |
| `translation1.json` | `cd46d1ee5ccf14e89d1006ee7d7a43929c97ca3211b35b9943aadce0dad336fd` |
| `translation2.json` | `d7905b4810926381515e419bf581ae05864ef26665561de6fafe381f615c4628` |
| `translation3.json` | `6474ce6e64e9ba4f63d67778f1481fb61c4115052477f61c0ed54042f97c0cf1` |
| `translation4.json` | `7a8dee769b2da901ea581a3c9269b88d4c9700bb1750418d72252dd2338ad963` |
| `weld2.json` | `6799f121b236d74a493c98f3378e30cffce48d2e77d347fb9a871de76b79c4b3` |
| `width1.json` | `55344fb9dee6b4e6e89a6c5304448a1cc2fc4d0679d01c11168818b3104c7a9c` |
| `win1200a.json` | `0ca77ce8c4d0c0696c414a7b9deef90ad89cf7042a8ccf348960eb0b327545fd` |
| `win1200b.json` | `baba3ea24837604f79a4f4c33c2483f6a23ec179136fafd66ff455d8db840bd3` |
| `win1200c.json` | `78d02ef1e93c41921d895b219b56c9ed3dd22cb3251577b770b267dec21be6e3` |
| `winboot1.json` | `75703b2ae129842de16bd374b6912506a092559de409ea08bfc07c265d81087c` |
| `winboot2.json` | `de84b78134808a53c60c77a22c41c6fc4705c80bc7dffc93a821a94bd76d2141` |

## Next test

In a separate study, resample complete training groups and keep the fold assignments fixed. Measure the conditional change in proper rotation error and the transition from patch recruitment to selected contacts for each number of rigid stems. Validate the sign rule and the patch closure on a new split.

## Evidence replay

The original command reproduces the label failure. Use the separate command below to check the subsequent measurements and the evidence inventory.

```sh
./verify_evidence.py --replay
```
