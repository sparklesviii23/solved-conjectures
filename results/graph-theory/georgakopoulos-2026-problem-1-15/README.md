# 260 · Georgakopoulos, Problem 1.15 - A Cayley graph with no asymptotic spanning tree

**Status: Proved**

The answer is no. In the standard Cayley graph of $\mathbb Z^2 * \mathbb Z$, every connected subtree of finite covering radius contains all vertices. No such tree can satisfy the diameter condition even for $d=1$.

Two paths in the grid go around a large square on opposite sides. A bounded diameter for tree paths between neighbors would force one tree path to stay close to both detours. The projection to the grid rules this out.

The proof also gives a criterion for Cayley graphs with a finite vertex cut that leaves two infinite components. The one-ended case is separate.

- [Question and source](problem.md)
- [Written proof](paper.pdf) and [TeX source](paper.tex)
- [Finite checks](verify.py) and [recorded output](verification.txt)

Run `sh verify.sh` here with Python 3 to check the free product normal forms in a finite ball and the grid obstruction for $1\le D\le64$.

## Credit and reuse

If you build on this work, please credit Vlad-Andrei Pomirleanu and cite the result or the specific file you used. If you are unsure how to cite it or need different terms, [please get in touch][reuse-contact].

© 2026 **Vlad-Andrei Pomirleanu** · [MIT for code and formal proofs](../../../LICENSE) · [CC BY 4.0 for original text and figures][cc-by]

[reuse-contact]: https://github.com/sparklesviii23/solved-conjectures/issues/new
[cc-by]: https://creativecommons.org/licenses/by/4.0/

[↑ Solved Conjectures · The whole ledger](../../../README.md#ledger)
