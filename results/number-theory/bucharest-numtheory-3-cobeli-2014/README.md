# NUMTHEORY-3: Question 3

## The first omission in Sloane's list is 41

**Pomirleanu Vlad-Andrei** · **Partial result**

A finite list of values from the left edge of the Z-game triangle first misses a value at 41. The value 4 is impossible because every edge entry is squarefree. Adding 41 and 57 makes the list complete through 72. The argument isolates three unresolved candidates through 105 and explains why simply extending the row search cannot establish completeness.

[Paper (PDF)](report/paper.pdf) · [Read online](report/paper.md) · [LaTeX source](report/paper.tex) · [Report files](report/)

[Original question](https://arxiv.org/abs/1411.1334) · [Bucharest reports](../../../research/bucharest-reports/README.md)

---

Source: Cristian Cobeli, Alexandru Zaharescu, *A game with divisors and absolute differences of exponents* (2014), [arXiv:1411.1334](https://arxiv.org/abs/1411.1334). Field: Number Theory & Combinatorics.

## Statement

Text as it appears in the source (copied from the PDF text layer; formulas can be imperfect):

> Question 3. Starting with the sequence of positive integers instead of the primes on the first line and applying the same generating Z(·,·)- rule, we obtain a triangle ... The sequence of numbers on the left side of this new triangle is (see [26, sequence A222311]) 1, 2, 3, 6, 5, 15, 105, 70, 1, 5, 33, 55, 65, 273, 1001, . . . By sorting it and removing duplicates we get a new sequence. Sloane [26, sequence A222313] makes this operations with the first 500 terms of (5) to obtain: 1, 2, 3, 5, 6, 15, 17, 33, 55, 65, 70, 105, . . . The first three terms shown are certain. Sloane asks how far this list is complete up to 105 and if there is a proof that 4 cannot appear.

## Earlier result

'4 never appears' was proved in arXiv:1511.04315. New: among the first 524289 terms, the distinct values up to 1100 are exactly the 22 values of list (6.1) of arXiv:1511.04315 (up to 105: 1, 2, 3, 5, 6, 15, 17, 33, 41, 55, 57, 65, 70, 105). Completeness for all terms stays open.

## Earlier files

* [`paper.pdf`](paper.pdf): the note with the full argument.
* [`paper.md`](paper.md): the same note in Markdown.
* [`paper.tex`](paper.tex): LaTeX source.
* [`code/`](code/): scripts for the computations.

## Earlier verification

Run from this folder:

```bash
sh ../bucharest-b-cpz-2-cobeli-2015/code/run.sh && cd code && clang -O3 -o filt filt.c && ./filt 524289 > cand.txt && python3 -I wvals.py 524289
```

## Credit and reuse

If you build on this work, please credit Vlad-Andrei Pomirleanu and cite the result or the specific file you used. If you are unsure how to cite it or need different terms, [please get in touch][reuse-contact].

© 2026 **Vlad-Andrei Pomirleanu** · [MIT for code and formal proofs](../../../LICENSE) · [CC BY 4.0 for original text and figures][cc-by]

[reuse-contact]: https://github.com/sparklesviii23/solved-conjectures/issues/new
[cc-by]: https://creativecommons.org/licenses/by/4.0/

[↑ Solved Conjectures · The whole ledger](../../../README.md#ledger)
