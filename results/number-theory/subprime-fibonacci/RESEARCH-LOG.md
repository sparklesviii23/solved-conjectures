# Research log: Subprime Fibonacci

## 2026-12-02 — Conjecture 13, exactly two even terms

- Converted each of the two runs into a two-by-two matrix in the coordinates (V=a+2b), (D=a-b), separating odd divisor labels from the halving depth.
- Proved that exactly two odd labels must be prime-sum steps. The determinant equation bounds all formal candidate odd prime divisors by 6,993 except in two explicit infinite families. In each exceptional family the supposed composite step would divide a prime by itself.
- Confirmed the finite search with integer matrix multiplication and exact least-divisor checks: 36 ordered formal candidates, none an actual two-run cycle.
- The [paper](PAPER.md) covers every period with exactly two even terms. It makes no claim about cycles with more even terms, or about eventual cycling from every seed. The [original conjecture](https://arxiv.org/html/1207.5099v2#S7) is distinct from period-two results for generalized recurrences.

## 2026-12-02 — Primitive seeds and periodic divisor labels

[Written proof and checker](divisor-signatures/README.md). The inverse-lattice criterion checks formal integrality, not whether the labels are least prime factors. The exact gap test passed 21,840 word-prime cases.

## 2026-12-02 — Exact finite realization test

[Theorem and replay](divisor-signatures/finite-realization.md). An admissible finite word with at least two prime labels has arbitrarily large genuine primitive realizations by a linear-forms-in-primes theorem. No infinite-seed inference.

## 2026-12-02 — Inverse limits at recurrent divisor primes

[Proof and exact replay](divisor-signatures/padic-directions.md). The formal bounded-alphabet problem now has a rational-direction criterion; Conway's conjecture remains open.
