# OV Question 47.63, part 3, n ≥ 3: round 2

Status: **not peer reviewed**. Checked once by an independent second check; the corrections from that check are applied below. Proof gaps are marked **GAP**. "OV x.y" refers to arXiv:2208.07188 v6.
This file continues part3_higher.md and uses its notation, signs and normalisation (proof.md
normalisation, a < 0 is the case in question, w = −a > 0). Standard results are cited by name only.

## 0. Summary

**Statement (as in part3_higher.md).** (M, ω, θ) compact LCK, dim_ℂ M = n ≥ 3, [θ] ≠ 0, and
(H_a) with a < 0, i.e. K_M = L^{−α}, α > 0, in reading (W). Question: does M carry an LCK metric
with potential?

**Quantifiers.** "Yes on a class 𝒞" means: for every compact (M, ω, θ) in 𝒞 that satisfies (H_a)
with a < 0, M carries some LCK metric with potential. "Vacuous on 𝒞" means that no member of 𝒞
satisfies (H_a) with a < 0.

**New results (all with complete proofs below, n ≥ 2 throughout unless stated).**

1. **Theorem R2.5 (unimodular Lie algebras, solvable or not).** Let g be a unimodular Lie algebra with
   an integrable J and an invariant LCK structure (ω, θ) with ρ = −a d^cθ. If a < 0, then the
   invariant metric is **Vaisman**: ad_U is skew and J-linear, U = θ^♯.
2. **Theorem R2.6 (Conjecture S of part3_higher.md §4.6, proved).** If moreover g is solvable, then
   a ≥ 0.
3. **Corollary R2.7 (compact quotients).** Let M = Γ\G, G a Lie group with a cocompact (uniform) lattice Γ,
   J left-invariant, and let the LCK structure have a Lee class that contains an invariant closed
   1-form. Then part 3 has answer **Yes**: if (H_a) holds with a < 0, M carries an invariant
   Vaisman metric, hence an LCK metric with potential. If G is solvable, the case is **vacuous**.
4. The key identity behind 1–2 (Lemma R2.2): on every unimodular LCK Lie algebra,

     2|v|² + 2|S⁺|² = D₁₁ (nλ − D₁₁),   hence 0 ≤ D₁₁ ≤ (n−1)λ,

   where λ = |θ| and D₁₁ = λ^{−3} d^cθ(U, JU) (notation in §1). Combined with
   a·d^cθ(U, JU) = |Q_{JU}|² (Lemma R2.4), the sign of a is forced.
5. **Prop. R2.8 (quantisation).** If v = 0 (the m-part of [U, JU] vanishes), then
   D₁₁ = jλ/(n−j) for some j ∈ {0, …, n−1}. Numerically v = 0 on every solvable solution found in
   real dimensions 4, 6, 8; v ≠ 0 occurs on non-solvable unimodular algebras in dimension 4.

**What is still open.** The general (non-homogeneous) case of part 3 is **not** settled. §5 lists
what remains: solvmanifolds and other Γ\G with a Lee class that has no invariant representative
(**GAP 1**), compact complex manifolds that are not of the form Γ\G with invariant J and are not
covered by part3_higher.md §§2–5 (**GAP 2**), and Kato manifolds of non-blow-up type (**GAP 3**,
carried over).

## 1. Setting and block notation

g is a real Lie algebra of dimension 2n, unimodular (tr ad_X = 0 for all X), with an integrable
complex structure J, a J-Hermitian inner product g, and ω(X, Y) := g(JX, Y). The LCK condition is
dθ = 0, dω = θ∧ω, θ ≠ 0. Conventions (as in liealg.py): dα(X, Y) = −α([X, Y]) for 1-forms,
dβ(X, Y, Z) = −β([X,Y],Z) + β([X,Z],Y) − β([Y,Z],X) for 2-forms, d^cθ := d(θ∘J) with
(θ∘J)(X) = θ(JX). For a linear map A, A⁺ = ½(A − JAJ) is its J-linear part and A⁻ = ½(A + JAJ)
its J-antilinear part. ψ(X) := tr(J ad_X), ρ = ½dψ is the invariant Chern–Ricci form
(part3_higher.md Lemma 4.1), and Q_Y := (ad_Y)⁻.

