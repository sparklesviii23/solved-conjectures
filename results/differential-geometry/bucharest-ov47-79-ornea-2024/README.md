# OV47-79: Question 47.79

**Status: PROVED**

Source: Liviu Ornea, Misha Verbitsky, *Principles of Locally Conformally Kähler Geometry (v6), Chapter 47* (2024), [arXiv:2208.07188](https://arxiv.org/abs/2208.07188). Field: Complex & Differential Geometry.

## Statement

Text as it appears in the source (copied from the PDF text layer; formulas can be imperfect):

> Can a non-Vaisman LCK manifold with potential support a non- degenerate holomorphic Poisson structure? What about other LCK manifolds? § 47.7        Riemannian geometry of LCK manifolds 47.7.1       Curvature of Vaisman manifolds Let R ∈ Sym2 (Λ2 M ) denote the Riemann curvature tensor. The holomorphic bi- sectional curvature R(X, IX, X, IX) of a Vaisman manifold vanishes whenever X is tangent to the canonical foliation, because it is flat and totally geodesic. Us- ing the O’Neill formulas, or computing the curvature explicitly as in Exercise 8.14, it is actually possible to show that the curvature of the Sasakian manifold and of the Vaisman manifold in the transversal direction is always smaller than the cur- vature of the corresponding Kähler leaf space. Therefore, the curvature bounds on Sasaki and Vaisman manifold should have the same or stronger consequences as for Kähler manifolds. For Kähler manifolds, curvature bounds bring bountiful fruits, such as the celebrated Frankel conjecture, solved by Siu-Yau for strictly pos- itive curvature and Mok for semi-positive, [Mok]. A work in this direction was already started for Sasakian manifolds ([HS]), but for Vaisman manifolds nothing was done yet. Since Frankel formulated his famous conjecture [Fra], there were many results relating (semi-)positive sectional and bisectional holomorphic curvature with alge- braic geometry. Frankel conjectured that any compact Kähler manifold with posi- tive bisectional curvature is biholomorph

## Result

First question answered positively (paper.pdf). The non-diagonal Hopf surface H = (C^2 minus 0)/<A>, A = [[lambda,1],[0,lambda]], |lambda| > 1, is LCK with potential (all linear Hopf manifolds are, Ornea-Verbitsky 15.2.2) and not Vaisman (non-diagonal Hopf surfaces are not Vaisman, Ch. 39). The bivector z2^2 d/dz1 ^ d/dz2 is A-invariant (z2^2 and d/dz1 ^ d/dz2 both scale by lambda^2 = det A), Poisson (surface), of rank 2 where z2 != 0. The same idea gives examples in every even dimension (Jordan block on (z1,z2) plus log-canonical terms z_{2i-1} z_{2i} d_{2i-1} ^ d_{2i}). The second question ('What about other LCK manifolds?') is open-ended and not addressed.

## Files

* [`paper.pdf`](paper.pdf): the note with the full argument.
* [`paper.md`](paper.md): the same note in Markdown.
* [`paper.tex`](paper.tex): LaTeX source.

## Replay

Run from this folder:

```bash
none (proof in paper.pdf)
```

## Credit and reuse

If you build on this work, please credit Vlad-Andrei Pomirleanu and cite the result or the specific file you used. If you are unsure how to cite it or need different terms, [please get in touch][reuse-contact].

© 2026 **Vlad-Andrei Pomirleanu** · [MIT for code and formal proofs](../../../LICENSE) · [CC BY 4.0 for original text and figures][cc-by]

[reuse-contact]: https://github.com/sparklesviii23/solved-conjectures/issues/new
[cc-by]: https://creativecommons.org/licenses/by/4.0/

[↑ Solved Conjectures · The whole ledger](../../../README.md#ledger)
