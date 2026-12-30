# B-BCZ-2: Problem 1

## Exact preperiods and periods of finite helicoids

**Pomirleanu Vlad-Andrei** · **Proposed proof**

Repeated differences in a finite row eventually settle into a cycle. The construction doubles a cycle as many times as desired and allows any prescribed delay before repetition begins. Together with the restriction on periods, this gives exactly the powers of two as possible cycle lengths.

[Paper (PDF)](report/paper.pdf) · [Read online](report/paper.md) · [LaTeX source](report/paper.tex) · [Report files](report/)

[Original question](https://arxiv.org/abs/2309.03922) · [Bucharest reports](../../../research/bucharest-reports/README.md)

---

Source: Raghavendra N. Bhat, Cristian Cobeli, Alexandru Zaharescu, *Filtered rays over iterated absolute differences on layers of integers* (2023), [arXiv:2309.03922](https://arxiv.org/abs/2309.03922). Field: Number Theory & Combinatorics.

## Statement

Text as it appears in the source (copied from the PDF text layer; formulas can be imperfect):

> Let P ≥ 0 and C ≥ 1 be integers. Find u ∈ L(N), for some N ≥ 1, such that the sequence {H_n(u)}_{n≥1} of layers of the helicoid H(u) has exactly P + C distinct layers, grouped in a precycle of length P, and followed by the endless repetition of a cycle of length C.

## Earlier result

Proved here: C is always a power of 2, so Problem 1 has no solution otherwise; and for C = 2^k, k ≤ 11, every P ≥ 0 is realised (drift lemma + certificates code/cert.py, cert2.py). A sequence with C = 2^17 was found. Open: whether every power of 2 occurs as a cycle length.

## Earlier files

* [`paper.pdf`](paper.pdf): the note with the full argument.
* [`paper.md`](paper.md): the same note in Markdown.
* [`paper.tex`](paper.tex): LaTeX source.
* [`code/`](code/): scripts for the computations.

## Credit and reuse

If you build on this work, please credit Vlad-Andrei Pomirleanu and cite the result or the specific file you used. If you are unsure how to cite it or need different terms, [please get in touch][reuse-contact].

© 2026 **Vlad-Andrei Pomirleanu** · [MIT for code and formal proofs](../../../LICENSE) · [CC BY 4.0 for original text and figures][cc-by]

[reuse-contact]: https://github.com/sparklesviii23/solved-conjectures/issues/new
[cc-by]: https://creativecommons.org/licenses/by/4.0/

[↑ Solved Conjectures · The whole ledger](../../../README.md#ledger)
