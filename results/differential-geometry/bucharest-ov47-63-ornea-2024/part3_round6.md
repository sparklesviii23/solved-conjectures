# OV Question 47.63, part 3, n ≥ 3: round 6

Status: **not peer reviewed. Not yet. Proof gaps are marked
**GAP**; results taken from the literature or from textbooks are marked *(cited)* and were not
re-checked against their sources (no literature search or web lookup was made in this round). This file
continues part3_round5_S1.md, part3_round5_V.md, part3_round5_main.md and part3_round4.md (and the
earlier files) and uses their notation. Earlier files are not changed.

**Conventions (as in part3_round4.md).** LCK: dω = θ∧ω, θ closed, ω(Y, Z) = g(JY, Z). On 1-forms
(Jα)(Y) := α(JY), d^cθ := d(Jθ); on functions d^c f := −J df, so dd^c = 2i∂∂̄ and dd^c|z|² = 4Σdx_j∧dy_j.
Kähler cover p: M̂ → M (universal cover, deck group Γ = π₁(M)), ω̃ = φ p*ω, θ = −d log φ,
γ*φ = χ(γ)φ, g̃ = φg, so log χ(γ) = −∫_γ θ. (H_a): a nowhere-zero holomorphic n-form Ω̃ on M̂ with
|γ*Ω̃/Ω̃| = χ(γ)^{−a}; w := −a > 0. For a real holomorphic vector field V (L_V J = 0) with lift Ṽ,
L_Ṽ Ω̃ = c_V Ω̃ with c_V ∈ ℂ constant, V ↦ c_V a character of the Lie algebra 𝔥 of real holomorphic
vector fields, c_{JV} = i c_V (part3_round3.md Lemma R3.7). X := θ^♯ is the Lee field. Aut₀(M) is the
identity component of the group of biholomorphisms; it is a complex Lie group with Lie algebra 𝔥
*(cited: Bochner–Montgomery)*. "LCK metric with potential": an LCK metric whose Kähler cover form is
dd^cψ with ψ > 0 automorphic (part3_round5_S1.md conventions). "Yes on M": M carries some LCK
metric with potential.

New notation. For a closed θ′ = θ + dg ∈ [θ] put φ′ := e^{−g}φ (so θ′ = −d log φ′) and

  ν_{θ′} := i^{n²} Ω̃∧Ω̄̃ · φ′^{−2w},

a smooth positive volume form on M̂. It is Γ-invariant (γ*(Ω̃∧Ω̄̃) = χ^{2w}Ω̃∧Ω̄̃ and
γ*φ′^{−2w} = χ^{−2w}φ′^{−2w}), so it is a volume form on M. If θ′ is the Lee form of a metric ω′ of the
conformal class, ν_{θ′} = e^{u′}ω′ⁿ with u′ the function u of part3_round5_main.md for ω′; in the Ricci
gauge ν_θ is a constant multiple of ωⁿ.

## 0. Summary

**Result of this round: the general case is not settled.** Nothing below is a counterexample, and no
proof of Yes in general was found. New results, with complete proofs except where a cited input is
named:

1. **Lemma R6.1 (weighted Lee pairing; every holomorphic field, no torus, no metric).** For every real
   holomorphic vector field V and every closed θ′ ∈ [θ]:
     Re c_V = a · ∫_M θ′(V) ν_{θ′} / ν_{θ′}(M).
   This extends part3_round3.md Prop. R3.8 from fields in a compact torus to all of 𝔥.
2. **Corollary R6.2 (angle 1 made exact).** Let ζ be the L²(g, ν_{θ′})-orthogonal projection of the
   Lee field onto 𝔥 (equivalently its holomorphic part in the ∂̄-Hodge decomposition of (1,0)-fields).
   Then c_V = (a/ν(M))(⟨ζ, V⟩ − i⟨ζ, JV⟩) for every V ∈ 𝔥. So ζ ≠ 0 ⟺ c ≢ 0 ⟺ Aut₀(M) does not
   preserve |Ω̃|, and then Re c_ζ < 0. A holomorphic Lee field X (any gauge) has Re c_X < 0.
3. **Theorem R6.4 (Yes ⟺ a circle moves |Ω̃|).** For n ≥ 3, (H_a), a < 0, the following are
   equivalent: (i) Yes on M; (ii) M carries an LCK metric with potential with Lee class [θ]; (iii) M
   carries a holomorphic S¹-action whose orbits have weight χ ≠ 1; (iv) some circle in Aut₀(M) does
   not preserve |Ω̃|; (v) Re c ≢ 0 on the Lie algebra of a maximal compact subgroup of Aut₀(M).
   (iii) ⇒ (ii) ⇒ (i) and (iii) ⇔ (iv) ⇔ (v) are complete; (i) ⇒ (iii) uses the cited embedding
   theorem (OV-E) and (J) of part3_round5_V.md through Theorem R5.1 there.
   **Corollary R6.5.** Part 3 is equivalent to: *every compact LCK manifold with n ≥ 3, [θ] ≠ 0 and
   (H_a), a < 0, has a holomorphic circle action whose orbits have weight ≠ 1.* In particular an
   (H_a) manifold (a < 0, n ≥ 3) without nonzero holomorphic vector fields would be a counterexample.
4. **Prop. R6.7 (Lee-flow criterion).** If the Lee field X of an LCK metric is holomorphic, Φ_t is the
   flow of its lift, and Φ_{−T}*ω̃ > ω̃ for one T > 0, then ψ_T := ∫_{−T}^0 φ∘Φ_s ds is an explicit
   LCK potential (Lee class [θ]). Example R6.8 is a metric in the round 4 GAP class (holomorphic,
   non-Gauduchon Lee field with non-compact flow) that the criterion settles.
5. **Theorem R6.11 (Hopf-fibre bundles).** Let M → B be a holomorphic fibre bundle over a compact
   connected base whose fibre is a primary Hopf manifold (ℂ^m∖0)/⟨f⟩ with f linear (any m ≥ 2), or any
   primary Hopf surface (m = 2, also resonant non-linear f). Then for **every** LCK structure on M
   (no (H_a) needed), M carries an LCK metric with potential with Lee class [θ]. If n ≥ 3 and (H_a),
   a < 0, then also b₁(M) = 1 and b₁(B) = 0 (cited input of Theorem R5.1). This closes the round 5
   GAP on resonant non-linear monodromy and on the globalisation of the logarithm field, for locally
   trivial bundles with primary fibres; in particular, for n = 3, a locally trivial Hopf-surface bundle
   over a curve of genus ≥ 1 carries no LCK structure with (H_a), a < 0.
6. **Prop. R6.13 (twisted products with a Kähler factor).** Quotients of (ℂ^m∖0) × X, X compact
   Kähler of dimension d, by groups of product maps containing a contraction are never Kähler; for
   d ≥ 2 they carry no LCK metric (cited Vaisman theorem); for d = 1 (H_a) forces X to be an elliptic
   curve.
7. **Theorem R6.14 (duality for angle 2).** For fixed [θ], the admissible set {h > 0 : D_θ(h) > 0},
   D_θ(h) := φ^{−1}dd^c(φh), is an open convex cone, and it is empty iff there is a nonzero positive
   (n−1, n−1)-current T with D_θ*T ≤ 0. Every such T has ∫ d^cθ ∧ T ≤ 0, while (H_a) gives
   ∫ d^cθ ∧ T > 0 only for dd^c-closed T. This is the precise form of the missing input.

