# GEOMETRY-20 — Ornea–Verbitsky Conjecture 6.4 (arXiv:2301.01077, §6)

**Verdict: PARTIAL.** The conjecture is not proved in general. Below are proofs of:

* **Lemma A.** Every connected complex Lie group acting holomorphically on a compact complex
  manifold acts trivially on all pluricanonical spaces. This gives the pluricanonical case of
  OV Theorem 5.1 without algebraic cones, and it replaces the Kollár–Kovács finiteness input in OV Theorem 6.3.
* **Theorem B (commuting-C\* transfer).** κ(M) = κ(M̃/⟨ρ(q)⟩) for *every* good C\*-action ρ on
  the cone that commutes with the deck transformation γ. The action ρ need **not** lie in the Zariski closure 𝒢 of ⟨γ⟩.
  Theorem B also gives explicit plurigenus inequalities.
* **Corollary C (fixed cone).** Conjecture 6.4 holds for every family M_t = M̃/⟨γ_t⟩ with a fixed cone
  and γ_t in a connected linear algebraic group acting on the cone. This covers all deformations of
  the deck transformation alone, in every dimension. In fact κ is the same for all such γ, with no continuity needed.
* **Theorem 2D.** Conjecture 6.4 holds for n = dim_C M = 2, and trivially for n = 1. Plurigenera are even constant.
* **Theorem D.** Conjecture 6.4 holds, in every dimension, for families that admit locally a smoothly varying
  *free* good C\*-action commuting with γ_t (a weak, regular form of OV Conjecture 6.5).
  In the orbifold case the conclusion holds under the explicit input (O): invariance of orbifold plurigenera.
* **Theorem F.** A uniform Hopf-embedding hypothesis (U) implies the weak form of Conjecture 6.5.
  Under (U), a *single fixed* weight vector w₀ works for all t near t₀. The proof uses a finiteness argument on bounded-degree eigenvalue relations.

The exact obstruction is §10: (E) the local existence of a continuously varying commuting good
C\*-action, plus (O) for orbifold leaf spaces.

---

## 0. Setting, quantifiers, conventions

* A **smooth family of compact complex manifolds over an interval J ⊂ ℝ** means a proper surjective
  submersion 𝓜 → J of C^∞ manifolds with a C^∞ family of integrable complex structures I_t on the
  fibres M_t. By Ehresmann we may identify M_t = M (fixed manifold) with complex structures I_t
  varying smoothly. *Vaisman family*: every (M, I_t) admits a Vaisman metric. We do **not** assume
  that the metrics can be chosen to depend continuously on t. A holomorphic family over a connected complex
  base with Vaisman fibres is a special case, because any two points are joined by smooth real paths.
* P_k(M) := dim H⁰(M, K_M^{⊗k}). κ(M) := limsup_{k→∞} log P_k(M) / log k, with κ = −∞ if P_k = 0 for all
  k ≥ 1. This is OV Definition 6.1.
* **Conjecture 6.4 (target).** For all smooth Vaisman families (M_t)_{t∈ℝ}, the function t ↦ κ(M_t) is constant.
  Since ℝ is connected, it suffices to prove that κ(M_t) is **locally** constant.
* For a compact Vaisman M of dimension n ≥ 2: M̃ is its Kähler ℤ-cover, γ is the generator of the deck group,
  and M̃_c = M̃ ∪ {apex} is the Stein completion. By [OV8, Thm 6.3] M̃_c is affine algebraic. Its regular functions are
  exactly the γ-finite holomorphic functions; we call this the *OV8 structure*. By [OV8, Thm 2.9] it is the unique algebraic structure
  admitting an algebraic contraction.
* A holomorphic C\*-action ρ on M̃ is **good** if it extends to M̃_c fixing the apex and
  ρ(z)x → apex as z → 0 for every x. Equivalently, all ρ-weights on 𝔪/𝔪² are positive.

## 1. Two elementary reductions

**Lemma 1 (upper semicontinuity, real parameter).** For a smooth family M_t and each fixed k,
t ↦ P_k(M_t) is upper semicontinuous.
*Proof.* P_k(M_t) = dim ker(∂̄_t on K_t^k) = dim ker of the elliptic Laplacian □_t, which depends
C^∞ on t. Apply Kodaira–Spencer upper semicontinuity of kernel dimensions of a differentiable family of elliptic
operators. ∎

**Remark.** Lemma 1 alone does not give semicontinuity of κ in either direction, because the neighbourhood
depends on k. This is why a structural argument is needed.

