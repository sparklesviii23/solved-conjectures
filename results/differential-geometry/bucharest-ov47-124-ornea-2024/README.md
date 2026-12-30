# OV47-124: Question 47.124

## Compact Hopf leaves and the two possible spaces of closure

**Pomirleanu Vlad-Andrei** · **Proposed proof**

A smooth holomorphic line foliation on a Hopf manifold has a compact leaf. Singularities introduce a separate question, since removing singular points can destroy compactness of a leaf closure. An example shows exactly why the space in which the closure is taken matters.

[Paper (PDF)](report/paper.pdf) · [Read online](report/paper.md) · [LaTeX source](report/paper.tex) · [Report files](report/)

[Original question](https://arxiv.org/abs/2208.07188) · [Bucharest reports](../../../research/bucharest-reports/README.md)

---

Source: Liviu Ornea, Misha Verbitsky, *Principles of Locally Conformally Kähler Geometry (v6), Chapter 47* (2024), [arXiv:2208.07188](https://arxiv.org/abs/2208.07188). Field: Complex & Differential Geometry.

## Statement

Text as it appears in the source (copied from the PDF text layer; formulas can be imperfect):

> Using the Baum–Bott theorem, it is not hard to deduce that any smooth rank 1 holomorphic foliation S on a classical Hopf manifold has a compact leaf (Exercise 27.25). Is the same true for all Hopf manifolds? Suppose that S is a rank 1 foliation on a Hopf manifold, not necessarily smooth. Will it follow that S has a leaf with compact closure?

## Earlier result

First question answered for all Hopf manifolds (paper.pdf; new for non-diagonal and non-linear contractions in dimension >= 3; non-linear case via the Poincare-Dulac normal form, which commutes with the semisimple part and is weighted-homogeneous): every smooth 1-dimensional holomorphic foliation on (C^n minus 0)/<A>, A linear contraction, n >= 3, has a compact (elliptic) leaf. Proof: the foliation lifts to a field V with A V(z) = c V(Az). If V(0) != 0 the leaf through 0 closes up. Otherwise V is a polynomial, quasi-homogeneous for a positive C*-action rho in the Zariski closure of <A>. A Chern-number computation on the weighted projective space P(w), c_{n-1}(T P(w)(delta)) = (prod(w_i+delta) - prod w_i)/delta, which is never 0 under the axis condition, forces V to be parallel to the Euler field somewhere. Borel's fixed point theorem then gives an A-periodic rho-orbit, i.e. a compact leaf. n = 2 is Mall's classification, n >= 3 diagonal is Correa-Fernandez-Perez-Ferreira (arXiv:1502.00834). Not covered: secondary (finite-quotient) Hopf manifolds and the second question (singular foliations, leaves with compact closure).

## Earlier files

* [`paper.pdf`](paper.pdf): the note with the full argument.
* [`paper.md`](paper.md): the same note in Markdown.
* [`paper.tex`](paper.tex): LaTeX source.
* [`code/`](code/): scripts for the computations.

## Earlier verification

Run from this folder:

```bash
python3 code/chern.py
```

## Credit and reuse

If you build on this work, please credit Vlad-Andrei Pomirleanu and cite the result or the specific file you used. If you are unsure how to cite it or need different terms, [please get in touch][reuse-contact].

© 2026 **Vlad-Andrei Pomirleanu** · [MIT for code and formal proofs](../../../LICENSE) · [CC BY 4.0 for original text and figures][cc-by]

[reuse-contact]: https://github.com/sparklesviii23/solved-conjectures/issues/new
[cc-by]: https://creativecommons.org/licenses/by/4.0/

[↑ Solved Conjectures · The whole ledger](../../../README.md#ledger)
