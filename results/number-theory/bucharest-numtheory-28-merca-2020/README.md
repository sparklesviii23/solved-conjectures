# NUMTHEORY-28: Conjecture 4

**Status: PROVED**

Source: Mircea Merca, *Truncated theta series and partitions into distinct parts* (2020), [arXiv:2006.07704](https://arxiv.org/abs/2006.07704). Field: Number Theory & Combinatorics.

## Statement

Text as it appears in the source (copied from the PDF text layer; formulas can be imperfect):

> Conjecture 4. For k ⩾ 1, the theta series (−q; q)∞ Σ_{n=0}^{∞} (−1)^{T_n} q^{T_{n+2k}} = (q^4; q^4)∞ (−q; q^2)_k/(q^2; q^2)_{k−1} Σ_{j=0}^{∞} q^{k(2j+2k+1)} (−q^{2j+2k+3}; q^2)∞/(q^{2k+2j+2}; q^2)∞ has non-negative coefficients.

## Result

Proved for all k ≥ 1 (computer-assisted, exact rational arithmetic). Equivalently, Merca's stronger truncated Jacobi triple product conjecture for (R,S) = (4,1). Earlier: k ≤ 3 (Ballantine–Feigon) and k ≥ 2,097,152 (Ding–Sun). An exact formula with error term 11(I+1)/15 reduces positivity to finitely many polynomial certificates and a finite check.

## Files

* [`paper.pdf`](paper.pdf): the note with the full argument.
* [`paper.md`](paper.md): the same note in Markdown.
* [`paper.tex`](paper.tex): LaTeX source.
* [`code/`](code/): scripts for the computations.

## Replay

Run from this folder:

```bash
cd code && python3 -I proof.py && python3 -I validate_bound.py
```

## Credit and reuse

If you build on this work, please credit Vlad-Andrei Pomirleanu and cite the result or the specific file you used. If you are unsure how to cite it or need different terms, [please get in touch][reuse-contact].

© 2026 **Vlad-Andrei Pomirleanu** · [MIT for code and formal proofs](../../../LICENSE) · [CC BY 4.0 for original text and figures][cc-by]

[reuse-contact]: https://github.com/sparklesviii23/solved-conjectures/issues/new
[cc-by]: https://creativecommons.org/licenses/by/4.0/

[↑ Solved Conjectures · The whole ledger](../../../README.md#ledger)
