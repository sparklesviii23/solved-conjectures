# WAVE2_UPB_ASE_UTCB_IFIN-17: Conjecture 2

**Status: PROVED**

Source: Cristian Ghiu, Constantin Udrişte, Raluca Tuligă, *Discrete linear multiple recurrence with multi-periodic coefficients* (2015), [arXiv:1506.05022](https://arxiv.org/abs/1506.05022). Field: Analysis / PDE / Operator Algebras.

## Statement

Text as it appears in the source (copied from the PDF text layer; formulas can be imperfect):

> Conjecture 2. Let t0 ∈ Z^m , fixed. We denote Z := {t ∈ Z^m | t ≥ t0}. Let T = (T1 , T2 , . . . , Tm ) ∈ N^m , T ≠ 0. Consider the matrix functions Aα : Z → Mn (C), α ∈ {1, 2, . . . , m}, for which the relations (2) are satisfied. Suppose that, ∀α, β ∈ {1, 2, . . . , m}, ∀t ∈ Z, Aα (t + Tβ · 1β ) = Aα (t) and Aα (t) is invertible. We denote Φ(t) := χ(t, t0 ), t ∈ Z. Then there exists a function, P : Z → Mn (C), and also there exist the constant invertible matrices B1 , B2 , . . . , Bm ∈ Mn (C), such that a) P (t + Tα · 1α ) = P (t), ∀t ∈ Z, ∀α; b) Bα Bβ = Bβ Bα , ∀α, β; c) Φ(t) = P (t) B1^{t1} B2^{t2} · . . . · Bm^{tm} , ∀t ≥ t0 .

## Result

True. By the source's Remark 1 it follows from Conjecture 1 (WAVE2_UPB_ASE_UTCB_IFIN-16), which holds: commuting invertible matrices have commuting roots that are polynomials in them.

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
