# B-MOT-1: Conjecture 1

## Partition numbers separated from all powers at once

**Pomirleanu Vlad-Andrei** · **Partial result**

The partition number counts ways to write an integer as a sum without regard to order. For any fixed distance, many partition numbers stay farther than that distance from every perfect power at once. This leaves open whether close encounters with a fixed power occur only finitely often.

[Paper (PDF)](report/paper.pdf) · [Read online](report/paper.md) · [LaTeX source](report/paper.tex) · [Report files](report/)

[Original question](https://arxiv.org/abs/2501.03754) · [Bucharest reports](../../../research/bucharest-reports/README.md)

---

Source: Mircea Merca, Ken Ono, Wei-Lun Tsai, *Do perfect powers repel partition numbers?* (2025), [arXiv:2501.03754](https://arxiv.org/abs/2501.03754). Field: Number Theory & Combinatorics.

## Statement

Text as it appears in the source (copied from the PDF text layer; formulas can be imperfect):

> If k > 1 and d ≥ 0, then there are at most finitely many n for which Δ_k(n) ≤ d.

## Earlier result

Definitions as in the source: Delta_k(n) = min over integers m of |p(n) - m^k|; M_k(d) = the largest n with Delta_k(n) <= d; L(d) = the largest n with p(n) - 1 <= d. Statement 1 (finitely many n with Delta_k(n) <= d) is not proved. Proved: it suffices to treat prime exponents k; it holds almost surely in a random model; computation: no p(n) is a perfect power for 2 <= n <= 10^6 and exact values of M_k(10^j) for n <= 10^6. A derivation from the abc conjecture was attempted and fails.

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
