# OV Question 47.63, part 3: round 5 (main line, GAP 2)

Status: **not peer reviewed**.md: all claims upheld; one wording fix applied). Proof gaps are marked **GAP**; results
taken from the literature are marked *(cited)*. No literature search was made for this round; all
proofs below are from first principles, with standard textbook facts labelled *(cited)*. This file
continues part3_round4.md (and part3_round3.md, part3_round2.md, part3_higher.md, proof.md,
counter.md) and uses their notation. Earlier files are not changed.

**Conventions (those of part3_round4.md, restated because the constants below depend on them).**
LCK: dω = θ∧ω, θ closed, [θ] ≠ 0. ω(Y, Z) = g(JY, Z). On 1-forms (Jα)(Y) := α(JY) and
d^cθ := d(Jθ); on functions d^c f := −J df, so dd^c = 2i∂∂̄ and d^cθ = dd^c log φ for
θ = −d log φ (checked: r5_main_check.py A1′). Kähler cover p: M̂ → M (universal cover), ω̃ = φ p*ω,
γ*φ = χ(γ)φ, θ = −d log φ, g̃ = φ g. Ric(μ) := −½ dd^c log(μ/|dz|²) (= −i∂∂̄ log of the density),
Ric(ω) := Ric(ωⁿ), the Chern–Ricci form; the standard Hopf manifold has a = −n/2.
(H_a): a nowhere-zero holomorphic n-form Ω̃ on M̂ with |γ*Ω̃/Ω̃| = χ(γ)^{−a}; w := −a. The function u
of proof.md Lemma 1 / part3_higher.md Lemma 1.1 is defined by i^{n²}Ω̃∧Ω̄̃ / p*ωⁿ = e^{u} φ^{2w}; then
Ric(ω) = w d^cθ + ½ dd^c u, and under ω ↦ e^{h}ω, u ↦ u − (n − 2w)h + const. The **Ricci gauge** is a
metric of the class with u constant. X := θ^♯ (Lee field), δ := div_{ωⁿ} X (ω Gauduchon iff δ = 0),
Π := L_X ω, B(θ) := d(Jθ) − θ∧Jθ. For real (1,1)-forms tr α := Σ_k α(e_k, Je_k) over a unitary
basis and |α|² is normalised by |ω|² = n; for endomorphisms |A|² := tr(A A^T), the transpose taken
with respect to g (this norm is the same for every metric conformal to g). ω_⊥ := ω − ω_∥ with
ω_∥ := |θ|^{−2} (−θ∧Jθ) where θ ≠ 0, so that |θ|²ω + θ∧Jθ = |θ|²ω_⊥.

## 0. Summary

**Statement.** (M, ω, θ) compact LCK, dim_ℂ M = n ≥ 3, [θ] ≠ 0, (H_a) with a < 0. Does M carry an
LCK metric with potential? "Yes on a class 𝒞" means: every (M, ω, θ) in 𝒞 with (H_a), a < 0,
carries some LCK metric with potential. All results below hold for n ≥ 2.

**Result of this round: the general case (GAP 2) is not settled.** New, with complete proofs:

1. **Lemma R5.1 (the reformulation (R), signs fixed).** M carries an LCK metric with potential iff
   some closed 1-form θ′ on M has B(θ′) = d(Jθ′) − θ′∧Jθ′ > 0; then B(θ′) is such a metric, with Lee
   form θ′, and [θ′] ≠ 0 automatically. Under (H_a), for θ′ = θ + dg one has
   Ric(μ e^{+2wg}) = w d^cθ′ (the factor is e^{+2wg}, not e^{−2wg}; Lemma R5.2). On the cover,
   Ric(ω̃) = dd^c F with F = (w − n/2) log φ + u/2 (Lemma R5.3).
2. **Prop. R5.4.** B(θ) = |θ|²ω − L_Xω. So M has an LCK metric with potential with Lee class [θ] iff
   some metric ω′ of the conformal class satisfies L_{X′}ω′ < |θ′|²ω′ (as Hermitian forms).
3. **Prop. R5.5 (weighted Bochner identity; any compact LCK manifold, no (H_a)).**
   ∫_M |L_X J|² ωⁿ = 2 ∫_M δ² ωⁿ − 4 ∫_M Ric(ω)(X, JX) ωⁿ.
   **Corollary R5.5′.** For a Gauduchon LCK metric, ∫ Ric(ω)(X, JX) ωⁿ ≤ 0, with equality iff ω is
   Vaisman. In particular a Gauduchon LCK metric with Ric(ω) ≥ 0, or with Ric(ω)(X, JX) ≥ 0
   pointwise, is Vaisman.
4. **Theorem R5.7 (new class).** Let (M, ω, θ) be compact LCK, n ≥ 2, [θ] ≠ 0, with (H_a), a ≤ 0. If
   the Gauduchon metric ω_G of the conformal class is in the Ricci gauge, i.e.
   Ric(ω_G) = −a d^cθ_G, then ω_G is **Vaisman** (so the answer is Yes, with Lee class [θ]), and
   Ric(ω_G) = w|θ_G|² (ω_G)_⊥ with |θ_G| constant. More generally, for (H_a) with a ≤ 0:
   ω_G is Vaisman iff ∫ dd^c u_G (X_G, JX_G) ω_Gⁿ ≥ 0.