Put λ := |θ| > 0, U := θ^♯, e₀ := U/λ, e₁ := Je₀, h := ker θ, m := span(e₀, e₁)^⊥. Then h is an
ideal (θ is closed, so [g, g] ⊂ h), h = ℝe₁ ⊕ m, m is J-invariant, and J₀ := J|_m, ω₀ := ω|_m
(extended by zero on e₀, e₁). Then ω = e⁰∧e¹ + ω₀. Let (x_k, J x_k), k = 1, …, n−1, be an
orthonormal basis of m. Write D := ad_{e₀}|_h (a derivation of h) and define D₁₁ ∈ ℝ, v ∈ m,
D₀₀, N₀₀ ∈ End(m), a 2-form c on m and a bilinear map [·,·]_m: m × m → m by

  [e₀, e₁] = D₁₁ e₁ + v,
  [e₀, x] = d₁(x) e₁ + D₀₀ x,  [e₁, x] = n₁(x) e₁ + N₀₀ x,  [x, y] = c(x, y) e₁ + [x, y]_m

for x, y ∈ m. No bracket has an e₀-component, since θ([X, Y]) = −dθ(X, Y) = 0. Finally S⁺ is the
symmetric part of D₀₀⁺ and |·| is the Frobenius norm.

Note d^cθ(U, JU) = −θ(J[U, JU]) = −λ²θ(J(D₁₁e₁ + v)) = λ³D₁₁, since Je₁ = −e₀ and Jv ⊥ e₀.
So D₁₁ = λ^{−3} d^cθ(U, JU) does not depend on the choice of basis of m.

## 2. Structure relations

**Lemma R2.1.** In the setting of §1:

(a) n₁(x) = g(Jv, x) and d₁(x) = g(v, x) for x ∈ m.
(b) N₀₀ ∈ sp(m, ω₀).
(c) c = D₀₀·ω₀ + λω₀, where (A·β)(x, y) := β(Ax, y) + β(x, Ay).
(d) D₀₀⁻ = N₀₀⁻ J₀, and D₀₀⁻ is symmetric.
(e) tr D₀₀ = −D₁₁.
(f) Σ_k [x_k, J x_k]_m = −v.
(g) L_{JU}ω = 0, so ad_{JU} ∈ sp(g, ω), and its antilinear part Q_{JU} is g-symmetric.

*Proof.* Throughout x, y ∈ m. Note ω(e₁, ·) = −e⁰ and ω(e₀, ·) = e¹, so ω(e₁, h) = 0.

(a) Evaluate dω = θ∧ω on (e₀, e₁, x). The right side is θ(e₀)ω(e₁, x) − θ(e₁)ω(e₀, x) +
θ(x)ω(e₀, e₁) = 0. The left side is −ω([e₀,e₁], x) + ω([e₀,x], e₁) − ω([e₁,x], e₀)
= −ω₀(v, x) + 0 + n₁(x). So n₁(x) = ω₀(v, x) = g(J₀v, x). Next, the e₁-component of the Nijenhuis
tensor N_J(e₀, x) = [e₁, J₀x] − J[e₁, x] − J[e₀, J₀x] − [e₀, x] is n₁(J₀x) − d₁(x) (J maps e₁ to
−e₀ and m to m). So d₁(x) = n₁(J₀x) = g(J₀v, J₀x) = g(v, x).

(b) dω = θ∧ω on (e₁, x, y): the right side vanishes; the left side is
−ω₀(N₀₀x, y) + ω₀(N₀₀y, x) − ω([x, y], e₁) = −(ω₀(N₀₀x, y) + ω₀(x, N₀₀y)).

