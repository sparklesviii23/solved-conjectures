# ANALYSIS-1: Section 5 (Open Problems)

## Dispersion on finite metric graphs with general local couplings

**Pomirleanu Vlad-Andrei** · **Proposed proof**

Waves can disperse along a network even when its finite core contains cycles. The analysis separates waves trapped in the core from those that escape along the leads. A condition on the vertex couplings and edge phases gives a proposed test for decay.

[Paper (PDF)](report/paper.pdf) · [Read online](report/paper.md) · [LaTeX source](report/paper.tex) · [Report files](report/)

[Original question](https://arxiv.org/abs/1103.0429) · [Bucharest reports](../../../research/bucharest-reports/README.md)

---

Source: Valeria Banica, Liviu I. Ignat, *Dispersion for the Schrödinger equation on networks* (2011), [arXiv:1103.0429](https://arxiv.org/abs/1103.0429). Field: Analysis / PDE / Operator Algebras.

## Statement

Text as it appears in the source (copied from the PDF text layer; formulas can be imperfect):

> The existence of the dispersive properties for the solutions of the Schrödinger on a graph under general coupling conditions on the vertices iut + ∆Γ (A, B)u = 0 is mainly an open problem. The resolvent formula obtained in [19] and [22] in terms of the coupling matrices A and B might help to understand the general problem. In the same papers there are also some combinatorial formulations of the resolvent in DISPERSION FOR THE SCHRÖDINGER EQUATION ON NETWORKS 15 terms of walks on graphs. Such combinational aspects could clarify if the dispersion is possible only on trees or there are graphs (with some of the edges infinite) with suitable couplings where the dispersion is still true.

## Earlier result

Answers the Section 5 question 'is dispersion possible only on trees?': no. The ρ-ring (two vertices joined by arcs a, b, two leads at each vertex, projector couplings A = P, B = I−P, P = (I−S)/2, S = [[ρσ_x, τI],[τI, −ρσ_x]], 0 < ρ < 1) satisfies ‖e^{itΔ}‖_{L^1→L^∞} <= (1+ρ^2)/((1−ρ^2)√(4π|t|)) for all a, b > 0; more generally (D) holds on any graph whose core vertices have internal block ‖S_{v,II}(∞)‖ < 1. Kirchhoff two-lead ring: the P_ac part disperses iff a/b ∈ Q, and the full estimate never holds (embedded eigenvalues); with m lead points P_ac-dispersion fails for a dense G_δ set of lengths. A Wiener-algebra criterion (amplitudes in B(R)) gives dispersion for star graphs with every self-adjoint coupling and for trees under a non-decoupling condition; two δ′ interactions on the line (a tree) fail P_ac-dispersion. Open: a full characterisation (e.g. Kirchhoff rings with >= 3 lead points at almost every length).

## Earlier verification

Run from this folder:

```bash
read proof.md; cd code && python -I numerics.py && python -I check_numerics.py
```

## Credit and reuse

If you build on this work, please credit Vlad-Andrei Pomirleanu and cite the result or the specific file you used. If you are unsure how to cite it or need different terms, [please get in touch][reuse-contact].

© 2026 **Vlad-Andrei Pomirleanu** · [MIT for code and formal proofs](../../../LICENSE) · [CC BY 4.0 for original text and figures][cc-by]

[reuse-contact]: https://github.com/sparklesviii23/solved-conjectures/issues/new
[cc-by]: https://creativecommons.org/licenses/by/4.0/

[↑ Solved Conjectures · The whole ledger](../../../README.md#ledger)
