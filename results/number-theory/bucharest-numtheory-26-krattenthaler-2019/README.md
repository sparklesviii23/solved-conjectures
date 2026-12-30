# NUMTHEORY-26: Conjecture 41

**Status: PROVED**

Source: Christian Krattenthaler, Mircea Merca, Cristian-Silviu Radu, *Infinite product formulae for generating functions for sequences of squares* (2019), [arXiv:1912.04658](https://arxiv.org/abs/1912.04658). Field: Number Theory & Combinatorics.

## Statement

Text as it appears in the source (copied from the PDF text layer; formulas can be imperfect):

> Conjecture 41. For k > 0, we have (−1)^{k−1} ( Σ_{j=−(k−1)}^{k} (−1)^j A(n − j(3j − 1)/2) − δ(n) ) ⩾ 0, with strict inequalities if n = k(3k + 1)/2 or n ⩾ k(3k + 1)/2 + 2.

## Result

Holds for all k ≥ 1. Its generating function is the Conjecture-40 series S_k (proved positive by Zhou, arXiv:2403.06196, for k > 1, with three zeros at k = 1) times 1/(q,q^4;q^5)_∞, whose coefficients are ≥ 1; this gives nonnegativity and all required strict inequalities, also for k = 1.

## Files

* [`paper.pdf`](paper.pdf): the note with the full argument.
* [`paper.md`](paper.md): the same note in Markdown.
* [`paper.tex`](paper.tex): LaTeX source.
* [`code/`](code/): scripts for the computations.

## Replay

Run from this folder:

```bash
python3 -I code/k1.py 1500
```

## Credit and reuse

If you build on this work, please credit Vlad-Andrei Pomirleanu and cite the result or the specific file you used. If you are unsure how to cite it or need different terms, [please get in touch][reuse-contact].

© 2026 **Vlad-Andrei Pomirleanu** · [MIT for code and formal proofs](../../../LICENSE) · [CC BY 4.0 for original text and figures][cc-by]

[reuse-contact]: https://github.com/sparklesviii23/solved-conjectures/issues/new
[cc-by]: https://creativecommons.org/licenses/by/4.0/

[↑ Solved Conjectures · The whole ledger](../../../README.md#ledger)
