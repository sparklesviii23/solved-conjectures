# OV47-89: Question 47.89

## LCK forbids all the intermediate pluriclosed powers and balanced metrics

**Pomirleanu Vlad-Andrei** · **Result from the literature**

A compact complex manifold of dimension greater than two that is locally conformally Kähler but admits no Kähler metric faces restrictions on its other metrics. The cited results exclude balanced metrics and a range of differential conditions on powers of a Hermitian form. The last power has different behavior.

[Paper (PDF)](report/paper.pdf) · [Read online](report/paper.md) · [LaTeX source](report/paper.tex) · [Report files](report/)

[Original question](https://arxiv.org/abs/2208.07188) · [Bucharest reports](../../../research/bucharest-reports/README.md)

---

Source: Liviu Ornea, Misha Verbitsky, *Principles of Locally Conformally Kähler Geometry (v6), Chapter 47* (2024), [arXiv:2208.07188](https://arxiv.org/abs/2208.07188). Field: Complex & Differential Geometry.

## Statement

Text as it appears in the source (copied from the PDF text layer; formulas can be imperfect):

> Let (M, ω) be a compact Hermitian manifold, dimC M > 2, not admitting a Kähler structure. Recall that it is called SKT (from “strongly Kähler torsion”) or pluriclosed if ddc ω = 0, and balanced if d(ω dimC M −1 ) = 0. It is known that these conditions are complementary, when dimC M > 2, i.e. the same metric cannot satisfy two of them, unless it is Kähler ([U, FPS, AI]; Exercises 4.16, 4.18, 4.24). A locally homogeneous nilmanifold with a locally homogeneous SKT metric cannot admit a locally homogeneous balanced metric ([FV]).12 12 The proof given in [FV] was faulty, and applies only to 2-step nilpotent manifolds ([FV2]). However, – 695 –                              version 6.0, December 5, 2024 47.                                                                             Open qestions 1. Can an LCK manifold admit an SKT metric? Can an LCK manifold admit a balanced metric? For LCK manifolds with potential, this is impossible by Exercise 31.29. Also, some of the toric Kato manifolds cannot admit a pluri- closed Hermitian metric, as shown in [IOPR]. 2. The pluriclosed (a. k. a. SKT) condition can be generalized: let’s call a Her- mitian form ω p-pluriclosed if ddc (ω p ) = 0. An (n − 2)-pluriclosed n- manifold is called astheno-Kähler. It is not hard to see that a metric that is LCK, p-pluriclosed and q-pluriclosed at the same time, 0 < p < q < n − 1 is also Kähler (Exercise 4.28). However, the p-pluriclosedness is not exclusive with other special Hermitian conditions; for ex

## Earlier result

Partial answer in the literature (no new result here). arXiv:2612.03955 (Gentili-Otiman) cites "[40, Questions 47.88-47.90]". Balanced part answered negatively: a strict lcK manifold admits no balanced metric (also arXiv:2612.01497). SKT part settled in dim >= 3 for several classes: Thm 7.4 "A Kato manifold X(pi, sigma) of dimC >= 3 cannot admit SKT metrics"; Thm 7.5 covers LCK with potential; Thm 7.3 covers left-invariant lcK on Lie group quotients; Thm 7.6 covers manifolds bimeromorphic to these. General LCK + SKT is still open ("we do not have a proof in general")..

## Earlier verification

Run from this folder:

```bash
none (literature result)
```

## Credit and reuse

If you build on this work, please credit Vlad-Andrei Pomirleanu and cite the result or the specific file you used. If you are unsure how to cite it or need different terms, [please get in touch][reuse-contact].

© 2026 **Vlad-Andrei Pomirleanu** · [MIT for code and formal proofs](../../../LICENSE) · [CC BY 4.0 for original text and figures][cc-by]

[reuse-contact]: https://github.com/sparklesviii23/solved-conjectures/issues/new
[cc-by]: https://creativecommons.org/licenses/by/4.0/

[↑ Solved Conjectures · The whole ledger](../../../README.md#ledger)
