# B-CPZ-3: Conjecture 3

## The exact value after each power of two

**Pomirleanu Vlad-Andrei** · **Proposed proof**

At a power-of-two step in the Z-game, almost all starting entries cancel in pairs when the exponents are read modulo two. The edge value can therefore be obtained directly from the step number plus one by dividing out its largest square factor.

[Paper (PDF)](report/paper.pdf) · [Read online](report/paper.md) · [LaTeX source](report/paper.tex) · [Report files](report/)

[Original question](https://arxiv.org/abs/1511.04315) · [Bucharest reports](../../../research/bucharest-reports/README.md)

---

Source: Cristian Cobeli, Mihai Prunescu, Alexandru Zaharescu, *A growth model based on the arithmetic Z-game* (2015), [arXiv:1511.04315](https://arxiv.org/abs/1511.04315). Field: Number Theory & Combinatorics.

## Statement

Text as it appears in the source (copied from the PDF text layer; formulas can be imperfect):

> For any integer g ≥ 0, we have: W_{N*}(2g+1) = 2g+1 if 2g+1 is square free; (2g+1)/D_g else, where D_g is the largest square that divides 2g+1.

## Earlier result

Proved that Conjecture 2 (squarefree west edge) at the rows 2^g+1 implies Conjecture 3, by a parity identity and Lucas' theorem. With the check of Conjecture 2, Conjecture 3 holds for 0 ≤ g ≤ 19 (the source checked g ≤ 13).

## Earlier files

* [`paper.pdf`](paper.pdf): the note with the full argument.
* [`paper.md`](paper.md): the same note in Markdown.
* [`paper.tex`](paper.tex): LaTeX source.
* [`code/`](code/): scripts for the computations.

## Earlier verification

Run from this folder:

```bash
sh ../bucharest-b-cpz-2-cobeli-2015/code/run.sh && python3 -I code/conj3.py
```

## Credit and reuse

If you build on this work, please credit Vlad-Andrei Pomirleanu and cite the result or the specific file you used. If you are unsure how to cite it or need different terms, [please get in touch][reuse-contact].

© 2026 **Vlad-Andrei Pomirleanu** · [MIT for code and formal proofs](../../../LICENSE) · [CC BY 4.0 for original text and figures][cc-by]

[reuse-contact]: https://github.com/sparklesviii23/solved-conjectures/issues/new
[cc-by]: https://creativecommons.org/licenses/by/4.0/

[↑ Solved Conjectures · The whole ledger](../../../README.md#ledger)
