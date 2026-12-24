# GEOMETRY-19 (Ugarte's conjecture, Conjecture 2 of Ornea–Verbitsky arXiv:1002.3473)

Status: **not peer reviewed.** Partial result. The left-invariant case is settled with complete
proofs for **every** LCK metric, not only invariant ones (Theorem A). Complex dimension 2 is settled
for every complex structure, using cited surface classification (Theorem B). The general
non-invariant case in complex dimension ≥ 3 is still open (**GAP 1**, **GAP 2**). Results from the
literature are marked *(cited)*. No literature search was made. The only sources used are the
local text papers/1002.3473.txt and standard facts.

## 0. Statement and quantifiers

Source (§2, after Theorem 2.21, page 10 of the text layer):

> Conjecture 2. Every LCK compact nilmanifod is, up to covering, the product of the generalized
> Heisenberg group with S¹.

Context in the source (paraphrased). Theorem 2.21 [S] (Sawai): a non-toral compact nilmanifold
(M, J) with left-invariant complex structure J that has an LCK structure is biholomorphic to a
quotient of (H(n) × ℝ, J₀), with H(n) the generalized Heisenberg group and J₀ the natural complex
structure on the product. The source introduces this theorem as the classification of compact
nilmanifolds with an *invariant* LCK structure. The theorem statement itself does not say whether
the LCK metric is invariant. The source adds three remarks. Sawai does not know whether the
biholomorphism passes to the quotient. Left-invariant LCK structures on nilmanifolds are Vaisman.
The authors expect the result without the assumption of left (or right) invariance, which leads to
Conjecture 2.

Reading used here.
* **Nilmanifold:** M = Γ\G, G a connected, simply connected nilpotent Lie group, Γ a cocompact
  discrete subgroup (lattice). Left-invariant tensors on G descend to M, because Γ acts on the left.
* **LCK:** a complex structure J on M (arbitrary, not necessarily left-invariant) and a Hermitian
  metric with fundamental form ω such that dω = θ∧ω with dθ = 0. Complex dimension n ≥ 2.
  "Non-toral" in Theorem 2.21 corresponds to **strict** LCK, [θ] ≠ 0 in H¹(M, ℝ). If [θ] = 0 then
  e^{−f}ω is Kähler, and M is a torus *(cited: Hasegawa, a compact nilmanifold with a Kähler
  structure is diffeomorphic to a torus)*. Tori must be excluded, because they are Kähler.
* **Conclusion:** let H(k) be the Heisenberg group of dimension 2k+1, N := H(n−1) × ℝ, and n its Lie
  algebra h_{2n−1} ⊕ ℝ. Let J_st be the left-invariant complex structure with J_st X_k = Y_k and
  J_st T = Z, where [X_k, Y_k] = Z and T spans the ℝ factor (this is "J₀" of the source).
  - (C) **smooth form:** G ≅ N, so M has a finite cover diffeomorphic to (Γ_H\H(n−1)) × S¹.
  - (C⁺) **complex form:** in addition, J is biholomorphic to the structure induced by J_st.

Note: J_st is not a product complex structure, because both factors are odd-dimensional. So
"product" in the conjecture can only mean a product of manifolds that carries J₀.

**Precise conjecture.** If a compact nilmanifold Γ\G with complex structure J carries an LCK metric
with [θ] ≠ 0, then (C) holds (and (C⁺) holds in the strong form).

## 1. Results

**Theorem A (left-invariant J, arbitrary LCK metric).** Let M = Γ\G be a compact nilmanifold with a
left-invariant complex structure J, n = dim_ℂ M ≥ 2. Let ω be **any** LCK metric on (M, J), with
Lee form θ.
1. There are a left-invariant closed 1-form θ₀ and a function f with θ = θ₀ + df. The
   **symmetrisation** ω₀ := μ(e^{−f}ω) (§2) is a left-invariant LCK metric on (M, J) with Lee
   form θ₀.
