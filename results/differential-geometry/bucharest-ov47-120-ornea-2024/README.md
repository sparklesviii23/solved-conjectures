# OV47-120: Question 47.120

**Status: PROVED**

Source: Liviu Ornea, Misha Verbitsky, *Principles of Locally Conformally Kähler Geometry (v6), Chapter 47* (2024), [arXiv:2208.07188](https://arxiv.org/abs/2208.07188). Field: Complex & Differential Geometry.

## Statement

Text as it appears in the source (copied from the PDF text layer; formulas can be imperfect):

> How can one characterize Vaisman manifolds for which the exact sequence (47.2) splits? Can (47.2) split when M is an elliptic fibration over a projective manifold with ample canonical bundle?

## Result

Answered (paper.pdf): on every compact Vaisman manifold of complex dimension n >= 2 the sequence 0 -> Sigma -> TM -> TM/Sigma -> 0 does not split holomorphically. So the answer to 'can it split for an elliptic fibration over a projective manifold with ample canonical bundle' is no, and among compact Vaisman manifolds it splits only in dimension 1. Proof: a splitting is the same as a holomorphic 1-form eta with eta(X) = 1, where X is the holomorphic Lee field spanning Sigma; by Tsukada (Compositio 1994; = Exercise 33.3 of the source book; closed case = Prop. 29.10) every holomorphic form on a compact Vaisman manifold vanishes on Sigma. A self-contained Hartogs argument covers all Hopf manifolds. This shows that the book's Remark 47.119, stating that the sequence splits for linear Hopf manifolds, is incorrect. The general case relies on the cited Tsukada theorem.

## Files

* [`paper.pdf`](paper.pdf): the note with the full argument.
* [`paper.md`](paper.md): the same note in Markdown.
* [`paper.tex`](paper.tex): LaTeX source.

## Replay

Run from this folder:

```bash
none (proof in paper.pdf)
```

## Credit and reuse

If you build on this work, please credit Vlad-Andrei Pomirleanu and cite the result or the specific file you used. If you are unsure how to cite it or need different terms, [please get in touch][reuse-contact].

© 2026 **Vlad-Andrei Pomirleanu** · [MIT for code and formal proofs](../../../LICENSE) · [CC BY 4.0 for original text and figures][cc-by]

[reuse-contact]: https://github.com/sparklesviii23/solved-conjectures/issues/new
[cc-by]: https://creativecommons.org/licenses/by/4.0/

[↑ Solved Conjectures · The whole ledger](../../../README.md#ledger)
