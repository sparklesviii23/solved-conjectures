# 103 · Coutinho–Guo, Open Problem 4.1 - Infinitely many graphs with average mixing matrix of rank two

**Status: Proved**

[Question](problem.md) · [Written proof](paper.pdf) · [LaTeX source](paper.tex) · [Exact checks](verify.py)

The finiteness question has a negative answer. For every integer $r\ge4$, the construction gives a connected simple graph on $2^{32r+1}$ vertices. Its adjacency spectrum is simple and the average mixing matrix of the continuous-time quantum walk has rank two.

The vertices form two copies of a binary vector space. Walsh characters reduce the adjacency matrix to two-by-two blocks. The proof recovers each character from the trace and discriminant of its block. This prevents different blocks from sharing an eigenvalue.

Run **sh verify.sh** with Python 3 to check the starting table and sample the spectral construction without building the large graphs. The function **adjacent** tests a pair of vertices from their layer and binary vector labels. The proof covers all frequencies and all parameters. External review is pending. No claim of priority is made.

## Credit and reuse

If you build on this work, please credit Vlad-Andrei Pomirleanu and cite the result or the specific file you used. If you are unsure how to cite it or need different terms, [please get in touch][reuse-contact].

© 2026 **Vlad-Andrei Pomirleanu** · [MIT for code and formal proofs](../../../LICENSE) · [CC BY 4.0 for original text and figures][cc-by]

[reuse-contact]: https://github.com/sparklesviii23/solved-conjectures/issues/new
[cc-by]: https://creativecommons.org/licenses/by/4.0/

[↑ Solved Conjectures · The whole ledger](../../../README.md#ledger)
