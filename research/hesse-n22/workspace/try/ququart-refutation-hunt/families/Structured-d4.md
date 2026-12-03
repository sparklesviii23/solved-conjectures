# Structured ququart POVMs

The structured tests found irreducible extremal POVMs close to the flagged-Hesse threshold. Every exactly certified sample has a projective simulator above `0.78233002283305…`. The angle `.16` reweighted tetrahedron-plus-tetrahedron point has a rigorous lower bound `.78774`, strictly above its block-diagonal benchmark `.78558330492978…`. The tests also give exact exclusions for several continuous subfamilies. The remaining structured parameter spaces and the unrestricted ququart problem are open.

## Exact fixtures

Fourteen of the fifteen exact intervals lie entirely below `.790`. Each interval below bounds the threshold of a Gaussian-rational rank-one POVM constructed from the indicated structured sample. The rational effects are defined by a Cayley chart of a unitary completion of the Parseval isometry. The numerical samples and the exact Cayley surrogates are separate, nearby POVMs. The certificate establishes the bound for the exact surrogate.

| Frame | Outcomes | Angle | Trace parameter | Variant | Exact interval |
|---|---:|---:|---:|---:|---:|
| Coherently tilted Hesse flag | 10 | .02 | 0 | unsplit | [.7823340, .7823433] |
| Spread Hesse with split flag | 11 | .02 | 0 | 2 splits | [.7823484, .7823647] |
| Spread Hesse with split flag | 12 | .02 | 0 | 3 splits | [.7823529, .7823689] |
| Spread Hesse with split flag | 13 | .02 | 0 | 4 splits | [.7823578, .7823750] |
| Coherently tilted Hesse flag | 10 | .16 | −.15 | unsplit | [.7831400, .7837650] |
| Coherently tilted Hesse flag | 10 | .35 | 0 | unsplit | [.7842700, .7867524] |
| Spread Hesse with split flag | 11 | .16 | −.15 | 2 splits | [.7844800, .7852203] |
| Spread Hesse with split flag | 12 | .16 | −.15 | 3 splits | [.7849600, .7854632] |
| Spread Hesse with split flag | 13 | .16 | −.15 | 4 splits | [.7852800, .7858451] |
| Tetrahedron plus tetrahedron | 8 | .055 | 0 | 0 | [.7853300, .7858226] |
| Tetrahedron plus tetrahedron | 8 | .055 | 0 | 1 | [.7854900, .7857995] |
| Doubly flagged tetrahedron | 6 | .055 | 0 | 0 | [.7854600, .7858446] |
| Doubly flagged tetrahedron | 6 | .055 | 0 | 1 | [.7852600, .7858131] |
| Tetrahedron plus tetrahedron | 8 | .16 | .18 | 1 | [.7877400, .7889583] |
| Spread Hesse with split flag | 12 | .35 | 0 | 3 splits | [.7927900, .7952984] |

The verifier checks the rational projective mixture and the simulator for its exact residual. Its ceiling uses the analytical flagged-Hesse or tetrahedral landmark witness evaluated on the new effects. A witness's ceiling on all projective strategies is independent of the tested POVM. The target score is affine in the visibility, with positive slope. Outward rational intervals enclose the radicals and the crossing of that score with the certified ceiling. The relevant analytical roofs are the archived Hesse proof and the tetrahedral proof replayed during this hunt. [Hesse threshold](../../Exact-threshold.md) · [Tetrahedral ceilings](../cert/Calibration.md)

Each exact effect is the outer product of a nonzero row of a rational Parseval isometry. To certify irreducibility, the verifier connects outcomes whose rays have nonzero inner product. A Hermitian operator in the commutant acts as a scalar on each ray. The scalars agree on connected components, and a connected graph of spanning rays forces a scalar commutant. A nonzero rank-one effect also precludes an invariant antiunitary with square `−I`, since its action on a complex line would square to `+I`. Linear independence of the effects is checked by a full-rank minor modulo a prime, and proves extremality for these rank-one POVMs.

