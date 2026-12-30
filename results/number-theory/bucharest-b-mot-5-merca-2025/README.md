# B-MOT-5: Problem (§3)

## A refined lower envelope for the last index

**Pomirleanu Vlad-Andrei** · **Partial result**

As the allowed distance from a perfect power grows, the last possible nearby partition number should move outward. Inverting the growth estimate for partitions gives a lower bound with a second logarithmic term. A matching upper bound is still missing.

[Paper (PDF)](report/paper.pdf) · [Read online](report/paper.md) · [LaTeX source](report/paper.tex) · [Report files](report/)

[Original question](https://arxiv.org/abs/2501.03754) · [Bucharest reports](../../../research/bucharest-reports/README.md)

---

Source: Mircea Merca, Ken Ono, Wei-Lun Tsai, *Do perfect powers repel partition numbers?* (2025), [arXiv:2501.03754](https://arxiv.org/abs/2501.03754). Field: Number Theory & Combinatorics.

## Statement

Text as it appears in the source (copied from the PDF text layer; formulas can be imperfect):

> For each k, conjecture an asymptotic formula for the M_k(d).

## Earlier result

Definitions as in the source: Delta_k(n) = min over integers m of |p(n) - m^k|; M_k(d) = the largest n with Delta_k(n) <= d; L(d) = the largest n with p(n) - 1 <= d. Statement 5 asks for a conjectured asymptotic formula. Conjecture given: M_k(d) ~ C_k (log d)^2 with C_k = 3k^2/(2 pi^2 (k-1)^2), from the Hardy-Ramanujan asymptotic and a random model; the lower half (liminf M_k(d)/(log d)^2 >= C_k) is proved unconditionally; the full formula is equivalent to Delta_k(n) = p(n)^(1 - 1/k + o(1)); a refined form with Gumbel-type fluctuations matches exact data for n <= 10^6 and d up to 10^1000 (fitted slopes agree to four digits).

## Earlier verification

Run from this folder:

```bash
read answer.md; replay in its section 8 (about 4 minutes)
```

## Credit and reuse

If you build on this work, please credit Vlad-Andrei Pomirleanu and cite the result or the specific file you used. If you are unsure how to cite it or need different terms, [please get in touch][reuse-contact].

© 2026 **Vlad-Andrei Pomirleanu** · [MIT for code and formal proofs](../../../LICENSE) · [CC BY 4.0 for original text and figures][cc-by]

[reuse-contact]: https://github.com/sparklesviii23/solved-conjectures/issues/new
[cc-by]: https://creativecommons.org/licenses/by/4.0/

[↑ Solved Conjectures · The whole ledger](../../../README.md#ledger)