(c) dω = θ∧ω on (e₀, x, y): λω₀(x, y) = −ω₀(D₀₀x, y) + ω₀(D₀₀y, x) − ω([x, y], e₀), and
ω([x, y], e₀) = c(x, y) ω(e₁, e₀) = −c(x, y).

(d) The m-component of N_J(e₀, x) = 0 reads N₀₀J₀ − J₀N₀₀ = J₀D₀₀J₀ + D₀₀. The left side is
2N₀₀⁻J₀ and the right side is 2D₀₀⁻. An element of sp(ω₀) has g-symmetric antilinear part
(for A ∈ sp: Aᵀ = J₀AJ₀ = −A⁺ + A⁻), so N₀₀⁻ is symmetric, and
(N₀₀⁻J₀)ᵀ = −J₀N₀₀⁻ = N₀₀⁻J₀.

(e) 0 = tr ad_{e₀} = D₁₁ + tr D₀₀ (the e₀-row of ad_{e₀} is zero).

(f) part3_higher.md Prop. 4.3(c) gives ½Σ_i [e_i, Je_i] = (n−1)JU = (n−1)λe₁ (this uses
unimodularity). The left side is [e₀, e₁] + Σ_k [x_k, J x_k]. Its m-component is
v + Σ_k [x_k, J x_k]_m.

(g) L_{JU}ω = i_{JU}(θ∧ω) + d(i_{JU}ω). Here θ(JU) = 0 and i_{JU}ω = g(J²U, ·) = −θ, so
i_{JU}(θ∧ω) = −θ∧(−θ) = 0 and d(i_{JU}ω) = −dθ = 0. For a left-invariant X,
(L_Xω)(Y, Z) = −ω(ad_X Y, Z) − ω(Y, ad_X Z), so ad_{JU} ∈ sp(ω); its antilinear part is symmetric as
in (d). ∎

## 3. The key identity and the sign of a

**Lemma R2.2 (key identity).** On every unimodular Lie algebra with integrable J and an invariant
LCK structure,

  2|v|² + 2|S⁺|² = D₁₁ (nλ − D₁₁).

*Proof.* D is a derivation of h, so D[x, y] = [Dx, y] + [x, Dy]. Take e₁-components, using §1 and
Lemma R2.1(a):

  D₁₁ c(x, y) + g(v, [x, y]_m) = g(v, x) g(Jv, y) − g(v, y) g(Jv, x) + (D₀₀·c)(x, y).

Apply Λβ := Σ_k β(x_k, J x_k) to both sides (as functions of (x, y)).

* Left side. By Lemma R2.1(f), Σ_k g(v, [x_k, Jx_k]_m) = −|v|². With Λω₀ = n−1 and
  Λ(D₀₀·ω₀) = tr D₀₀, Lemma R2.1(c, e) gives Λc = tr D₀₀ + (n−1)λ = (n−1)λ − D₁₁.
  So the left side is D₁₁((n−1)λ − D₁₁) − |v|².
* First term on the right. Since g(Jv, Jx) = g(v, x) and g(Jv, x) = −g(v, Jx), the sum is
  Σ_k (g(v, x_k)² + g(v, Jx_k)²) = |v|².
* Second term on the right. Write A := D₀₀ and let W = −J₀ be the matrix of ω₀ in the orthonormal
  basis, so β ↦ matrix B gives Λβ = ½ tr(B J₀). The matrix of c is C = AᵀW + WA + λW, and that of
  A·c is AᵀC + CA. Using WJ₀ = J₀W = Id,

    Λ(A·c) = tr(A²) + tr(AᵀWAJ₀) + λ tr A.

  Now J₀AJ₀ = −A⁺ + A⁻, so tr(AᵀWAJ₀) = −tr(Aᵀ J₀AJ₀) = |A⁺|² − |A⁻|², and
  tr(A²) = tr((A⁺)²) + tr((A⁻)²). Split A⁺ = S⁺ + K⁺ and A⁻ = S⁻ + K⁻ into symmetric and skew parts.
  Then tr((A⁺)²) + |A⁺|² = 2|S⁺|² and tr((A⁻)²) − |A⁻|² = −2|K⁻|². By Lemma R2.1(d), K⁻ = 0. So
  Λ(A·c) = 2|S⁺|² + λ tr D₀₀ = 2|S⁺|² − λD₁₁.

