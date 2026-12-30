# ALGEBRA-60: Conjecture 1.2

**Status: PROVED**

Source: Silviu Bălănescu, Mircea Cimpoeaş, *On the Hilbert depth of quadratic and cubic functions* (2024), [arXiv:2402.01478](https://arxiv.org/abs/2402.01478). Field: Commutative Algebra.

## Statement

Text as it appears in the source (copied from the PDF text layer; formulas can be imperfect):

> For any n ≥ 1, there exists a constant C(n) > 0 such that hdepth(h) ≤ C(n) for any h ∈ H_0 with h(j) = a_n j^n + · · · + a_1 n + a_0, a_i ∈ Z and a_0 > 0. [sic: 'a_1 n' as printed, presumably a_1 j]

## Result

Proved for every n with C(n) = 3(n+1)^2 − 1, real coefficients allowed: identity Σ_{k=1}^{n+1} e_{n+1−k} β^d_k(h) = −e_{n+1} h(0) with e_m = [w^m](1−2w)^{n+1}(1−w)^{−d−1}, and e_m > 0 for d = 3(n+1)^2; plus monotonicity β^{d−1}_k = Σ_{i≤k} β^d_i. Exact LP gives sharp C(n) = 4, 8, 12, 16 for n = 1..4.

## Files

* [`paper.pdf`](paper.pdf): the note with the full argument.
* [`paper.md`](paper.md): the same note in Markdown.
* [`paper.tex`](paper.tex): LaTeX source.
* [`code/`](code/): scripts for the computations.

## Credit and reuse

If you build on this work, please credit Vlad-Andrei Pomirleanu and cite the result or the specific file you used. If you are unsure how to cite it or need different terms, [please get in touch][reuse-contact].

© 2026 **Vlad-Andrei Pomirleanu** · [MIT for code and formal proofs](../../../LICENSE) · [CC BY 4.0 for original text and figures][cc-by]

[reuse-contact]: https://github.com/sparklesviii23/solved-conjectures/issues/new
[cc-by]: https://creativecommons.org/licenses/by/4.0/

[↑ Solved Conjectures · The whole ledger](../../../README.md#ledger)
