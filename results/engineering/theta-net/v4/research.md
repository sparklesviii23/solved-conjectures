(c) 2026 Vlad-Andrei Pomirleanu

# Research notes for Θ-Net v4

## Questions and evidence

This study asks whether a measured million-site graph can use the same coefficient map as a small chain, how much the geometric prior contributes to the final prediction, and whether local handedness determines the preferred global alignment. The tests distinguish arithmetic agreement, activation of parameter blocks, dimension of the differential, and prediction on independent measurements. These properties have different witnesses.

### Audit of the preceding release

The starting evidence is the protected [third-release research account](../theta-net-v3/research.md) and its [measurement tables](../theta-net-v3/RESULTS_THETA_V3.md).

1. The preceding implementation used one local path through 512 sites. At larger orders a common descriptor selected 10,048 transport scalars for the entire section. A factorization through a vector of that size bounds the fixed-input rank of the differential by 10,048. A large gradient vector can be compatible with that restriction. The large-order accuracy target was a deterministic analytic curve. It could measure storage and throughput without measuring reconstruction of a physical object.
2. The two dictionaries contained 581,632 of 748,160 trainable entries. Active mixing fell from 319,488 to 24,576 products per site and stage. A large dictionary is a plausible contributor to early specialization on repeated structures. The record establishes the allocation and the early validation behavior. It cannot identify the dictionary as the unique cause.
3. Signed rung volumes succeeded on all 72 planted examples in each arithmetic system. On R1, none of 42 pooled live positive pairs survived recruitment. Global reflections reached 65.69% on R1 and 44.93% on R1-Scratch. A signed volume can have the correct algebraic symmetry and the wrong sequence correspondence. The previous figures motivate a rule based on observed covalent adjacency.

### Changes in the observation map

The fourth release starts with 32 measurements at each site. A second set of fields represents the conditional pivot cross, the signed distance extension, reciprocal wedges and the contractions of the fluctuation lattice. The six shears share one layout at every order. The first 100 square matrices carry 409,600 entries. The four residual layers, coordinate projection and 4,096 local three-component offsets carry 340,160 entries. The displacement table alone contains 12,288 entries. The coefficient allocation is 54.63% and 45.37% before the shared control census.

The selected matrices depend on local observed descriptors. Restricting the derivative to the final routed matrices gives a direct test of the former rank obstruction. A block-diagonal restriction has independent column spaces because its output rows are disjoint. The [mathematical account](MATHEMATICS_THETA_V4.md) specifies the tangent convention and the numerical threshold. The active-block test serves a different purpose. A positive gradient norm in every block can coexist with redundant directions within a block.

The initializer and physical postprocessing are common to all six families for a given case. The five competing learned maps use their own pair operations. The two quadratic maps compute a resident pair representation. The first contains a cubic triangle product. The second mixes row and column means with a transposed entry. The scalar equivariant operator weights relative unit vectors. The scalar-vector operator maintains 64 degree-one channels and uses invariant scalar contractions and vector gates. The geometric linear operator combines a positive-feature attention reduction with four spatial neighbors. All three linear-memory competitors use streamed evaluation. The attention derivative includes both terms from the shared numerator and denominator.

### Handedness as an estimation problem

At fixed point correspondence a four-site backbone determinant changes sign on inversion. A predicted rung can have the wrong endpoints. A covalent step preserves its endpoints across all candidate folds. A single misplaced long segment can nevertheless reverse the determinant of the global cross-covariance while many short segments have the expected local sign.

In the development comparison with the learned displacement set to zero, the local rule produced a positive average covalent vote on the long R1 validation chains. Yet 20 of the 28 validation entries preferred an improper whole-chain alignment. This led to the addition of a signed volume calculation over ordered covalent increments at several scales. The construction uses the exterior cube of a projected chain. Its six length centers contain 5,616 numbers derived from training measurements alone. Every repeated training sequence has one vote.

