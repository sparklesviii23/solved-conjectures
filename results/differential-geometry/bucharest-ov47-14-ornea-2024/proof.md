# Ornea–Verbitsky, Question 47.14: finite free quotients of LCK manifolds

Source: Ornea–Verbitsky, *Principles of LCK geometry*, arXiv 2208.07188, version 6.0
(text in `papers/2208.07188.txt`). Question 47.14 is at line 33673; Exercises 29.24 and 29.25 are at lines 23576–23590.
No literature search was done. Everything below is an argument written here, or a result cited from the book with its number.

Replay: none. There is no computation. The certificate is the proof below.

Verdict: **PARTIAL.**
- The answer is **yes for every compact complex surface**. This case is new as far as the book records it: it covers class VII surfaces such as Kato surfaces, which need not have a potential.
- In every complex dimension the answer is yes when b1(M) = 1, provided condition (★) below holds.
- In every dimension the answer is yes when the Lee set contains a nonempty G-invariant convex subset. This covers potential, Vaisman and OT(s,1) manifolds.
- The general case in complex dimension ≥ 3 remains open. Gaps and the necessary shape of any counterexample are listed at the end.

## 0. Question and conventions

Question 47.14 asks the following. Let G be a finite group acting freely and holomorphically on a compact LCK manifold M. Does M/G admit an LCK structure, without assuming that G preserves the Lee class?

Conventions:
- An LCK structure is a Hermitian form ω with dω = θ ∧ ω and dθ = 0. The class [θ] ∈ V := H^1(M,R) is its Lee class.
- Kähler forms are included, with θ = 0. Vaisman's theorem (book Thm 4.28) says that a compact LCK manifold with [θ] = 0 is of Kähler type. If M is Kähler, M/G is Kähler, so "LCK" here cannot mean "strict LCK" when M is Kähler.
- 𝓛(M) ⊂ V is the set of Lee classes of all LCK structures on M.
- I is the complex structure acting on forms. I commutes with pull-back by holomorphic maps. On top-degree forms, I acts trivially.

**Fact 0 (𝓛 is G-invariant).** Let g be a biholomorphism and (ω, θ) an LCK structure. Then g*ω is Hermitian and d(g*ω) = g*θ ∧ g*ω. So g*𝓛(M) = 𝓛(M).

## 1. Reduction (rigorous)

**Proposition 1.** M/G admits an LCK structure ⇔ 𝓛(M) ∩ V^G ≠ ∅.

*Proof.*

(⇒) Let π: M → M/G be the covering, and (ω', θ') an LCK structure on M/G. Then (π*ω', π*θ') is an LCK structure on M, and π*θ' is G-invariant.

(⇐) This is book Ex. 29.24.
1. Let (ω, θ) be LCK on M with [θ] ∈ V^G.
2. For each g ∈ G, write g*θ = θ + d f_g. Put f := |G|^{-1} Σ_g f_g. Then θ_G := |G|^{-1} Σ_g g*θ = θ + df.
3. The form ω1 := e^f ω satisfies dω1 = (θ + df) ∧ ω1 = θ_G ∧ ω1.
4. θ_G is G-invariant. So each g*ω1 is a Hermitian form with d(g*ω1) = θ_G ∧ g*ω1.
5. For a fixed θ_G, the solutions of dω = θ_G ∧ ω form a linear space. Its Hermitian elements form a convex cone. Hence ω_G := |G|^{-1} Σ_g g*ω1 is a G-invariant LCK form with Lee form θ_G.
6. Since G acts freely, (ω_G, θ_G) descends to M/G. ∎

**Corollary 2 (convex sub-sets).** Suppose some nonempty, convex, G-invariant subset C ⊂ 𝓛(M) exists. Then M/G is LCK.

*Proof.* Take c ∈ C. The average |G|^{-1} Σ g*c lies in C ∩ V^G. ∎

Corollary 2 applies in these cases:
- **M of Kähler type.** Take C = {0}.
- **M Vaisman.** 𝓛(M) is an open half-space (book Thm 29.11, all dimensions).
- **M LCK with potential, dim_C M ≥ 3.** Let C be the set of Lee classes of LCK structures *with potential*. It is a half-space (book Thm 29.13). It is G-invariant because g* of a potential structure is again a potential structure. This recovers book Ex. 29.25.
- **M an OT manifold of type (s,1).** 𝓛(M) is a single point (book Thm 45.7: "at most one", and M is LCK).
- **M an Inoue surface S^0.** 𝓛(M) is a single point (book p. 465, citing [AD2], [Ot3]).

