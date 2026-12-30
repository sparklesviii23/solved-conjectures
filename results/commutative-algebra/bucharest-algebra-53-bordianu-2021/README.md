# ALGEBRA-53: Conjecture 2.11

**Status: DISPROVED**

Source: Andreea I. Bordianu, Mircea Cimpoeaş, *Remarks on the Stanley depth and Hilbert depth of monomial ideals with linear quotients* (2021), [arXiv:2102.07196](https://arxiv.org/abs/2102.07196). Field: Commutative Algebra.

## Statement

Text as it appears in the source (copied from the PDF text layer; formulas can be imperfect):

> If I ⊂ S is a proper monomial ideal with linear quotients, then there exists i ∈ [n] such that: i) depth(S/(I, x_i)) ≥ depth(S/I) and ii) sdepth(S/(I, x_i)) ≤ sdepth(S/I).

## Result

False: the counterexample to Conjecture 2.8 (ALGEBRA-52) violates condition (i) for every variable. Stanley's inequality for ideals with linear quotients, which the conjecture was meant to imply, is not decided.

## Files

* [`paper.pdf`](paper.pdf): the note with the full argument.
* [`paper.md`](paper.md): the same note in Markdown.
* [`paper.tex`](paper.tex): LaTeX source.
* [`code/`](code/): scripts for the computations.

## Replay

Run from this folder:

```bash
Singular -q code/cex.sing
```

## Credit and reuse

If you build on this work, please credit Vlad-Andrei Pomirleanu and cite the result or the specific file you used. If you are unsure how to cite it or need different terms, [please get in touch][reuse-contact].

© 2026 **Vlad-Andrei Pomirleanu** · [MIT for code and formal proofs](../../../LICENSE) · [CC BY 4.0 for original text and figures][cc-by]

[reuse-contact]: https://github.com/sparklesviii23/solved-conjectures/issues/new
[cc-by]: https://creativecommons.org/licenses/by/4.0/

[↑ Solved Conjectures · The whole ledger](../../../README.md#ledger)
