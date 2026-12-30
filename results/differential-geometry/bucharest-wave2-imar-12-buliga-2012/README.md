# WAVE2_IMAR-12: Question (curvdimension, Sect. 'curvdimension')

**Status: PROVED**

Source: Marius Buliga, *Sub-riemannian geometry from intrinsic viewpoint* (2012), [arXiv:1206.3093](https://arxiv.org/abs/1206.3093). Field: Complex & Differential Geometry.

## Statement

Text as it appears in the source (copied from the PDF text layer; formulas can be imperfect):

> Question. What is the curvdimension of a sub-riemannian space? Carnot groups endowed with left invariant Carnot-Carathéodory distances (or any left-invariant distance coming from a norm on the Carnot group seen as a conical group) have curvdimension equal to zero, i.e. they are ”flat”. In the non-flat case, that is when the metric profiles are not constant, what is then the curvdimension at a generic point of a sub-riemannian space? In the paper [11], theorem 10.1, then in section 8, [13], we presented evidence for the fact that metric contact 3 dimensional manifolds have curvdimension smaller than 2. Is it, in this case, equal to 1?

## Result

Answered: at every point of a 3-dimensional contact sub-Riemannian manifold where the invariants (κ,χ) ≠ (0,0) (the generic case), the curvdimension is exactly 2, not 1. Upper bound d_GH(P(ε),P(0)) <= Cε² everywhere: the weight-0 correction is always gauge, and in normal-form coordinates the identity correspondence distorts distances by O(ε²) (Graves' theorem at Heisenberg minimisers, no abnormal curves, blow-up at scale d̂(p,q)). Lower bound liminf ε^{-2} d_GH >= 2.96e-3|κ| + 9.79e-3 χ > 0: a 6-point configuration whose 15 distances have a rank-14 Jacobian modulo Heisenberg rotations; the cokernel pairs nonzero with the ε² normal-form term; isometries of the Heisenberg ball are affine; the constants are certified by interval arithmetic. Where κ = χ = 0 the distortion is O(ε³).

## Replay

Run from this folder:

```bash
read analysis_upper.md and analysis_lower.md; cd code/code_lower && sh run_all.sh; cd ../code_upper && python gauge_rank.py && python experiment.py
```

## Credit and reuse

If you build on this work, please credit Vlad-Andrei Pomirleanu and cite the result or the specific file you used. If you are unsure how to cite it or need different terms, [please get in touch][reuse-contact].

© 2026 **Vlad-Andrei Pomirleanu** · [MIT for code and formal proofs](../../../LICENSE) · [CC BY 4.0 for original text and figures][cc-by]

[reuse-contact]: https://github.com/sparklesviii23/solved-conjectures/issues/new
[cc-by]: https://creativecommons.org/licenses/by/4.0/

[↑ Solved Conjectures · The whole ledger](../../../README.md#ledger)
