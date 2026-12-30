# NUMTHEORY-42: Conjecture 1

**Status: PROVED**

Source: Mircea Merca, *The two-block odd partition function* (2026), [arXiv:2609.33770](https://arxiv.org/abs/2609.33770). Field: Number Theory & Combinatorics.

## Statement

Text as it appears in the source (copied from the PDF text layer; formulas can be imperfect):

> Conjecture 1. If N ≡ 1, 2 (mod 4), then the truncated series ((q^2; q^4)∞/(q; q)∞) Σ_{r=1}^{N} (−1)^{T_{r−1}} T_{⌈r/2⌉} q^{T_{r+1}} has nonnegative coefficients. Moreover, for all n ≥ 3, the coefficient of q^n is positive.

## Result

Proved for all N = 1,2 mod 4 (using Merca's Theorem 1.1, A >= 0). Via Guo-Zeng (JCTA 2013, Thm 1.3), F_{4j+2} = A + V_L with V_L = T_L K2(L) + (2T_L-L-1) K2(L+1) + (T_L-L) K2(L+2), L = 2j+2, K2(k) = P sum_i (-1)^i T_{i+1} q^{(k+i)(2k+2i+1)}(1-q^{2k+2i+1}); N = 4j+1 follows from N = 4j+2. Lemma K2(k) >= 0 for k >= 2: K2(k) = P1 C_k with P1 = (1-q)P; the finite factor (1+q^3)(1+q^5)/prod_{j=2}^{7}(1-q^{2j}) already makes C_k nonnegative. Its coefficients are sums against a quasi-polynomial rho = p + e (deg p = 6, deg e <= 3, explicit bound); the polynomial part telescopes exactly, and Main - ErrB is a degree-11 polynomial in (k, lam, v) whose substituted numerators have only nonnegative coefficients on all regions except k = 2, t < 55, which is checked directly. Independent check: all N and n <= 100000.

## Files

* [`paper.pdf`](paper.pdf): the note with the full argument.
* [`paper.md`](paper.md): the same note in Markdown.
* [`paper.tex`](paper.tex): LaTeX source.
* [`code/`](code/): scripts for the computations.

## Replay

Run from this folder:

```bash
cd code && python3 -I allN.py 100000 && python3 -I k2_proof.py   # k2_proof.py needs sympy
```

## Credit and reuse

If you build on this work, please credit Vlad-Andrei Pomirleanu and cite the result or the specific file you used. If you are unsure how to cite it or need different terms, [please get in touch][reuse-contact].

© 2026 **Vlad-Andrei Pomirleanu** · [MIT for code and formal proofs](../../../LICENSE) · [CC BY 4.0 for original text and figures][cc-by]

[reuse-contact]: https://github.com/sparklesviii23/solved-conjectures/issues/new
[cc-by]: https://creativecommons.org/licenses/by/4.0/

[↑ Solved Conjectures · The whole ledger](../../../README.md#ledger)
