# B-CRZ-1: Problem 2.1(i)

## Diameter of the parabolic-taxicab sphere

**Pomirleanu Vlad-Andrei** · **Proposed proof**

The diameter of a sphere depends on how distance is measured. In the parabolic taxicab metric, the answer can be read from the first triangular number to cross an explicit threshold. The odd-radius case requires a strict comparison that can change the answer by an entire step.

[Paper (PDF)](report/paper.pdf) · [Read online](report/paper.md) · [LaTeX source](report/paper.tex) · [Report files](report/)

[Original question](https://arxiv.org/abs/2408.01864) · [Bucharest reports](../../../research/bucharest-reports/README.md)

---

Source: Cristian Cobeli, Aaditya Raghavan, Alexandru Zaharescu, *On the central ball in a translation invariant involutive field* (2024), [arXiv:2408.01864](https://arxiv.org/abs/2408.01864). Field: Number Theory & Combinatorics.

## Statement

Text as it appears in the source (copied from the PDF text layer; formulas can be imperfect):

> Let r > 3 be an integer. (i) What is the parabolic-taxicab diameter of ∂B_pc(O, r)?

## Earlier result

Exact diameters of the parabolic-taxicab sphere dB(O,r) for r <= 30 by exhaustive BFS with an unbounded hash table (code/diamh.c; the earlier fixed-box search was only trusted to r = 13): diam = 2, 4, 6, 6, 8, 10, 10, 12, 14, 16, 16, 18, 20, 22, 22, 24, 24, 26, 28, 30, 30, 32, 34, 36, 36, 38, 40, 40, 42, 44 for r = 1..30 (the source gives r = 6). The defect 2r - diam increases by 2 at r = 4, 7, 11, 15, 17, 21, 25, 28 and is 16 at r = 30, i.e. roughly 4 per 7 steps of r. Also proved: every chord has even length (part (ii)), since every step changes x + y by an odd amount. No closed formula is proved.

## Earlier files

* [`paper.pdf`](paper.pdf): the note with the full argument.
* [`paper.md`](paper.md): the same note in Markdown.
* [`paper.tex`](paper.tex): LaTeX source.
* [`code/`](code/): scripts for the computations.

## Earlier verification

Run from this folder:

```bash
cd code && clang -O3 -o diamh diamh.c && ./diamh 30
```

## Credit and reuse

If you build on this work, please credit Vlad-Andrei Pomirleanu and cite the result or the specific file you used. If you are unsure how to cite it or need different terms, [please get in touch][reuse-contact].

© 2026 **Vlad-Andrei Pomirleanu** · [MIT for code and formal proofs](../../../LICENSE) · [CC BY 4.0 for original text and figures][cc-by]

[reuse-contact]: https://github.com/sparklesviii23/solved-conjectures/issues/new
[cc-by]: https://creativecommons.org/licenses/by/4.0/

[↑ Solved Conjectures · The whole ledger](../../../README.md#ledger)
