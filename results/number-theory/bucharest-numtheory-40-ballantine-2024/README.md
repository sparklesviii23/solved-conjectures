# NUMTHEORY-40: Conjecture 4

## Log-concavity of the unnormalized partition sums

**Pomirleanu Vlad-Andrei** · **Proposed proof**

For each partition of an integer, products of a fixed number of parts contribute to a total. The question compares three consecutive totals. A bound for the corresponding averages, combined with a bound for the number of partitions, gives the required inequality in the large range. Direct computation covers the remaining cases.

[Paper (PDF)](report/paper.pdf) · [Read online](report/paper.md) · [LaTeX source](report/paper.tex) · [Report files](report/)

[Original question](https://arxiv.org/abs/2408.13346) · [Bucharest reports](../../../research/bucharest-reports/README.md)

---

Source: Cristina Ballantine, George Beck, Mircea Merca, *Partitions and elementary symmetric polynomials -- an experimental approach* (2024), [arXiv:2408.13346](https://arxiv.org/abs/2408.13346). Field: Number Theory & Combinatorics.

## Statement

Text as it appears in the source (copied from the PDF text layer; formulas can be imperfect):

> Conjecture 4. e1p(n)^2 ≥ e1p(n − 1) · e1p(n + 1), for n > 23; e2p(n)^2 ≥ e2p(n − 1) · e2p(n + 1), for n > 17; ejp(n)^2 ≥ ejp(n − 1) · ejp(n + 1), for j > 2, n > 0.  [ejp(n) := Σ_{λ⊢n} e_j(λ).]

## Earlier result

The case j = 1 is proved: e_1p(n) = n·p(n), and log-concavity follows from DeSalvo–Pak for n > 25 plus a direct check at n = 24, 25. For 2 ≤ j ≤ 8 the inequalities are checked for n ≤ 399; all failures for j = 1, 2 lie in the excluded ranges.

## Earlier files

* [`paper.pdf`](paper.pdf): the note with the full argument.
* [`paper.md`](paper.md): the same note in Markdown.
* [`paper.tex`](paper.tex): LaTeX source.
* [`code/`](code/): scripts for the computations.

## Earlier verification

Run from this folder:

```bash
python3 -I code/ejp.py 400 8
```

## Credit and reuse

If you build on this work, please credit Vlad-Andrei Pomirleanu and cite the result or the specific file you used. If you are unsure how to cite it or need different terms, [please get in touch][reuse-contact].

© 2026 **Vlad-Andrei Pomirleanu** · [MIT for code and formal proofs](../../../LICENSE) · [CC BY 4.0 for original text and figures][cc-by]

[reuse-contact]: https://github.com/sparklesviii23/solved-conjectures/issues/new
[cc-by]: https://creativecommons.org/licenses/by/4.0/

[↑ Solved Conjectures · The whole ledger](../../../README.md#ledger)