The orientation statistic was tested by removing each training group from its own volume estimate. This check concerned the orientation statistic only. Other calibration terms remained fitted on the training set. Full validation chains and shorter contiguous sections gave materially different error rates. The complete validation chains were longer than the training examples. The shorter sections were correlated with their parents. They gave a sensitivity check on length and missing context. These exploratory observations influenced the choice of refinement and carry no independent accuracy claim.

For a new chain, a partition over the four observed symbols generates marginal pairing probabilities. A distance regression and a regularized logistic map use the training groups. Pair collection excludes short spans and limits crowding at both endpoints. Four metric hypotheses use different subsets of closures. All eight oriented candidates undergo geometric comparison. A cross-rung signed contribution requires both marginals to exceed 0.85. The broader volume prior uses only backbone increments. A separate measurement compares the final prediction to its mirror under proper rotation.

### Measurement design

**M1.** RCSB entries 1AON and 1XCK supply the two training assemblies. The validation assembly is 3WU2. The held-out polymer calculation uses 7K00 and the heavy-atom calculations use 7K00 and 4V88. The largest deposited biological assembly is expanded with its specified transforms. Hydrogens and water are omitted. At alternate positions the highest occupancy is retained. The sequence check compares unique observed chains by global alignment within polymer type. Unresolved regions have no measured coordinate.

The polymer observation uses ideal consecutive distances, ranges across two to four steps with 0.37 Å Gaussian noise, ten short cross-links selected among 80 neighbors with 8.5% fractional noise, and one wide-range measurement per site with 12% noise. The heavy-atom observation adds dictionary connectivity, template angles and nine measured links among 96 neighbors with 7.8% noise. Unknown template bonds are omitted. These are simulated instruments on experimental structures. The neighbor identities carry spatial information. The experiment is conditional distance reconstruction. It gives no sequence-only structure estimate.

**M2.** Public IMR90 contacts come from GEO GSE63525. The retained fragment matrix includes every indexed cis block for chromosome 2. On each other chromosome it retains diagonal blocks and a fixed one-in-eight selection rule for off-diagonal blocks. Neighboring chromosome pairs and the closing 1–X pair supply 250 kb trans information. Counts are sparse and coverage varies by chromosome. The input is a sample of the archive.

Fragment midpoints use a GRCh37 to GRCh38 coordinate map. The 1 kb, 3 kb, 5 kb and 10 kb grids denote physical aggregation widths. They do not imply that each bin has an independent observation at that resolution. The genome contains autosomes and X. It omits excess bins preferentially from the interiors of unmapped gaps until exactly 1,000,000 loci remain. The coordinate archive identifies the bins with direct support.

Cis separations from 180 through 1,300 kb are excluded before the contact summaries, compartment iteration, insulation count or distance constraints are formed. The evaluated loops have 250 through 1,100 kb separation in 10 kb pixels. Matched expectation conditions on both chromosome and integer separation. The genome case contains chromosomes used during development. Its imaging and masked-loop targets are held out. The separate chromosome cases use distinct development and test chromosomes.

The development chromosomes are 21, 3 and 1. Independent imaging supervision in training is limited to the measured part of chromosome 21 from 4DNFI11HTWVQ. Other regions use retained-contact stress. Chromosome 4 supplies the validation stress. Independent measurements from 4DNFIZ4TAGXZ are compared to probe-interval centroids. Distances are averaged across the available traces of each measured pair. Each pair then contributes one observation to the correlations. Missing probes have no coordinate score. The loop labels come from a separate published list for the same cell line. This is a masked recovery task on related measurements.

**M3.** The training prototypes are diamond and a silica structure. Halite supplies a validation prototype. The independent physical configuration is the published amorphous silicon calculation in Zenodo record 10794053. Central nested crops preserve the reference positions. A smooth random displacement and independent perturbations create unrelaxed inputs. Bonds come from a fixed element-dependent topology rule. The observed graph, nominal bond lengths and perturbed positions are available to each family. Atomic reference positions enter the error calculation. Boundary atoms in a crop have no periodic images.

