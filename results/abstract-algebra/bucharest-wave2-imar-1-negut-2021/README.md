# WAVE2_IMAR-1: Conjecture 4.5

## The slope-zero character for arbitrary quivers

**Pomirleanu Vlad-Andrei** · **Proposed proof**

A quiver is a directed graph, and its Kac polynomials count certain indecomposable representations. The proposed proof connects those counts with the dimensions of the slope-zero part of a shuffle algebra. A comparison of two ways to compute the same ranks gives the predicted character formula.

[Paper (PDF)](report/paper.pdf) · [Read online](report/paper.md) · [LaTeX source](report/paper.tex) · [Report files](report/)

[Original question](https://arxiv.org/abs/2109.14517) · [Bucharest reports](../../../research/bucharest-reports/README.md)

---

Source: Andrei Neguţ, *Shuffle algebras for quivers and R-matrices* (2021), [arXiv:2109.14517](https://arxiv.org/abs/2109.14517). Field: Algebra & Yang-Baxter.

## Statement

Text as it appears in the source (copied from the PDF text layer; formulas can be imperfect):

> Conjecture 4.5. For any quiver Q, we have: (4.4) χB0 (z) = Exp [AQ (1, z)] In other words, B0 is isomorphic (as a graded vector space) to the symmetric alge-

## Earlier result

Conjecture 4.5 (chi_{B_0}(z) = Exp[A_Q(1,z)]) is proved for every quiver (loops and multiple arrows allowed) in every degree n with all entries 0 or 1 (both sides equal the number of forests of the underlying graph; max-flow/min-cut and deletion-contraction, no outside results), and in every degree with |n| <= 3 (closed forms, e.g. dim B_0|3e_i = 2g^2 + 1, using Hua's formula, cited from memory); it carries over to disjoint unions and opposite quivers. Computation: all 279 graded pieces computed for 16 quivers (Jordan to n = 8, 2-loop to 6, 3-loop to 5, two- and three-vertex quivers to (4,4) or (3,3)) agree with the conjecture; the computed dimensions are rigorous upper bounds and agree for random parameters modulo two independent primes. Note: the PDF text layer misprints the wheel condition (2.4); the page image gives z_ia = q z_jb / t_e = q z_ic. Open: |n| >= 4 in general.

## Earlier verification

Run from this folder:

```bash
read answer.md; see its replay section (b0.py, kac.py, compare.py)
```

## Credit and reuse

If you build on this work, please credit Vlad-Andrei Pomirleanu and cite the result or the specific file you used. If you are unsure how to cite it or need different terms, [please get in touch][reuse-contact].

© 2026 **Vlad-Andrei Pomirleanu** · [MIT for code and formal proofs](../../../LICENSE) · [CC BY 4.0 for original text and figures][cc-by]

[reuse-contact]: https://github.com/sparklesviii23/solved-conjectures/issues/new
[cc-by]: https://creativecommons.org/licenses/by/4.0/

[↑ Solved Conjectures · The whole ledger](../../../README.md#ledger)
