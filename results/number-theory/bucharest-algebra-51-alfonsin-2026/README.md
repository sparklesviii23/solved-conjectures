# ALGEBRA-51: Question 6.1

**Status: DISPROVED**

Source: Jorge L. Ramírez Alfonsín, Dumitru I. Stamate, *Matroid minors: M(K4), U_{d,2d}, F7 and F7** (2026), [arXiv:2611.39094](https://arxiv.org/abs/2611.39094). Field: Number Theory & Combinatorics.

## Statement

Text as it appears in the source (copied from the PDF text layer; formulas can be imperfect):

> Is it possible to identify a (pure) matroid from the set of values Δ_{B1,B2} for some or any pair of bases B1, B2 ?

## Result

No. Two non-isomorphic connected pure rank-3 matroids on 6 elements have identical Δ-profiles (same multiset of Δ-values for each |B1∖B2|). Exhaustive search: no such pair on ≤ 5 elements; on 6 elements three pairs, each containing a non-simple matroid. Whether simple matroids are determined stays open (no collision among the 9 + 23 simple rank-3 matroids on 6 and 7 points).

## Files

* [`paper.pdf`](paper.pdf): the note with the full argument.
* [`paper.md`](paper.md): the same note in Markdown.
* [`paper.tex`](paper.tex): LaTeX source.
* [`code/`](code/): scripts for the computations.

## Replay

Run from this folder:

```bash
python3 -I code/verify.py && python3 -I code/delta.py 6
```
