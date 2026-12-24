# WAVE2_IMAR-21, round 2 — Question 12.2 of Burciu–Palcoux (arXiv:2302.07604)

> **Question 12.2.** Is the dual of the Grothendieck ring of a complex fusion category always RN?

**Status: partial. The question is still open in general.** Not peer reviewed.
Round 1 is in `answer.md` and is not changed. Notation and conventions follow it: μ₁ = FPdim (source §9, l. 2254), and h_l = 1.

## 0. What round 2 adds

1. **Lemma 5 (based subrings).** An RN dual passes to based subrings. The constants of the smaller dual are explicit sums of the constants of the bigger one.
2. **Theorem 6 (braided).** Every **pseudo-unitary braided** fusion category has an RN dual. Modularity is not needed. More generally, the dual is RN for every braided C such that some Galois conjugate of C, with some spherical structure, is pseudo-unitary. Theorem 6 closes the braided half of GAP 1: a counterexample to Q12.2 cannot be a braided category whose ring has a pseudo-unitary braided categorification.
3. **Theorem 7 (symmetry criterion, GAP 2).** Let C be modular. Suppose its S-matrix has a signed-permutation symmetry e(b)S_{a,π(b)} = e(a)S_{π(a),b} with π(0) = s, where s is the FPdim label. Then K(C)^ is RN, and p̂_{π(k)}(π(i),π(j)) = FP_k N_{ij}^k/(FP_i FP_j). Galois symmetry is the special case π = σ̂.
4. **Corollary 8.** If GAP 2 holds for every modular category, then Q12.2 has a positive answer for every braided fusion category. The proof goes through C ⊂ Z(C).
5. **Exact certificates.** The sign condition of GAP 2 reduces to a statement about **rational** numbers, c_{ijk} = [x_i x_j x_s⁻¹]_k ∈ Q. It is checked exactly for 74 quantum-group categories C(g, e^{πi/ℓ}) of types A1, A2, A3, B2, B3, C3, G2 and B4. That includes every non-unitary case that round 1 left as numerical evidence. Each of the 74 has an RN dual, and the proof is complete given the integer fusion data.
6. **Finding.** Some of these categories have no proper nontrivial fusion subcategory, and no Galois conjugate is pseudo-unitary under any spherical structure: C(G₂, q) at ℓ = 16, 17, 19, 20, 22, and the rank-10 and rank-20 prime factors of C(B₃, q) at ℓ = 11 and 13. Theorems 6 and 1(b) therefore do not apply to them. Their duals are still RN, and the symmetry (*) of Theorem 7 exists for all of them, but it is **not** a Galois symmetry. This is the first evidence that touches the open part flagged in round 1 (§2, Caveat). Where the non-Galois symmetry comes from is not known (**GAP 2′**).
7. **GAP 1** is still open for non-braided categories (§6).

## 1. Setup

R is a commutative fusion ring with basis B = {x_0 = 1, x_1, …}. Ch(R) is its set of characters, FP is the FPdim character, and n_μ = Σ_l |μ(x_l)|² is the formal codegree. The source's dual (eq. (2.10)) has constants p̂ defined by the identity of functions on B

    (μ_i/FP)(μ_j/FP) = Σ_k p̂_k(i,j) (μ_k/FP).                         (1.1)

Check: expanding f = μ_iμ_j/FP in the orthogonal basis {μ_k} gives the coefficient (1/n_k) Σ_l f(x_l) conj μ_k(x_l). With μ(x*) = conj μ(x), this is (2.10). The functions μ_k/FP on B are linearly independent, because distinct characters of R⊗C are.

**Modular case.** Let S be the normalised S-matrix, symmetric and unitary, with μ_b(x_a) = S_{ab}/S_{0b}, d_a = S_{a0}/S_{00}, ε_a = sign d_a, and n_b = 1/S_{0b}². Let s be the label with μ_s = FP, so FP_l = S_{ls}/S_{0s}. Substituting into (2.10) gives

    p̂_k(i,j) = (S_{0s}S_{0k}/(S_{0i}S_{0j})) · Σ_l S_{il}S_{jl} conj(S_{kl}) / S_{sl}      (1.2)
             = (d_s d_k/(d_i d_j)) · c_{ijk},     c_{ijk} := [x_i x_j x_s⁻¹]_k .          (1.3)