Hence D₁₁((n−1)λ − D₁₁) − |v|² = |v|² + 2|S⁺|² − λD₁₁, which is the claim. ∎

**Corollary R2.3.** 0 ≤ D₁₁ ≤ (n−1)λ, i.e. 0 ≤ d^cθ(U, JU) ≤ (n−1)λ⁴. If D₁₁ = 0, then v = 0 and
S⁺ = 0.

*Proof.* tr S⁺ = tr D₀₀ = −D₁₁ and dim m = 2n−2, so |S⁺|² ≥ D₁₁²/(2n−2) by Cauchy–Schwarz. Lemma R2.2
gives D₁₁(nλ − D₁₁) ≥ D₁₁²/(n−1), i.e. D₁₁(nλ − nD₁₁/(n−1)) ≥ 0. So D₁₁ ∈ [0, (n−1)λ]. If D₁₁ = 0
the right side of Lemma R2.2 vanishes. ∎

The upper bound is attained by the almost abelian LCK algebras (part3_higher.md Thm 4.4:
D₁₁ = a₀ = (n−1)λ).

**Lemma R2.4.** If the invariant LCK structure satisfies ρ = −a d^cθ, then

  a · d^cθ(U, JU) = a λ³ D₁₁ = |Q_{JU}|².

*Proof.* part3_higher.md Prop. 4.2 gives ρ(U, JU) = −tr(Q_U²). Integrability gives Q_{JU} = J Q_U
(proof of Prop. 4.2), so Q_{JU}² = JQ_UJQ_U = Q_U² because Q_U anticommutes with J. By Lemma
R2.1(g), Q_{JU} is symmetric, so tr(Q_U²) = |Q_{JU}|². Hence −|Q_{JU}|² = ρ(U, JU)
= −a d^cθ(U, JU) = −aλ³D₁₁. ∎

**Theorem R2.5 (a < 0 forces Vaisman; g unimodular, not necessarily solvable).** Let g be unimodular
of real dimension 2n, n ≥ 2, with integrable J and an invariant LCK structure with ρ = −a d^cθ, a < 0. Then D₁₁ = 0, v = 0,
Q_{JU} = 0, [U, JU] = 0, and ad_U is skew-symmetric and J-linear. Consequently U is a Killing field,
∇θ = 0, and the invariant metric is Vaisman.

*Proof.* By Corollary R2.3, D₁₁ ≥ 0. By Lemma R2.4, aλ³D₁₁ = |Q_{JU}|² ≥ 0 with a < 0, so D₁₁ = 0
and Q_{JU} = 0. Corollary R2.3 gives v = 0 and S⁺ = 0, so [e₀, e₁] = 0. With v = 0 and D₁₁ = 0,
ad_{e₁} acts by 0 on e₀ and e₁ and by N₀₀ on m (Lemma R2.1(a)); its antilinear part is
0 ⊕ 0 ⊕ N₀₀⁻ = λ^{−1} Q_{JU} = 0. By Lemma R2.1(d), D₀₀⁻ = N₀₀⁻J₀ = 0, and with S⁺ = 0 we get
D₀₀ = K⁺, skew and J-linear. Then ad_{e₀} is 0 on e₀ and e₁ and K⁺ on m (Lemma R2.1(a) with
v = 0). A left-invariant field X is Killing for a left-invariant metric iff ad_X is skew. So U is
Killing. Since θ = U^♭ is closed, ∇θ is both symmetric and skew, hence ∇θ = 0. ∎

