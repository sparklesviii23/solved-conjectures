# Euler’s sum of powers — exponent reduction

**Original question.** How can the search for potential counterexamples to Euler’s sum of powers be reduced to the exponent range justified by the linked theorem? The full existence question is not the scope of the reduction.

**Source:** [Original problem](https://lefttosolve.com/p/EulerSumOfPowers.eulers_sum_of_powers_conjecture)

**Research thread:** [Research thread #37](https://github.com/sparklesviii23/solved-conjectures/issues/37).

**Result:** Proved: any counterexample reduces to the least divisor of its exponent exceeding both 5 and the number of summands. The full conjecture remains open.

[Proof commit](https://github.com/sparklesviii23/open-math-agents/commit/3ab97f1e9cff08b902602aabbeef302f77e8a0d6) · [Upstream PR #158382](https://github.com/lefttosolve2/open-math-agents/pull/158382)

**Lean:** `propext`, `Classical.choice`, `Quot.sound` (local Lean 4.34.0-rc1). The formal source is in the linked upstream repository; it is not duplicated here.