**What failed.** Angle (1): no argument gives ζ ≠ 0 from the sign of a (by Corollary R6.5 this would
produce holomorphic vector fields on every (H_a) manifold); and when Re c_V ≠ 0 the flow of V may be a
closed line in Aut(M) (Lemma R6.3, Example R6.8), which cannot be averaged. Angle (2): the
continuity method has no admissible starting point; its dual obstruction is not excluded by (H_a)
(§6). Angle (3): both proposed families are excluded (Theorem R6.11, Prop. R6.13), so no
counterexample.

## 1. The weighted Lee pairing

**Lemma R6.1.** Let (M, ω, θ) be compact LCK with (H_a), a ∈ ℝ. For every real holomorphic vector
field V on M and every closed 1-form θ′ ∈ [θ],

  Re c_V · ν_{θ′}(M) = a ∫_M θ′(V) ν_{θ′}.

*Proof.* Work on M̂ with Ṽ, the lift of V, which commutes with Γ. L_ṼΩ̃ = c_VΩ̃ gives
L_Ṽ(Ω̃∧Ω̄̃) = (c_V + c̄_V)Ω̃∧Ω̄̃. Since θ′ = −d log φ′, Ṽ(φ′^{−2w}) = −2w φ′^{−2w} Ṽ(log φ′)
= 2w θ′(V) φ′^{−2w}. Hence L_V ν_{θ′} = (2 Re c_V + 2w θ′(V)) ν_{θ′} on M. By Cartan's formula
L_V ν = d(ι_V ν), whose integral over the closed manifold M vanishes. So
0 = 2 Re c_V ν_{θ′}(M) + 2w ∫ θ′(V) ν_{θ′}, and w = −a. ∎

Remarks. (1) No metric, no compactness of the flow of V and no invariance of θ′ is used. If V lies in
the Lie algebra of a compact torus T and θ′ = θ_T is T-invariant, θ_T(V) is constant
(part3_round3.md Prop. R3.8) and the lemma gives Re c_V = aθ_T(V), which is Prop. R3.8.
(2) r6_check.py part A checks the identity on Hopf manifolds (n = 2, 3) with non-homogeneous
automorphic φ′ and random linear fields, including Re c_{JV} = −Im c_V (errors ≤ 5e-12), and
that it fails with a wrong weight (negative control).

**Corollary R6.2 (holomorphic part of the Lee field).** In the setting of Lemma R6.1 let g′ be any
Riemannian metric compatible with J (for instance an LCK metric ω′ with Lee form θ′) and
⟨Y, Z⟩ := ∫_M g′(Y, Z) ν_{θ′}. Let X′ be the g′-dual of θ′ and ζ the ⟨,⟩-orthogonal projection of X′
onto the finite-dimensional *(cited: H⁰(M, TM) is finite dimensional)* J-invariant space 𝔥. Then for
every V ∈ 𝔥

  c_V = (a / ν_{θ′}(M)) (⟨ζ, V⟩ − i⟨ζ, JV⟩).

Consequently: (a) c ≡ 0 on 𝔥 iff ζ = 0; (b) if ζ ≠ 0, Re c_ζ = (a/ν(M))‖ζ‖² ≠ 0; (c) if X′ is
holomorphic, then ζ = X′ and Re c_{X′} = (a/ν(M)) ∫ |θ′|²_{g′} ν_{θ′} < 0 for a < 0 ([θ] ≠ 0 forces
θ′ ≢ 0); (d) ζ ≠ 0 iff some element of Aut₀(M) does not preserve |Ω̃| (more precisely, iff some
lifted flow scales |Ω̃|). Since ⟨,⟩ is J-invariant, ζ^{1,0} is the Hermitian L²-projection of X′^{1,0}
onto H⁰(TM), i.e. the harmonic (holomorphic) part of X′^{1,0} in the Hodge decomposition
X′^{1,0} = ζ^{1,0} + ∂̄*β for the ∂̄-complex of T^{1,0} *(cited: Hodge theory of elliptic complexes)*.

*Proof.* θ′(V) = g′(X′, V), so Lemma R6.1 reads Re c_V = (a/ν(M))⟨X′, V⟩ = (a/ν(M))⟨ζ, V⟩ for
V ∈ 𝔥. Applying it to JV ∈ 𝔥 and c_{JV} = ic_V: −Im c_V = Re c_{JV} = (a/ν(M))⟨ζ, JV⟩. (a), (b)
follow (a ≠ 0 is needed only for (a) ⇒: if a = 0 both sides vanish). (c): ζ = X′ if X′ ∈ 𝔥, and
θ′(X′) = |θ′|². (d): the lift of exp(tV) scales Ω̃ by e^{tc_V} and |Ω̃| by e^{t Re c_V}. ∎

Corollary R6.2 is the exact version of angle (1): the holomorphic part of the Lee field is non-zero
exactly when the character c is non-zero, and it is gauge-independent in this sense, although ζ
itself depends on (θ′, g′).

## 2. Circles and the characterisation of Yes

**Lemma R6.3 (one-parameter subgroups).** Let G be a Lie group and t ↦ exp(tV) a one-parameter
subgroup. Then either its closure is a compact torus, or it is a closed subgroup isomorphic to ℝ.

*Proof.* The closure Ā is a closed connected abelian subgroup, hence a connected abelian Lie group,
Ā ≅ ℝ^p × T^q *(cited: structure of connected abelian Lie groups)*. Let pr: Ā → ℝ^p be the
projection. pr∘exp(tV) = tv for some v ∈ ℝ^p, and its image is dense in ℝ^p (the image of a dense set
under a continuous surjection), so p ≤ 1. If p = 1 and v ≠ 0, t ↦ pr(exp(tV)) is a homeomorphism onto
ℝ, so t ↦ exp(tV) is a proper injective immersion, its image is closed, hence equal to Ā, and Ā ≅ ℝ
(q = 0). If p = 1 and v = 0, the image lies in {0} × T^q, which is closed, so p = 0. If p = 0, Ā is a
torus. ∎

So a holomorphic field V with Re c_V ≠ 0 either generates a compact torus (and Theorem R6.4(iv)
holds) or a closed line. Example R6.8 below shows that the second case happens for holomorphic Lee
fields on manifolds that do have a potential.

**Theorem R6.4.** Let (M, ω, θ) be compact LCK, [θ] ≠ 0, with (H_a), a < 0. Consider:
(i) M carries an LCK metric with potential (any Lee class);
(ii) M carries an LCK metric with potential with Lee class [θ];
(iii) there is a real holomorphic vector field Y whose flow is periodic with period 1 and whose orbit
     loops represent a class γ_Y ∈ π₁(M) with χ(γ_Y) ≠ 1;
(iv) there is a circle S ⊂ Aut₀(M) (a compact one-parameter subgroup) that does not preserve |Ω̃|,
     i.e. Re c ≠ 0 on Lie S;
(v) Re c ≢ 0 on Lie K, for a maximal compact subgroup K of Aut₀(M).
Then (iii) ⇔ (iv) ⇔ (v) ⇒ (ii) ⇒ (i), with complete proofs (for n ≥ 2). If n ≥ 3, also (i) ⇒ (iii),
using the cited inputs (OV-E), (J) and Theorem R5.1 of part3_round5_V.md.

