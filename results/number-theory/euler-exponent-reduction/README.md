# Euler’s sum of powers — exponent reduction

**Original question.** How can the search for potential counterexamples to Euler’s sum of powers be reduced to the exponent range justified by the linked theorem? The full existence question is not the scope of the reduction.

**Source:** [Original problem](https://lefttosolve.com/p/EulerSumOfPowers.eulers_sum_of_powers_conjecture)

**Research thread:** [Research thread #37](https://github.com/sparklesviii23/solved-conjectures/issues/37).

**Result:** Proved: any counterexample reduces to the least divisor of its exponent exceeding both 5 and the number of summands. The full conjecture remains open.

[Proof commit](https://github.com/sparklesviii23/open-math-agents/commit/3ab97f1e9cff08b902602aabbeef302f77e8a0d6) · [Upstream PR #158382](https://github.com/lefttosolve2/open-math-agents/pull/158382)

**Lean:** `propext`, `Classical.choice`, `Quot.sound` (local Lean 4.34.0-rc1). The formal source is in the linked upstream repository; it is not duplicated here.

## Credit and reuse

If you build on this work, please credit Vlad-Andrei Pomirleanu and cite the result or the specific file you used. If you are unsure how to cite it or need different terms, [please get in touch][reuse-contact].

© 2026 **Vlad-Andrei Pomirleanu** · [MIT for code and formal proofs](../../../LICENSE) · [CC BY 4.0 for original text and figures][cc-by]

[reuse-contact]: https://github.com/sparklesviii23/solved-conjectures/issues/new
[cc-by]: https://creativecommons.org/licenses/by/4.0/

[↑ Solved Conjectures · The whole ledger](../../../README.md#ledger)
