# GEOMETRY-20: gap (O) without (S_klt)

Date: 2026-12-23. Companion to `closing_gaps.md` (CG) §§7–9 and `solve_65.md`. No literature search was done. Theorems quoted from memory are marked **[mem]**.

## Verdict: NOT closed. The residual gap is exact, and it cannot be bypassed

1. The special structure does **not** remove the need for a klt-type invariance theorem. Theorem N (§4) shows that, for n ≥ 3, Conjecture 6.4 is **equivalent** to statement (O′) below. Only the direction "(O′) ⇒ 6.4" is in CG. The converse is new here.
2. (O′) contains the Kodaira-dimension form of (S_klt) for log-smooth families (V_b, Σ(1 − 1/m_i)D_i) with disjoint smooth D_i (Corollary N′). I know of no proof of this class that avoids MMP/abundance-type input.
3. The suggested routes (1) and (2) fail, for precise reasons given in §3. Siu's proof does **not** transfer verbatim to smooth DM stacks. The obstruction is the same rounding obstruction as in the klt case.
4. Unconditional gains (§2). (O) holds without (S_klt) in three cases:
   * A1: X_{b₀} has a finite orbifold-étale cover by a manifold;
   * A2: Δ = 0 and the quotient singularities are canonical (Reid–Tai);
   * A3: X_{b₀} has a finite orbifold-étale cover satisfying A2.
   This strictly extends PA Theorem D (the free case). Also, κ^orb is constant off a countable subset of each disc and can only jump **up** (§5).

**Required correction.** The CG/handoff verdict "PROVED modulo (S_klt)" should read: *for n ≥ 3, Conjecture 6.4 ⇔ (O′); proved in cases A1–A3, in the free case, and wherever (S_klt) is known [mem: K+B big or B big, or a fibre with a good minimal model].* Note that §8 of CG cites (S_klt) for **all** klt log-smooth families, which is not known.

**(O′).** Let f: 𝒳 → Δ be a smooth proper family of projective orbifolds (smooth DM stacks with trivial generic stabiliser and projective coarse space) that is locally trivial over Δ. Assume:
* every stabiliser is cyclic;
* there is an f-ample line bundle ℒ on 𝒳 whose character is faithful at every stabiliser.

Then κ(X_b, K^orb) is constant in b. Here K^orb = K_{𝒳_b}, so that h⁰(𝒳_b, K^{⊗k}) = h⁰(X_b, ⌊k(K_X + Δ)⌋).

Families of CG §7 satisfy these hypotheses with ℒ = O(1) from ρ₀. The stabilisers lie in ℂ\*, so they are cyclic. ℒ is faithful because Y_b∖0 is smooth.

---

## 1. Isotypic lemma (replaces (S_klt) whenever an étale presentation exists)

**Lemma I.** Let g: 𝒲 → Δ be a smooth projective morphism. Let a finite group G act on 𝒲 by fibre-preserving biholomorphisms. Then for every k ≥ 1 and every irreducible character χ of G, the dimension of the χ-isotypic part H⁰(W_b, kK)^χ is independent of b.

*Proof.* By Siu's invariance of plurigenera for smooth projective families [mem; this is the input already accepted in PA Thm D], h⁰(W_b, kK) is constant. By Grauert's base-change theorem, F := g_\*ω^{⊗k}_{𝒲/Δ} is locally free and F ⊗ k(b) = H⁰(W_b, kK).

G acts on F by holomorphic bundle automorphisms. The projector e_χ = (χ(1)/|G|) Σ_g χ̄(g)·g is a holomorphic idempotent endomorphism of F. Its image is therefore a subbundle of locally constant rank, and its fibre at b is H⁰(W_b, kK)^χ. ∎

**Corollary I′.** Suppose the orbifold family has an orbifold-étale Galois presentation 𝒳 ≅ [𝒲/G] with 𝒲 → Δ smooth projective. Then P_k^orb(X_b) = dim H⁰(W_b, kK)^G is constant for every k.

Here ω_𝒲 is the pullback of K_𝒳, because the presentation is étale. Hence H⁰(𝒳_b, K^k) = H⁰(W_b, K^k)^G.

## 2. Unconditional cases

**A1 (finite manifold cover).** Suppose X_{b₀} admits a finite orbifold-étale cover by a manifold.

*Step 1: the cover spreads.* The family is locally trivial and proper, so the stack 𝒳_Δ deformation-retracts onto 𝒳_{b₀}. This is the orbifold Ehresmann theorem applied to the locally trivial family of CG §7. Hence π₁^orb(𝒳_Δ) = π₁^orb(𝒳_{b₀}). Passing to a Galois closure, the cover extends to a finite étale Galois cover 𝒲 → 𝒳_Δ.

