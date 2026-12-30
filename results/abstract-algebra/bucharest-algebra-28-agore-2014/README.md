# ALGEBRA-28: Question 1

**Status: PROVED**

Source: A. L. Agore, G. Militaru, *Jacobi and Poisson algebras* (2014), [arXiv:1406.3529](https://arxiv.org/abs/1406.3529). Field: Algebra & Yang-Baxter.

## Statement

Text as it appears in the source (copied from the PDF text layer; formulas can be imperfect):

> Does there exist a finite dimensional Jacobi algebra A which is Frobenius both as an associative algebra and as a algebra Lie, but is not Frobenius as a Jacobi algebra?

## Result

Affirmative answer (such an algebra exists). A = k[x,y]/(x^2,y^2), char k ≠ 2,3, with [f,g] = fE(g) − gE(f), E = x∂x − y∂y, is Frobenius as an associative algebra and as a Lie algebra (diamond algebra, B(1,xy)=1, B(x,y)=−2), but every integral vanishes on x, y, xy, so A is not Frobenius as a Jacobi algebra. Exact check: code/verify.py.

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
