# ANALYSIS-9: Introduction (first eigenvalue λ1,p(R^d))

**Status: PROVED**

Source: Liviu I. Ignat, Damián Pinasco, Julio D. Rossi, Angel San Antolin, *Decay estimates for nonlinear nonlocal diffusion problems in the whole space* (2012), [arXiv:1207.2565](https://arxiv.org/abs/1207.2565). Field: Analysis / PDE / Operator Algebras.

## Statement

Text as it appears in the source (copied from the PDF text layer; formulas can be imperfect):

> Due to the lack of compactness it is not known if the infimum is achieved. Hence we do not have an existence result for eigenfunctions, but we still call λ1,p (Rd ) the first eigenvalue for this problem because it is defined in an analogous way the local case.

## Result

Answered completely (the question: is the infimum defining lambda_{1,p}(R^d) attained, for K(x,y) = psi(y-Ax) + psi(x-Ay)). For 1 < p < infinity it is never attained (strict convexity of L^p forces u to be invariant under a positive-measure set of translations, so u = 0). For p = 1 it is attained if and only if all eigenvalues of A have modulus > 1 or all have modulus < 1 (minimizer: indicator of a large ball for an adapted norm). Non-attainment in the remaining p = 1 cases (|det A| = 1, or eigenvalues on both sides of / on the unit circle) follows from a growth lemma: if B has an eigenvalue of modulus >= 1, |Z| > 0, and Bx + z in S for a.e. (x,z) in S x Z, then |S| = infinity (random walk X_j = B X_{j-1} + Z_j stays in S; its density is positive on B^k S' + sum B^m Z', whose measure grows like (k-1)^l by a fibre argument and Brunn-Minkowski on the expanding generalized eigenspace). Level sets {u > t} of a minimizer would satisfy this inclusion with B = A^{-1} (|det A| > 1) or B = A (|det A| < 1).

## Files

* [`paper.pdf`](paper.pdf): the note with the full argument.
* [`paper.md`](paper.md): the same note in Markdown.
* [`paper.tex`](paper.tex): LaTeX source.

## Replay

Run from this folder:

```bash
none (proof in paper.pdf)
```

## Credit and reuse

If you build on this work, please credit Vlad-Andrei Pomirleanu and cite the result or the specific file you used. If you are unsure how to cite it or need different terms, [please get in touch][reuse-contact].

© 2026 **Vlad-Andrei Pomirleanu** · [MIT for code and formal proofs](../../../LICENSE) · [CC BY 4.0 for original text and figures][cc-by]

[reuse-contact]: https://github.com/sparklesviii23/solved-conjectures/issues/new
[cc-by]: https://creativecommons.org/licenses/by/4.0/

[↑ Solved Conjectures · The whole ledger](../../../README.md#ledger)