A one-point set is automatically G-invariant, by Fact 0.

This kills the "OT with Galois symmetry" idea from the task (see §5).

## 2. The Gauduchon degree of a class in H^1

Let n = dim_C M, and let a be a closed real 1-form.
- d(Ia) is an exact real (1,1)-form. To see this, write a = a^{1,0} + a^{0,1}. Closedness gives ∂a^{1,0} = 0, ∂̄a^{0,1} = 0 and ∂̄a^{1,0} = −∂a^{0,1}. Then d(Ia) = ±2i ∂̄a^{1,0}.
- Replacing a by a + du changes d(Ia) by ±dd^c u.
- If a = Re α with α a closed holomorphic 1-form, then Ia = ∓Im α is closed, so d(Ia) = 0.

A *Gauduchon form* is a strictly positive (n−1,n−1)-form Ω with dd^c Ω = 0. Equivalently, Ω = ω0^{n−1} for a Gauduchon metric ω0; Michelsohn's (n−1)-st root of a strictly positive (n−1,n−1)-form gives this. The Gauduchon forms make up a **convex** cone 𝒢: the condition is linear, and positivity is convex.

**Definition.** For Ω ∈ 𝒢 and a ∈ V, put deg_Ω(a) := ∫_M d(Ia) ∧ Ω.

Properties:
- deg_Ω is well defined on classes, because ∫ dd^c u ∧ Ω = ∫ u dd^c Ω = 0.
- deg_Ω is linear in a and linear in Ω.
- By Stokes, deg_Ω(a) = ∫ Ia ∧ dΩ = ±∫ a ∧ d^cΩ. Here d^cΩ is closed. So deg_Ω ≡ 0 on V ⇔ [d^cΩ] = 0 in H^{2n−1}(M,R), by Poincaré duality.

**Lemma 3 (Lee classes have positive degree for their own Gauduchon metric).**
- Statement: let (ω, θ) be LCK and non-Kähler, ω0 = e^f ω its Gauduchon representative, and Ω_ω := ω0^{n−1}. Then ε · deg_{Ω_ω}([θ]) > 0, for a sign ε = ±1 that depends only on the sign convention for I.
- Proof: ω0 is LCK with Lee form θ0 = θ + df. So d(ω0^{n−1}) = (n−1) θ0 ∧ ω0^{n−1}. This gives deg_{Ω_ω}(θ0) = (n−1) ∫ Iθ0 ∧ θ0 ∧ ω0^{n−1}.
- Pointwise, Iθ0 ∧ θ0 ∧ ω0^{n−1} = ε (n−1)! |θ0|^2 dvol. To check this, use U(n)-invariance and test on θ = dx_1, ω = Σ dx_j ∧ dy_j.
- θ0 is not identically zero; otherwise ω0 would be Kähler. ∎

**Lemma 4 (g-equivariance).** Let g be a biholomorphism. Then deg_Ω(g*a) = deg_{(g^{-1})*Ω}(a).

*Proof.* g preserves orientation and commutes with I. So ∫ d(I g*a) ∧ Ω = ∫ g*(d(Ia) ∧ (g^{-1})*Ω) = ∫ d(Ia) ∧ (g^{-1})*Ω. ∎

## 3. Surfaces: complete positive answer

Let n = 2. Then 𝒢 = {Hermitian ω0 : dd^c ω0 = 0}, and deg_ω(a) = ∫ d(Ia) ∧ ω.

**Lemma 5 (book Thm 25.11, Step 2, reproved).**
- Statement: let ω be a Gauduchon metric on a compact surface, and α a d-exact real (1,1)-form with ∫ α ∧ ω = 0. Then α = dd^c f for some function f.
- Step 1: D f := dd^c f ∧ ω is elliptic of index 0. Its kernel is the constants, by the Hopf maximum principle. Also ∫ D f = ∫ f dd^c ω = 0. Hence im D = {κ : ∫κ = 0}.
- Step 2: solve D f = α ∧ ω. Then α' := α − dd^c f is ω-primitive, so α' ∧ α' = −|α'|^2 dvol.
- Step 3: α' is exact, so 0 = ∫ α' ∧ α' = −‖α'‖^2. Hence α' = 0. ∎

**Proposition 6 (the Lee half-space of a non-Kähler surface).** Let M be a compact non-Kähler LCK surface. Then there is a nonzero linear form λ: V → R with three properties:
- (a) λ(θ) > 0 for every θ ∈ 𝓛(M);
- (b) λ is unique up to a positive factor, and deg_ω = c_ω λ with c_ω > 0 for every Gauduchon ω;
- (c) λ ∘ g* = λ for every biholomorphism g of finite order.

