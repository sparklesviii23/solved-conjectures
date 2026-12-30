# B-MOT-2: Conjecture 2

## Exact powers and growth of the last exceptional index

**Pomirleanu Vlad-Andrei** · **Partial result**

Can a partition number beyond the initial cases be an exact perfect power? Any fixed collection of congruence tests with moduli coprime to six leaves infinitely many apparent candidates. The report explains the limitation of that method and the separate question about growth of the last close encounter.

[Paper (PDF)](report/paper.pdf) · [Read online](report/paper.md) · [LaTeX source](report/paper.tex) · [Report files](report/)

[Original question](https://arxiv.org/abs/2501.03754) · [Bucharest reports](../../../research/bucharest-reports/README.md)

---

Source: Mircea Merca, Ken Ono, Wei-Lun Tsai, *Do perfect powers repel partition numbers?* (2025), [arXiv:2501.03754](https://arxiv.org/abs/2501.03754). Field: Number Theory & Combinatorics.

## Statement

Text as it appears in the source (copied from the PDF text layer; formulas can be imperfect):

> If k > 1, then the following are true. (1) We have that M_k(0) = 1. (2) For every ε > 0, we have that M_k(d) = o(d^ε).

## Earlier result

Definitions as in the source: Delta_k(n) = min over integers m of |p(n) - m^k|; M_k(d) = the largest n with Delta_k(n) <= d; L(d) = the largest n with p(n) - 1 <= d. Statement 2: part (1), M_k(0) = 1, is shown equivalent to a conjecture of Sun (no p(n) with n >= 2 is a perfect power), verified for 2 <= n <= 10^6; part (2), M_k(d) = o(d^eps), is implied by the conjectured asymptotic M_k(d) ~ C_k (log d)^2 of statement 5, whose lower half is proved; prime exponents suffice; true almost surely in a random model. Not proved unconditionally.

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
