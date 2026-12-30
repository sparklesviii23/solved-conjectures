# NUMTHEORY-16: Questions 3-4 (Section 1.5)

## Smaller arithmetic terms for primes, including full substitution

**Pomirleanu Vlad-Andrei** · **Proposed proof**

Formulas for the nth prime and for counting primes can reuse a large intermediate calculation many times. Sharing these calculations reduces the two programs to 127 and 104 operations respectively. A separate count measures the cost when every repeated expression must be written out in full.

[Paper (PDF)](report/paper.pdf) · [Read online](report/paper.md) · [LaTeX source](report/paper.tex) · [Report files](report/)

[Original question](https://arxiv.org/abs/2412.14594) · [Bucharest reports](../../../research/bucharest-reports/README.md)

---

Source: Mihai Prunescu, Joseph M. Shunia, *On arithmetic terms expressing the prime-counting function and the n-th prime* (2024), [arXiv:2412.14594](https://arxiv.org/abs/2412.14594). Field: Number Theory & Combinatorics.

## Statement

Text as it appears in the source (copied from the PDF text layer; formulas can be imperfect):

> Question 3. Does a simpler arithmetic term for the n-th prime p(n) exist, or is our formula’s great size due to the inherent complexity of the primes themselves? Question 4. Can arithmetic terms for p(n) and π(n) be constructed without the hypercube method?

## Earlier result

Question 4 is answered positively in the literature: Shunia and Prunescu, arXiv:2610.13365 (Oct 2026), construct arithmetic terms for p(n) and pi(n) from a packed divisor sieve (reciprocal fields, first differences, a binary mask, prefix sums and one binomial valuation) and state that 'the construction is not a hypercube count'; they give straight-line programs of length 166 (p(n)) and 132 (pi(n)). Question 3 is answered only partly: these terms are simpler to describe, but they are still enormous, and no lower bound on the size of an arithmetic term for p(n) is known. No new result here.

## Earlier verification

Run from this folder:

```bash
none (literature result)
```

## Credit and reuse

If you build on this work, please credit Vlad-Andrei Pomirleanu and cite the result or the specific file you used. If you are unsure how to cite it or need different terms, [please get in touch][reuse-contact].

© 2026 **Vlad-Andrei Pomirleanu** · [MIT for code and formal proofs](../../../LICENSE) · [CC BY 4.0 for original text and figures][cc-by]

[reuse-contact]: https://github.com/sparklesviii23/solved-conjectures/issues/new
[cc-by]: https://creativecommons.org/licenses/by/4.0/

[↑ Solved Conjectures · The whole ledger](../../../README.md#ledger)
