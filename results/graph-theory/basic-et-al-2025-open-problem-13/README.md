# 271 · Bašić et al., Open Problem 13 - When the sight and inference numbers agree in limited-visibility cops and robbers

**Status: Proved**

There is a finite graph-labeling criterion for equality.
For each team size, build a graph from tuples of vertices and subsets outside their visibility balls.
One edge relation records sets that neither intersect nor have an edge between them.
The other records covers of the intersection of two unseen regions.

The two numbers agree exactly when every one of these graphs that permits the first labeling also permits the labeling with the singleton restriction.
The proof gives the local sign rules and a test by propagation.
The auxiliary graphs can be exponentially large.

For cycles the answer has a short form.
At visibility $\ell$, the only exceptional cycle has $2\ell+3$ vertices.
The proof also characterizes the one-cleaner case for graphs with minimum degree at least two and girth at least $2\ell+3$.

- [Question, rules and source](problem.md)
- [Written proof](paper.pdf) and [LaTeX source](paper.tex)
- [Independent comparison](verify.py) and [record](verification.txt)

Run `sh verify.sh` here.
The check compares sign propagation with a direct simulation of gas spread on all labeled simple graphs with one through five vertices for visibility one and two.
It also tests the cycle formula through order nine.

## Credit and reuse

If you build on this work, please credit Vlad-Andrei Pomirleanu and cite the result or the specific file you used. If you are unsure how to cite it or need different terms, [please get in touch][reuse-contact].

© 2026 **Vlad-Andrei Pomirleanu** · [MIT for code and formal proofs](../../../LICENSE) · [CC BY 4.0 for original text and figures][cc-by]

[reuse-contact]: https://github.com/sparklesviii23/solved-conjectures/issues/new
[cc-by]: https://creativecommons.org/licenses/by/4.0/

[↑ Solved Conjectures · The whole ledger](../../../README.md#ledger)