For the certified split-Hesse samples, the verifier also proves tuple Frobenius distance greater than `10⁻⁴` from every split of a common-unitary conjugate of flagged Hesse, allowing relabeling. A split of ten rays into more than ten nonzero effects has a pair of proportional effects. A common-unitary conjugation preserves the ray distances. If two effects of a certified sample were within `ε` of such a pair, their normalized projector distance would be at most `6ε/min_a tr(E_a)`. The exact normalized overlaps contradict this at `ε=10⁻⁴`. Zero outcomes in the comparison tuple are excluded by the trace test. For the unsplit 10-outcome samples, the sharp unit-trace flag in any reference tuple gives the bound `(1−max_a tr(E_a))/2` on the distance. These distances clear the stated certified local radii. The verifier also checks a strict exclusion radius around each exact surrogate. If its certified primal visibility is `b` and the requested visibility is `v=.782330023`, a sufficient radius in maximum effect operator norm is `(1−v/b) min_a tr(E_a)/(4(8v−1))`, by the residual argument below. It gives a finite separation check for those samples. [Ridge-local](../../Ridge-local.md) · [Independent splits](../../Independent-splits.md)

An additional `n=11` spread-Hesse sample with angle `.4`, trace parameter `.15`, and two flags has an exact simulator at `.7932`. Its rational frame is in `split-hesse-frame.json` and its primal certificate is in the audit directory. [Split-Hesse certificate](../cert/split-hesse-primal.json.gz)

## Exact continuous subfamilies

**Basiswise phases of the polytopes.** The twelve rays of the 24-cell (`D₄` root directions) partition into three ONBs. The groups of four correspond to the three perfect matchings of the four coordinates, taking the plus and minus ray on each matched pair. The 16-cell plus 8-cell compound gives the coordinate basis and the two cube-sign parity bases. The selected twelve golden rays of the 600-cell come in three exact ONBs shown by the integer-index selection in the verifier. Their orthogonality is replayed in `Q(√5)`. For any three unitary choices `U_b` and any probability vector `p_b`, use the PVM of basis `U_b B_b` with probability `p_b`, sending its outcomes to that group's four labels. This constructs the desired weighted POVM at visibility `1`. It includes all basiswise relative phase twists and trace reweightings built by the `variant=1` branch. The exact verifier checks connected unperturbed overlap graphs. Separate per-ray rotations of these ray sets destroy the basis partition and are covered by numerical screening.

**Convex bridges between benchmark copies.** Take either tetrahedral ququart landmark, a unitary conjugate of it, and a convex mixture on disjoint outcome groups. The outcome counts are 12 or 16. The landmark simulator at `.78558`, common-unitary invariance, and linear depolarization give a simulator for every point of the bridge, with unrestricted conjugating unitary. Generically all cross-copy overlaps are nonzero. This follows because the zero locus of each prescribed matrix element of a Haar unitary has measure zero, and there are finitely many pairs. The overlap graph then proves irreducibility. These mixtures admit a convex decomposition even when their outcome graph is connected.

**Coherent bridges near the tetrahedral landmarks.** Let `B` be a tetrahedral ququart benchmark, `b=.78558`, `u=1/4`, and `v=.785`. For a POVM `E=B+Δ`, set `λ=v/b` and

```text
R_a = (D_v(E_a) − λ D_b(B_a))/(1 − λ).
D_4(R_a) = tr(B_a) I/4 + D_(4v)(Δ_a)/(1 − λ).
```

Every POVM simulates at `u=1/4`. Refine to effects `t_a P_a` of rank one, sample `a` with probability `t_a/4`, and perform the binary PVM `{P_a,I−P_a}`. Output `a` on success and sample the same trace distribution on failure. The resulting labeled effects are `D_(1/4)(t_a P_a)`. Coarsening handles arbitrary ranks. Since `ΣD_4(R_a)=I`, `R` is simulable whenever all these inverse-depolarized effects are positive. The induced norm bound `‖D_(4v)(Δ_a)‖≤(8v−1)‖Δ_a‖` and the smallest original trace `1/2` ensure positivity for `max_a ‖Δ_a‖≤8·10⁻⁶`. The verifier checks the strict residual inequality using fractions. This domain includes one or two outcome-space Cayley-Givens rotations with tangents at most `10⁻⁶`, and arbitrary phases on those rotations. Each rotation changes the row frame by at most twice its tangent. Passing to outer products multiplies the displacement by at most two. Rotating one active ray of each qubit block against the other creates a connected overlap graph in the doubled-tetrahedron case. Using both flag rows against a tetrahedral ray does the same for the doubly flagged tetrahedron.

## Structured constructions and numerical screening