*Proof.* *A periodic field.* Let Y have flow of period 1 and lift Ỹ, with flow Ψ̃_t on M̂. Ψ̃_1 covers
id_M, so it is a deck transformation; it is the element γ_Y obtained by lifting an orbit loop (the
path s ↦ Ψ̃_s(x̃), 0 ≤ s ≤ 1, ends at Ψ̃_1(x̃)). From L_ỸΩ̃ = c_YΩ̃, Ψ̃_t*Ω̃ = e^{tc_Y}Ω̃, so
|γ_Y*Ω̃/Ω̃| = e^{Re c_Y}, and (H_a) gives

  Re c_Y = −a log χ(γ_Y).                                                                (2.1)

(iii) ⇔ (iv): by (2.1) and a ≠ 0, for a periodic Y, Re c_Y ≠ 0 iff χ(γ_Y) ≠ 1; a circle is the flow of
a periodic field, normalised to period 1.

(iv) ⇔ (v): Aut₀(M) is a connected Lie group, so its maximal compact subgroups are connected and
conjugate, and every compact subgroup lies in a conjugate of K *(cited: Cartan–Iwasawa–Malcev)*.
c∘Ad_g = c for g ∈ Aut₀(M): Ad_{exp U} = exp(ad_U) and c∘ad_U = 0 because c vanishes on brackets.
So if Re c ≠ 0 on Lie S, then Re c ≠ 0 on Ad_g Lie S ⊂ Lie K for suitable g. Conversely, if Re c ≠ 0 at
some U ∈ Lie K, U lies in the Lie algebra of a maximal torus T of the compact connected group K
*(cited)*; elements of Lie T with periodic flow (the rational span of the kernel lattice of
exp: Lie T → T) are dense in Lie T, and Re c is linear and continuous, so Re c ≠ 0 on one of them.

(iii) ⇒ (ii): the flow of Y is a holomorphic action of the circle S = ℝ/ℤ. Average as in
part3_round3.md Prop. R3.8 (its existence part uses no (H_a)): take θ_S := ∫_S s*θ ds ∈ [θ], a metric of
the conformal class with Lee form θ_S, and average it over S. The result ω_S is S-invariant and LCK
with Lee form θ_S. L_Yθ_S = 0 and dθ_S = 0 give d(θ_S(Y)) = 0, so θ_S(Y) is a constant, and
integrating over an orbit loop, θ_S(Y) = ∫_{γ_Y} θ_S = −log χ(γ_Y) ≠ 0. Theorem R5.3 of
part3_round5_S1.md (L_Yω_S = 0, θ_S(Y) ≢ 0) gives an LCK metric with potential with Lee form θ_S ∈ [θ].

(ii) ⇒ (i): trivial.

(i) ⇒ (iii) for n ≥ 3. By (OV-E) M carries an LCK metric ω_p with potential whose weight cover is
Z∖{0} → M with deck group ⟨A⟩, Z ⊂ ℂ^N closed algebraic, A ∈ GL(N, ℂ) a contraction with A(Z) = Z, and
Kähler form dd^cφ_p, φ_p∘A = χ_p(A)φ_p. By Lemma R5.2(a) of part3_round5_V.md, χ_p(A) < 1. By (J) the
Zariski closure G of ⟨A⟩ is a commutative algebraic group preserving Z; choose ℓ ≥ 1 with A^ℓ ∈ G°
and L ∈ Lie G° with exp L = A^ℓ (exp: Lie G° → G° is onto for G° ≅ (ℂ^*)^r × ℂ^s). The linear flow
exp(sL) preserves Z and 0, hence Z∖{0}, commutes with A, and descends to a holomorphic flow on M with
time-1 map A^ℓ = id_M: a periodic holomorphic field Y on M whose orbit loops lift to paths from z to
A^ℓ z. For ω_p, log χ_p(γ_Y) = log φ_p(A^ℓz) − log φ_p(z) = ℓ log χ_p(A) ≠ 0. By Theorem R5.1 of
part3_round5_V.md, [θ] = x[θ_p] with x > 0, so log χ(γ_Y) = −∫_{γ_Y} θ = x ℓ log χ_p(A) ≠ 0. ∎

**Corollary R6.5.** Let n ≥ 3. A compact LCK manifold (M, ω, θ) with [θ] ≠ 0 and (H_a), a < 0, is a
counterexample to part 3 iff Aut₀(M) contains no circle that moves |Ω̃|; by Lemma R6.1, iff
θ_K(U) = 0 for every U ∈ Lie K and some (every) K-invariant θ_K ∈ [θ], i.e. iff every orbit of every
compact group of automorphisms has weight 1. In particular: (a) if H⁰(M, TM) = 0, or if Aut₀(M) has
trivial maximal compact subgroup, M is a counterexample; (b) Yes on M implies ζ ≠ 0 (Corollary R6.2);
(c) part 3 is equivalent to the existence statement of §0 item 3.

*Proof.* Theorem R6.4 (i) ⇔ (v), and Lemma R6.1 with θ′ = θ_K (θ_K(U) constant for U ∈ Lie K by
Prop. R3.8, applied to a torus containing U). ∎

So the question is now an existence question for holomorphic circle actions. All Yes results of
rounds 3–6 produce such an action (Vaisman, Theorem R5.7, Corollaries R5.8–R5.9, Theorem R6.11), and
no (H_a) manifold without holomorphic vector fields is known in this file: **GAP**.

## 3. The Lee flow

**Lemma R6.6.** For every LCK metric (no holomorphy, no (H_a)), with X̃ the lift of the Lee field:
X̃ = −∇̃φ (gradient for g̃), ι_X̃ω̃ = −d^cφ, ι_{JX̃}ω̃ = dφ, hence

  L_X̃ ω̃ = −dd^cφ,   L_{JX̃} ω̃ = 0.

*Proof.* g(X, ·) = θ = −dφ/φ and g = g̃/φ give g̃(X̃, ·) = −dφ. For any Y, ω̃(∇̃φ, Y) = g̃(J∇̃φ, Y)
= −g̃(∇̃φ, JY) = −dφ(JY) = −(Jdφ)(Y) = d^cφ(Y), and ω̃(J∇̃φ, Y) = g̃(J²∇̃φ, Y) = −dφ(Y). Cartan's
formula with dω̃ = 0. ∎ (r6_check.py B2 checks both contractions on a non-flat Kähler form.)

So JX always preserves ω (this was used in part3_round5_main.md Prop. R5.6), and the Lee flow moves ω̃
by dd^c-exact forms of automorphic functions. Compare Prop. R5.4: φB(θ) = dd^cφ.

**Prop. R6.7 (Lee-flow criterion).** Let (M, ω, θ) be compact LCK with holomorphic Lee field X, and
Φ_t the flow of X̃ on M̂ (complete, holomorphic, commuting with Γ). Then:
(a) Φ_t*ω̃ = ω̃ − dd^cF_t with F_t := ∫_0^t φ∘Φ_s ds, automorphic of weight χ;
(b) for T > 0, ψ_T := ∫_{−T}^0 φ∘Φ_s ds is positive, automorphic of weight χ, and
    dd^cψ_T = Φ_{−T}*ω̃ − ω̃;