The Hopf algebra ℝ ⊕ su(2) is an instance (U central, a = −1 in dimension 4; round2_check.py
reproduces it with a < 0 from random starts, all Vaisman).

**Theorem R2.6 (Conjecture S).** Let g be unimodular and solvable with integrable J and an invariant
LCK structure with ρ = −a d^cθ. Then a ≥ 0. More precisely, a = |Q_{JU}|²/(λ³D₁₁) if D₁₁ > 0, and
a = 0 if D₁₁ = 0.

*Proof.* By Corollary R2.3, D₁₁ ≥ 0, so the two cases below are exhaustive. If D₁₁ > 0, Lemma R2.4 gives the formula and a ≥ 0. Let D₁₁ = 0. Then Q_{JU} = 0 by Lemma
R2.4, so ad_{JU} ∈ sp(ω) is J-linear, i.e. ad_{JU} ∈ u(n), and is skew-symmetric. By
part3_higher.md Prop. 4.3(c), JU ∈ [g, g]. For solvable g, Lie's theorem applied to the adjoint
representation of g_ℂ makes ad(g) upper triangular, so ad_X is nilpotent for X ∈ [g, g]. A
skew-symmetric nilpotent endomorphism is 0 (it is diagonalisable over ℂ). So ad_{JU} = 0, and
part3_higher.md Prop. 4.3(c) gives a = tr(J ad_{JU})/(2λ²) = 0. ∎

This includes, as special cases, the two cases asked for in part3_higher.md §7 (2-step solvable
algebras and ℝ ⋉ Heisenberg); no case distinction is needed.

**Corollary R2.7 (compact quotients Γ\G).** Let G be a simply connected Lie group with a cocompact (uniform)
lattice Γ (so g is unimodular; for solvable G every lattice is cocompact), J a left-invariant complex structure, M = Γ\G, n ≥ 2, and (ω, θ) an LCK
structure on M whose Lee class [θ] contains an invariant closed 1-form. Assume (H_a) with a < 0.

(i) M carries an invariant Vaisman metric with Lee class [θ]. Hence M carries an LCK metric with
potential. So part 3 has answer **Yes** on this class.
(ii) If G is solvable, this situation does not occur: (H_a) forces a ≥ 0.

*Proof.* part3_higher.md Prop. 4.3(a, b): there is an invariant LCK metric ω_inv with invariant Lee
form θ_inv ∈ [θ], and (H_a) is equivalent to ρ = −a d^cθ_inv. (i) Theorem R2.5 makes ω_inv Vaisman.
Compact Vaisman manifolds are LCK with potential (OV; the potential is the conformal factor of the
Kähler cover). If a proper potential (rank-one Lee class) is wanted, apply the Ornea–Verbitsky deformation of an
LCK metric with potential to one with proper potential; the rank of [θ_inv] may exceed 1. (ii) Theorem R2.6. ∎