*Step 2: 𝒲 is a projective family.* 𝒲 is a manifold, because the extension is étale over a manifold cover on the central fibre and the local structure is a product. 𝒲 is smooth and proper over Δ. It is projective over Δ: it is finite over the coarse space 𝒳_Δ ⊂ ℙ(w) × Δ, and the pullback of an ample bundle under a finite map is ample.

*Step 3.* Corollary I′ applies.

Example: the free case of PA Theorem D, with G trivial.

**A2 (Δ = 0, canonical).** Suppose no stabiliser contains pseudo-reflections in its chart, so there is no branch divisor. Suppose also that every stabiliser g satisfies Reid–Tai, age(g) ≥ 1. Then X_b has canonical singularities. The family is locally trivial, so CG Prop. O step 1 gives a functorial simultaneous resolution 𝒴 → 𝒳_Δ, smooth and projective over Δ.

For N divisible by the index, K_{Y_b} = π\*K_{X_b} + Σ a_i E_i with a_i ≥ 0. Hence H⁰(X_b, NkK) = H⁰(Y_b, NkK). Siu on 𝒴 makes these constant, and Fact κ-mult (CG §0) gives constant κ^orb.

**A3 (A1 and A2 combined).** Suppose X_{b₀} has a finite orbifold-étale Galois cover X′ (an orbifold, group G) satisfying A2.
* X′ spreads over Δ as in A1.
* The functorial resolution of X′_Δ is G-equivariant.
* P_{Nk}^orb(X_b) = h⁰(Y′_b, NkK)^G.
* Lemma I applies to Y′.

**Not covered.** A1–A3 miss orbifolds whose orbifold-étale covers all keep either a branch divisor or a non-canonical quotient point. This includes:
* every X with π₁^orb(X) = 1 and non-canonical points. Example: ℙ(1,1,3) is the cone point of Y = ℂ³ with weights (1,1,3), n = 3. Its age is (1+1)/3 < 1, and π₁(Y∖0) = 1.
* root stacks along non-divisible divisors (§4).

## 3. Why the suggested routes fail

**(1a) Slice Y_b ∩ {F = 1}.** Let F be any ρ₀-homogeneous polynomial of positive degree. Its zero set on Y_b has dimension n − 1 ≥ 2 and meets Y_b∖0. So the slice is affine, never compact. Its μ_d-quotient is X_b ∖ {F = 0}, so the slice computes nothing compact.

**(1b) No compact smooth model is étale over the orbifold in general.** A compact complex manifold W with a finite group G acting such that [W/G] ≅ X_b would be a finite orbifold-étale cover. Take X = ℙ(1,1,3). Then π₁^orb(X) = π₁(ℂ³∖0)/(image of ℂ\*) = 1, so no such cover exists. The same holds for any ℂ\*-quotient whose link is simply connected and carries a non-free action.

A compact Kähler F with a ℂ\*-action has fixed points, by Białynicki-Birula/Sommese [mem]. So (Y∖0) ×_{ℂ\*} F is never a manifold when Y∖0 has a non-free ℂ\*-action. The only manifold models are non-Kähler ones of the form Z_b = (Y∖0)/q^ℤ, which is where we started.

**(1c) Branched covers: Kawamata, Bloch–Gieseker, and the map ℙ^{N−1} → ℙ(w), x_i ↦ x_i^{w_i}.** All of these add a branch divisor Δ_H, supported on general members or on coordinate hyperplanes. This gives K_W = π\*(K_X + Δ + Δ_H).

Every G-isotypic summand of π_\*ω_W^{⊗k} is ω_X^{[k]}(kΔ) twisted by a *positive* divisor. For a cyclic cover of order m branched along H ∈ |mM|, the summands are ω^k ⊗ M^{e_j} with e_j = km − j + m⌊(j − k)/m⌋ ≥ (k − 1)(m − 1). So no isotypic piece equals O(⌊k(K + Δ)⌋). Writing it as a twist kK_W − kπ\*Δ_H is a negative twist, which is not covered by Siu.

**(1d) Stein cone with Cartan B.** Since n ≥ 2, ω^{[k]}_{Y_b} = j_\*ω^k_{Y_b∖0} is coherent and reflexive on the Stein space Y_b. One can try to lift sections to 𝒴 ⊂ ℂ^N × Δ and S¹-average them to weight 0.

