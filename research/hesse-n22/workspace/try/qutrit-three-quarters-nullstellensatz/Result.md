# Unrestricted qutrit 3/4: exact system, two controls, one failed ansatz

**The unrestricted 3/4 conjecture is neither proved nor refuted here.** The certified lower bound stays at 35401/50000. This folder gives the exact counterexample system with a proof of its encoding, an exact control on each side, a reformulation of witness-independent certificates, and a specific certificate shape that fails.

Status labels: **exact** (rational arithmetic, replayed by `verify_three_quarters.pyz`), **proved** (hand proof in `System.md`), **float** (floating-point SDP or optimiser output).

## 1. The system (proved)

`System.md` states the real polynomial system at visibility `v` and proves that it has a real solution exactly when some finite complex qutrit POVM fails at `v`. The nine-label reduction of `../qutrit-four-mechanisms/track3/All-basis-formulation.md` was audited step by step and holds: complementary optimiser, unchanged separation (the new costs differ from `vW_i` by a common matrix of trace `−v tr Y`), at most nine non-zero labels at an extreme optimiser, padding with duplicated costs, and rescaling to margin one. Rank-deficient factors are allowed throughout.

Size (exact count): **7,257 real unknowns, 3,264 real quadratic equations**, hence 26,342,911 monomials of degree at most two. A dense degree-two moment matrix has that side length. The permutation group of the nine labels has order 362,880, which does not bring a dense relaxation within reach. No dense relaxation was allocated.

## 2. Controls (exact)

| Control | Visibility | Verdict | Constraints exercised |
|---|---|---|---|
| A: Hesse SIC, costs `A_i = I − P_i` | 4/5 | feasible, margin `δ = 1/100` | normalisation, complementarity, 9 constant assignments, 72 repeated-label pairs, 84 triples with explicit roofs `(H_T, d_T)` |
| B: all costs diagonal in one basis | 3/4 (and every `v < 1`) | infeasible, by an explicit identity `−1 = SOS + Σ q_j f_j` | diagonal normalisation, complementarity, all 729 labelled assignments of that one basis |

- **A.** Arithmetic is exact in `Q(√−3)`; positive semidefiniteness is checked by all seven principal minors. The largest roof trace is −0.013740150, against the exact value `1 + 2t_3 − 13/5 ≈ −0.013743`. Scaling the costs and roofs by 100 gives margin one; positive semidefinite slacks factor as `C C†`, so the polynomial system at 4/5 has a real solution. The factors themselves are irrational and are not exhibited.
- **B.** With `e_ir = x_ir²`, `a_ir = l_ir²`, weights `w_α = ∏_r x_{i_r r}²` and `g_r = Σ_i x_ir² − 1`, the identity is `−1 = [Σ_{i,r} (s_i/12) x_ir² + Σ_α w_α t_α²] − Σ_α w_α f_α − c + Σ_r q_r g_r`. It is verified as a polynomial identity for 2, 3 and 9 labels (783 variables at nine labels). It is the product-measure argument written as a real-Nullstellensatz certificate of degree eight.

## 3. Search for a short certificate

**Reformulation (proved, `System.md`).** If the multipliers on the assignment constraints do not depend on the costs, a certificate is a mixture `N` of labelled bases with bounded kernel leakage, `K_i N_i K_i ⪯ ((1−v)/3) tr(N_i) K_i` for each label. The universal statement at `v` is equivalent to every nine-label POVM having such a mixture. There is no marginal equation, and for rank-one effects the weights do not enter. For a single triple with its polar basis this is the archived criterion `min d_i² ≥ 11/12`.

**Ansatz tested (float): only the 84 polar bases of ray triples, intended labels, free non-negative weights.** It is a small second-order cone problem per frame (`leakage_ansatz.py`).

| Frame | Largest `v` the ansatz certifies |
|---|---:|
| Hesse | 0.79313 |
| Two-pair record frame | 0.86406 |
| Near-reducible leader | 0.93865 |
| Squared-law counterexample frame | 0.96902 |

Global minimisation over nine-ray contact frames with arbitrary weights (`leakage_floor.py`, 8 runs of 4,000 evaluations) ended between 0.75232 and 0.77265. Polishing the lowest (`leakage_polish.py`, 6 runs of 3,000 evaluations) reached **0.74725**, below 3/4. That frame has weights from 0.068 to 0.790 and one near-coincident pair (overlap 0.99843).