**Lemma 2 (Kuranishi reduction).** Let M_{t₀} = X₀ and let 𝒳 → (B, 0) be its Kuranishi family.
Then for t near t₀, M_t ≅ 𝒳_{b(t)} with b(t) → 0.
*Proof.* Kuranishi's local completeness for all complex structures C^∞-close to I_{t₀}. ∎
Any point of a small connected representative of an analytic germ (S, 0) can be joined to 0 by a finite
chain of holomorphic discs. Use a Noether normalisation p : (S,0) → (ℂ^d,0) of each irreducible component: the preimage
of the line through 0 and p(b) is a curve whose components all pass through 0, and these curves are normalised to discs.

## 2. Lemma A: connected groups act trivially on pluricanonical forms

**Lemma A.** Let M be a compact complex manifold and H a connected complex Lie group acting
holomorphically on M. Then for every k ≥ 1, H acts trivially on V = H⁰(M, K_M^k).

*Proof.* π(g)h := (g⁻¹)\*h is a holomorphic homomorphism π: H → GL(V), with V finite-dimensional.
Write h locally as f·(dz₁∧…∧dz_n)^{⊗k}. The density |f|^{2/k}|dz∧dz̄| is coordinate independent
because the Jacobian J changes f by J^k and |J^k|^{2/k} = |J|². So N(h) := ∫_M |h|^{2/k} is well defined.
N is continuous, satisfies N(λh) = |λ|^{2/k}N(h), N(h) > 0 for h ≠ 0, and N(g\*h) = N(h) for every
biholomorphism g. Hence c‖h‖^{2/k} ≤ N(h) ≤ C‖h‖^{2/k}. The group K = {T ∈ GL(V): N∘T = N} is closed and bounded, hence compact,
and π(H) ⊂ K. Fix a K-invariant Hermitian product, so 𝔨 ⊂ 𝔲(V). The differential dπ is ℂ-linear, so W = dπ(𝔥) is a complex
subspace of 𝔲(V). If X ∈ W then iX ∈ 𝔲(V) is both Hermitian and skew-Hermitian, so X = 0. Hence dπ = 0, and π is trivial on the connected group H. ∎

**Corollary A′.** On a compact Vaisman manifold every pluricanonical section is invariant under the
whole identity component Aut⁰(M), in particular under the Lee and anti-Lee flows. The Lee field ξ = θ♯ − √−1 Iθ♯ is a holomorphic
vector field, and its complex flow is a holomorphic ℂ-action. This is OV Theorem 5.1 for B = K^k, with no
algebraic-cone input.

## 3. Background facts used (with sources)

(F1) [OV8, Thm 6.3, Thm 5.8] O_fin := {γ-finite holomorphic functions on M̃_c} is a finitely generated
normal algebra and M̃_c ≅ Spec O_fin. The operator γ\* is compact on bounded holomorphic functions on
a precompact neighbourhood of the apex, with nonzero eigenvalues of modulus < 1 on the functions vanishing at the apex. Hence the generalised eigenspaces V_μ
are finite-dimensional, and O_fin = ⊕_μ V_μ.

(F2) [OV8 §7, BG Prop. 4.6.2] If ρ is a good algebraic C\*-action, choose ρ-homogeneous generators of O_fin.
This gives a closed equivariant embedding M̃_c ⊂ ℂ^N with ρ(z) = diag(z^{w_i}), w_i > 0.
X := M̃/ρ(ℂ\*) ⊂ ℙ(w) is a projective orbifold, and M̃ is the total space minus zero section of an ample
orbi-line bundle over X.

(F3) [OV9, Thm 4.9; OV1] Vaisman ⇔ holomorphic embedding into a diagonal Hopf manifold. In particular
γ\* is diagonalisable on O_fin, so γ is a semisimple algebraic automorphism. Every compact Vaisman manifold has a
good ρ ⊂ 𝒢⁰ ([OV8 §7]; OV 2301.01077 §6).

**Holomorphic ⇒ algebraic.** Let ρ be any holomorphic C\*-action on M̃ commuting with γ. Then ρ(z)\*
commutes with γ\*, so it preserves each finite-dimensional V_μ. The map z ↦ ρ(z)\*|_{V_μ} is a holomorphic
homomorphism ℂ\* → GL(V_μ), hence algebraic. So ρ is algebraic for the OV8 structure. The same argument applies
to any holomorphic automorphism commuting with γ.

