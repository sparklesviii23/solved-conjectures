# Σ-Net development record

(c) 2026 Vlad-Andrei Pomirleanu

## Scope and controls

The objective is a single local implementation for a sparse metric, a three-dimensional realization and a finite family of contact hypotheses. All computation uses the Apple M4 Pro host. Inputs come from local digest-checked archives. No query or remote computation is necessary.

The prior inventories comprise 663, 487 and 158 protected entries. The separate release inventory for Ξ-Net contains 809 entries. These sets overlap. They are checked separately. The starting certificate is in `results/start.json`. All changes are confined to the new workspace. The initial arithmetic suite passed 85 tests per device. The individual logs are in `results/inherited`.

Only training and validation records enter development. An archive can contain all three partitions in one pickle. The loader discards the sealed partition at the input boundary. A call that requests the test partition verifies the code lock first. The graph observations do not contain the target, generator key, split label or contact list. The four-symbol path reconstructs all of its fields from the first four columns. The three reference methods use the original graph constructor. The reconstructed fields matched the stored fields on training and validation.

## Numerical development

A weighted chain Laplacian gave smooth coordinates on A. This construction reduced short increments too much. A local stress correction raised agreement. A large correction also raised aligned RMSD. A second construction moved a free-chain covariance through a screened elastic response. The operator uses prefix and suffix sums and sparse solves. At orders 37, 84 and 256 it matched a separately assembled dense matrix. The parameter comparison used training records. No fitted weights from this comparison entered a timed evaluation.

The first force calculation formed two large terms and subtracted them. Near a collapsed pair, coordinate differences and the fitted gradient error increased. Direct sums of weighted displacements removed this cancellation. A stronger three-step local correction then failed nine of the 36 bidirectional comparisons. A second three-step setting still failed two. The retained two-step setting uses a smooth denominator and a bounded local stiffness. The numerical acceptance limit did not change. Checkpoint comparisons include every parameter tensor.

The original arithmetic tests exercise the conversion of each of the 16,777,214 signed nonzero binary32 subnormal patterns. A separate readout test detected a lost subnormal on Metal. Addition of a floating zero after decoding caused this loss. The corrected adjoint leaves the forward value unchanged. The masked mean rounds the quotient in the common integer grid. The new enumeration also checks the edge permutation and its inverse. Exactness for arbitrary real sums with widely disparate exponents is not claimed.

The first D pilot used principal directions of a shrunk observation covariance. Four radial and angular starting frames reduced the validation error. Every sheet uses twelve majorization steps. A single scalar least-squares fit sets its scale. Selection uses the observed stress. The validation and test targets never enter the choice of a frame.

## Ribbon and hinge checks

The untrained core rule has higher hit density than the count-matched uniform control. This property alone does not ensure recovery after selection. The first R1 pilot had 57 true contacts on its validation shortlist. It returned two hits at the last update. A balanced likelihood-ratio loss gave three hits. An integer boundary basis supplied the dual distance between faces. With this covariate, the validation shortlist contained 118 true contacts. A diagnostic of three unconstrained posterior ranks had eleven hits. All eleven came from repeated records for one input. The disjoint constraint removed the shared endpoint. This diagnostic is not a prediction score.

The coupled solve extends a relative displacement by the minimum quadratic strain. The fitted template is rigid under each Cayley step. Independent tests compare its distances, the contact Schur complement and an infeasible constraint with direct calculations. Synthetic reachability does not imply correctness on a public input.

R2 development compared a coarse geodesic start and local angular constraints. More accurate initial bond lengths did not always improve the rigid error. The split and the evaluation metric remained fixed.

## Evidence boundary

The development table in `results/development/pilots.json` contains validation diagnostics from earlier configurations. These records are excluded from the locked means and ranks. The original face counts are in `results/development/initial_enrichment.json`. Phase 1 uses fresh initial weights and a separate fitted checkpoint. The locked comparisons restart each seed. Unexecuted observations cannot contribute to an estimate.

## Clocked pilots and design decisions