`structured_frames.py` uses positive scalar weights and inverse frame-operator whitening to satisfy completeness after each coherent ray rotation. Unequal weights are introduced before whitening, with final traces recorded in the logs. The two tetrahedral templates rotate selected individual rays or flags in different coordinate planes. The Hesse template moves top-space rays into the flag coordinate and separates up to four flag children with unequal weights. The flagged non-Hesse templates include a phased SIC, the six icosahedral lines, seven- and eight-ray real harmonic frames, and a ten-ray complex harmonic frame. All flagged non-Hesse probes use nonzero coupling.

The `A₅` orbit uses even permutations of the fifth-root character vector on the four-dimensional zero-sum representation, giving 12 rays. The `S₅` orbit uses the permutations of a two-subset vector, giving ten rays in the same representation. The nine-ray `C₃²⋊C₄` construction uses the four characters `±(1,0), ±(0,1)` with the order-four automorphism. The 16-ray two-qubit Pauli grid is sampled with unequal weights and individual coordinate twists. The eight near-equiangular sizes `7, 8, 9, 10, 11, 12, 13, 16` come from alternating projections toward Welch modulus and rank four, followed by twisting and reweighting. The logs give the achieved Welch RMS. The templates do not assume exact ETF existence for every requested size.

The unrestricted numerical oracle warms its column pool with polar orthogonalizations of four rays, polar orthogonalizations of three rays with each possible repeated label on the spare column, and the matching landmark's attaining seeds where available. `primal` is the numerical visibility supported by the current column pool. `support_estimate` measures the largest violating basis found by the separation routine in that pass. Further separation can find stronger bases. Both float columns are preliminary. The numerical one- and two-parameter sweeps use `angle` in radians and an exponential raw trace reweighting from `asymmetry`. `overlap_graph_connected` and `rank_of_effect_span` identify numerically irreducible and extremal frames. Cap and primal claims in the exact table were checked separately from this oracle.

The first four Hesse-derived witnesses with support estimates below `.785` had additional violating bases in the independent audit. The detected crossings for the split flags moved from `.784515690` to `.784516253` and from `.784994581` to `.784995300`. For the two unsplit flag points the detections moved from `.783357643` to `.783358202` and from `.784499502` to `.784501647`. The exact two-sided intervals are unaffected because they use the archived Hesse witness with its global roof. The independent audit also broke the two polished `.02` crossings by about `1.0×10⁻⁷` and `1.4×10⁻⁷`. The exact primal and dual brackets establish that these sampled points remain above flagged Hesse.

### Screen coverage

The 117 planned unrestricted evaluations completed, covering 36 bridge points, 58 symmetric-family points, and 23 representative points across all 23 family and outcome-count labels. Several unperturbed symmetric LPs were numerically degenerate in dual simplex. The resumed screens use HiGHS IPM without crossover, with their own iteration budgets. A separate stabilizer-moment LP at the unperturbed `A5` point gives a restricted-primal value of `.823389`. It averages the effect at an orbit representative over its five-cycle stabilizer, leaving four diagonal character components. The fourth component follows from trace normalization, so the moment LP uses the first three plus total mixture weight.

The table gives each listed family's lowest detected crossing in the nonzero individual-ray coupling grid and the matching restricted primal. For the three polytopes it gives the separate per-ray twist branch. Crossings above 1 signal a loose finite-search LP witness. The exact visibility stays in [0,1].

| Family | Outcomes | Angle | Trace parameter | Restricted primal | Detected crossing |
|---|---:|---:|---:|---:|---:|
| `A5` | 12 | 0.400 | 0.150 | 0.832459 | 0.840774 |
| `S5` | 10 | 0.400 | 0.150 | 0.894174 | 1.134601 |
| `C3xC3-C4` | 9 | 0.640 | -0.300 | 0.837526 | 0.886392 |
| `two-qubit-Pauli` | 16 | 0.400 | 0.150 | 0.875096 | 0.940464 |
| `24-cell-D4` | 12 | 0.400 | 0.150 | 0.894355 | 1.056237 |
| `16-cell-plus-8-cell` | 12 | 0.640 | -0.300 | 0.858634 | 0.901038 |
| `600-cell-subset` | 12 | 0.400 | 0.150 | 0.904163 | 1.146361 |
| `ETF-7` | 7 | 0.400 | 0.150 | 0.837635 | 0.924732 |
| `ETF-8` | 8 | 0.400 | 0.150 | 0.827440 | 0.860805 |
| `ETF-9` | 9 | 0.400 | 0.150 | 0.833503 | 0.856536 |
| `ETF-10` | 10 | 0.400 | 0.150 | 0.834343 | 0.861579 |
| `ETF-11` | 11 | 0.400 | 0.150 | 0.835978 | 0.855225 |
| `ETF-12` | 12 | 0.400 | 0.150 | 0.835172 | 0.845934 |
| `ETF-13` | 13 | 0.400 | 0.150 | 0.834592 | 0.846463 |
| `ETF-16` | 16 | 0.140 | 0.230 | 0.826686 | 0.829753 |
| `flag-icosahedron` | 8 | 0.400 | 0.150 | 0.839963 | 0.904575 |
| `flag-phase-sic` | 11 | 0.400 | 0.150 | 0.796628 | 0.797568 |
| `flag-real-7` | 9 | 0.400 | 0.150 | 0.901215 | 1.242331 |
| `flag-real-8` | 10 | 0.400 | 0.150 | 0.900366 | 1.327327 |
| `flag-complex-10` | 12 | 0.400 | 0.150 | 0.862484 | 0.921427 |


