# Qutrit lock atlas

The atlas contains **755 Parseval frames across ten sampling regimes**, plus **100 points on four Grassmann geodesics**. The smallest fixed-POVM visibility estimate in the corpus was **0.7931284416**, at the two copies of the Hesse SIC, `R01-000` and `R02-000`. The archived exact Hesse value is **0.793128413857…**, the largest root of $72v^3-36v^2-18v+1=0$. The projective-simulability threshold of the five-label Flagged Tetrahedron is **0.79845220447136…**. [Hesse calculation](../tilted-planted/Tilted-planted.md) · [Flagged Tetrahedron calculation](../Master-ladder.md)

![Atlas overview showing empirical lower envelopes, visibility estimates and the geodesic support transitions](data/atlas_overview.png)

The dots in panel D mark the refined switches from four-label to three-label minimum support at $3/4$.

## Fixed-POVM visibility and the tangent lock

For $E_i=c_iP_i$, `v_true` uses the exact rank-pattern SDP description of the fixed POVM. The unrestricted leakage program varies the label masses and imposes $K_iM_iK_i\preceq (1-v)\operatorname{Tr}(M_i)K_i/3$, with $K_i=I-P_i$. For active label $i$, this is the two-dimensional eigenvalue identity $2\lambda_{\max}(K_iM_iK_i)/\operatorname{Tr}(M_i)=\bar s_i+\|b_i\|$. Fixed-POVM feasibility implies leakage feasibility on the same rays. The archived minimax reduction establishes equivalence of the **universal** fixed-POVM and leakage guarantees. Individual thresholds are computed separately. [Exact lock reduction](../qutrit-three-quarters-nullstellensatz/System.md) · [Exact SDP formulation and earlier calibration](../qutrit-disproof-hunt/Result.md)

The optimization formulations and the algebraic identities above are exact. Atlas visibility values, support resolutions and transition brackets come from floating-point computations. Visibility columns carry numerical bounds, residuals or statuses where the respective method supplies them. Missing fields represent unavailable or inapplicable values. A displayed minimum is the minimum of the finite entries.

## Lower envelopes and invariant ranking

The empirical report gives both target minima and the attaining frame IDs in every occupied scalar bin and in pairwise bins for the six highest-ranked geometric fields. Quantile cut points keep equal values together. It also reports Pearson and Spearman correlations with both targets, using pairwise complete rows and listing coverage and undefined cases. The ranking uses in-sample AUC for distinguishing the **31 corpus frames at or below $v_{\mathrm H}+1/2000$**, allowing small values, large values or distance to the Hesse value as the ordering. The group consists of `R01-000` through `R01-026` and `R02-000` through `R02-003`. [Empirical report](data/empirical_report.json)

| Rank | Invariant | AUC | Evaluated | Hard frames isolated by a pure threshold |
| ---: | --- | ---: | ---: | ---: |
| 1 | Estimated projective distance to Hesse | 1.00000 | 755 | 31 |
| 2 | Gurvits $Z_2$, absolute deviation from Hesse | 1.00000 | 647 | 31 |
| 3 | Maximum triple Gram determinant | 1.00000 | 755 | 31 |
| 4 | Gurvits $Z_1$, absolute deviation from Hesse | 0.99995 | 647 | 30 |
| 5 | Gurvits partition entropy $H_1$, absolute deviation from Hesse | 0.99743 | 647 | 15 |
| 6 | Bargmann phase coherence | 0.97728 | 755 | 0 |
| 7 | Mean Bargmann modulus | 0.96850 | 755 | 0 |
| 8 | Minimum projector Gram eigenvalue | 0.96850 | 755 | 0 |
| 9 | Reducing-line defect | 0.96821 | 755 | 0 |
| 10 | Maximum squared pair overlap | 0.96814 | 755 | 0 |

Maximum triple determinant is an exact algebraic invariant on every frame. The largest value in the hard cohort was **0.4004470743** at `R01-025`. The next determinant above that separating gap was **0.4048620903** at `R02-004`. Among the variables nominated in the brief, phase coherence ranked highest. Pair overlaps and $\kappa_K$ are insufficient to distinguish different points of the phased family. For example, `R02-029` has $\kappa_K=1$ to roundoff and visibility **0.8057639884**.