The clocked validation records are in `results/development/clocked.json`. All of these experiments use training and validation only. The original implementation and the final one use different conditional terms. The parameter comparison across pilot seeds is descriptive.

One 600 s A pilot selected update 3,870 from 21,022 updates. The validation RMSD was 4.20005 and agreement was 0.490545. The D pilot selected update 3,998 from 12,866 updates. Its validation distance error was 0.232872. The earlier checkpoints had better validation scores than the last checkpoints. The locked protocol retains the best validation selection rule for every model.

The uncorrected 60 s R1 pilot on seed 1 gave 2 hits in 2,314 calls. The expected count was 5.55. The 19 active constraints reached the distance threshold. No true contact entered the three disjoint choices for these records. The limited choice set and the subsequent geometry are distinct sources of error.

Five training folds group repeated words by their observation digest. Only the other folds set the empirical offset. The initial geometric ordering on R1 gave 7 hits in 381 calls. The conditional score gave 32 hits across 13 distinct inputs. The corresponding R1-Scratch comparison gave 0 and 2 hits in 102 calls. The script `scripts/foldcheck.py` regenerates `results/development/conditioning.json`. Several descriptors were explored on the training pool. The fold results are development diagnostics. They lack an independent selection split.

The conditional score uses the visible geometry and the training labels only. The first update clock includes the numerical fit on the training support. The ablations retain its coefficients. On seed 2 the revised R1 pilot gave 2 hits in 2,475 calls. The raw comparison gave 53 hits. The full R1-Scratch pilot gave 12 hits in 1,105 calls. The grouped full result had 2 hits. The raw comparison gave 48 entry-level hits. The reduction in incorrect long rungs and the synthetic hinge test do not imply a gain in public contact accuracy. The cooperative model remains the primary registered configuration. The raw comparison remains a fixed-weight control.

## Verification refinements

The independent determinant check uses fraction-free elimination. The floating-point determinant raised arithmetic warnings on two integer matrices. The new check verifies all divisions and the exact signed determinant. The target-scrambling path now includes a fixed nonzero conditional coefficient vector.

An early score replay gave alignment differences near machine precision for classical scaling. The returned coordinate matrices had column-major storage. JSON reconstruction gave row-major storage. Canonical row-major conversion before reduction restored exact score replay. In a separate validation exercise, eleven saved states reproduced 1,698 coordinate arrays with no byte changes. The final verification repeats this procedure for the complete registered set.

An elapsed-only partition run measured two calls above 3 ms for one order-186 record. Its maximum was 5.422916 ms. The full measurement is `results/development/elapsed_only.json`. The next run disabled cyclic garbage collection and recorded elapsed and thread CPU times for the complete sample, including every repetition. The maximum elapsed time was below 1 ms. The first run cannot separate scheduling delay from arithmetic time. Neither run establishes a deterministic latency bound.

The native binary has a relative installation name and an embedded copyright string. The compiler source and binary are separate lock entries. The metadata change did not change the ensemble. The feature counts were checked again. The local host record is `protocol/host.json`. The local runtime disables remote imports and socket connections. The resource limits apply to all timed workers.

## Final qualification procedure

Execute `.cache/env/bin/python -B scripts/qualify.py` before the lock. The process opens the device guard for the entire qualification. The separate numerical verifier uses `.cache/env/bin/python -B scripts/verify_sigma.py --qualify`. An early discovery run failed because two tests imported a function through the verification entry point. The entry point now exports the same dense-matrix validator as the numerical module. The complete qualification restarted from the first inherited test.

The qualification records include the entry-level source digests, captured tensors, fitted state, numerical interval and all parity comparisons. The C++ routine has an exact small-instance enumeration check. The integer determinant and dual tree give two checks of the boundary basis. The finite target-scrambling experiment and the whitelist argument apply to the observed-feature construction. They do not prove generic generalization.

