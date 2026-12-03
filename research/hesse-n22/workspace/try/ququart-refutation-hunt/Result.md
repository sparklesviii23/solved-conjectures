# Ququart flagged-Hesse refutation hunt

**Global verdict, 30 November 2026.** No certified ququart POVM with projective-simulability threshold below the flagged-Hesse root was found. The universal conjecture remains open. The hunt established continuous exclusions on two irreducible coupling families, certified specific irreducible competitors on both sides of their thresholds, and exposed false signals from incomplete basis pools. All results use trace-preserving depolarization in the physical dimension and ordinary projective measurements there with classical randomization.

## Certified landscape

Let \(T=0.78233002283305\ldots\) be the flagged-Hesse threshold. Mix two effect columns through a two-dimensional unitary, keeping all other columns fixed. Up to block phase and relabeling, the physical mixing parameter is \(t=\tan(\theta/2)\in[0,\sqrt2-1]\).

| Starting POVM and moving columns | Certified conclusion |
|---|---|
| Flagged Hesse, one Hesse column and the flag | \(v^*(E_t)\ge T+t^2/25\) for \(10^{-4}\le t\le\sqrt2-1\). Each center has a ten-outcome neighborhood of radius \(t^2/540\) at \(T\) in maximum effect operator norm. |
| SIC₂ ⊕ SIC₂, one column from each tetrahedron | \(v^*(E_t)\ge0.7851\) for every angle, including the endpoints. Every labeled eight-outcome POVM within distance \(1/4000\) of the entire slice passes at \(T\). For \(t\ge0.01\), \(v^*(E_t)\ge0.78558330492978\ldots+t^2/40\), where the constant is the direct-sum threshold. |

Nonzero reduced angles in both rows give irreducible extremal POVMs. The guarantees also allow arbitrary relative complex phase and any symmetry-equivalent choice of the two rays. Independent classical splits of the centers inherit relative neighborhoods for any finite number of outputs. These are lower bounds on the threshold. They do not prove monotonicity of the threshold or locate the full multivariate basin boundary. The small gap between the archived local Hesse ball and the smallest new half-angle also remains open on the first slice.

Each proof begins with an explicit positive mixture of projective bases. The replay encloses the effect errors and corrects them exactly with binary projective strategies. On the connecting chords only two effects move and their errors are opposite, so the interpolation residual has commuting effects. The visibility surplus is quadratic in the mixing parameter; the interpolation error is bounded quadratically in the node spacing. There are 155 certified nonzero Hesse nodes and 97 nonzero tetrahedral nodes. [Proof, upper witnesses and neighborhoods](cert/Coherent-bridges.md) · [Exact replay code](cert/rotations_exact.py)

### Representative two-sided bounds

| Input | Outcomes | Lower bound | Upper bound |
|---|---:|---:|---:|
| Extremal rank-one Hesse rotation, \(t=10^{-4}\) | 10 | 0.7823300244 | 0.78233003 |
| Extremal rank-one Hesse rotation, \(t=1/40\) | 10 | 0.78242989 | 0.78270302 |
| Locally polished and rationalized coupled Hesse | 10 | 0.7823340 | 0.7823433 |
| Locally polished and rationalized split Hesse | 11 | 0.7823484 | 0.7823647 |
| Filtered irreducible mixed-rank extremals, three rank profiles | 8 | 0.785557 | 0.78570 |
| Polished four-way flag split, rationalized | 13 | 0.7823578 | 0.7823750 |
| Reweighted tetrahedron direct-sum bridge | 8 | 0.7877400 | 0.7889583 |

The first example was deliberately placed near Hesse. A narrow interval there does not establish a separate local minimum. The structured search produced 15 two-sided certificates for irreducible extremal rational surrogates and an additional split-Hesse lower certificate. All-basis ceilings transfer the archived sharp Hesse or tetrahedral witness, evaluating its score on the new POVM. Three further eight-outcome examples have genuine extremal profiles (2,1⁷), (2,2,1⁶), and (3,1⁷). Exact support independence and a scalar commutant are checked for each, with two-sided bounds [0.785557, 0.78570]. [Mixed-rank verification](search/mixed-exact/mixed_extremal.py)

Six mixed-rank irreducible branch mixtures also have exact two-sided bounds; their branch construction already gives the lower endpoint \(T\). [Structured fixtures and proofs](families/Structured-d4.md) · [Branch mixtures](cert/transport.py)

