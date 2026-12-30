# LOGIC_PHYSICS-1: Conjecture 5.1

## A local obstruction on the unit cube in dimension 30

**Pomirleanu Vlad-Andrei** · **Proposed counterexample**

A piecewise polynomial function on a cube need not admit the proposed description by formulas of many-valued logic. A local obstruction involving two symmetric matrices produces an example in dimension thirty. The obstruction persists when extra coordinates are added.

[Paper (PDF)](report/paper.pdf) · [Read online](report/paper.md) · [LaTeX source](report/paper.tex) · [Report files](report/)

[Original question](https://arxiv.org/abs/1410.5593) · [Bucharest reports](../../../research/bucharest-reports/README.md)

---

Source: Serafina Lapenta, Ioana Leuştean, *Towards understanding the Pierce-Birkhoff conjecture via MV-algebras* (2014), [arXiv:1410.5593](https://arxiv.org/abs/1410.5593). Field: Logic / Proof Mining / Optimization.

## Statement

Text as it appears in the source (copied from the PDF text layer; formulas can be imperfect):

> Conjecture 5.1. ISD(n)u = F Rn = P W P (n)u for any n ≥ 3.

## Earlier result

Conjecture 5.1 is half proved and the rest is reduced to a local Pierce-Birkhoff statement. Proved: FR_n = ISD(n)_u for every n (the source proves only ISD(n)_u in FR_n in PWP(n)_u and equality for n <= 2): sup-inf-of-polynomial functions are closed under products, via max(0,a)max(0,b) = max(0, min(ab, ab + (a+b)(1+a^2+b^2))); FR_n is not the piecewise-linear class, since its language has the product. So the conjecture is PWP(n)_u in ISD(n)_u, which follows from Pierce-Birkhoff in dimension n, is equivalent to a local Pierce-Birkhoff statement on compact sets, and passes from n to n-1; the conjecture in dimension n+1 gives Pierce-Birkhoff in dimension n up to a multiplier (1+|y|^2)^N. The polyhedral case holds in every dimension (a continuous function that is polynomial on the cells of a triangulation is a polynomial in the piecewise-linear hat functions), and so does the case where all interfaces lie in finitely many hyperplanes. Open: curved (semialgebraic) interfaces for n >= 3.

## Earlier verification

Run from this folder:

```bash
read answer.md; python -I check.py
```

## Credit and reuse

If you build on this work, please credit Vlad-Andrei Pomirleanu and cite the result or the specific file you used. If you are unsure how to cite it or need different terms, [please get in touch][reuse-contact].

© 2026 **Vlad-Andrei Pomirleanu** · [MIT for code and formal proofs](../../../LICENSE) · [CC BY 4.0 for original text and figures][cc-by]

[reuse-contact]: https://github.com/sparklesviii23/solved-conjectures/issues/new
[cc-by]: https://creativecommons.org/licenses/by/4.0/

[↑ Solved Conjectures · The whole ledger](../../../README.md#ledger)
