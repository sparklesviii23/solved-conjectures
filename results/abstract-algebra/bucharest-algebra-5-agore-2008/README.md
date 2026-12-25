# ALGEBRA-5: Problem 3

## An all-characteristic criterion for equivalence of representation categories

**Pomirleanu Vlad-Andrei** · 25 December 2026 · **Criterion and reduction**

Two groups can have equivalent representation categories even when their multiplication tables look different. The proposed test asks whether a suitable part of a matrix algebra recovers the second group algebra. It works in arbitrary characteristic and specifies which structure the equivalence preserves.

[Paper (PDF)](report/paper.pdf) · [Read online](report/paper.md) · [LaTeX source](report/paper.tex) · [Report files](report/)

[Original question](https://arxiv.org/abs/0805.4077) · [Bucharest reports](../../../research/bucharest-reports/README.md)

---

Source: A. L. Agore, G. Militaru, *Crossed product of groups. Applications* (2008), [arXiv:0805.4077](https://arxiv.org/abs/0805.4077). Field: Algebra & Yang-Baxter.

## Statement

Text as it appears in the source (copied from the PDF text layer; formulas can be imperfect):

> Let (H, G, α, f) be a normalized crossed system. Give a necessary and sufficient condition for the category of representations of H#^f_α G to be equivalently to the category of representations of H × G.

## Earlier result

Statement note: in the PDF the problem compares Rep(H #_alpha^f G) with Rep(H^G), H^G = subgroup of G-invariants of H (the superscript was lost; the index text 'H x G' is a misreading). Answer for finite groups over an algebraically closed field k with char k not dividing |H||G|: k[E] and k[H^G] are semisimple, so Rep(E) and Rep(H^G) are equivalent as k-linear categories iff E = H #_alpha^f G and H^G have the same number of conjugacy classes (Wedderburn/Morita); they are equivalent as tensor categories iff G = 1 (a tensor equivalence preserves the Frobenius-Perron dimension |E| > |H| >= |H^G| when G != 1). Infinite groups and modular characteristic are not treated.

## Earlier verification

Run from this folder:

```bash
(argument only)
```