## Search and independent audit

The structured screen completed 117 planned unrestricted evaluations (36 bridge, 58 symmetric-family and 23 representative points) across 23 family or size labels in addition to the search described below. Exact-frame surrogates and exploratory float inputs are distinguished in the structured log.

The unrestricted oracle uses a finite primal LP, exact-form binary pricing, patternwise eigenvalue majorants and multistart basis optimization for three and four labels. The main and supplemental searches evaluated 176 parent proposals plus 12 accepted polish or witness-response steps. Unequal-weight inputs span label counts 6 through 16. Mixed-rank cases include single rank-two, double rank-two and single rank-three effects, with the extremality test and count restriction \(\sum r_i^2\le16\). Separate re-fits changed the witness as well as the POVM. A generic oracle stop after no detected cut is numerical evidence. Only the exact ceilings certify no missed basis. The primary log has a median run time of 2.68 seconds, spanning 0.13 to 55.77 seconds. This implementation does not deliver a general millisecond global oracle. Preliminary diagnostics preceded completion of the corrected calibration suite.

Two early pools put the doubly-flagged tetrahedron bridge and the direct-sum bridge at 0.776252629 and 0.781623207. Independent witnesses of failure of those finite-pool ceilings were found. Re-fitting with more actual projective columns raised their supported visibilities to 0.788260444 and 0.786869298. A later descent on the latter reached a restricted primal of 0.786760324. The audit stores ten exact rational breaking bases for violated ceilings, separately from the globally proved ceilings. [Unrestricted runs](search/Unconstrained-d4.md) · [Structured search](families/Structured-d4.md) · [False-positive audit](cert/Audit.md)

## Calibration and scope corrections

| Landmark | Dimension | Certified threshold or interval |
|---|---:|---:|
| Flagged Hesse | 4 | \(T\), root of the archived sextic |
| Tetrahedron with two sharp flags, with either separate or merged flag labels | 4 | 0.78558330492978… |
| SIC₂ ⊕ SIC₂ | 4 | 0.78558330492978… |
| Tetrahedron with one sharp flag | 3 | 0.79845220447136… |
| Ququart Weyl–Heisenberg SIC | 4 | [0.825489, 0.825496] |

The five-outcome tetrahedron with one rank-one flag is a qutrit POVM. The five-outcome ququart obtained by merging two flags has one rank-two effect. Its inherited primal and dual agree at the two-flag threshold. The ququart SIC interval has width seven parts in a million, with all 252 Weyl translation classes of four-column label multisets checked for the upper bound. The approximate numerical estimate is 0.82549282. [Calibration proofs](cert/Calibration.md) · [Original problem and SIC data](https://arxiv.org/html/2508.03652v2)

One scope distinction matters for the global verdict. The archived sharp flagged-Hesse witness theorem rules out those witnesses on all inputs. It leaves open other witnesses even for some uncoupled 1+3 inputs. The requested irreducible hunt was carried out as a search restriction. Likewise the rank-one dual-cost bound is 0.8348, while the quoted low-secondary-eigenvalue extension at 0.0142 proves \(4891823/6250000\), still above \(T\). Rank-one refinement and extremal decomposition suffice to reduce a global proof to at most 16 rank-one effects, but the search does not cover that continuum. [Witness theorem](../directional-selection/Result.md) · [Low-secondary cost proof](../directional-selection/Four-dimensional-pole.md) · [Outcome reduction](../Master-dual.md)

## Reproduction

Use assertions enabled and run the standalone verifier with its absolute path from any empty directory.

~~~sh
python3 -IS "/Users/vii/Projects/harness/proof-harness/hesse conjecture/try/ququart-refutation-hunt/verify_ququart_hunt.pyz"
~~~

The zipapp uses only the Python standard library. Its success certifies the statements defined by its proof notes and fixtures. Search histories and unclosed floating-point LPs are separately identified in the worker reports. [Standalone verifier](verify_ququart_hunt.pyz) · [Replay log](cert/standalone-replay.log)

Final empty-directory replay passed. Verifier SHA-256 is `0bec885fbf28d1e3274ff58273fffbba4bbd34c9838b1c1d65e88e7e91cd9df8`. All new deliverables are in this hunt folder.
