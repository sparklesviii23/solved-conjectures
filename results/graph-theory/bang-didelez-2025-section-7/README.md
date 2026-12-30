# 155 · Bang–Didelez, Section 7 - Complete endpoint orientation for tiered FCI with latent confounding

**Status: Proved**

One separating set per missing edge suffices for the completion rule. It records forbidden patterns of tails and arrowheads. If both choices at one endpoint lead to forbidden patterns, the rule excludes their joint remaining conditions. A forbidden single mark forces the opposite mark.

The closure orients exactly the endpoints common to all compatible maximal ancestral graphs. It allows confounding between tiers. It can use exponentially many patterns and makes no claim that a particular local rule is necessary.

- [Question and sources](problem.md)
- [Written proof](paper.pdf) and [LaTeX source](paper.tex)
- [Finite checks](verify.py) and [recorded output](verification.txt)

Run **sh verify.sh** to compare endpoint deductions with complete independence tables on four labelled vertices.

## Credit and reuse

If you build on this work, please credit Vlad-Andrei Pomirleanu and cite the result or the specific file you used. If you are unsure how to cite it or need different terms, [please get in touch][reuse-contact].

© 2026 **Vlad-Andrei Pomirleanu** · [MIT for code and formal proofs](../../../LICENSE) · [CC BY 4.0 for original text and figures][cc-by]

[reuse-contact]: https://github.com/sparklesviii23/solved-conjectures/issues/new
[cc-by]: https://creativecommons.org/licenses/by/4.0/

[↑ Solved Conjectures · The whole ledger](../../../README.md#ledger)