*Proof.*

Step 1 (one kernel for every ω).
- Let Φ(a) := [d(Ia)] ∈ H^{1,1}_BC(M,R). Its image consists of BC-classes of exact forms.
- By Lemma 5, for every Gauduchon ω: deg_ω(a) = 0 ⇔ Φ(a) = 0.
- So K := ker deg_ω = ker Φ does not depend on ω.

Step 2 (K has codimension 1).
- Lemma 5 also shows that two classes in Φ(V) are proportional. Indeed, x − t y has degree 0 for a suitable t, hence vanishes.
- So dim Φ(V) ≤ 1. Lemma 3 shows Φ ≠ 0. Hence V/K ≅ R.

Step 3 (constant sign).
- Fix a ∉ K. The function ω ↦ deg_ω(a) is linear on the convex, hence connected, cone 𝒢. It never vanishes, so its sign is constant.
- Choose λ spanning (V/K)* with ε λ(a) of the sign of deg_ω(a). Then deg_ω = c_ω λ with c_ω > 0. This is (b).

Step 4 (property (a)). For θ ∈ 𝓛(M), Lemma 3 gives ε deg_{ω0}(θ) > 0, so λ(θ) > 0 (after fixing ε once).

Step 5 (property (c)).
- By Lemma 4, c_ω λ(g*a) = deg_ω(g*a) = deg_{(g^{-1})*ω}(a) = c' λ(a), with c' > 0.
- So λ ∘ g* = c λ with c > 0.
- If g^m = 1, then c^m = 1, hence c = 1. ∎

Remark. Proposition 6 uses neither Lamari's current (Thm 25.3) nor the classification.

**Proposition 7.** Let M be a compact non-Kähler LCK surface with b1(M) = 1. Every finite group G of biholomorphisms acts trivially on H^1(M,R). Hence, if G also acts freely, M/G is LCK.

*Proof.*
1. V = R, and λ ≠ 0 is an isomorphism V → R.
2. By Prop. 6(c), λ(g*a) = λ(a). Hence g* = id.
3. So 𝓛(M) ⊂ V = V^G, and Prop. 1 applies. ∎

In particular, no finite free holomorphic group on a Hopf, Inoue or Kato surface can reverse the Lee class. The "b1 = 1 involution" route to a counterexample is therefore dead for surfaces.

**Theorem 8 (answer for surfaces).** Let M be a compact complex surface admitting an LCK structure, and G a finite group acting freely and holomorphically. Then M/G admits an LCK structure.

*Proof.* There are three cases.
- **M Kähler.** Then M/G is Kähler (average a Kähler form).
- **M non-Kähler, b1(M) = 1.** Use Proposition 7.
- **M non-Kähler, b1(M) ≥ 3** (b1 is odd for non-Kähler surfaces: book Thm 25.1).
  1. By the Kodaira–Enriques classification [BHPV], surfaces with κ = −∞ are rational, ruled (Kähler), or of class VII (b1 = 1). So κ(M) ≥ 0.
  2. Kodaira dimension is invariant under finite unramified covers. So κ(M/G) = κ(M) ≥ 0, and M/G is not of class VII.
  3. M/G is non-Kähler: a Kähler form on M/G would pull back to a Kähler form on M.
  4. By book Thm 25.6, M/G admits an LCK structure. That theorem combines the following: minimal non-Kähler surfaces outside class VII are elliptic; these are Vaisman (Belgun, Thm 24.39); blow-ups of LCK surfaces at points are LCK (Tricerri/Vuletescu, Thm 37.16). ∎

## 4. Any dimension, b1 = 1

**Condition (★).** No Gauduchon metric ω0 on M has [d^c(ω0^{n−1})] = 0 in H^{2n−1}(M,R). Equivalently, deg_Ω ≢ 0 on V for every Ω ∈ 𝒢.

**Theorem 9.** Let M be a compact LCK manifold of any dimension with b1(M) = 1 that satisfies (★), and G finite acting freely and holomorphically. Then G acts trivially on H^1(M,R), and M/G is LCK.

