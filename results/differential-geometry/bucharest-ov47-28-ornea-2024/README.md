# OV47-28: Question 47.28

**Status: DISPROVED**

Source: Liviu Ornea, Misha Verbitsky, *Principles of Locally Conformally Kähler Geometry (v6), Chapter 47* (2024), [arXiv:2208.07188](https://arxiv.org/abs/2208.07188). Field: Complex & Differential Geometry.

## Statement

Text as it appears in the source (copied from the PDF text layer; formulas can be imperfect):

> Let M be a compact LCK manifold, and φ : M −→ M ′ a holo- morphic, bimeromorphic map. Clearly, M ′ is equipped with an LCK current. Is M ′ also LCK? It should not always be LCK, otherwise the “LCK Fujiki class C” condition makes little sense.

## Result

Answer to Q47.28 is no: a holomorphic bimeromorphic image of a compact LCK manifold need not be LCK. Construction (dim 3): N = blow-up of the Hopf 3-fold (C^3∖0)/⟨2⟩ at a point, exceptional E ≅ P^2; C1 a line and C2 a conic in E meeting at p, q; M′ = Hironaka's modification of N along C1 ∪ C2 (blow-up orders swapped near p and q); M = blow-up of M′ along the strict transform of the first exceptional fibre over q. M is strict LCK (Hopf blown up along a point and three P^1's, book Thm 37.27; toric check: both flop sides star-subdivide at e1+e2+e3), and φ: M → M′ is the blow-up of a smooth rational curve. M′ has no LCK metric: near E the preimage is simply connected so the Lee form is exact, while [E_p^A] + [E_q^B] = 0 in H_2 there, contradicting positivity of a Kähler form (Hironaka's argument). M′ carries the LCK current φ_*ω. Under the book's convention that Kähler counts as LCK, the classical Hironaka pair already answers no. Positive part: if φ is biholomorphic off a finite set, M′ is LCK; hence the answer is yes for surfaces.

## Replay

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
