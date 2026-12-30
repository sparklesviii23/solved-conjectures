# 124 · Chen, Research Goals 3–4 - Recognizing strong informational substitutes under quadratic scoring is coNP-hard

**Status: Proved**

For a finite rational distribution of a state and two signals, it is coNP-hard to decide whether both strong-substitutes inequalities hold for all permitted garblings. This holds for the quadratic score even when the signals have no nonconstant common deterministic information.

A clique in a graph gives a garbling that violates one inequality. If no clique of the required size exists, the construction satisfies both inequalities for every garbling. A polynomial-time decision algorithm would therefore imply P = NP.

The result concerns the decision question for quadratic scoring. It does not assert membership in coNP or classify other scoring rules.

- [Question and source](problem.md)
- [Written proof](paper.pdf) and [LaTeX source](paper.tex)
- [Exact checks](verify.py) and [recorded output](verification.txt)

Run **sh verify.sh**. The checks compare the posterior variance calculation with the graph expression and test both directions on finite examples.

## Credit and reuse

If you build on this work, please credit Vlad-Andrei Pomirleanu and cite the result or the specific file you used. If you are unsure how to cite it or need different terms, [please get in touch][reuse-contact].

© 2026 **Vlad-Andrei Pomirleanu** · [MIT for code and formal proofs](../../../LICENSE) · [CC BY 4.0 for original text and figures][cc-by]

[reuse-contact]: https://github.com/sparklesviii23/solved-conjectures/issues/new
[cc-by]: https://creativecommons.org/licenses/by/4.0/

[↑ Solved Conjectures · The whole ledger](../../../README.md#ledger)
