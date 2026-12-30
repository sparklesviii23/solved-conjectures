# Single-lamination log-concavity in a polygon

Credit: **sparklesviii**

## Question and result

[Kang, Lee, and Lim, Conjecture 1](https://arxiv.org/pdf/2508.04396v4#page=25) asks if the coefficients of the single-lamination polynomial are log-concave in a polygon.

The written proof shows that every root is real and strictly negative. A constant polynomial has no roots. Newton's inequalities then give log-concavity. The proof has no bound on the number of polygon vertices and does not apply to arbitrary surfaces.

## Check the result

- [PROOF.md](PROOF.md): Polygon reduction, root argument, and log-concavity.
- [Corridor.lean](Corridor.lean): Formal checks of the two-register polynomial argument. The geometric reduction and the application of Newton's inequalities remain in the written proof.
- [verify.cjs](verify.cjs): Exact coefficient checks for the first 12 steps of the register model. These finite checks are not part of the proof.
- [verification.txt](verification.txt): Reproduction results.
- [UPDATES.md](UPDATES.md): Research and verification record.

Run these commands in this folder. Use Node.js 22 or later and Lean 4.19.0 with Elan:

```sh
node verify.cjs
lake update
lake exe cache get Mathlib/Analysis/Complex/Basic.lean Mathlib/Algebra/Polynomial/Eval/Defs.lean Mathlib/Tactic/Linarith.lean Mathlib/Tactic/Ring.lean
lake env lean Corridor.lean
```

The result has not been externally refereed. No priority claim is made.

[Research thread #63](https://github.com/sparklesviii23/solved-conjectures/issues/63)

## Credit and reuse

If you build on this work, please credit Vlad-Andrei Pomirleanu and cite the result or the specific file you used. If you are unsure how to cite it or need different terms, [please get in touch][reuse-contact].

© 2026 **Vlad-Andrei Pomirleanu** · [MIT for code and formal proofs](../../../LICENSE) · [CC BY 4.0 for original text and figures][cc-by]

[reuse-contact]: https://github.com/sparklesviii23/solved-conjectures/issues/new
[cc-by]: https://creativecommons.org/licenses/by/4.0/

[↑ Solved Conjectures · The whole ledger](../../../README.md#ledger)