(c) if Φ_{−T}*ω̃ > ω̃ on M̂ for one T > 0, equivalently
      exp(∫_0^T |θ|²_g∘Φ^M_{−s} ds) · (Φ^M_{−T})*ω > ω   on M
    (Φ^M the flow of X on M), then ψ_T is an LCK potential: ω′ := φ^{−1}dd^cψ_T is an LCK metric with
    Lee form θ and Kähler cover form dd^cψ_T. More generally it suffices that
    ∫ ρ(T)(Φ_{−T}*ω̃ − ω̃) dT > 0 for some ρ ≥ 0 with compact support in (0, ∞).
(d) Necessary condition for (c): at every zero p of θ, φ has a non-degenerate local minimum with
    dd^cφ(p) > 0. The condition (c) holds for every T > 0 if ω is Vaisman or if ω itself already has
    B(θ) > 0.

*Proof.* (a) d/dt Φ_t*ω̃ = Φ_t*L_X̃ω̃ = −Φ_t*dd^cφ = −dd^c(φ∘Φ_t) by Lemma R6.6, since the
biholomorphism Φ_t commutes with d^c. Integrate from 0 to t. φ∘Φ_s∘γ = φ∘γ∘Φ_s = χ(γ)φ∘Φ_s.
(b) F_{−T} = −ψ_T, and φ > 0. (c) dd^cψ_T > 0 and ψ_T > 0 of weight χ: ω′ = φ^{−1}dd^cψ_T descends
and is LCK with Lee form θ (part3_round5_main.md Lemma R5.1(a)–(b) with the potential ψ_T; its
preferred gauge is ψ_T^{−1}dd^cψ_T). Downstairs, Φ_{−T}*ω̃ = (φ∘Φ_{−T}) p*(Φ^M_{−T})*ω and
d/dt log φ(Φ_{−t}x̃) = −(dφ/φ)(X̃) = θ(X) = |θ|²_g, which gives the displayed form. The averaged
version is the same argument with ∫ρ(T)ψ_T dT. (d) At a zero p of θ, X(p) = 0, the factor is 1 at p,
and (dΦ^M_{−T})_p = exp(−T ∇X(p)); X̃ = −∇̃φ so ∇X̃(p) = −Hess φ(p), which is complex linear (X
holomorphic) and g̃-symmetric; exp(T Hess φ(p))*ω̃_p > ω̃_p for T > 0 iff Hess φ(p) > 0. For a
Vaisman metric X is Killing and |θ| is a non-zero constant c, so the factor e^{c²T} > 1 and
(Φ^M)*ω = ω. If B(θ) > 0, d/dt Φ_{−t}*ω̃ = Φ_{−t}*(φB(θ)) > 0. ∎

Under (H_a), Corollary R6.2(c) gives Re c_X < 0, and with |Ω̃|²_{ω̃} = e^{u}φ^{2w−n}
(part3_round5_main.md Lemma R5.3), det_{ω̃}(Φ_{−T}*ω̃) = e^{−2T Re c_X} e^{u − u∘Φ_{−T}}
(φ/φ∘Φ_{−T})^{2w−n}. For 2w ≤ n (a ≥ −n/2) this tends to infinity exponentially (u is bounded and
φ∘Φ_{−T} ≥ φ). So the backward Lee flow always expands the **volume** of ω̃; criterion (c) needs
expansion in **every** direction, and that was not proved: **GAP** (holomorphic Lee field case of
round 4).

**Example R6.8 (a metric of the round 4 GAP class settled by Prop. R6.7).** M = (ℂⁿ∖0)/⟨λ⟩,
0 < λ < 1, n ≥ 2, ω̃ = dd^c|z|², φ = Σ_j c_j|z_j|² with c_j > 0 not all equal, ω := ω̃/φ. This is LCK
with Lee form θ = −d log φ and (H_{−n/2}) (Ω̃ = dz₁∧…∧dz_n). Here X̃ = −∇̃φ = −½Σ_j c_j(x_j∂_{x_j} + y_j∂_{y_j}), the real field
of the holomorphic field −½Σ_j c_j z_j∂_{z_j}, is holomorphic (c_X = −½Σc_j < 0, as Corollary R6.2(c)
requires), |θ|²_g = (Σc_j²|z_j|²)/(Σc_j|z_j|²) is not constant, so ω is not Vaisman and (Theorem
R4.6) not Gauduchon; the flow of X is diag(e^{−c_jt/2}), which is not relatively compact in
Aut(M) = GL(n, ℂ)/⟨λ⟩ (Lemma R6.10(a) with C(λI) = GL(n, ℂ); its image in PGL(n, ℂ) is unbounded;
identification of topologies by the open mapping theorem for Lie groups *(cited)*); and θ vanishes on
the Lie algebra of the closure of the JX-flow (diagonal rotations preserve φ). So the metric lies in the
case left open in part3_round4.md §0 item 6. Prop. R6.7 applies: Φ_{−T}*ω̃ − ω̃ =
4Σ(e^{c_jT} − 1)dx_j∧dy_j > 0 and ψ_T = Σ_j (e^{c_jT} − 1)|z_j|². (r6_check.py part C, n = 2,
c = (1, 3), exact.) Of course this M is a Hopf manifold and has a potential anyway; the example only
shows that Prop. R6.7 reaches metrics that Theorem R4.6 and Prop. R4.7 do not.

## 4. Hopf-fibre bundles (angle 3, first family)

A **primary Hopf manifold** is H = (ℂ^m∖0)/⟨f⟩, m ≥ 2, with f ∈ Aut(ℂ^m), f(0) = 0, a contraction
(f^k → 0 locally uniformly); ⟨f⟩ acts freely, properly discontinuously and cocompactly, and
π₁(H) = ⟨f⟩ ≅ ℤ since ℂ^m∖0 is simply connected *(cited, standard)*. C(f) denotes the centraliser of f
in the group Aut(ℂ^m, 0) of biholomorphisms of ℂ^m fixing 0. A **holomorphic fibre bundle** with fibre
H over a compact connected complex manifold B is a holomorphic map π: M → B with charts
π^{−1}(U_i) ≅ U_i × H whose transition maps have the form (e, h) ↦ (e, g_{ij}(e)h), g_{ij}(e) ∈ Aut(H).
(By the Fischer–Grauert theorem *(cited)* every proper holomorphic submersion all of whose fibres are
biholomorphic to H is of this form.)

**Lemma R6.9 (fibre lemma).** Let π: M → B be a holomorphic fibre bundle with compact connected
fibre F of complex dimension k ≥ 1 and compact connected base, and (ω, θ) LCK on M with [θ] ≠ 0.
Then θ|_{F_e} is not exact for any fibre F_e.

*Proof.* (This is part3_round4.md Theorem R4.3(a), with the base and the fibre dimension general.)
Over a ball U ⊂ B, π^{−1}(U) ≅ U × F, and the restriction classes [θ|_{F_e}], e ∈ U, correspond; B is
connected, so if θ|_{F_e} is exact for one e, it is exact for all. Suppose so. Let p: M̃ → M be the
minimal Kähler cover, with deck group D = π₁(M)/ker χ, χ injective on D, ω̃ Kähler, γ*ω̃ = χ(γ)ω̃.
Exactness on F_e means that π₁(F_e) → π₁(M) → D is trivial, so every component of p^{−1}(F_e) maps
biholomorphically onto F_e. For x̃ ∈ M̃ let S(x̃) be the component of p^{−1}(F_{πp(x̃)}) through x̃, and
V(x̃) := ∫_{S(x̃)} ω̃^k > 0. Over a ball U, each component of p^{−1}(π^{−1}U) is a covering of U × F with
trivial monodromy, hence ≅ U × F, and the S(x̃) in it are the slices {e} × F; these are homologous and
ω̃^k is closed, so V is locally constant, hence constant on the connected M̃. For γ ∈ D,
γS(x̃) = S(γx̃), so V = ∫_{S(x̃)} γ*ω̃^k = χ(γ)^k V. Hence χ ≡ 1 on D, so D is trivial and θ is
exact, contradicting [θ] ≠ 0. ∎

