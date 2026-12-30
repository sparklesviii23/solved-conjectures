# B-BC-4: Conjecture 3.4 & Remark 3.5

**Status: PROVED**

Source: Andreea I. Bordianu, Mircea Cimpoeaş, *On the Hilbert depth of a special class of squarefree monomial ideals* (2026), [arXiv:2607.11691](https://arxiv.org/abs/2607.11691). Field: Commutative Algebra.

## Statement

Text as it appears in the source (copied from the PDF text layer; formulas can be imperfect):

> There exists a constant α ≈ 1.817 such that hdepth(S/I_{n,n}) ∈ {⌊αn⌋ − 2, ⌊αn⌋ − 1}, for all n ≥ 2. [Rem. 3.5: for any t ∈ [0,1] there exists a constant α(t) ∈ [1/2, 1] such that ...]

## Result

With alpha = 1.8170070375845955928..., hdepth(S/I_{n,n}) is floor(alpha n) - 2 or floor(alpha n) - 1 for every n >= 2. Only odd j constraints bind: hdepth = max{q : C(q-n+1,j) <= C(s+k-1,k) - C(s+k-n,j) for all odd j}, s = 2n-1-q, j = k-n+1. alpha is the root of a saddle system (2y^2 + (5-2 alpha)y - (alpha-1) = 0, y* = 0.38316...). The real crossing satisfies |q*(n) - alpha n - c| <= 0.2 for n >= 25 with c = -1.77558..., and hdepth = floor(q*(n)) for n >= 3, by concavity in j plus explicit Stirling/Binet bounds in interval arithmetic for n >= 23. Exact integer check for 2 <= n <= 2000. alpha is the only constant that works. Remark 3.5 (r ~ tn) only heuristically.

## Replay

Run from this folder:

```bash
read proof.md; sh verify.sh
```

## Credit and reuse

If you build on this work, please credit Vlad-Andrei Pomirleanu and cite the result or the specific file you used. If you are unsure how to cite it or need different terms, [please get in touch][reuse-contact].

© 2026 **Vlad-Andrei Pomirleanu** · [MIT for code and formal proofs](../../../LICENSE) · [CC BY 4.0 for original text and figures][cc-by]

[reuse-contact]: https://github.com/sparklesviii23/solved-conjectures/issues/new
[cc-by]: https://creativecommons.org/licenses/by/4.0/

[↑ Solved Conjectures · The whole ledger](../../../README.md#ledger)
