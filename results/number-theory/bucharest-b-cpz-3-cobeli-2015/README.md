# B-CPZ-3: Conjecture 3

**Status: PARTIAL**

Source: Cristian Cobeli, Mihai Prunescu, Alexandru Zaharescu, *A growth model based on the arithmetic Z-game* (2015), [arXiv:1511.04315](https://arxiv.org/abs/1511.04315). Field: Number Theory & Combinatorics.

## Statement

Text as it appears in the source (copied from the PDF text layer; formulas can be imperfect):

> For any integer g ≥ 0, we have: W_{N*}(2g+1) = 2g+1 if 2g+1 is square free; (2g+1)/D_g else, where D_g is the largest square that divides 2g+1.

## Result

Proved that Conjecture 2 (squarefree west edge) at the rows 2^g+1 implies Conjecture 3, by a parity identity and Lucas' theorem. With the check of Conjecture 2, Conjecture 3 holds for 0 ≤ g ≤ 19 (the source checked g ≤ 13).

## Files

* [`paper.pdf`](paper.pdf): the note with the full argument.
* [`paper.md`](paper.md): the same note in Markdown.
* [`paper.tex`](paper.tex): LaTeX source.
* [`code/`](code/): scripts for the computations.

## Replay

Run from this folder:

```bash
sh ../bucharest-b-cpz-2-cobeli-2015/code/run.sh && python3 -I code/conj3.py
```