**M4.** The Stanford manuscript scan supplies training vertices and Armadillo supplies validation vertices. The independent dragon scan supplies all four test orders. A fixed permutation selects measured vertices with no interpolation. The nearest selected vertex of each original mesh point defines the quotient of the oriented triangle complex. Repeated vertices within a face cause that face to be discarded. The measurements include intrinsic edge lengths, signed local bending and sixteen ranges to shared landmarks. Gaussian fractional noise has standard deviation 1.5%. A replacement chord removes each landmark self-measurement. Sharing landmarks makes the inverse problem considerably easier than recovery from an arbitrary set of sixteen unregistered neighbors.

The range initializer alternates landmark and point fits on a subcomplex, extends by least squares and uses two nonlinear range corrections. Refinement uses edge stress and smoothing. The signed bending measurements determine orientation. The reference mesh supplies the oriented normal comparison after proper alignment. The million-vertex calculation visits every unordered pair for dRMSD. Repeated graph orders are dependent observations of one surface.

**Continuity.** The registered R1 and R2 archives retain their original assignments. R1 uses the first four symbol channels. Repeated observed sequences share one reconstructed chain. A grouped contact is positive if any corresponding reference contains that pair. R2 uses the molecular graph, atom descriptors and estimates of bond lengths conditioned on local environments. The bond table, linear-chain coefficients and signed volume calibration are common to every family and are charged in the scalar count.

### Interpreting three fitted states

Each task uses the same three seeds across families. The wall-clock allocation is 90 seconds per macro fit and 45 seconds per continuity fit. The common supervision is a clipped correction of an observed initializer. A validation measure on fixed blocks chooses among exponentially averaged states. Where only contact data are available, validation measures the corresponding stress adjustment. The selection objective is a surrogate and can disagree with the final metric.

The fitting clock includes updates and timed selection checks. A discarded initialization update, graph preparation and the initial validation assessment precede it. The batch limit is 512 contiguous sites. The initial geometric state is prepared on the complete graph. Quadratic maps use the within-batch pair table for fitting. The full million-site update is a separate measurement on the training surface. It differentiates every site in the fitted correction map before applying a single Adam update. The initializer, hard routes and physical postprocessing have no trainable derivative in this objective.

The zero-correction comparison is essential because the measured ranges and physical initializer already constrain the answer. A small reduction in RMSD can coexist with a deterioration in contact F1. The fixed-state ablations measure the consequence of removing a term from the selected state. Retraining a reduced model would answer a different question.

## What the locked training trajectories show

The 126 selected states came from 4,020,173 updates over 1,639,971,285 site presentations, including repetitions. The retained optimization clocks summed to 9,717.52 seconds out of 9,720 seconds. The interrupted process during M2 and time outside the fitting clock are excluded. [Execution history](handoff.md) describes the guard stops.

A fit counts as improved if its selected validation loss was strictly less than its own initialization loss. The first two numeric columns cover all 18 fits per task. The other columns give medians across the three Θ-Net v4 states. Selection time is the elapsed time at the chosen checkpoint. The final ratio compares the last recorded validation check with the selected one. The validation statistic is the squared normalized displacement loss.

| Task | Improved | First check selected | Updates | Selection (s) | Selected / initial | Last / selected |
| --- | ---: | ---: | ---: | ---: | ---: | ---: |
| M1-Polymer | 1 | 18 | 76,655 | 0.101 | 1.0483 | 2.2199 |
| M1-AllAtom | 6 | 18 | 76,237 | 0.101 | 1.0010 | 2.1865 |
| M2 | 18 | 0 | 72,631 | 0.501 | 0.0968 | 2.5180 |
| M3 | 7 | 13 | 73,929 | 0.101 | 1.0068 | 1.8394 |
| M4 | 0 | 17 | 74,710 | 0.101 | 5.1849 | 29.3682 |
| R1 | 18 | 0 | 41,801 | 0.500 | 0.9349 | 1.1004 |
| R2 | 18 | 0 | 42,299 | 0.500 | 0.8537 | 1.7915 |

