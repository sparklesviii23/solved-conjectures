# ALGEBRA-52: Conjecture 2.8

**Status: DISPROVED**

Source: Andreea I. Bordianu, Mircea Cimpoeaş, *Remarks on the Stanley depth and Hilbert depth of monomial ideals with linear quotients* (2021), [arXiv:2102.07196](https://arxiv.org/abs/2102.07196). Field: Commutative Algebra.

## Statement

Text as it appears in the source (copied from the PDF text layer; formulas can be imperfect):

> If I ⊂ S is a proper monomial ideal with linear quotients, then there exists i ∈ [n] such that depth(S/(I, x_i)) ≥ depth(S/I).

## Result

False. I = (x2x3x5, x1x2x3, x1x2x6, x1x2x5, x2x4x5, x1x4x6, x4x5x6, x1x3x4, x3x4x6, x3x5x6) ⊂ K[x1..x6] has linear quotients in this order, depth S/I = 3, and depth S/(I,x_i) = 2 for every i. Certified by the source's own combinatorial depth formula and by Singular.

## Files

* [`paper.pdf`](paper.pdf): the note with the full argument.
* [`paper.md`](paper.md): the same note in Markdown.
* [`paper.tex`](paper.tex): LaTeX source.
* [`code/`](code/): scripts for the computations.

## Replay

Run from this folder:

```bash
Singular -q code/cex.sing && Singular -q code/check_pd.sing
```