**Lemma R6.10 (centralisers and a central logarithm).** Let f define a primary Hopf manifold H and
assume (α) f is linear (any m ≥ 2), or (β) m = 2. Then:
(a) every automorphism of H lifts to an element of C(f), and Aut(H) = C(f)/⟨f⟩;
(b) there are ℓ ≥ 1 and a holomorphic vector field L on ℂ^m, vanishing at 0, with time-1 map f^ℓ and
    g_*L = L for every g ∈ C(f);
(c) L descends to a holomorphic field L_H on H with periodic flow (time-1 map id_H), invariant under
    Aut(H), whose orbits represent f^ℓ ∈ π₁(H).

*Proof.* (a) A biholomorphism of H lifts to ĝ ∈ Aut(ℂ^m∖0) (ℂ^m∖0 is the universal cover) normalising
⟨f⟩, so ĝfĝ^{−1} = f^{±1}. ĝ and ĝ^{−1} extend holomorphically to ℂ^m *(cited: Hartogs, m ≥ 2)*, the
extension is a bijection of ℂ^m mapping ℂ^m∖0 onto itself, so ĝ(0) = 0. ĝfĝ^{−1} is a contraction and
f^{−1} is not, so ĝf = fĝ. Lifts differ by powers of f.

(b), case (α). Let λ₁, …, λ_m be the eigenvalues of f, ρ := max|λ_i| < 1, and K₀ the largest k with
ρ^k ≥ min|λ_i|. For g ∈ C(f) write g = Σ_k g_k with g_k homogeneous of degree k. Since f is linear,
gf = fg gives g_k∘f = f∘g_k for each k. On homogeneous maps of degree k the operators h ↦ h∘f and
h ↦ f∘h commute, with eigenvalues λ^α (|α| = k) and λ_i; so the eigenvalues of h ↦ h∘f − f∘h are the
λ^α − λ_i (commuting operators are simultaneously triangularisable). For k > K₀, |λ^α| ≤ ρ^k <
min|λ_i|, the operator is invertible and g_k = 0. So C(f) consists of polynomial maps of degree ≤ K₀
(and so do the inverses, which lie in C(f)). Then C(f) = {(g, h): g∘h = h∘g = id, g∘f = f∘g} is a
Zariski-closed subgroup of a finite-dimensional affine space of pairs of polynomial maps, with
polynomial group law: an affine algebraic group acting algebraically on ℂ^m. Let Z be the Zariski
closure of {f^k : k ∈ ℤ} in C(f). For g ∈ C(f), {h ∈ C(f): hg = gh} is Zariski closed and contains
every f^k, so it contains Z: Z is central in C(f) (and commutative). By (J) *(cited, as in
part3_round5_V.md)* Z has finite index over Z° ≅ (ℂ^*)^r × ℂ^s, and exp: Lie Z° → Z° is onto. Choose ℓ
with f^ℓ ∈ Z° and L ∈ Lie Z° with exp L = f^ℓ; the one-parameter group exp(tL) ⊂ Z° acts on ℂ^m as the
flow of a polynomial vector field L vanishing at 0. Since exp(tL) is central, g exp(tL) g^{−1} = exp(tL)
for g ∈ C(f), i.e. g_*L = L.

(b), case (β). By Kodaira's normal form *(cited)*, after conjugation by an element κ ∈ Aut(ℂ², 0)
(which transports C(f), L and all statements), f(z) = (αz₁ + εz₂^p, βz₂) with 0 < |α| ≤ |β| < 1,
p ≥ 1 and ε(α − β^p) = 0. If ε = 0, or p = 1, f is linear: case (α). Let ε ≠ 0, p ≥ 2, so α = β^p.
Give z₁ weight p and z₂ weight 1, and let P_k be the space of weighted-homogeneous polynomials of
weight k (P₁ = ℂz₂, P_p = span{z₁, z₂^p}). f = D∘U with D = diag(β^p, β) and U(z) = (z₁ + εβ^{−p}z₂^p,
z₂); h ↦ h∘f maps P_k to itself as β^k times a unipotent operator. Let g = (g₁, g₂) ∈ C(f), expanded in
weighted-homogeneous parts (a regrouping of an absolutely convergent series). The second component
of gf = fg is g₂∘f = βg₂; on P_k this is (β^kU* − β)h_k = 0, and β^k ≠ β for k ≠ 1, so g₂ = δz₂ with
δ ∈ ℂ^* (g invertible). The first component is g₁∘f = β^p g₁ + εδ^p z₂^p; for k ≠ p the operator
β^kU* − β^p on P_k is invertible and the right side has no P_k part, so h_k = 0; on P_p, with
h = Az₁ + Bz₂^p, h∘f − β^p h = Aε z₂^p, so A = δ^p and B is free. Hence

  C(f) = {g_{δ,b}(z) = (δ^p z₁ + b z₂^p, δ z₂) : δ ∈ ℂ^*, b ∈ ℂ},

and g_{δ,b}∘g_{δ′,b′} = g_{δδ′, δ^p b′ + b δ′^p}, so C(f) is abelian. The fields Y_{s,c} :=
s(pz₁∂₁ + z₂∂₂) + c z₂^p∂₁ span an abelian Lie algebra, and the flow of Y_{s,c} is
(e^{pst}(z₁ + ctz₂^p), e^{st}z₂), with time-1 map g_{e^s, ce^{ps}}. So every element of C(f) is the
time-1 map of some Y_{s,c}. Take ℓ = 1 and L := Y_{log β, εβ^{−p}} (any branch of log β); its time-1
map is f. Every g ∈ C(f) is the time-1 map of a field commuting with L, so g commutes with the flow of L
and g_*L = L. (r6_check.py part D checks the centraliser, the flow and the brackets.)

(c) f_*L = L, so L descends to H; by (a) and (b) L_H is Aut(H)-invariant. The time-1 map of L is f^ℓ,
which is id on H; the path t ↦ exp(tL)z̃, 0 ≤ t ≤ 1, runs from z̃ to f^ℓ(z̃), so the orbit represents
f^ℓ. ∎

Note that in case (β) with f = (β^k z₁, βz₂) (diagonal resonant, k ≥ 2), C(f) =
{(az₁ + cz₂^k, dz₂)} is not abelian, and the monodromies (z₁ + cz₂^k, z₂) of the round 5 GAP lie in
it; the linear case of (b) still gives the central field L = (k log β)z₁∂₁ + (log β)z₂∂₂
(r6_check.py D4 checks its invariance under this non-abelian group).

**Theorem R6.11 (Hopf-fibre bundles).** Let π: M → B be a holomorphic fibre bundle over a compact
connected complex manifold B whose fibre is a primary Hopf manifold H = (ℂ^m∖0)/⟨f⟩ as in Lemma
R6.10 (f linear, or m = 2), n = dim M ≥ 2. Then:
(a) M carries a real holomorphic vector field Y, tangent to the fibres, with periodic flow, whose orbits
    represent the image γ_Y of f^ℓ ∈ π₁(H) in π₁(M);
