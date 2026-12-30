# ANALYSIS-4: Introduction (open problem remark)

## Oleinik bounds for the Ignat–Ignat nonlocal convection model

**Pomirleanu Vlad-Andrei** · **Proposed proof**

A nonlocal flow can retain jumps, so a pointwise upper bound on the derivative may fail. A bound on differences between nearby values survives. It separates a term proportional to the distance between the points from an exponentially decaying error.

[Paper (PDF)](report/paper.pdf) · [Read online](report/paper.md) · [LaTeX source](report/paper.tex) · [Report files](report/)

[Original question](https://arxiv.org/abs/1609.03800) · [Bucharest reports](../../../research/bucharest-reports/README.md)

---

Source: Liviu I. Ignat, Tatiana I. Ignat, *Long-time behavior for a nonlocal convection diffusion equation* (2016), [arXiv:1609.03800](https://arxiv.org/abs/1609.03800). Field: Analysis / PDE / Operator Algebras.

## Statement

Text as it appears in the source (copied from the PDF text layer; formulas can be imperfect):

> One of the central properties in the analysis of Burgers’ equation is the so-called Oleinik’s estimate ux ≤ 1/t. In the nonlocal setting there are few results in this direction under the assumption that the convection is local (|u|q−1u)x , q ∈ (1, 2], see [13, 3]. The existence of similar estimates, in local or nonlocal form, for the models where the convection is nonlocal is, as far the authors know, an open problem.

## Earlier result

Oleinik-type estimate for the nonlocal-convection Burgers model u_t = K*u − u + G*(u^2/4) + (G*u)u/2 (K >= 0 even, mass 1, G odd, |G| <= C_GK K, ‖φ‖_∞ = m < 1/C_GK). Negative: jumps are transported exactly, [u]' = −(1 − ½G*u)[u], so an upward jump survives with size >= J e^{−a1 t}; hence no estimate u(x+h) − u(x) <= ω(h)F(t) with ω(0+) = 0 and no bound u_x <= F(t,‖φ‖_1,‖φ‖_∞) holds. Positive, for G >= 0 on (0,∞) (Burgers direction B = ∫Gz > 0) and H(x) = ∫_{|x|}^∞ G <= C_HK K: exact identity v_t = ∫P(x,y)(v(y)−v(x))dy − (H*v)v for v = u_x gives a nonlocal Riccati term, so u_x <= M0/(1 + B M0 t) when Lip+φ = M0 <= γ = (1 − C_GK m)/C_HK, a waiting-time bound u_x <= 1/(B(t − T*)) when μ = γ − ‖G‖_1 m/B > 0 (for the model K = e^{−|x|}/2, G = −κK′ this is exactly m < 1/(2C_GK)), and for all BV data u(x+h) − u(x) <= h/(B[(1−δ)t − c1]) + C e^{−ct}, the exponential defect being necessary. Open: sign-changing G and the regime μ <= 0.

## Earlier verification

Run from this folder:

```bash
read proof.md; cd code && python jump_check.py && python identity_check.py && python check_ident.py && python check_test.py
```

## Credit and reuse

If you build on this work, please credit Vlad-Andrei Pomirleanu and cite the result or the specific file you used. If you are unsure how to cite it or need different terms, [please get in touch][reuse-contact].

© 2026 **Vlad-Andrei Pomirleanu** · [MIT for code and formal proofs](../../../LICENSE) · [CC BY 4.0 for original text and figures][cc-by]

[reuse-contact]: https://github.com/sparklesviii23/solved-conjectures/issues/new
[cc-by]: https://creativecommons.org/licenses/by/4.0/

[↑ Solved Conjectures · The whole ledger](../../../README.md#ledger)
