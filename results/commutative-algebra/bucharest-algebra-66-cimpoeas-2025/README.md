# ALGEBRA-66: Remark 3.12 (conjecture)

**Status: PARTIAL**

Source: Mircea Cimpoeaş, *On the Stanley length of monomial ideals* (2025), [arXiv:2507.17935](https://arxiv.org/abs/2507.17935). Field: Commutative Algebra.

## Statement

Text as it appears in the source (copied from the PDF text layer; formulas can be imperfect):

> Let d_i = deg(u_i), 1 ≤ i ≤ 3, and assume that d_1 ≤ d_2 ≤ d_3. According to Theorem 2.21 and Proposition 2.22, it follows that slength(I) ≤ min{d_1 + d_1 d_2, d_1 + d_2 + d_3} + 1. We can conjecture that slength(I) = min{d_1 + d_1 d_2, d_1 + d_2 + d_3} + 1. [I ⊂ S monomial ideal with G(I) = {u_1, u_2, u_3}]

## Result

Proved for all degrees d1 ≤ d2 ≤ d3 ≤ 5. The lower bound is a linear-programming dual certificate (rational weights on squarefree monomials of the polarized ideal, at most 1 on every interval, total equal to min{d1+d1d2, d1+d2+d3}+1), verified in exact arithmetic for each case; the upper bound is the source's. Open for d3 ≥ 6.

## Files

* [`paper.pdf`](paper.pdf): the note with the full argument.
* [`paper.md`](paper.md): the same note in Markdown.
* [`paper.tex`](paper.tex): LaTeX source.
* [`code/`](code/): scripts for the computations.

## Replay

Run from this folder:

```bash
cd code && python3 -I lp2.py 2 3 4
```
