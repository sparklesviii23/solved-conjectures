# ALGEBRA-23: Conjecture 3.14

**Status: DISPROVED**

Source: Alexandru Dimca, Dorin Popescu, *Hilbert series and Lefschetz properties of dimension one almost complete intersections* (2014), [arXiv:1403.5921](https://arxiv.org/abs/1403.5921). Field: Commutative Algebra.

## Statement

Text as it appears in the source (copied from the PDF text layer; formulas can be imperfect):

> For any projective degree d hypersurface V : f = 0 in P^n having only isolated singularities, one has st(V) = deg G ≥ deg F = (n + 1)(d − 2) − ct(V).

## Result

The conjecture st(V) >= (n+1)(d-2) - ct(V) for hypersurfaces with only isolated singularities is false for every n >= 3 (the case n = 2 is a published theorem). Counterexample in P^3: f = x^3 z + y^3 w + x^2 y^2 + z^2 w^2 (d = 4, so (n+1)(d-2) = 8) is irreducible with exactly two singular points e_z, e_w, each of Tjurina number 10, so tau = 20; the Milnor algebra has Hilbert function 1, 4, 10, 16, 20, 20, ... against 1, 4, 10, 16, 19, 16, ... for a smooth quartic, so ct = 3 and st = 4 < 5 = 8 - ct. Adding x_4^4 + ... + x_n^4 (Thom-Sebastiani) gives tau = 20 * 3^(n-3), ct = 3, st = 2n - 2 < 2n - 1 for every n >= 3. Verified over Q by exact linear algebra and Singular; the conventions were checked against the source's own Example 3.12. Proved: a violation happens exactly when dim (S/I)_j = dim M(f_s)_j for all j <= ct + 1, with consequences (the conjecture holds for cubic surfaces, cubic threefolds, and whenever ct >= (T-1)/2). None of 49 classical nodal hypersurfaces violates it.

## Replay

Run from this folder:

```bash
read result.md; zsh special/replay.sh
```

## Credit and reuse

If you build on this work, please credit Vlad-Andrei Pomirleanu and cite the result or the specific file you used. If you are unsure how to cite it or need different terms, [please get in touch][reuse-contact].

© 2026 **Vlad-Andrei Pomirleanu** · [MIT for code and formal proofs](../../../LICENSE) · [CC BY 4.0 for original text and figures][cc-by]

[reuse-contact]: https://github.com/sparklesviii23/solved-conjectures/issues/new
[cc-by]: https://creativecommons.org/licenses/by/4.0/

[↑ Solved Conjectures · The whole ledger](../../../README.md#ledger)
