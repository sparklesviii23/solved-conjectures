# OV47-130: Question 47.130

## Every regular holomorphic line foliation has a compact leaf

**Pomirleanu Vlad-Andrei** · **Proposed proof**

A holomorphic line foliation decomposes a manifold into complex curves. A tangency condition singles out an invariant set where a fixed-point argument can be applied. This produces a compact leaf for the regular foliations considered here.

[Paper (PDF)](report/paper.pdf) · [Read online](report/paper.md) · [LaTeX source](report/paper.tex) · [Report files](report/)

[Original question](https://arxiv.org/abs/2208.07188) · [Bucharest reports](../../../research/bucharest-reports/README.md)

---

Source: Liviu Ornea, Misha Verbitsky, *Principles of Locally Conformally Kähler Geometry (v6), Chapter 47* (2024), [arXiv:2208.07188](https://arxiv.org/abs/2208.07188). Field: Complex & Differential Geometry.

## Statement

Text as it appears in the source (copied from the PDF text layer; formulas can be imperfect):

> Consider a smooth 1-dimensional holomorphic foliation on a compact Vaisman manifold M . The canonical foliation on M always has at least dimC M compact leaves by Corollary 36.5. The logarithmic foliation is by con- struction induced from a foliation on the ambient Hopf manifold H ⊃ M ; from this it is possible to see that it has at least one compact leaf. On the other hand, the OT manifold has many 1-dimensional foliations without compact leaves. Con- sider a Heisenberg type Vaisman manifold, obtained as the total space of T 2 -bundle π : M −→ X over an abelian manifold X,15 dimC X > 1. Choose an irrational 1-dimensional foliation RX on X that is invariant under the parallel transport. Clearly, this foliation has no compact leaves. Then R := {v ∈ T M | Dπ(v) ∈ RX } is a 2-dimensional holomorphic foliation that has no compact leaves. Can a Vaisman manifold admit a smooth 1-dimensional holomorphic foliation without any compact leaves? What about LCK with potential? Can a Hopf manifold admit a smooth 1-dimensional holomorphic foliation without any compact leaves? (See also Question 47.124). § 47.12         Flat affine structures on LCK manifolds Many important examples of LCK manifolds come equipped with a flat, torsion- free connection preserving the complex structure. Manifolds with a flat, torsion- free connection preserving the complex structure are called complex flat affine manifolds (see also Definition 27.33). A flat affine manifold is called complete if it can be obtain

## Earlier result

Hopf part answered for Hopf manifolds: no (primary) Hopf manifold admits a smooth 1-dimensional holomorphic foliation without compact leaves (see OV47-124/paper.pdf for n >= 3; Mall for surfaces). The Vaisman and LCK-with-potential parts remain open.

## Earlier verification

Run from this folder:

```bash
none (the computation is in the OV47-124 folder: python3 code/chern.py)
```

## Credit and reuse

If you build on this work, please credit Vlad-Andrei Pomirleanu and cite the result or the specific file you used. If you are unsure how to cite it or need different terms, [please get in touch][reuse-contact].

© 2026 **Vlad-Andrei Pomirleanu** · [MIT for code and formal proofs](../../../LICENSE) · [CC BY 4.0 for original text and figures][cc-by]

[reuse-contact]: https://github.com/sparklesviii23/solved-conjectures/issues/new
[cc-by]: https://creativecommons.org/licenses/by/4.0/

[↑ Solved Conjectures · The whole ledger](../../../README.md#ledger)
