# ALGEBRA-49: Problem 4.6

**Status: PARTIAL**

Source: Jonathan Chappelon, Jorge L. Ramírez Alfonsín, Dumitru I. Stamate, *Numerical semigroup tree: type-representation* (2025), [arXiv:2507.15006](https://arxiv.org/abs/2507.15006). Field: Number Theory & Combinatorics.

## Statement

Text as it appears in the source (copied from the PDF text layer; formulas can be imperfect):

> Investigate the asymptotic behavior of ℓ(g)/n(g). More precisely, is it true that lim_{g→∞} ℓ(g)/n(g) exists? More ambitious, is it strictly less than 1/2 ?

## Result

Computed ℓ(g)/n(g) for all g ≤ 47: it increases from 0.3768 (g = 30) to 0.3806 (g = 47) with decreasing increments, consistent with a limit below 1/2. Evidence only, no proof.

## Files

* [`paper.pdf`](paper.pdf): the note with the full argument.
* [`paper.md`](paper.md): the same note in Markdown.
* [`paper.tex`](paper.tex): LaTeX source.
* [`code/`](code/): scripts for the computations.

## Replay

Run from this folder:

```bash
cd code && python3 -I agg.py 47 8
```
