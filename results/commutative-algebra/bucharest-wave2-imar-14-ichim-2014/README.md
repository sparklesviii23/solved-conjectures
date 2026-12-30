# WAVE2_IMAR-14: Conjecture 6.2 (parts (1),(3))

## A 2-Leray counterexample for ideals and a counterexample to the depth comparison

**Pomirleanu Vlad-Andrei** · **Proposed counterexample**

Two measures of the complexity of a monomial ideal need not occur in the predicted order. A squarefree construction has projective dimension two and Stanley projective dimension three. A separate example addresses the proposed comparison of depths, with finite checks for the combinatorial data.

[Paper (PDF)](report/paper.pdf) · [Read online](report/paper.md) · [LaTeX source](report/paper.tex) · [Report files](report/)

[Original question](https://arxiv.org/abs/1405.3602) · [Bucharest reports](../../../research/bucharest-reports/README.md)

---

Source: Bogdan Ichim, Lukas Katthän, Julio José Moyano-Fernández, *Stanley depth and the lcm-lattice* (2014), [arXiv:1405.3602](https://arxiv.org/abs/1405.3602). Field: Commutative Algebra.

## Statement

Text as it appears in the source (copied from the PDF text layer; formulas can be imperfect):

> Conjecture 6.2. For all finite atomistic lattices L, it holds that (1) spdimI L ≤ pdimI L, (2) spdimQ L ≤ pdimQ L, and (3) spdimI L ≤ spdimQ L − 1. After a first version of this paper was posted on the arXiv, Duval, Goeckner, Klivans, and Martin [DGKM16] found a counterexample to the Stanley conjecture, which also

## Earlier result

Part (3) of Conjecture 6.2 is false (part (2) was disproved earlier by Duval-Goeckner-Klivans-Martin; part (1) stays open). Counterexample to (3), i.e. to sdepth(I) >= sdepth(S/I) + 1 in lattice form: in K[x1..x10], I = (x1x2, x1x3, x2x3)(x4x5, x4x6, x5x6)(x7x8x9, x7x8x10, x7x9x10, x8x9x10) has sdepth(I) = 7 = sdepth(S/I), so spdim_I L_I = spdim_Q L_I = 3. Proof: an Euler-count argument (Theorem 1, for products of squarefree Veronese ideals on three disjoint blocks) gives sdepth(I) <= 7 and sdepth(S/I) <= 7; sdepth(I) >= 7 and sdepth(S/I) >= 7 by explicit interval partitions (a 96-interval SAT certificate for S/I, checked independently). Further counterexamples with block sizes (2,4,5), (3,3,5), (2,5,5), (2,4,6) and a non-product complex in 10 variables. depth(S/I) = 6, so (1) holds there with equality. Part (1): no counterexample among about 1.6 million complexes in 8 variables and 330,000 in 9; the Euler-count method provably cannot disprove (1).

## Earlier verification

Run from this folder:

```bash
read result.md; python -I check_part.py "$(cat cert/j334_ideal.txt)" Q 7 cert/j334_Q7.txt
```

## Credit and reuse

If you build on this work, please credit Vlad-Andrei Pomirleanu and cite the result or the specific file you used. If you are unsure how to cite it or need different terms, [please get in touch][reuse-contact].

© 2026 **Vlad-Andrei Pomirleanu** · [MIT for code and formal proofs](../../../LICENSE) · [CC BY 4.0 for original text and figures][cc-by]

[reuse-contact]: https://github.com/sparklesviii23/solved-conjectures/issues/new
[cc-by]: https://creativecommons.org/licenses/by/4.0/

[↑ Solved Conjectures · The whole ledger](../../../README.md#ledger)
