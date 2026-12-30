# Locally colored rooted forests: Kim–Park Questions 1.1 and 4.2

Credit: **sparklesviii**

## Source and results

[Kim and Park, arXiv:2612.15972v1](https://arxiv.org/abs/2612.15972) study the numbers of classes of rooted forests and rooted trees with local edge colors.

- **Question 1.1:** For two colors, the forest ratios increase strictly. The tree ratios decrease only from indices 3 to 4, 5 to 6, and 7 to 8. The earlier table of Cho, Lee, Masuda, and Park contains these three decreases. Kim and Park proved the upper bound of 4 and eventual increase.
- **Conjecture 4.2:** For each palette size at least 3, both proposed inequalities hold in their stated ranges. The proof uses generating functions, estimates on a complex contour, and exact arithmetic. It does not construct the injections suggested by the authors.

## Files and checks

| File | Purpose |
| --- | --- |
| [Question 1.1 proof](kimpark11_proof.md) | Gives the coefficient recurrence, analytic argument, and finite bridge. |
| [Conjecture 4.2 proof](kimpark42_proof.md) | Gives the bounds for all palette sizes and the analytic tail. |
| [SignedBridge.lean](SignedBridge.lean) | Checks the signed coefficient recurrence through order 400 and its determinant signs through index 399. It also checks two tail arithmetic bounds. |
| [ColoredBridge.lean](ColoredBridge.lean) | Checks the finite recurrence bridge for Conjecture 4.2 through index 639 and the squared tail base inequality. |
| [Verification log](verification.txt) | Records the tools and the scope of the checks. |

Run these commands with Python 3.10 or later. Do not disable assertions.

```sh
python3 kimpark11_check.py
python3 kimpark42_bounds.py
python3 kimpark42_bridge.py
```

For Lean, run `lake update`, `lake exe cache get`, then `lake env lean SignedBridge.lean` and `lake env lean ColoredBridge.lean`. The finite bridges use `native_decide`. Lean does not check the analytic tails or the combinatorial interpretation of the recurrences. No priority claim is made.

## Credit and reuse

If you build on this work, please credit Vlad-Andrei Pomirleanu and cite the result or the specific file you used. If you are unsure how to cite it or need different terms, [please get in touch][reuse-contact].

© 2026 **Vlad-Andrei Pomirleanu** · [MIT for code and formal proofs](../../../LICENSE) · [CC BY 4.0 for original text and figures][cc-by]

[reuse-contact]: https://github.com/sparklesviii23/solved-conjectures/issues/new
[cc-by]: https://creativecommons.org/licenses/by/4.0/

[↑ Solved Conjectures · The whole ledger](../../../README.md#ledger)
