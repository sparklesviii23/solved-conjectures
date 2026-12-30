# WAVE2_UPB_ASE_UTCB_IFIN-24: Open direction 4 (concluding section)

## Complete first-order classification at a limiting double root

**Pomirleanu Vlad-Andrei** · **Proposed proof**

When two limiting equilibrium roots coincide, a first derivative alone may give little information about convergence. The argument follows the distance from a moving barrier and identifies the leading behavior under the stated assumptions on the coefficients.

[Paper (PDF)](report/paper.pdf) · [Read online](report/paper.md) · [LaTeX source](report/paper.tex) · [Report files](report/)

[Original question](https://arxiv.org/abs/2605.02831) · [Bucharest reports](../../../research/bucharest-reports/README.md)

---

Source: Dragos-Patru Covei, *Asymptotic Plateaus for Generalized Abel Equations with Financial Applications* (2026), [arXiv:2605.02831](https://arxiv.org/abs/2605.02831). Field: Analysis / PDE / Operator Algebras.

## Statement

Text as it appears in the source (copied from the PDF text layer; formulas can be imperfect):

> 4. Higher-degree double-root cases. A complete treatment of cases where the asymptotic equilibrium is a double root (such as the original Case 3 of the literature, leading to algebraic rather than exponential convergence) remains open; preliminary investigations suggest that a centre-manifold analysis is required.

## Earlier result

The literature double-root example y' = y³ − y² − y + x/(x+1), y(0) = 0, is settled: y → 1 with √(2(x+1))·(1 − y) → 1 (algebraic rate x^{−1/2}), by a trapping region and an explicit supersolution. The same argument covers simple variants; the general double-root theory stays open.

## Earlier files

* [`paper.pdf`](paper.pdf): the note with the full argument.
* [`paper.md`](paper.md): the same note in Markdown.
* [`paper.tex`](paper.tex): LaTeX source.
* [`code/`](code/): scripts for the computations.

## Earlier verification

Run from this folder:

```bash
python3 -I code/abel.py
```

## Credit and reuse

If you build on this work, please credit Vlad-Andrei Pomirleanu and cite the result or the specific file you used. If you are unsure how to cite it or need different terms, [please get in touch][reuse-contact].

© 2026 **Vlad-Andrei Pomirleanu** · [MIT for code and formal proofs](../../../LICENSE) · [CC BY 4.0 for original text and figures][cc-by]

[reuse-contact]: https://github.com/sparklesviii23/solved-conjectures/issues/new
[cc-by]: https://creativecommons.org/licenses/by/4.0/

[↑ Solved Conjectures · The whole ledger](../../../README.md#ledger)