In total, 68 fits improved on initialization and 66 selected the first check. The initial weights were a diagnostic reference. Only updated weights were eligible for selection. This rule matters where even the first update interval was too long. On the surface, all 18 selected models had higher validation loss than their own initial state. The largest relative deterioration among the seven Θ-Net v4 tasks occurred on that scan.

The next table compares families on the same within-fit normalization. A value of one means that selection preserved the initialization loss. A ratio below one is favorable. The denominator varies across initializations. A smaller ratio alone does not establish a lower absolute error.

| Task | Dense Pairformer | Pairmixer | EGNN | EquivVec-Net | GeoLinFormer | Θ-Net v4 |
| --- | ---: | ---: | ---: | ---: | ---: | ---: |
| M1-Polymer | 1.1586 | 1.2919 | 1.0183 | 1.0360 | 1.2345 | 1.0483 |
| M1-AllAtom | 0.9955 | 1.0196 | 1.0001 | 1.0005 | 1.0332 | 1.0010 |
| M2 | 0.0369 | 0.0346 | 0.2576 | 0.2706 | 0.0362 | 0.0968 |
| M3 | 1.0355 | 1.0449 | 0.9563 | 0.9576 | 1.0241 | 1.0068 |
| M4 | 3.3285 | 10.3366 | 1.1565 | 1.1248 | 13.4917 | 5.1849 |
| R1 | 0.8826 | 0.8795 | 0.9130 | 0.9110 | 0.8841 | 0.9349 |
| R2 | 0.7495 | 0.7750 | 0.7829 | 0.7739 | 0.7528 | 0.8537 |

The redistribution of parameters removed the previous concentration in dictionaries. It did not prevent rapid specialization. The batch objective, the small number of independent sources, the geometric initializer and the shift in order between training and validation all remain possible contributors. The experiment cannot assign a causal fraction to each. In particular, increasing the number of vertices on one training surface does not increase the number of independent surfaces.

## Measurements on independent cases

### Full update on a measured surface

The three updates at 1,048,576 sites took 0.54244 s on average with a sample standard deviation of 0.01821 s. All 749,760 scalar gradients were nonzero for each state. The largest combined reading during these three updates was 2,226,880,512 bytes. The 42,532,864 active device bytes cover the native Metal buffers. They exclude the host-side observations, site fields, labels, output arrays and Adam state.

Counting the complete geometric preparation, view, label and state allocation brought the mean to 3.60168 s. The common preparation accounted for 2.18145 s. The measured EGNN update was 5.10 times as long on the update clock and 1.67 times as long on the inclusive clock. EquivVec-Net and GeoLinFormer took 5.75 and 5.86 times as long on the update clock. The corresponding inclusive ratios were 1.76 and 1.91. These measurements compare specific implementations. The native kernel and the array-based competitors have different execution costs. Timing cannot isolate an architectural cause.

The shared preparation for the full-update measurement includes creation of the complete chart. Some competitors do not use every chart component. The separate forward clocks in the results table deduct the chart construction time for competing operators. Acquisition from the original compressed file lies outside both clocks. The full step is a diagnostic on copies of fitted coefficients using fresh first and second moments. None of those updated weights enter the accuracy tables.

### Assembly geometry

The highest observed cross-split identity was 9 identical positions divided by the longer length of 41, or 21.95%. The pair came from 3WU2 and 7K00. All three fitted states preferred the proper orientation on each of the three held-out reconstruction cases. The polymer instance has 10,133 sites. The heavy-atom instances have 142,090 and 208,282 sites.

On the polymer instance Θ-Net v4 had the lowest three-seed mean RMSD among the feasible families, 3.56213 Å. The zero-correction result was 3.62332 Å. The change in interface F1 was only +0.00074, and the distance agreement fell slightly. The small difference from GeoLinFormer, about 0.008 Å, concerns a single assembly. A general ordering of the two methods would require more independent structures.