**Weight-j holomorphic functions are regular.** Extend f to an entire function F on ℂ^N by Cartan B. Average F against
e^{−ijθ} over ρ(S¹). The result has only monomials of weighted degree j, so it is a polynomial.

## 4. Theorem B (commuting-C\* transfer)

**Theorem B.** Let M = M̃/⟨γ⟩ be a compact Vaisman manifold, n ≥ 2. Let ρ be any good holomorphic
C\*-action on M̃ commuting with γ, fix 0 < |q| < 1, and set M′ := M̃/⟨ρ(q)⟩. Then:
1. M′ is a compact complex manifold, and γ acts on it.
2. H⁰(M, K^k) ≅ H⁰(M′, K^k)^γ = H⁰(M̃, K^k)^{⟨γ⟩×ρ(ℂ\*)}.
   Also H⁰(M′, K^k) = H⁰(M̃,K^k)^{ρ(ℂ\*)}. These are the orbifold plurigenera of X = M̃/ρ(ℂ\*).
3. There is N ≥ 1, **independent of k**, such that γ^N acts trivially on H⁰(M′,K^k) for all k.
4. P_k(M) ≤ P_k(M′) ≤ N·P_{Nk}(M) for all k ≥ 1. The second inequality is needed only when P_k(M′) > 0.
5. Hence κ(M) = κ(M′) = κ^{orb}(X).

*Proof.*
(1) By (F2), M̃ ⊂ ℂ^N∖0 is a closed ρ-invariant submanifold. ρ(q) is a diagonal contraction, so
M′ is a closed submanifold of the compact Hopf manifold (ℂ^N∖0)/⟨ρ(q)⟩. γ commutes with ρ(q).

(2) ρ descends to a holomorphic ℂ\*-action on M, because it commutes with γ. By Lemma A, every h ∈ H⁰(M,K^k)
is ρ(ℂ\*)-invariant, so its lift h̃ is invariant under ρ(ℂ\*) and γ. Hence h̃ descends to a γ-invariant section on M′.
Conversely, a γ-invariant section on M′ lifts to a section on M̃ invariant under ρ(q) and γ, which descends to M.
For the second statement, apply Lemma A on M′ to the ℂ\*-action ρ, which commutes with ρ(q).

(3) Let 𝒜 be the group of holomorphic automorphisms of M̃ commuting with ρ. Set B = ⊕_{j≥0}B_j, the
ρ-weight-j holomorphic functions on M̃_c. These are regular by §3, and B = O_fin is finitely generated.
Each g ∈ 𝒜 acts on B as a graded automorphism, and g is determined by this action because B separates points. Conversely,
every graded automorphism of B gives an element of 𝒜. So 𝒜 ≅ Aut_gr(B), which is a linear algebraic group: it is the stabiliser of the
relation ideal inside ∏_{j≤D}GL(B_j), where B is generated in degrees ≤ D. Hence π₀(𝒜) is finite.
𝒜 acts algebraically on M̃, commutes with ρ(q), and therefore acts holomorphically on M′.
By Lemma A, 𝒜⁰ acts trivially on H⁰(M′,K^k). Since γ ∈ 𝒜, we get γ^N ∈ 𝒜⁰ with N := |π₀(𝒜)|.

(4) Set R_k := H⁰(M′,K^k). By (3), γ is diagonalisable on R_k with eigenvalues ζ, where ζ^N = 1, and R_k = ⊕R_k^ζ.
The first inequality is P_k(M) = dim R_k^1 ≤ dim R_k. For the second, pick ζ\* with dim R_k^{ζ\*} ≥ dim R_k/N and pick 0 ≠ w ∈ R_k^{ζ\*}.
The map u ↦ u·w^{N−1} sends R_k^{ζ\*} to R_{Nk}^{(ζ\*)^N} = R_{Nk}^1 = H⁰(M, K^{Nk}). It is injective,
because a product of nonzero holomorphic sections on the connected manifold M′ is nonzero.

(5) If P_k(M′) = 0 for all k, then P_k(M) = 0 for all k. Otherwise
log P_{Nk}(M) ≥ log P_k(M′) − log N, and log(Nk)/log k → 1, so κ(M) ≥ κ(M′). The reverse inequality follows from the first inequality in (4). ∎

