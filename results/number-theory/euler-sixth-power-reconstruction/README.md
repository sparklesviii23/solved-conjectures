# Five sixth powers — reconstruction of two missing bases

**Original question.** Given a target and the known bases, can the two omitted positive sixth-power bases be reconstructed exactly? The underlying existence question is separate.

**Source:** [Original problem](https://lefttosolve.com/p/opg-a-sextic-counterexample-to-eulers-sum-of-powers-conjecture)

**Research thread:** [Research thread #42](https://github.com/sparklesviii23/solved-conjectures/issues/42).

**Result:** Proved: a divisor-pair search and two square tests reconstruct the missing positive bases. A modulo-13 test excludes candidate sums. Existence of a counterexample remains open.

[Proof commit](https://github.com/sparklesviii23/open-math-agents/commit/e53d184d4f04282ba8d046057f96233b2bb069a2) · [Upstream PR #158389](https://github.com/lefttosolve2/open-math-agents/pull/158389)

**Lean:** `propext`, `Classical.choice`, `Quot.sound` (local Lean 4.34.0-rc1). The formal source is in the linked upstream repository; it is not duplicated here.

## Credit and reuse

If you build on this work, please credit Vlad-Andrei Pomirleanu and cite the result or the specific file you used. If you are unsure how to cite it or need different terms, [please get in touch][reuse-contact].

© 2026 **Vlad-Andrei Pomirleanu** · [MIT for code and formal proofs](../../../LICENSE) · [CC BY 4.0 for original text and figures][cc-by]

[reuse-contact]: https://github.com/sparklesviii23/solved-conjectures/issues/new
[cc-by]: https://creativecommons.org/licenses/by/4.0/

[↑ Solved Conjectures · The whole ledger](../../../README.md#ledger)
