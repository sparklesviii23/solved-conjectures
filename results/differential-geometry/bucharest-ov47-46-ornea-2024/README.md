# OV47-46: Question 47.46

## Independence of the effective action of the deck closure

**Pomirleanu Vlad-Andrei** · **Proposed proof**

Different coverings can give different abstract groups of transformations. After passing to the action visible on the original manifold and removing transformations that act trivially, the proposed proof recovers the same effective action. The distinction explains the apparent dependence on the cover.

[Paper (PDF)](report/paper.pdf) · [Read online](report/paper.md) · [LaTeX source](report/paper.tex) · [Report files](report/)

[Original question](https://arxiv.org/abs/2208.07188) · [Bucharest reports](../../../research/bucharest-reports/README.md)

---

Source: Liviu Ornea, Misha Verbitsky, *Principles of Locally Conformally Kähler Geometry (v6), Chapter 47* (2024), [arXiv:2208.07188](https://arxiv.org/abs/2208.07188). Field: Complex & Differential Geometry.

## Statement

Text as it appears in the source (copied from the PDF text layer; formulas can be imperfect):

> Let M be a Vaisman manifold, M̃ its Kähler Z-cover, and G the Zariski closure of the Z-action on M̃ , acting on M . A priori, the same complex manifold might have two different Vaisman structures of LCK rank 1, giving two different Kähler Z-covers. Is the G-action independent from the choice of Z-cover? 47.3.2       Sasakian manifolds

## Earlier result

Q47.46 answered yes in complex dimension >= 3: for any Vaisman structure of LCK rank 1 on (M,I), with deck generator A of its Kähler Z-cover and G = Zariski closure of ⟨A⟩, the image G_M of G in Aut(M) is connected, ≅ (C*)^d/Z, and equals the smallest complex Lie subgroup of Aut(M) containing the closure 𝒯 of the Lee and anti-Lee flows (𝒯 is its maximal compact subgroup). Since the Lee field is fixed by the complex structure up to a positive factor (book Prop 32.1), G_M depends only on (M,I), although the groups G themselves can differ (primary Kodaira surface: C* versus C* × Z/N for two different Z-covers, same image E_λ). The question is nontrivial: for b1 >= 3 there are infinitely many Z-covers. Surfaces: b1 = 1 trivial, Kodaira surfaces done; properly elliptic surfaces with b1 >= 3 not written out (the book proves algebraicity of the cone only for dim >= 3).

## Earlier verification

Run from this folder:

```bash
read proof.md
```

## Credit and reuse

If you build on this work, please credit Vlad-Andrei Pomirleanu and cite the result or the specific file you used. If you are unsure how to cite it or need different terms, [please get in touch][reuse-contact].

© 2026 **Vlad-Andrei Pomirleanu** · [MIT for code and formal proofs](../../../LICENSE) · [CC BY 4.0 for original text and figures][cc-by]

[reuse-contact]: https://github.com/sparklesviii23/solved-conjectures/issues/new
[cc-by]: https://creativecommons.org/licenses/by/4.0/

[↑ Solved Conjectures · The whole ledger](../../../README.md#ledger)
