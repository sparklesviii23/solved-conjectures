# 184 · Albiac, Ansorena, Berasategui and Berná, Question 7.3 - Renorming a greedy basis to have greedy constant at most 1 + ε

**Status: Proved**

For every greedy basis and every $\varepsilon>0$, there is an equivalent norm in which the same basis is 1-unconditional and $(1+\varepsilon)$-greedy.

A finite minimax argument gives weights on any prescribed coordinate set. Their sum is close to the size of the set. The weights transfer the contribution of the largest coefficients and keep the new norm equivalent to the original norm.

The norm depends on $\varepsilon$. The proof does not give a greedy constant of one.

- [Question and source](problem.md)
- [Written proof](paper.pdf) and [LaTeX source](paper.tex)
- [Finite transfer checks](verify.py) and [record](verification.txt)

Run `sh verify.sh` in this folder.

## Credit and reuse

If you build on this work, please credit Vlad-Andrei Pomirleanu and cite the result or the specific file you used. If you are unsure how to cite it or need different terms, [please get in touch][reuse-contact].

© 2026 **Vlad-Andrei Pomirleanu** · [MIT for code and formal proofs](../../../LICENSE) · [CC BY 4.0 for original text and figures][cc-by]

[reuse-contact]: https://github.com/sparklesviii23/solved-conjectures/issues/new
[cc-by]: https://creativecommons.org/licenses/by/4.0/

[↑ Solved Conjectures · The whole ledger](../../../README.md#ledger)
