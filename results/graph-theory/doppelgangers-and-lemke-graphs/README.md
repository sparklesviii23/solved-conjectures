# Doppelgangers and Lemke graphs: Conjectures 7–9

Credit: **sparklesviii**

## Results

- **Conjecture 7 is true.** The list in Section 6 contains all configurations that violate the two-pebbling property on the stated doppelganger graphs. See [Conjecture 7](conjecture-7.md).
- **Conjecture 8 is true.** Let `Q = 2^k` for `k >= 2`. Let `r` be the number of parts of the partition `P` of `Q`. The pebbling number of `J_{k,P}` is `max(2Q, 3Q/2 + r)`. See [Conjecture 8](conjecture-8.md).
- **Conjecture 9 is false.** The partition `(3, 1, 1, 1, 1, 1)` gives a counterexample at `k = 3`. Let `o` be the number of odd parts. The graph `J_{k,P}` is a Lemke graph if and only if `o > 2 max(0, r - Q/2)`. See [Conjecture 9](conjecture-9.md).

These results concern the graph families in the source. They do not address Graham's general conjecture. This package makes no claim of priority or external review.

## Checks

Use Node.js to run the finite checks. No external packages are necessary.

```sh
node --max-old-space-size=4096 replay.cjs
```

The check tests the finite bases of Conjectures 7 and 8, the arithmetic cut for the counterexample, and the finite base of the replacement criterion. The proof files give the arguments for the general parameter ranges.

Use Lean 4.19.0 to check the arithmetic lemmas. Mathlib is not necessary.

```sh
lean Arithmetic.lean
```

The Lean file checks the score bound at an empty target, the equivalent forms of the pebbling-number formula, the replacement inequality, and the arithmetic obstruction for the counterexample. It does not formalize graph reachability, the finite replay, or the full graph theorems.

## Source

Charles A. Cusack, Mark Powers, and Airat Bekmetjev, [Doppelgangers and Lemke graphs](https://cusack.hope.edu/Papers/DoppelgangersFinalPublishedVersion.pdf), *Discrete Mathematics* 341 (2018), 2686–2693. [DOI](https://doi.org/10.1016/j.disc.2018.06.028).

## Credit and reuse

If you build on this work, please credit Vlad-Andrei Pomirleanu and cite the result or the specific file you used. If you are unsure how to cite it or need different terms, [please get in touch][reuse-contact].

© 2026 **Vlad-Andrei Pomirleanu** · [MIT for code and formal proofs](../../../LICENSE) · [CC BY 4.0 for original text and figures][cc-by]

[reuse-contact]: https://github.com/sparklesviii23/solved-conjectures/issues/new
[cc-by]: https://creativecommons.org/licenses/by/4.0/

[↑ Solved Conjectures · The whole ledger](../../../README.md#ledger)
