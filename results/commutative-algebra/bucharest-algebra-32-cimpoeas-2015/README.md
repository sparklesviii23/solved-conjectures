# ALGEBRA-32: Conjecture 2.7

**Status: DISPROVED**

Source: Mircea Cimpoeaş, *On the quasi-depth of squarefree monomial ideals and the sdepth of the monomial ideal of independent sets of a graph* (2015), [arXiv:1511.06974](https://arxiv.org/abs/1511.06974). Field: Commutative Algebra.

## Statement

Text as it appears in the source (copied from the PDF text layer; formulas can be imperfect):

> sdepth(T/I) = γ(G). [I ⊂ T = K[s1..sn,t1..tn] is the monomial ideal of independent sets of a graph G on [n], g = |G(I)|, γ(G) = max{d : binom(n, 3n−d−1) ≥ g}; notation as in Section 2 of the paper]

## Result

Conjecture 2.7 is false: sdepth(T/I) can be strictly smaller than gamma(G). For the star G = K_{1,4} (n = 5), I has g = 17 generators and gamma(G) = 7, but sdepth(T/I) = 6. Upper bound (written proof): (I : t_1) = J(G - 1) T, sdepth(S/(I : x)) >= sdepth(S/I) for a variable x, and the source's counting at d = 7 gives beta_4 = C(6,4) - 16 = -1 < 0, so sdepth <= 6. Lower bound: an explicit partition into 109 intervals with all tops of size 6. Also proved: sdepth(T/I) <= min over W proper subset of [n] of 2|W| + gamma(G - W) (Theorem 1). Exactly: all 17 graphs with n <= 4 satisfy the conjecture; at n = 5 three graphs fail (K_{1,4}, K_{1,3} + K_1, P_3 + 2K_1), at n = 6 twenty-six fail, and in every decided case sdepth equals the bound of Theorem 1. Exact values found by two independent solvers and confirmed by an independent second check with its own SAT encoding.

## Replay

Run from this folder:

```bash
read result.md; python -I sd/cert_star.py
```

## Credit and reuse

If you build on this work, please credit Vlad-Andrei Pomirleanu and cite the result or the specific file you used. If you are unsure how to cite it or need different terms, [please get in touch][reuse-contact].

© 2026 **Vlad-Andrei Pomirleanu** · [MIT for code and formal proofs](../../../LICENSE) · [CC BY 4.0 for original text and figures][cc-by]

[reuse-contact]: https://github.com/sparklesviii23/solved-conjectures/issues/new
[cc-by]: https://creativecommons.org/licenses/by/4.0/

[↑ Solved Conjectures · The whole ledger](../../../README.md#ledger)
