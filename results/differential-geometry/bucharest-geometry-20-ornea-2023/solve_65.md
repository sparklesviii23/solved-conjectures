# GEOMETRY-20 — Ornea–Verbitsky Conjecture 6.4 (arXiv:2301.01077), route "via 6.5"

Date: 2026-12-23. Sources used: 2301.01077 (Sections 5–6) and the book 2208.07188
(Prop. 32.1: the Lee direction is determined by the complex structure; Thm 14.14
and Lemma 14.13: the algebraic structure is the ring of γ-finite functions).
No literature search was done. External theorems are cited from memory and listed in §7.

## 0. Verdict

* **Conjecture 6.4 holds** if "smooth family of compact Vaisman manifolds" means a family
  of Vaisman structures (J_t, g_t) on one compact manifold M that is continuous in t in
  the C^∞ topology. That is the natural reading. In this case all κ(M_t) are equal
  (Theorem B).
  The proof bypasses Conjecture 6.5. It needs one deep external input, the klt
  log-smooth form of Siu's invariance of plurigenera (Theorem S, §7). It also uses
  standard deformation-theory facts (Ebin slice, Montgomery–Zippin, equivariant
  Kuranishi, Baily embedding, functorial resolution). No other gap is known to me.
  Any proof needs an input of Siu's depth, because Conjecture 6.4 implies the
  invariance of κ along real paths in polarized smooth projective families (§6.3).
* **Conjecture 6.5, read literally, is not the right statement.** Theorem 6.3 needs the
  C^*-action to lie in the Zariski closure 𝔾_t of the deck group. With that condition
  6.5 is **false**, already for diagonal Hopf surfaces (§5). Lemma A (§2) shows that it is
  enough for the C^*-action to *commute* with the deck group. With this weaker
  condition the needed uniformity holds along subsequences (§4). That replaces 6.5.
* **Weaker reading.** Suppose only the complex structures J_t vary smoothly, and each
  is of Vaisman type, with no continuity of the metrics. Then the proof needs one more
  input: for t_n → t_0, Vaisman metrics on M_{t_n} must subconverge to a Vaisman metric
  on M_{t_0}. This is the precise remaining obstruction (§6.2).

## 1. Set-up and conventions

M is compact, dim_C M = n ≥ 2. A Vaisman structure is (J, g, θ), where θ is the Lee form,
dω = θ ∧ ω, and ∇θ = 0. We normalise |θ| = 1, so that ω = −dJθ + θ∧Jθ. The Lee field is
V = θ^♯. Both V and JV are holomorphic Killing fields. G is the closure of their flows in
Isom(g) ∩ Aut(J), a compact torus.

When the Lee class is rational (LCK rank 1) the Kähler Z-cover M̃ is a Kähler cone
C(S) = S × R_{>0} over a compact Sasakian manifold S. The deck generator is γ(x, r) =
(φ(x), q r), with q < 1 and φ ∈ Aut(S). The lift of V is a homothety field (∝ r∂_r). The
lift of JV is the Reeb field ξ_S (up to sign and scale).

Plurigenera: P_k(M) = dim H^0(M, K_M^{⊗k}), and κ(M) = limsup log P_k / log k.

Orbifold plurigenera of a compact complex orbifold X: P_k^{orb}(X) = h^0(X, ⌊k(K_X + Δ)⌋).
Here Δ = Σ(1 − 1/m_i) D_i is the branch divisor. κ_orb(X) is defined the same way.

## 2. Lemma A — the quasi-regular reduction only needs a *commuting* circle

**Elementary Lemma E.** Let X be a compact complex orbifold or manifold. Let H be a
connected complex Lie group acting holomorphically on X. Then H acts trivially on every
H^0(X, K^{⊗k}) (orbifold sections).

*Proof.* Set N(s) = ∫_X |s|^{2/k}. This is finite, continuous, and positive for s ≠ 0, and
N(λs) = |λ|^{2/k} N(s). It is invariant under biholomorphisms. So the holomorphic
representation ρ : H → GL(H^0) preserves the compact neighbourhood {N ≤ 1} of 0. Hence
ρ(H) is bounded. For X ∈ Lie H, the entire map z ↦ ρ(exp zX) is bounded, so it is
constant by Liouville. Hence dρ = 0, and ρ is trivial because H is connected. ∎

