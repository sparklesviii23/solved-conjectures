# ALGEBRA-46: Conjecture 4.2

**Status: PARTIAL**

Source: Jonathan Chappelon, Jorge L. Ramírez Alfonsín, Dumitru I. Stamate, *Numerical semigroup tree: type-representation* (2025), [arXiv:2507.15006](https://arxiv.org/abs/2507.15006). Field: Number Theory & Combinatorics.

## Statement

Text as it appears in the source (copied from the PDF text layer; formulas can be imperfect):

> Let 1 ⩽ t ⩽ g be integers. Then, the sequence n(g, 1), n(g, 2), . . . , n(g, g) is unimodal.

## Result

Unimodality of n(g,1),…,n(g,g) verified for all g ≤ 47 (the source checked g ≤ 33), by an enumeration of about 6·10^10 numerical semigroups. No proof.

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