**Remarks.**
(i) γ may act on R_k = H⁰(M′,K^k) by a nontrivial root of unity, so P_k(M) and P_k(M′) can differ in principle.
No explicit example was checked here. Only κ is transferred in general; (4) is the form we use.
(ii) Sanity check. Suppose K_{M̃} has a nowhere-vanishing form Ω of ρ-weight 0 with γ\*Ω = μΩ. Then (3) forces μ to be a root of unity.
This is consistent: a non-torsion unitary flat canonical bundle cannot occur on a Vaisman manifold. A direct computation gives
H⁰(M,K^k) = {fΩ^k : γ\*f = μ^{−k}f}, which would otherwise give κ = −∞ ≠ κ(M′) = 0.

## 5. Corollary C (fixed cone; all dimensions; unconditional)

**Corollary C.** Let M̃_c be a closed algebraic cone, n ≥ 2. Let 𝔊 be a connected linear algebraic group
acting algebraically on M̃_c, fixing the apex and preserving M̃. Then all compact Vaisman quotients M̃/⟨γ⟩ with γ ∈ 𝔊 have the
same Kodaira dimension. In particular, Conjecture 6.4 holds for every family M_t = M̃/⟨γ_t⟩ with γ_t ∈ 𝔊.

*Proof.* By (F3), γ_i is semisimple, so it lies in a maximal torus T_i of 𝔊 (Borel). The Zariski closure
𝒢_i of ⟨γ_i⟩ lies in T_i, so the good action ρ_i ⊂ 𝒢_i⁰ of (F3) lies in T_i. Maximal tori are conjugate: T₂ = gT₁g⁻¹ with g ∈ 𝔊.
Then κ(M̃/γ₂) = κ(M̃/ρ₂(q)) by Theorem B, and this equals κ(M̃/(g⁻¹ρ₂g)(q)) because g gives a biholomorphism.
The action g⁻¹ρ₂g ⊂ T₁ is good and commutes with ρ₁(q). Theorem B applied to M = M̃/⟨ρ₁(q)⟩ with this action
gives κ(M̃/ρ₁(q)) = κ(M̃/(g⁻¹ρ₂g)(q)). Finally κ(M̃/γ₁) = κ(M̃/ρ₁(q)). ∎

*Examples.*
* Hopf families (ℂⁿ∖0)/⟨A_t⟩: the scalar ρ commutes with every A_t, so κ ≡ −∞.
  This holds even though 𝒢_t jumps densely: A_t = diag(2, 2e^{it}) gives dim G_t = 3 for t/2π irrational and 2 otherwise.
* "Type-I" deformations that move γ_t inside a fixed torus T_ℂ ⊂ Aut(M̃_c).
* Deformations M̃/⟨γ_t⟩ with γ_t ∈ 𝒢⁰ (take 𝔊 = 𝒢⁰). For γ ∈ 𝒢∖𝒢⁰, use Theorem B directly.

## 6. Theorem 2D (n = 2; also n = 1)

**Theorem 2D.** For every smooth family of compact complex surfaces, and in particular every Vaisman
family with n = 2, each P_k(M_t) is constant. Hence κ is constant.
*Proof.* Fix t₀ and take the Kuranishi family over B. By Lemma 2, M_t ≅ 𝒳_{b(t)} with b(t) in a small connected
representative of B_red for t near t₀. Join b(t) to 0 by a chain of holomorphic discs. Iitaka's theorem
says that plurigenera of compact complex surfaces are invariant under holomorphic deformations over a disc
(S. Iitaka, Deformations of compact complex surfaces I, II, 1969–1970; part II in J. Math. Soc. Japan 22). So P_k is locally constant, hence constant on ℝ. ∎
(n = 1: a compact Vaisman curve is an elliptic curve, so κ = 0.)

## 7. Proposition P and Theorem D (regular commuting family)

**Proposition P.** Let (X_t)_{t∈J} be a smooth family of compact complex manifolds. Assume each X_t is
projective with an ample line bundle L_t, and that λ = c₁(L_t) ∈ H²(X;ℤ) is locally constant. Then each P_k(X_t) is
locally constant.
*Proof.*
1. Take the Kuranishi family 𝒳 → B of X₀ = X_{t₀}. Nearby fibres are Kähler (Kodaira–Spencer) and h^{p,q} is constant.
   The image σ(b) of λ in H²/F¹ = H^{0,2}(𝒳_b) is a holomorphic section over B_red. Let B_λ = σ⁻¹(0), a closed analytic set.
   It contains b(t) for t near t₀.
