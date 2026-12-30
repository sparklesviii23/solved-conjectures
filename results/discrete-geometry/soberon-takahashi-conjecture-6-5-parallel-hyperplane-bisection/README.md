# 283 · Soberón and Takahashi, Conjecture 6.5 - Four planar measures that three parallel lines cannot bisect

**Status: Disproved**

[Problem and sources](problem.md) · [Written proof](paper.pdf) · [LaTeX source](paper.tex) · [Exact checks](verify.py)

Four smooth, strictly positive probability densities in the plane give a counterexample to the parallel-hyperplane bisection conjecture. This is also the question listed as Sadovek, Conjecture 2.4.

Two of the densities are small perturbations of a radial Gaussian. Their half-plane integrals give two power sums. For three distinct cuts, these sums are incompatible. For two cuts, they force a centered strip. The other two measures give that strip different masses.

The construction extends to every even dimension when $k$ is 0 or 3 modulo 4. The proof also gives compactly supported examples.

Run **sh verify.sh** with Python 3 to check the polynomial identities and finite instances of the coefficient construction. The proof treats every direction and every offset. External review is pending.

## Credit and reuse

If you build on this work, please credit Vlad-Andrei Pomirleanu and cite the result or the specific file you used. If you are unsure how to cite it or need different terms, [please get in touch][reuse-contact].

© 2026 **Vlad-Andrei Pomirleanu** · [MIT for code and formal proofs](../../../LICENSE) · [CC BY 4.0 for original text and figures][cc-by]

[reuse-contact]: https://github.com/sparklesviii23/solved-conjectures/issues/new
[cc-by]: https://creativecommons.org/licenses/by/4.0/

[↑ Solved Conjectures · The whole ledger](../../../README.md#ledger)
