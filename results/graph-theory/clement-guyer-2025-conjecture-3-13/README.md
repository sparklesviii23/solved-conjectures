# 230 · Clément and Guyer, Conjecture 3.13 - A sharp path bound for two-connected cubic acyclic digraphs

**Status: Proved**

An acyclic orientation of a simple two-connected cubic graph on $2n$ vertices with one source and one sink has at most $3^{n/2}+1$ paths from source to sink. Equality holds for a chain of four-vertex blocks with one direct edge when $n$ is even.

The proof tracks the sum and maximum of path counts on the edges that cross a cut in a topological ordering. At a split the count on one edge is copied. At a merge two counts are added. A suitable choice of ordering controls the cuts with just two edges.

- [Question and source](problem.md)
- [Written proof](paper.pdf) and [LaTeX source](paper.tex)
- [Exhaustive check](verify.py) and [output](verification.txt)

Run `sh verify.sh` here. The check covers all eligible topologically ordered graphs through ten vertices and 100 examples that attain equality.

## Credit and reuse

If you build on this work, please credit Vlad-Andrei Pomirleanu and cite the result or the specific file you used. If you are unsure how to cite it or need different terms, [please get in touch][reuse-contact].

© 2026 **Vlad-Andrei Pomirleanu** · [MIT for code and formal proofs](../../../LICENSE) · [CC BY 4.0 for original text and figures][cc-by]

[reuse-contact]: https://github.com/sparklesviii23/solved-conjectures/issues/new
[cc-by]: https://creativecommons.org/licenses/by/4.0/

[↑ Solved Conjectures · The whole ledger](../../../README.md#ledger)
