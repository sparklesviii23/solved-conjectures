# WAVE2_IMAR-21 — Question 12.2 of Burciu–Palcoux, arXiv:2302.07604

> **Question 12.2.** Is the dual of the Grothendieck ring of a complex fusion category always RN?

**Status: partial — the question is not settled.** Not peer reviewed.

What this note proves:

1. In the source's convention (μ₁ = FPdim), whether the dual is RN depends only on the fusion ring K(C). Galois conjugation and changes of spherical structure therefore cannot give a counterexample. Deligne products preserve RN duals. Any counterexample must have a Grothendieck ring with **no unitary categorification** (Prop. 1).
2. With μ₁ equal to the *categorical* dimension, the answer would be **no**. The Yang–Lee category gives p̂ = −(1+√5)/2, computed exactly (Prop. 2). The source does not use this normalisation.
3. Route (A) is impossible. A commutative integral fusion ring of FPdim pⁿ with a non-RN dual has **no categorification over C at all** (Thm. 3). So the 50 non-RN rings of Q12.3 (FPdim 625 = 5⁴, see ../WAVE2_IMAR-22) are not Grothendieck rings of fusion categories. They do not answer Q12.2.
4. For modular C, an exact formula for the dual constants (Prop. 4). The answer is yes for pseudo-unitary modular C. All non-pseudo-unitary quantum-group categories tested have RN duals, but their rings appear to have unitary categorifications as well.

The gap that remains is stated in §4.

## 1. Definitions (paraphrased; line numbers refer to source paper 2302.07604.txt)

* **Hypergroup, RN** (Def. 1.1, l. 82–96). (H, B) is a hypergroup with structure constants N_{ab}^c. It is *real non-negative* (RN) if every N_{ab}^c ≥ 0. ARN means abelian RN. A fusion ring is a hypergroup with N ∈ Z≥0 and N_{aa*}^1 = 1 (l. 102–104). In that case h_a := 1/N_{aa*}^1 = 1.
* **Dual** (§1.1, eqs. (1.2)–(1.3), l. 130–152). It is defined only for an **abelian** normalised hypergroup. The basis B̂ = {μ_j} is the set of characters (algebra maps H → C). The product is [μ_i ⋆ μ_j](a) = μ_i(a)μ_j(a) for a ∈ B, and μ_i ⋆ μ_j = Σ_k p̂_k(i,j) μ_k.
* **Normalisable hypergroups** (Def. 1.5, Lemma 2.3, Def. 2.4, eqs. (2.7), (2.10), l. 461–533). Fix a character μ₁ that vanishes nowhere on B, and write d_l = μ₁(x_l). Normalise by x_l ↦ x_l/d_l. The dual (H, B, μ₁)^ then has constants

      p̂_k(i,j) = (1/n_k) Σ_l (h_l/d_l) μ_i(x_l) μ_j(x_l) μ_k(x_l*)          (2.10)

  Here n_k = Σ_l h_l |μ_k(x_l)|² is the formal codegree (eqs. (2.2), (2.5)).
* **Which μ₁ for a category** (§9, l. 2254). For any fusion category C the source takes (H, B, μ₁) := (K(C), Irr(C), FPdim) and calls its dual K(C)^. The standing convention (l. 784) is that abelian RN hypergroups are normalised by FPdim. §12.2 also defines dual-Burnside through FPdim. So in Q12.2, **μ₁ = FPdim**, not the categorical dimension. (§9 writes d_i for categorical dimensions. Remark 9.1, ĥ_j = dim(C_j), uses dim(C) = FPdim(C), which holds in the pseudo-unitary case.)
* **Commutativity.** The dual exists only for commutative K(C) (§1.1). §9 assumes "a pivotal fusion category with a commutative Grothendieck ring". So Q12.2 is about fusion categories over C with **commutative** K(C). No braiding is assumed.
* **RN duals known in the source.**
  * Weakly-integral premodular C: the dual is RN and rational [Bur21, Thm 1.2] (l. 210).
  * Unitary C: the dual is RN [LPW21, Cor. 8.5], [ENO25] (l. 211, l. 2897–2898).
  * Remark 9.8 (l. 2361–2365): it is open whether every pseudo-unitary fusion category is unitarizable. A commutative ring with a *unitary* categorification has an RN dual [LPW21].

  **The source proves nothing for pseudo-unitary or integral categories in general.**

## 2. Results

