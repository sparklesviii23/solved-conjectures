# 258 · Fisher, Conjecture B.2.1 - Finite exception when the quotient must be infinite cyclic

**Status: Disproved**

This status applies only to the formulation that includes finite groups and requires a quotient onto $\mathbb Z$. The converse for infinite groups remains open in this note.

The group $\langle x\mid x^2\rangle$ has order two. Its trivial subgroup has finite index and is the fundamental group of a point. Every subgroup is finite, so no subgroup maps onto $\mathbb Z$.

In the direction from virtual specialness to a free kernel with infinite cyclic quotient, the finite cyclic groups are exactly the exceptions. The argument for infinite groups uses existing theorems.

- [Question and conventions](problem.md)
- [Written proof](paper.pdf) and [TeX source](paper.tex)
- [Finite checks](verify.py) and [recorded output](verification.txt)

Run `sh verify.sh` here with Python 3 to check the cyclic examples through order 64.

## Credit and reuse

If you build on this work, please credit Vlad-Andrei Pomirleanu and cite the result or the specific file you used. If you are unsure how to cite it or need different terms, [please get in touch][reuse-contact].

© 2026 **Vlad-Andrei Pomirleanu** · [MIT for code and formal proofs](../../../LICENSE) · [CC BY 4.0 for original text and figures][cc-by]

[reuse-contact]: https://github.com/sparklesviii23/solved-conjectures/issues/new
[cc-by]: https://creativecommons.org/licenses/by/4.0/

[↑ Solved Conjectures · The whole ledger](../../../README.md#ledger)