2. Restrict the family to a small Stein contractible neighbourhood S of 0 in B_λ. Then R²π\*𝒪 is locally free with base change.
   So λ ∈ H²(𝒳_S, ℤ) maps to 0 in H²(𝒳_S, 𝒪) = H⁰(S, R²π\*𝒪), and λ = c₁(ℒ) for some line bundle ℒ.
3. ℒ₀ is ample, since ampleness depends only on c₁ (Kodaira). Ampleness is open, so after shrinking S the family 𝒳_S → S is projective (Grauert).
4. Pull back to holomorphic discs joining any b ∈ S to 0. Each pullback is a smooth projective family over a disc.
   Siu (1998/2002; Păun 2007) gives constancy of P_k along each disc. ∎

**Theorem D (regular case, unconditional).** Let (M_t) be a smooth Vaisman family, n ≥ 2. Assume that
for each t₀ there is ε > 0 and, on the fixed ℤ-cover M̃ with deck γ, a C^∞ family of **free** good
holomorphic C\*-actions ρ_t on (M̃, Ĩ_t), commuting with γ, for |t − t₀| < ε. Assume also that the quotients M′_t = M̃/⟨ρ_t(q)⟩ form a smooth family.
Then κ(M_t) is constant.
*Proof.*
1. By Theorem B, κ(M_t) = κ(M′_t).
2. The torus ρ_t(ℂ\*)/⟨ρ_t(q)⟩ acts freely and smoothly in t, so X_t = M′_t/T² is a smooth family of compact manifolds.
   M̃_c is a normal Stein contraction of the zero section, so L_t is ample (Grauert).
   c₁(L_t) is the Euler class of the circle bundle M̃/ρ_t(ℝ_{>0}) → X_t, so it is locally constant.
3. M′_t → X_t is a principal elliptic bundle whose vertical tangent bundle is holomorphically trivial. Hence K_{M′} = π\*K_X and
   P_k(M′_t) = P_k(X_t). Proposition P makes these locally constant. ∎

**Theorem D′ (orbifold case).** The same statement without "free" holds under hypothesis **(O)**:
for a smooth family of compact projective orbifolds X_t with locally constant orbifold polarisation
class, κ^{orb}(X_t) is locally constant.
Proof as in Theorem D, using orbifold Kuranishi theory and (O) in place of Siu.
(O) is known when X_t is smooth (Proposition P) and when dim X_t = 1, where it is numerical.
It is expected from the orbifold version of the Siu–Păun L²-extension argument, which works in local uniformising charts.
Tsuji, arXiv:1008.1466, claims invariance of log plurigenera for projective families of klt pairs; this was not
verified here to cover quotient-singular fibres.

## 8. Theorem F (uniform Hopf embedding ⇒ a fixed commuting weight)

**Hypothesis (U) at t₀.** For |t − t₀| < ε there are holomorphic embeddings M_t ↪ H(A_t) = (ℂ^N∖0)/⟨A_t⟩, with:
* A_t = diag(α₁(t),…,α_N(t)), diagonal in one fixed basis, 0 < |α_i(t)| < 1, and α continuous in t;
* the ideals I_t of the cones C_t = M̃_t ∪ {0} ⊂ ℂ^N generated by A_t-eigenpolynomials of degree ≤ D, with D independent of t.

**Theorem F.** Under (U) there are w₀ ∈ ℤ^N_{>0} and ε′ > 0 such that, for all |t − t₀| < ε′:
* ρ_{w₀}(z) = diag(z^{w₀,i}) preserves C_t and commutes with A_t;
* hence κ(M_t) = κ^{orb}(X_t), where X_t = (C_t∖0)/ρ_{w₀}(ℂ\*) ⊂ ℙ(w₀) lies in a **fixed** weighted projective space, and M′_t lies in a fixed Hopf manifold.

If moreover |α_i(t₀)| is independent of i, one can take w₀ = (1,…,1). That action is free, so Theorem D applies and κ is constant near t₀ **unconditionally**,
provided the embeddings vary smoothly.