5. **Corollary R5.8 (Ricci-flat cover).** A compact LCK manifold (n ≥ 2, [θ] ≠ 0) whose Kähler cover
   metric ω̃ is Ricci-flat satisfies (H_{−n/2}), and the Gauduchon metric of its conformal class is
   Vaisman. This closes the GAP of part3_higher.md §1 ("Ricci-flatness alone does not give the cone
   structure"). Consequence: the non-diagonal Hopf manifolds H_A carry no LCK metric with
   Ricci-flat Kähler cover.
6. **Corollary R5.9 (invariant structures).** An invariant LCK structure on Γ\G with (H_a), a ≤ 0, is
   Vaisman. This re-proves Theorem R2.5 (a < 0) by a non-algebraic route and adds a = 0.
7. **Prop. R5.10 (counterexample route: a natural family fails).** Compact quotients of
   ℍ^s × ℂ^t × (ℂ^m∖0), m ≥ 2, s, t ≥ 1, by groups of OT type extended by Hopf contractions on the
   last factor (definition in §5) carry **no** LCK metric at all. So twisted Hopf bundles over
   Oeljeklaus–Toma manifolds and Inoue surfaces, the most natural candidates combining
   "transversally Fano" Hopf fibres with a non-potential base, are excluded.

**What failed.** Routes (a) continuity / Ricci-type flow, (b) Morse–Novikov class, (c) transverse
positivity, as stated by the coordinating researcher, give no proof (§4, with the precise reason
each fails). Rigidity identities such as Prop. R5.5 can only give Vaisman conclusions, and the
non-diagonal Hopf manifolds H_A (potential, not Vaisman) show that no such identity alone can settle
part 3 (§4.4). Applied to a holomorphic Lee field in the Ricci gauge (round 4 §3.2), Prop. R5.5
reduces to an identity that holds in every case and decides nothing (§4.5).

**Still GAP.** Part 3 in general; precisely, the case of (H_a), a < 0, with
∫ dd^c u_G(X_G, JX_G) ω_Gⁿ < 0 for the Gauduchon metric (Theorem R5.7 covers the complement, with the
stronger conclusion "Vaisman"). (V), GAP 1′, (T′) of round 4 are unchanged.

## 1. The reformulation (R)

**Lemma R5.1.** Let M be a compact complex manifold, n ≥ 2.
(a) For any closed real 1-form θ′ on M, B(θ′) := d(Jθ′) − θ′∧Jθ′ is a real (1,1)-form with
    dB(θ′) = θ′∧B(θ′). On the universal cover, with θ′ = −d log ψ (ψ > 0, unique up to a constant
    factor, ψ∘γ = χ′(γ)ψ), p*B(θ′) = dd^cψ/ψ.
(b) M carries an LCK metric with potential iff some closed θ′ has B(θ′) > 0. In that case B(θ′) is an
    LCK metric with Lee form θ′ whose Kähler cover form dd^cψ has the positive automorphic potential
    ψ, and [θ′] ≠ 0.

*Proof.* (a) Locally θ′ = −d log ψ, so Jθ′ = −J d log ψ = d^c log ψ, d(Jθ′) = dd^c log ψ, which is
(1,1); θ′∧Jθ′ is J-invariant. dd^cψ/ψ = dd^c log ψ + d log ψ∧d^c log ψ = d(Jθ′) + (−θ′)∧(Jθ′), the
claimed identity (checked exactly: r5_main_check.py A1). dB = −dθ′∧Jθ′ + θ′∧d(Jθ′) = θ′∧B since
θ′∧θ′∧Jθ′ = 0. (b) If B(θ′) > 0, then dd^cψ = ψ p*B(θ′) > 0 is a Kähler form on M̂ with
γ*dd^cψ = χ′(γ)dd^cψ, and p*B(θ′) = dd^cψ/ψ, so B(θ′) is LCK with Lee form θ′ (by (a)) and potential
ψ. Conversely, if ω is LCK with potential, ω̃ = dd^cψ with ψ > 0 of the weight of ω̃, then
ω′ := ω̃/ψ descends, and ω′ = B(θ′) with θ′ = −d log ψ, again by (a). Finally, if θ′ = df were exact
on M, ψ e^{f} would be a constant c, so ψ would descend to M with dd^cψ > 0, impossible at a maximum of
ψ. ∎

The Lee class of the potential metric is [θ′], which need not be [θ]; (H_a) gives information only
about [θ] (and its positive multiples, with w rescaled), because K ≅ L_θ^{−w} ⊗ U implies
K ≅ L_{θ′}^{−w} ⊗ L_β^{w} ⊗ U for [θ′] = [θ] + [β], and L_β^{w} is unitary only if [β] = 0.

**Lemma R5.2 (gauge change in (H_a)).** If Ric(μ) = w d^cθ and θ′ = θ + dg, then
Ric(μ e^{2wg}) = w d^cθ′. Hence M has an LCK metric with potential **with Lee class [θ]** iff some
g ∈ C^∞(M) satisfies w^{−1} Ric(μ e^{2wg}) − θ′∧Jθ′ > 0 (for w ≠ 0).

*Proof.* Ric(μe^{f}) = Ric(μ) − ½dd^c f and d^cθ′ = d^cθ + d(J dg) = d^cθ − dd^c g (as d^c g = −J dg).
With f = 2wg both sides change by −w dd^c g (checked exactly, A2; the factor e^{−2wg} fails, A2′).
The second sentence is Lemma R5.1(b) with B(θ′) = d^cθ′ − θ′∧Jθ′. ∎

This is Prop. 1.2(c) of part3_higher.md in other notation (there θ_μ = −d log F_μ).

**Lemma R5.3 (Ricci form of the cover).** Under (H_a),
Ric(ω̃) = ½ dd^c log |Ω̃|²_{ω̃} = (w − n/2) dd^c log φ + ½ dd^c u, with |Ω̃|²_{ω̃} := i^{n²}Ω̃∧Ω̄̃/ω̃ⁿ.
So Ric(ω̃) = dd^c F with F = (w − n/2) log φ + u/2, u a function on M. If w ≠ n/2,
F = (w − n/2) log ψ₀ with ψ₀ := |Ω̃|_{ω̃}^{2/(2w−n)} = e^{u/(2w−n)} φ, a positive function of weight χ
determined by the conformal class; ψ₀ is the conformal factor of the Ricci gauge.

*Proof.* Ω̃ = f dz₁∧…∧dz_n locally with f holomorphic, so log(i^{n²}Ω̃∧Ω̄̃/|dz|²) = log|f|² is
pluriharmonic and Ric(ω̃) = −½dd^c log(ω̃ⁿ/|dz|²) = ½dd^c log|Ω̃|²_{ω̃} (checked, A3). By the definition
of u, |Ω̃|²_{ω̃} = e^{u}φ^{2w}/φⁿ. ∎

**Prop. R5.4.** For every LCK metric, B(θ) = |θ|²ω − L_Xω and, where θ ≠ 0,
d^cθ = |θ|²ω_⊥ − L_Xω. Hence:
(a) M has an LCK metric with potential with Lee class [θ] iff some metric ω′ in the conformal class of
    ω has L_{X′}ω′ < |θ′|²_{ω′} ω′, where θ′, X′ are its Lee form and Lee field;
(b) if L_Xω = 0, then |θ| is a non-zero constant and ω = |θ|^{−2}B(θ) is LCK with potential;
(c) in the Ricci gauge (u constant), B(θ) = w^{−1}Ric(ω) + |θ|²ω_∥ (w ≠ 0).

*Proof.* The first identity is Lemma R4.5(i). The second follows with θ∧Jθ = −|θ|²ω_∥. (a) The
metrics conformal to ω are e^{g}ω with Lee forms θ + dg; apply Lemma R5.1(b) to θ′ = θ + dg. (b) With
Π = 0, B = |θ|²ω and dB = θ∧B give d(|θ|²)∧ω = 0, hence d|θ|² = 0 (wedge with ω is injective on
1-forms for n ≥ 2). |θ| is a constant c, and c ≠ 0 since [θ] ≠ 0; so B = c²ω > 0. (c) d^cθ = w^{−1}Ric(ω)
in the Ricci gauge, and B = d^cθ − θ∧Jθ = d^cθ + |θ|²ω_∥. ∎

## 2. A weighted Bochner identity for the Lee field

**Prop. R5.5.** Let (M, ω, θ) be a compact LCK manifold, n ≥ 2. Then

  ∫_M |L_X J|² ωⁿ = 2 ∫_M δ² ωⁿ − 4 ∫_M Ric(ω)(X, JX) ωⁿ.

*Proof.* Work on M̂ with the Kähler metric g̃ and local holomorphic coordinates; g̃_{jk̄} :=
g̃_ℂ(∂_j, ∂_k̄), so ω̃ = i g̃_{jk̄} dz^j∧dz̄^k. ∇ is the Levi-Civita (= Chern) connection of g̃;
indices after ";" are covariant derivatives and are raised with g̃. For a real function ψ put
ψ^{j} := g̃^{jk̄}ψ_{k̄}, ψ^{l̄} := g̃^{ml̄}ψ_m, Δψ := g̃^{jk̄}ψ_{jk̄}, and let R_{ml̄} = −∂_m∂_l̄ log det(g̃_{jk̄})
be the Ricci tensor.

*Step 1 (Kähler identity, pointwise).* Let F be a real function, μ_F := e^{−F}ω̃ⁿ, and
Δ_Fψ := Δψ − g̃^{jk̄}F_jψ_{k̄}. For the (0,1)-form T_{k̄} := ψ_{k̄l̄}ψ^{l̄},

  e^{F} g̃^{jk̄} ∇_j(e^{−F} T_{k̄}) = |ψ_{;k̄l̄}|² + (Δ_Fψ)_{;l̄} ψ^{l̄} + (R_{ml̄} + F_{ml̄}) ψ^m ψ^{l̄}.   (2.1)

Indeed g̃^{jk̄}T_{k̄;j} = g̃^{jk̄}ψ_{k̄l̄;j}ψ^{l̄} + g̃^{jk̄}ψ_{k̄l̄}ψ^{l̄}_{;j}. The second term is |ψ_{;k̄l̄}|²
(ψ^{l̄}_{;j} = g̃^{ml̄}ψ_{mj}, and ψ_{mj} is the conjugate of ψ_{m̄j̄} for real ψ). For the first, the
Kähler commutation rule gives g̃^{jk̄}ψ_{k̄l̄;j} = (Δψ)_{;l̄} + R_{ml̄}ψ^m *(cited: the standard
computation behind the Lichnerowicz eigenvalue estimate on Kähler manifolds; its sign is the one for
which Ric > 0 gives a positive lower bound, and it is checked numerically below)*. The weight
contributes −F^{k̄}T_{k̄}, F^{k̄} := g̃^{jk̄}F_j, and
F^{k̄}ψ_{k̄l̄} = (g̃^{jk̄}F_jψ_{k̄})_{;l̄} − F_{jl̄}ψ^j. Collecting terms gives (2.1).

*Step 2 (the choice ψ = φ, F = n log φ).* Then μ_F = φ^{−n}ω̃ⁿ = p*ωⁿ is Γ-invariant. φ_{;k̄l̄} has
weight χ (the Levi-Civita connection is unchanged by constant rescaling of g̃), φ^{l̄} and φ^j have
weight 1, so T^j := g̃^{jk̄}T_{k̄} is a Γ-invariant (1,0) vector field, Δ_Fφ = Δφ − n g̃^{jk̄}φ_jφ_{k̄}/φ
is a real Γ-invariant function, and the vector field φ^{l̄}∂_l̄ is Γ-invariant. The left side of (2.1)
is div_{μ_F}(T^j∂_j), whose integral over M vanishes (apply the divergence theorem to its real and
imaginary parts). Also ∫ h_{;l̄}φ^{l̄} μ_F = −∫ h · div_{μ_F}(φ^{l̄}∂_l̄) μ_F = −∫ h Δ_Fφ μ_F for real
invariant h, since div_{μ_F}(φ^{l̄}∂_l̄) = Δφ − g̃^{ml̄}φ_mF_l̄ = Δ_Fφ here (this quantity is real
because F_j = nφ_j/φ). Hence

  ∫_M |φ_{;k̄l̄}|² ωⁿ = ∫_M (Δ_Fφ)² ωⁿ − ∫_M (R_{ml̄} + F_{ml̄}) φ^m φ^{l̄} ωⁿ.          (2.2)

*Step 3 (dictionary).* (i) g(X, ·) = θ = −dφ/φ and g̃ = φg give g̃(X, ·) = −dφ: X = −∇̃φ, and the
(1,0)-part of the real gradient ∇̃φ is ξ := φ^j∂_j (∇̃φ = ξ + ξ̄; with g̃_{jk̄} = ½δ_{jk} this is
φ_x∂_x + φ_y∂_y = 2φ_{z̄}∂_z + 2φ_z∂_{z̄}). (ii) Since ∇ is torsion free and ∇J = 0,
(L_XJ)Y = [X, JY] − J[X, Y] = J∇_Y X − ∇_{JY}X, i.e. L_XJ = [J, ∇X] = −[J, S] with S = ∇∇̃φ the
g̃-symmetric Hessian endomorphism. With S⁻ := ½(S + JSJ), the part anticommuting with J,
[J, S] = 2JS⁻, so |L_XJ|² = 4|S⁻|². In a frame with g̃_{jk̄} = ½δ_{jk} at the point, S⁻ is the real
symmetric form 2Re(φ_{;jk}Y^jZ^k); evaluating on ∂_{x_j}, ∂_{y_j} (Y^j = 1 resp. i) gives
|S⁻|² = 8Σ|φ_{;jk}|², while |φ_{;k̄l̄}|²_{g̃} = 4Σ|φ_{;jk}|². So |L_XJ|² = 8|φ_{;k̄l̄}|² (the endomorphism
norm is the same for g and g̃). (iii) For a real vector field Y = ζ + ζ̄, div Y = 2 Re div ζ; so
div_{ωⁿ}(∇̃φ) = 2 Re div_{μ_F}(ξ) = 2Δ_Fφ, and X = −∇̃φ gives Δ_Fφ = −δ/2. (iv) The Chern–Ricci form of ω
is Ric(ω) = Ric(φ^{−n}ω̃ⁿ) = i(R_{ml̄} + F_{ml̄})dz^m∧dz̄^l (since Ric(μ) = −i∂∂̄ log μ and
F = n log φ). For a real (1,1)-form α = iα_{ml̄}dz^m∧dz̄^l and Y = ζ + ζ̄,
α(Y, JY) = α(ζ + ζ̄, iζ − iζ̄) = 2α_{ml̄}ζ^mζ̄^l. With Y = −X: (R_{ml̄} + F_{ml̄})φ^mφ^{l̄} = ½ Ric(ω)(X, JX).
Substituting (ii)–(iv) in (2.2): (1/8)∫|L_XJ|² = (1/4)∫δ² − (1/2)∫Ric(ω)(X, JX), which is the claim. ∎

*Checks.* r5_main_check.py part B evaluates both sides on six LCK metrics on Hopf manifolds
(n = 2, 3; flat and non-flat Kähler covers). Four of them have a conformal factor depending on two
variables, so ω is neither Gauduchon nor Vaisman and L_XJ ≠ 0; two are Vaisman (sanity cases).
Agreement to 10 digits. Part E checks the homogeneous
form |L_UJ|² = −4 ρ(U, JU) (δ = 0 and every divergence of an invariant field vanishes on a unimodular
algebra) on 16 random invariant LCK structures on unimodular Lie algebras of real dimension 4 and 6,
8 of them with L_UJ ≠ 0, using the Chern–Ricci form of liealg.py (calibrated on the Hopf surface):
maximal error 3e-12. In the homogeneous case the identity is Lemma R2.4 of part3_round2.md
(aλ³D₁₁ = |Q_{JU}|²) in other notation; Prop. R5.5 is its non-homogeneous form.

**Corollary R5.5′.** Let (M, ω, θ) be compact LCK, n ≥ 2, with ω Gauduchon. Then
∫ Ric(ω)(X, JX) ωⁿ = −¼ ∫ |L_XJ|² ωⁿ ≤ 0, and equality holds iff X is holomorphic iff ω is Vaisman. In
particular, if Ric(ω)(X, JX) ≥ 0 at every point (e.g. Ric(ω) ≥ 0), then ω is Vaisman.

*Proof.* δ = 0 in Prop. R5.5. If equality holds, L_XJ = 0, and Theorem R4.6 (Gauduchon + holomorphic
Lee field ⇒ ∇θ = 0) gives Vaisman. Conversely the Lee field of a Vaisman metric is holomorphic
*(cited: standard; also part3_round3.md Theorem R3.9 proof)*. ∎

## 3. Consequences under (H_a)

**Prop. R5.6 (combined identity).** Let (M, ω, θ) be compact LCK, n ≥ 2, with (H_a) for some a ∈ ℝ
(w = −a), and u as in the conventions. Then

  ∫|L_XJ|² + (4w/n)∫|Π|² = (2 + 4w/n)∫δ² − 4w(1 − 2/n)∫|θ|²δ + 2∫(Xu)δ − 2∫du(J[X, JX]),

all integrals against ωⁿ. If ω is Gauduchon:

  ∫|L_XJ|² ωⁿ + (4w/n)∫|Π|² ωⁿ = −2 ∫ dd^c u (X, JX) ωⁿ = −2 ∫ du(J[X, JX]) ωⁿ.          (3.1)

*Proof.* Insert Ric(ω) = w d^cθ + ½dd^c u in Prop. R5.5. (i) d^cθ(X, JX) = −Π(X, JX) by Prop. R5.4,
because (|θ|²ω + θ∧Jθ)(X, JX) = |θ|⁴ + θ(X)θ(J²X) = 0. (ii) Π(X, JX) = X(|X|²) − g(JX, [X, JX])
(proof of Lemma R4.5), and ∫X(|X|²) = −∫|X|²δ. (iii) Lemma R4.5(ii):
n∫g(JX, [X, JX]) = ∫|Π|² − ∫δ² − 2∫δ|θ|². So
∫d^cθ(X, JX) = (1/n)∫|Π|² − (1/n)∫δ² + (1 − 2/n)∫|θ|²δ. (iv) For the 1-form β = d^c u = −J du,
β(JX) = Xu and β(X) = −(JX)u, so dd^c u(X, JX) = X(Xu) + JX(JXu) + du(J[X, JX]). ∫X(Xu) = −∫(Xu)δ,
and ∫JX(JXu) = 0 because div JX = 0: L_{JX}ω = d(ι_{JX}ω) + ι_{JX}(θ∧ω) = −dθ + θ(JX)ω + θ∧θ = 0
(ι_{JX}ω = −θ, θ(JX) = 0). Collecting: the displayed identity. With δ = 0 the u-terms reduce to
−2∫du(J[X, JX]) = −2∫dd^c u(X, JX) by (iv). ∎

*Checks.* r5_main_check.py part C evaluates both sides on five of the Hopf examples (w = n/2,
u = −log det_ℂ(∂∂̄ψ)); on the two non-Vaisman metrics with non-flat cover the u-terms are non-zero
(0.05 to 0.25), and the two sides agree to 10 digits.

**Theorem R5.7.** Let (M, ω, θ) be compact LCK, n ≥ 2, [θ] ≠ 0, with (H_a) for some a ≤ 0. Let ω_G
be a Gauduchon metric in the conformal class of ω *(exists, unique up to a constant: Gauduchon's
theorem, cited)*, with Lee form θ_G ∈ [θ], Lee field X_G and function u_G.
(a) If Ric(ω_G) = −a d^cθ_G (equivalently u_G is constant, i.e. the Gauduchon metric is in the Ricci
    gauge), then ω_G is Vaisman, |θ_G| is constant, L_{X_G}ω_G = 0, and
    Ric(ω_G) = w|θ_G|²(ω_G)_⊥ (transversally Einstein with constant w|θ_G|² ≥ 0). In particular M
    carries an LCK metric with potential with Lee class [θ].
(b) ω_G is Vaisman iff ∫ dd^c u_G(X_G, JX_G) ω_Gⁿ ≥ 0, and then the integral is 0.
(c) Conversely, a Vaisman metric ω_V with Ric(ω_V) = −a d^cθ_V is the Gauduchon metric of its class
    and has u constant. So the class of (a) is exactly the class of (H_a) manifolds, a ≤ 0, with a
    Vaisman metric in the Ricci gauge.

*Proof.* (a) and (b): by (3.1), ∫|L_XJ|² + (4w/n)∫|Π|² = −2∫dd^c u_G(X_G, JX_G) with w ≥ 0. If the
right side is ≤ 0 (in particular if u_G is constant), then L_{X_G}J = 0, and Theorem R4.6 gives
∇θ_G = 0: ω_G is Vaisman. A Vaisman metric has parallel, hence Killing and holomorphic, Lee field, so
L_{X_G}ω_G = 0 and |θ_G| is constant; then (3.1) forces the integral to be 0. Under the hypothesis
of (a), Prop. R5.4 with Π = 0 gives Ric(ω_G) = w d^cθ_G = w|θ_G|²(ω_G)_⊥. (c) A Vaisman metric is
Gauduchon (δ = −d^*θ = 0 for parallel θ). Ric(ω_V) = −a d^cθ_V = w d^cθ_V means ½dd^c u = 0, so u is
pluriharmonic on compact M, hence constant. ∎

Remarks. (1) The case a < 0 needs both terms of (3.1); a = 0 uses only the first term. For a > 0
(w < 0) the two terms of (3.1) have opposite signs and nothing follows. This is consistent with
proof.md Prop. 2′, which gives non-Vaisman metrics in the Ricci gauge for a > 0; they are e^{h}ω_g
with ω_g Vaisman (hence Gauduchon) and h non-constant, so they are not Gauduchon. (2) The hypothesis of (a) concerns the conformal class
only, and is decidable: compute the Gauduchon metric and check whether Ric(ω_G) − w d^cθ_G = 0.
(3) For w ≠ n/2 the hypothesis says that the canonical automorphic function ψ₀ = |Ω̃|_{ω̃}^{2/(2w−n)} of
Lemma R5.3 is a constant multiple of the Gauduchon conformal factor φ_G.

**Corollary R5.8 (Ricci-flat Kähler cover).** Let (M, ω, θ) be compact LCK, n ≥ 2, [θ] ≠ 0, such
that the Kähler metric ω̃ = φp*ω on the universal cover is Ricci-flat. Then (H_{−n/2}) holds, every
metric of the conformal class is in the Ricci gauge, and the Gauduchon metric ω_G is Vaisman with
Ric(ω_G) = (n/2)|θ_G|²(ω_G)_⊥. Since ω_G and ω have the same Kähler cover form ω̃ (up to a constant),
(M̂, ω̃) is a Ricci-flat Kähler cone *(cone structure of Vaisman covers: cited; it also follows from
Lemma R3.9a(b) applied to the closure of the flows of X_G and JX_G, which are Killing and generate a
compact torus, with V = X_G and θ_G(X_G) = |θ_G|² ≠ 0)*.

*Proof.* Ric(ω̃) = 0 means that the Hermitian metric induced by ω̃ on K_{M̂} is flat. M̂ is simply
connected, so K_{M̂} has a global parallel section Ω̃ with i^{n²}Ω̃∧Ω̄̃ = ω̃ⁿ; it is holomorphic because
the Chern connection is the Levi-Civita connection here. γ*Ω̃ is parallel too, and
i^{n²}γ*Ω̃∧γ*Ω̄̃ = γ*ω̃ⁿ = χ(γ)ⁿω̃ⁿ, so |γ*Ω̃/Ω̃| = χ(γ)^{n/2}: (H_a) with a = −n/2. Then e^{u} =
i^{n²}Ω̃∧Ω̄̃/(p*ωⁿφⁿ) = 1, so u is constant in every gauge (w = n/2). Theorem R5.7(a) applies. ∎

This closes the GAP of part3_higher.md §1 (second bullet of "Sufficient conditions"): for a compact
quotient, Ricci-flatness of the cover does give the cone structure. Consequence: a non-diagonal Hopf
manifold H_A (not of Vaisman type, proof.md Theorem 4, cited from OV) carries no LCK metric whose
Kähler cover is Ricci-flat, although its natural cover ℂⁿ∖0 carries the flat metric (A does not act
on it by homotheties). A statement of the type of Corollary R5.8 may exist in the literature on
Einstein–Weyl structures; no search was made.

**Corollary R5.9 (invariant structures).** Let M = Γ\G with G a Lie group, Γ a cocompact lattice,
and J, ω, θ induced by left-invariant tensors, and assume (H_a) with a ≤ 0. Then ω is Vaisman.

*Proof.* G is unimodular (it has a lattice), so invariant metrics are Gauduchon (part3_round4.md §3.1,
"Homogeneous case"). Ric(ω) and d^cθ are invariant forms, so β := dd^c u = 2(Ric(ω) − w d^cθ) is
invariant and tr_ω β is a constant c. Since ω is Gauduchon,
c·vol = ∫ tr_ω(dd^c u) ωⁿ = n∫ dd^c u ∧ ω^{n−1} = n∫ u dd^c ω^{n−1} = 0. So tr_ω dd^c u = 0, an elliptic
equation without zeroth-order term; by the maximum principle *(cited: E. Hopf)* u is constant.
Theorem R5.7(a). ∎

This recovers Theorem R2.5 of part3_round2.md for a < 0, and extends it to a = 0.

## 4. Failed routes and what they show

### 4.1 Route (a): continuity method, Ricci-type flow

By Lemma R5.1 and Lemma R5.3 the natural "LCK–Fano" equation is a Monge–Ampère equation for an
automorphic ψ = e^{h}φ: (dd^cψ)ⁿ = c·i^{n²}Ω̃∧Ω̄̃ ψ^{n−2w}, i.e. B_hⁿ = c e^{−2wh}ν₀ on M, with
B_h := dd^c(e^{h}φ)/(e^{h}φ) and ν₀ := i^{n²}Ω̃∧Ω̄̃ φ^{−2w}, an invariant volume form. This has the sign of
the Kähler–Einstein equation on Fano manifolds. A continuity path needs an admissible h (B_h > 0)
at the start, and the existence of one admissible h is exactly the question. The given ω is not of
the form B_h unless it already has a potential, and the admissible set {h : B_h > 0} may be empty.
The Chern–Ricci flow ∂_tω = −Ric(ω) keeps dω_t = dω_0 because Ric(ω) is closed, so θ is no longer the Lee
form of ω_t after t = 0 (dω_t = θ∧ω_0 ≠ θ∧ω_t); whether ω_t stays LCK with another Lee form was not
checked. No flow preserving the LCK condition with a monotone
quantity was found. **Failed.**

### 4.2 Route (b): the Morse–Novikov class

With d_θ := d − θ∧, B(θ) = d_θ(Jθ) for every closed θ, so [B(θ)]_θ = 0 in H²_θ always, and LCK with
potential with Lee form θ′ gives [ω′]_{θ′} = 0. (H_a) is a statement about the Bott–Chern-type class
of the (1,1)-form Ric(μ) − w d^cθ (it vanishes modulo dd^c of functions); it involves no twisted
class of ω. No implication from (H_a) to [ω]_θ = 0 was found, and even [ω]_θ = 0 does not give a
potential in general (it does not give positivity of B). **Failed.**

### 4.3 Route (c): transverse positivity of d^cθ′

In the Ricci gauge B(θ) = w^{−1}Ric(ω) + |θ|²ω_∥ (Prop. R5.4(c)), and on ker θ ∩ ker Jθ positivity of
B is positivity of Ric(ω). (H_a) fixes Ric only up to dd^c of a function and gives no pointwise
sign on the transverse part. The only global sign available is the degree:
∫ d^cθ ∧ ω_G^{n−1} > 0 (counter.md Lemma B), which is an average. **Failed.**

### 4.4 Why identities alone cannot finish

Identities such as Lemma R4.5 and Prop. R5.5 give conclusions L_XJ = 0 or Π = 0, i.e. Vaisman
(Theorem R4.6, Prop. R5.4(b)). The non-diagonal Hopf manifolds H_A satisfy (H_a) with a = −n/2, carry
LCK metrics with potential, and are not of Vaisman type (counter.md Example 1; proof.md Theorem 4,
cited). On H_A, (3.1) therefore forces ∫ dd^c u_G(X_G, JX_G) ω_Gⁿ < 0 for the Gauduchon metric of every
LCK conformal class. A proof of Yes in general must therefore be an open (inequality) argument
producing B(θ′) > 0, not an equality forcing Π = 0.

### 4.5 Holomorphic Lee field in the Ricci gauge (round 4 §3.2)

If X is holomorphic in the Ricci gauge, Prop. R5.5 reads 0 = 2∫δ² − 4w∫d^cθ(X, JX), and with
[X, JX] = 0, ∫d^cθ(X, JX) = ∫|θ|²δ. With δ = 2w(|θ|² − m) (round 4 §3.2) both terms equal
8w²∫(|θ|² − m)²: the identity is automatically satisfied and decides nothing. The case stays
**GAP**.

## 5. Route (d): a natural candidate family is not LCK

**Setting.** Let K be a number field with s ≥ 1 real embeddings σ₁, …, σ_s and t ≥ 1 pairs of complex
embeddings σ_{s+1}, …, σ_{s+t}; O_K its ring of integers and O_K^{*,+} the units positive at every real
place. Let ℍ be the upper half plane, m ≥ 2, and Ŷ := ℍ^s × ℂ^t × (ℂ^m∖0) with coordinates
(w, z, v). The group G_K := (O_K ⋊ O_K^{*,+}) × ℂ^* acts holomorphically by

  (b, ε, μ)·(w, z, v) = (σ_i(ε)w_i + σ_i(b), σ_{s+k}(ε)z_k + σ_{s+k}(b), μ v).

Let Γ̂ ⊂ G_K be a subgroup containing O_K × {1} × {1} that acts freely, properly discontinuously and
cocompactly, and M := Ŷ/Γ̂. Examples: Γ̂ = (O_K ⋊ U) × ⟨λ₀⟩ with U admissible in the sense of
Oeljeklaus–Toma and |λ₀| ≠ 1 (a flat bundle over the OT manifold X(K, U) with fibre the Hopf
manifold (ℂ^m∖0)/⟨λ₀⟩; for s = t = 1 the base is an Inoue surface S⁰), and the graphs of characters
U′ → ℂ^* for unit groups U′ of rank s + 1 (t ≥ 2). These spaces look like good candidates: the Hopf
factor carries the positive transverse Ricci curvature of (H_a), the Euler field of v descends to a
holomorphic vector field with Re c ≠ 0, and the OT base has no potential.

**Prop. R5.10.** No such M carries an LCK metric (with any Lee class, Kähler included).

*Proof.* Ŷ is simply connected (m ≥ 2), so it is the universal cover. Suppose ω is LCK on M, and let
ω̂ be a Kähler form on Ŷ with γ*ω̂ = χ(γ)ω̂, χ: Γ̂ → ℝ_{>0} (for a Kähler ω, χ ≡ 1).

*Step 1: χ = 1 on O_K.* For ε ∈ O_K^{*,+} in the image of Γ̂ and b ∈ O_K, conjugation gives
χ(εb) = χ(b) (translations by εb and b are conjugate in Γ̂). log χ is additive on O_K ≅ ℤ^{s+2t} and
vanishes on (ε − 1)O_K, which has finite index |N(ε − 1)| when ε ≠ 1. Such ε exists: if the image E
of Γ̂ in O_K^{*,+} were trivial, the vectors Ψ(γ) of Step 5 would lie in {0} × ℝ, whose span is not
ℝ^{s+1} (s ≥ 1), contradicting the compactness argument of Step 5 (which does not use Steps 1–4).
ℝ has no torsion, so log χ = 0 on O_K.

*Step 2: averaging.* The vector group V = ℝ^s × ℂ^t acts on Ŷ by translations of (Re w, z),
holomorphically. The image of O_K in V is a lattice *(cited: Minkowski embedding)*. Put
ω̄ := ∫_{V/O_K} τ_x*ω̂ dx (well defined by Step 1). It is a closed positive (1,1)-form, V-invariant.
Translations commute with τ_x and with the factor μ; for the unit part,
τ_x∘γ = γ∘τ_{ε^{−1}x}, and x ↦ ε^{−1}x preserves Haar measure on V/O_K since |N(ε)| = 1. Hence
γ*ω̄ = χ(γ)ω̄ for all γ ∈ Γ̂.

*Step 3: constant flat block.* Write ω̄ = i Σ h_{αβ̄} dζ^α∧dζ̄^β in the coordinates ζ = (w, z, v).
V-invariance makes h_{αβ̄} independent of Re w and z. Closedness gives ∂_γ h_{αβ̄} = ∂_α h_{γβ̄}. With
α = z_k, β = z_l: ∂_γ h_{z_k z̄_l} = ∂_{z_k}h_{γ z̄_l} = 0 for every γ, and likewise for ∂̄_γ (h is
Hermitian). So the matrix C := (h_{z_k z̄_l}) is constant and positive definite.

*Step 4: weights.* For γ = (b, ε, μ), γ*dz_k = σ_{s+k}(ε)dz_k, and the dz_k∧dz̄_k coefficient of
γ*ω̄ is C_{kk}|σ_{s+k}(ε)|². Comparing with χ(γ)ω̄: χ(γ) = |σ_{s+k}(ε)|² for every k. Hence (i) χ(γ) = 1
if ε = 1; (ii) |σ_{s+1}(ε)| = … = |σ_{s+t}(ε)| for every ε in the image E ⊂ O_K^{*,+} of Γ̂.

*Step 5: contradiction.* If (b, 1, μ) ∈ Γ̂ with |μ| ≠ 1, then (0, 1, μ) ∈ Γ̂ (multiply by (−b, 1, 1)).
It preserves the fibre F = {(w₀, z₀)} × (ℂ^m∖0), and χ = 1 on it by (i), so ω̄|_F descends to a Kähler
form on the compact Hopf manifold (ℂ^m∖0)/⟨μ⟩ ≅ S¹ × S^{2m−1}, whose H² vanishes for m ≥ 2:
impossible, since the m-th power of a Kähler form is a volume form. So every element with ε = 1 has
|μ| = 1, and β(ε) := log|μ|² is a well-defined homomorphism on E. The map
ℓ(w, z, v) := (log Im w₁, …, log Im w_s, log|v|²) from Ŷ onto ℝ^{s+1} satisfies
ℓ(γy) = ℓ(y) + Ψ(γ) with Ψ(γ) = (log σ_i(ε), β(ε)). It induces a continuous surjection from compact M
onto ℝ^{s+1}/Ψ(Γ̂). So the real span of Ψ(Γ̂) is ℝ^{s+1}, and rank E ≥ rank Ψ(Γ̂) ≥ s + 1. But by the
Dirichlet unit theorem *(cited)* the vectors (log σ_i(ε), log|σ_{s+k}(ε)|) lie in a lattice in the
hyperplane Σ_i x_i + 2Σ_k y_k = 0 of ℝ^{s+t}, and condition (ii) cuts out a subspace of dimension
(s + t − 1) − (t − 1) = s; so rank E ≤ s. Contradiction. ∎

The proof uses only the flat directions z of the base. So the same argument excludes any "twisted
product" whose base has a translation lattice in a ℂ-factor normalised by the deck group, and
in which a contraction acts on a separate factor. **The counterexample route (d) produced no
candidate.** GAP 1′ (solvmanifolds with a non-invariant Lee class) was not advanced in this round.

## 6. What remains for part 3

A counterexample (M, ω, θ), n ≥ 3, must, in addition to part3_round4.md §4:
* have u_G non-constant for the Gauduchon metric, and in fact
  ∫ dd^c u_G(X_G, JX_G) ω_Gⁿ < 0 (Theorem R5.7(b)); in particular its Kähler cover is not Ricci-flat
  (Corollary R5.8), and its Gauduchon metric is not Chern–Ricci semipositive in the direction of
  X_G (Corollary R5.5′);
* not be Γ\G with an invariant LCK structure (Corollary R5.9; already known from round 2 for a < 0);
* not be one of the OT–Hopf quotients of §5 (these are not LCK at all).

Open: the general case; the holomorphic Lee field in the Ricci gauge (§4.5); (V); GAP 1′; (T′).

## 7. Evidence and replay

Python: `python3 -I`, run from
`state/jobs/bucharest-unsolved/solve/OV47-63`, one core.

```
OMP_NUM_THREADS=1 python3 -I r5_main_check.py > r5_main_check.log   # about 20 s, ends with "ALL PASS"
```

* Part A (exact, sympy): Lemma R5.1(a) sign identity; d(Jθ′) = dd^c log ψ; Lemma R5.2 with the
  factor e^{+2wg}, and failure of e^{−2wg}; Lemma R5.3.
* Part B (numerical, Gauss–Legendre 36×36 on a fundamental domain, reduced by U(1)×U(n−1)):
  Prop. R5.5 on six LCK metrics on Hopf manifolds (n = 2, 3, flat and non-flat covers; four with
  non-constant conformal factor, two Vaisman), and on the same metrics Lemma R4.5(i), (ii), tr Π = δ and Lemma R5.1(a)
  pointwise (errors ≤ 1e-14). Lemma R4.5(ii) is checked here for the first time on non-flat covers.
* Part C: Prop. R5.6 on five of these metrics, two of them with non-zero u-terms.
* Part D: Vaisman sanity case (all four integrals vanish).
* Part E: the homogeneous case of Prop. R5.5 on 16 random invariant LCK unimodular algebras
  (dim 4 unimodular, dim 4 and 6 solvable), 8 with L_UJ ≠ 0; uses liealg.py.
* The proofs are analytic; the scripts check constants and signs, they are not part of the proofs.
  Prop. R5.10 has no script (its steps are elementary).

## 8. Handoff

* **Goal:** GAP 2 of part 3 (OV Question 47.63, n ≥ 3) by a new approach: the reformulation (R),
  Bochner identities for the Lee field, and a check of new counterexample families.
* **Assumptions:** reading (W), [θ] ≠ 0, proof.md normalisation, conventions above; a < 0 for the
  question, a ≤ 0 in Theorem R5.7; results hold for n ≥ 2.
* **Result:** (R) is exact with B(θ′) = d(Jθ′) − θ′∧Jθ′ (Lemma R5.1) and the gauge factor is e^{+2wg}
  (Lemma R5.2). New identity (Prop. R5.5): ∫|L_XJ|² = 2∫δ² − 4∫Ric(ω)(X, JX) on every compact LCK
  manifold. Consequences, complete proofs: Gauduchon with ∫Ric(X, JX) ≥ 0 ⇒ Vaisman (Cor. R5.5′);
  **Theorem R5.7**: (H_a), a ≤ 0, Gauduchon metric in the Ricci gauge ⇒ Vaisman (Yes on that class),
  and in general ω_G is Vaisman iff ∫dd^c u_G(X_G, JX_G) ω_Gⁿ ≥ 0; Ricci-flat Kähler cover ⇒ Vaisman
  (Cor. R5.8, closes a part3_higher GAP); invariant structures with a ≤ 0 ⇒ Vaisman (Cor. R5.9).
  OT–Hopf quotients are not LCK (Prop. R5.10). General case: **not settled**.
* **Failed attempts:** continuity/flow (no admissible start; Chern–Ricci flow leaves the LCK class),
  Morse–Novikov class ([B]_θ = 0 always; no link to (H_a)), transverse positivity (no pointwise sign),
  Bochner identity in the Ricci gauge for a holomorphic Lee field (holds automatically, decides
  nothing), twisted Hopf bundles over OT and Inoue bases as counterexamples (not LCK).
* **Cited, not re-proved:** the Kähler commutation formula (its sign is checked numerically);
  Gauduchon's theorem; Theorem R4.6 and Lemma R4.5 (round 4, proved there); Vaisman Lee fields are
  holomorphic, Vaisman covers are cones; H_A not of Vaisman type (OV); Hopf maximum principle;
  Minkowski embedding and Dirichlet unit theorem.
* **Evidence path:** this file; r5_main_check.py; r5_main_check.log.
* **Replay command:** §7.
* **Next test:** (1) a second check check of Prop. R5.5 (Step 1 sign, Step 3 constants), Theorem R5.7 and
  Prop. R5.10; (2) compute ∫dd^c u_G(X_G, JX_G) ω_Gⁿ numerically on H_A for a few LCK classes (it must
  be < 0; a sharp test of (3.1)); (3) look for an inequality (not an identity) on the set
  {θ′ : B(θ′) > 0}, e.g. along the family θ′ = θ + dg with g solving the weighted Gauduchon equation
  div_{e^{u}ωⁿ}(e^{(2w−1)g}(X + ∇g)) = 0 (a linear elliptic equation in e^{(2w−1)g}, w ≠ ½); (4) decide
  the holomorphic Lee field case in the Ricci gauge with a maximum-principle argument on |θ|².
