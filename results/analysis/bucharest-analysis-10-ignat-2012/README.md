# ANALYSIS-10: Introduction (general diffeomorphism)

## Sharp distinction between the diffusion decay estimates and their corrected version

**Pomirleanu Vlad-Andrei** · **Proposed counterexample**

A nonlocal diffusion process moves mass between separated regions. The printed decay estimates can fail even when a spectral gap is present. A nonlinear change of coordinates exposes the failure, and the corrected estimates identify which rates the energy argument supports.

[Paper (PDF)](report/paper.pdf) · [Read online](report/paper.md) · [LaTeX source](report/paper.tex) · [Report files](report/)

[Original question](https://arxiv.org/abs/1207.2565) · [Bucharest reports](../../../research/bucharest-reports/README.md)

---

Source: Liviu I. Ignat, Damián Pinasco, Julio D. Rossi, Angel San Antolin, *Decay estimates for nonlinear nonlocal diffusion problems in the whole space* (2012), [arXiv:1207.2565](https://arxiv.org/abs/1207.2565). Field: Analysis / PDE / Operator Algebras.

## Statement

Text as it appears in the source (copied from the PDF text layer; formulas can be imperfect):

> The extension of these results to the case of a general diffeomorphism a of Rd is left as an open problem.

## Earlier result

Partial extension to nonlinear diffeomorphisms a (paper.pdf). (1) If 0 < alpha <= |det D(a^{-1})| <= beta, then lambda_{1,p}(a) >= 2 dist(1,[alpha^{1/p},beta^{1/p}])^p int psi (reverse triangle inequality after the substitution y = a(x)+z). Hence the decay estimates of Theorem 1.2 (algebraic for p > 2, exponential for 1 < p <= 2) hold whenever |det Da| stays uniformly above 1 or uniformly below 1, since their proof uses only lambda_{1,q} > 0 for q >= p, symmetry, comparison and L^1/L^infty contraction. (2) If a - A is bounded for an invertible matrix A, then lambda_{1,p}(a) <= lambda_{1,p}(A) (scaling argument of the source's Lemma 3.3 plus its minimizing sequence); if also |det Da| = |det A| everywhere, the linear formula 2| |det A|^{-1/p} - 1 |^p int psi holds exactly (e.g. a = A o (x1 + sin x2, x2, ...)). Open: Jacobian on both sides of 1, and a not asymptotically linear.

## Earlier files

* [`paper.pdf`](paper.pdf): the note with the full argument.
* [`paper.md`](paper.md): the same note in Markdown.
* [`paper.tex`](paper.tex): LaTeX source.

## Earlier verification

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
