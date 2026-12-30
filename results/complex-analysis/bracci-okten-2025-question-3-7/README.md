# 225 · Bracci and Ökten, Question 3.7 - A non-visible bounded convex domain with continuous extension of every complex geodesic

**Status: Proved**

There is a bounded convex domain in $\mathbb C^2$ that fails visibility for the Kobayashi distance. Each complex geodesic extends continuously to the closed unit disc.

The boundary contains a disc in the plane $z=1$. Near that disc, two points can approach distinct boundary points while their Kobayashi distance stays bounded. This proves failure of visibility.

For each geodesic, the coordinates $z$ and $(1-z)w$ extend continuously. A holomorphic left inverse gives a boundary identity for $w$. The identity controls both the modulus and the argument at points where $z=1$.

This answers the existence question in Question 3.7. It gives a negative answer to the equivalent question of whether individual continuous extension implies visibility.

- [Question and source](problem.md)
- [Written proof](paper.pdf) and [LaTeX source](paper.tex)
- [Arithmetic checks](verify.py) and [output](verification.txt)

Run `sh verify.sh` here. The checks concern the domain and the boundary identity. The extension argument is in the written proof.

## Credit and reuse

If you build on this work, please credit Vlad-Andrei Pomirleanu and cite the result or the specific file you used. If you are unsure how to cite it or need different terms, [please get in touch][reuse-contact].

© 2026 **Vlad-Andrei Pomirleanu** · [MIT for code and formal proofs](../../../LICENSE) · [CC BY 4.0 for original text and figures][cc-by]

[reuse-contact]: https://github.com/sparklesviii23/solved-conjectures/issues/new
[cc-by]: https://creativecommons.org/licenses/by/4.0/

[↑ Solved Conjectures · The whole ledger](../../../README.md#ledger)