### Proposition 1 (reduction to rings)

(a) Whether K(C)^ is RN depends only on the based ring K(C).

(b) In particular, it is the same for C and for every Galois conjugate and every pivotal or spherical variant of C (they all have the same fusion ring).

(c) K(C⊠D)^ ≅ K(C)^ ⊗ K(D)^ as hypergroups, so RN duals are closed under ⊠.

(d) If K(C)^ is not RN, then K(C) has no unitary categorification.

*Proof.* (a) FPdim is the unique character of K(C) that is positive on the basis. Formula (2.10), with h_l = 1, uses only the character table of K(C), so p̂ is a function of the ring. (b) follows from (a).

(c) The characters of K ⊗ K' are μ ⊗ μ', FPdim is FPdim ⊗ FPdim', and formal codegrees multiply. So (2.10) factorises: p̂_{(k,k')}((i,i'),(j,j')) = p̂_k(i,j) p̂'_{k'}(i',j').

(d) is [LPW21, Cor. 8.5], as cited in the source. ∎

So Q12.2 is equivalent to the following question: *does every commutative fusion ring that is categorifiable over C pass the FPdim-normalised Schur product test?* A negative answer needs a ring that is categorifiable over C but **not unitarily**.

### Proposition 2 (the categorical-dimension normalisation fails)

Let K = Z[τ]/(τ² − 1 − τ) be the ring of the Fibonacci and Yang–Lee categories. The Yang–Lee category is spherical with dim τ = (1 − √5)/2 ≠ 0, so μ₁ := dim is admissible in Lemma 2.3. With this μ₁, (2.10) gives

    p̂_{FP}(FP, FP) = −(1 + √5)/2 < 0,

so this dual is not RN. With the source's μ₁ = FPdim, the same ring has the RN dual

    p̂_{FP}(YL, YL) = (3 − √5)/2,   p̂_{YL}(YL, YL) = (√5 − 1)/2,

and all other constants are 0 or 1. *Proof:* exact computation in `yl_exact.py` (sympy), log `yl_exact.log`. ∎

So the answer depends on the normalisation. Under the source's FPdim normalisation, Yang–Lee and every other Galois conjugate of a unitary category give RN duals, by Prop. 1(b).

### Theorem 3 (route A is impossible; non-categorifiability)

Let R be a commutative fusion ring whose basis elements all have integer FPdim, with FPdim(R) = pⁿ for a prime p. If R^ is not RN, then R is not the Grothendieck ring of any fusion category over C.

*Proof.* Suppose K(C) = R.

1. Then C is integral with FPdim(C) = pⁿ.
2. An integral fusion category of dimension pⁿ is group-theoretical [Drinfeld–Gelaki–Nikshych–Ostrik, *Group-theoretical properties of nilpotent modular categories*, 2007] *(cited)*. Write C ≃ C(G, ω, H, ψ).
3. C is unitary, by the following argument from standard facts *(cited)*:
   * ω ∈ Z³(G, C^×) is cohomologous to a U(1)-valued cocycle, so Vec_G^ω is a unitary fusion category.
   * On H, dψ = ω|_H. The modulus |ψ| is then a 2-cocycle with values in R_{>0}, and H²(H, R_{>0}) = 0. After a coboundary change, ψ is U(1)-valued.
   * So A = C_ψ[H] is a Q-system (special standard Frobenius *-algebra) in Vec_G^ω.
   * C is the category of A-bimodules in Vec_G^ω. Bimodules over a Q-system in a unitary fusion category form a unitary fusion category (Müger 2003; Neshveyev–Yamashita) *(cited)*.
4. By [LPW21, Cor. 8.5], R = K(C) has an RN dual. This contradicts the hypothesis. ∎

**Application.** Every ring in the Q12.3 family (`../WAVE2_IMAR-22/r2_heisp.py 5`) has these components:

* R₀ = K(Rep Heis₁₂₅): 25 invertibles and 4 objects of FPdim 5;
* R₁, …, R₄: five objects of FPdim 5 each.

So FPdim = 625 = 5⁴ and every FPdim is an integer. By Theorem 3, **none of the 50 non-RN rings** (log `../WAVE2_IMAR-22/r2_heisp5.log`), including the rank-49 ring with p̂ = (5 − 4√5)/25, is categorifiable. In particular, none of them is:

* the ring of an integral Z/5-graded extension of Rep(Heis₁₂₅);
* Rep of a semisimple Hopf algebra of dimension 625;
* a group-theoretical category C(G, ω, K, ψ) with |G| = 625.

The GAP enumeration over groups of order 625 proposed in the task is therefore unnecessary. It could only return RN duals.

The same argument works whenever every categorification is known to be unitary, for example when it is forced to be group-theoretical.

### Proposition 4 (modular categories)

Let C be a modular category over C. Use these notations:

* d_j is the categorical dimension and S is the normalised S-matrix, symmetric and unitary, with μ_j(x_i) = S_{ij}/S_{0j}. Then S_{0j} = d_j/D, where D² = dim C > 0.
* s is the label of the FPdim character.
* ε_j = sign(d_j).

Then x_s is invertible in K(C) ⊗ C, and for all i, j, k:

    p̂_k(i,j) = (d_s d_k / (d_i d_j)) · [x_i x_j x_s⁻¹]_k,

where [a]_k is the coefficient of x_k in a.

*Proof.*

1. Characters: μ_l(x_s) = S_{sl}/S_{0l} = S_{0s} FPdim(x_l)/S_{0l} ≠ 0, so x_s is invertible. The formal codegrees are n_l = 1/S_{0l}².
2. Rewrite each character value through the symmetry of S: μ_j(x_l) = S_{lj}/S_{0j} = μ_l(x_j) S_{0l}/S_{0j}, and FPdim(x_l) = μ_l(x_s) S_{0l}/S_{0s}.
3. Insert these into (2.10). The terms combine to

       p̂_k(i,j) = (S_{0s} S_{0k} / (S_{0i} S_{0j})) Σ_l S_{0l}² μ_l(x_i x_j x_{k*} x_s⁻¹).

4. By (2.2), Σ_l S_{0l}² μ_l = Σ_l μ_l/n_l = τ, the coefficient-of-1 functional. Also τ(a x_{k*}) = [a]_k. ∎

**Corollaries.**

* **Pseudo-unitary case.** If C is pseudo-unitary (with its canonical spherical structure), then s = 0 and p̂_k(i,j) = d_k N_{ij}^k/(d_i d_j) ≥ 0. So K(C)^ is RN and isomorphic to K(C) after rescaling. This holds without assuming unitarity or weak integrality.
* **General modular case.** K(C)^ is RN if and only if ε_iε_jε_kε_s [x_i x_j x_s⁻¹]_k ≥ 0 for all i, j, k. Equivalently, the elements β_j := ε_jε_s x_j x_s⁻¹ of K(C) ⊗ Q have non-negative structure constants. The rescaled dual is the ring (K(C), {β_j}), with unit β_s and FPdim(β_j) = |d_j/d_s|.

**Numerical evidence (not a proof).** The scan covers the quantum-group categories C(g, q) with q = e^{πi/ℓ}. The alcove is (λ+ρ, θ_s) < ℓ when the lacing number does not divide ℓ (`qg_dual.py`, `qg_full.py`). Each ring is checked through the Verlinde formula: integral, non-negative constants, rank-many characters.

| g | ℓ (lacing number ∤ ℓ) | ranks |
|---|---|---|
| G₂ | 7–22 | 1–30 |
| B₂ | 5–15, odd (non-modular; full character table taken at the points of Q_s^*) | up to 42 |
| B₃ | 7–13, odd | up to 40 |
| C₃ | 7–13, odd | up to 40 |

* **Sign.** No FPdim-normalised dual constant is below −2·10⁻¹³ (`qg_scan.log`).
* **Pseudo-unitarity.** These categories are not pseudo-unitary at q. For G₂ (ℓ = 8, 10) and B₃ (ℓ = 9, 11), no Galois conjugate C(g, e^{πic/ℓ}) is pseudo-unitary (`galois_check.log`).
* **Formula and isomorphism.** Prop. 4 agrees to 10⁻¹². In every case tested, the rescaled dual is a fusion ring isomorphic to K(C) (`modular_iso.log`).
* **Caveat.** The FPdims of these rings coincide with those of unitary categories: for example Fib⊠Fib for G₂ at ℓ = 10, and SU(2)₇-type values for B₃ at ℓ = 9. So they probably have unitary categorifications and do **not** probe the open part of the question.

Near-group rings Z/n + k (n ≤ 8, k ≤ 2n+1) all have RN duals (`neargroup.log`). This is consistent with Prop. 1 and is not informative.

