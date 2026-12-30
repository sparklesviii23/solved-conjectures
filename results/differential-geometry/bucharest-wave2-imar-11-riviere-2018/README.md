# WAVE2_IMAR-11: Remark 4 (conjecture)

**Status: DISPROVED**

Source: Alain Rivière, Joël Rouyer, Costin Vîlcu, Tudor Zamfirescu, *Double normals of most convex bodies* (2018), [arXiv:1804.07015](https://arxiv.org/abs/1804.07015). Field: Complex & Differential Geometry.

## Statement

Text as it appears in the source (copied from the PDF text layer; formulas can be imperfect):

> Remark 4. We conjecture that, in the case d = 2, dimP L (K) cannot exceed 3/4 for any K ∈ K. Obviously the conjecture implies the equality in Theorem 5.

## Result

Remark 4 (bodies in R^3, the paper's d = 2: dim_P L(K) <= 3/4 for every convex body K) is false. Double normals of a strictly convex body are the critical points of the width w = h(u)+h(-u) on S^2, with lengths the critical values. Take a C^{1,1} function F on R^2 with zero gradient on an M x M Cantor dust E (ratio λ < 1/M) and F(x) = Σ a_k(x) λ^{2k} on E (explicit sum of plateau bumps; Hessian bounded uniformly in depth). The even support function R + εF in a chart gives a centrally symmetric convex body with L(K) ⊇ 2R + 2εF(E), a self-similar set of dimension log M / log(1/λ): 0.7925 for M=3, λ=1/4 and 0.9603 for M=10, λ=1/11, both > 3/4. Double normals and lengths checked numerically to 1e-16.

## Replay

Run from this folder:

```bash
read explicit_construction.md; cd code && sh run_all.sh
```

## Credit and reuse

If you build on this work, please credit Vlad-Andrei Pomirleanu and cite the result or the specific file you used. If you are unsure how to cite it or need different terms, [please get in touch][reuse-contact].

© 2026 **Vlad-Andrei Pomirleanu** · [MIT for code and formal proofs](../../../LICENSE) · [CC BY 4.0 for original text and figures][cc-by]

[reuse-contact]: https://github.com/sparklesviii23/solved-conjectures/issues/new
[cc-by]: https://creativecommons.org/licenses/by/4.0/

[↑ Solved Conjectures · The whole ledger](../../../README.md#ledger)