The one-time enrollment command is `.cache/env/bin/python -B scripts/seal.py --freeze`. The ordered execution command is `.cache/env/bin/python -B scripts/execute.py --all`. Only a verified digest table opens a test partition. The execution checks the table again at the end of each model process. The raw archive digests, prior lock tables and earlier release digests are independent of the new source table.

## Enrolled run

The qualification record in `results/qualification.json` contains 85 inherited and 79 additional test passes per path. There were 36 comparisons, three repeats per state and no byte mismatches. The maximum relative errors were 0.000002580052396564087 for the outputs and 0.000007779338719003352 for the parameter gradients. Each path checked all 16,777,214 signed nonzero subnormals and eleven input cases for target invariance.

The registered table contains 190 entries. Its SHA-256 digest is `781baf45d6b327fad73a78d25534c46d1fab96af139f7a73b61a1ebfc354dcd2`. Enrollment preceded access to every held-out partition. Only the local Apple M4 Pro device is eligible. The serial schedule contains six fits on the synthetic problems, 36 public fits and eight scaling processes. The nominal training clock total is 4,860 s. Validation, test scoring, preparation, output and process startup are outside that total.

The final build command is `.cache/env/bin/python -B scripts/verify_sigma.py --build`. Restore verification reads each fitted state into a fresh process. The visual review precedes the final inventory. Reproduction after the inventory uses `.cache/env/bin/python -B verify_release.py` or the additional `--replay` mode.

## Locked A and D results

Σ-Net has A RMSD 4.420723 and agreement 0.485638. The A RMSD difference relative to Ω-Net is approximately +0.000849. The unrounded value is above the 4.42 gate. The observed rank is second on each A metric. The D distance error is 0.232112, first among the ten methods. The squared-distance error is 0.389105, third among the ten methods. The joint condition fails. The small A margin and three seeds give no basis for a claim of statistically significant ordering.

## Exploratory coverage audit after the lock

This diagnostic separates proposal coverage, selection and geometric reachability. It did not enter checkpoint selection or any registered criterion. The archived predicted coordinates and `aux` fields remain unchanged.

For each record, construct the upper triangular reference set with `omega.scoring.dmat`, the 8 Å cutoff and an index separation of at least 12. Reconstruct the proposal set with `sigma.ribbon.propose` on the four categorical features. Use the `active` matrix from `sigma.observations.prepare` for the live support. Its upper triangle must have the recorded `aux.shortlisted` count. Use `aux.choices` for the disjoint set. Keep its first `aux.sheet` pairs for the imposed set. Intersect the imposed set with the predicted contact set for the reached set. Intersect each set with the reference set to count its hits. For the grouped variant, take the union of reference pairs on each input digest and count one prediction per digest per seed. Sum over the three seeds. The files are `results/locked/R1_Sigma-Net_*/result.json` and the corresponding R1-Scratch records under `Scratch_Sigma-Net_*`.

| R1 support | Entry hits / candidates | Grouped hits / candidates |
| --- | ---: | ---: |
| All positive proposals | 36 / 35,118 | 12 / 8,970 |
| Live slots | 30 / 10,719 | 6 / 2,817 |
| Disjoint choices | 0 / 306 | 0 / 81 |
| Imposed constraints | 0 / 113 | 0 / 33 |
| Imposed and reached | 0 / 101 | 0 / 29 |
| Final coordinate calls | 0 / 314 | 0 / 106 |

Each seed has 52 entry-level positives and 14 grouped positives. The live support retains ten positive pairs per seed. The disjoint ranking selects none. Many incorrect constraints reach the short range. The final coordinate calls also include pairs without an imposed constraint. Thus the absence of hit recovery cannot be resolved by a larger contact force alone.

| R1-Scratch support | Entry hits / candidates | Grouped hits / candidates |
| --- | ---: | ---: |
| All positive proposals | 720 / 271,149 | 714 / 268,503 |
| Live slots | 96 / 16,149 | 96 / 15,597 |
| Disjoint choices | 3 / 207 | 3 / 189 |
| Imposed constraints | 1 / 67 | 1 / 66 |
| Imposed and reached | 1 / 53 | 1 / 53 |
| Final coordinate calls | 5 / 3,961 | 5 / 3,949 |