2. If [θ] = 0, then g is abelian and (M, J) is a complex torus.
3. If [θ] ≠ 0, then (g, J) ≅ (h_{2n−1} ⊕ ℝ, J_st) as Lie algebras with complex structure. The Lee
   vector of ω₀ is central and ω₀ is Vaisman. (M, J) is biholomorphic to Γ'\(N, J_st) for a lattice
   Γ' ⊂ N. M has a finite cover (Γ_H\H(n−1)) × S¹ (Lemma D), on which J is a left-invariant complex
   structure isomorphic to J_st by a Lie group automorphism. If the line ℝ·J[g, g] of the centre is
   Γ-rational, the cover can be chosen biholomorphic to (Γ_H × ℤ)\(N, J_st) in exact product form
   (Remark D′).

So (C) and (C⁺) hold for every left-invariant J, whatever the metric. The proof is complete. It
uses only Mal'cev's extension theorem (or Nomizu's theorem) for H¹, and two textbook Ricci-curvature
formulas in Lemma K. Theorem 2.21 is *not* used. Theorem A re-proves it in the form needed here, and
extends it to non-invariant metrics through the symmetrisation μ.

**Theorem B (complex surfaces, arbitrary J).** Let M⁴ = Γ\G carry any complex structure J and an LCK
metric with [θ] ≠ 0. Then G ≅ H(1) × ℝ, so (C) holds. Using a cited classification, (M, J) is a
primary Kodaira surface, and (C⁺) also holds. The proof uses cited surface theory (§5).

**Lemma C (Morse–Novikov vanishing; any J).** On a compact nilmanifold, let θ be a closed 1-form
with [θ] ≠ 0. Then the complex (Ω*(M), d_θ = d − θ∧) is acyclic. So every LCK form with [θ] ≠ 0 is
d_θ-exact, for every complex structure. The proof is complete. This is a necessary condition, and
Vaisman metrics also satisfy it. It is **not** an obstruction.

**Lemma D (covering).** Every lattice Γ ⊂ N = H(k) × ℝ contains a finite-index subgroup Γ₁ × Γ₂.
Here Γ₁ is a lattice in a closed subgroup isomorphic to H(k), and Γ₂ ≅ ℤ lies in a central
one-parameter subgroup with N = H' × ℝ'. So Γ\N is finitely covered by (Γ₁\H(k)) × S¹.

**What is still open.** **GAP 1:** a complex structure J on Γ\G, complex dimension ≥ 3, that is not
left-invariant (for any choice of lattice identification) and carries a strict LCK metric. Here
nothing is proved about G. **GAP 2:** a special case of GAP 1 is G abelian. Here the open question
is whether an exotic (non-Kähler) complex structure on T^{2n}, n ≥ 3, can carry a strict LCK
metric. If one exists, the conjecture is false in that case. See §6.

## 2. Symmetrisation (proof of Theorem A.1)

Setting. G is nilpotent, hence unimodular. A Haar measure is bi-invariant and descends to a
probability measure ν on M = Γ\G. G acts on M **on the right**: R_g(Γx) = Γxg is well defined,
because left and right multiplication commute. ν is R_g-invariant. Every X ∈ g (a left-invariant
vector field on G) descends to a nowhere-zero vector field on M. Its flow is R_{exp tX}, because on
G the flow of a left-invariant field is x ↦ x·exp(tX). **The R_g are not J-holomorphic in general**
(J is left-invariant, not right-invariant). So we do not average over a group action. We average
coefficients.

Definition. Fix a basis e_1, …, e_m of g and its dual basis e^1, …, e^m. These are global frames on
M. For a k-form α on M put

  μ(α)(X_1, …, X_k) := ∫_M α(X_1, …, X_k) dν   for X_i ∈ g.

Equivalently, μ(Σ f_I e^I) = Σ (∫ f_I dν) e^I. The definition does not depend on the frame. μ(α) is
a left-invariant form, i.e. an element of Λ^k g*.

**Lemma 2.1.** (i) μ(α) = α if α is left-invariant. (ii) μ(β∧α) = β∧μ(α) if β is left-invariant.
(iii) μ(dα) = dμ(α).

*Proof.* (i) The coefficients are constant. (ii) β∧e^I is a constant-coefficient combination of
the e^J, so μ(Σ f_I β∧e^I) = Σ (∫f_I) β∧e^I. (iii) ν is invariant under the flow R_{exp tX}, so
∫_M X(f) dν = (d/dt)|₀ ∫ f∘R_{exp tX} dν = 0 for every X ∈ g and every smooth f. Now
d(f e^I) = df∧e^I + f de^I with df = Σ_j X_j(f) e^j, where X_j = e_j, and de^I is left-invariant. So
μ(d(f e^I)) = Σ_j (∫X_j f) e^j∧e^I + (∫f) de^I = (∫f) de^I = d((∫f) e^I). Then use linearity. ∎

**Lemma 2.2 (invariant Lee representative).** Every closed 1-form θ on M is θ₀ + df with θ₀ ∈ g*,
dθ₀ = 0.

*Proof.* Lift θ to G, which is simply connected: θ̃ = dF. For γ ∈ Γ, F(γx) − F(x) =: c(γ) is
constant, and c: Γ → ℝ is a homomorphism. *(cited: Mal'cev — a homomorphism from a lattice of a
simply connected nilpotent Lie group into ℝ extends uniquely to a continuous homomorphism φ: G → ℝ;
equivalently, Nomizu's theorem H¹(M) ≅ H¹(g).)* Then dφ is left-invariant and closed, because
φ(gx) = φ(g) + φ(x). F − φ is Γ-invariant, so it descends to a function f, and θ = dφ + df. ∎

*Proof of Theorem A.1.* Put ω' := e^{−f}ω. Then dω' = (θ − df)∧ω' = θ₀∧ω', so ω' is LCK with
invariant Lee form θ₀. Put ω₀ := μ(ω'). By Lemma 2.1, dω₀ = μ(dω') = μ(θ₀∧ω') = θ₀∧ω₀. J maps
left-invariant fields to left-invariant fields. So for X, Y ∈ g,
ω₀(JX, JY) = ∫ω'(JX, JY) dν = ∫ω'(X, Y) dν = ω₀(X, Y). For X ∈ g∖0, X is nowhere zero on M, so
ω'(X, JX) > 0 pointwise. Hence ω₀(X, JX) = ∫ω'(X, JX) dν > 0. So ω₀ is a left-invariant
J-Hermitian positive (1,1)-form with dω₀ = θ₀∧ω₀, dθ₀ = 0. Since n ≥ 2, ω₀∧· is injective on
1-forms, so θ₀ is its Lee form, and [θ₀] = [θ]. Finally θ₀ = 0 iff [θ] = 0: if θ₀ = dh, then
θ₀ = μ(θ₀) = μ(dh) = dμ(h) = 0, because μ(h) is a constant. ∎

Remark. Only unimodularity and an invariant Lee representative were used. So Theorem A.1 holds for
every Γ\G with left-invariant J whose Lee class has an invariant representative.

## 3. The invariant problem on a nilpotent Lie algebra (proof of Theorem A.2–3)

From now on g is nilpotent, with integrable J, a J-Hermitian inner product g, ω := g(J·, ·), and
dω = θ∧ω, dθ = 0. Conventions: dα(X, Y) = −α([X, Y]); for 2-forms
dβ(X, Y, Z) = −β([X,Y],Z) + β([X,Z],Y) − β([Y,Z],X). ψ(X) := tr(J∘ad_X).

**Lemma K (nilpotent Kähler Lie algebras are abelian).** If θ = 0 (so the structure is Kähler),
g is abelian.

*Proof.* Use two textbook facts *(cited: Besse, Einstein manifolds 7.38; Kobayashi–Nomizu IX)*.
(a) For a left-invariant metric on a nilpotent Lie algebra (unimodular, Killing form zero),
Ric(X, X) = −½ Σ_i |[X, e_i]|² + ¼ Σ_{i,j} g([e_i, e_j], X)².
(b) For a Kähler metric, Ric(JX, JY) = Ric(X, Y).
Suppose g is not abelian. Take Z ≠ 0 in the last non-zero term of the lower central series. Then
Z ∈ z ∩ [g, g]. Since ι_Zω is a closed invariant 1-form (L_Zω = 0 and dω = 0), it vanishes on
[g, g]. So JZ ⊥ [g, g], and the second sum in (a) vanishes for X = JZ, giving
Ric(JZ, JZ) = −½ Σ|[JZ, e_i]|² ≤ 0. For X = Z the first sum vanishes, giving
Ric(Z, Z) = ¼ Σ g([e_i, e_j], Z)² > 0, because Z ∈ [g, g]∖0 is not orthogonal to [g, g]. This
contradicts (b). ∎ *(Equivalently cited: Benson–Gordon, Hasegawa.)*

Theorem A.2 follows: if [θ] = 0 then θ₀ = 0, ω₀ is an invariant Kähler form, and g is abelian.
(M, J) = Γ\ℝ^{2n} with invariant J is a complex torus.

**Lemma 3.1 (ψ = 0).** If g is nilpotent and J is integrable, then tr(J ad_X) = 0 for all X ∈ g.

*Proof.* g_ℂ = g^{1,0} ⊕ g^{0,1}. Both summands are subalgebras, because J is integrable. Let π be
the projection onto g^{1,0} along g^{0,1}. For W ∈ g_ℂ put τ(W) := tr_ℂ(π∘ad_W|_{g^{1,0}}), which is
ℂ-linear in W. J is block-diagonal (i on g^{1,0}, −i on g^{0,1}). So for real X,
ψ(X) = i τ(X) − i conj(τ(X)) = −2 Im τ(X). g_ℂ is nilpotent, so every ad_W is nilpotent (Engel).
For Z ∈ g^{1,0}, ad_Z preserves g^{1,0}, so π ad_Z|_{g^{1,0}} = ad_Z|_{g^{1,0}} is nilpotent and
τ(Z) = 0. For Z̄ ∈ g^{0,1}, π ad_{Z̄}|_{g^{1,0}} is the map induced by ad_{Z̄} on the quotient
g_ℂ/g^{0,1} ≅ g^{1,0}. This is well defined because ad_{Z̄} preserves g^{0,1}, and it is nilpotent,
so τ(Z̄) = 0. By linearity, τ(X) = τ(X^{1,0}) + τ(X^{0,1}) = 0. ∎

Now assume θ ≠ 0. **Block notation.** λ := |θ|, e₀ := θ^♯/λ, e₁ := Je₀, h := ker θ (an ideal
containing [g, g]), and m := span(e₀, e₁)^⊥, which is J-invariant. J₀ := J|_m, ω₀' := ω|_m. No
bracket has an e₀-component, since θ([X, Y]) = −dθ(X, Y) = 0. Write, for x, y ∈ m:

  [e₀, e₁] = D₁₁e₁ + v,  [e₀, x] = d₁(x)e₁ + Ax,  [e₁, x] = n₁(x)e₁ + Nx,  [x, y] = c(x, y)e₁ + [x, y]_m,

with v ∈ m and A, N ∈ End(m). D := ad_{e₀}|_h is a derivation of h. For L ∈ End(m),
L^± := ½(L ∓ J₀LJ₀) (J₀-linear and antilinear parts). An antilinear map has real trace 0.

**Lemma 3.2 (structure relations).**
(a) n₁(x) = g(Jv, x) and d₁(x) = g(v, x).
(b) N ∈ sp(m, ω₀'). Hence N⁺ is skew and N⁻ is symmetric.
(c) c = A·ω₀' + λω₀', where (A·β)(x, y) := β(Ax, y) + β(x, Ay).
(d) A⁻ = N⁻J₀. In particular A⁻ is symmetric.

*Proof.* Note ω(e₁, ·) = −g(e₀, ·) vanishes on h, and ω(e₀, ·) = g(e₁, ·).
(a) Evaluate dω = θ∧ω on (e₀, e₁, x). The right side is λω(e₁, x) = 0. The left side is
−ω₀'(v, x) + 0 + n₁(x). The e₁-component of N_J(e₀, x) = [e₁, J₀x] − J[e₁, x] − J[e₀, J₀x] − [e₀, x]
is n₁(J₀x) − d₁(x). So d₁(x) = g(Jv, J₀x) = g(v, x).
(b) Evaluate dω = θ∧ω on (e₁, x, y). The right side is 0. The left side is
−(ω₀'(Nx, y) + ω₀'(x, Ny)). Writing Nᵀ for the g-transpose, N ∈ sp means Nᵀ = J₀NJ₀ = −N⁺ + N⁻.
(c) Evaluate dω = θ∧ω on (e₀, x, y). The right side is λω₀'(x, y). The left side is
−(A·ω₀')(x, y) − ω([x, y], e₀) = −(A·ω₀')(x, y) + c(x, y).
(d) The m-component of N_J(e₀, x) = 0 is NJ₀ − J₀N = J₀AJ₀ + A, that is 2N⁻J₀ = 2A⁻. Then
(A⁻)ᵀ = −J₀N⁻ = N⁻J₀ = A⁻. ∎

**Lemma 3.3 (trace identity; any Lie algebra with integrable J and invariant LCK).**

  2|A⁻|² = D₁₁(ψ(e₁) − D₁₁) + ψ(v) − 2|v|².

*Proof.* ψ(e₁) = D₁₁ + tr(J₀N) and ψ(x) = g(v, x) + tr(J₀ ad^m_x) for x ∈ m, where
ad^m_x := [x, ·]_m. These are the diagonal entries of J ad in the basis (e₀, e₁, m), using
Je₁ = −e₀ and (a). Take the m-component of the derivation identity
D[e₁, x] = [De₁, x] + [e₁, Dx]:
  g(Jv, x)v + ANx = D₁₁Nx + [v, x]_m + NAx, i.e. [A, N] = D₁₁N + ad^m_v − v⊗(Jv)^♭.
Multiply by J₀ and take traces. tr(J₀ v⊗(Jv)^♭) = |v|², and tr(J₀ad^m_v) = ψ(v) − |v|². So the
right side gives D₁₁(ψ(e₁) − D₁₁) + ψ(v) − 2|v|². On the left side,
tr(J₀[A, N]) = tr([J₀, A]N) = 2tr(J₀A⁻N) = 2tr(J₀A⁻N⁻), since the N⁺ term is antilinear. By (d),
N⁻ = −A⁻J₀, so this is −2tr(J₀A⁻A⁻J₀) = 2tr((A⁻)²) = 2|A⁻|², because A⁻ is symmetric. ∎

(Numerical check: check_identity.py, check_identity.log, 10 + 10 random unimodular LCK algebras
of real dimension 4 and 6, most of them not nilpotent (ψ ≠ 0). The identity error is at most
2e−12, including cases with |A⁻|² = 0.125 and D₁₁ ≠ 0. In all samples v = 0, so the v-terms are
not tested numerically.)

**Proposition 3.4 (nilpotent ⇒ Lee field central, Heisenberg type).** If g is nilpotent and
θ ≠ 0, then:
(i) D₁₁ = 0, v = 0, A = 0, so e₀ is central;
(ii) N = 0, so e₁ is central;
(iii) [x, y] = λω₀'(x, y)e₁ for x, y ∈ m.
Hence (g, J) ≅ (h_{2n−1} ⊕ ℝ, J_st), and ω = e⁰∧e¹ + ω₀' is Vaisman.

*Proof.* (i) ψ = 0 by Lemma 3.1, so Lemma 3.3 gives 2|A⁻|² + D₁₁² + 2|v|² = 0. Hence A⁻ = 0,
D₁₁ = 0, v = 0. Now De₁ = 0, and d₁ = g(v, ·) = 0 gives D|_m = A. D is nilpotent, so A is nilpotent
and tr A = 0. Take the e₁-component of D[x, y] = [Dx, y] + [x, Dy]. The left side is
D(c(x, y)e₁ + [x, y]_m) = A[x, y]_m, with e₁-component 0. The right side has e₁-component
c(Ax, y) + c(x, Ay). So A·c = 0. With an orthonormal basis and Λβ := ½tr(BJ₀) for β with matrix B, a J₀-linear A satisfies
Λ(A·β) = tr(B S J₀), where S is the symmetric part of A. By (c), the matrix of c is
−2J₀S − λJ₀. So 0 = Λ(A·c) = 2|S|² + λ tr A = 2|S|². Thus A is skew and nilpotent, so A = 0.
Therefore D = 0. Together with [e₀, e₀] = 0, e₀ is central.
(ii) With A = 0, Lemma 3.2(d) gives N⁻ = 0. By (b), N = N⁺ is skew. ad_{e₁} maps g into h. On
h = ℝe₁ ⊕ m it is block-triangular, with diagonal blocks 0 and N, and it is nilpotent, so N is
nilpotent. Skew and nilpotent gives N = 0. With n₁ = g(Jv, ·) = 0 and [e₁, e₀] = −v = 0, e₁ is
central.
(iii) c = λω₀' by (c). The quotient q := g/span(e₀, e₁) is (m, [·,·]_m), a nilpotent Lie algebra.
J₀ is integrable on q: N_{J₀}^q is the m-component of N_J, because J preserves span(e₀, e₁). ω₀' is
closed on q: dω = θ∧ω on (x, y, z) ∈ m³, and ω([x, y], z) = ω₀'([x, y]_m, z). By Lemma K, q is
abelian.
Model. Take a unitary basis x_k, J₀x_k (k = 1, …, n−1) of m and put X_k := x_k, Y_k := J₀x_k,
Z := λe₁, T := λe₀. Then [X_k, Y_k] = λω₀'(x_k, J₀x_k)e₁ = Z, all other brackets vanish,
J X_k = Y_k and J T = Z. Vaisman: for a left-invariant metric,
∇_X U = ½([X, U] − ad_Xᵀ U − ad_Uᵀ X). Here [X, U] = 0 and ad_U = 0 since U = λe₀ is central, and
g(ad_Xᵀ U, Y) = θ([X, Y]) = 0. So ∇U = 0, i.e. ∇θ = 0. ∎
(Exact check of the model in complex dimensions 2, 3, 4: check_model.py, check_model.log.)

*Proof of Theorem A.3.* Theorem A.1 and Proposition 3.4 give a Lie algebra isomorphism
(g, J) → (n, J_st). It integrates to an isomorphism Φ: G → N. Φ(Γ) is a lattice, and Φ induces a
biholomorphism Γ\(G, J) → Φ(Γ)\(N, J_st). The covering statement is Lemma D. ∎

## 4. Lemma D and Remark D′ (the "up to covering" clause)

*Proof of Lemma D.* Mal'cev theory *(cited: Raghunathan, Discrete subgroups of Lie groups, Ch. II)*:
log Γ spans a ℚ-structure n_ℚ. The centre z and [n, n] are rational. For a rational ideal s,
Γ ∩ exp s is a lattice in exp s. Here [n, n] = ℝZ and z = span(Z, T). Choose a rational line
L ⊂ z with L ≠ ℝZ. Choose a rational hyperplane V ⊃ [n, n] with L ⊄ V; this is possible because
the image of L in n_ℚ/[n, n]_ℚ is non-zero. V is an ideal and L is central, so n = V ⊕ L as Lie
algebras and N = exp V × exp L. Let σ: Λ²(n/ℝZ) → ℝ be the bracket form, [a, b] = σ(a, b)Z. Its
radical is z/ℝZ, which is the image of L. V/ℝZ is a complement of the radical, so σ|_{V/ℝZ} is
non-degenerate and V ≅ h_{2k+1}. Γ₁ := Γ ∩ exp V and Γ₂ := Γ ∩ exp L are lattices, so Γ₁ × Γ₂ is a
lattice of N contained in Γ. Hence it has finite index (covolumes are proportional to the index).
Then (Γ₁ × Γ₂)\N = (Γ₁\exp V) × (Γ₂\L) ≅ (Γ₁\H(k)) × S¹. ∎

**Remark D′ (Sawai's "passes to the quotient" question).** Holomorphic Lie automorphisms of
(n, J_st) preserve [n, n] = ℝZ and therefore ℝJZ = ℝT. Conversely, suppose ℝT is Γ-rational. Take
L = ℝT and any rational V as above. V is the graph {x + a(x)T : x ∈ D} ⊕ ℝZ, where D = span(X_k, Y_k)
and a ∈ D*. Then
ψ(x) = x + a(Jx)Z − a(x)T on D, with ψ(Z) = Z and ψ(T) = T,
is a Lie automorphism with ψJ_st = J_stψ and ψ(V) = D ⊕ ℝZ = h_{2k+1}. So the finite cover is
biholomorphic to (Γ_H × ℤ)\(N, J_st), with the standard product splitting. If ℝT is not rational,
for example for Γ = Γ_H × ℤ(T + √2 Z), no Lie automorphism does this. Whether a non-algebraic
biholomorphism exists is **not decided here**. In dimension 4 it could be tested on the elliptic fibre
given by the centre (the lattice ⟨1, √2 − i⟩ in that example, with z ≅ ℂ via Z ↦ 1). This affects only the exact product form,
not (C) or (C⁺).

## 5. Complex surfaces (proof of Theorem B)

Nilpotent Lie algebras of dimension 4 are ℝ⁴, h₃ ⊕ ℝ and the filiform n₄ *(cited: standard
classification)*. By Lemma 2.2, b₁(M) = dim(g/[g, g]), which is 4, 3, 2 respectively. G is
determined by Γ = π₁(M) (Mal'cev). The following are cited: a compact complex surface with even b₁
is Kähler *(cited: Kodaira, Miyaoka, Siu)*; a compact nilmanifold with a Kähler structure is a torus
*(cited: Hasegawa)*. So n₄-nilmanifolds carry no complex structure. On T⁴ every complex structure is
Kähler, and every LCK metric on a compact Kähler manifold is globally conformally Kähler, [θ] = 0
*(cited: Vaisman)*. So [θ] ≠ 0 forces G = H(1) × ℝ, and Lemma D gives (C). For (C⁺): a surface
with b₁ = 3, χ = 0 and nilpotent non-abelian π₁ is a primary Kodaira surface *(cited:
Enriques–Kodaira classification; class VII has b₁ = 1, and properly elliptic surfaces have
non-nilpotent π₁)*. Primary Kodaira surfaces are nilmanifolds Γ\(H(1) × ℝ) with left-invariant
complex structure *(cited: Hasegawa)*. Theorem A then gives J ≅ J_st. ∎ Only (C) uses no surface
classification beyond the Kähler criterion.

## 6. Lemma C, and the open case

*Proof of Lemma C.* By Lemma 2.2, θ = θ₀ + df, and d_θ = e^{f}∘d_{θ₀}∘e^{−f}, so we may take θ = θ₀
left-invariant and non-zero. Pick X ∈ g with θ₀(X) = 1, and let φ_t = R_{exp tX} be its flow on M.
Cartan's formula and ι_X(θ₀∧α) = α − θ₀∧ι_Xα give K := d_θι_X + ι_Xd_θ = L_X − 1. Since
φ_t^*θ₀ = θ₀∘Ad(exp(−tX)) = θ₀ (θ₀ vanishes on [g, g]), φ_t^* commutes with d_θ. In the
left-invariant frame, φ_t^* acts on coefficients by Ad(exp(−tX)) = exp(−t ad_X), which is polynomial
in t, and on frame derivatives by the same operator. So ‖φ_t^*β‖_{C^k} ≤ C_k(1 + t)^{p}‖β‖_{C^k}.
Hence Rβ := −∫₀^∞ e^{−t} φ_t^*β dt converges in C^∞. It commutes with d_θ and satisfies
(L_X − 1)Rβ = β (differentiate under the integral). If d_θα = 0, put β := Rα. Then d_θβ = 0 and
α = Kβ = d_θ(ι_Xβ). ∎

**GAP 1 (open; the substance of the conjecture).** A complex structure J on Γ\G, complex dimension
n ≥ 3, that is not biholomorphic to a left-invariant one, with a strict LCK metric. What fails:
* Symmetrisation: μ(ω) is defined, but it is J-Hermitian only when J maps g to g. For non-invariant
  J, μ(ω) has no reason to be of type (1,1) for any invariant complex structure.
* There is no right-invariant substitute: the right action is not holomorphic, and the
  holomorphic automorphism group of (M, J) is unknown in general.
* Lemma C (d_θ-exactness) holds for every J, so it gives no constraint.
* Albanese and central-series 1-forms: for non-invariant J, the invariant closed 1-forms (H¹(g)) need
  not be of type (1,0) + (0,1) in any useful way. No holomorphic 1-form is guaranteed.
* Minimal Kähler cover: it is Γ₀\G with Γ₀ = ker(periods of θ₀). This is a non-compact quotient on
  which Γ/Γ₀ ≅ ℤ^r acts by homotheties. It does not obviously restrict J.

The conjecture in GAP 1 is equivalent to the following: for every non-toral compact nilmanifold
with a strict LCK complex structure J, the group G is H(n−1) × ℝ. By Theorem A it would suffice to
show that such J are biholomorphic to left-invariant ones. **Whether every complex structure on a
nilmanifold is biholomorphic to a left-invariant one is not known to this work. No search was
made.**

**GAP 2 (part of GAP 1).** For G = ℝ^{2n}, n ≥ 3, the conjecture requires that no complex structure
on T^{2n} carries a strict LCK metric. This holds for invariant J (Theorem A.2) and for n = 2
(Theorem B). It is open here for exotic, non-Kähler complex structures on T^{2n}, if such
structures exist.

## Handoff

* **Goal:** settle Ugarte's conjecture (Conjecture 2 of arXiv:1002.3473) as far as possible.
* **Assumptions:** nilmanifold Γ\G as in §0; LCK means strict ([θ] ≠ 0); complex dimension ≥ 2.
* **Result:** Partial. Theorem A gives (C) and (C⁺) for left-invariant J and any LCK metric, with a
  complete proof. Theorem B gives complex dimension 2 for any J (cited surface theory). Lemma C
  gives Morse–Novikov vanishing for any J. Lemma D and Remark D′ treat the covering. Open: GAP 1
  (non-invariant J, n ≥ 3) and GAP 2 (exotic tori).
* **Failed attempts:** averaging for non-invariant J; use of Lemma C as an obstruction (Vaisman
  metrics satisfy it); the quotient-level product form when ℝ·J[n, n] is irrational (Remark D′,
  undecided).
* **Evidence:** check_model.py / check_model.log (exact sympy check of the model in complex
  dimensions 2–4: Jacobi, integrability, LCK, ψ = 0, nilpotent, Lee field central).
  check_identity.py / check_identity.log (Lemma 3.3 and the key identity on random unimodular LCK
  algebras, real dimensions 4 and 6; max error 2e−12; v = 0 in every sample).
* **Replay:** `python3 -I check_model.py`;
  same interpreter with `check_identity.py`.
* **Next test:** (1) an independent second check pass on §3, especially Lemma 3.3 and Proposition 3.4(i).
  (2) For GAP 1, test whether a strict LCK metric forces holomorphy of the right action of the
  centre (z acts on the right by commuting flows). If the central flows were J-holomorphic, μ over
  the central torus could be combined with an inductive quotient by the centre.


## Additions after a second check

* The trace identity of Lemma 3.3 was re-derived independently and tested on LCK Lie algebras with
  v ≠ 0 (they exist in dimension 4): errors ≤ 4e−16.
* **Remark D′, complex dimension 2:** the undecided case is negative. For the example with elliptic
  fibre lattice ⟨1, √2 − i⟩, which is not isogenous to a curve with a purely imaginary period, no
  finite cover is biholomorphic to the exact product form. So the conjecture holds for invariant J in the form "G ≅ H × ℝ and a finite cover
  is diffeomorphic to (Γ_H\H) × S¹", not in general as a biholomorphic product with J_st.
* **Theorem B:** minimality of the surface: M is aspherical (or χ(M) = 0), so it contains no
  (−1)-curve.