On the two heavy-atom instances GeoLinFormer had slightly lower RMSD. For 7K00 its advantage over Θ-Net v4 was 0.00056 Å. For 4V88 it was 0.00609 Å. Compared with zero correction, Θ-Net v4 reduced RMSD by 0.00557 Å and 0.01626 Å, respectively. Interface F1 fell slightly in both cases. The physical estimator already accounts for most of the measured reconstruction quality. The changes from the fitted correction are small relative to the absolute errors.

### Imaging agreement and contact recovery

The million-locus grid retained 184,893,610 contact records before reduction. It excluded 35,697,123 by genomic distance. In total 928,067 loci had positive retained support, leaving 71,933 without a direct surviving contact. For these latter bins the contour, surrounding signal and regularization matter particularly strongly. A measured reconstruction of the entire grid is different from direct imaging of every locus.

| Case | Loci | With support | Distinct probes | Scored pairs | Repeated observations of pairs |
| --- | ---: | ---: | ---: | ---: | ---: |
| Chromosome 2 | 242,194 | 226,021 | 80 | 3,160 | 7,964,100 |
| Chromosome 6 | 34,162 | 33,289 | 55 | 1,485 | 3,905,767 |
| Chromosome 8 | 14,514 | 14,161 | 48 | 1,128 | 2,874,799 |
| Genome | 1,000,000 | 928,067 | 1,041 | 25,624 | 64,598,988 |

Θ-Net v4 had the highest mean Spearman correlation among the feasible families in each of the four cases. The advantage over a zero learned correction was about 0.0015 on chromosome 2 and 0.0021 in the genome case. Whole-genome probe MAE was about 788 nm. The Spearman correlation of 0.7744 describes agreement in order. It is compatible with substantial scale error.

The loop statistic gives a different result. On chromosome 2, the predicted set contained one positive out of 2,064 calls and 280 true pixels. The conditional expectation was 0.278. The same count occurred for all four feasible families. There were no hits on chromosomes 6 and 8. The genome score averaged two thirds of a hit against a matched expectation of 3.315. This precision is insufficient for a claim of useful genome-wide loop recovery. A shared dependence of physical distance and contour separation can produce a high imaging correlation without recovering specific masked loops.

The chromosome 2 clash rate increased from 20.27% without the learned correction to 27.94% with it. The genome rate increased from 24.97% to 30.80%. The small rank-correlation gain therefore came with a deterioration in steric geometry. The case records preserve the separate outcomes. No weighted scalar combines them.

### Atomic supercells

At 262,144 atoms, the measured mean RMSD was 0.106504 Å. The zero-correction result was 0.106255 Å. The fitted correction slightly increased the coordinate and bond errors. Its integrated radial error fell from 0.43283 to 0.43007 Å. Among the feasible learned families, GeoLinFormer had the lowest mean RMSD at all four orders. EquivVec-Net had the lowest radial error at the largest three orders.

RMSD decreases with crop order in these measurements. The boundary fraction, realized displacement, local environment distribution and effective wavelength of the smooth perturbation all change with order. It would be unsafe to infer an intrinsic improvement from increasing graph size alone. The field statistic pools signed errors within spatial cells, allowing cancellation. The axial RMS column in the results table retains the unpooled fluctuation.

### Held-out surface geometry

The largest quotient mesh used 1,048,576 of the 3,609,600 measured dragon vertices and 2,107,574 retained triangles. The RMS radius of the reference was 59.107 scan units. The distance error covers all 549,755,289,600 unordered vertex pairs. A reference normal was defined at 1,048,372 vertices.

| Measured vertices | RMSD, zero correction | RMSD, fitted | dRMSD, zero correction | dRMSD, fitted | Mean fitted normal cosine |
| ---: | ---: | ---: | ---: | ---: | ---: |
| 32,768 | 0.57099 | 0.95203 | 0.36319 | 0.63533 | 0.97631 |
| 131,072 | 0.46612 | 0.54434 | 0.24506 | 0.35015 | 0.97123 |
| 524,288 | 0.43223 | 0.43163 | 0.21183 | 0.25694 | 0.95722 |
| 1,048,576 | 0.42195 | 0.42874 | 0.20441 | 0.25721 | 0.94715 |

