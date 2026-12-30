# ALGEBRA-14: Question 4 (Bicrossed Kaplansky's tenth conjecture)

**Status: DISPROVED**

Source: A. L. Agore, C. G. Bontea, G. Militaru, *Classifying bicrossed products of Hopf algebras* (2012), [arXiv:1205.6110](https://arxiv.org/abs/1205.6110). Field: Algebra & Yang-Baxter.

## Statement

Text as it appears in the source (copied from the PDF text layer; formulas can be imperfect):

> Let A and H be two finite dimensional Hopf algebras. Is the set of types of isomorphisms of all bicrossed products A ⊲⊳ H finite?

## Result

Negative answer over C. For N > 2, N | M, M != N, the Andruskiewitsch-Schneider liftings H_lambda of a quantum plane over Z_M x Z_M (root-vector parameters 1, linking parameter lambda) all factorize through the same two Hopf subalgebras A_i = <g_i, a_i> of dimension MN (PBW basis), so H_lambda = A_1 bicrossed A_2; a Hopf isomorphism H_lambda -> H_lambda' forces lambda^N = lambda'^N. Hence infinitely many isomorphism types of bicrossed products of two fixed Hopf algebras (e.g. dimension 324 from two 18-dimensional algebras). Uses AS 1998 (math/9803058), Section 5 and the remark after Theorem 6.1.

## Files

* [`paper.pdf`](paper.pdf): the note with the full argument.
* [`paper.md`](paper.md): the same note in Markdown.
* [`paper.tex`](paper.tex): LaTeX source.

## Replay

Run from this folder:

```bash
(proof only; see paper.tex)
```

## Credit and reuse

If you build on this work, please credit Vlad-Andrei Pomirleanu and cite the result or the specific file you used. If you are unsure how to cite it or need different terms, [please get in touch][reuse-contact].

© 2026 **Vlad-Andrei Pomirleanu** · [MIT for code and formal proofs](../../../LICENSE) · [CC BY 4.0 for original text and figures][cc-by]

[reuse-contact]: https://github.com/sparklesviii23/solved-conjectures/issues/new
[cc-by]: https://creativecommons.org/licenses/by/4.0/

[↑ Solved Conjectures · The whole ledger](../../../README.md#ledger)
