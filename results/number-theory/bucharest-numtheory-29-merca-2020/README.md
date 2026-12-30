# NUMTHEORY-29: Conjecture 1

**Status: DISPROVED**

Source: Mircea Merca, *The powers of two as sums over partitions* (2020), [arXiv:2009.06612](https://arxiv.org/abs/2009.06612). Field: Number Theory & Combinatorics.

## Statement

Text as it appears in the source (copied from the PDF text layer; formulas can be imperfect):

> Conjecture 1. For n > 1, 1. Σ_{λ1+···+λn=n, λ1⩾···⩾λn⩾0, λ1 odd} C(λ1,λ2)C(λ2,λ3)···C(λn,0) · (n/λ1) · 1^{λ1}1^{λ2}3^{λ3}···(2n−3)^{λn} / (1^{λ1}2^{λ2}···n^{λn}) > 2^{n−2}; 2. same sum over λ1 even < 2^{n−2}; 3. Σ_{λ1 odd} ... (n/λ1) 1^{λ1}3^{λ2}···(2n−1)^{λn}/(1^{λ1}2^{λ2}···n^{λn}) > 2^n; 4. same over λ1 even > 2^{n−1}.

## Result

Fails at n = 2 (parts 1–2 become equalities, parts 3–4 fail); this boundary failure was known. Proved here: all four inequalities hold for every n ≥ 3, by writing the sums as coefficients of log(1 ± A) and bounding two explicit coefficient sequences.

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