This replaces the citation [KK, 10.61] in Step 3 of Theorem 6.3, and it needs no klt or
projectivity hypothesis.

**Lemma A.** Let (M, J, g) be compact Vaisman of LCK rank 1, with cover M̃ = C(S) and deck
generator γ. Let T be a compact torus of holomorphic isometries of g. Let ζ ∈ Lie T satisfy:

* ζ generates a circle (ζ is rational);
* θ(ζ) = 0;
* η(ζ) > 0, where η = −Jθ is the anti-Lee form.

Call such a ζ *Reeb-type*. Then:

1. ζ and Jζ lift to commuting, complete holomorphic fields on M̃. They generate a
   proper C^*_ζ-action with finite stabilisers.
2. X_ζ := M̃ / C^*_ζ = S / S^1_ζ is a compact complex orbifold. It carries the Kähler
   form dη' with η' = η_S / η_S(ζ) (a type-I deformation). The class of dη' is
   rational, a multiple of the Euler class of S → X_ζ. So X_ζ is projective (Baily).
3. There is m ≥ 1 such that P_k(M̃/⟨γ^m⟩) = P_k^{orb}(X_ζ) for all k. Hence
   **κ(M) = κ_orb(X_ζ) = κ(X_ζ, K + Δ)**.

*Proof.*

(1) The orbit loops of ζ pair to θ(ζ) · period = 0 with the Lee class. So the circle
lifts to the cover. It preserves the potential, so it acts by cone isometries commuting
with r∂_r. Write ζ = ζ_H + η_S(ζ) ξ_S, with ζ_H in the contact distribution D. Then
Jζ = Jζ_H − η_S(ζ) r∂_r, so d log r (Jζ) = −η_S(ζ) ≤ −c < 0. Since Jζ is homothety-
invariant, it is complete. Every R-orbit of Jζ crosses {r = 1} exactly once. The circle
action is locally free because ζ ≠ 0.

(2) D is J-invariant and complementary to span(ζ, Jζ). Hence D ≅ T X_ζ J-linearly, and
dη'|_D = dη_S|_D / η_S(ζ) > 0. ζ is the Reeb field of η', since ι_ζ dη' = L_ζ η' − d(1) = 0.
The form dη' is the curvature of the orbibundle S → X_ζ.

(3) Write γ = ψ ∘ φ, where ψ is the homothety flow of the lifted Lee field and φ ∈ Aut(S)
commutes with T. The closure of ⟨φ⟩ is compact abelian, so φ^m lies in its identity
component K°. K° is a torus commuting with C^*_ζ. Hence γ^m acts on X_ζ through the
connected complex group generated by T^C and (K°)^C.

The canonical bundle K_{M̃} is isomorphic to π^* K_{X_ζ}^{orb}, via s ↦ ι_v s, where
v = ζ − iJζ. This isomorphism is equivariant for everything commuting with C^*_ζ.

* A section of K^k on M_m := M̃/⟨γ^m⟩ is invariant under the complex flows of ζ, by
  Lemma E on M_m. So it is C^*_ζ-invariant and descends to X_ζ.
* Conversely, a section on X_ζ pulls back to a C^*_ζ-invariant section on M̃. That section
  is γ^m-invariant, by Lemma E on X_ζ. So it descends to M_m.

Finally, κ is invariant under finite étale covers. ∎

**Consequence.** κ(M) can be computed from *any* Reeb-type circle in *any* torus of
holomorphic isometries. The circle does not have to lie in the Zariski closure of ⟨γ⟩.
This is the flexibility that Conjecture 6.5 lacks.

Remark on Theorem 6.3, Step 1. When M' → X has multiple fibres, "H^0(K_{M'}^k) =
H^0(K_X^k)" must be read with the orbifold canonical bundle, that is, ⌊k(K_X + Δ)⌋.

## 3. Theorem B

**Theorem B.** Let (J_t, g_t), t ∈ R, be Vaisman structures on a compact manifold M,
continuous in t in the C^∞ topology. Then κ(M, J_t) is constant.

Since κ is integer-valued, it suffices to prove the following. For every t_0 and every
sequence t_n → t_0 there is a subsequence with κ(M_{t_n}) = κ(M_{t_0}). Write g_n, J_n,
G_n, and use 0 for t_0.

