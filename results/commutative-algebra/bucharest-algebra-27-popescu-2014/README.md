# ALGEBRA-27: Question 1

**Status: DISPROVED**

Source: Dorin Popescu, *Depth in a pathological case* (2014), [arXiv:1406.1398](https://arxiv.org/abs/1406.1398). Field: Commutative Algebra.

## Statement

Text as it appears in the source (copied from the PDF text layer; formulas can be imperfect):

> Let i ∈ [r − 1]. Suppose that E = ∅ and every squarefree monomial from I \ J of degree d + i is a least common multiple of i + 1 monomials f_j. Then is it depth_S I/J ≤ d + i?

## Result

Question 1 has a negative answer. In S = K[x_1..x_8] (ab = x_a x_b), let I = (12, 23, 14, 34, 15, 25, 45, 16, 26, 36, 27, 18) (so d = 2, r = 12, E empty) and J = (135, 246, 356, 456, 147, 247, 347, 157, 457, 167, 367, 138, 238, 348, 258, 458, 268, 368, 178, 278). The squarefree monomials of I \ J are the 12 generators, 24 of degree 3 (each the lcm of two generators, so the hypothesis holds for i = 1) and 12 of degree 4, but depth_S I/J = 4 > 3 = d + i over every field (linear resolution 12, 48, 72, 48, 12; a linear system of parameters that is regular over Z). Cones and tensor powers give counterexamples for every i whenever d >= 2 floor(i/2) + 2. The example also shows that the condition C cap W = empty in Popescu's Theorem 1 cannot be dropped. Positive cases proved: d = 1, i = r - 1. An exhaustive search shows 8 variables is the minimum for d = 2.

## Replay

Run from this folder:

```bash
read result.md; zsh exh/replay.sh
```

## Credit and reuse

If you build on this work, please credit Vlad-Andrei Pomirleanu and cite the result or the specific file you used. If you are unsure how to cite it or need different terms, [please get in touch][reuse-contact].

© 2026 **Vlad-Andrei Pomirleanu** · [MIT for code and formal proofs](../../../LICENSE) · [CC BY 4.0 for original text and figures][cc-by]

[reuse-contact]: https://github.com/sparklesviii23/solved-conjectures/issues/new
[cc-by]: https://creativecommons.org/licenses/by/4.0/

[↑ Solved Conjectures · The whole ledger](../../../README.md#ledger)
