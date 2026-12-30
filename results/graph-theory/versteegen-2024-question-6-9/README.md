# 194 · Versteegen, Question 6.9 - Connected graphs with cop number and independence number equal to k

**Status: Proved**

For every positive integer k, a finite connected graph has cop number, domination number, and independence number all equal to k. The construction uses k cliques. For k at least two, each clique has $q^2$ vertices, where q is an odd prime greater than $2(k-1)$.

Against fewer than k cops, the robber can move to a clique with no cop. The robber has q choices there when moving from a different clique. Each cop can block at most two of these choices. One cop in each clique suffices for capture.

- [Question and source](problem.md)
- [Written proof](paper.pdf) and [LaTeX source](paper.tex)
- [Graph construction and checks](verify.py) and [record](verification.txt)

Run `sh verify.sh` in this folder.

## Credit and reuse

If you build on this work, please credit Vlad-Andrei Pomirleanu and cite the result or the specific file you used. If you are unsure how to cite it or need different terms, [please get in touch][reuse-contact].

© 2026 **Vlad-Andrei Pomirleanu** · [MIT for code and formal proofs](../../../LICENSE) · [CC BY 4.0 for original text and figures][cc-by]

[reuse-contact]: https://github.com/sparklesviii23/solved-conjectures/issues/new
[cc-by]: https://creativecommons.org/licenses/by/4.0/

[↑ Solved Conjectures · The whole ledger](../../../README.md#ledger)