(1.3) is round 1's Prop. 4. The sum in (1.2) is the "Verlinde formula with base point s".

**Rationality.** x_s is invertible in R⊗C (Prop. 4), so it is invertible in the subalgebra R⊗Q. By Cayley–Hamilton, x_s⁻¹ ∈ Q[x_s]. Hence c_{ijk} ∈ Q, and

    K(C)^ is RN  ⇔  ε_iε_jε_kε_s c_{ijk} ≥ 0 for all i, j, k.                       (1.4)

This is a finite check in exact rational arithmetic once N and the signs ε are known. The criterion does not depend on the spherical structure. Changing the structure by a sign grading χ multiplies the left side by χ_iχ_jχ_kχ_s. This product is 1 whenever c_{ijk} ≠ 0, because x_s⁻¹ is homogeneous of degree g_s⁻¹.

## 2. Lemma 5 (based subrings)

**Lemma 5.** Let R ⊂ R′ be commutative fusion rings with B ⊂ B′. Assume 1 ∈ B, B* = B, and that products of elements of B are supported on B. If R′^ is RN, then R^ is RN. Explicitly, for any characters a, b of R′ that restrict to μ_i and μ_j,

    p̂_k(i,j) = Σ_{c ∈ Ch(R′), c|_R = μ_k} p̂′_c(a,b).

*Proof.*

1. **Extension.** R⊗C ⊂ R′⊗C ≅ C^{n′} are commutative semisimple algebras. The restrictions of the n′ coordinate characters to R⊗C are characters, and they span (R⊗C)*, because the inclusion is injective. A semisimple commutative algebra of dimension n has exactly n characters. So every character of R extends to R′.
2. **FPdim.** FP′ restricted to B is a character of R that is positive on B. By uniqueness of the positive character [EGNO, Prop. 3.3.6], FP′|_R = FP.
3. **Restriction.** Restrict the identity (1.1) for R′, (a/FP′)(b/FP′) = Σ_c p̂′_c(a,b) c/FP′, pointwise to B ⊂ B′. Each c|_B is a character μ_{k(c)} of R. This gives (μ_i/FP)(μ_j/FP) = Σ_k (Σ_{k(c)=k} p̂′_c(a,b)) μ_k/FP.
4. **Comparison.** The functions μ_k/FP are linearly independent, so comparing with (1.1) for R gives the formula. ∎

Consequences:
* Fusion subcategories inherit RN duals from the ambient category, for example SO(3)_k ⊂ SU(2)_k for every k, modular or not.
* A braided C embeds in its centre, so K(C) ⊂ K(Z(C)).

## 3. Theorem 6 (braided categories)

**Theorem 6.** Let C be a braided fusion category over C, spherical with dimensions d. Assume there are σ ∈ Gal(Q̄/Q) and a sign grading χ: Irr(C) → {±1} (χ(k) = χ(i)χ(j) whenever N_{ij}^k ≠ 0) with χ(i)σ(d_i) > 0 for all i. Then K(C)^ is RN. In particular, **every pseudo-unitary braided fusion category has an RN dual**.

*Proof.*

(a) **Pseudo-unitary case.**
1. C has its canonical spherical structure, with d = FPdim [ENO05, Prop. 8.23] *(cited)*.
2. Z(C) is modular [Müger 2003] *(cited)*, with dimensions d(Z) = d(F Z) > 0. A positive character equals FPdim, so Z(C) is pseudo-unitary.
3. By round 1's Prop. 4 corollary, K(Z(C))^ is RN with p̂ = d_c N_{ab}^c/(d_a d_b) ≥ 0. This uses only s = 0, not unitarity.
4. The braiding gives a fully faithful braided tensor functor C → Z(C), x ↦ (x, c_{x,−}). It identifies K(C) with a based subring of K(Z(C)).
5. Apply Lemma 5.

(b) **General case.**
1. C is defined over Q̄ (Ocneanu rigidity). The Galois conjugate σ(C) is a braided spherical fusion category with the same ring and dimensions σ(d).
2. Spherical structures differ by sign characters of the universal grading group [EGNO, §4.7] *(cited)*. Twisting by χ gives dimensions χ(i)σ(d_i) > 0, so the twisted σ(C) is pseudo-unitary.
3. Apply (a), and use Prop. 1(a) (the dual depends only on the ring). ∎