## 3. Answer

* **Under the source's definition (μ₁ = FPdim): open.** Q12.2 is equivalent to asking whether the FPdim Schur product test is necessary for categorification over C (Prop. 1). The answer is yes for:
  * unitary categories [LPW21];
  * weakly-integral premodular categories [Bur21];
  * pseudo-unitary modular categories (Prop. 4);
  * Galois conjugates of all of these (Prop. 1);
  * Deligne products of all of these (Prop. 1).

  The known non-RN commutative rings (the Q12.3 examples) are not categorifiable (Thm. 3).
* **Under the categorical normalisation μ₁ = dim: no.** Yang–Lee is a counterexample (Prop. 2).

## 4. Proof gaps

* **GAP 1.** Find a fusion category over C with commutative K(C) such that K(C) has no unitary categorification. Without one, no counterexample can exist (Prop. 1(d)). Candidates:
  * non-unitarizable pseudo-unitary categories (none are known; Remark 9.8);
  * categories whose rings have no pseudo-unitary categorification (cf. [Sch22] in the source).
* **GAP 2.** For modular C, prove ε_iε_jε_kε_s [x_i x_j x_s⁻¹]_k ≥ 0 (Prop. 4). This holds in every case tested, and it would settle Q12.2 for all modular categories. The step is unproved because Galois symmetry does not map the unit column to the FPdim column in general: it fails for YL⊠Fib.
* **Cited, not re-proved here:**
  * [DGNO07]: integral fusion categories of dimension pⁿ are group-theoretical;
  * unitarity of bimodule categories over Q-systems;
  * [LPW21, Cor. 8.5];
  * the existence of C(g, q) at these roots of unity (Andersen, Sawin), together with the alcove convention. The Verlinde check verifies the rings; it does not verify the categories.

## 5. Replay

    cd .
    PY=python3
    $PY -I yl_exact.py        # Prop. 2, exact (yl_exact.log)
    $PY -I modular_iso.py     # Prop. 4 formula + dual ≅ K(C) (modular_iso.log), ~10 s
    $PY -I galois_check.py    # pseudo-unitary Galois conjugates (galois_check.log)
    $PY -I qg_full.py G2 7 8 10 11 13 14 16 17 19 20 22   # one line of qg_scan.log; ~10 s per type
    $PY -I neargroup.py       # neargroup.log

## 6. Handoff

* **Goal.** Answer Q12.2: is the FPdim-normalised dual of K(C) RN for every complex fusion category C with commutative K(C)?
* **Assumptions.**
  * The source's definitions: μ₁ = FPdim (§9, l. 2254), h_l = 1, eq. (2.10), and RN means every p̂ ≥ 0.
  * K(C) is commutative; no braiding is assumed.
  * Quantifiers: *for all* C. A counterexample needs *one* C and *one* triple (i, j, k) with p̂ < 0.
* **Result.** Partial. Not peer reviewed.
  * Reduction to rings: a counterexample needs a ring with no unitary categorification.
  * Under categorical normalisation the answer is no (Yang–Lee, exact).
  * Integral non-RN rings of prime-power FPdim, including all 50 Q12.3 rings, are not categorifiable.
  * The pseudo-unitary modular case is yes.
  * Exact formula for the modular case; numerical RN for non-pseudo-unitary quantum-group categories.
* **Failed attempts.**
  * Route A, categorifying the Q12.3 ring: impossible by Thm. 3.
  * Quantum-group categories at non-standard roots of unity (G₂, B₂, B₃, C₃): all RN. Their rings seem to be unitary-categorifiable.
  * Near-group rings: all RN.
  * A proof of GAP 2 by Galois symmetry: fails because the FPdim column need not lie in the Galois orbit of the unit column.
* **Evidence.** `yl_exact.log`, `qg_scan.log`, `modular_iso.log`, `galois_check.log`, `neargroup.log`, and the scripts in this folder.
* **Replay command.** `$PY -I yl_exact.py && $PY -I modular_iso.py` (see §5).
* **Next test.**
  * Prove or refute GAP 2. Start with a modular category whose ring is provably not the ring of any pseudo-unitary modular category, for example from Schopieray's non-pseudo-unitary families.
  * Test rings of non-braided, non-pseudo-unitary categories with commutative K(C): for example equivariantizations or Z/n-extensions of non-pseudo-unitary modular categories, where the fusion rules depend on the twists.
