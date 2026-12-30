# OV47-121: Question 47.121

## Complex parallelizable manifolds and strict LCK

**Pomirleanu Vlad-Andrei** · **Proposed proof**

A global holomorphic frame gives a compact complex manifold a balanced metric. A result on the incompatibility of balanced and strictly locally conformally Kähler metrics then rules out the proposed geometry. The report states the dimension and strictness assumptions explicitly.

[Paper (PDF)](report/paper.pdf) · [Read online](report/paper.md) · [LaTeX source](report/paper.tex) · [Report files](report/)

[Original question](https://arxiv.org/abs/2208.07188) · [Bucharest reports](../../../research/bucharest-reports/README.md)

---

Source: Liviu Ornea, Misha Verbitsky, *Principles of Locally Conformally Kähler Geometry (v6), Chapter 47* (2024), [arXiv:2208.07188](https://arxiv.org/abs/2208.07188). Field: Complex & Differential Geometry.

## Statement

Text as it appears in the source (copied from the PDF text layer; formulas can be imperfect):

> Recall that a complex manifold is called complex paralleliz- able ([Win]) if its tangent bundle is holomorphically trivial. In Exercise 27.27 it is shown that a compact Vaisman manifold cannot be complex parallelizable. We expect that an LCK manifold with potential is never complex parallelizable. It is unknown whether a compact complex parallelizable manifold can admit an LCK structure.

## Earlier result

First part (the expectation that LCK manifolds with potential are never complex parallelizable) proved, conditional on cited structure theory (paper.pdf). For n >= 3: by the Ornea-Verbitsky description of the Stein completion of the Kaehler Z-cover as a normal affine algebraic cone, with the Zariski closure of the deck generator containing a positive C*-action, every gamma-invariant holomorphic 1-form on the cone has C*-weight 0. A weight-0 form either vanishes on the Euler field or is a holomorphic connection on an orbibundle with ample Chern class, which is excluded by Hodge theory. So all holomorphic 1-forms vanish on a nowhere-zero vector field, and TM is not trivial. For n = 2, Wang's classification gives only tori. Second part (can any compact complex parallelizable manifold, e.g. SL(2,C)/Gamma, admit an LCK metric?) not settled.

## Earlier files

* [`paper.pdf`](paper.pdf): the note with the full argument.
* [`paper.md`](paper.md): the same note in Markdown.
* [`paper.tex`](paper.tex): LaTeX source.

## Earlier verification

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
