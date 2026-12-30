# WAVE2_IMAR-3: Conjecture 1.1

## A finite-component verification of the tautological hypothesis

**Pomirleanu Vlad-Andrei** · **Partial result**

The construction of operators on moduli spaces of sheaves requires compatible choices of auxiliary bundles. A common twist works across any fixed finite collection of components. Establishing all the required algebra relations on arbitrary smooth projective surfaces remains a separate problem.

[Paper (PDF)](report/paper.pdf) · [Read online](report/paper.md) · [LaTeX source](report/paper.tex) · [Report files](report/)

[Original question](https://arxiv.org/abs/1710.03217) · [Bucharest reports](../../../research/bucharest-reports/README.md)

---

Source: Andrei Neguţ, *W-algebras associated to surfaces* (2017), [arXiv:1710.03217](https://arxiv.org/abs/1710.03217). Field: Algebraic Geometry.

## Statement

Text as it appears in the source (copied from the PDF text layer; formulas can be imperfect):

> Conjecture 1.1. There exists an “action” of the double shuffle algebra: (1.6) A y KM

## Earlier result

Conjecture 1.1 is not proved in general; partial results (independently checked). The source proves it only under its Assumptions A, B and S; Assumption B forces K_S torsion-free, b_1 = 0, p_g = 0 and H^2 algebraic, so the source's method cannot reach abelian, K3, elliptic, Enriques or general-type surfaces with q > 0 or p_g > 0, and for rational S other than P^2 the local freeness of the T_c is left open there. Conditional new case: rank 1 on every smooth projective toric surface, T-equivariant and ordinary K-theory, any c_1, by localisation to the A^2 rank-1 case, which is cited from the source (the cubic relations for all n and the higher generators rest on it; levels k >= 3 still need a virtual-localisation argument). Proved for all n: the quadratic e-e and f-f relations from exact fixed-point formulas. Exact checks: the e-f relation (symbolic for n <= 2, rational points for n <= 4), all degree-2 shuffle relations for n <= 3 and degree-3 for n <= 2. Correction: an identity on p. 6 of the source has a misprinted final index; its middle expression equals (1-q1)(1-q2)E(0,1).

## Earlier verification

Run from this folder:

```bash
read answer.md; python -I verify.py (about 10 s)
```

## Credit and reuse

If you build on this work, please credit Vlad-Andrei Pomirleanu and cite the result or the specific file you used. If you are unsure how to cite it or need different terms, [please get in touch][reuse-contact].

© 2026 **Vlad-Andrei Pomirleanu** · [MIT for code and formal proofs](../../../LICENSE) · [CC BY 4.0 for original text and figures][cc-by]

[reuse-contact]: https://github.com/sparklesviii23/solved-conjectures/issues/new
[cc-by]: https://creativecommons.org/licenses/by/4.0/

[↑ Solved Conjectures · The whole ledger](../../../README.md#ledger)
