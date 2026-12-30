# Iantovics & Nichita (2021), Eqs. (5)–(9): mixed-chart (unrestricted, discontinuous) solutions of the colored Yang–Baxter system

- **Status:** Solved (exact characterization). All solutions are characterized exactly: any colours, arbitrary discontinuous functions, and zero or non-invertible values. There is explicit global structure for one colour and for identity unit loops.
- **Original Paper:** "On the Colored and the Set-Theoretical Yang–Baxter Equations". László Barna Iantovics (Laszlo Barna Iantovics) and Florin Felix Nichita. *Axioms* 2021, 10(3), 146, Section 2, Eqs. (5)–(9). DOI: [https://doi.org/10.3390/axioms10030146](https://doi.org/10.3390/axioms10030146).
- **Original Open Question:** Classify the solutions of Eqs. (5)–(9). The rational and jointly meromorphic branches are solved in [yang-baxter-2021](../yang-baxter-2021/README.md). The unrestricted discontinuous mixed-chart case remained open.
- **Result Summary:** Theorem 4 reduces Eqs. (5)–(9) for arbitrary functions to four local rules on composable arrows. Zero values are free. For nonzero values: a proportionality rule on nonzero products, and three explicit linear rules on zero products. For one colour (invertible), every solution is built from a subgroup, a cone, an affine homomorphism fixing κ, and the nilpotent operator. For several colours with identity unit loops, every solution is built from a preorder with chain up-sets, a functor and labels.
- **Keywords:** László Barna Iantovics, Laszlo Barna Iantovics, Florin Felix Nichita, Iantovics Nichita, On the Colored and the Set-Theoretical Yang–Baxter Equations, 10.3390/axioms10030146, Axioms 2021, colored Yang–Baxter equation, Eqs. (5)–(9), mixed chart, discontinuous solutions, functional equation, affine group, ordered abelian group, cone, total preorder, UMFST, George Emil Palade University of Medicine Pharmacy Science and Technology of Târgu Mureș, Targu Mures.
- **Remaining open subcases:** none for the characterization. A further refinement is not needed for it: an explicit global structure theorem (beyond the local rules) for several colours with non-identity unit loops.


## Theorem 4 (all solutions, exact characterization)

For composable arrows a (first) and b (second), with M₁ = U(a), M₂ = U(b) and U₃ = U(b∘a) all nonzero:

- (R1) if M₂M₁ ≠ 0 (as lower-triangular matrices [[d,0],[k,e]]), then U₃ ∝ M₂M₁;
- (R2) M₁ = (1, 0, κ) and M₂ = (0, 1, λ): if κ + λ ≠ 0, then U₃ ∝ (0, 0, 1); otherwise there is no condition;
- (R3) M₁ = (0, 1, λ) and M₂ = (1, 0, κ): λe₃ − k₃ + κd₃ = 0;
- (R4) M₁ = (0, 0, 1) and M₂ = (1, 0, ·): e₃ = 0. M₁ = (0, 1, ·) and M₂ = (0, 0, 1): d₃ = 0. If both are (0, 0, 1): no condition.

Arrows with value 0 are unconstrained. `symbolic_table.py` proves rules (R2)–(R4) symbolically over any field. `general_characterization.py` checks the four rules against the original five equations on every value triple over GF(p), p ≤ 7. It also checks them exhaustively on whole assignments.

## Theorem (one colour, invertible, arbitrary functions)

Use the coordinates (d, e, k) = (α − γ, β − γ, α) of the companion note. Then U solves Eqs. (5)–(9) on an abelian group G if and only if U is one of the following kinds:

- **(N)** U ≡ (0, 0, 1).
- **(I)** U(0) = identity. Data: a subgroup S, a cone D⁺ on S with zero class H, and a homomorphism φ: H → Aff with values fixing κ when D⁺ ≠ H. U = φ on H, (1, 0, κ) on D⁺ \ H, (0, 1, −κ) on −D⁺ \ H, and (0, 0, 1) off S.
- **(II)** U(0) = (1, 0, κ). U = (1, 0, κ) on a cone D⁺ of a subgroup S, (0, 1, −κ) on S \ D⁺, and (0, 0, 1) off S.
- **(III)** U(0) = (0, 1, κ). This is the mirror of (II).

The proof is in `paper.pdf`.


## Theorem (several colours, unital, invertible)

Put the points P = colours × G, and let [p, q] be the arrow from p to q. A unital U solves Eqs. (5)–(9) if and only if there are data (a)–(c) that produce U as in (d):

- (a) a G-invariant preorder on P whose up-sets are chains;
- (b) a functor φ on equivalent pairs, with values in the affine group;
- (c) labels κ(p, q) ∉ {0, 1} for p ≺ q. The labels are constant along chains and transported by φ.
- (d) U = φ on equivalent pairs, (1, 0, κ) upward, (0, 1, −κ) downward, and (0, 0, 1) on incomparable pairs.

`unital_several_colours.py` checks both directions against every unital assignment for five (field, group, colours) cases, with zero mismatches.


## Non-unital several-colour case: type-level structure (verified, value-level open)

Give each point a shift according to its unit loop: identity (normal), (1, 0, κ) (lower), (0, 1, κ) (upper) or (0, 0, 1) (null). On the non-null points, the types are exactly as follows. There is one G-invariant preorder ≼ with chain up-sets. An arrow p → q has d ≠ 0 if and only if p ≺ q, or p ∼ q and neither point is upper. It has e ≠ 0 if and only if q ≺ p, or p ∼ q and neither point is lower. `nonunital_type_check.py` confirms this for every solution with (GF(3), 1 group element, 3 colours): 1006 solutions; (GF(5), Z/2, 2 colours): 1292 solutions; and (GF(5), 1 group element, 3 colours): 14,400 solutions.

Null points follow separate rules, which are proved from the unit loop. Arrows into a null point have d = 0, and arrows out of it have e = 0. So arrows between two null points are always (0, 0, 1). The full value-level classification with null points and shifted points is not yet proved.

## Verification

- An exhaustive search over all maps Z/n → P²(GF(p)) with invertible values gives exactly the predicted solutions for 13 pairs (n, p), up to GF(7).
- On windows of Z and Z², the cone, the κ pairing and the stabilizer condition are each necessary: valid data pass, and invalid data fail.

```sh
python replay.py
```


## Several colours: data and an obstruction (open)

`several_colours_search.py` enumerates all invertible solutions for several colours. Counts with trivial spectral group: 49 (2 colours, GF(3)), 251 (2 colours, GF(5)), 605 (2 colours, GF(7)), 1006 (3 colours, GF(3)). With Z/2 and 2 colours: 214 (GF(3)) and 1292 (GF(5)).

The one-colour proof does not extend directly. With one colour, commutativity of the spectral group forces the non-nilpotent values onto a subgroup. With several colours this fails. Over GF(3) with colours 0, 1, 2, all unit loops equal to the identity is consistent with the following values: 0→2 and 1→2 of type (1, 0, 2), 2→0 and 2→1 of type (0, 1, 1), and 0↔1 nilpotent (0, 0, 1). The composite 0→2→1 is a zero product with no constraint. So the non-nilpotent arrows need not form a subgroupoid. A classification for several colours needs a new combinatorial structure. It remains open.

## Files

- `paper.pdf`, `paper.tex`: statement and proof.
- `replay.py`: dependency-free exhaustive and window checks.
- `several_colours_search.py`: exhaustive search for several colours (exploration only).
- `unital_several_colours.py`: exhaustive two-way check of the unital several-colour theorem.
- `nonunital_type_check.py`: type-level check of the shift model (exploration).
- `general_characterization.py`: two-way check of Theorem 4 (all values, all triples; exhaustive assignments).
- `symbolic_table.py`: symbolic derivation of the zero-product rules (SymPy).
- `verification.txt`: output.

## Credit and reuse

Equations (5)–(9) are due to László Barna Iantovics and Florin Felix Nichita. The coordinate change and the single-chart results are in the companion folder `yang-baxter-2021`.

If you build on this work, please credit Vlad-Andrei Pomirleanu and cite the result or the specific file you used. If you are unsure how to cite it or need different terms, [please get in touch][reuse-contact].

© 2026 **Vlad-Andrei Pomirleanu** · [MIT for code and formal proofs](../../../LICENSE) · [CC BY 4.0 for original text and figures][cc-by]

[reuse-contact]: https://github.com/sparklesviii23/solved-conjectures/issues/new
[cc-by]: https://creativecommons.org/licenses/by/4.0/

[↑ Solved Conjectures · The whole ledger](../../../README.md#ledger)
