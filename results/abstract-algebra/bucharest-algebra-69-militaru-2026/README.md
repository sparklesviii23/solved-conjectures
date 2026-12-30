# ALGEBRA-69: Question 1

**Status: PROVED**

Source: G. Militaru, *Which groups are automorphism groups of racks?* (2026), [arXiv:2612.01235](https://arxiv.org/abs/2612.01235). Field: Algebra & Yang-Baxter.

## Statement

Text as it appears in the source (copied from the PDF text layer; formulas can be imperfect):

> Which finite groups are represented by finite racks, respectively by finite quandles?

## Result

Question 1 of the source (which finite groups are automorphism groups of finite racks, respectively of finite quandles) is answered by an exact, finitely decidable criterion (Theorem 1): G = Aut(rack) iff there are admissible types U with (Z) the diagonal map Z(G) -> prod_{[H,c] in U} Z(G)/(Z(G) cap H) bijective, and a set A of types with Z <= H such that (O) every automorphism of G fixing U and A is inner; G = Aut(quandle) iff the same holds with U made of quandle types (c in H). The proof gives the rack X_S explicitly, and any rack with finite automorphism group is finite. Theorem 2.2 of the source is (Z) alone. Consequences: Q_{2^m} x A (A abelian, e.g. Q8 x C4) and the extraspecial groups 2^{1+2n}_- are never automorphism groups of racks; groups of order p^3 other than Q8 are; mechanisms for the order-72 and order-200 centreless non-examples. All groups of order <= 63 and of order 81 decided by computer: 14 non-abelian failures up to order 32, 11 more for orders 33-63, and 81#14; every realized group has a verified quandle. Not part of Question 1 and not done here in general: a closed form for p-groups (order 64 partly computed), and a self-contained proof that rack implies quandle (proved here when Z(G) is cyclic; the source attributes the general finite case to A. Saki).

## Replay

Run from this folder:

```bash
read obstruction.md and constructions.md; python verify.py
```

## Credit and reuse

If you build on this work, please credit Vlad-Andrei Pomirleanu and cite the result or the specific file you used. If you are unsure how to cite it or need different terms, [please get in touch][reuse-contact].

© 2026 **Vlad-Andrei Pomirleanu** · [MIT for code and formal proofs](../../../LICENSE) · [CC BY 4.0 for original text and figures][cc-by]

[reuse-contact]: https://github.com/sparklesviii23/solved-conjectures/issues/new
[cc-by]: https://creativecommons.org/licenses/by/4.0/

[↑ Solved Conjectures · The whole ledger](../../../README.md#ledger)