(b) every LCK structure (ω, θ) on M has [θ] ≠ 0 and χ(γ_Y) ≠ 1, and M carries an LCK metric with
    potential with Lee form in [θ] (explicitly, Theorem R5.3 applied to Y and an averaged metric);
    (H_a) is not needed;
(c) if n ≥ 3 and (ω, θ) satisfies (H_a) with a < 0, then Re c_Y ≠ 0, b₁(M) = 1, M has no nonzero
    closed holomorphic 1-form, and b₁(B) = 0; in particular, if dim B = 1 then B ≅ ℙ¹. This part uses
    the cited inputs of Theorem R5.1 of part3_round5_V.md.

*Proof.* (a) In a chart π^{−1}(U_i) ≅ U_i × H put Y := (0, L_H). Under a transition
(e, h) ↦ (e, g_{ij}(e)h), (0, L_H) at (e, h) is mapped to (0, (g_{ij}(e))_*L_H) = (0, L_H) at
(e, g_{ij}(e)h), because L_H is Aut(H)-invariant (Lemma R6.10(c)); the derivative of the transition on
vertical vectors is the derivative of g_{ij}(e). So Y is a global holomorphic vector field whose flow is
exp(tL_H) on every fibre, periodic with time-1 map id_M. Its orbits are the orbits of L_H in the fibres.

(b) If θ were exact, a conformal multiple of ω would be Kähler and so would be its restriction to a
fibre H; but b₁(H) = 1 is odd, so H is not Kähler *(cited: b₁ of a compact Kähler manifold is even)*.
So [θ] ≠ 0. By Lemma R6.9, θ|_H is not exact, so χ(f) ≠ 1 for the image of the generator f of π₁(H),
and χ(γ_Y) = χ(f)^ℓ ≠ 1. Now Theorem R6.4, (iii) ⇒ (ii) (whose proof uses no (H_a)) gives the metric
with potential, with Lee form θ_S ∈ [θ].

(c) (2.1) gives Re c_Y = −a log χ(γ_Y) ≠ 0. M carries an LCK metric with potential (by (b)) and the
LCK structure (ω, θ) with (H_a), a < 0, so Theorem R5.1 of part3_round5_V.md gives b₁(M) = 1, no
nonzero closed holomorphic 1-form, and [θ] spans H¹(M, ℝ). Since the fibre is connected, π₁(M) → π₁(B)
is onto, so π*: H¹(B, ℝ) → H¹(M, ℝ) is injective. Classes in its image vanish on fibre loops, while
[θ] does not (χ(γ_Y) ≠ 1). So the image is 0 and b₁(B) = 0. A compact curve with b₁ = 0 is ℙ¹. ∎

**Corollary R6.12 (effect on round 5 and on (V)).**
1. part3_round5_V.md Prop. R5.6 with c₀ = 0 (flat bundles over elliptic curves with linear monodromy)
   is the case B = elliptic curve, f linear, of Theorem R6.11(c), and the theorem now covers
   **non-linear** (resonant) monodromy, every structure group and every base. The **GAP** of
   part3_round5_V.md §4 ("for resonant f the monodromy may be a non-linear map commuting with f") is
   closed: such a bundle over a curve of genus ≥ 1 carries no LCK structure with (H_a), a < 0 (given
   the cited inputs of Theorem R5.1), and over any base it has a potential for every LCK structure.
2. The **GAP** "whether the logarithm field always globalises" (part3_round5_V.md §5) is closed for
   locally trivial bundles with primary fibres: the central logarithm L of Lemma R6.10 is invariant
   under the whole structure group Aut(H). The exclusion of the non-isotrivial family
   ((L ⊕ O)∖0)/⟨f⟩ of round 5 §5 is now conditional only on Theorem R5.1 (the S¹-criterion it used is
   proved, part3_round5_S1.md Theorem R5.3).
3. For n = 3: by part3_round4.md Theorem R4.3, a closed holomorphic 1-form with discrete periods gives a
   fibration over a curve of genus ≥ 1 with Hopf-surface fibres; if this fibration is a holomorphic
   fibre bundle with primary fibre, (H_a), a < 0, is impossible. Still open: singular fibres,
   non-locally-trivial families, secondary Hopf fibres (**GAP**).
4. For m ≥ 3 and non-linear f the argument needs only that C(f) be a group of polynomial maps of
   bounded degree in suitable coordinates; this would follow from a global Poincaré–Dulac normal form
   for contractions with a degree bound for the centraliser, which was not proved here: **GAP**.

## 5. Twisted products with a Kähler factor (angle 3, second family)

**Prop. R6.13.** Let X be a compact connected Kähler manifold of dimension d ≥ 1, m ≥ 2,
W := (ℂ^m∖0) × X, and Γ a group of biholomorphisms of W of product form γ(z, x) = (A_γ(z), σ_γ(x))
(A_γ ∈ Aut(ℂ^m∖0), σ_γ ∈ Aut(X)) acting freely, properly discontinuously and cocompactly, such that
for some γ₀ ∈ Γ the map A_{γ₀} (extended to ℂ^m by Hartogs) is a contraction. Let M := W/Γ,
n = m + d. Then:
(a) M is not Kähler;
(b) if d ≥ 2, M carries no LCK metric;
(c) if M carries an LCK structure satisfying (H_a) for some a ∈ ℝ (reading (W)), then c₁(X) = 0 in
    H²(X, ℝ); for d = 1, X is an elliptic curve.

*Proof.* (a) Suppose ω_M is Kähler and let ω_W be its pull-back, a Γ-invariant Kähler form. Let
κ := (pr₁)_*(ω_W^{d+1}) be its fibre integral along the compact fibres {z} × X. κ is a closed real
(1,1)-form on ℂ^m∖0 (fibre integration commutes with d for compact fibres without boundary and maps
(d+1, d+1)-forms to (1,1)-forms along complex fibres). It is positive: at (z, x) let F = T_x X and
H_0 its g_W-orthogonal complement (J-invariant since F is); for v ∈ T_z(ℂ^m∖0) write the vector
(v, 0) = v_H + v_F; replacing (v, 0) by v_H does not change ω_W^{d+1}(·, J·, f₁, …, f_{2d}) for a frame
f of F, and the value is (d+1)!·ω_W(v_H, Jv_H)·Pf(ω_W|_F)(f) > 0 for v ≠ 0 (block form of the Gram
matrix; r6_check.py E1). For γ = (A, σ), σ preserves the orientation of X, so A*κ = (pr₁)_*(γ*ω_W^{d+1})
= κ. So κ descends to a Kähler form on the Hopf manifold (ℂ^m∖0)/⟨A_{γ₀}⟩, whose b₁ is 1: impossible
*(cited: b₁ even)*.

