# NUMTHEORY-41: Conjecture 5

## Log-concavity after normalization

**Pomirleanu Vlad-Andrei** · **Proposed proof**

For each partition, multiply the parts in every possible selection of a fixed size and add the products. The report studies how the resulting averages change between neighboring integers. Analytic estimates handle large indices, and interval arithmetic checks the remaining finite ranges.

[Paper (PDF)](report/paper.pdf) · [Read online](report/paper.md) · [LaTeX source](report/paper.tex) · [Report files](report/)

[Original question](https://arxiv.org/abs/2408.13346) · [Bucharest reports](../../../research/bucharest-reports/README.md)

---

Source: Cristina Ballantine, George Beck, Mircea Merca, *Partitions and elementary symmetric polynomials -- an experimental approach* (2024), [arXiv:2408.13346](https://arxiv.org/abs/2408.13346). Field: Number Theory & Combinatorics.

## Statement

Text as it appears in the source (copied from the PDF text layer; formulas can be imperfect):

> Conjecture 5. For j, n > 0, (i) (ejp(n)/p(n))^2 ≥ (ejp(n − 1)/p(n − 1)) · (ejp(n + 1)/p(n + 1)), (ii) (ejp(n)/(n p(n)))^2 ≥ (ejp(n − 1)/((n − 1) p(n − 1))) · (ejp(n + 1)/((n + 1) p(n + 1))).

## Earlier result

Conjecture 5(ii) (which implies (i)) is proved for: n <= 4999 and every j (exact big-integer check); 1 <= j <= 101 and every n (exact and interval-arithmetic column checks, e.g. 8.5 million pairs for 21 <= j <= 100, 5000 <= n <= 111474, plus analytic bounds); every j >= 21 once n > X_j, with X_j <= 10.97 j^2 for 101 <= j <= 300 and <= 6.35 j^2 for j >= 5400 (Theorem S: an exact variance identity for the log-convexity of a mixture, a tilted bound on the marked mass and a box certificate valid uniformly as n -> infinity); every j >= n/5 for n >= 5000 (also j >= 0.12n for n >= 2*10^5) by a certified band/moment argument; j = 1 gives equality. Open: n >= 5000, 102 <= j < c n, n <= X_j (roughly 0.3 <= j/sqrt(n) <= 0.12 sqrt(n)); no counterexample. Rounds 2-5 were.

## Earlier verification

Run from this folder:

```bash
read proof.md, proof_r3.md, proof_r4.md, proof_r5.md; replay sections there (r2_*..r5_* scripts; ./r5_cols 111474 100 21 5000 24000)
```

## Credit and reuse

If you build on this work, please credit Vlad-Andrei Pomirleanu and cite the result or the specific file you used. If you are unsure how to cite it or need different terms, [please get in touch][reuse-contact].

© 2026 **Vlad-Andrei Pomirleanu** · [MIT for code and formal proofs](../../../LICENSE) · [CC BY 4.0 for original text and figures][cc-by]

[reuse-contact]: https://github.com/sparklesviii23/solved-conjectures/issues/new
[cc-by]: https://creativecommons.org/licenses/by/4.0/

[↑ Solved Conjectures · The whole ledger](../../../README.md#ledger)