This needs ω^{[k]}_{𝒴/Δ}|_{Y_0} → ω^{[k]}_{Y_0} to be surjective at the apex. By graded Nakayama, that is equivalent to constancy of h⁰(X_b, kK^orb + jL) for **all** j. The case j = 0 is the claim itself, so the argument is circular. Kodaira vanishing settles only j ≫ 0.

**(2) "Siu's proof is chart-local, so it runs verbatim on DM stacks" is false.**

Păun's induction needs sections s^{(p)} of L_p = pK^orb + A for 0 ≤ p < m. The ratios |s^{(p+1)}|²/Σ|s^{(p)}|², and the wrap ratio |σ s^{(0)}|²/Σ|s^{(m−1)}|², must be locally integrable on X₀.

Work in a chart with a pseudo-reflection x ↦ ζx of order e, so that K^orb has local character ζ^c, c ≢ 0 mod e. Invariant sections of L_p vanish along {x = 0} to order a_p ≡ −pc (mod e). These orders are forced, so generators cannot avoid them.

The ratio behaves like |x|^{2(a_{p+1} − a_p)}. It is integrable iff a_{p+1} ≥ a_p. The wrap condition is a_{m−1} ≤ ord σ, and ord σ can be 0. Going once round the cycle, the increments sum to 0, so they would all have to vanish, forcing c ≡ 0. Contradiction.

Twisting by the faithful ℒ (A_p := A + j_pℒ) does not help either. A step p → p+1 needs a positive metric on L_p + (j_{p+1} − j_p)ℒ, so j_p must be non-decreasing. The wrap needs j₀ ≥ j_{m−1}. Hence j_p is constant, and the character constraint fails as before.

Letting the twist grow and taking k-th roots extends only σ ⊗ τ with τ ∈ H⁰(δℒ), δ > 0. This bounds κ(K + Δ + δℒ), not κ(K + Δ).

Under the root-stack dictionary (§4) this is exactly the klt obstruction. The Berndtsson–Păun m-Bergman route has the same issue: one still needs a psh metric on (m − 1)K^orb on the total space that is not ≡ ∞ on X₀ and dominates the fibre extremal metric there. That is the circular step which Siu resolves with A, and it is where the rounding enters.

**(3) A κ-only trick for the non-divisorial part.** Let π: Ỹ → X be a log resolution with reduced exceptional divisor E, and suppose Δ = 0. Then for every k,

  h⁰(X, kK_X^{[ ]}) = h⁰(Ỹ, k(K_Ỹ + E)).

*Proof.*
* (≤) The pullback of a section is a k-form on Ỹ with poles along E of order at most k·max(−a_i) < k. So it lies in k(K + E).
* (≥) A section of k(K + E) restricts to a section over X_reg, which extends by reflexivity.
∎

So case Δ = 0 of (O) reduces to invariance of log plurigenera of log-smooth families (Ỹ_b, E_b) with **reduced** exceptional boundary. That is lc, not klt, and I know no unconditional proof. This route was recorded and not pursued further.

## 4. Theorem N: (O′) is necessary for Conjecture 6.4

**Theorem N.** Let n ≥ 3, and let (𝒳 → Δ, ℒ) satisfy the hypotheses of (O′) with fibre dimension n − 1. Then there is a smooth family (Z_b)_{b∈Δ} of compact Vaisman n-folds with κ(Z_b) = κ^orb(X_b) for every b. Restricting it to a real segment, Conjecture 6.4 implies (O′). Together with CG §9 this gives: **Conjecture 6.4 for n ≥ 3 ⇔ (O′) in dimension n − 1.**