A separate joint-bin analysis scored **666 geometric pairs** by the hard-cohort rate estimated with one row held out and a fixed Beta$(1,19)$ prior. The highest AUC was **0.99188** for maximum projector Gram eigenvalue and Gurvits $Z_2$ across 647 rows. The best pair across all 755 rows was unweighted frame potential and near-zero triple count at **0.99171**, followed by Bargmann phase coherence and near-zero triple count at **0.99131**. The folds can share perturbations of the same seed frame, so these scores describe separation within the sampled families. [Joint ranks and bin minima](data/empirical_report.json#pair_ranking)

## Zero bias and support

At $3/4$, **all 755 corpus frames clear with at most four active labels** in the unrestricted leakage search. The minimum support resolved to three on 666 frames and four on 89. All 100 path points also resolve to three or four, with counts 87 and 13. No sampled frame forces all nine labels active. This is a weight-free feasibility result for the selected labels. The support counts concern the threshold $3/4$ and are separate from the active label count of an optimizer at the full lock visibility.

The four-label corpus cohort consists of 48 Hesse perturbation rows, all 30 phased SIC rows and 11 archived-landmark rows. It includes all 57 rows in the near-SIC condition stratum and 32 rows in the residual stratum. The count discriminates the low-visibility cohort with AUC 0.95994, while the same four-label count occurs outside that cohort. The smallest best-four visibility estimate was **0.781473376** at `R02-027`. The numerical bounds and winning subset labels for individual rows are available in the atlas. [Support census and envelopes](data/empirical_report.json#corpus_support)

The exact minimum support at $3/4$ on the Hesse SIC is **four**. Four equally weighted tilted bases on labels $0,3,5,8$ give an exact rational certificate at $39/50$. Every three-label subset fails at $3/4$ by the fidelity or projected-axis obstruction in the roadmap. [Exact witness replay](verify_hesse_support.py) · [Proof](Roadmap.md#exact-four-label-support-at-hesse)

Every joined-library zero-bias optimum cleared $3/4$ numerically. The corpus minimum was **0.7674234615** at `R03-042`, with numerical bracket $[0.7674234615,0.7674236101]$. Forcing zero bias reduced the visibility by a positive amount on **464 of 755** corpus frames according to the numerical brackets. On **421** frames the lower endpoint of the gap exceeded $10^{-5}$. The gap lower endpoint is the free library's lower estimate minus the zero-bias library's upper estimate. The largest point gaps were **0.02169914** at `R10-029`, **0.01427326** at `R10-024` and **0.01318250** at `R10-056`. The first of these is a five-outcome cone whose free and zero-bias estimates were 0.92954211 and 0.90784297. The empirical report lists all affected frame IDs and their gap brackets. [Zero-bias results by frame](data/empirical_report.json#corpus_zero_bias)

A separate feasibility sweep passed at **0.75001 on all 855 rows**, including the 100 path samples. The sweep solved the joined-library LP with zero-bias equations and replayed every returned solution. The largest unnormalized zero-bias residual was $1.51\times10^{-10}$ and the largest complement-eigenvalue violation at the tested threshold was $7.93\times10^{-11}$. The smallest replayed value on masses above $10^{-8}$ was 0.750009999247 at `R04-025`. [Feasibility and residuals](data/zero_bias_075_sweep.json)

For the exact Flagged Tetrahedron, the pair and polar-plus-pair libraries have the same leakage visibility with and without the zero-bias constraint. All three values equal $1-3r/[2(1+r)]=0.7674234614\ldots$, where $r=1-\sqrt{2/3}$. The attaining mixture balances the two tangent eigenvalues at each label. The two polar-only values are $0.7247448714\ldots$ with intended labels and $0.7478775383\ldots$ with arbitrary relabelling. [Exact library calculation](Flagged-zero-bias.md)

The exact Flagged Tetrahedron row `R03-042` has six retained polar bases and ten pair bases. At the perturbation scale $3\times10^{-4}$, all four formerly planar triples enter the polar library in `R03-043`, raising its polar count to ten. The joined zero-bias estimate there is **0.78947242**. This illustrates the change in restricted-library geometry at a singular frame.

## Geodesics

The paths use shortest Grassmann geodesics of Parseval isometries in $\operatorname{Gr}(3,9)$, horizontally lifted into the ray and weight data. The endpoint POVMs are defined up to a common unitary. Every sampled interior or endpoint after the common Hesse starting point had a higher fixed-POVM visibility estimate. The paths include decreasing steps farther from the Hesse endpoint.

| Path | Target | Minimum after $t=0$ | Endpoint $v_{\rm true}$ |
| --- | --- | --- | ---: |
| G1 | Flagged Tetrahedron split into nine labels | 0.795145 at `G1-01` | 0.798452 |
| G2 | Reducible $1+2$ | 0.795619 at `G2-01` | 1.000000 |
| G3 | Jointly real frame | 0.795060 at `G3-01` | 0.907222 |
| G4 | Two-pair collision | 0.795365 at `G4-01` | 0.838926 |

Every reported transition has a left and right sample ID and parameter. The 25-point grid brackets sampled changes. Some observables can change and return to the same state between samples. Bases extracted from a nonunique optimum can also change with the optimal decomposition returned by the solver. [Transition data](data/empirical_report.json#geodesic_transitions) · [Refined support brackets](data/geodesic_support_refinements.json)

Independent continuation tested 59 changes in optimizer support, basis pattern, or zero-bias gap. Both endpoint selections reproduced and ten refinement steps completed for **25** changes. On **32**, an intermediate state or solver tolerance limited the refinement. For **2**, the second solve selected a different endpoint state. The switch file preserves these distinctions and records the signed subintervals where available. [Optimizer switch refinements](data/geodesic_lock_refinements.json)

Each path has one observed switch from four-label to three-label minimum support at $3/4$. Continuation along the continuous paths brackets these switches numerically to width below $8\times10^{-8}$. The parameter midpoints are **0.11832281** (G1), **0.09636859** (G2), **0.14221545** (G3) and **0.11602239** (G4). [Signed brackets](data/geodesic_support_refinements.json)

| Path | Changes in active count at the full lock optimum | Zero-bias gap crossing $10^{-5}$ | Changes in $2+1$ mass above $10^{-4}$ |
| --- | ---: | ---: | ---: |
| G1 | 13 | 8 | 4 |
| G2 | 9 | 4 | 0 |
| G3 | 5 | 1 | 1 |
| G4 | 7 | 3 | 4 |

Three distinct labels dominate the basis mass on all 100 path samples. The largest $2+1$ mass fraction is **0.03352** at `G1-23`. The active counts and both basis pattern statistics describe the optimizer returned. The zero-bias penalty has a positive numerical lower endpoint on 48 path samples. The largest sampled penalty is **0.00522747** at `G1-20`, and the minimum zero-bias visibility is **0.76742346** at `G1-24`, the split Flagged Tetrahedron endpoint. [Sampled brackets and row IDs](data/empirical_report.json#geodesic_transitions)

## Eight-outcome search

Across **40 starts and controls** and **821 successful exact-formulation SDP evaluations**, the lowest estimate was **0.7984522050389461**, from complex random start 14. Its primal-dual objective gap was $8.4\times10^{-12}$ and its primal residual was $2.05\times10^{-9}$. The eight rays in the minimizer form four near-coincident flag labels and four near-tetrahedral labels. The estimate is within $6\times10^{-10}$ of the exact Flagged Tetrahedron value. The search found no resolved value in the open interval between the Hesse and Flagged Tetrahedron benchmarks. [Search census](data/n8_global_min_report.json) · [Best frame](data/n8_best.npz)

Proportional splitting and merging are classical postprocessings commuting with depolarization. An exact eight-label split therefore attains the Flagged Tetrahedron value and gives that upper bound on the infimum over eight-label POVMs. A global lower bound matching it remains open.

## Data and replay

- [Atlas CSV](data/atlas_50.csv) and [JSONL](data/atlas_50.jsonl)
- [Coverage of all 50 observable groups](data/coverage_50.json) and [methods](Methods.md)
- [Corpus arrays](data/corpus.npz) and [corpus frame metadata](data/corpus_meta.jsonl)
- [Geodesic arrays](data/geodesics.npz) and [geodesic metadata](data/geodesics_meta.jsonl)
- [Empirical envelopes and transition data](data/empirical_report.json)
- [Proof roadmap](Roadmap.md)

From this folder, run `.venv/bin/python analyze_atlas.py` to regenerate the empirical report from the atlas CSV. Run `.venv/bin/python verify_atlas.py --replay-archives` to check the extracted data and replay the archived landmarks.