## 4. Proof of Theorem B

**Step 1 (symmetry groups converge into a fixed torus).**

* Ebin slice: g_n = f_n^* s_n, with s_n in the slice through g_0, f_n → id in C^∞, and
  Isom(s_n) ⊂ I_0 := Isom(g_0). Transport J_n and G_n by f_n. Now G'_n ⊂ I_0 preserves
  J'_n, and J'_n → J_0.
* Chabauty compactness: pass to a subsequence with G'_n → H in the Hausdorff sense. H is
  compact abelian and preserves J_0. The Lee and anti-Lee fields lie in the
  finite-dimensional Lie(I_0) and converge, so G_0 ⊂ H°.
* Montgomery–Zippin: there are c_n → 1 in I_0 with c_n^{-1} G'_n c_n ⊂ H° =: T_H.
  Rename: Γ_n := G''_n ⊂ T_H, J''_n → J_0, s''_n → g_0.

**Step 2 (finitely many stabiliser types; equivariant Kuranishi).**

* Build the Kuranishi family of (M, J_0) with the T_H-invariant metric g_0. Its base is
  B ⊂ V := H^1(M, Θ_{J_0}). The map b ↦ J_b is T_H-equivariant, so Stab_{T_H}(b) ⊂ Aut(J_b).
* The gauge fixing comes from a unique implicit-function solution, so it is
  Γ_n-equivariant. This gives diffeomorphisms h_n → id commuting with Γ_n, with
  h_n^* J''_n = J_{b_n}, b_n ∈ B^{Γ_n}, and b_n → 0.
* ĝ_n := h_n^* s''_n is Vaisman for J_{b_n}. Its Lee and anti-Lee fields are the same
  elements of Lie(Γ_n) ⊂ Lie(T_H). They converge to those of g_0.
* T_H acts linearly on V with finitely many characters χ_i. Hence
  Lie Stab(b)° = ∩_{b_χ ≠ 0} ker dχ belongs to a **finite** list of rational subspaces.
  Pass to a subsequence where it is one fixed W ⊇ Lie Γ_n.
* T_W := exp W is a torus. It acts holomorphically on every (M, J_{b_n}) and on (M, J_0),
  and it commutes with Γ_n.

**Step 3 (a fixed Reeb-type circle).**

* On (M, J_{b_n}), average the Lee form θ̂_n of ĝ_n over T_W. Then add α_n: the
  T_H-invariant g_0-harmonic representative of c − [θ̂_n]. Here c ∈ H^1(M, Q) is fixed
  and close to [θ_0].
* Set θ̃_n := avg(θ̂_n) + α_n and ω̃_n := −dJθ̃_n + θ̃_n ∧ Jθ̃_n. This form is closed in the
  LCK sense, dω̃ = θ̃ ∧ ω̃. It is (1,1). It is positive for n ≫ 0, because it converges to
  the corresponding form at n = ∞, built from θ_0 (T_H-invariant) + α_∞, which is
  positive if c is close to [θ_0].
* The Γ_n-flows preserve ω̃_n and lift to non-isometric homotheties, since θ̃_n(V) ≠ 0.
  By Kamishima–Ornea, ω̃_n is Vaisman with Lee class c. A direct computation gives
  ι_V ω̃, ι_{JV} ω̃ ∈ span(θ̃, Jθ̃). So its Lee and anti-Lee fields lie in span(V, JV) ⊂ W.
* For a lattice vector X ∈ Λ_W, θ̃_n(X) = ⟨c, [orbit of X]⟩. This is independent of n.
  So ℓ := θ̃_n|_W is a fixed rational functional, and W' := ker ℓ is a fixed rational
  subspace. W' contains every anti-Lee field ξ̃_n, and ξ̃_n → ξ̃_∞.
* Choose a rational ζ ∈ W' with η̃_∞(ζ) > 0. Then η̃_n(ζ) > 0 for n ≫ 0. So ζ is
  Reeb-type (Lemma A) for every M_n, n ≫ 0, and for M_0.

**Step 4 (leaf spaces converge; apply Siu).**

* The cover M̃ (of class c) and the circle S^1_ζ on it are fixed. S'_0 := {r̃_0 = 1} is a
  global transversal to every J̃_n ζ for n ≫ 0, because the bound d log r̃_0(J̃_n ζ) < 0
  is uniform. So X_n := X_ζ(M_n) ≅ S'_0 / S^1_ζ =: Y as smooth orbifolds.
