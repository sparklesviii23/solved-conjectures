# GEOMETRY-20: Conjecture 6.4

## Kodaira dimension in a smooth real family of compact Vaisman manifolds

**Pomirleanu Vlad-Andrei** · **Proposed proof**

Kodaira dimension measures the growth of spaces of canonical forms. The proposed argument shows why it stays constant in a smooth real family of compact Vaisman manifolds even when the metrics are chosen separately. It makes explicit where a recent theorem on logarithmic plurigenera is needed.

[Paper (PDF)](report/paper.pdf) · [Read online](report/paper.md) · [LaTeX source](report/paper.tex) · [Report files](report/)

[Original question](https://arxiv.org/abs/2301.01077) · [Bucharest reports](../../../research/bucharest-reports/README.md)

---

Source: Liviu Ornea, Misha Verbitsky, *Holomorphic tensors on Vaisman manifolds* (2023), [arXiv:2301.01077](https://arxiv.org/abs/2301.01077). Field: Complex & Differential Geometry.

## Statement

Text as it appears in the source (copied from the PDF text layer; formulas can be imperfect):

> Let M_t, t ∈ R, be a smooth family of compact Vaisman manifolds. Then the Kodaira dimension of M_t is constant.

## Earlier result

Conjecture 6.4 (Kodaira dimension constant in smooth families of Vaisman manifolds). Proved unconditionally for complex dimension n = 2, for fixed-cone families, and for families admitting a commuting good C*-action that can be taken free (Siu's invariance of plurigenera). For n >= 3 the proof (persistence of γ*-eigenvalues on the fixed Z-cover, a uniform good C*-action ρ_0, leaf-space orbifolds in one weighted projective space joined by discs in the Douady space) reduces the claim to (O'): constancy of the orbifold Kodaira dimension in locally trivial families of projective orbifolds with cyclic stabilisers and a faithful relatively ample line bundle. Conversely Conjecture 6.4 in dimension n implies (O') in dimension n−1, so for n >= 3 the conjecture is equivalent to (O'), which contains the Kodaira-dimension form of log-plurigenera invariance for standard-coefficient boundaries K + Σ(1−1/m_i)D_i. (O') is proved here when the central orbifold has a finite orbifold-étale cover by a manifold, or has only canonical quotient singularities and no boundary; in general κ can only jump upward, at countably many parameters. Side results: Conjecture 6.5 in the form Theorem 6.3 needs (C* inside the Zariski closure of the deck group) is false — Hopf surfaces diag(e^{-1}, e^{-(1+t)}) give leaf spaces P(q,p) with unbounded orbifold orders on every interval; Lemma A: any rational Reeb-type circle in a torus of holomorphic isometries computes κ(M) as the orbifold Kodaira dimension of its leaf space.

## Earlier verification

Run from this folder:

```bash
read proof_attempt.md, solve_65.md, closing_gaps.md, no_sklt.md
```

## Credit and reuse

If you build on this work, please credit Vlad-Andrei Pomirleanu and cite the result or the specific file you used. If you are unsure how to cite it or need different terms, [please get in touch][reuse-contact].

© 2026 **Vlad-Andrei Pomirleanu** · [MIT for code and formal proofs](../../../LICENSE) · [CC BY 4.0 for original text and figures][cc-by]

[reuse-contact]: https://github.com/sparklesviii23/solved-conjectures/issues/new
[cc-by]: https://creativecommons.org/licenses/by/4.0/

[↑ Solved Conjectures · The whole ledger](../../../README.md#ledger)