**Remark.** Theorem 6 covers premodular categories, for example C(B₂, q) and C(C₃, q) at odd ℓ whenever condition (G) of §5 holds. Round 1 treated only the modular case.

## 4. Theorem 7 (signed-permutation symmetry) and Corollary 8

**Theorem 7.** Let C be modular and s the FPdim label. Suppose there are a bijection π of Irr(C) with π(0) = s and signs e: Irr(C) → {±1} such that

    e(b) S_{a,π(b)} = e(a) S_{π(a),b}     for all a, b.                          (*)

Then for all i, j, k:

    p̂_{π(k)}(π(i), π(j)) = FP_k N_{ij}^k / (FP_i FP_j) ≥ 0.

So K(C)^ is RN, and the rescaled dual is isomorphic to K(C).

*Proof.*

1. Put a = 0 in (*). Since π(0) = s, S_{s,m} = e(0)e(m) S_{0,π(m)}. Also S_{π(i),l} = e(i)e(l) S_{i,π(l)}.
2. Insert both into the sum in (1.2) with indices π(i), π(j), π(k):

       Σ_l S_{π(i)l}S_{π(j)l} conj S_{π(k)l}/S_{sl} = e(0)e(i)e(j)e(k) Σ_l S_{i,π(l)}S_{j,π(l)} conj S_{k,π(l)}/S_{0,π(l)}.

   Since π is bijective, the Verlinde formula turns the right-hand sum into e(0)e(i)e(j)e(k) N_{ij}^k.
3. Prefactor. Step 1 gives S_{0,π(m)} = e(0)e(m)S_{s,m} and S_{0s} = S_{s0}. So the prefactor in (1.2) is e(0)e(i)e(j)e(k) · S_{s0}S_{sk}/(S_{si}S_{sj}).
4. The signs cancel, and S_{sm}/S_{s0} = FP_m gives the formula. ∎

**Equivalent form.** (*) holds if and only if M := SΠ is symmetric, where Π_{π(b),b} = e(b). M is then unitary and has the same Verlinde fusion rules as S, and its 0-th column is ∝ FP > 0. So (*) says that the ring K(C) carries a *pseudo-unitary symmetric S-matrix*, possibly not realised by any category.

**Special cases.**
* **Galois.** σ(S_{ab}) = ε_σ(a) S_{σ̂(a),b} = ε_σ(b) S_{a,σ̂(b)} [Coste–Gannon; Dong–Lin–Ng] *(cited)*. This gives (*) with π = σ̂ whenever σ̂(0) = s, that is, whenever σ(d) = FP.
* **Products.** (*) is stable under ⊠ (take π₁ × π₂) and under C ↦ C^rev (S ↦ conj S).

**Corollary 8.** Let C be braided. If Z(C) satisfies (*) or (1.4), then K(C)^ is RN.
*Proof.* Lemma 5 applied to K(C) ⊂ K(Z(C)). ∎

Hence GAP 2 for all modular categories implies a positive answer to Q12.2 for all braided fusion categories.

## 5. Computations

**Method** (`r2_exact.py`, `r2_scan.py`):
1. Build the ring of C(g, q), q = e^{πi/ℓ}, by Kac–Peterson/Verlinde with Sawin's alcove (round 1 conventions).
2. Round N to integers (error < 10⁻⁷), then check associativity and the unit **exactly**.
3. Compute ε_a = sign d_a **exactly**, from the Weyl product of sines Π_{α>0} sin(π(λ+ρ,α)/ℓ)/sin(π(ρ,α)/ℓ), using integer parities.
4. Find s, the unique positive row; every FP ≥ 1.
5. Compute y = x_s⁻¹ by exact rational elimination.
6. Compute c_{ijk} with Python integers and test (1.4) exactly.
7. Search for (*) by backtracking (tolerance 10⁻⁹).
8. Condition **(G)**: there is c ∈ (Z/2ℓ)^× such that a ↦ sign σ_c(d_a) is a grading. This is exactly the hypothesis of Theorem 6; the sign of σ_c(d_a) is again computed from parities.
9. Non-modular cases: take the full character table from round 1's `qg_full.py`.
   * If (G) holds, apply Theorem 6.
   * Otherwise find a modular subcategory D with C ≃ D ⊠ C_C(D) [Müger] *(cited)*, certify D exactly by (1.4), and check that C_C(D) is pointed.