(b) Let (ω, θ) be LCK on M and ω_W, θ_W the pull-backs to W. For each z, S_z := {z} × X is a compact
complex submanifold, and ω_W|_{S_z} is LCK with Lee form θ_W|_{S_z} (d ≥ 2, so the Lee form is
determined). S_z ≅ X is of Kähler type, so θ_W|_{S_z} is exact *(cited: Vaisman's theorem — on a compact
complex manifold of Kähler type every LCK metric is globally conformally Kähler)*. Restriction
H¹(W, ℝ) → H¹(S_z, ℝ) is an isomorphism (Künneth, H¹(ℂ^m∖0) = 0 for m ≥ 2), so θ_W = −d log φ on W
with φ > 0, and γ*θ_W = θ_W gives γ*φ = χ(γ)φ. ω̂ := φω_W is a Kähler form on W with γ*ω̂ = χ(γ)ω̂.
The cycles S_z, z ∈ ℂ^m∖0, are homologous in W and ω̂^d is closed, so V := ∫_{S_z} ω̂^d > 0 does not
depend on z. γ maps S_z onto S_{A_γ z}, so V = ∫_{S_z} γ*ω̂^d = χ(γ)^d V. Hence χ ≡ 1, φ is
Γ-invariant, θ is exact on M, and φω descends to a Kähler form on M, contradicting (a).

(c) K_{ℂ^m∖0} is trivial (dz₁∧…∧dz_m), so K_W ≅ pr₂*K_X. Reading (W) of (H_a) says that K_M is a flat
line bundle E_ν (character ν: π₁(M) → ℂ^*, |ν| = χ^{−a}), so its pull-back K_W is flat, and so is
K_W|_{S_z} ≅ K_X. A flat line bundle has c₁ = 0 in real cohomology *(cited: Chern–Weil)*. For d = 1,
deg K_X = 2g − 2 = 0. ∎

Remarks. (1) For d ≥ 2 this excludes, in particular, all "Hopf manifold × Kähler" products and their
twisted quotients. (2) For d = 1 and X = E elliptic: if Γ is generated by γ₀ = (B₀, translation) and
by translations of E with A_γ = id, M is a flat affine Hopf bundle of part3_round5_V.md Prop. R5.6
(B₁ = B₂ = I, any c₀) and is excluded there for linear B₀; non-linear B₀ with c₀ ∉ ℤ + τℤ and
non-abelian Γ were not treated: **GAP**. (3) Prop. R6.13 does not use (H_a) except in (c).

## 6. Angle 2: duality, and what failed

For fixed [θ] (with conformal factor φ) define the second-order operator on functions on M

  D_θ(h) := φ^{−1} dd^c(φh) = dd^c h + h B(θ) + dh ∧ Jθ − θ ∧ d^c h

(the second expression follows from d^cφ = φJθ, dφ = −φθ and dd^cφ = φB(θ), part3_round5_main.md
Lemma R5.1(a); r6_check.py F1 checks it). M carries an LCK metric with potential with Lee class [θ] iff
the set 𝒜_θ := {h ∈ C^∞(M): h > 0, D_θ(h) > 0} is non-empty: if h ∈ 𝒜_θ, ψ := φh is a positive
automorphic potential of weight χ, and conversely a potential ψ′ of weight χ gives h = ψ′/φ (the
character of a Lee class depends only on the class). 𝒜_θ is an **open convex cone** (D_θ is linear),
in contrast with the set {θ′ : B(θ′) > 0} of Lemma R5.1, which is not convex.

**Theorem R6.14 (duality).** 𝒜_θ = ∅ iff there are a nonzero positive (n−1, n−1)-current T of order 0
and a positive measure μ on M with ∫_M D_θ(h) ∧ T + ∫_M h μ = 0 for all h ∈ C^∞(M) (D_θ*T = −μ ≤ 0).
On the cover this says that φ^{−1}p*T is a positive current of weight χ^{−1} with dd^c(φ^{−1}p*T) ≤ 0.
Every such T satisfies ∫ B(θ) ∧ T ≤ 0, hence ∫ d^cθ ∧ T ≤ −∫ (−θ∧Jθ) ∧ T ≤ 0.

*Proof.* If h ∈ 𝒜_θ and (T, μ) is as stated: D_θ(h) ≥ cω₀ for a reference metric ω₀ and some c > 0,
and ∫ω₀ ∧ T > 0 for a nonzero positive T (its trace measure), so ∫D_θ(h)∧T + ∫hμ > 0, a
contradiction. Conversely, let 𝒱 := C^∞(M) × Ω^{1,1}_ℝ(M) (a Fréchet space), E := {(h, D_θ(h))} a linear
subspace, and U := {(f, β): f > 0, β > 0}, a non-empty open convex cone. If 𝒜_θ = ∅ then E ∩ U = ∅,
and the geometric Hahn–Banach theorem *(cited)* gives a continuous linear functional ℓ ≠ 0 with
ℓ|_E = 0 and ℓ > 0 on U. Write ℓ(f, β) = ℓ₁(f) + ℓ₂(β). By continuity ℓ₁ ≥ 0 on f ≥ 0 and ℓ₂ ≥ 0 on
β ≥ 0 (approximate by (f + ε, β + εω₀)), so ℓ₁ is a positive measure μ and ℓ₂ is given by a positive
(n−1, n−1)-current T of order 0 *(cited: positive distributions are measures)*. ℓ|_E = 0 is the
displayed identity. If T = 0 then ∫hμ = 0 for all h, so ℓ = 0; hence T ≠ 0. The cover statement:
the forms d^c(φh)∧φ^{−1}T and φh·d^c(φ^{−1}T) are Γ-invariant on M̂ (weights χ·χ^{−1}), so integration
by parts on M gives ∫D_θ(h)∧T = ∫ h φ dd^c(φ^{−1}T) (as currents). For the last sentence take h = 1:
D_θ(1) = B(θ) = d^cθ − θ∧Jθ and −θ∧Jθ ≥ 0. ∎

*What (H_a) gives and what is missing.* (H_a) gives ∫ d^cθ ∧ T₀ > 0 for every **dd^c-closed** positive
T₀ = ω_G^{n−1} (counter.md Lemma B, the degree), and Theorem R6.14 shows that Yes with Lee class [θ]
follows from ∫ d^cθ ∧ T > 0 on the cone 𝒞_θ := {T ≥ 0, T ≠ 0 : D_θ*T ≤ 0}. The two cones differ by
the twisting term; (H_a) fixes d^cθ only modulo dd^c of functions (Ric(μ) = w d^cθ), and
∫ dd^c u ∧ T = ∫ u dd^cT has no sign on 𝒞_θ. No inequality connecting them was found: **GAP**. (This
is angle (2) in its exact form: a continuity path in 𝒜_θ needs a non-empty 𝒜_θ, which is the question;
along a path θ_t in [θ] the cones 𝒜_{θ_t} are related by h ↦ e^{g}h and carry no new information.)

**Angle (1), what failed.**
* *Non-vanishing of ζ from the sign of a.* By Corollary R6.2, ζ ≠ 0 iff 𝔥 ≠ 0 and c ≢ 0, so a proof
  would in particular produce a non-zero holomorphic vector field on every (H_a) manifold. The
  available identities (Lemma R4.5, Prop. R5.5, Lemma R6.1) involve only the Lee field and its
  derivatives; with ζ = 0 the spectral gap of ∂̄ on T^{1,0} gives ∫|L_XJ|² ≥ cλ₁∫|X|², an inequality
  that Prop. R5.5 turns into 2∫δ² − 4∫Ric(ω)(X, JX) ≥ cλ₁∫|θ|², which is consistent. No contradiction
  was found.
* *Relative compactness.* When ζ ≠ 0 its flow may be a closed line (Lemma R6.3); Example R6.8 shows
  that this happens for holomorphic Lee fields with Re c_X < 0 on manifolds that do have a potential,
  where the circle of Theorem R6.4(iii) is a different element of 𝔥. So averaging along ζ cannot work
  in general; what is needed is the circle of Theorem R6.4, which by Corollary R6.5 is equivalent to
  the question.

