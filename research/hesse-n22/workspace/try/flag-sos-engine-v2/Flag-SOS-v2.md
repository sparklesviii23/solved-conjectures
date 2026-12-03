# Flag-SOS v2 and the unrestricted qutrit bound

The strongest unrestricted physical result in this directory is **v₃ ≥ 0.6707351564**. The gain over the supplied 0.67058554076 baseline is exactly 0.00014961564. It comes from combining the verified fixed Gram/recovery simulator with trace-ordered projective switches, retaining the actual pivot cost and accounting for the Parseval mass already on the pivot. The proof and its 65-leaf rational certificate are in **Recovery-and-polar.md**, **ordered_pivots.json** and **verify_recovery_v2.pyz**.

The finite Flag-SOS SDP gives its own polynomial-free and simulator-assisted bounds. The two proofs use different information about ordered weights. The inherited seven-coefficient simulator, its binary recovery, and its subsequent ranked-switch improvements are distinct results. In particular, entering the single normalized 7A inequality does not automatically reproduce the archived ranked proof.

| Exact result | Visibility |
|---|---:|
| Restored v1 polynomial-free dual | 0.602078202366829 |
| v2 polynomial-free dual | 0.63017095 |
| Final v2 SOS dual with the 7A simulator score | 0.6703986 |
| Final v2 relaxation has an exact feasible primal | 0.670399 |
| Physical ordered-switch and Gram/recovery proof | 0.6707351564 |

At 0.6703986 the exact dual has strict net margin greater than 6.61 × 10⁻⁹. At 0.670399, 0.6704 and 0.75 the checker verifies every final primal equality, PSD block and moment bound over the rationals. In particular, the final relaxation already admits a point below the independently proved physical floor. At 0.75 its weight-moment difference E[p₀p₁]−E[p₀]² is about 0.00501723, while two independent label draws from any single physical frame give zero. Its trace-squared factorization difference is about 0.122522. Such differences can occur when averaging different frames; they diagnose the failure to describe a single contact tuple. These pointwise feasibility checks do not require assuming that every visibility-dependent localizer is monotone.

## Exact replay

From an empty directory run

    python3 -IS "/absolute/path/to/verify_all_v2.pyz"

The portable archive contains the exact checker, model builders, physical proof inputs and primal/dual certificates. Use **verify_flag_sos_v2.py** alongside **model_v2.py** and **legacy_model.py** for individual files. Running the script with its default argument replays **certificate_v2.json**. The polynomial-free proof has its own file, **certificate_polynomial_free.json**. The largest proven bound uses **verify_recovery_v2.pyz**. The exact feasible primal files are tests of the finite relaxation.

**SOLVER.md** records the numerical bisections, stage sizes, timing and boundary diagnoses. The stage output folders hold each primal dump and the candidate separator. Close to the boundary some numerical feasibility classifications overlap rigorously infeasible values. Use the exact files to adjudicate those cases. The original v1 certificate replays at 0.602078202366829 with exact positive margin. Its six blocks of input strategies remain part of the combined hierarchy.

## Structural validation and scope

All 28 restored original fixtures passed their original suite. The expanded corpus contains those 28, 168 additional archived qutrit contacts and four named benchmarks or independent constructions, for 200 entries. At the final stage the maximum structural equality residual across that corpus was 1.50 × 10⁻¹⁵ and the smallest structural eigenvalue was −5.71 × 10⁻¹⁵. The rare-label stress fixtures use rational evaluations for ill-conditioned expressions. The contact tests are diagnostics alongside derivations of the constraints. Failure conditions are only required of a candidate for which the corresponding projective strategies fail.

At v=0.75 the exact Hesse polar calculation excludes the mixed-state Hesse assignment for any cost anisotropy. The isotropic Hesse moment assignment satisfies the model at 0.793129 in the fixture replay. Literal strict positive definiteness of every structural block is impossible there: s_i=1 identically gives the Gram vector s−1 zero norm. The exact polynomial polar envelope, adjugate lift, Cauchy–Binet normalization, trace-cubic identity and noise budgets are detailed in **Recovery-and-polar.md**. **TRACE-CONSTRAINTS.md** gives the additional strategy derivations, including the positive completion needed for the cost auxiliary and the distinction between the physical purity-hull theorem and its averaged consequences. The full existential hull witness and independent ternary dual are checked in their separate lifts; the production SDP includes their specified averaged consequences. The seven-coefficient simulator coefficients are fixed.

For the final truncation 521 moments support 145 equalities and 3,362 PSD conditions, including scalar inequalities. The interior-point binary-search probes took a median 130 ms on this host. The last stage saturates the selected pointwise scalar localizers over the eligible nonnegative products already in this finite monomial basis. Repeated tests on the exact earlier assignments identified excessive polar leakage, broken Parseval contractions, impossible weight correlations and violations of rank-two purity after multiplication by other moments. These motivated the successive constraints. Global visibility 0.75 remains open here.

## Exact stage replays

Each entry is a certified lower trial from that stage’s archived separator. The rational values and positive residual margins are in **exact_progression.json**. **replay_progression.py** reproduces them from the saved duals. The stronger final rationalization is reported in the summary table. A lower trial certifies one visibility; the exact optimum of each intermediate SDP was not determined.

| Stage | Exact certified trial |
|---|---:|
| base | 6083/10240 |
| 7a | 6864263/10240000 |
| 7b | 6864263/10240000 |
| 8 | 6864263/10240000 |
| boxes | 428413/640000 |
| cubic | 428413/640000 |
| full | 428413/640000 |
| combined-base | 793030227/1310720000 |
| combined-geometry | 25809909/40960000 |
| combined-full | 27458983/40960000 |
| combined-tight-geometry | 1651932657/2621440000 |
| combined-tight | 43934759/65536000 |
| combined-phase | 43934759/65536000 |
| combined-sym3 | 43934759/65536000 |
| combined-star | 43934759/65536000 |
| combined-final | 43934759/65536000 |
| combined-residual | 43934759/65536000 |
| combined-product | 109837863/163840000 |
| combined-polar-identity | 109837863/163840000 |
| combined-exact-polar-traces | 109837863/163840000 |
| combined-conditional-volume | 3514813547/5242880000 |
| combined-overlap-closure | 1757407739/2621440000 |
| combined-saturated-basis | 1757407739/2621440000 |

## Supplied originals

The complete supplied engine directory is stored at **../flag-sos-engine/**. **original-tests/** contains the separately supplied test_real_tuples.py and real_moments.json. The moments file inside the original engine is a different file and has been preserved alongside the engine. All supplied copies were checked against Downloads byte for byte.
