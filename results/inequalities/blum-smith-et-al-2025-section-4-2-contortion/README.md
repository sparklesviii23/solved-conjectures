# 211 · Blum-Smith et al., Section 4.2 - The power exponent for Euclidean contortion of finite groups is zero

**Status: Proved**

For a finite group $G$, the Euclidean contortion satisfies

$$
\Upsilon(G)\le C(1+\log |G|)^2
$$

with an absolute constant $C$. Thus every positive power of the group order gives an upper bound with a suitable constant. The infimum of the exponents is zero. This statement does not assert a uniform bound at exponent zero.

The proof averages a Gaussian kernel over each orbit at several scales. The weight at each scale depends on the fourth moment of the distances from a point to its translates. The estimate holds for every finite-dimensional orthogonal representation. The target Hilbert space can have infinite dimension.

- [Question and definitions](problem.md)
- [Written proof](paper.pdf) and [LaTeX source](paper.tex)
- [Verification script](verify.py) and [output](verification.txt)

Run `sh verify.sh` here. It checks numerical margins with fractions and tests the kernel estimates on cyclic and dihedral actions with floating-point arithmetic.

## Credit and reuse

If you build on this work, please credit Vlad-Andrei Pomirleanu and cite the result or the specific file you used. If you are unsure how to cite it or need different terms, [please get in touch][reuse-contact].

© 2026 **Vlad-Andrei Pomirleanu** · [MIT for code and formal proofs](../../../LICENSE) · [CC BY 4.0 for original text and figures][cc-by]

[reuse-contact]: https://github.com/sparklesviii23/solved-conjectures/issues/new
[cc-by]: https://creativecommons.org/licenses/by/4.0/

[↑ Solved Conjectures · The whole ledger](../../../README.md#ledger)
