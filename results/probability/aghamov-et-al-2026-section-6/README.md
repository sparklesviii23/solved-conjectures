# 149 · Aghamov et al., Section 6 - Generic faithfulness of binary dynamic Bayesian networks with shared transition tables

**Status: Proved**

For a fixed finite binary template, the parameters with any unfaithful current-slice conditional independence at any finite time form a Lebesgue-null set. The result permits edges within a slice and the reuse of every transition table.

The proof gives one family of probability tables for all vertices. Two copies of a moment expansion cancel except where their demands connect the two test vertices. A merge then gives a positive term of lower degree than any negative term.

- [Question and source](problem.md)
- [Written proof](paper.pdf) and [LaTeX source](paper.tex)
- [Exact finite checks](verify.py) and [recorded output](verification.txt)

Run **sh verify.sh**. It sums all binary assignments on every directed acyclic graph with a fixed topological order through five vertices. It compares each two-variable test with separation in the ancestral moral graph.

## Credit and reuse

If you build on this work, please credit Vlad-Andrei Pomirleanu and cite the result or the specific file you used. If you are unsure how to cite it or need different terms, [please get in touch][reuse-contact].

© 2026 **Vlad-Andrei Pomirleanu** · [MIT for code and formal proofs](../../../LICENSE) · [CC BY 4.0 for original text and figures][cc-by]

[reuse-contact]: https://github.com/sparklesviii23/solved-conjectures/issues/new
[cc-by]: https://creativecommons.org/licenses/by/4.0/

[↑ Solved Conjectures · The whole ledger](../../../README.md#ledger)