On the largest mesh the three fitted states gave RMSD 0.42874 ± 0.00582 and dRMSD 0.25721 ± 0.00583 in scan units. The deviations are sample standard deviations across states. The correction raised mean normal cosine from 0.94620 to 0.94715 while increasing both distance errors. It improved RMSD at just one of the four orders. In particular, the coarse mesh gave a large error in spite of its high normal agreement. Accurate tangent directions can coexist with inaccurate distances across the surface.

EquivVec-Net had the lowest RMSD among the feasible learned families at all four orders. At the largest order it reached 0.42030 and had the highest normal cosine, 0.95316. EGNN had the smallest learned dRMSD there, 0.204675, close to the EquivVec-Net value of 0.204677. The difference is small compared with the between-state variation. The common zero-correction result was lower still.

The mean Θ-Net v4 forward time at the largest order was 3.4495 s. The learned operator itself took 0.1302 s. Decoding the observations took an additional 3.6848 s once per case. Scoring took a further 9.5069 s on average per fitted state. The measured combined maximum over the complete case was 2,838,954,120 bytes. These clocks separate acquisition, reconstruction and evaluation. The high cost of the quadratic distance score is independent of the complexity of the reconstruction algorithm.

### Continuity and removal of signed terms

The R1 evaluation contains 34 measurements of nine distinct chains with 45 to 52 sites. The fitted states at seeds 13, 29 and 53 had 6, 7 and 6 reflections, respectively. Their pooled proportion was 19/102, or 18.63%. The mean passed the registered 20% limit. Seed 29 alone reached 20.59%. The third release measured 65.69% on the same assignment.

| R1 estimator | Proper RMSD (Å) | Reflected (%) | Grouped hits per state |
| --- | ---: | ---: | ---: |
| Common geometry with zero learned displacement | 14.59070 | 17.65 | 0 |
| Θ-Net v4 with signed terms removed | 15.14281 | 26.47 | 0 |
| Θ-Net v4 with signed terms | 14.55830 | 18.63 | 0 |
| EGNN | 14.45661 | 17.65 | 0 |

At the same fitted weights the signed terms reduced RMSD by 0.58450 Å and the reflection proportion by 7.84 percentage points. The common geometry also uses the signed decision. It had fewer reflections than the fitted Θ-Net v4 estimator. The improvement over the preceding release therefore cannot be attributed entirely to the learned correction.

The largest effect of removing chirality was on the heavy-atom 7K00 assembly. All three unrestricted reconstructions preferred the wrong orientation. Proper RMSD rose from 2.70386 to 76.14127 Å. No such change of sign occurred on the other two M1 cases. Removing local pivots raised RMSD on the smallest surface by 0.00498 and lowered it by 0.00055 on the largest. Removing the signed spectral extension raised it by 0.00340 and 0.00050, respectively. The differences in the complete [paired comparisons](RESULTS_THETA_V4.md) vary by observable and order. These comparisons do not support a universal accuracy advantage for either spectral term.

R2 contains 500 distinct input graphs. Bond MAE was 0.006644 Å, below the registered 0.012 Å. The common estimator already achieved 0.006648 Å. Proper RMSD decreased from 1.38260 to 1.32761 Å. GeoLinFormer had the smallest mean RMSD, 1.29954 Å. The unrestricted alignment favored an inversion for 50.8% of the Θ-Net v4 estimates. Accurate local bond lengths provide little evidence of the global orientation.

## Additional checks after scoring

The following calculations use the completed predictions and original measurement definitions. They were motivated by the scores. They have no role in fitting, checkpoint selection or the registered thresholds. The main replay checks the underlying predictions and case tables. The computations below describe how to reproduce the additional summaries.

### How much of the imaging agreement follows contour distance?