*Proof.*
1. Each g* preserves the image of H^1(M,Z) ≅ Z in V = R, so g* = ±1.
2. Suppose g* = −1. Let ω be a non-Kähler LCK form with Lee class θ. (If M is Kähler there is nothing to prove.)
3. Then g*ω is LCK with Lee class −θ.
4. By Lemma 3: ε deg_{Ω_ω}(θ) > 0 and ε deg_{Ω_{g*ω}}(−θ) > 0.
5. The path Ω_t = (1−t) Ω_ω + t Ω_{g*ω} stays in 𝒢, and t ↦ deg_{Ω_t}(θ) is affine and changes sign. So it vanishes at some t.
6. Since V = Rθ, deg_{Ω_t} ≡ 0 on V. This contradicts (★).
7. Hence G acts trivially on V, and Prop. 1 applies. ∎

**Corollary 10 (unconditional, b1 = 1).** If b1(M) = 1, the answer is yes whenever |G| is odd, and more generally whenever no element of G acts by −1 on H^1.

Condition (★) holds for:
- surfaces (Lemma 5 / Prop. 6);
- any M on which some θ has ε deg_Ω(θ) > 0 for all Ω ∈ 𝒢. This holds, for example, when d(Iθ) is cohomologous, modulo dd^c, to a semipositive form that is nonzero.

A Hahn–Banach argument (Harvey–Lawson style, with positive dd^c-closed (n−1,n−1)-currents) should show the following: if ε deg_T(θ) > 0 for all such nonzero currents T, then d(Iθ) + dd^c u > 0 for some u. Then e^{tψ} would be an automorphic Kähler potential, and M would be LCK with potential. This is not written out here and is not used.

## 5. Failed or closed routes

- **OT manifolds with Galois symmetry permuting real places.** This fails. By Thm 45.7, 𝓛(X(K,U)) is one point, the class of d log Π v_k. Its homothety character is χ(u) = Π σ_i(u) = |σ_{s+1}(u)|^{-2}. This class is symmetric under permutations of the real places, and a holomorphic field automorphism must fix the unique complex place. In any case, a one-point 𝓛 is G-fixed by Fact 0.
- **b1 = 1 with g* = −1 (Hopf, Inoue S^0, Kato).** This is impossible on surfaces (Prop. 7). On Hopf manifolds of any dimension it is directly impossible: a lift g̃ extends over 0 by Hartogs and would conjugate the contraction A to A^{-1}. In dimension ≥ 3 it requires (★) to fail.
- **Products X × K with K Kähler, and blow-ups of G-orbits.** These give nothing new. A blow-up of M along a free G-orbit has quotient equal to a blow-up of M/G, which is LCK when M/G is (Thm 37.16).

## 6. Gaps: what a counterexample must look like

A counterexample (M, G) would need all of the following:
1. dim_C M ≥ 3.
2. M is not Vaisman, not LCK with potential, not OT(s,1), and not of Kähler type.
3. 𝓛(M) has no nonempty G-invariant convex subset. In particular 𝓛(M) is not convex, and no example of a non-convex Lee set is known: the book lists only half-spaces and points.
4. Either b1(M) ≥ 2 with G acting nontrivially on H^1, or b1(M) = 1 with some g* = −1 together with a Gauduchon metric whose (n−1)-power has d^c-exact differential, i.e. (★) fails.
5. In the strongest form, b1(M/G) = 0 (V^G = 0). Then M/G is certainly not LCK, since an LCK metric with b1 = 0 is globally conformally Kähler, while M/G is non-Kähler.

Open items:
- Prove (★) for all compact non-Kähler LCK manifolds. This would settle b1 = 1 in all dimensions.
- Show that 𝓛(M) + Re H^{1,0}_d(M) ⊂ 𝓛(M) and that λ-type functionals are G-invariant in higher dimension. Together these would settle every case where V/Re H^{1,0}_d is 1-dimensional.
- Find a compact LCK manifold whose 𝓛 is not convex.

Next test: compute 𝓛 and the action of Aut on H^1 for LCK OT manifolds of type (s,t) with t ≥ 2 (Dubickas–Vuletescu), and for higher-dimensional Kato manifolds. These are the only known non-potential families with possibly larger 𝓛.

## Citations used (all from the book's text)

- Thm 4.28 (Vaisman).
- Ex. 29.24 and 29.25.
- Prop. 29.3; Thm 29.11; Thm 29.13.
- Thm 25.1, 25.6, 25.11 and 25.13.
- Thm 24.39 (Belgun).
- Thm 37.16 (Tricerri, Vuletescu).
- Thm 45.7 (Istrati–Otiman).
- Book p. 465 (Inoue S^0: 𝓛 is a point).
- External standard facts:
  - Gauduchon's theorem;
  - Michelsohn's (n−1)-root of positive (n−1,n−1)-forms;
  - the Kodaira–Enriques classification [BHPV];
  - invariance of κ under finite étale covers.