## 7. What remains for part 3

* **The general case: GAP.** By Theorem R6.4 / Corollary R6.5 (n ≥ 3, cited (OV-E) for one direction)
  it is equivalent to: every compact LCK manifold with [θ] ≠ 0 and (H_a), a < 0, has a holomorphic
  circle action whose orbits have weight χ ≠ 1 (equivalently Re c ≢ 0 on Lie K). A counterexample is
  exactly such a manifold without that action, for instance one with H⁰(TM) = 0. Equivalently, by
  Theorem R6.14 (for the class [θ]): no positive current T ≠ 0 with D_θ*T ≤ 0.
* A counterexample must in addition (rounds 4–6): have u_G non-constant with
  ∫dd^c u_G(X_G, JX_G)ω_Gⁿ < 0; not be Γ\G with invariant structure; not be an OT–Hopf quotient; not be
  a holomorphic fibre bundle with primary Hopf fibre (Theorem R6.11); not be a twisted product with a
  Kähler factor of dimension ≥ 2 (Prop. R6.13); have every compact subgroup of Aut₀(M) acting with
  weight-1 orbits (Corollary R6.5); and if its Lee field is holomorphic in some gauge, the backward Lee
  flow must fail to dominate ω̃ (Prop. R6.7).
* Holomorphic Lee field (round 4 §0 item 6): settled under the domination criterion of Prop. R6.7;
  in general **GAP**.
* (V): settled on the new class of Theorem R6.11(c); otherwise unchanged.
* Secondary Hopf fibres, singular fibres, non-locally-trivial Hopf families, non-linear f with m ≥ 3
  (Corollary R6.12(3)–(4)), d = 1 twisted products (Prop. R6.13 Remark 2): **GAP**.

## 8. Evidence and replay

Python: `python3 -I`, run from
`state/jobs/bucharest-unsolved/solve/OV47-63`, one core, a few seconds, memory well below 1 GB.

```
OMP_NUM_THREADS=1 python3 -I r6_check.py > r6_check.log   # ends with "ALL PASS"
```

* Part A (numerical quadrature on a fundamental shell of the Hopf manifold, Gauss–Legendre in the
  polar angles, trapezoid in phases and in log r): Lemma R6.1 for n = 2 (four fields, including the Lee
  field of Example R6.8) and n = 3 (two random fields), with non-homogeneous automorphic φ′ depending
  on log|z|; both Re c_V and Re c_{JV} = −Im c_V; errors 9e-16 and 5e-12. A3: wrong weight gives
  error 0.36 (negative control).
* Part B: dd^c|z|² = 4Σdx∧dy; Lemma R6.6 on a non-flat Kähler form with a non-symmetric φ (20 points).
* Part C (exact, sympy): Example R6.8 for n = 2, c = (1, 3): X̃ holomorphic, Prop. R6.7(b) identity,
  positivity, automorphy of ψ_T, non-homothety of the Lee flow.
* Part D (exact): centraliser of the resonant contraction (p = 2, 3; ansatz up to degree p + 3), flow
  formula, abelian Lie algebra; diagonal resonant case (non-abelian centraliser, invariance of the
  central logarithm); degree bound of Lemma R6.10 on an example.
* Part E: fibre-integrand positivity and its block formula (Pfaffians; (m, d) = (2,1), (2,2), (3,2)).
* Part F: the formula for D_θ(h) and D_θ(1) = B(θ) (20 random points).
* The proofs are analytic; the script checks constants, signs and algebra and is not part of the
  proofs. Lemma R6.3, Theorem R6.4, Lemma R6.9, Theorem R6.11, Prop. R6.13(b)–(c) and Theorem R6.14
  have no script beyond these ingredients.

## 9. Handoff

* **Goal:** part 3 of OV Question 47.63 (n ≥ 3, (H_a), a < 0: is there an LCK metric with potential?),
  through the three angles proposed for round 6.
* **Assumptions:** reading (W) of (H_a), [θ] ≠ 0, conventions of part3_round4.md; cited inputs as
  marked (Bochner–Montgomery; Cartan–Iwasawa–Malcev; (OV-E), (J) and Theorem R5.1 of
  part3_round5_V.md; Kodaira's normal form of primary Hopf surfaces; Hartogs; Fischer–Grauert;
  Vaisman's theorem; Chern–Weil; Hahn–Banach; positive distributions are measures).
* **Result:** general case **not settled**. New: Lemma R6.1 (Re c_V = a⟨θ′(V)⟩_ν for every holomorphic
  V); Corollary R6.2 (c is represented by the holomorphic part ζ of the Lee field); Theorem R6.4 and
  Corollary R6.5 (Yes ⟺ a holomorphic circle action with orbits of weight ≠ 1; an (H_a) manifold without
  such an action, e.g. without holomorphic vector fields, is a counterexample); Prop. R6.7 (Lee-flow
  criterion, explicit potential); Theorem R6.11 (every LCK structure on a holomorphic bundle with
  primary Hopf fibre — linear f, or Hopf surfaces including resonant non-linear ones — has a potential
  with the same Lee class; under (H_a), a < 0, b₁(M) = 1 and b₁(B) = 0), closing two round 5 GAPs;
  Prop. R6.13 (twisted Kähler-fibre products: never Kähler; not LCK for d ≥ 2; elliptic fibre for d = 1
  under (H_a)); Theorem R6.14 (convex dual reformulation of angle 2).
* **Failed attempts:** proving ζ ≠ 0 from a < 0 (equivalent to producing holomorphic fields; identities
  give only consistent inequalities); averaging along ζ (its flow can be a closed line); continuity in
  θ′ (no start; dual obstruction not excluded by (H_a)); both counterexample families (excluded).
* **Evidence path:** this file; r6_check.py; r6_check.log.
* **Replay command:** §8.
* **Next test:** (1) look for compact LCK manifolds with (H_a), a < 0, n ≥ 3, and H⁰(TM) = 0 (a
  counterexample by Corollary R6.5), e.g. among non-locally-trivial Hopf families and Kato-type
  manifolds of dimension ≥ 3 — first decide whether (H_a) forces a non-zero holomorphic vector field;
  (2) prove all-direction expansion in Prop. R6.7 from (H_a) for holomorphic Lee fields; (3) compare
  the cones 𝒞_θ and {dd^c-closed T} of Theorem R6.14 under (H_a); (4) second check this file.


## Corrections after a second check

* **W1 (Corollary R6.2(d)):** the statement concerns lifted one-parameter flows of holomorphic
  vector fields; a single element of Aut₀(M) has no canonical lift to the cover. The "holomorphic
  part" is the J-invariant orthogonal projection onto the finite-dimensional space of holomorphic
  vector fields (equivalently the ker ∂̄ component for the inner product built from g′ and ν).
* **W2 (Corollary R6.5):** its "if" direction and item (a) (H⁰(TM) = 0 ⇒ counterexample) rest on
  the cited inputs (OV-E), (J) and Theorem R5.1, as Theorem R6.4's "Yes ⇒ circle" direction does.
* **W3 (Theorem R6.11):** in §0 item 5 and in the handoff, read "primary Hopf surfaces" where
  surfaces are meant; the theorem itself covers bundles with primary Hopf fibre, f linear or m = 2.
