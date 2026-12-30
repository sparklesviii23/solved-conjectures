# ALGEBRA-48: Conjecture 4.4

**Status: DISPROVED**

Source: Jonathan Chappelon, Jorge L. Ramírez Alfonsín, Dumitru I. Stamate, *Numerical semigroup tree: type-representation* (2025), [arXiv:2507.15006](https://arxiv.org/abs/2507.15006). Field: Number Theory & Combinatorics.

## Statement

Text as it appears in the source (copied from the PDF text layer; formulas can be imperfect):

> Let g ⩾ 2 be an integer such that g = 4q + r, 0 ⩽ r < 4, q ⩾ 0. If a numerical semigroup Λ of genus g is a leaf then t(Λ) ⩽ 2q − 1 if r = 0, 1; t(Λ) ⩽ 2q if r = 2; t(Λ) ⩽ 2q + 1 if r = 3.

## Result

False. ⟨25,26,28,30,31,38,39,…,48⟩ is a leaf of genus 33 (Frobenius number 49) with type 16 > 15. An enumeration of all numerical semigroups of genus ≤ 47 shows the bound holds for g ≤ 32 and fails for g ∈ {33,34,37,38,41,42,44,45,46}; at g = 45 a leaf has type 23 > g/2.

## Files

* [`paper.pdf`](paper.pdf): the note with the full argument.
* [`paper.md`](paper.md): the same note in Markdown.
* [`paper.tex`](paper.tex): LaTeX source.
* [`code/`](code/): scripts for the computations.

## Replay

Run from this folder:

```bash
python3 -I code/check_leaf.py && cd code && python3 -I agg.py 47 8
```
