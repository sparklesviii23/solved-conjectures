# ALGEBRA-31: Conjecture 1.7

**Status: DISPROVED**

Source: Mircea Cimpoeaş, *On the Stanley depth of the path ideal of a cycle graph* (2016), [arXiv:1601.00261](https://arxiv.org/abs/1601.00261). Field: Commutative Algebra.

## Statement

Text as it appears in the source (copied from the PDF text layer; formulas can be imperfect):

> For any n ≥ 3(m + 1) + 1, we have sdepth(S/J_{n,m}) = ϕ(n, m). [J_{n,m} = m-path ideal of the n-cycle; ϕ(n,m) defined in the paper]

## Result

Conjecture 1.7 (sdepth(S/J_{n,m}) = phi(n,m) for n >= 3(m+1)+1, J_{n,m} the m-path ideal of the n-cycle, phi = n+1-floor((n+1)/(m+1))-ceil((n+1)/(m+1))) is false. Theorem A: for n = p(m+1)+d, m >= 3 and ceil((m+1)/2) <= d <= m-1, the cyclic 0/1 word (1^c 0 1^(m-1-c) 0)^p 1^(d-1) 0, c = floor((m-1)/2), is a facet of the Stanley-Reisner complex of size psi = phi - 1, so sdepth(S/J_{n,m}) = psi < phi (sdepth never exceeds a facet size). Smallest case (n, m) = (14, 3): the facet {1,3,...,13} has size 7, phi = 8. Positive side: an explicit path partition, the recursion sdepth(n+m+1) >= sdepth(n) + m - 1 for n >= 2m, and SAT base cases; for m = 3 the conjecture holds exactly when n is not 2 mod 4; for m = 4, 5, 6 single cases n = 17, 20, 24 remain undecided.

## Replay

Run from this folder:

```bash
read result.md; bash sat/replay.sh
```

## Credit and reuse

If you build on this work, please credit Vlad-Andrei Pomirleanu and cite the result or the specific file you used. If you are unsure how to cite it or need different terms, [please get in touch][reuse-contact].

© 2026 **Vlad-Andrei Pomirleanu** · [MIT for code and formal proofs](../../../LICENSE) · [CC BY 4.0 for original text and figures][cc-by]

[reuse-contact]: https://github.com/sparklesviii23/solved-conjectures/issues/new
[cc-by]: https://creativecommons.org/licenses/by/4.0/

[↑ Solved Conjectures · The whole ledger](../../../README.md#ledger)
