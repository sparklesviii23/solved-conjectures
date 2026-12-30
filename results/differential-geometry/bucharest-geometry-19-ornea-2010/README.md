# GEOMETRY-19: Conjecture 2

## Strict LCK nilmanifolds and the Lee direction

**Pomirleanu Vlad-Andrei** · **Partial result**

The proposed classification of compact locally conformally Kähler nilmanifolds must allow metrics that are not invariant under translations. A restriction on the Lee direction survives without invariance. The argument does not yet force the proposed Heisenberg covering in every case.

[Paper (PDF)](report/paper.pdf) · [Read online](report/paper.md) · [LaTeX source](report/paper.tex) · [Report files](report/)

[Original question](https://arxiv.org/abs/1002.3473) · [Bucharest reports](../../../research/bucharest-reports/README.md)

---

Source: Liviu Ornea, Misha Verbitsky, *A report on locally conformally Kähler manifolds* (2010), [arXiv:1002.3473](https://arxiv.org/abs/1002.3473). Field: Complex & Differential Geometry.

## Statement

Text as it appears in the source (copied from the PDF text layer; formulas can be imperfect):

> Every LCK compact nilmanifod is, up to covering, the product of the generalized Heisenberg group with S^1.

## Earlier result

Proved for left-invariant complex structures and ANY LCK metric (the open non-invariant-metric case): the Lee class has a left-invariant representative, a conformal change makes the Lee form invariant, and averaging the coefficients in a left-invariant frame over Gamma\G gives a left-invariant LCK metric; a self-contained proof of the invariant case (tr(J ad) = 0 on nilpotent algebras and a new trace identity force the Lee field central) gives (g, J) = (h_{2n-1} + R, J_st), the metric is Vaisman, G = H x R, and a finite cover is diffeomorphic to (Gamma_H\H) x S^1. As complex manifolds the exact product form can fail (a Kodaira surface with fibre lattice <1, sqrt2 - i>). Complex surfaces with any complex structure: a strict LCK metric forces G = H(1) x R (cited Kähler criterion and Hasegawa). Morse-Novikov cohomology of nilmanifolds vanishes for every J. Round 2 (independently checked; uses cited structure results): for ANY complex structure, a Vaisman metric forces G = H x R (via a quasi-regular deformation, a torus action and formality of compact Kähler manifolds), hence so does an LCK metric with potential, and so does any compact holomorphic symmetry group with a circle-subgroup orbit of non-zero Lee period (via the S^1-criterion of OV47-63); a strict LCK complex structure on T^2n (n >= 3) would have to be non-Kähler with no potential and no Vaisman metric. Open: strict LCK nilmanifolds of complex dimension >= 3 with no potential and no holomorphic symmetry with a Lee period (including whether T^2n, n >= 3, has a non-Kähler complex structure).

## Earlier verification

Run from this folder:

```bash
read answer.md; python -I check_model.py && python -I check_identity.py; answer_r2.md with check_r2.py
```

## Credit and reuse

If you build on this work, please credit Vlad-Andrei Pomirleanu and cite the result or the specific file you used. If you are unsure how to cite it or need different terms, [please get in touch][reuse-contact].

© 2026 **Vlad-Andrei Pomirleanu** · [MIT for code and formal proofs](../../../LICENSE) · [CC BY 4.0 for original text and figures][cc-by]

[reuse-contact]: https://github.com/sparklesviii23/solved-conjectures/issues/new
[cc-by]: https://creativecommons.org/licenses/by/4.0/

[↑ Solved Conjectures · The whole ledger](../../../README.md#ledger)
