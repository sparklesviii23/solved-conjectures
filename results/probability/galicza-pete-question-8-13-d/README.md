# 147 · Galicza–Pete, Question 8.13(d) - Infinite expected coding volume for perfect matchings on the 3-regular tree

**Status: Proved**

Every automorphism-equivariant finitary factor of iid producing a perfect matching of the 3-regular tree has infinite expected coding volume. In fact, for some constant $c>0$ depending on the coding, the radius satisfies $\Pr(R\ge r)\ge c\,2^{-r}$ for all sufficiently large $r$.

A change to one iid label has positive probability of changing the matching. On a tree, the changed edges then include a path infinite in both directions. Each sufficiently distant sphere must contain a vertex whose coding ball reaches the resampled label.

- [Question and source](problem.md)
- [Written proof](paper.pdf) and [LaTeX source](paper.tex)
- [Finite checks](verify.py) and [recorded output](verification.txt)

Run **sh verify.sh**. The checks concern sphere sizes and alternating paths. The probability argument is in the written proof.

## Credit and reuse

If you build on this work, please credit Vlad-Andrei Pomirleanu and cite the result or the specific file you used. If you are unsure how to cite it or need different terms, [please get in touch][reuse-contact].

© 2026 **Vlad-Andrei Pomirleanu** · [MIT for code and formal proofs](../../../LICENSE) · [CC BY 4.0 for original text and figures][cc-by]

[reuse-contact]: https://github.com/sparklesviii23/solved-conjectures/issues/new
[cc-by]: https://creativecommons.org/licenses/by/4.0/

[↑ Solved Conjectures · The whole ledger](../../../README.md#ledger)
