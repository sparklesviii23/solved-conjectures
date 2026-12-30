# WAVE2_UPB_ASE_UTCB_IFIN-23: Conjecture 9.5

## A higher barrier can slow convergence

**Pomirleanu Vlad-Andrei** · **Proposed counterexample**

A higher barrier can raise the limiting level of a solution while slowing its approach to that level. An explicit example separates the size of the limit from the rate of convergence and disproves the proposed joint monotonicity.

[Paper (PDF)](report/paper.pdf) · [Read online](report/paper.md) · [LaTeX source](report/paper.tex) · [Report files](report/)

[Original question](https://arxiv.org/abs/2603.27772) · [Bucharest reports](../../../research/bucharest-reports/README.md)

---

Source: Dragos-Patru Covei, *The Triality of Radial Nonlinear Dynamics: Analysis of Riccati, Schrödinger, and Hamilton–Jacobi–Bellman Equations* (2026), [arXiv:2603.27772](https://arxiv.org/abs/2603.27772). Field: Analysis / PDE / Operator Algebras.

## Statement

Text as it appears in the source (copied from the PDF text layer; formulas can be imperfect):

> Conjecture 9.5 (Barrier-Induced Monotonicity). The monotone barrier g(r) in Proposition 4.2 induces the same qualitative monotonicity as the leverage ratio d in the Merton model: increasing g (or d) increases the plateau height and accelerates the convergence toward it.

## Earlier result

Comparison principle proved: Q₁ ≤ Q₂ (equivalently a larger barrier) gives φ₁ ≤ φ₂ and a weakly larger plateau, strictly larger iff lim Q/r² increases. Strict monotonicity in the barrier fails (a compactly supported bump changes g but not the plateau). 'Accelerates the convergence' is not precisely defined and is not settled.

## Earlier files

* [`paper.pdf`](paper.pdf): the note with the full argument.
* [`paper.md`](paper.md): the same note in Markdown.
* [`paper.tex`](paper.tex): LaTeX source.
* [`code/`](code/): scripts for the computations.

## Earlier verification

Run from this folder:

```bash
python3 -I code/riccati.py
```

## Credit and reuse

If you build on this work, please credit Vlad-Andrei Pomirleanu and cite the result or the specific file you used. If you are unsure how to cite it or need different terms, [please get in touch][reuse-contact].

© 2026 **Vlad-Andrei Pomirleanu** · [MIT for code and formal proofs](../../../LICENSE) · [CC BY 4.0 for original text and figures][cc-by]

[reuse-contact]: https://github.com/sparklesviii23/solved-conjectures/issues/new
[cc-by]: https://creativecommons.org/licenses/by/4.0/

[↑ Solved Conjectures · The whole ledger](../../../README.md#ledger)