The Lee class has an invariant representative whenever H¹(g) → H¹(M) is onto: for G nilpotent
(Nomizu), completely solvable (Hattori), or, more generally, when Mostow's condition holds
(Ad Γ and Ad G have the same Zariski closure; Mostow's theorem). See GAP 1.

## 4. Quantisation when v = 0

**Prop. R2.8.** In the setting of §1, assume v = 0. Then D₁₁ = jλ/(n−j) for some
j ∈ {0, 1, …, n−1}.

*Proof.* Work on h. Let D act on Λ•h*_ℂ by (D·β)(X₁, …) = Σ_i β(…, DX_i, …). Since D is a
derivation of h, D· commutes with d_h and is a derivation of ∧. Let V_ν be the generalised
eigenspaces of D·, so V_ν ∧ V_μ ⊂ V_{ν+μ} and d_h V_ν ⊂ V_ν.

From §1, e¹∘D = D₁₁e¹ + g(v, ·)|_m, so v = 0 gives D·e¹ = D₁₁e¹ and de¹ ∈ V_{D₁₁}. The relations
Lemma R2.1(a, c) say exactly (D· + λ)ω₀ = −d_h e¹ on h (on pairs (e₁, x) both sides are
ω₀(v, x) = n₁(x) = 0). The form vol_h := e¹∧ω₀^{n−1} is a nonzero top form on h. D· acts on top
forms by tr D = 0, so vol_h ∈ V₀.

For ν ∉ {−λ, D₁₁}, the V_ν-component satisfies (D· + λ)ω₀,ν = 0 with D· + λ invertible on V_ν, so
ω₀,ν = 0.

* If D₁₁ = −λ, then ω₀ ∈ V_{−λ} and vol_h ∈ V_{−λ−(n−1)λ} = V_{−nλ}. Since vol_h ≠ 0 lies in V₀,
  this is impossible.
* If D₁₁ ≠ −λ, then ω₀ = ω₀,−λ + ω₀,D₁₁ with ω₀,D₁₁ = −de¹/(D₁₁ + λ). Expanding,

    vol_h = Σ_{j=0}^{n−1} C(n−1, j) (−(D₁₁+λ)^{−1})^{n−1−j} e¹ ∧ ω₀,−λ^{j} ∧ (de¹)^{n−1−j},

  with the j-th term in V_{(n−j)D₁₁ − jλ}. The V₀-component of the right side is vol_h ≠ 0, so some
  j has (n−j)D₁₁ = jλ. ∎

All values j/(n−j), 0 ≤ j ≤ n−1, are compatible with Corollary R2.3 (whose bound D₁₁ ≤ (n−1)λ includes the
endpoint); j = n−1 is attained by the almost abelian algebras (D₁₁/λ = 1, 2, 3 for n = 2, 3, 4;
a separate check (not included)). For n = 3 the possible values are D₁₁/λ ∈ {0, ½, 2}. The 6-dimensional
solvable solutions of d11_search.py have D₁₁/λ ∈ {0, ½} only, although D₁₁/λ = 2 also occurs (independent
runs in a separate check, not included), and the 8-dimensional ones D₁₁/λ ∈ {0, ⅓} (allowed: 0, ⅓, 1, 3). In dimension 4 (n = 2) |S⁺|² = D₁₁²/2, so Lemma R2.2 reads
|v|² = D₁₁(λ − D₁₁); the non-solvable dimension-4 solutions with v ≠ 0 have 0 < D₁₁ < λ, as they
must.

**Remark R2.9 (sign of ψ(JU) without (H_a), when v = 0).** If v = 0, the m-component of
D[e₁, x] = [De₁, x] + [e₁, Dx] reads [D₀₀, N₀₀] = D₁₁N₀₀. Take tr(J₀ ·) of both sides. On the left,
tr(J₀[D₀₀, N₀₀]) = tr([J₀, D₀₀]N₀₀) = −2 tr(D₀₀⁻J₀N₀₀⁻) = 2|N₀₀⁻|², by Lemma R2.1(d) and the symmetry
of N₀₀⁻. Since ψ(e₁) = D₁₁ + tr(J₀N₀₀) (expand tr(J ad_{e₁}) in the basis of §1), this gives

  D₁₁ ψ(e₁) = D₁₁² + 2|N₀₀⁻|².

So for v = 0: ψ(JU) > 0 if D₁₁ > 0. If D₁₁ = 0 and g is solvable, then N₀₀⁻ = 0, so N₀₀ is skew and
nilpotent, hence 0, and ψ(JU) = 0. This explains the observation in §6.1 that tr(J ad_{e₁}) ≥ 0 also
on solutions where (H_a) fails. Under (H_a) and D₁₁ > 0 it gives a ≥ D₁₁/(2λ) = j/(2(n−j)); if D₁₁ = 0 and g is solvable, a = 0. The bound fails
for D₁₁ = 0 without solvability: the Hopf algebra ℝ ⊕ su(2) has v = 0, D₁₁ = 0 and a = −1.

**GAP (minor).** v = 0 for every *solvable* unimodular LCK algebra is observed numerically
(dimensions 4, 6, 8; all solvable solutions) but not proved. It is not needed for Theorems R2.5–R2.6.

## 5. What remains for part 3

Combining part3_higher.md §§2–5 with Corollary R2.7, a counterexample (M, ω, θ), n ≥ 3, to "Yes"
must avoid all of the following classes: OT manifolds (Lemma N), blow-ups, products with a curve or
with a Kähler factor, Kato manifolds of blow-up type, Vaisman and toric manifolds, nilmanifolds,
and Γ\G with left-invariant J and invariant Lee class (Corollary R2.7, solvable or not).

**GAP 1 (non-invariant Lee class on Γ\G).** If G is not completely solvable (or, for non-solvable G,
H¹(g) → H¹(Γ\G) is not onto), an LCK structure on Γ\G may have a Lee class with no invariant
representative. Then Belgun averaging gives only: θ_inv := avg θ is closed and invariant, and (H_a)
implies ρ = −a d^cθ_inv (average the identity Ric(μ) = −a d^cθ of Lemma A). If θ_inv = 0, then
ρ = 0, deg K = 0 and a = 0 (proof.md Lemma 5), so a < 0 forces θ_inv ≠ 0. But avg ω is not LCK with
Lee form θ_inv in general, so Lemma R2.1 is not available. **Not settled.**

**GAP 2 (non-homogeneous manifolds).** For a general compact LCK manifold no argument is given.
The Lie-algebra proof does not transfer verbatim. Its conclusion "a < 0 ⇒ Vaisman" is false on
manifolds: the non-diagonal Hopf manifolds H_A of counter.md §1 satisfy (H_a) with a < 0 and carry
no Vaisman metric (proof.md Thm 4). A manifold version would have to conclude "potential" rather
than "Vaisman", so pointwise identities such as Lemma R2.2 would at best hold after integration,
with divergence terms of unknown sign. **Failed attempt, recorded:** the pointwise quantity
d^cθ(U, JU) has no sign on a general LCK manifold, and no integral identity replacing Lemma R2.2
was found.

**GAP 3 (Kato manifolds of non-blow-up type)** is carried over from part3_higher.md §5.

The volume-density route (part3_higher.md Prop. 1.2) remains an exact reformulation, not a proof.

## 6. Evidence and replay

Python: `python3 -I`, run from
`state/jobs/bucharest-unsolved/solve/OV47-63`, one core each (OMP_NUM_THREADS=1).

```
python -I round2_check.py 4 20 0 1 0      # dim 4, solvable, no rho condition       (r2_4s.log)
python -I round2_check.py 4 20 2 0 0      # dim 4, unimodular, no rho condition     (r2_4u.log)
python -I round2_check.py 4 20 1 0 1 1    # dim 4, unimodular, (H_a) with a <= -0.1 (r2_4u_neg.log)
python -I round2_check.py 6 30 3 1 0      # dim 6, solvable, no rho condition       (r2_6s.log)
python -I round2_check.py 6 30 4 1 1      # dim 6, solvable, (H_a)                  (r2_6s_Ha.log)
python -I round2_check.py 8 6 5 1 0       # dim 8, solvable, no rho condition       (r2_8s.log)
python -I d11_search.py 4 10 0 1          # D11 values, dim 4                        (d11_4.log)
python -I d11_search.py 6 30 1 1          # D11 values, dim 6                        (d11_6.log)
python -I d11_struct.py 6 30 1            # v, N00, [h,h] data, dim 6               (d11_struct6.log)
python -I d11_struct.py 8 6 3 1           # same, dim 8                              (d11_struct8.log)
python -I d11_struct.py 6 12 5 0          # same, dim 6, solvability not imposed     (d11_struct6_nonsolv.log)
```

round2_check.py solves Jacobi, Nijenhuis, unimodularity, dθ = 0, dω = θ∧ω and |θ| = λ with λ
random in [0.5, 2] (plus solvability and/or ρ = −a d^cθ as flagged), then checks on every solution:
R2-1 = Lemma R2.1(f), R2-2 = Lemma R2.1(d), R2-3 = Lemma R2.2, R2-4 = Corollary R2.3,
R2-5 = Lemma R2.4, and R2-6 = Theorem R2.5 (every solution with a < 0 has D₁₁ = 0, Q_{JU} = 0 and
ad_U skew). The numerical results are listed in §6.1.

### 6.1 Results

All runs were done on 2026-12-23, one core each. Every converged solution passes every applicable
check. Maximal residuals over all logs: R2-1 4.3e−15, R2-2 1.4e−14, R2-3 2.8e−14, R2-5 1.8e−15.

| log | dim | conditions | converged | D₁₁/λ found | a found | max \|v\| | verdict |
|---|---|---|---|---|---|---|---|
| r2_4s.log | 4 | solvable | 20/20 | 0, 1 | — | 3e−16 | ALL PASS |
| r2_4u.log | 4 | unimodular | 20/20 | 0, 0.7276, 0.8784, 1 | — | 0.26 | ALL PASS |
| r2_4u_neg.log | 4 | unimodular, (H_a), a ≤ −0.1 | 14/20 | 0 | −0.100, −0.1002 (all 14 < 0) | 2e−16 | ALL PASS; all 14 Vaisman (\|ad_U + ad_Uᵀ\| < 1e−15, Q_{JU} = 0) |
| r2_6s.log | 6 | solvable | 30/30 | 0, ½ | — | 1e−15 | ALL PASS |
| r2_6s_Ha.log | 6 | solvable, (H_a) | 29/30 | 0, ½ | 0, ¼, ½ | 4e−16 | ALL PASS; no a < 0 |
| r2_8s.log | 8 | solvable | 6/6 | 0, ⅓ | — | 1e−16 | ALL PASS |

The 4-dimensional unimodular run has solutions with v ≠ 0 (\|v\| up to 0.26). On these, Lemma R2.2
holds with both sides nonzero (residual at most 2.8e−14). That is a test of the identity beyond the
case v = 0. d11_6.log (30 dim-6 solvable solutions, |θ| = 1) and d11_struct6.log / d11_struct8.log
give the same D₁₁ values and v = 0 throughout. In the d11_search.py runs (d11_4.log, d11_6.log)
tr(J ad_{e₁})/2 ≥ −2e−9 on every solution,
including those where (H_a) fails (observation only, not proved).

## 7. Handoff

* Goal: part 3 of OV Question 47.63 for n ≥ 3.
* Assumptions: reading (W), a < 0, [θ] ≠ 0, proof.md normalisation.
* Result: **Yes** for Γ\G with left-invariant J and invariant Lee class (vacuous if G solvable);
  Conjecture S proved. General case **open** (GAPs 1–3).
* Failed attempt: a manifold version of Lemma R2.2 (§5, GAP 2).
* Evidence: this file; round2_check.py and logs r2_*.log; d11_*.py and logs.
* Replay: §6.
* Next tests: (1) GAP 1 — decide whether an LCK structure on a non-completely-solvable Γ\G can have a
  Lee class outside H¹(g), and if so whether (H_a) still passes to an invariant LCK structure;
  (2) prove v = 0 for solvable algebras (Prop. R2.8 would then quantise D₁₁); (3) look for an
  integrated form of Lemma R2.2 on compact LCK manifolds with the Gauduchon metric, aiming at
  "a < 0 ⇒ potential".
