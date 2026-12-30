# WAVE2_IMAR-33: Open Problem 8.1 (slice curves)

**Status: PROVED**

Source: Joseph O'Rourke, Costin Vîlcu, *Conical existence of closed curves on convex polyhedra* (2011), [arXiv:1102.0823](https://arxiv.org/abs/1102.0823). Field: Complex & Differential Geometry.

## Statement

Text as it appears in the source (copied from the PDF text layer; formulas can be imperfect):

> 8.1 Slice Curves One particular class we could not settle are the slice curves. A slice curve C is the intersection of P with a plane. Slice curves in general are not convex. The intersection of P with a plane is a convex polygon in that plane, but the surface angles of P to either side along C could be greater or smaller than π at different points. Slice curves were proved to develop without intersection, to either side, in [O’R03], so they are strong candidates to live on cones. However, we have not been able to prove that they do. We can, however, prove that every convex curve on P is a slice curve on some P 0 (this follows from [Ale05, Thm. 2, p. 231]), and either side of any slice curve on P is the other side of a convex

## Result

Every slice curve C = P ∩ Π of a convex polyhedron lives on a cone to both sides and is visible from the apex. For a half-space H, K = conv(P ∩ H) has Q = Π ∩ conv P as a face, which forces the angle bounds q_j < θ_j < 2π − q_j at the polygon corners (straight elsewhere). A planar inequality (Lemma A, a 1-Lipschitz heading function with a zero G*) gives the developed one-sided strip positive winding around a unique cone of angle |2π − Ω_H| (cylinder when Ω_H = 2π). The same proof covers the far side of a face boundary.

## Replay

Run from this folder:

```bash
read proof_attempt.md; cd code && python3 check_lemma.py 20000 1 && python3 stress.py 2000 1
```

## Credit and reuse

If you build on this work, please credit Vlad-Andrei Pomirleanu and cite the result or the specific file you used. If you are unsure how to cite it or need different terms, [please get in touch][reuse-contact].

© 2026 **Vlad-Andrei Pomirleanu** · [MIT for code and formal proofs](../../../LICENSE) · [CC BY 4.0 for original text and figures][cc-by]

[reuse-contact]: https://github.com/sparklesviii23/solved-conjectures/issues/new
[cc-by]: https://creativecommons.org/licenses/by/4.0/

[↑ Solved Conjectures · The whole ledger](../../../README.md#ledger)