**This ansatz therefore fails at 3/4 (float).** It is a failure of the certificate shape only: the same weighted measurement has unrestricted threshold 0.82487 (float, full SDP of `../qutrit-disproof-hunt/full_sdp.py`). The frame is saved as `leakage_low_frame.npy`. The failure was not certified exactly.

Not attempted: the pair-cost leakage identity of `../qutrit-075-direct/coupling/Coupling.md` and the five-ray rank inequality of `../qutrit-star-joint-0715/obstruction/Obstruction.md` were read but not built into a multiplier search. A sparse Nullstellensatz search beyond the leakage ansatz was not run.

## 4. Verdict

Open. The strongest exact intermediate results here are the encoding theorem with its two controls.

The specific missing implication: **every nine-ray contact frame admits a leakage-feasible mixture of labelled bases at 3/4.** Polar bases of triples with intended labels are not enough near a collision with very unequal weights; the mixture must also use repeated-label assignments or non-polar bases there. Whether polar triples plus the 72 repeated-label patterns suffice was not tested.

The margin-one normalisation leaves the costs unbounded, so no degree bound for a general certificate is available from compactness.

## Replay

~~~sh
python3 -IS verify_three_quarters.pyz
~~~

Runs both controls and the size count from the bundled `hesse_four_fifths.json`. `propose_hesse.py` regenerates the roofs (NumPy, CVXPY, Clarabel). Float logs: `leakage_floor.log`, `leakage_polish.log`, `leakage_floor.json`, `leakage_polish.json`.

---

# Follow-up: the leakage ansatz with relabelling (float)

`leakage_relabel.py` lets every column of every library basis report any of the nine labels, so repeated-label patterns are included. Feasibility at a fixed `v` is a linear program with nine second-order cone constraints; the value is found by bisection. Nothing below is certified.

| Frame | Polar triples, intended labels | Polar triples, relabelled | Plus 36 pair bases | Pair bases only |
|---|---:|---:|---:|---:|
| Hesse | 0.79313 | 0.79312 | 0.79312 | 0.68301 |
| Frame where the intended-label ansatz failed | 0.74725 | 0.80176 | 0.81856 | 0.79950 |
| Two-pair record | 0.86406 | 0.87434 | 0.89342 | 0.86437 |

Global minimisation over nine-ray contact frames with arbitrary weights (`relabel_floor.py`, 2,000 evaluations per run):

| Library | Start | Minimum | Minus `t_3` |
|---|---|---:|---:|
| polar triples | earlier low frame | 0.77991 | −1.3e-02 |
| polar triples | ansatz-failing frame | 0.78030 | −1.3e-02 |
| polar triples | random | 0.79320 | +6.9e-05 |
| polar triples | Hesse | 0.79688 | +3.7e-03 |
| triples + pairs | earlier low frame | 0.79469 | +1.6e-03 |
| triples + pairs | ansatz-failing frame | 0.79684 | +3.7e-03 |
| triples + pairs | Hesse | 0.80044 | +7.3e-03 |
| triples + pairs | random | 0.81106 | +1.8e-02 |

Polishing the lowest triples-only frame (`relabel_polish.py`, 6 runs of 1,500 evaluations) reached **0.77354**; the six runs ended between 0.77354 and 0.77642. That frame (`relabel_low_frame.npy`) has weights from 0.122 to 0.787 and a near-coincident pair (overlap 0.99619). With pair bases added the same frame gives 0.80569.

What this shows, and does not:

- Relabelled polar triples stayed above 3/4 in every run, lowest 0.77354, a margin of about 0.024. The runs were still descending slowly, so this is not a floor.
- Relabelled polar triples go below `t_3`, so that library alone cannot give Hesse extremality.
- With the 36 pair bases added no run went below `t_3` (lowest 0.79469, unconverged, four runs).
- The triples + pairs minimiser was not polished.

**Sharpened target.** By the proposition in `System.md`, the unrestricted 3/4 theorem would follow from:

> for every set of at most nine rays whose projectors have the identity in their cone, some mixture of the polar bases of ray triples, with arbitrary labels on the columns, has kernel leakage at most 1/12 at every label.

This has no marginal equations and no dependence on the weights. It is a statement about nine rays and 84 explicit bases. It is unproved, and the evidence for it is twelve optimiser runs.