* The complex structures of X_n are the transverse structures of span(ζ, J̃_n ζ). They
  converge in C^∞ to that of X_0. The polarisation e = Euler class of S'_0 → Y is fixed,
  and it is a Kähler class on each X_n.
* By orbifold Kuranishi, X_n ≅ X_{p_n} with p_n → 0 in the analytic subgerm
  B_e = {e is (1,1)}. The Hodge numbers are constant. Over any disc in B_e, the
  exponential sequence gives a line orbibundle L with c_1 = e, so the family over the
  disc is projective.
* The orbifold Kuranishi family is locally trivial. Functorial resolution then gives a
  simultaneous log resolution, log smooth over the disc, with boundary coefficients in
  [0, 1). Theorem S makes P_{kr}^{orb} constant along every disc.
* P_k is upper semicontinuous in the analytic Zariski topology. An irreducible space
  admits curves through any point that leave any proper analytic subset. So P_{kr} is
  constant on a representative of B_e. Hence κ_orb(X_n) = κ_orb(X_0) for n ≫ 0.
* By Lemma A, κ(M_n) = κ_orb(X_n) = κ_orb(X_0) = κ(M_0). ∎

## 5. Conjecture 6.5 with C^* ⊂ 𝔾_t is false (Hopf counterexample)

Take H_t = (C^2 \ 0)/⟨A_t⟩ with A_t = diag(e^{−1}, e^{−(1+t)}). These are diagonal Hopf
surfaces, hence Vaisman, and κ = −∞.

The Zariski closure 𝔾_t of ⟨A_t⟩ in (C^*)^2 is:

* (C^*)^2 if 1 + t ∉ Q;
* {x^p = y^q} ≅ C^* with weights (q, p) if 1 + t = p/q in lowest terms.

At rational t, the only C^* inside 𝔾_t has weights (q, p), and X_t = P(q, p). No interval
admits a choice C^* ⊂ 𝔾_t with (X_t, L_t) varying smoothly, because the orbifold orders
q, p are unbounded on every interval.

The commuting choice, weights (1, 1), gives X_t = P^1 for every t. That is the choice
Lemma A licenses.

## 6. Remarks

### 6.1 Plurigenera

The argument gives P_k(M_{n,m}) = P_k^{orb}(X_n) for an m-fold cyclic cover. So plurigenera
of M_t are constant up to the μ_m-twist. Only κ is claimed.

### 6.2 Precise obstruction for the weak reading

The weak reading has only J_t smooth and each M_t of Vaisman type. There, Step 1 needs
the following: for t_n → t_0, Vaisman metrics g_n on M_{t_n} exist that subconverge in
C^∞ to a Vaisman metric on M_{t_0}. Normalised Lee fields (Prop 32.1) subconverge to a
J_0-holomorphic field V_∞. But nothing shown here forces V_∞ to be the Lee direction of
M_0, or the metrics to stay non-degenerate. Steps 2–4 are unchanged once this is granted.

### 6.3 Necessity of Siu-type input

Let X_t be a smooth projective family with continuous ample L_t and hermitian metrics.
Then M_t = Tot^∘(L_t)/⟨2⟩ is a continuous family of Vaisman structures with
κ(M_t) = κ(X_t). So Conjecture 6.4 contains the invariance of κ along real paths in
polarized projective families.

## 7. External inputs (cited from memory, not re-proved)

* Ebin slice theorem for the Diff-action on metrics (Ebin 1970).
* Montgomery–Zippin: nearby compact subgroups are conjugate into a subgroup.
* Kuranishi's theorem with compact-group equivariance; the same for compact complex
  orbifolds; Kodaira–Spencer stability of Kähler for orbifolds.
* Baily's orbifold Kodaira embedding.
* Kamishima–Ornea criterion ([KO] in the paper).
* Functorial resolution commuting with smooth morphisms.
* **Theorem S:** for a projective family X → D, log smooth with boundary coefficients in
  [0, 1), h^0(m(K_{X_t} + Δ_t)) is independent of t (Siu 1998/2002, Păun 2007,
  Berndtsson–Păun; klt extension). This is the one deep input. Its exact citation should
  be checked before publication.
