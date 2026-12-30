# ANALYSIS-11: Remark 2.28 iii)

**Status: DISPROVED**

Source: Lucian Beznea, Iulian Cîmpean, Michael Röckner, *Irreducible recurrence, ergodicity, and extremality of invariant measures for resolvents* (2014), [arXiv:1409.6492](https://arxiv.org/abs/1409.6492). Field: Probability & Potential Theory.

## Statement

Text as it appears in the source (copied from the PDF text layer; formulas can be imperfect):

> However, if u ∈ Lp (E, m), 1 ≤ p ≤ ∞ we do not know if Uα u = uUα 1 m-a.e. (without assuming Uα∗ u = uUα∗ 1 m-a.e. as in condition v) of the above theorem ) is enough for u to be U-invariant.

## Result

Negative answer. On E = {1,2,3} with generator L (1 -> 2, 1 -> 3 at rate 1; states 2,3 killed at rate 1), m = (1,1,1) sub-invariant, and u = (0,1,-1): U_alpha u = u U_alpha 1 for all alpha > 0 (symmetry 2 <-> 3), but u is not U-invariant (U_alpha(u 1_{2})(1) = U_alpha(1,2) > 0). The dual identity fails, consistent with Theorem 2.27. Exact check.

## Files

* [`paper.pdf`](paper.pdf): the note with the full argument.
* [`paper.md`](paper.md): the same note in Markdown.
* [`paper.tex`](paper.tex): LaTeX source.
* [`code/`](code/): scripts for the computations.

## Replay

Run from this folder:

```bash
python3 -I code/check.py
```

## Credit and reuse

If you build on this work, please credit Vlad-Andrei Pomirleanu and cite the result or the specific file you used. If you are unsure how to cite it or need different terms, [please get in touch][reuse-contact].

© 2026 **Vlad-Andrei Pomirleanu** · [MIT for code and formal proofs](../../../LICENSE) · [CC BY 4.0 for original text and figures][cc-by]

[reuse-contact]: https://github.com/sparklesviii23/solved-conjectures/issues/new
[cc-by]: https://creativecommons.org/licenses/by/4.0/

[↑ Solved Conjectures · The whole ledger](../../../README.md#ledger)