**Results** (`r2_exact.log`, 74 categories, ℓ(rank)). None has a negative value in (1.4). For every modular case, and for the modular factor D of every premodular case, a symmetry (*) was found. Every x_s⁻¹ has **integer** coefficients, so x_s is a unit of K(C).

| type | ℓ (rank) | modular? | proof of RN |
|---|---|---|---|
| A1 | 3–20, 22, 24, 26, 28, 30 (ranks 2–29) | yes | Thm 6 (G); also exact (1.4) |
| A2 | 4–11 (3–45) | yes | Thm 6; exact |
| A3 | 5–8 (4–35) | yes | Thm 6; exact |
| B2 | 8, 10, 12, 14 (3–15) | yes | Thm 6; exact |
| B2 | 5, 7 (2, 6) | no | Thm 6 (G) |
| B2 | 9, 11, 13, 15 (12–42) | no, (G) fails | D ⊠ (rank-2 pointed); D exact |
| G2 | 8, 11, 13, 14, 15, 18, 21 | yes | Thm 6; exact |
| G2 | 10 (4) | yes, (G) fails | Fib⊠YL type (G*); exact |
| G2 | **16 (14), 17 (16), 19 (21), 20 (24), 22 (30)** | yes, **no proper fusion subcategory, (G) fails** | **exact (1.4) only**; (*) non-Galois |
| B3 | 7, 9, 12, 14 | yes | Thm 6; exact |
| B3 | **11 (20 = 2·10), 13 (40 = 2·20)** | yes, (G) fails on the prime factor | **exact (1.4)**; (*) non-Galois |
| C3 | 14 (20) | yes | Thm 6; exact |
| C3 | 7, 9 | no | Thm 6 |
| C3 | 11 (20), 13 (40) | no, (G) fails | D ⊠ (rank-2 pointed); D exact |
| B4 | 16 (3), 18 (8) | yes | Thm 6; exact |
| B4 | 9, 11 | no | Thm 6 |
| B4 | 13 (30) | no, (G) fails | D ⊠ (rank-2 pointed); D exact |

Rows that this scan does not cover: G2 ℓ = 12 (rank 1) and B3 ℓ = 15 (rank 70, over the size limit).

**Families named in the task:**
* SU(3)_k: A2, ℓ = k + 3.
* SO(3)_k and PSU(2)_{2k+1}: fusion subcategories of SU(2)_k, covered by Lemma 5.
* Metaplectic SO(N)_2, N = 5, 7, 9: B2 ℓ=10, B3 ℓ=14, B4 ℓ=18.
* Galois conjugates and Deligne products: covered by Prop. 1 and Theorem 7.
* Haagerup–Izumi doubles: **not constructed**. Their Galois conjugates are covered by Theorem 6, because the doubles are unitary.

**Primeness** (`r2_prime.py`, `r2_prime.log`). All fusion subcategories were enumerated as the join-closure of the singly generated ones.
* G2 at ℓ = 16, 17, 19, 20, 22 has only the trivial subcategory and itself.
* B3 at ℓ = 11 has exactly the subcategories of rank 1, 2, 10, 20, and C ≃ (rank 2) ⊠ F₁₀. F₁₀ has no proper nontrivial subcategory and no pseudo-unitary Galois conjugate.
* The same holds at ℓ = 13 with F₂₀.

**Correction to round 1.** Round 1 reported that G2 at ℓ = 8 and ℓ = 10 has no pseudo-unitary Galois conjugate.
* For ℓ = 8, changing the spherical structure by a sign grading makes C itself pseudo-unitary ((G) with c = 1).
* For ℓ = 10, C is a product of two rank-2 factors, each of which satisfies (G) with its own c.

So round 1's B3 and G2 caveat cases are settled by Theorem 6 or by an exact certificate.

## 6. What is proved, and the gaps

**Proved:**
* (i) Lemma 5.
* (ii) Q12.2 holds for every braided C with a pseudo-unitary Galois conjugate under some spherical structure. This includes all pseudo-unitary braided C, unitary or not.
* (iii) Q12.2 holds for every modular C with a symmetry (*), and for every braided C whose centre has one. This includes all products of Galois-twisted pseudo-unitary modular categories.
* (iv) Q12.2 holds exactly for the 74 quantum-group categories in §5 and, by Prop. 1 and Lemma 5, for their Galois conjugates, spherical variants, Deligne products and fusion subcategories.