### Local polish

The local routine uses bounded two-parameter Nelder–Mead on the detected crossing. It then reruns the selected point with more oracle iterations and the preceding basis pool. This is finite numerical optimization on the family slices. The exact enclosures above give the rigorous comparisons. In particular some near-endpoint tetrahedral LP witnesses initially had wider gaps, and their detected-crossing ordering differed from the exact pointwise comparison. A tighter numeric gap at a polished point can therefore reflect improved separation.

| Family | Variant | Angle | Trace parameter | Re-evaluated primal | Detected crossing |
|---|---:|---:|---:|---:|---:|
| `tetra-plus-tetra` | 0 | 0.05500 | 0.10000 | 0.786122361 | 0.786122519 |
| `flag-phase-sic` | 11 | 0.400 | 0.150 | 0.796628 | 0.797568 |
| `doubly-flagged-tetra` | 0 | 0.05500 | 0.10000 | 0.786344085 | 0.786344272 |
| `tetra-plus-tetra` | 1 | 0.05500 | 0.10000 | 0.786152748 | 0.786152921 |
| `flag-hesse` | 2 | 0.02000 | 0.00000 | 0.782354598 | 0.782354787 |
| `doubly-flagged-tetra` | 1 | 0.09500 | 0.05000 | 0.785982343 | 0.785982539 |
| `flag-hesse` | 1 | 0.02000 | 0.00000 | 0.782335412 | 0.782335595 |
| `flag-hesse` | 3 | 0.02000 | 0.00000 | 0.782360633 | 0.782399868 |
| `flag-hesse` | 4 | 0.02000 | 0.00000 | 0.782367122 | 0.782367297 |

The polished Hesse points are parameter-boundary samples on their local search boxes. A focused n=12 replay at the same angle gave primal `.782360633` and detected crossing `.782399868`. The independent n=12 check reproduced its numerical ceiling within `3×10⁻¹²`. The focused replay completed the n=12 boundary check after the local run sampled the starting region. The 4-way split had a second, looser numerical pass on the same point, with restricted primal `.782325282` and detected crossing `.783059641`. A stronger run yielded `.782367122` and `.782367297`, with the latter increased by `1.38×10⁻⁷` in the independent audit. The exact interval for that point is `[.7823578, .7823750]`. The smallest non-Hesse detected crossing after polish came from the phased SIC at `.788025210`. In particular the unsplit and first split variants move toward the flagged limit on decreasing the angle. Their exact lower bounds still clear flagged Hesse, and their rational certificates give finite neighborhoods with strict clearance. The exact basin boundary remains open.

## Replay

From any directory, run with absolute paths to the scripts. The exact replay uses the standard library and assertions enabled.

```bash
python3 -BIS /absolute/path/to/families/verify_structure.py
python3 -BIS /absolute/path/to/families/certify_structured.py
```

`run_structured.py` uses Python with NumPy and SciPy, the adjacent oracle, explicit iteration budgets, and deterministic seed 55. The numerical scripts can be run with `uv run --with numpy --with scipy -- python -B`. For example, `run_structured.py bridge --output new-bridge.jsonl --iterations 18 --max-patterns 120 --restarts 1` executes the whole bridge grid. The screen logs record the numerical results, including open iteration-limit gaps. Basis snapshots are retained for the near-threshold and exact-certificate rows. The `certificate-*.jsonl` files contain the stricter feasibility probes used to generate the exact candidate fixtures. The compressed certificates include all simulator columns and the rational Cayley chart of each input frame. The global conjecture remains open.
