# OV47-116: Question 47.116

## Filtrability of torsion-free sheaves

**Pomirleanu Vlad-Andrei** · **Proposed proof**

A torsion-free sheaf may fail to be a vector bundle along a singular set. Passing to its reflexive hull makes a filtration available. Intersecting each stage with the original sheaf brings the filtration back while preserving the required ranks.

[Paper (PDF)](report/paper.pdf) · [Read online](report/paper.md) · [LaTeX source](report/paper.tex) · [Report files](report/)

[Original question](https://arxiv.org/abs/2208.07188) · [Bucharest reports](../../../research/bucharest-reports/README.md)

---

Source: Liviu Ornea, Misha Verbitsky, *Principles of Locally Conformally Kähler Geometry (v6), Chapter 47* (2024), [arXiv:2208.07188](https://arxiv.org/abs/2208.07188). Field: Complex & Differential Geometry.

## Statement

Text as it appears in the source (copied from the PDF text layer; formulas can be imperfect):

> Let H be a non-diagonal Hopf manifold, dimC H > 2. Is any torsion-free coherent sheaf over H filtrable? We expect that the answer is affirma- tive. Is this true when H is an arbitrary LCK manifold with potential, dimC H > 2? A holomorphic vector bundle over a quasi-regular Vaisman manifold is always fil- trable by [Ve7]. § 47.10         Foliations on LCK manifolds We are grateful to Jorge Vitório Pereira for a discussion that led us to the questions raised in this section. In [Dem5], J.-P. Demailly proved a general integrability theorem for holomor- phic distributions. Let L be a holomorphic line bundle on a complex manifold M , and Ω ∈ H 0 (Ωp (M ) ⊗ L−p ) a holomorphic p-form such that the sheaf D := {v ∈ T M | iv Ω = 0} has rank (n − p), that is, Ω is locally identified with a transversal holomorphic volume form of the holomorphic distribution D ⊂ T M . Assume that L is pseudo-effective, that is, admits a singular Hermitian metric with curvature equal to a positive, closed current. Suppose that M is compact and Kähler. Then the distribution D is integrable. Brunella’s theorem claims that the cotangent sheaf of a rank 1 foliation F ⊂ T M on a complex manifold is pseudo-effective, unless the closure of any leaf of F is a rational curve. Since strict LCK manifolds cannot be covered by compact families of rational curves (Corollary 37.5), Brunella’s theorem implies that a 1- dimensional holomorphic foliation on a strict LCK manifold has pseudoeffective cotangent sheaf. Conside

## Earlier result

Partial answer in the literature (no new result here). arXiv:2606.06072 (Ornea-Verbitsky, Jun 2026), abstract: "any reflexive coherent sheaf on M is filtrable" for any normal subvariety M of a Hopf manifold with dim M > 2. This covers non-diagonal Hopf manifolds and all compact LCK manifolds with potential of dim >= 3, but only for reflexive sheaves. The authors say the torsion-free case is open: "theoretically our results could be proven for some (or all) torsion-free sheaves.".

## Earlier verification

Run from this folder:

```bash
none (literature result)
```

## Credit and reuse

If you build on this work, please credit Vlad-Andrei Pomirleanu and cite the result or the specific file you used. If you are unsure how to cite it or need different terms, [please get in touch][reuse-contact].

© 2026 **Vlad-Andrei Pomirleanu** · [MIT for code and formal proofs](../../../LICENSE) · [CC BY 4.0 for original text and figures][cc-by]

[reuse-contact]: https://github.com/sparklesviii23/solved-conjectures/issues/new
[cc-by]: https://creativecommons.org/licenses/by/4.0/

[↑ Solved Conjectures · The whole ledger](../../../README.md#ledger)
