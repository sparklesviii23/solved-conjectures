# 176 · Mramor, question after Theorem 2.1.7 - Pathwise uniqueness for the projected diffusion on the unit ball

**Status: Proved**

For equation (2.2), pathwise uniqueness holds under the full boundary condition

$$2g(1)\ge (n-1)\gamma(1)^2.$$

Two solutions with the same initial point and Brownian motion agree almost surely at all times. This includes initial points on the sphere and the small positive drift range left open after Theorem 2.1.7.

The proof separates the direction from the squared radial deficit. A power of the deficit supplies a negative drift. Two distance terms let this drift control the singular part of the diffusion estimate.

- [Question and source](problem.md)
- [Written proof](paper.pdf) and [LaTeX source](paper.tex)
- [Exact checks of the inequalities](verify.py) and [record](verification.txt)

Run `sh verify.sh` in this folder.

## Credit and reuse

If you build on this work, please credit Vlad-Andrei Pomirleanu and cite the result or the specific file you used. If you are unsure how to cite it or need different terms, [please get in touch][reuse-contact].

© 2026 **Vlad-Andrei Pomirleanu** · [MIT for code and formal proofs](../../../LICENSE) · [CC BY 4.0 for original text and figures][cc-by]

[reuse-contact]: https://github.com/sparklesviii23/solved-conjectures/issues/new
[cc-by]: https://creativecommons.org/licenses/by/4.0/

[↑ Solved Conjectures · The whole ledger](../../../README.md#ledger)
