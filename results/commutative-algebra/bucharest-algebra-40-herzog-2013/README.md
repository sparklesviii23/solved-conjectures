# ALGEBRA-40: Conjecture 2.4

**Status: PARTIAL**

Source: Jürgen Herzog, Dumitru I. Stamate, *On the defining equations of the tangent cone of a numerical semigroup ring* (2013), [arXiv:1308.4644](https://arxiv.org/abs/1308.4644). Field: Commutative Algebra.

## Statement

Text as it appears in the source (copied from the PDF text layer; formulas can be imperfect):

> Let H be a numerical semigroup. Then µ(I_H^*) ≤ µ(I_{H̃}^*). [H̃ = interval completion of H as defined in the paper; tilde lost in PDF text]

## Result

Conjecture 2.4 checked for all 5741 numerical semigroups of width ≤ 8 with smallest generator ≤ 31 (Singular): no counterexample; equality in Conjecture 2.1 exactly on the predicted family. The source checked width ≤ 5. Evidence only, not a proof.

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
