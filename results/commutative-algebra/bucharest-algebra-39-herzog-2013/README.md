# ALGEBRA-39: Conjecture 2.1

**Status: PARTIAL**

Source: Jürgen Herzog, Dumitru I. Stamate, *On the defining equations of the tangent cone of a numerical semigroup ring* (2013), [arXiv:1308.4644](https://arxiv.org/abs/1308.4644). Field: Commutative Algebra.

## Statement

Text as it appears in the source (copied from the PDF text layer; formulas can be imperfect):

> If H is a numerical semigroup, then µ(I_H^*) ≤ binom(wd(H)+1, 2). If µ(H) ≥ 2, then equality holds if and only if there exist integers w, k ≥ 1 such that H = ⟨kw + 1, kw + 2, . . . , (k + 1)w + 1⟩.

## Result

Conjecture 2.1 checked for all 5741 numerical semigroups of width ≤ 8 with smallest generator ≤ 31 (Singular): no counterexample; equality in Conjecture 2.1 exactly on the predicted family. The source checked width ≤ 5. Evidence only, not a proof.

## Files

* [`paper.pdf`](paper.pdf): the note with the full argument.
* [`paper.md`](paper.md): the same note in Markdown.
* [`paper.tex`](paper.tex): LaTeX source.
* [`code/`](code/): scripts for the computations.

## Replay

Run from this folder:

```bash
cd code && python3 -I run39.py 8 30
```