The R1-Scratch entry denominator is 453 per seed. Grouping gives 449 per seed. The grouped expectation is 9.312 hits for the measured call counts. The five grouped hits fall below this expectation. Only one hit coincides with a selected short constraint. The improvement in the training folds did not establish generalization to these two public assignments.

## Public geometry and scaling

On R2, Σ-Net gives mean SO(3) RMSD 1.178269 Å, pair MAE 0.305692 Å and bond MAE 0.014596 Å. Each is the lowest mean among the four measured methods. The RMSD difference relative to Pairmixer is below 0.005 Å. All 10,438 eligible index pairs per seed are below the 8 Å cutoff in the reference. The uniform control then has one expected hit per call. Contact precision on R2 cannot discriminate among the models.

The locked 32,768-vertex graph has median preprocessing time 478.472 ms, forward time 713.274 ms and optimizer time 2,477.766 ms. Peak forward and optimizer memory are 3.532442 GB and 7.394886 GB. The log-log fits use orders 2,048 to 32,768. The preprocessing, forward and step time slopes are 1.020317, 1.056527 and 1.000117. The corresponding forward and step peak-memory slopes are 0.516749 and 0.676986. A constant allocation or a change of dominant buffer can change a finite-range slope. No asymptotic memory exponent follows from these five points.

The final run contains 42 independent fits and eight independent scale measurements. The protected inventory values in `results/start.json` and `results/end.json` are identical. The end record adds a terminal newline. The 190-entry source lock still matches its enrollment digest.

## Publication checks

The replay restored 42 selected parameter files in fresh local processes. It produced 7,851 prediction arrays across held-out scoring and fixed-checkpoint ablations. The count of byte changes was zero. The verifier rejected 65 altered records in memory. The 19 decision rows include several criteria on the same measurement. The counts of 11 passes and eight failures do not represent 19 independent experiments.

The four 300 DPI dark PNGs, four 300 DPI light PNGs and four light PDF page renders were checked visually. The axes, labels, endpoint leaders, bar labels, dots, diagram and source footnotes fit the canvas. The PDFs contain embedded fonts and no raster image objects. At two decimal places all four R2 mean RMSD labels read 1.18 Å. The table retains more digits. The Ω-Net pooled R2 recall rounds to 100% in the figure. Its exact count is 31,313 of 31,314. The plotted R1 denominators of 156 and 42 include three copies of each set, one per seed.

The trained checkpoints also show a limitation in the chirality term. The unconstrained orthogonal fit selected a reflection on 15.69% of R1 entries and 73.91% of R1-Scratch entries for Σ-Net. The latter is the highest rate in the four-method comparison. Each metric should be read with its own alignment and denominator. No transfer or external generalization claim follows from the results.

## Publication verification correction

The enrolled numerical verification and all publication renders completed. The final two-path scan failed after the first inventory was written. It called the full file-set check with only `results/verification.json` and `RELEASE.sha256`. The checker requires the five byte-preserved input manifests. A full-set check on that same inventory passed. The original 356-entry table has SHA-256 digest `724c365f8acf6016f3c6db5fa6d6874d4d7595c58a18fc9d5eb35e5703432d0f`.

The separate publication command is `.cache/env/bin/python -B verify_release.py`. It supersedes the last command printed by the enrolled report templates. Add `--replay` for an additional complete restoration. This command checks the original inventory, the enrollment digest, all numerical results and every publication file. It calls the original numerical routine with all records present. It passes the entire file set to the vocabulary and provenance checks. No failed check is suppressed.

The subsequent inventory adds `verify_release.py` and `results/publication_record.json`. Only the two navigation documents and the text-file count in the publication audit change from the original inventory. The history record preserves the three original texts for exact reconstruction. No experimental code, selection rule, timing, prediction, score, verdict, report template, formal report or figure changed. There was no additional model fit.

