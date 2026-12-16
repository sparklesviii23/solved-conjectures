# ALGEBRA-6: Problem 5

**Status: DISPROVED**

Source: A. L. Agore, G. Militaru, *Crossed product of groups. Applications* (2008), [arXiv:0805.4077](https://arxiv.org/abs/0805.4077). Field: Algebra & Yang-Baxter.

## Statement

Text as it appears in the source (copied from the PDF text layer; formulas can be imperfect):

> Let H and G be groups. Do the above functors F12, F23 or the inclusion functor i : E1(H, G) → E3(H, G) have right or left adjoints?

## Result

Negative answer in general: for H = G = Z_2 (two crossed systems, crossed products Z_2 x Z_2 and Z_4) none of F12, F23, i has a left or right adjoint (finite universal-arrow check over all hom-sets). For H = 1, G = Z_2, F12 and i have no adjoints while F23 is an isomorphism. Which (H,G) admit adjoints for F23 is not determined.

## Files

* [`paper.pdf`](paper.pdf): the note with the full argument.
* [`paper.md`](paper.md): the same note in Markdown.
* [`paper.tex`](paper.tex): LaTeX source.
* [`code/`](code/): scripts for the computations.

## Replay

Run from this folder:

```bash
python3 -I code/adj.py
```
