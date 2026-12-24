# B-MOT-1: Conjecture 1

**Status: PARTIAL**

Source: Mircea Merca, Ken Ono, Wei-Lun Tsai, *Do perfect powers repel partition numbers?* (2025), [arXiv:2501.03754](https://arxiv.org/abs/2501.03754). Field: Number Theory & Combinatorics.

## Statement

Text as it appears in the source (copied from the PDF text layer; formulas can be imperfect):

> If k > 1 and d ≥ 0, then there are at most finitely many n for which Δ_k(n) ≤ d.

## Result

Definitions as in the source: Delta_k(n) = min over integers m of |p(n) - m^k|; M_k(d) = the largest n with Delta_k(n) <= d; L(d) = the largest n with p(n) - 1 <= d. Statement 1 (finitely many n with Delta_k(n) <= d) is not proved. Proved: it suffices to treat prime exponents k; it holds almost surely in a random model; computation: no p(n) is a perfect power for 2 <= n <= 10^6 and exact values of M_k(10^j) for n <= 10^6. A derivation from the abc conjecture was attempted and fails.

## Replay

Run from this folder:

```bash
read answer.md; replay in its section 8 (about 4 minutes)
```
