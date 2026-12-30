# 298 · Hendrey et al., Introduction - Unbounded bag pathwidth in optimal tree-decompositions of K₇-minor-free graphs

**Status: Disproved**

[Question](problem.md) · [Written proof](paper.pdf) · [LaTeX source](paper.tex) · [Check](verify.py)

Kevin Hendrey, Robert Hickingbotham, Jędrzej Hodor and David R. Wood ask if each proper minor-closed class has a uniform bound on the pathwidth of bags in some optimal tree-decomposition of each graph.

The answer is no. Add a complete ternary tree to one column of a square grid. Add two vertices adjacent to that column. Every optimal tree-decomposition has a bag that contains the entire tree. The graph has no $K_7$ minor. The height of the tree gives a lower bound on the pathwidth of the bag.

The proof also gives examples for each fixed additive allowance $c$ in the width. These graphs have no $K_{c+7}$ minor.

Run `sh verify.sh` here with Python 3. The check tests the decompositions and the lower bound for sets that meet all grid crosses on small examples. The written proof applies to all heights. Independent review is pending.

## Credit and reuse

If you build on this work, please credit Vlad-Andrei Pomirleanu and cite the result or the specific file you used. If you are unsure how to cite it or need different terms, [please get in touch][reuse-contact].

© 2026 **Vlad-Andrei Pomirleanu** · [MIT for code and formal proofs](../../../LICENSE) · [CC BY 4.0 for original text and figures][cc-by]

[reuse-contact]: https://github.com/sparklesviii23/solved-conjectures/issues/new
[cc-by]: https://creativecommons.org/licenses/by/4.0/

[↑ Solved Conjectures · The whole ledger](../../../README.md#ledger)
