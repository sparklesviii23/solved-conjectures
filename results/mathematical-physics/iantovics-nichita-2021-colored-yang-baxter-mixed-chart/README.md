# Iantovics & Nichita (2021), Eqs. (5)–(9): mixed-chart solutions of the colored Yang–Baxter system (one colour, invertible)

- **Status:** Partially Solved — See Scope. The one-colour invertible mixed-chart case is solved completely.
- **Original Paper:** "On the Colored and the Set-Theoretical Yang–Baxter Equations". László Barna Iantovics (Laszlo Barna Iantovics) and Florin Felix Nichita. *Axioms* 2021, 10(3), 146, Section 2, Eqs. (5)–(9). DOI: [https://doi.org/10.3390/axioms10030146](https://doi.org/10.3390/axioms10030146).
- **Original Open Question:** Classify the solutions of Eqs. (5)–(9). The rational and jointly meromorphic branches are solved in [yang-baxter-2021](../yang-baxter-2021/README.md). The unrestricted discontinuous mixed-chart case remained open.
- **Result Summary:** For one colour and invertible operators, all solutions with arbitrary (also discontinuous) coefficient functions are classified. Every solution is built from a subgroup S, a total preorder (cone) on S with zero class H, an affine homomorphism on H fixing a point κ, and the constant nilpotent operator off S. Over fields of positive characteristic the preorder is trivial.
- **Keywords:** László Barna Iantovics, Laszlo Barna Iantovics, Florin Felix Nichita, Iantovics Nichita, On the Colored and the Set-Theoretical Yang–Baxter Equations, 10.3390/axioms10030146, Axioms 2021, colored Yang–Baxter equation, Eqs. (5)–(9), mixed chart, discontinuous solutions, functional equation, affine group, ordered abelian group, cone, total preorder, UMFST, George Emil Palade University of Medicine Pharmacy Science and Technology of Târgu Mureș, Targu Mures.
- **Remaining open subcases:** several colours with mixed charts, and non-invertible values (γ(α+β−γ) = 0).

## Theorem (one colour, invertible, arbitrary functions)

Use the coordinates (d, e, k) = (α − γ, β − γ, α) of the companion note. Then U solves Eqs. (5)–(9) on an abelian group G if and only if U is one of the following kinds:

- **(N)** U ≡ (0, 0, 1).
- **(I)** U(0) = identity. Data: a subgroup S, a cone D⁺ on S with zero class H, and a homomorphism φ: H → Aff with values fixing κ when D⁺ ≠ H. U = φ on H, (1, 0, κ) on D⁺ \ H, (0, 1, −κ) on −D⁺ \ H, and (0, 0, 1) off S.
- **(II)** U(0) = (1, 0, κ). U = (1, 0, κ) on a cone D⁺ of a subgroup S, (0, 1, −κ) on S \ D⁺, and (0, 0, 1) off S.
- **(III)** U(0) = (0, 1, κ). This is the mirror of (II).

The proof is in `paper.pdf`.

## Verification

- An exhaustive search over all maps Z/n → P²(GF(p)) with invertible values gives exactly the predicted solutions for 13 pairs (n, p), up to GF(7).
- On windows of Z and Z², the cone, the κ pairing and the stabilizer condition are each necessary: valid data pass, and invalid data fail.

```sh
python replay.py
```

## Files

- `paper.pdf`, `paper.tex`: statement and proof.
- `replay.py`: dependency-free exhaustive and window checks.
- `verification.txt`: output.

## Credit

Equations (5)–(9) are due to László Barna Iantovics and Florin Felix Nichita. The coordinate change and the single-chart results are in the companion folder `yang-baxter-2021`.
