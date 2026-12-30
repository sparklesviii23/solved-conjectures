# 243 · Gorshkov and Shpectorov, Problem 4.3 - Matsuo algebras have no common identity beyond commutativity

**Status: Proved**

The answer to Rowen’s question is negative. Fix any field of characteristic different from two and any allowed parameter $\eta$. Every polynomial that is nonzero after commutativity is imposed has a nonzero value in some Matsuo algebra. Thus there is no least degree for a further identity.

The proof uses symplectic transvections. A graph determines the inputs. A coefficient of the product records the parity of the edges across each split of the bracketed expression. One Fourier character identifies each bracketing. An inclusion-exclusion argument handles repeated variables, including over finite fields.

- [Question and conventions](problem.md)
- [Written proof](paper.pdf) and [TeX source](paper.tex)
- [Check](verify.py) and [results](verification.txt)

Run `sh verify.sh` here. The check tests the separating characters for all 11,465 multilinear bracketings on one to seven labels. It also computes 108,507 products over the field of order five for up to five labels.

## Credit and reuse

If you build on this work, please credit Vlad-Andrei Pomirleanu and cite the result or the specific file you used. If you are unsure how to cite it or need different terms, [please get in touch][reuse-contact].

© 2026 **Vlad-Andrei Pomirleanu** · [MIT for code and formal proofs](../../../LICENSE) · [CC BY 4.0 for original text and figures][cc-by]

[reuse-contact]: https://github.com/sparklesviii23/solved-conjectures/issues/new
[cc-by]: https://creativecommons.org/licenses/by/4.0/

[↑ Solved Conjectures · The whole ledger](../../../README.md#ledger)
