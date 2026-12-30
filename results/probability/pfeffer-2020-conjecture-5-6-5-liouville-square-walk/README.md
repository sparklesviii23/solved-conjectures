# 316 · Pfeffer, Conjecture 5.6.5 - Transience and the vertex-degree threshold for the dyadic Liouville square graph

**Status: Disproved**

The proposed simple random walk is well defined for only part of the stated range.

- For $\sqrt 2\le Q<2$, all vertices have finite degree almost surely. The simple random walk is transient.
- For $0<Q<\sqrt 2$, infinitely many vertices have infinite degree almost surely. There is no uniform probability distribution on their countably infinite sets of neighbors.

The obstruction in the second range concerns the definition of the walk. It gives no example of a recurrent simple walk.

For every fixed $0<Q<2$, the graph with unit conductance on each edge admits a finite-energy flow from each vertex to infinity. The proof constructs this flow from line segments ending at points outside all retained squares.

## Files

- [Question and source](problem.md)
- [Written proof](paper.pdf) and [LaTeX source](paper.tex)
- [Rational checks](verify.py) and [recorded output](verification.txt)

Run `sh verify.sh` here with Python 3.10 or later and `shasum`. The checks test side adjacency, current conservation and the geometry of the circle averages on finite examples. The almost sure statements are proved in the paper.

## Credit and reuse

If you build on this work, please credit Vlad-Andrei Pomirleanu and cite the result or the specific file you used. If you are unsure how to cite it or need different terms, [please get in touch][reuse-contact].

© 2026 **Vlad-Andrei Pomirleanu** · [MIT for code and formal proofs](../../../LICENSE) · [CC BY 4.0 for original text and figures][cc-by]

[reuse-contact]: https://github.com/sparklesviii23/solved-conjectures/issues/new
[cc-by]: https://creativecommons.org/licenses/by/4.0/

[↑ Solved Conjectures · The whole ledger](../../../README.md#ledger)
