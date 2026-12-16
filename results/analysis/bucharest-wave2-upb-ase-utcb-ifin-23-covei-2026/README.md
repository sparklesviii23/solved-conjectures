# WAVE2_UPB_ASE_UTCB_IFIN-23: Conjecture 9.5

**Status: PARTIAL**

Source: Dragos-Patru Covei, *The Triality of Radial Nonlinear Dynamics: Analysis of Riccati, Schrödinger, and Hamilton–Jacobi–Bellman Equations* (2026), [arXiv:2603.27772](https://arxiv.org/abs/2603.27772). Field: Analysis / PDE / Operator Algebras.

## Statement

Text as it appears in the source (copied from the PDF text layer; formulas can be imperfect):

> Conjecture 9.5 (Barrier-Induced Monotonicity). The monotone barrier g(r) in Proposition 4.2 induces the same qualitative monotonicity as the leverage ratio d in the Merton model: increasing g (or d) increases the plateau height and accelerates the convergence toward it.

## Result

Comparison principle proved: Q₁ ≤ Q₂ (equivalently a larger barrier) gives φ₁ ≤ φ₂ and a weakly larger plateau, strictly larger iff lim Q/r² increases. Strict monotonicity in the barrier fails (a compactly supported bump changes g but not the plateau). 'Accelerates the convergence' is not precisely defined and is not settled.

## Files

* [`paper.pdf`](paper.pdf): the note with the full argument.
* [`paper.md`](paper.md): the same note in Markdown.
* [`paper.tex`](paper.tex): LaTeX source.
* [`code/`](code/): scripts for the computations.

## Replay

Run from this folder:

```bash
python3 -I code/riccati.py
```
