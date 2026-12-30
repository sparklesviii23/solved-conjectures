# ALGEBRA-58: Conjecture 2.6

**Status: PROVED**

Source: Silviu Bălănescu, Mircea Cimpoeaş, *Depth and Stanley depth of powers of the path ideal of a cycle graph* (2023), [arXiv:2303.15032](https://arxiv.org/abs/2303.15032). Field: Commutative Algebra.

## Statement

Text as it appears in the source (copied from the PDF text layer; formulas can be imperfect):

> We have that depth(S/J_{n,m}^t) ≥ d − 1 for all t ≥ 1. [J_{n,m} = m-path ideal of the n-cycle, n > m ≥ 2, d = gcd(n, m)]

## Result

depth(S/J^t) >= gcd(n,m) - 1 for all t >= 1, J the m-path ideal of the n-cycle. J is normal: membership of x^v in the integral closure of J^t is a difference-constraint system in the partial sums of the multiplicities, so a real solution gives an integer one (total unimodularity). The Rees algebra is then a normal semigroup ring, Cohen-Macaulay by Hochster, so gr_J(S) is Cohen-Macaulay and depth S/J^t >= n - l(J) for every t; l(J) = rank of the circulant = n - d + 1. With the paper's Theorem 2.5, lim depth S/J^t = d - 1. Checked: LP vs integer feasibility (8000+ cases), rank for n <= 60, integral closure (Singular, n <= 7), depth for n <= 18.

## Replay

Run from this folder:

```bash
read proof.md and alt_route.md; sh verify.sh
```

## Credit and reuse

If you build on this work, please credit Vlad-Andrei Pomirleanu and cite the result or the specific file you used. If you are unsure how to cite it or need different terms, [please get in touch][reuse-contact].

© 2026 **Vlad-Andrei Pomirleanu** · [MIT for code and formal proofs](../../../LICENSE) · [CC BY 4.0 for original text and figures][cc-by]

[reuse-contact]: https://github.com/sparklesviii23/solved-conjectures/issues/new
[cc-by]: https://creativecommons.org/licenses/by/4.0/

[↑ Solved Conjectures · The whole ledger](../../../README.md#ledger)
