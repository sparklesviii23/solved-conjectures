# B-IR-1: Conjecture 4.5

**Status: DISPROVED**

Source: Paltin Ionescu, Francesco Russo, *On dual defective manifolds* (2012), [arXiv:1209.2049](https://arxiv.org/abs/1209.2049). Field: Algebraic Geometry.

## Statement

Text as it appears in the source (copied from the PDF text layer; formulas can be imperfect):

> ([IR2]) Assume X is a LQELM with Pic(X) ≅ Z⟨H⟩. Then X is obtained by linear sections and/or isomorphic projections from a rational homogeneous manifold, in its natural minimal embedding.

## Result

Counterexample (reading 'linear section' as a section of the expected dimension): X = the closure of the G2-orbit of [v_omega1 + v_omega2] in P^20, a smooth horospherical variety of dimension 7 with Pic X = Z<H>, linearly normal, with secant variety of dimension 14 (secant defect 1) and a smooth conic through two general points, so X is LQEL. It is not obtained by linear sections of expected dimension and isomorphic projections from a rational homogeneous manifold: such a Z would have coindex 4, hence be G(3,6), G(2,7) or OG(2,7); h^0(O(1)) - dim forces OG(2,7) itself, but X has a 3-dimensional family of lines through a special point, while OG(2,7) has a 2-dimensional family through every point. Positive results: the conjecture holds when the secant defect is >= n - 4 and when it is >= n/2 (Fujita, Mukai/Mella, Fu's bound, divisibility and Zak's classification), hence for all n <= 6. Exact computer certificate.

## Replay

Run from this folder:

```bash
read answer.md; python3 -I g2exact.py (about 4 minutes)
```

## Credit and reuse

If you build on this work, please credit Vlad-Andrei Pomirleanu and cite the result or the specific file you used. If you are unsure how to cite it or need different terms, [please get in touch][reuse-contact].

© 2026 **Vlad-Andrei Pomirleanu** · [MIT for code and formal proofs](../../../LICENSE) · [CC BY 4.0 for original text and figures][cc-by]

[reuse-contact]: https://github.com/sparklesviii23/solved-conjectures/issues/new
[cc-by]: https://creativecommons.org/licenses/by/4.0/

[↑ Solved Conjectures · The whole ledger](../../../README.md#ledger)