*Proof.* Let Λ₀ = {v ∈ ℤ^N : α(t₀)^v = 1}. The vector ℓ = (−log|α_i(t₀)|)_i is positive and orthogonal to Λ₀.
Λ₀^⊥ is a rational subspace, so it contains integral w₀ arbitrarily close in direction to ℓ, and w₀ > 0.
The set F = {v : |v|₁ ≤ 2D, α(t₀)^v ≠ 1} is finite. By continuity, α(t)^v ≠ 1 for all v ∈ F and all t near t₀.
A generator f = Σc_m z^m of I_t is an A_t-eigenvector of degree ≤ D. Any two of its monomials satisfy α(t)^{m−m′} = 1 with |m−m′|₁ ≤ 2D,
so m − m′ ∈ Λ₀ and ⟨w₀,m⟩ = ⟨w₀,m′⟩. Thus every generator is w₀-homogeneous, and C_t is ρ_{w₀}-invariant.
ρ_{w₀} is diagonal, so it commutes with A_t. Theorem B applies.
If |α_i(t₀)| = r for all i, then v ∈ Λ₀ implies r^{Σv_i} = 1, so Σv_i = 0, and w₀ = (1,…,1) ⊥ Λ₀. ∎

*Why this matters.* Conjecture 6.5 demands ρ_t ∈ 𝒢_t, but 𝒢_t jumps densely: its relation lattice Λ_t gains relations with unbounded exponents near t₀.
Theorem B removes the condition ρ_t ∈ 𝒢_t. Theorem F shows that bounded-degree data never see the large-exponent relations.

## 9. Main conditional theorem

Conjecture 6.4 holds for a smooth Vaisman family if, near every t₀:
* (E) a smoothly varying good commuting C\*-action exists, which is implied by (U) with smoothly varying embeddings (Theorem F); and
* (O) holds for the resulting orbifold family.

(O) is not needed when the action is free (Theorem D), for example when |α_i(t₀)| is independent of i.
Each step above is proved in §§2–8 except (E)/(U) and (O).

## 10. Exact obstruction (what remains open)

1. **(E)/(U): a family version of the OV8 algebraicity theorem.** For a smooth Vaisman family, find locally in t
   Hopf embeddings with A_t diagonal in a fixed basis and cone ideals generated in **uniformly bounded degree**.
   Equivalently, find a continuous choice of good C\*-actions commuting with γ_t.
   Intrinsically, this is uniform control near t₀ of the spectrum of γ_t\*. The eigenspaces are V_μ(t) = H⁰(M_t, L_μ), where L_μ is the flat bundle with monodromy μ, and h⁰ is jointly upper semicontinuous in (t, μ).
   What is missing is uniform generation of O_fin,t by eigenspaces with |μ| ≥ δ, plus uniformly bounded relation degree.
   With these, the argument of Theorem F goes through verbatim.
2. **(O): orbifold invariance of plurigenera.** Needed only when no commuting good action is free.
   No published reference covering quotient-singular projective families was located. The approach via a log resolution fails because
   simultaneous resolution does not exist in families.

## 11. Failed or abandoned attempts

* **Use 𝒢_t directly, as in OV's sketch.** This fails, because 𝒢_t and G_t jump on dense sets (Hopf example, §5).
  Theorem B makes this unnecessary.
* **Semicontinuity of P_k (Lemma 1) to get semicontinuity of κ.** This fails: the neighbourhood depends on k, and no effective
  non-vanishing is available for orbifold pairs.
* **Hilbert-function argument on the graded cone.** P_k = dim(A_t)_{ka} when the cone is Gorenstein. Its κ-growth is
  locally constant only once the family X_t ⊂ ℙ(w₀) exists, i.e. under (U). Without (U), continuity of
  the monodromy μ_t of the flat bundle K_{M_t} gives only upper semicontinuity of |μ_t|, so the
  attempt was dropped.

## 12. Next tests

* Try to prove (U) from OV8's Riesz–Schauder argument with t-uniform constants. Work on a fixed fundamental annulus with sup-norms.
  The γ_t\* are compact operators, and their Riesz projections onto |μ| ≥ δ vary continuously.
* Check whether Kollár's Seifert-bundle theory, or Kresch–Vistoli finite flat covers, give (O) for quasi-smooth families in ℙ(w).

References (all cited in the text): OV 2301.01077; OV8 = arXiv:2208.05833 (Thm 2.9, 5.8, 6.3, §7);
OV9 = arXiv:2112.03363 Thm 4.9; OV1 Math. Ann. 332 (2005); Kodaira–Spencer (stability, semicontinuity);
Kuranishi (local completeness); Iitaka, Deformations of compact complex surfaces I–II; Siu 1998/2002;
Păun 2007; Borel (semisimple elements lie in maximal tori; conjugacy of maximal tori); Grauert
(exceptional sets, relative ampleness); Cartan B; BG = Boyer–Galicki, Sasakian Geometry §4.5–4.6.
