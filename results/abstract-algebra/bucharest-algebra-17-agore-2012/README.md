# ALGEBRA-17: Question 2

**Status: PROVED**

Source: A. L. Agore, G. Militaru, *Classifying complements for Hopf algebras and Lie algebras* (2012), [arXiv:1205.6564](https://arxiv.org/abs/1205.6564). Field: Algebra & Yang-Baxter.

## Statement

Text as it appears in the source (copied from the PDF text layer; formulas can be imperfect):

> Does there exist an example of an extension of finite dimensional Hopf algebras A ⊂ E having an infinite factorization index [E : A]_f ?

## Result

Yes: over a field k of characteristic p >= 3 with infinitely many square classes (e.g. k = F_p(t)), the extension A = u(b) of dimension p^2 inside E = u(sl_2) of dimension p^3 (restricted enveloping algebras, b = span(h, e)) has infinite factorization index. For each d in k, H_d = k[f + d e] is a Hopf subalgebra with A tensor H_d -> E bijective (PBW), (f + d e)^p = d^((p-1)/2) (f + d e) (Jacobson's formula), and H_d is isomorphic to H_d' exactly when d/d' is a square; so [E : A]_f >= 1 + |k^x / k^x2| = infinity. In contrast, in characteristic 0 every extension of finite-dimensional Hopf algebras has finite index (at most n^m, through the deformation maps A* -> Z(H*) and Cartier's theorem), and over finite fields the index is finite. Open: algebraically closed fields of characteristic p, and characteristic 2.

## Replay

Run from this folder:

```bash
read answer.md; python -I verify_sl2.py && python -I controls.py
```

## Credit and reuse

If you build on this work, please credit Vlad-Andrei Pomirleanu and cite the result or the specific file you used. If you are unsure how to cite it or need different terms, [please get in touch][reuse-contact].

© 2026 **Vlad-Andrei Pomirleanu** · [MIT for code and formal proofs](../../../LICENSE) · [CC BY 4.0 for original text and figures][cc-by]

[reuse-contact]: https://github.com/sparklesviii23/solved-conjectures/issues/new
[cc-by]: https://creativecommons.org/licenses/by/4.0/

[↑ Solved Conjectures · The whole ledger](../../../README.md#ledger)
