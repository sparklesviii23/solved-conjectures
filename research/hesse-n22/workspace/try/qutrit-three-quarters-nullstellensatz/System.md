# The exact counterexample system at visibility v

Throughout, `D_v(E) = vE + (1−v) tr(E) I/3`, a *labelled basis* is an orthonormal basis of `C³` with a label in `{1,…,9}` on each column, and its *score* on Hermitian `B_1,…,B_9` is `Σ_columns ⟨q|B_label(q)|q⟩`.

## Unknowns and equations

Complex `3×3` matrices `X_i`, `L_i` (`i = 1,…,9`); for each of the 84 label triples `T` a Hermitian `H_T` and reals `d_Ti` (`i ∈ T`); slack factors. Put

`E_i = X_i X_i†`, `A_i = L_i L_i†`, `s_i = tr A_i`, `B_i = (1−v) s_i I/3 − A_i`.

| Tag | Equation | Count |
|---|---|---|
| (N) | `Σ_i E_i = I` | 1 Hermitian |
| (C) | `L_i† X_i = 0` | 9 complex `3×3` |
| (K) | `v s_i − 1 = σ_i²` | 9 |
| (P) | `v s_i I + B_i − B_j − I = C_ij C_ij†` for `i ≠ j` | 72 Hermitian |
| (T) | `H_T + d_Ti I − B_i = C_Ti C_Ti†` (`i ∈ T`), `Σ_{i∈T} d_Ti = 0`, `−tr H_T − 1 = τ_T²` | 252 Hermitian, 84 + 84 scalar |

Splitting into real and imaginary parts gives real polynomial equations of degree two with rational coefficients (for rational `v`). `verify_three_quarters.py` counts **7,257 real unknowns and 3,264 real equations**. At `v = 3/4`, `B_i = s_i I/12 − A_i`.

## Theorem (encoding)

For rational `0 < v < 1` the following are equivalent.

1. Some finite complex qutrit POVM `F` has `D_v(F)` not projectively simulable.
2. The system has a real solution.

**(2 ⇒ 1).** `E` is a POVM by (N). By (C), `A_i E_i = L_i (L_i† X_i) X_i† = 0`, so `tr(A_i E_i) = 0`. The score of `D_v(E)` is
`Σ_i [(1−v) s_i tr(E_i)/3 − v tr(A_i E_i) − (1−v) tr(E_i) s_i/3] = −v Σ_i tr(A_i E_i) = 0`.
Every labelled basis scores at most `−1`:

- labels `(i,i,i)`: the score is `tr B_i = −v s_i ≤ −1` by (K);
- labels `(i,i,j)` with the `j` column on a unit vector `q`: the score is `−v s_i + ⟨q|B_j − B_i|q⟩ ≤ −1` by (P);
- distinct labels `T` with column projectors `Q_i`: `Σ_i tr(B_i Q_i) ≤ Σ_i tr((H_T + d_Ti I) Q_i) = tr H_T + Σ_i d_Ti = tr H_T ≤ −1` by (T).

Scores are linear, so every mixture of labelled bases with relabelling scores at most `−1 < 0`. Hence `D_v(E)` is not simulable.

**(1 ⇒ 2).** Let `F` have `n` labels and separate `D_v(F)` from the compact convex set of simulable `n`-label measurements by Hermitian `W_i`: every simulable `N` has `Σ tr(W_i N_i) < Σ tr(W_i D_v(F)_i)`.

*Complementary optimiser.* Maximise `Σ_i tr(W_i D_v(G)_i) = Σ_i tr(D_v(W_i) G_i)` over `n`-label POVMs `G`; take an extreme optimiser `E`. The dual is `min tr Y` subject to `Y ⪰ D_v(W_i)`; both are strictly feasible, so the optimum is attained with equal values and `A_i := Y − D_v(W_i) ⪰ 0` satisfies `Σ_i tr(A_i E_i) = 0`.

*Same separation.* `tr A_i = tr Y − tr W_i`, so `B_i = vW_i + M` with `M = (1−v) tr(Y) I/3 − Y`, `tr M = −v tr Y`. For a simulable `N`: `Σ tr(B_i N_i) = v[Σ tr(W_i N_i) − tr Y] < 0`, because `Σ tr(W_i N_i) < Σ tr(W_i D_v(F)_i) ≤ tr Y`.