*Proof.*
1. **Vanishing.** Replace ℒ by ℒ ⊗ π\*A^{⊗N}, where A is relatively ample on the coarse space and N ≫ 0. This keeps faithfulness, because A has trivial characters. It also makes ℒ − K_{𝒳/Δ} relatively ample. Orbifold Kodaira vanishing [mem; Baily] then gives H^i(X_b, ℒ^j) = 0 for i > 0, j ≥ 1. Hence h⁰(ℒ_b^j) is independent of b, and f_\*ℒ^j is locally free with base change.
2. **The cone family.** R := ⊕_{j≥0} f_\*ℒ^j is a finitely generated graded O_Δ-algebra, by relative ampleness. After shrinking Δ, choose homogeneous generators of degrees w_1, …, w_N. By base change and graded Nakayama they restrict to generators of every R_b. So 𝒴 := Spec_Δ R ⊂ ℂ^N × Δ is a flat family of cones Y_b = Spec R_b, invariant under ρ₀(λ) = diag(λ^{w_i}).
3. **Smoothness.** Y_b∖0 is the total space of ℒ_b^{−1} minus its zero section. It is a manifold, because ℒ_b is faithful and the stack is smooth. The family 𝒴° → Δ is a submersion.
4. **The Vaisman family.** Fix q ∈ (0, 1). Set Z_b := (Y_b∖0)/⟨ρ₀(q)⟩. Then 𝒵 = 𝒴°/q^ℤ → Δ is a proper submersion, hence a smooth family of compact complex n-manifolds.
   * Choose a hermitian metric h on ℒ that is smooth in b and fibrewise positively curved. Such a metric exists locally by the orbifold Kodaira–Baily theorem. Glue over Δ with a partition of unity in b; positivity survives, because the fibrewise ∂∂̄ of Σχ_α(b)φ_α equals Σχ_α ∂∂̄φ_α.
   * ψ(v) := |v|²_{h^{−1}} on ℒ^{−1}∖0 satisfies ψ(λv) = |λ|²ψ(v). It is strictly psh, by Grauert's criterion: i∂∂̄ log ψ = π\*iΘ_h ≥ 0, together with radial positivity.
   * So i∂∂̄ψ is a Kähler cone metric with holomorphic homothety ρ₀(ℝ_{>0}) and isometric S¹. Its quotient by the real homothety q is Vaisman. All data are smooth in b.
5. **κ(Z_b) = κ^orb(X_b).** This is the argument of CG §7 / solve_65 Lemma A. Contraction with the ℂ\*-generator gives K_{Z_b} ≅ π\*K^orb_{X_b}, and E = ℂ\*/q^ℤ acts trivially on H⁰(K^k) by Lemma E. Hence P_k(Z_b) = P_k^orb(X_b). ∎

**Corollary N′ (what (O′) contains).** Let V → Δ be a smooth projective family with **disjoint** smooth relative divisors D_i and integers m_i ≥ 2. Let 𝒳 be the root stack V(ᵐⁱ√D_i). Then:
* its stabilisers are μ_{m_i}, which are cyclic;
* K_𝒳 = π\*(K_V + Σ(1 − 1/m_i)D_i);
* ℒ := π\*A ⊗ O(Σ𝒟_i) is faithful, and ample for A ≫ 0.

So Conjecture 6.4 in dimension n implies

  κ(V_b, K + Σ(1 − 1/m_i)D_{i,b}) is constant (dim V = n − 1).

This is the κ-form of (S_klt) for this class. The same holds for intersecting components with pairwise coprime m_i, since μ_{m_i} × μ_{m_j} is then cyclic and O(𝒟_i + 𝒟_j) is faithful on it.

Lemma I proves this class unconditionally when each D_i ∈ |m_i M_i| uniformly, by taking the cyclic cover. In general I know no proof [mem: known if K + B or B is big, or if a fibre has a good minimal model (Hacon–McKernan–Xu); verify].

## 5. What is unconditional for κ (weak route)

P_k^orb(X_b) = h⁰ of the flat coherent sheaf O(⌊k(K + Δ)⌋) on the locally product family. So it is upper semicontinuous.

For each k, the jump locus J_k ⊂ Δ is a proper analytic subset, hence discrete in the disc. Write κ_gen for the very-general value. Then κ^orb(X_b) = κ_gen for b ∉ ∪_k J_k, a countable set, and κ^orb(X_b) ≥ κ_gen everywhere.

Consequence for 6.4: in any counterexample with n ≥ 3, κ(M_t) jumps **upward** at a countable set of parameters along each disc of the chain, never downward.

## 6. Checker list

* Lemma I and A1–A3 use only: Siu (smooth projective), Grauert, the orbifold Ehresmann theorem, functorial resolution, and Reid–Tai. All of these are already in CG §10.
* §3(2): the vanishing-order computation in a single pseudo-reflection chart. This is the crux of "no verbatim orbifold Siu".
* Theorem N steps 1–2: flatness of the cone family needs h⁰(ℒ_b^j) constant for **all** j ≥ 0. This comes from vanishing for j ≥ 1, plus h⁰ = 1 at j = 0.
* The status of the κ-form of (S_klt) for disjoint standard-coefficient boundaries needs a literature check, which this brief did not allow.

## Replay / next test
Pure argument; nothing to run. Next test: settle the literature status of Corollary N′'s class. If it is open, Conjecture 6.4 (n ≥ 3) should be stated as **equivalent to an open case of log-invariance of κ**, with unconditional cases A1–A3 and the free case.