For each pair in the imaging comparison let \(d\) denote the mean observed distance, \(r\) the distance between predicted probe centroids, and \(s\) the absolute difference of the two genomic bin midpoints in base pairs. Consider only pairs used in the original correlation. The independent measurement source contains 3,116,441 finite position records in 3,574 traces. The reader excluded 604,093 entries with empty position fields and two short records.

Assign average ranks for ties. Regress the ranks of \(d\) and of \(r\) separately on an intercept and the ranks of \(s\) by ordinary least squares. The partial rank correlation is the Pearson correlation of the two residuals. Calculate it independently in each fitted state and report the mean. As a check, recomputing the original rank correlations from the stored coordinates and interval centroids agreed within \(10^{-10}\).

| Case | Pairs | Predicted ρ | Contour ρ | Partial ρ |
| --- | ---: | ---: | ---: | ---: |
| Chromosome 2 | 3,160 | 0.81901 | 0.89659 | −0.04059 |
| Chromosome 6 | 1,485 | 0.73855 | 0.84944 | −0.03588 |
| Chromosome 8 | 1,128 | 0.79614 | 0.92097 | +0.05100 |
| Genome | 25,624 | 0.77438 | 0.84886 | +0.02472 |

The genome result pools pairs within chromosomes. Repeating the calculation separately on each of its 23 chromosomes gave median correlations 0.76436 for the reconstruction and 0.84696 for contour separation. The median partial correlation was 0.00703. Separation alone had higher correlation on 22 chromosomes. Chromosome 19 was the exception, with 0.50093 for the reconstruction and 0.50054 for separation over 528 pairs.

The contour comparison supplies a ranking without using any three-dimensional information. It cannot provide a spatial reconstruction. Its result limits the interpretation of the large unadjusted correlations. Removing a linear relation in rank space leaves possible nonlinear and chromosome-specific dependencies. Probe pairs share endpoints and traces. These calculations are descriptive and carry no independent-pair significance test.

### Where R1 contacts were lost

Group the references by identical observed input. A pair is positive if its span is at least 12 and the measured distance is below 8 Å in any member of its group. Order the eligible pairs by the fitted linear score before the endpoint and adjacency restrictions. The ranks below are one-based within the group. The last accepted rank gives the depth reached when filling the proposal set.

| Group in coordinate archive | Sites | References | Eligible pairs | Positives | Best positive rank | Proposals | Last accepted rank |
| ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| 1 | 45 | 1 | 488 | 0 | — | 6 | 6 |
| 2 | 52 | 5 | 723 | 7 | 79 | 7 | 11 |
| 3 | 52 | 9 | 670 | 0 | — | 7 | 11 |
| 4 | 50 | 2 | 593 | 3 | 309 | 7 | 9 |
| 5 | 48 | 7 | 536 | 1 | 56 | 6 | 6 |
| 6 | 49 | 3 | 550 | 1 | 32 | 7 | 8 |
| 7 | 50 | 5 | 598 | 0 | — | 7 | 8 |
| 8 | 50 | 1 | 598 | 0 | — | 7 | 7 |
| 9 | 49 | 1 | 616 | 2 | 14 | 7 | 7 |

| Step | Scope | Pair count | Reference positives present |
| --- | --- | ---: | ---: |
| Span restriction | Nine groups | 6,496 | 14 |
| Exclusion of strong secondary neighborhoods | Nine groups | 5,372 | 14 |
| Ranked and spaced proposals | Nine groups | 61 | 0 |
| Explicit proposals used by selected sheets | Three states of nine groups | 53 | 0 |
| Contacts measured in final coordinates | Three states of nine groups | 376 | 0 |

The first three rows precede the choice of a fitted displacement state. The fourth row counts uses of the same proposal across states. The last row is a new geometric measurement and can include pairs absent from the proposal set. Its call counts were 124, 125 and 127. Recomputing the group statistics from the full archives reproduced every saved count. The mean uniform expectation was 0.18583 hits per state. None of the six families recovered a positive.

