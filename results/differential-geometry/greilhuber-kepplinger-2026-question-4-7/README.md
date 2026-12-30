# 267 · Greilhuber and Kepplinger, Question 4.7 - Eight is the least multiplicity of an unstable Laplace eigenvalue on a closed connected manifold

**Status: Proved**

On a closed connected smooth Riemannian manifold, an unstable Laplace eigenvalue cannot have multiplicity seven.
The least possible multiplicity is eight.
The square flat torus gives equality.

The proof compares two maps into unit spheres.
The eigenfunction equation gives a zero weighted trace for each second fundamental form.
In rank two the Gauss equation then forces the forms to vanish.
This gives a linear dependence between eigenfunctions.

The assertion concerns arbitrary changes of metric.
The conformal version has a different threshold.

## If disconnected manifolds are allowed

Multiplicity seven can occur in that setting.
Take the disjoint union of a round three-sphere of radius $\sqrt{3}$ and the product of a round two-sphere of radius $\sqrt{2}$ with a circle of radius $1/2$.
For the nonnegative Laplacian, eigenvalue one has multiplicities four and three on those two components.
For equal-norm eigenfunctions $u,v$ supported on different components, $u+v$ and $u-v$ are orthogonal.
Their squares agree, and their differential tensors agree.
This gives an instability relation.

## Files

- [Question and conventions](problem.md)
- [Written proof](paper.pdf) and [LaTeX source](paper.tex)
- [Finite check](verify.py) and [recorded output](verification.txt)

Run `sh verify.sh` here with Python 3 and shasum.
The check tests the algebra in the rank-two argument and verifies the exact torus example.

## Credit and reuse

If you build on this work, please credit Vlad-Andrei Pomirleanu and cite the result or the specific file you used. If you are unsure how to cite it or need different terms, [please get in touch][reuse-contact].

© 2026 **Vlad-Andrei Pomirleanu** · [MIT for code and formal proofs](../../../LICENSE) · [CC BY 4.0 for original text and figures][cc-by]

[reuse-contact]: https://github.com/sparklesviii23/solved-conjectures/issues/new
[cc-by]: https://creativecommons.org/licenses/by/4.0/

[↑ Solved Conjectures · The whole ledger](../../../README.md#ledger)
