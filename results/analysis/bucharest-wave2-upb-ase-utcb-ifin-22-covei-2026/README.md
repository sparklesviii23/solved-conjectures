# WAVE2_UPB_ASE_UTCB_IFIN-22: Conjecture 9.4

**Status: DISPROVED**

Source: Dragos-Patru Covei, *The Triality of Radial Nonlinear Dynamics: Analysis of Riccati, Schrödinger, and Hamilton–Jacobi–Bellman Equations* (2026), [arXiv:2603.27772](https://arxiv.org/abs/2603.27772). Field: Analysis / PDE / Operator Algebras.

## Statement

Text as it appears in the source (copied from the PDF text layer; formulas can be imperfect):

> Conjecture 9.4 (Volatility-Dominated Regime). In both the radial Riccati model and structural credit-risk models, the asymptotic plateau is an increasing function of the effective volatility: ∂λ∗/∂σ1 > 0, ∂/∂σ2 lim_{T→∞} (R(T) − r) > 0. This reflects the fact that diffusion dominates drift in the long-range regime.

## Result

False for the Riccati model: the plateau is λ* = √L/σ₁² (the source's Corollary 5.4), so ∂λ*/∂σ₁ = −2√L/σ₁³ < 0 for fixed Q. Example N = 3, Q = r²: λ* = 1.5625, 1, 0.444 for σ₁ = 0.8, 1, 1.5. The credit-risk half is not examined.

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

## Credit and reuse

If you build on this work, please credit Vlad-Andrei Pomirleanu and cite the result or the specific file you used. If you are unsure how to cite it or need different terms, [please get in touch][reuse-contact].

© 2026 **Vlad-Andrei Pomirleanu** · [MIT for code and formal proofs](../../../LICENSE) · [CC BY 4.0 for original text and figures][cc-by]

[reuse-contact]: https://github.com/sparklesviii23/solved-conjectures/issues/new
[cc-by]: https://creativecommons.org/licenses/by/4.0/

[↑ Solved Conjectures · The whole ledger](../../../README.md#ledger)
