# 113 · Ansanelli–Wolfe–Spekkens, Section 8 - Equal binary supports with different causal probability models

**Status: Proved**

Two causal graphs permit exactly the same supports for four binary observations. Adding one independent latent parent still enlarges the set of compatible probability laws. A distribution on seven events separates the graphs.

The proof constructs every support of the larger graph in the smaller one. On the separating support, the smaller graph requires an event probability of at least $7/128$. The larger graph attains $1/32$ with the other indicated probabilities fixed.

This answers the fixed-cardinality question. It does not assert support equivalence at all alphabet sizes.

- [Problem and source](problem.md)
- [Written proof](paper.pdf) and [LaTeX source](paper.tex)
- [Exact checks](verify.py) and [recorded output](verification.txt)

Run **sh verify.sh**. The check enumerates all 65,535 nonempty binary supports against the support criterion and the response tables of the smaller graph. It also checks the separating law.

## Credit and reuse

If you build on this work, please credit Vlad-Andrei Pomirleanu and cite the result or the specific file you used. If you are unsure how to cite it or need different terms, [please get in touch][reuse-contact].

© 2026 **Vlad-Andrei Pomirleanu** · [MIT for code and formal proofs](../../../LICENSE) · [CC BY 4.0 for original text and figures][cc-by]

[reuse-contact]: https://github.com/sparklesviii23/solved-conjectures/issues/new
[cc-by]: https://creativecommons.org/licenses/by/4.0/

[↑ Solved Conjectures · The whole ledger](../../../README.md#ledger)