All 14 positives survived the neighborhood exclusion. No positive scored high enough to enter the selected proposal sets. The closest reconstructed positive over the three states was 15.44 Å away and the median was 36.20 Å. The first loss occurred during proposal ranking, before the choice of sheet or orientation. Inverting a fixed reconstruction also preserves all distances. A better orientation decision alone cannot fix this failure.

### Sensitivity to the nine R1 groups

For each measurement first average the three state outcomes. Sum these averages within each group. Resample nine groups with replacement, keeping every measurement in a selected group. Divide the resampled sum by the resampled number of measurements. Use the same multiplicities for both members of a paired difference.

For multiplicities \(m_1,\ldots,m_9\) with sum nine, the probability is \(9!/(9^9\prod_g m_g!)\). Enumeration of the 24,310 possible multiplicity vectors accounts for all \(9^9\) ordered resamples. The bounds below are the first values whose cumulative probabilities reach 0.025 and 0.975.

| Measurement | Observed | Lower percentile | Upper percentile |
| --- | ---: | ---: | ---: |
| Reflection rate (%) | 18.63 | 0.00 | 54.17 |
| Reflection rate with signed terms removed (%) | 26.47 | 0.00 | 45.33 |
| Paired difference, full minus removed (percentage points) | −7.84 | −41.67 | +47.13 |
| RMSD (Å) | 14.558 | 13.102 | 17.180 |
| RMSD with signed terms removed (Å) | 15.143 | 13.645 | 17.401 |
| Paired difference, full minus removed (Å) | −0.585 | −1.894 | +1.367 |

Group 2 accounts for 15 of the 19 observed reflections across the three states. Both paired intervals include zero. Exact enumeration removes Monte Carlo error from these resampling percentiles. It does not resolve the uncertainty caused by observing only nine groups.

### Timing and reconstruction quality across cases

For each of the 15 macro-scale cases, compare the three-state mean forward time with the smallest corresponding time among the other feasible families. Define the time ratio as the competitor time divided by the Θ-Net v4 time. Exclude methods with failed table allocations. For a separate accuracy comparison, use proper RMSD on M1, M3 and M4 and imaging rank correlation on M2. A smaller RMSD or a larger correlation is favorable. These choices do not combine contact, bond or orientation scores.

| Task | Cases | Lowest forward time | Best accuracy among fitted families | Accuracy above zero correction | Median time ratio |
| --- | ---: | ---: | ---: | ---: | ---: |
| M1 | 3 | 3 | 1 | 3 | 1.090 |
| M2 | 4 | 4 | 4 | 4 | 1.072 |
| M3 | 4 | 4 | 0 | 2 | 1.586 |
| M4 | 4 | 4 | 0 | 1 | 1.190 |
| Combined | 15 | 15 | 5 | 10 | 1.155 |

All counts after the case column refer to Θ-Net v4. The median time ratio gives each case one vote. The observed ratios ranged from 1.027 on the polymer assembly to 1.717 on the 32,768-site atomic configuration. The nearest competitor by time was EGNN in 12 cases and EquivVec-Net in three. The native implementation and the array-based comparisons differ in execution strategy. The numbers characterize the measured implementations on this device. Shared source objects and nested crops rule out interpreting the counts as 15 independent trials.

## Conclusions

The real-data operator exceeds the old rank bound on the measured tangent submatrix and propagates gradients to all blocks at a million vertices. The measured rank remains a lower bound. Storage and arithmetic passed their registered checks. The millisecond cost of the learned operator is only one part of reconstruction time.

The strongest geometric evidence concerns the signed decision on one heavy-atom assembly. The R1 reflection mean also met its threshold, with substantial uncertainty across groups. The contact objective failed before sheet selection. The surface and atomic comparisons show small or adverse effects of fitting relative to the common geometric estimator. A future independent experiment could compare proposal ranking against contour-matched controls and include the unmodified initialization in validation selection. The present results retain the original protocol and every missed threshold.
