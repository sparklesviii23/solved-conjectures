# 286 · Geniet and Giocanti, Section 8.2 - Bounding the basis number of a graph by its clique-width

**Status: Proved**

A graph of clique-width $k\ge 1$ has a binary cycle basis in which each edge occurs in at most $O(k^5)$ cycles. This answers the question on hereditary classes in *Basis Number of Graphs Excluding Minors*.

The [proof](paper.pdf) uses the treewidth bound in Corollary 1.8 of the source. It constructs an auxiliary graph of treewidth at most $4k-1$. Each edge of the original graph has at most five preimages. Four-cycles supply the remaining generators of the cycle space. Each edge occurs in at most eight of these four-cycles.

See the [problem statement](problem.md) and the [proof source](paper.tex).

## Checks

Run `sh verify.sh` here with Python 3.10 or later and shasum. The check compares the generated space with the binary cycle space in 47,449 graph and tree combinations. It includes all labelled graphs through six vertices. It tests all ordered tree shapes through five vertices for the fixed leaf order, and one shape on six vertices.

## Credit and reuse

If you build on this work, please credit Vlad-Andrei Pomirleanu and cite the result or the specific file you used. If you are unsure how to cite it or need different terms, [please get in touch][reuse-contact].

© 2026 **Vlad-Andrei Pomirleanu** · [MIT for code and formal proofs](../../../LICENSE) · [CC BY 4.0 for original text and figures][cc-by]

[reuse-contact]: https://github.com/sparklesviii23/solved-conjectures/issues/new
[cc-by]: https://creativecommons.org/licenses/by/4.0/

[↑ Solved Conjectures · The whole ledger](../../../README.md#ledger)
