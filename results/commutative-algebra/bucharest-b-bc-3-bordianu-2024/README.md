# B-BC-3: Conjecture 3.17

**Status: DISPROVED**

Source: Andreea I. Bordianu, Mircea Cimpoeaş, *On the Stanley depth and Hilbert depth of some classes of edge ideals of graphs* (2024), [arXiv:2411.10844](https://arxiv.org/abs/2411.10844). Field: Commutative Algebra.

## Statement

Text as it appears in the source (copied from the PDF text layer; formulas can be imperfect):

> (1) lim_{N→∞} #{n ≤ N : hdepth(S/I_n) = hdepth(S/J_n)}/N = 2/3, (2) lim_{N→∞} #{n ≤ N : hdepth(I_n) = hdepth(J_n)}/N = 5/6.

## Result

Conjecture 3.17 is false in both parts. (2) Ideals: the density of {n : hdepth(I_n) = hdepth(J_n)} (path and cycle edge ideals) has liminf >= 0.84337 and limsup <= 0.84738, so it is not 5/6; predicted limit 0.845372. (1) Quotients: the density of {n : hdepth(S/I_n) = hdepth(S/J_n)} lies in [0.63963, 0.64365], so it is not 2/3; predicted limit 0.641641. Method: hdepth = floor(q*(n)) with q*(n) = c0 n + c1 + eps(n) (c0 = 0.7842408178... for ideals, 0.4381986761... for quotients); saddle-point analysis of a single-coefficient formula, with the competition of a real and a complex saddle near a tangency point decided by certified interval arithmetic (Bernstein boxes, Krawczyk, two-circle contours, a three-gap phase certificate). For the ideals log|p|^2 is concave in cos(theta) on each circle; for the quotients a branch-free pointwise bound and a two-circle contour are used, certified on 3570 + 4020 parameter boxes. Exact computation for every n <= 10^5 agrees (equality densities 0.6416 and 0.8452 per block of 10^4).

## Replay

Run from this folder:

```bash
read proof_H.md, proof_quot.md, asymptotics.md and numerics_large.md; sh verify_H.sh && sh verify_quot.sh
```

## Credit and reuse

If you build on this work, please credit Vlad-Andrei Pomirleanu and cite the result or the specific file you used. If you are unsure how to cite it or need different terms, [please get in touch][reuse-contact].

© 2026 **Vlad-Andrei Pomirleanu** · [MIT for code and formal proofs](../../../LICENSE) · [CC BY 4.0 for original text and figures][cc-by]

[reuse-contact]: https://github.com/sparklesviii23/solved-conjectures/issues/new
[cc-by]: https://creativecommons.org/licenses/by/4.0/

[↑ Solved Conjectures · The whole ledger](../../../README.md#ledger)
