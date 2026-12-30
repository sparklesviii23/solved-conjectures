# B-BC-2: Conjecture 3.16

**Status: PROVED**

Source: Andreea I. Bordianu, Mircea Cimpoeaş, *On the Stanley depth and Hilbert depth of some classes of edge ideals of graphs* (2024), [arXiv:2411.10844](https://arxiv.org/abs/2411.10844). Field: Commutative Algebra.

## Statement

Text as it appears in the source (copied from the PDF text layer; formulas can be imperfect):

> For all n ≥ 3, it holds that: (1) hdepth(S/I_n) − hdepth(S/J_n) ∈ {0, 1}. (2) hdepth(I_n) − hdepth(J_n) ∈ {0, 1}. (3) hdepth(J_n) ≥ ⌊2n/3⌋.

## Result

Conjecture 3.16 (all three parts) holds for every n >= 3. (3) hdepth(J_n) >= floor(2n/3) (J_n the edge ideal of the n-cycle), via the Lucas form of the cycle's independence polynomial and the path bounds of B-BC-1, with n <= 477 by exact check. (2) hdepth(I_n) - hdepth(J_n) in {0,1} (I_n the path ideal): exact big-integer computation for 3 <= n <= 10^5 (difference 0 for 84522 n, 1 for 15474 n), and for n >= 10^5 four explicit inequalities at q1 = floor(c0 n + c1^I - 0.06), q2 = floor(c0 n + c1^I - delta_I - 0.40), with every constant of the saddle-point argument explicit (interval arithmetic; thinnest log-margin 0.033). (1) hdepth(S/I_n) - hdepth(S/J_n) in {0,1}: exact for 3 <= n <= 10^5 (0 for 64151 n, 1 for 35845 n); for n > 10^5 exact identities reduce it to h(S/I_n) <= h(S/I_{n-3}) + 2 and h(S/J_n) <= h(S/I_{n-4}) + 2, which follow from three statements certified uniformly for n >= 10^5 (all coefficients nonnegative at a(n) = floor(c0 n + c1 - 0.3); a negative coefficient near k = kappa* n at the shifted levels; margins 0.13, 0.19, 0.17). Each part was.

## Replay

Run from this folder:

```bash
read proof.md, proof_all_n.md and proof_part1_all_n.md; sh verify_all_n.sh && sh asym/verify_part1.sh && python cyc_exact.py && python check_cyc_identities.py
```

## Credit and reuse

If you build on this work, please credit Vlad-Andrei Pomirleanu and cite the result or the specific file you used. If you are unsure how to cite it or need different terms, [please get in touch][reuse-contact].

© 2026 **Vlad-Andrei Pomirleanu** · [MIT for code and formal proofs](../../../LICENSE) · [CC BY 4.0 for original text and figures][cc-by]

[reuse-contact]: https://github.com/sparklesviii23/solved-conjectures/issues/new
[cc-by]: https://creativecommons.org/licenses/by/4.0/

[↑ Solved Conjectures · The whole ledger](../../../README.md#ledger)
