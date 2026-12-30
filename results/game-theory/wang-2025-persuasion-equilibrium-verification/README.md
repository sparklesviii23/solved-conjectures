# 88 · Wang, Section 5.3.1 - Nash equilibrium verification in multi-sender Bayesian persuasion

[Question](problem.md) · [Written proof](paper.pdf) · [Source file](paper.tex) · [Exact checks](verify.py)

Verification is coNP-hard with two senders. One sender has constant utility. The construction works for any rule that selects a best response for the receiver.

The reduction gives a specified policy that earns the reward on all but one hyperedge. A profitable deviation exists exactly when the original hypergraph has a proper two-coloring. The argument covers randomized deviations with arbitrary real probabilities.

Run **sh verify.sh** with Python 3 to check the finite coloring constructions and receiver comparisons. The proof uses no computed values. External review is pending. No claim of priority is made.

## Credit and reuse

If you build on this work, please credit Vlad-Andrei Pomirleanu and cite the result or the specific file you used. If you are unsure how to cite it or need different terms, [please get in touch][reuse-contact].

© 2026 **Vlad-Andrei Pomirleanu** · [MIT for code and formal proofs](../../../LICENSE) · [CC BY 4.0 for original text and figures][cc-by]

[reuse-contact]: https://github.com/sparklesviii23/solved-conjectures/issues/new
[cc-by]: https://creativecommons.org/licenses/by/4.0/

[↑ Solved Conjectures · The whole ledger](../../../README.md#ledger)
