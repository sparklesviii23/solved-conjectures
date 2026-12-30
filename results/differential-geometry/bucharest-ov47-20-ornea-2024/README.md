# OV47-20: Question 47.20

**Status: PROVED**

Source: Liviu Ornea, Misha Verbitsky, *Principles of Locally Conformally Kähler Geometry (v6), Chapter 47* (2024), [arXiv:2208.07188](https://arxiv.org/abs/2208.07188). Field: Complex & Differential Geometry.

## Statement

Text as it appears in the source (copied from the PDF text layer; formulas can be imperfect):

> Let M be a Hopf manifold, and Z ⊂ M a subvariety, possibly singular. 1. Suppose that dimC Z = 2. Prove that the normalization of Z is a smooth LCK surface.2 2. More generally, suppose that the normalization Z̃ of Z is smooth. Will Z̃ always admit an LCK structure? 3. Suppose that dimC Z > 2, and the normalization of Z is also singular. It is unclear if Z can be bimeromorphic to an LCK manifold in this case. We expect that there are complex subvarieties of a Hopf manifold that are not bimeromorphic to an LCK manifold.

## Result

All three parts of Q47.20 answered. Z ⊂ Hopf manifold H, Z̃ ∪ 0 its algebraic A-invariant cone; a torus with positive weights commutes with A, the normalization W of a component is positively graded with one point over the apex, and a finite A-invariant space of homogeneous generators embeds Z^ν = (W∖x)/⟨T⟩ as a closed subvariety of a linear Hopf manifold. (1) dim Z = 2: Sing(W) is finite and C*-invariant, hence the apex, so Z^ν is a smooth surface, strictly LCK with potential. (2) If Z^ν is smooth (any dim >= 2) it is LCK with potential, non-Kähler. (3) Not always bimeromorphic to an LCK manifold: if Z^ν is singular and a smooth model has b1 = 1, Z is bimeromorphic to no compact LCK manifold (Lee class is a nonzero multiple of the Hopf class; fibre volumes of the exceptional set over the C*-invariant singular stratum would be constant and also scale by c^{amk} ≠ 1). Example: Z = {xy = z^2} ⊂ (C^4∖0)/⟨λ⟩, a normal 3-fold singular along an elliptic curve (Singular check). Open: the b1 >= 2 case of (3).

## Replay

Run from this folder:

```bash
read proof.md; cd code && Singular -q check_example.sing
```

## Credit and reuse

If you build on this work, please credit Vlad-Andrei Pomirleanu and cite the result or the specific file you used. If you are unsure how to cite it or need different terms, [please get in touch][reuse-contact].

© 2026 **Vlad-Andrei Pomirleanu** · [MIT for code and formal proofs](../../../LICENSE) · [CC BY 4.0 for original text and figures][cc-by]

[reuse-contact]: https://github.com/sparklesviii23/solved-conjectures/issues/new
[cc-by]: https://creativecommons.org/licenses/by/4.0/

[↑ Solved Conjectures · The whole ledger](../../../README.md#ledger)