*Nine labels.* An extreme POVM has `Σ_i rank(E_i)² ≤ 9`, so at most nine labels are non-zero. Delete the others: fewer assignments remain, each still negative. If fewer than nine remain, add labels with `E = 0` and a copy of an existing cost; any assignment using a copy has the score of an assignment already covered.

*Margin one.* Labelled bases form a compact set, so their scores are at most `−δ` for some `δ > 0`. Replace `A` by `A/δ`. This rescaling is why no trace normalisation of the costs is imposed.

*Factors.* `A_i, E_i ⪰ 0` with `Σ tr(A_i E_i) = 0` gives `A_i E_i = 0` for each `i`, so their ranges are orthogonal; `X_i = E_i^{1/2}`, `L_i = A_i^{1/2}` satisfy (N) and (C). Rank-deficient `X_i`, `L_i` are allowed, including zero.

*Slacks.* (K) is the constant assignment. (P) is the statement for all unit `q` shown above, i.e. a positive semidefinite matrix, which factors as `C C†`. For (T): by the qutrit characterisation of three unit-trace effects summing to `I` as mixtures of labelled bases, `max {Σ_{i∈T} tr(B_i Q_i) : Q_i ⪰ 0, tr Q_i = 1, Σ Q_i = I} ≤ −1`. This SDP is strictly feasible at `Q_i = I/3` and its dual `min {tr H + Σ d_i : H + d_i I ⪰ B_i}` is strictly feasible, so the dual optimum is attained. Replace `H` by `H + (Σ d_i/3) I` and `d_i` by `d_i − Σ d_j/3` to get `Σ d_i = 0` with `tr H ≤ −1`. ∎

## Scaling caveat

With margin one the costs are unbounded: instances whose best labelled basis scores `−δ` have `‖A‖ ∼ 1/δ`. The real variety is not compact and the system is not Archimedean, so no degree bound for a Nullstellensatz certificate follows from compactness. The normalised form in `../qutrit-four-mechanisms/track3/All-basis-formulation.md` (`Σ s_i = 1`, variable `δ ≥ 0`, strict inequality `δ > v Σ tr(A_i E_i)`) is bounded, at the price of one strict bilinear inequality.

## Witness-independent multipliers are leakage conditions

Let `K_i` be the projector onto `ker E_i`. For a mixture `N` of labelled bases (with `N_i` the summed projectors carrying label `i`) call `N` *leakage-feasible for `E` at `v`* when

`K_i N_i K_i ⪯ ((1−v)/3) tr(N_i) K_i` for every `i`.

**Proposition.** `D_v(F)` is projectively simulable for every finite qutrit POVM `F` if and only if every nine-label POVM `E` has a leakage-feasible mixture at `v`.

*Proof.* If `D_v(E)` is simulable, `N = D_v(E)` is leakage-feasible with equality. Conversely, suppose some `F` fails. The encoding theorem gives `E` and costs `A_i ⪰ 0` with `A_i E_i = 0`, hence `A_i = K_i A_i K_i`, such that every labelled basis has negative score. For a leakage-feasible `N` for this `E`,
`Σ_i tr(B_i N_i) = Σ_i [(1−v) s_i tr(N_i)/3 − tr(A_i K_i N_i K_i)] ≥ 0`,
so some labelled basis in the mixture has non-negative score, a contradiction. ∎

Three remarks.

- The costs `A_i` range independently over the positive matrices supported on `ker E_i`, so the condition is exactly what a certificate `−1 = SOS + Σ_b λ_b(E)·(score_b + 1 + slack_b²) + …` with multipliers `λ_b` independent of the costs needs.
- No marginal equation appears, and for rank-one `E_i = c_i P_i` the weights `c_i` do not appear at all: only the rays matter, subject to `I` lying in the cone of the `P_i`.
- The condition is *not* a formula for the threshold of a fixed `E`: in the proof the costs are complementary to the optimiser `E`, not to the original `F`. Only the universal statement is equivalent.

For one triple with its polar basis and intended labels, the condition reads `1 − |⟨u_i,ψ_i⟩|² ≤ (1−v)/3`, i.e. `min_i d_i² ≥ 11/12` at `v = 3/4`: the archived single-triple criterion.
