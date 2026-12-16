# WAVE2_UPB_ASE_UTCB_IFIN-24: Open direction 4 (concluding section)

**Status: PARTIAL**

Source: Dragos-Patru Covei, *Asymptotic Plateaus for Generalized Abel Equations with Financial Applications* (2026), [arXiv:2605.02831](https://arxiv.org/abs/2605.02831). Field: Analysis / PDE / Operator Algebras.

## Statement

Text as it appears in the source (copied from the PDF text layer; formulas can be imperfect):

> 4. Higher-degree double-root cases. A complete treatment of cases where the asymptotic equilibrium is a double root (such as the original Case 3 of the literature, leading to algebraic rather than exponential convergence) remains open; preliminary investigations suggest that a centre-manifold analysis is required.

## Result

The literature double-root example y' = y³ − y² − y + x/(x+1), y(0) = 0, is settled: y → 1 with √(2(x+1))·(1 − y) → 1 (algebraic rate x^{−1/2}), by a trapping region and an explicit supersolution. The same argument covers simple variants; the general double-root theory stays open.

## Files

* [`paper.pdf`](paper.pdf): the note with the full argument.
* [`paper.md`](paper.md): the same note in Markdown.
* [`paper.tex`](paper.tex): LaTeX source.
* [`code/`](code/): scripts for the computations.

## Replay

Run from this folder:

```bash
python3 -I code/abel.py
```
