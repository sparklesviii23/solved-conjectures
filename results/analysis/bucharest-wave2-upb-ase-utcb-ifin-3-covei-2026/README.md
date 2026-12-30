# WAVE2_UPB_ASE_UTCB_IFIN-3: Conjecture 9.3

**Status: PROVED**

Source: Dragos-Patru Covei, *The Triality of Radial Nonlinear Dynamics: Analysis of Riccati, Schrödinger, and Hamilton–Jacobi–Bellman Equations* (2026), [arXiv:2603.27772](https://arxiv.org/abs/2603.27772). Field: Analysis / PDE / Operator Algebras.

## Statement

Text as it appears in the source (copied from the PDF text layer; formulas can be imperfect):

> Conjecture 9.3 (Universality of the Plateau Mechanism). For any positive, continuous cost function Q(r) with well-defined asymptotic growth, the Riccati solution y(r) converges to a plateau λ∗ that depends only on the asymptotic ratio Q(r)/r^2 and the diffusion parameter σ1 . This plateau is universal in the sense that it is independent of the initial condition and of the detailed shape of Q(r).

## Result

Proved in a precise form, without the source's barrier hypothesis: for every continuous Q ≥ 0 with Q(r)/r² → L ∈ [0,∞), every solution with nonnegative data converges to √L/σ². Trapping arguments above and below the plateau. Negative data can blow up, so independence of the initial condition holds exactly for nonnegative data.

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
