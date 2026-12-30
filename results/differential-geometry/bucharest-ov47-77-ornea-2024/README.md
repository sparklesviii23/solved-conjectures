# OV47-77: Question 47.77

## Poisson tensors on quasi-regular Vaisman manifolds

**Pomirleanu Vlad-Andrei** · **Criterion and reduction**

A holomorphic Poisson tensor on a quasi-regular Vaisman manifold must satisfy compatibility conditions to descend to the base. Local equations give a test for descent. A separate example shows why the proposed weak Fano conclusion needs additional hypotheses.

[Paper (PDF)](report/paper.pdf) · [Read online](report/paper.md) · [LaTeX source](report/paper.tex) · [Report files](report/)

[Original question](https://arxiv.org/abs/2208.07188) · [Bucharest reports](../../../research/bucharest-reports/README.md)

---

Source: Liviu Ornea, Misha Verbitsky, *Principles of Locally Conformally Kähler Geometry (v6), Chapter 47* (2024), [arXiv:2208.07188](https://arxiv.org/abs/2208.07188). Field: Complex & Differential Geometry.

## Statement

Text as it appears in the source (copied from the PDF text layer; formulas can be imperfect):

> Let M be a compact LCK manifold. We are interested in the ex- istence of holomorphic Poisson structures that are of maximal rank somewhere of M . Such Poisson structures are called non-degenerate. Unlike the holomorphic symplectic LCK manifolds, that are in short supply (Exercise 31.39), the holomor- phic Poisson structures exist on (primary) Hopf surfaces ([Pym]). However, it is not clear which of the Hopf manifolds admit a non-degenerate Poisson structure in complex dimension > 2. 2n 1. The classical Hopf manifold Cλ Id\0 , |λ| > 1 admits a non-degenerate Pois- son structure i,j pi qj dpd i ∧ dqdj , where pi , qi are standard coordinates on P 2n C2n . Let H := C A\0 be a linear Hopf manifold, with A acting on C2n by a symplectic homothety. Will H be holomorphic Poisson? – 691 –                        version 6.0, December 5, 2024 47.                                                                       Open qestions 2. Let M be a quasi-regular Vaisman manifold equipped with a holomorphic Poisson structure, and X the space of leaves of its canonical foliation, that is a projective orbifold (Theorem 11.9). Denote by π : M −→ X the stan- dard projection. By Theorem 33.5, the Poisson bivector σ is Lee-invariant. This should imply that σ = π ∗ σ1 + ρ ∧ θ♯ , where σ1 is a holomorphic Poisson bivector on X, θ♯ the Lee field, and ρ ∈ T X a holomorphic vector field satisfying Lieρ σ1 = 0. Is this true? Can we classify quasi-regular Vais- man manifolds admitting non-degenerate holomo

## Earlier result

Part 1 answered positively, in a stronger form (paper.pdf): every linear Hopf manifold (C^m minus 0)/<A> carries a holomorphic Poisson structure of rank 2 floor(m/2) on a dense open set; in particular H = (C^{2n} minus 0)/<A> with A a symplectic homothety is non-degenerate holomorphic Poisson. Construction: put A in Jordan form A = J_1 + ... + J_r, take the commutative algebra C = C[J_1] + ... + C[J_r] (dimension m, contains A, has a cyclic vector), a basis B_1..B_m, and the pairwise commuting, A-invariant linear vector fields X_j(z) = B_j z; then pi = sum X_{2i-1} ^ X_{2i} is Poisson (wedge sums of commuting fields), A-invariant, and of maximal rank wherever z is cyclic for C. Part 2 (structure of Poisson bivectors on quasi-regular Vaisman manifolds, weak Fano leaf spaces) and non-linear Hopf manifolds are not addressed.

## Earlier files

* [`paper.pdf`](paper.pdf): the note with the full argument.
* [`paper.md`](paper.md): the same note in Markdown.
* [`paper.tex`](paper.tex): LaTeX source.
* [`code/`](code/): scripts for the computations.

## Earlier verification

Run from this folder:

```bash
cd code && python3 -I check.py
```

## Credit and reuse

If you build on this work, please credit Vlad-Andrei Pomirleanu and cite the result or the specific file you used. If you are unsure how to cite it or need different terms, [please get in touch][reuse-contact].

© 2026 **Vlad-Andrei Pomirleanu** · [MIT for code and formal proofs](../../../LICENSE) · [CC BY 4.0 for original text and figures][cc-by]

[reuse-contact]: https://github.com/sparklesviii23/solved-conjectures/issues/new
[cc-by]: https://creativecommons.org/licenses/by/4.0/

[↑ Solved Conjectures · The whole ledger](../../../README.md#ledger)
