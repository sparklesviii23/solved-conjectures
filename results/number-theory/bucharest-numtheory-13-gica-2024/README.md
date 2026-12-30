# NUMTHEORY-13: Strong Conjecture

## Gica's strong additive conjecture

**Pomirleanu Vlad-Andrei** · **Proposed proof**

Every integer above 163 can be split into two positive summands whose product has an even number of prime factors counted with multiplicity, all smaller than one quarter of the original integer. The argument combines a finite check with a reduction to small fractions and the class-number-one theorem.

[Paper (PDF)](report/paper.pdf) · [Read online](report/paper.md) · [LaTeX source](report/paper.tex) · [Report files](report/)

[Original question](https://arxiv.org/abs/2401.10930) · [Bucharest reports](../../../research/bucharest-reports/README.md)

---

Source: Alexandru Gica, *Class numbers, Ono invariants and some interesting primes* (2024), [arXiv:2401.10930](https://arxiv.org/abs/2401.10930). Field: Number Theory & Combinatorics.

## Statement

Text as it appears in the source (copied from the PDF text layer; formulas can be imperfect):

> Strong Conjecture: If n > 163 is a positive integer, there exist the positive integers a, b such that n = a + b, the length Ω(ab) is an even number and any prime divisor of ab is smaller than n/4.

## Earlier result

Checked for all 164 ≤ n ≤ 10^8. Proved for every n > 163 except possibly n ∈ {p, 2p, 3p} with p in an explicit set R of primes (p ≡ 3 mod 4 and nine Legendre symbol conditions; about 1.6% of primes, contains 163). The proof uses Gica's weak theorem and diagonal forms of idoneal discriminants.

## Earlier files

* [`paper.pdf`](paper.pdf): the note with the full argument.
* [`paper.md`](paper.md): the same note in Markdown.
* [`paper.tex`](paper.tex): LaTeX source.
* [`code/`](code/): scripts for the computations.

## Earlier verification

Run from this folder:

```bash
cd code && clang -O3 -o gica gica.c && ./gica 100000000 && python3 -I forms.py && python3 -I cover.py 300000
```

## Credit and reuse

If you build on this work, please credit Vlad-Andrei Pomirleanu and cite the result or the specific file you used. If you are unsure how to cite it or need different terms, [please get in touch][reuse-contact].

© 2026 **Vlad-Andrei Pomirleanu** · [MIT for code and formal proofs](../../../LICENSE) · [CC BY 4.0 for original text and figures][cc-by]

[reuse-contact]: https://github.com/sparklesviii23/solved-conjectures/issues/new
[cc-by]: https://creativecommons.org/licenses/by/4.0/

[↑ Solved Conjectures · The whole ledger](../../../README.md#ledger)
