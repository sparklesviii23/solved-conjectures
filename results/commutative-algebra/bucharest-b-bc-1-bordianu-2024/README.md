# B-BC-1: Conjecture 3.7

**Status: PROVED**

Source: Andreea I. Bordianu, Mircea Cimpoeaş, *On the Stanley depth and Hilbert depth of some classes of edge ideals of graphs* (2024), [arXiv:2411.10844](https://arxiv.org/abs/2411.10844). Field: Commutative Algebra.

## Statement

Text as it appears in the source (copied from the PDF text layer; formulas can be imperfect):

> For all n ≥ 2, we have that hdepth(I_n) ≥ ⌊(2n+1)/3⌋.

## Result

hdepth(I_n) >= floor((2n+1)/3) for all n >= 2, I_n the edge ideal of the path. With m = n - q, b = q + 1 - k, the substitution u = w + w^2 gives beta^q_k = C(m+k-1,k) - gamma_k, gamma_k = [w^k](1+w)^m ((1-w^2)/(1-w^3))^b. Cases: b <= m termwise; b > m, k <= sqrt(m) by monotone alternating sum; k > sqrt(m), m >= 160 by Cauchy bounds against Stirling with exact rational Bernstein certificates; n <= 478 by exact check. Exact computation to n = 3019 shows hdepth(I_n) grows like 0.784n; equality with the bound only at n = 3, 4, 6, 7, 8, 9, 10, 13, 16. Also corrects Remark 3.9: hdepth(S/I_9) = 4.

## Replay

Run from this folder:

```bash
read proof_gf.md; python gf_certify.py && python gf_constants.py && python gf_exact.py 478
```

## Credit and reuse

If you build on this work, please credit Vlad-Andrei Pomirleanu and cite the result or the specific file you used. If you are unsure how to cite it or need different terms, [please get in touch][reuse-contact].

© 2026 **Vlad-Andrei Pomirleanu** · [MIT for code and formal proofs](../../../LICENSE) · [CC BY 4.0 for original text and figures][cc-by]

[reuse-contact]: https://github.com/sparklesviii23/solved-conjectures/issues/new
[cc-by]: https://creativecommons.org/licenses/by/4.0/

[↑ Solved Conjectures · The whole ledger](../../../README.md#ledger)
