# NUMTHEORY-31: Conjecture 3

**Status: PROVED**

Source: Mircea Merca, *The powers of two as sums over partitions* (2020), [arXiv:2009.06612](https://arxiv.org/abs/2009.06612). Field: Number Theory & Combinatorics.

## Statement

Text as it appears in the source (copied from the PDF text layer; formulas can be imperfect):

> Conjecture 3. For n > 1, 1. Σ_{λ1+···+λn=n, λ1⩾···⩾λn⩾0} (1 + λ1) C(λ1,λ2)···C(λn,0) 1^{λ1}1^{λ2}3^{λ3}···(2n−3)^{λn}/(1^{λ1}2^{λ2}···n^{λn}) = 2^n; 2. Σ (−1)^{1+λ1}(1 + λ1) C(λ1,λ2)···C(λn,0) 1^{λ1}3^{λ2}···(2n−1)^{λn}/(1^{λ1}2^{λ2}···n^{λn}) = 0.

## Result

Proved for all n ≥ 2, as stated. By a bijection λ ↦ (λ_j − λ_{j+1}), the sums are coefficients of (1 − A)^{−2} and −(1 + A)^{−2} with A = 1 − √(1−2x) and A = (1−2x)^{−1/2} − 1; these are (1−2x)^{−1} and −(1−2x). The note also treats Conjectures 1 and 2 of the same paper.

## Files

* [`paper.pdf`](paper.pdf): the note with the full argument.
* [`paper.md`](paper.md): the same note in Markdown.
* [`paper.tex`](paper.tex): LaTeX source.
* [`code/`](code/): scripts for the computations.

## Replay

Run from this folder:

```bash
python3 -I code/gf_check.py 22 300
```

## Credit and reuse

If you build on this work, please credit Vlad-Andrei Pomirleanu and cite the result or the specific file you used. If you are unsure how to cite it or need different terms, [please get in touch][reuse-contact].

© 2026 **Vlad-Andrei Pomirleanu** · [MIT for code and formal proofs](../../../LICENSE) · [CC BY 4.0 for original text and figures][cc-by]

[reuse-contact]: https://github.com/sparklesviii23/solved-conjectures/issues/new
[cc-by]: https://creativecommons.org/licenses/by/4.0/

[↑ Solved Conjectures · The whole ledger](../../../README.md#ledger)
