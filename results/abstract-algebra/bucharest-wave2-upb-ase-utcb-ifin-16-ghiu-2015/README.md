# WAVE2_UPB_ASE_UTCB_IFIN-16: Conjecture 1

**Status: PROVED**

Source: Cristian Ghiu, Constantin Udrişte, Raluca Tuligă, *Discrete linear multiple recurrence with multi-periodic coefficients* (2015), [arXiv:1506.05022](https://arxiv.org/abs/1506.05022). Field: Algebra & Yang-Baxter.

## Statement

Text as it appears in the source (copied from the PDF text layer; formulas can be imperfect):

> Conjecture 1. Suppose that the invertible matrices P1 , P2 , . . . , Pm ∈ Mn (C) commute, i.e., Pα Pβ = Pβ Pα , ∀α, β ∈ {1, 2, . . . , m}. Let k1 , k2, . . . , km ∈ N∗ . Then, for any α ∈ {1, 2, . . . , m}, there exists Qα ∈ Mn (C) such that a) Qα^{kα} = Pα , ∀α ∈ {1, 2, . . . , m}, b) Qα Qβ = Qβ Qα , ∀α, β ∈ {1, 2, . . . , m}.

## Result

True. A k-th root of an invertible matrix can be chosen as a polynomial in it (Chinese remainder theorem on branches of z^{1/k}, then Cayley–Hamilton); polynomials in commuting matrices commute. A standard primary-matrix-function fact.

## Files

* [`paper.pdf`](paper.pdf): the note with the full argument.
* [`paper.md`](paper.md): the same note in Markdown.
* [`paper.tex`](paper.tex): LaTeX source.
* [`code/`](code/): scripts for the computations.

## Replay

Run from this folder:

```bash
python3 -I code/demo.py
```

## Credit and reuse

If you build on this work, please credit Vlad-Andrei Pomirleanu and cite the result or the specific file you used. If you are unsure how to cite it or need different terms, [please get in touch][reuse-contact].

© 2026 **Vlad-Andrei Pomirleanu** · [MIT for code and formal proofs](../../../LICENSE) · [CC BY 4.0 for original text and figures][cc-by]

[reuse-contact]: https://github.com/sparklesviii23/solved-conjectures/issues/new
[cc-by]: https://creativecommons.org/licenses/by/4.0/

[↑ Solved Conjectures · The whole ledger](../../../README.md#ledger)