* **GAP 2′.** Prove (1.4) for every modular category, or equivalently (Theorem 7) find the symmetry (*) in general. The simple categories of §5 show that (*) can hold without any Galois explanation. A proof must explain these non-Galois symmetries. Natural guesses do not:
  * (*) is not Galois composed with a ring automorphism, because ring automorphisms preserve FP;
  * it is not a scaling b ↦ cb of the alcove, because integer scalings reduce to Galois elements up to a grading sign, and (G) was checked for all of those.

  A Langlands-type map ρ ↦ ρ^∨ (the FP point for lacing ∤ ℓ lies at a half-integral point of Q_s^*) is the remaining candidate. It is not checked.
* **GAP 1′.** A counterexample to Q12.2 must now have all of these properties:
  * a commutative ring with no unitary categorification [LPW21];
  * no braided categorification with a pseudo-unitary Galois or spherical twist (Thm 6);
  * if braided, a centre that violates (1.4) (Cor. 8).

  For **non-braided** C there is no reduction. The forgetful map K(Z(C)) → K(C) is a surjective ring map after ⊗Q, but it is not based, and the pointwise product in (1.1) is not transported by it. Whether the rings of F₁₀ or of the G2 categories above have *any* unitary categorification is not decided here. If they have none, they are categorifiable-but-not-unitarily commutative rings, and their duals are still RN.

## 7. Replay

    cd .
    bash run_r2.sh                       # -> r2_exact.log (about 15 min, under 1 GB)
    PY=python3
    $PY -I r2_prime.py G2 10,16,17,19,20,22; $PY -I r2_prime.py B3 11,13     # -> r2_prime.log
    $PY -I r2_scan.py G2 10,16,17,19,20,22;  $PY -I r2_scan.py B3 11,13      # -> r2_factor.log

## 8. Handoff

* **Goal.** Q12.2: is K(C)^ RN, with μ₁ = FPdim, for every complex fusion category with commutative K(C)? Round 2 targeted GAP 2 (modular) and GAP 1.
* **Assumptions.**
  * Cited, not re-proved: Müger (centre modular, splitting off a modular subcategory); ENO (pseudo-unitary implies spherical with d = FPdim; Galois conjugates exist); the EGNO classification of spherical structures by sign gradings; Galois symmetry of modular S-matrices; LPW21.
  * Kac–Peterson/Sawin modular data for C(g, q) at lacing ∤ ℓ (as in round 1).
* **Result.** Lemma 5; Theorem 6 (all pseudo-unitary braided C); Theorem 7 and Corollary 8; exact certificates for 74 categories, including simple categories with no pseudo-unitary Galois conjugate. Q12.2 remains open in general.
* **Failed attempts.**
  * A general proof of (*) through Galois theory. It fails because the (*) symmetries of the G2 (ℓ = 16, …) and B3 (ℓ = 11, 13) prime factors are not Galois.
  * Matching F₁₀'s FPdims with subcategories of unitary categories of types A1, A2, B2, B3, C3, G2 at ℓ ∈ {11, 22, 33}: no match.
  * Ostrik's codegree test for excluding a pseudo-unitary categorification of K(F₁₀): it is vacuous whenever (*) holds.
* **Evidence.** r2_exact.log, r2_factor.log, r2_prime.log; scripts r2_exact.py, r2_scan.py, r2_prime.py, run_r2.sh.
* **Replay.** `bash run_r2.sh` (§7).
* **Next test.**
  1. Identify π for C(G₂, q), ℓ = 16 (rank 14), in Lie terms. Test whether π is the reduction of the long/short similarity of the G₂ root system, which normalises W. That would give a proof of (*) for all C(g, q) with lacing ∤ ℓ.
  2. Then try non-braided examples with commutative rings, such as near-group categories K(G, |G|) and their Galois conjugates, by computing their centres.


## Corrections after a second check

* Corollary 8, §0.4 and §6(iii): read "spherical braided" instead of "braided". The Drinfeld centre
  Z(C) has an S-matrix only when C carries a pivotal (spherical) structure, which a braided fusion
  category is not known to have in general. (Theorem 6 itself goes through C ⊂ Z(C) and Lemma 5 and
  needs no non-degeneracy.)
* §1, the sentence saying (1.4) does not depend on the spherical structure: replace the argument by
  a reference to Proposition 1(a) (the dual depends only on the Grothendieck ring).
