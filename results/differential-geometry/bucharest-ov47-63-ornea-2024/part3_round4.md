# OV Question 47.63, part 3, n ≥ 3: round 4

Status: **not peer reviewed**. The corrections made after the round 4 check (Lemma R3.9a, corrected Theorem R3.9, Prop. R4.3″, R4.4′, R4.7) were checked again by an independent second check. The Ornea–Verbitsky S¹-criterion is the only cited input not checked against its source.md),
corrections applied. Proof gaps are marked **GAP**; results taken
from the literature are marked *(cited)*. "OV x.y" refers to arXiv:2208.07188 v6. This file continues
part3_round3.md (and part3_round2.md, part3_higher.md, proof.md, counter.md) and uses their notation.

**Conventions (as before, made explicit where a computation below depends on them).** LCK: dω = θ∧ω,
θ closed, ω(Y, Z) = g(JY, Z), so g(Y, Z) = ω(Y, JZ). On 1-forms (Jα)(Y) := α(JY), d^cθ := d(Jθ). On
functions d^c f := −J df; this is the sign fixed by d^cθ = dd^c log φ for θ = −d log φ (counter.md §0).
Ric(μ) := −½ dd^c log(μ/|dz|²), the normalisation for which the standard Hopf manifold has a = −n/2
(proof.md). (H_a): a nowhere-zero holomorphic n-form Ω̃ on the universal cover M̂ with
|γ*Ω̃/Ω̃| = χ(γ)^{−a}, χ the weight character of [θ]; a < 0 is the case in question and w := −a > 0.
Equivalently (counter.md Lemma A) Ric(μ) = −a d^cθ for some volume form μ on M. For real (1,1)-forms
tr α := Σ_k α(e_k, Je_k) over a unitary basis (so tr ω = n) and |α|² is normalised by |ω|² = n.
X := θ^♯ is the Lee field and δ := div_{ωⁿ} X = −d^*θ; ω is Gauduchon iff δ = 0.
c_V is the Ω̃-divergence of a holomorphic vector field V (Lemma R3.7): L_Ṽ Ω̃ = c_V Ω̃.

**Correction (after the round 4 check).** The second check showed that the implication (1) ⇒ (2) of the
first version of part3_round3.md Theorem R3.9 ("relatively compact V-flow with Re c_V ≠ 0 ⇒ Vaisman")
is false: the non-diagonal Hopf manifold H_A, A = λ(I + N), has the periodic field V = (log A)z with
Re c_V = n log λ ≠ 0 and is not of Vaisman type; the flow of JV is not relatively compact. Theorem
R3.9 is now corrected (part3_round3.md): (i) Vaisman with Lee class [θ] iff some V with V **and** JV
relatively compact has c_V ≠ 0, with a complete proof (Lemma R3.9a: the cover is then a Kähler cone);
(ii) a relatively compact V-flow with Re c_V ≠ 0 gives an LCK metric with potential, through the
Ornea–Verbitsky S¹-criterion *(cited from memory; to be checked against the source before publication)*. In this file: Prop. R4.3″ is re-proved with the real part D′
of the logarithm (both V′ and JV′ relatively compact, Lemma R3.9a); Prop. R4.7 keeps its Vaisman
conclusion, now through Lemma R3.9a; Corollary R4.4′ is split into a potential part (cited) and a
Vaisman part under the stronger hypothesis on JV (proved); the torus statements of §0 item 2, of the
"Consequences" after Prop. R4.2 and of Theorem R4.8(B) are weakened; §1 "What is missing", §3.2,
§3.3, Corollary R4.3′ and §4 are corrected.

## 0. Summary

**Statement.** (M, ω, θ) compact LCK, dim_ℂ M = n ≥ 3, [θ] ≠ 0, (H_a) with a < 0. Does M carry an
LCK metric with potential? Quantifiers as in part3_round2.md §0.

**Task 1, statement (V)** ("(H_a) with a < 0 ⇒ no nonzero closed holomorphic 1-form"): **not settled**.
Neither a proof nor a counterexample was found. New partial results:

1. **Lemma R4.1.** Holomorphic automorphisms homotopic to the identity, and flows of holomorphic
   vector fields, fix every closed holomorphic 1-form σ, and σ(V) is constant for every holomorphic V.
2. **Prop. R4.2 ((V) on manifolds of Vaisman type).** If M carries *some* Vaisman metric and *some*
   LCK structure with (H_a), a < 0 (the two need not be related), then b₁(M) = 1, so (V) holds and
   the Lee class of the (H_a) structure is a positive multiple of the Vaisman Lee class *(uses two
   cited facts on Vaisman manifolds)*. With Theorem R3.9(i) and Theorem R4.6 this covers every M with
   a compact torus T ⊂ Aut₀(M) whose Lie algebra contains some V and JV with c_V ≠ 0, and every M on
   which some LCK metric of the (H_a) conformal class has a holomorphic Gauduchon Lee field. A compact
   torus that only fails to preserve |Ω̃| gives an LCK metric with potential (Theorem R3.9(ii), cited
   S¹-criterion), not a Vaisman metric, and (V) is not known on LCK manifolds with potential; so the
   earlier claim "(V) holds whenever a compact torus does not preserve |Ω̃|" is withdrawn.
3. **Theorem R4.3 (maps to curves; complete proof).** If M has a non-constant holomorphic map to a
   compact Riemann surface (for example, if a closed holomorphic 1-form has a period group that is a
   lattice in ℂ), then the Lee class restricts to a **non-zero** class on the general fibre F, and
   (F, ω|_F, θ|_F) satisfies (H_a) with the same a. For n = 3 the general fibre is therefore a Hopf
   surface. Prop. R4.3″ excludes the flat bundles of diagonal Hopf manifolds over elliptic curves
   (linear monodromy commuting with the logarithm of the contraction) for every LCK structure with
   (H_a), a < 0 (proof corrected after the round 4 check; it now uses Lemma R3.9a). (V)
   on the class of Theorem R4.3 is reduced to excluding the remaining fibrations: **GAP**.

**Task 2 (Γ\G with any LCK structure).** Since (V) is not proved, the complete Yes statement for Γ\G
remains conditional on (V) (Corollary R3.3). New unconditional information on the GAP 1′ case
(Theorem R4.8): Prop. R4.4 (holomorphic right translations: Re c_V = a·θ_inv(V), σ(V) = 0); the
GAP 1′ case forces θ_inv to vanish on span(V, JV) whenever V ∈ 𝔠_J and JV both have relatively compact
flows (complete proof); it forces θ_inv(V) = 0 for every V ∈ 𝔠_J with relatively compact flow unless M
carries an LCK metric with potential (cited S¹-criterion); it forces M not of Vaisman type, and every
Gauduchon Lee field in the class to be non-holomorphic. A Lie-algebra test shows that the invariant
data of Theorem R3.2 alone **cannot** close GAP 1′ on solvable algebras (§2.3, numerical, dim 6).
Lemma R4.9 (conditional on a "character form" of σ) shows that in the GAP 1′ case the set of Lee
classes of LCK metrics on M would contain a torus orbit but not its barycentre.

**Task 3 (GAP 2).** New, complete proofs:

4. **Lemma R4.5 (integral identity, any compact LCK manifold, n ≥ 2).**
   ∫_M |L_X ω|² ωⁿ = n ∫_M g(JX, [X, JX]) ωⁿ + ∫_M δ(δ + 2|θ|²) ωⁿ.
   On a unimodular Lie algebra with invariant LCK structure it reads |L_Uω|² = nλ³D₁₁, which re-proves
   D₁₁ ≥ 0 of Corollary R2.3.
5. **Theorem R4.6 (holomorphic Lee field).** A compact Gauduchon LCK metric whose Lee field is
   holomorphic is Vaisman. No (H_a) is needed. Hence part 3 is **Yes** on every M whose (H_a)
   conformal class has a holomorphic Gauduchon Lee field, and (V) holds there (Prop. R4.2).
6. **Prop. R4.7 (holomorphic Lee field, any gauge).** If the Lee field X of some LCK metric in the
   class is holomorphic and its flow is relatively compact in Aut(M), then M carries a Vaisman metric
   with Lee class [θ], so the answer is Yes (complete proof, via Lemma R3.9a). Together with
   Prop. R3.10 (whose Yes now rests on the cited S¹-criterion) and Theorem R4.6 this leaves, for
   holomorphic Lee fields, only the case of a non-Gauduchon metric whose X-flow is not relatively
   compact and with θ = 0 on the Lie algebra of the closure of the JX-flow (**GAP**).

**What is still open.** The general case of part 3; (V) in general; GAP 1′; (T′); (P).

## 1. Closed holomorphic 1-forms

**Lemma R4.1.** Let N be a compact connected complex manifold and σ a closed holomorphic 1-form on N.

(a) If f: N → N is a biholomorphism homotopic to id_N (through continuous maps), then f*σ = σ.
(b) If V is a real holomorphic vector field on N, then σ(V) is constant and L_V σ = 0.

*Proof.* (a) f*σ is a closed holomorphic 1-form and [Re f*σ] = f*[Re σ] = [Re σ] in H¹(N, ℝ). So
Re(f*σ − σ) is exact and Lemma R3.1(b) gives f*σ = σ. (b) σ(V) = σ(V^{1,0}) is a holomorphic
function, hence constant. Then L_Vσ = d(σ(V)) + ι_V dσ = 0. ∎

**Prop. R4.2 ((V) on manifolds of Vaisman type).** Let M be compact, n ≥ 2, and suppose M carries a
Vaisman metric ω_V (Lee form θ_V) and an LCK structure (ω, θ) satisfying (H_a) with a < 0. Then
b₁(M) = 1, [θ] = x[θ_V] with x > 0, (ω_V, θ_V) satisfies (H_{ax}), and M has no nonzero closed
holomorphic 1-form.

Cited facts used: **(V1)** on a compact Vaisman manifold, H¹(M, ℝ) = ℝ[θ_V] ⊕ H¹_B, where every class
in H¹_B has a basic harmonic representative α for the canonical foliation and Jα is again basic
harmonic, in particular closed *(Vaisman; Tsukada; transverse Hodge theory of the canonical
foliation; cited)*; moreover d^cθ_V is semipositive and not identically zero *(OV; cited)*.
**(V2)** a compact Vaisman manifold with (H_{a′}), a′ < 0, has b₁ = 1 (the cited fact of
part3_round3.md Corollary R3.3(ii)).

*Proof.* By (V1) write [θ] = x[θ_V] + [α] with α basic harmonic. Since α and Jα are closed,
σ := α − iJα is a closed holomorphic 1-form with Re σ = α (Lemma R3.1(c)). By Lemma R3.1(e), (H_a)
holds for the class [θ] − [Re σ] = x[θ_V], i.e. K_M ≅ L_{θ_V}^{ax} ⊗ (unitary flat). Let g be the
Gauduchon metric of [ω]. Then deg_g K = a deg_g L_θ < 0 (counter.md Lemma B and Cor. B′), and
deg_g K = ax deg_g L_{θ_V}. The weight bundle L_{θ_V} carries the metric induced by the Vaisman
potential, whose curvature form is a positive multiple of d^cθ_V ≥ 0, ≢ 0; so deg_g L_{θ_V} > 0 for
every Gauduchon g. Hence ax < 0, x > 0, and (V2) gives b₁ = 1. Then [θ] = x[θ_V], and Lemma R3.1(d)
excludes nonzero closed holomorphic 1-forms. ∎

**Consequences.** (V) holds on: every M with a compact torus T ⊂ Aut₀(M) whose Lie algebra contains
some V and JV with c_V ≠ 0 (Theorem R3.9(i) gives a Vaisman metric with Lee class [θ]); every M on
which the Gauduchon metric of some LCK metric with Lee class in the (H_a) class has a holomorphic Lee
field (Theorem R4.6 below); every M of Vaisman type. In particular, in the GAP 1′ case of Corollary
R3.3, M is **not** of Vaisman type. (Corrected after the round 4 check: for a torus that merely does
not preserve |Ω̃|, Theorem R3.9(ii) gives only an LCK metric with potential, and (V) is not known on
LCK manifolds with potential; H_A shows that such a torus need not give a Vaisman metric.)

**Theorem R4.3 (holomorphic maps to curves).** Let (M, ω, θ) be compact LCK, n ≥ 2, [θ] ≠ 0, and let
f: M → C be a non-constant holomorphic map to a compact Riemann surface. After Stein factorisation
assume the fibres of f are connected. Let C° ⊂ C be the set of regular values and F = f^{−1}(e),
e ∈ C°, a general fibre. Then:

(a) [θ|_F] ≠ 0 in H¹(F, ℝ);
(b) (F, ω|_F, θ|_F) is a compact LCK manifold of dimension n − 1, and if (M, ω, θ) satisfies (H_a),
    then so does (F, ω|_F, θ|_F), with the same a;
(c) if n = 3 and (H_a) holds with a < 0, every smooth fibre is a Hopf surface (primary or secondary).

*Proof.* (a) Suppose θ|_F is exact for one e ∈ C°. By Ehresmann's theorem f is a locally trivial
fibration over C°, and the restriction classes are carried to each other by the local
trivialisations, so θ|_{F_e} is exact for every e ∈ C°. Let p: M̃ → M be the minimal Kähler cover,
with deck group D, character χ: D → ℝ_{>0} injective (χ ≢ 1 as [θ] ≠ 0), and Kähler form ω̃ = φ p*ω,
γ*ω̃ = χ(γ)ω̃. Exactness of θ|_{F_e} means that π₁(F_e) maps into ker(π₁(M) → D), so every connected
component S of p^{−1}(F_e) is mapped isomorphically onto F_e. Let 𝒮 be the set of pairs (e, S),
e ∈ C°, S a component of p^{−1}(F_e). The local trivialisations of f over C° lift to p^{−1}(f^{−1}(C°)),
so 𝒮 → C° is a covering space. 𝒮 is connected: M̃° := p^{−1}(f^{−1}(C°)) is the complement of a
hypersurface in the connected manifold M̃, hence connected, and it maps continuously onto 𝒮. The
function V(e, S) := ∫_S ω̃^{n−1} > 0 is locally constant on 𝒮 (ω̃^{n−1} is closed and nearby
components are homologous through the lifted trivialisation), hence constant. For γ ∈ D,
f∘p∘γ = f∘p, so γ permutes the components over each e, and
V(e, γS) = ∫_S γ*ω̃^{n−1} = χ(γ)^{n−1}V(e, S). Hence χ(γ)^{n−1} = 1 for all γ, and χ ≡ 1 since n ≥ 2.
This contradicts [θ] ≠ 0.

(b) The restriction of ω to a complex submanifold is positive and satisfies d(ω|_F) = θ|_F ∧ ω|_F.
Its weight bundle is L_θ|_F, with character χ∘ι_*. The normal bundle of a smooth fibre is
f*T_eC, trivial, so adjunction gives K_F ≅ K_M|_F. If K_M ≅ E_ν with |ν| = χ^{−a} on π₁(M) (reading
(W)), then K_F ≅ E_{ν∘ι_*} with |ν∘ι_*| = (χ∘ι_*)^{−a}. The exponent a in (H_a) is defined by this
relation and does not depend on the dimension, so (H_a) holds for F with the same a. By (a), F is not
globally conformally Kähler.

(c) F is a compact LCK surface with [θ|_F] ≠ 0 and (H_a), a < 0. counter.md Theorem 4 gives that F
is a Hopf surface. ∎

**Corollary R4.3′.** If a closed holomorphic 1-form σ ≠ 0 on M has period group p(π₁M) ⊂ ℂ discrete,
then p(π₁M) is a lattice (it spans ℂ over ℝ by Lemma R3.1(b)), σ = f*dz for f: M → E := ℂ/p(π₁M), and
Theorem R4.3 applies. After Stein factorisation of f the base is a compact curve C′ of genus ≥ 1 with
a finite map C′ → E (not necessarily E itself), and Theorem R4.3 is applied to M → C′.

**Prop. R4.3″ (flat Hopf bundles over elliptic curves; (H_a) is used only through Prop. R4.2).** Let m ≥ 2, D ∈ gl(m, ℂ) diagonalisable with
all eigenvalues of negative real part, f := exp D, and let A₁, A₂ ∈ GL(m, ℂ) commute with D and with
each other. Let τ ∈ ℂ∖ℝ and let Γ ≅ ℤ³ be generated by γ₀(z, t) = (fz, t), γ₁(z, t) = (A₁z, t + 1),
γ₂(z, t) = (A₂z, t + τ) on W := (ℂ^m∖0) × ℂ. Then M := W/Γ (a flat bundle over ℂ/(ℤ + τℤ) with fibre the
diagonal Hopf manifold H = (ℂ^m∖0)/⟨f⟩) carries no LCK structure satisfying (H_a) with a < 0.

*Proof (corrected after the round 4 check; the first version used the false implication (1) ⇒ (2)
of the old Theorem R3.9 and did not use that D is diagonalisable).* Γ acts freely and properly with
compact quotient (τ ∉ ℝ and f is a contraction), and t mod (ℤ + τℤ) defines a holomorphic submersion
M → E with fibre H, π₁(H) = ⟨γ₀⟩ (m ≥ 2). dt descends to a nonzero closed holomorphic 1-form on M.
Suppose (ω, θ) is LCK on M with (H_a), a < 0. [θ] ≠ 0, since otherwise M, and hence its submanifold
H, would be Kähler. By Theorem R4.3(a), θ|_H is not exact, i.e. χ(γ₀) ≠ 1.

*Linear fields.* Let μ₁, …, μ_r be the distinct eigenvalues of D, E_j its eigenspaces and P_j the
spectral projections (polynomials in D). Put D′ := Σ_j Re(μ_j)P_j and D″ := D − D′ = Σ_j i Im(μ_j)P_j.
Every matrix that commutes with D commutes with each P_j, hence with D′ and D″; in particular f, A₁,
A₂ commute with D′, D″ and with the group K := {Σ_j e^{iβ_j}P_j : β ∈ ℝ^r}, a compact torus. For a
matrix B commuting with D, A₁, A₂, the map (z, t) ↦ (Bz, t) commutes with Γ and defines a holomorphic
automorphism of M; K → Aut(M) is a continuous homomorphism, so its image K_M is compact. Let V := Dz,
V′ := D′z, V″ := D″z, and JV′ = (iD′)z (fields on W, all descending to M).

*A compact torus containing V′ and JV′.* exp(isD′) ∈ K. Since D, D′, D″ commute,
exp(sD′) = f^k exp((s − k)D′) exp(−kD″) for every integer k, with exp(−kD″) ∈ K, and f^k acts on M as
the identity (it is γ₀^k on the z-factor). So, as automorphisms of M, the group generated by K and the
V′-flow lies in the image of the compact set exp([0, 1]D′)·K. Its closure T* is a compact connected
abelian subgroup of Aut(M), a torus, and its Lie algebra contains V′, JV′ = (iD′)z and every field
(Σ_j iβ_jP_j)z, in particular V″, hence also V = V′ + V″.

*The values of θ_{T*}.* Let θ_{T*} ∈ [θ] be T*-invariant (Prop. R3.8); its values on Lie T* are
constant. On W, which is simply connected, θ_{T*} = −d log φ̂ with φ̂∘γ = χ(γ)φ̂. For β ∈ 2πℤ^r the
flow of ζ_β := (Σ_j iβ_jP_j)z is periodic with period 1 already on W, so integrating θ_{T*} along an
orbit (a closed loop in W) gives θ_{T*}(ζ_β) = 0. These ζ_β span the Lie algebra of K_M, so θ_{T*}
vanishes on it, in particular θ_{T*}(V″) = 0. The V-flow on W runs from x̃ to γ₀x̃ at time 1, so
θ_{T*}(V) = −log χ(γ₀) ≠ 0. Hence θ_{T*}(V′) = θ_{T*}(V) − θ_{T*}(V″) = −log χ(γ₀) ≠ 0.

*Conclusion.* Lemma R3.9a, applied to T* and V′ (with V′, JV′ ∈ Lie T* and θ_{T*}(V′) ≠ 0), gives a
Vaisman metric on M with Lee class [θ]. Prop. R4.2 then says that M has no nonzero closed holomorphic
1-form, which contradicts the existence of dt. ∎

`r4_check.py` part C checks the matrix identities used here on a non-diagonal, diagonalisable D with
a repeated eigenvalue and non-commuting commutant (exp(sD′) = f^k exp((s−k)D′) exp(−kD″), the
commutation relations, unimodularity of the eigenvalues of exp(isD′) and exp(−kD″)).

**What is missing for (V).** (V) is open in general and in the fibration case of Theorem R4.3.
To finish the fibration case one has to exclude a compact LCK manifold fibred over a curve whose
general fibre satisfies (H_a) and carries a non-zero restricted Lee class (for n = 3: Hopf surface
fibres). Prop. R4.3″ does this for flat bundles with linear monodromy commuting with the logarithm
of a diagonalisable contraction. For non-diagonalisable f (non-diagonal Hopf fibres) the field
V = Dz still has a periodic flow with Re c_V ≠ 0 (as on H_A), so it is **not** a (T′) situation:
Theorem R3.9(ii) (cited S¹-criterion) gives an LCK metric with potential on M, which does not
contradict the existence of dt, because (V) is not known on LCK manifolds with potential. Lemma
R3.9a is not available in the same way: with D = D_s + D_n (Jordan decomposition, D_n ≠ 0), the flow
exp(isD) of JV, and the V′-flow exp(sD′) for the real part D′ of D_s taken modulo f, both contain the
unbounded unipotent factor exp(·D_n). By the determinant-and-subsequence argument of part3_round3.md
Theorem R3.9(iii) (applied to the fibre automorphisms), a flow of linear maps whose determinants have
modulus one and whose entries grow polynomially is not relatively compact; so neither pair (V, JV) nor
(V′, JV′) has both flows relatively compact. This case, and fibrations that are
not of this flat linear form, were not analysed further. **GAP.**

**Failed attempts, recorded.** (i) Stability: (V) would follow from Gauduchon semistability of T_M
(a section σ of Ω¹ spans a subsheaf of degree ≥ 0, while μ(Ω¹) = deg K/n < 0). Semistability is not
available. (ii) Kodaira-type vanishing: closed holomorphic 1-forms inject into H^{0,1}(M) via σ ↦ [σ̄],
but H^{0,1} ≠ 0 already on Hopf manifolds (h^{0,1} = 1, no holomorphic 1-forms), so a vanishing theorem
for H^{0,1} is false and a finer statement is needed. (iii) The degree identity: deg_g L_{θ+t Re σ} =
deg_g L_θ for all t, so degrees do not see σ.

## 2. GAP 1′ on Γ\G

Setting: G a connected Lie group with cocompact lattice Γ, J left-invariant, M = Γ\G, n ≥ 2, (ω, θ)
LCK with (H_a), a < 0; θ_inv, σ, ω₁, θ₁ = θ_inv + a^{−1} Re σ as in Theorem R3.2. Let
𝔠_J := {V ∈ g : ad_V J = J ad_V}, a J-invariant subalgebra containing the centre z(g) (J-invariance:
the Nijenhuis identity N(V, Y) = 0 with [V, JY] = J[V, Y] gives [JV, JY] = J[JV, Y]).

### 2.1 Holomorphic right translations

**Prop. R4.4.** For every V ∈ 𝔠_J, the left-invariant vector field V descends to M and is holomorphic
(its flow is right translation by exp tV), and:

(a) σ(V) = 0 and L_Vσ = 0;
(b) Re c_V = a θ_inv(V).

*Proof.* Left-invariant fields are invariant under Γ, so V descends. For left-invariant Y,
(L_VJ)Y = [V, JY] − J[V, Y] = 0, so V is holomorphic. (a) By Lemma R4.1(b), σ(V) is a constant. Writing
σ = Σ f_j ζ^j in an invariant coframe, σ(V) = Σ f_j ζ^j(V) with ζ^j(V) constant, so
σ(V) = (avg σ)(V) = 0 (avg σ = 0 by Theorem R3.2(b)); and L_Vσ = 0 by Lemma R4.1(b).
(b) Work on the universal cover G̃ (Theorem R3.2 is unchanged by passing to G̃, part3_round3.md §2).
Let Ω₀ be a nonzero invariant (n,0)-form. For left-invariant fields, (L_VΩ₀)(Y₁, …, Y_n) =
−Σ_i Ω₀(…, ad_V Y_i, …). As ad_V is J-linear, L_VΩ₀ = λ_VΩ₀ with λ_V = −tr_ℂ ad_V and
Re λ_V = −½ tr ad_V = 0 (unimodularity). Write Ω̃ = e^{G}Ω₀. Then c_V = V(G) + λ_V, so
Re c_V = V(Re G). Since |Ω₀|²/μ_inv is constant, e^{2 Re G} = const·F_{μ_inv}^{2w}
(part3_higher.md Prop. 1.2), so Re G = w log F_{μ_inv} + const. Put θ_μ := −d log F_{μ_inv}. By
Prop. 1.2(a) and the sign convention, d^cθ_μ = dd^c log F_{μ_inv} = Ric(μ_inv)/w, and by Theorem
R3.2(b) Ric(μ_inv) = w d^cθ₁. Both θ_μ and θ₁ have the weight character of [θ], so θ_μ − θ₁ = dh with
h a function on M and dd^c h = 0. Hence h is constant and θ_μ = θ₁. So
Re c_V = w V(log F) = −w θ₁(V) = a θ₁(V) = a θ_inv(V) + Re σ(V) = a θ_inv(V), by (a). ∎

**Corollary R4.4′ (corrected after the round 4 check).**
(a) If some V ∈ 𝔠_J with θ_inv(V) ≠ 0 has relatively compact flow in Aut(M), then M carries an LCK
    metric with potential *(Theorem R3.9(ii); its last step is the cited S¹-criterion)*.
(b) If V ∈ 𝔠_J is such that the flows of V and of JV (JV ∈ 𝔠_J) are both relatively compact in
    Aut(M), and θ_inv(V) ≠ 0 or θ_inv(JV) ≠ 0, then M carries a Vaisman metric with Lee class [θ],
    b₁(M) = 1 and σ = 0 (Prop. R4.2), and hence [θ] is invariant and M carries an invariant Vaisman
    metric (Corollary R2.7). (Complete proof.)
If Γ ∩ Z(G)₀ is cocompact in Z(G)₀, every V ∈ z(g) has relatively compact flow (the right action of
Z(G)₀ factors through the compact group Z(G)₀/(Γ ∩ Z(G)₀), because Γx z = Γ z x = Γx for
z ∈ Γ ∩ Z(G)). So (a) applies to every V ∈ z(g) with θ_inv(V) ≠ 0, and (b) applies to every
V ∈ z(g) ∩ J z(g) with θ_inv ≠ 0 on span(V, JV). The flow of JV for V ∈ z(g) need not be relatively
compact, since JV need not be central.

*Proof.* (a) Prop. R4.4(b) gives Re c_V = aθ_inv(V) ≠ 0, so Theorem R3.9(ii) applies. (b) Let T be the
closure of the group generated by the two flows, a compact torus containing V and JV (as in the
proof of Theorem R3.9(i)). By Prop. R3.8 and Prop. R4.4(b), aθ_T(V) = Re c_V = aθ_inv(V) and
aθ_T(JV) = aθ_inv(JV), so (θ_T(V), θ_T(JV)) ≠ (0, 0). Lemma R3.9a gives a Vaisman metric with Lee
class [θ]; then Prop. R4.2 gives b₁ = 1 and no nonzero closed holomorphic 1-form, so σ = 0, and
Theorem R3.2(c) with Corollary R2.7 gives the rest. ∎

(The first version claimed (b)'s conclusion under the hypotheses of (a). That used the false
implication (1) ⇒ (2) of the old Theorem R3.9.)

### 2.2 Updated statement for Γ\G (Task 2)

**Theorem R4.8 (Γ\G, any LCK structure).** Let M = Γ\G with J left-invariant, n ≥ 2, and let (ω, θ) be
any LCK structure on M with (H_a), a < 0. Then exactly one of the following holds.

(A) [θ] contains an invariant form (equivalently σ = 0). Then M carries an invariant Vaisman metric
    with Lee class [θ], hence an LCK metric with potential, and G is not solvable
    (Corollary R2.7, Theorem R2.6).
(B) σ ≠ 0 (the GAP 1′ case). Then all of the following hold: b₁(M) ≥ 3; [θ_inv] satisfies (H_a) but
    is not a Lee class (Corollary R3.3(ii), cited); M is not of Vaisman type (Prop. R4.2); no compact
    torus in Aut₀(M) has a Lie algebra containing some V and JV with c_V ≠ 0 (Theorem R3.9(i) with
    Prop. R4.2); θ_inv vanishes on span(V, JV) for every V ∈ 𝔠_J such that V and JV both have
    relatively compact flows (Corollary R4.4′(b)); for every LCK metric with Lee class in [θ] the
    Gauduchon representative has a non-holomorphic Lee field (Theorem R4.6 with Prop. R4.2). Moreover
    either every compact torus in Aut₀(M) preserves |Ω̃|, or M carries an LCK metric with potential
    (Theorem R3.9(ii), cited S¹-criterion); and either θ_inv(V) = 0 for every V ∈ 𝔠_J with relatively
    compact flow (in particular θ_inv|_{z(g)} = 0 if Γ ∩ Z(G)₀ is cocompact in Z(G)₀), or M carries an
    LCK metric with potential (Corollary R4.4′(a), cited S¹-criterion).
    (Corrected after the round 4 check: the first version stated the last two items without the
    alternative "or M carries an LCK metric with potential".)

If G is solvable, only (B) is possible. Statement (V) excludes (B), so **(V) ⇒ Yes on every Γ\G, with
any left-invariant J and any LCK structure, and vacuity for solvable G**. This agrees with
Corollaries R2.7 and R3.3: (A) is Corollary R3.3(i), and (B) refines Corollary R3.3(ii). Without (V),
case (B) is open (**GAP 1′**).

*Proof.* Collect Theorem R3.2(c), Corollary R3.3, Corollary R2.7, Theorem R2.6, and the results cited
in (B). ∎

As conditions on a counterexample to part 3 (which by definition carries no LCK metric with
potential), the alternatives in (B) reduce to the unconditional forms, given the cited S¹-criterion.

### 2.3 The invariant data alone do not close GAP 1′ (numerical, failed approach)

Theorem R3.2 extracts from (H_a) two invariant necessary conditions on the Lie algebra:
**(C1)** ρ = d^cϑ for a closed invariant 1-form ϑ (ϑ = wθ_inv), and **(C2)** tr_h ρ > 0 for some
invariant Hermitian h (deg_h K < 0, Theorem R3.2(d); on the Hopf algebra ℝ ⊕ su(2), tr ρ > 0 is the
Hopf sign). If (C1) and (C2) were incompatible on unimodular solvable algebras, the solvable case
would be vacuous without using the non-invariant metric. They are not incompatible: r4_lie.py solves
Jacobi, Nijenhuis, unimodularity, Cartan solvability, dϑ = 0, ρ = d^cϑ and tr ρ ≥ 0.05 (standard J
and h, brackets free, |C| = 1), and finds solvable solutions in real dimension 6 (7 of 8 starts,
residual ≤ 6e-9, r4_lie6s.log). In real dimension 4 no solvable start converged (0 of 20,
r4_lie4s.log), consistent with the surface case, while unimodular non-solvable starts converge at once
(Hopf type, r4_lie4u.log). This is numerical evidence only. Conclusion: a proof of (V) on solvable
Γ\G must use the non-invariant LCK metric ω₁, not only ρ, θ_inv and J. **Failed approach.**

### 2.4 Character form of σ: a torus of Lee classes

**Lemma R4.9 (conditional).** Suppose, in case (B), that σ has *character form*: there are unitary
characters α₁, …, α_k: G → U(1), trivial on Γ, such that the coefficients of σ in an invariant coframe
are functions of s := (arg α₁, …, arg α_k): M → T, where T ⊂ U(1)^k is the (compact, connected) image
of G. Let N := ∩_j ker α_j. Then:

(a) The fibrewise average P over the right N-orbits (the fibres of s), applied to the coefficients in
    an invariant coframe, maps ω₁ to an LCK metric P(ω₁) with Lee form θ₁.
(b) For c ∈ T let τ_c translate coefficient functions of s by c. Then ω_c := τ_c P(ω₁) is an LCK
    metric with Lee form θ_c := θ_inv + a^{−1} Re σ_c, σ_c := τ_cσ a closed holomorphic 1-form, and
    each (ω_c, θ_c) satisfies (H_a).
(c) ∫_T [θ_c] dc = [θ_inv]. So the set of Lee classes of LCK metrics on M contains the orbit
    {[θ_c] : c ∈ T} but not its barycentre (Corollary R3.3(ii), cited fact): it is not convex.

Consequently, under the character-form hypothesis, (V) on Γ\G would follow from convexity of the
set of Lee classes along such orbits. Neither convexity nor the character-form hypothesis is proved
here in general. The hypothesis holds in Remark R3.4 (σ = e^{it}(ε^x + iε^y)), and it is the shape of
the non-invariant classes in the Kasuya-type models for solvmanifolds (not re-checked here).

*Proof.* The fibres of s are the right N-orbits: s(Γy) = s(Γx) iff x^{−1}y ∈ N. N is normal with
abelian quotient, so it is unimodular and each orbit carries an N-invariant probability measure; P is
the corresponding fibre average of functions, applied to coefficients in a fixed invariant coframe
(ζ^j). P commutes with the right G-action (N is normal and the measures are G-equivariant), hence
with the derivative action of g on functions, which is how left-invariant vector fields act. As
d(f ζ^I) = Σ_k (X_k f) ζ^k∧ζ^I + f dζ^I with structure constants fixed, P commutes with d. P fixes
functions of s and satisfies P(β f) = β P(f) for β a function of s, and it commutes with J (J is
constant in the frame). Coefficientwise averaging of positive definite Hermitian matrices is positive
definite, so P(ω₁) > 0. Since θ₁ has coefficients that are functions of s, dP(ω₁) = P(θ₁∧ω₁) =
θ₁∧P(ω₁). (b) d(f(s)ζ^I) = Σ_j (∂_j f)(s) ds_j∧ζ^I + f(s) dζ^I with ds_j = κ_j invariant, so τ_c
commutes with d; it commutes with J and preserves positivity and products. Hence ω_c is LCK with Lee
form τ_cθ₁ = θ_inv + a^{−1} Re σ_c, and σ_c is closed and of type (1,0), so holomorphic. (H_a) holds by
Lemma R3.1(e). (c) The invariant measure of M is right G-invariant and s is G-equivariant, so s
pushes it forward to the Haar measure of T. Hence ∫_T τ_cσ dc = avg σ = 0. ∎

## 3. GAP 2

### 3.1 An integral identity for the Lee field

**Lemma R4.5.** Let (M, ω, θ) be a compact LCK manifold, n ≥ 2, X = θ^♯, δ = div_{ωⁿ}X, Π := L_Xω and
B := d(Jθ) − θ∧Jθ. Then:

(i) Π = |θ|²ω − B; B and Π are real (1,1)-forms; tr Π = δ; dB = θ∧B.
(ii) ∫_M |Π|² ωⁿ = n ∫_M g(JX, [X, JX]) ωⁿ + ∫_M δ(δ + 2|θ|²) ωⁿ.
(iii) In particular, if ω is Gauduchon: ∫_M |L_Xω|² ωⁿ = n ∫_M g(JX, [X, JX]) ωⁿ.

*Proof.* (i) ι_Xω = ω(X, ·) = g(JX, ·) = −θ(J·) = −Jθ. Cartan's formula gives
Π = d(ι_Xω) + ι_X(θ∧ω) = −d(Jθ) + |θ|²ω − θ∧(−Jθ) = |θ|²ω − B. On the Kähler cover θ = −d log φ and
d(Jθ) = dd^c log φ is of type (1,1); θ∧Jθ is J-invariant, so B and Π are (1,1). Next,
nΠ∧ω^{n−1} = L_X ωⁿ = δωⁿ and α∧ω^{n−1} = (tr α/n)ωⁿ, so tr Π = δ. Finally
dB = −dθ∧Jθ + θ∧d(Jθ) = θ∧(B + θ∧Jθ) = θ∧B.

(ii) For real (1,1)-forms α, β one has n(n−1) α∧β∧ω^{n−2} = (tr α tr β − ⟨α, β⟩) ωⁿ. Pointwise, in a
unitary frame with e = X/|X|, θ∧Jθ = −|X|² e^♭∧(Je)^♭, so tr(θ∧Jθ) = −|θ|² and
⟨θ∧Jθ, β⟩ = −β(X, JX). Hence

  n(n−1) θ∧Jθ∧B∧ω^{n−2} = (−|θ|² tr B + B(X, JX)) ωⁿ.                                  (1)

Stokes, with dω^{n−2} = (n−2)θ∧ω^{n−2} and dB = θ∧B: d(B∧ω^{n−2}) = (n−1)θ∧B∧ω^{n−2}, and
∫ d(Jθ)∧B∧ω^{n−2} = ∫ Jθ∧d(B∧ω^{n−2}) = −(n−1) I, with I := ∫ θ∧Jθ∧B∧ω^{n−2}. So
∫ B∧B∧ω^{n−2} = ∫ (d(Jθ) − θ∧Jθ)∧B∧ω^{n−2} = −n I. Using (1), tr B = n|θ|² − δ, and
ω∧B∧ω^{n−2} = (tr B/n) ωⁿ:

  n(n−1) ∫ Π∧Π∧ω^{n−2} = ∫ [n(n−1)|θ|⁴ − 2(n−1)|θ|² tr B] ωⁿ + n(n−1) ∫ B∧B∧ω^{n−2}
                       = ∫ [n(n−1)|θ|⁴ − (n−2)|θ|² tr B − n B(X, JX)] ωⁿ
                       = ∫ [n Π(X, JX) + (n−2)|θ|² δ] ωⁿ,

since B(X, JX) = |θ|⁴ − Π(X, JX). The pointwise identity n(n−1)Π∧Π∧ω^{n−2} = (δ² − |Π|²)ωⁿ gives
∫|Π|² = ∫δ² − n∫Π(X, JX) − (n−2)∫|θ|²δ. Finally
Π(X, JX) = X(ω(X, JX)) − ω([X, X], JX) − ω(X, [X, JX]) = X(|X|²) − g(JX, [X, JX]), and
∫ X(|X|²) ωⁿ = −∫ |X|² δ ωⁿ. Substituting gives (ii). (iii) is δ = 0. ∎

**Homogeneous case.** For an invariant LCK structure on a unimodular Lie algebra (invariant metrics
are Gauduchon there, since d^*θ = θ(Σ∇_{e_i}e_i) = 0), with U = θ^♯ = λe₀ and the notation of
part3_round2.md §1, [U, JU] = λ²(D₁₁e₁ + v) and JU = λe₁, so Lemma R4.5(iii) holds pointwise:
|L_Uω|² = nλ³D₁₁. This re-proves D₁₁ ≥ 0 (Corollary R2.3) and shows D₁₁ = 0 ⟺ L_Uω = 0.

### 3.2 Holomorphic Lee field

**Theorem R4.6.** Let (M, ω, θ) be a compact LCK manifold, n ≥ 2, with ω Gauduchon and Lee field X
holomorphic. Then ∇θ = 0, i.e. ω is Vaisman.

*Proof.* L_XJ = 0 gives [X, JX] = (L_XJ)X + J[X, X] = 0. Lemma R4.5(iii) gives L_Xω = 0. Since also
L_XJ = 0 and g(Y, Z) = ω(Y, JZ), L_Xg = 0: X is Killing. θ = X^♭ is closed, so ∇θ is symmetric; X
Killing makes it skew. Hence ∇θ = 0. ∎

Remark. A statement of this kind may already be in the literature on LCK metrics with holomorphic
Lee field; no search was made, and the proof above is self-contained.

**Corollary R4.6′ (part 3).** Let (M, ω, θ) satisfy the hypotheses of part 3. If the Gauduchon metric
of the conformal class of some LCK metric with Lee class [θ] has a holomorphic Lee field, then M is
Vaisman, so it carries an LCK metric with potential (**Yes**), and b₁(M) = 1 (Prop. R4.2).

This settles the failed attempt of part3_round3.md §4.3 in the Gauduchon gauge, without the torus
condition of Prop. R3.10 and without (H_a).

**Prop. R4.7 (holomorphic Lee field, any gauge).** Let (M, ω, θ) satisfy (H_a), a ≠ 0, and suppose the
Lee field X of ω is holomorphic. If the flow of X is relatively compact in Aut(M), then M carries a
Vaisman metric with Lee class [θ]; in particular an LCK metric with potential.

*Proof (corrected after the round 4 check: the first version ended with the false implication
(1) ⇒ (2) of the old Theorem R3.9; the averaging part is unchanged).* [X, JX] = 0 and JX is Killing
(Prop. R3.10). Let T′ be the closure of the flow of X, a compact torus. Each t ∈ T′ commutes with the
flow of X, so t_*X = X and (t*θ)(X) = θ(X)∘t = |θ|²∘t. The T′-average θ_{T′} of θ is a T′-invariant
closed form in [θ] with θ_{T′}(X) = ∫_{T′} |θ|²∘t dt ≥ 0. At a point p with θ(p) ≠ 0 the integrand is
positive near t = e, so θ_{T′}(X)(p) > 0; and θ_{T′}(X) is constant (Prop. R3.8). So θ_{T′}(X) > 0
(and Re c_X = a θ_{T′}(X) ≠ 0 by Prop. R3.8).
Now JX is Killing for ω, so its flow is relatively compact (it lies in the compact group
Isom(M, ω) ∩ Aut(M)), and so is the flow of X by hypothesis. Let T″ be the closure of the group
generated by both flows, a compact torus containing X and JX (as in the proof of Theorem R3.9(i)).
A T″-invariant closed form θ_{T″} ∈ [θ] is T′-invariant, so θ_{T″}(X) = θ_{T′}(X) > 0 by the
independence statement of Prop. R3.8. Lemma R3.9a, applied to T″ and V = X, gives a Vaisman metric
with Lee class [θ]. ∎

Remark. The proof uses (H_a) only for the value of Re c_X; the Vaisman conclusion holds for every
compact LCK manifold whose Lee field is holomorphic with relatively compact flow.

**Holomorphic Lee field: what is left.** Prop. R3.10, Prop. R4.7 and Theorem R4.6 give Yes unless ω
is not Gauduchon, the X-flow is not relatively compact, and θ vanishes on the Lie algebra of the
closure of the JX-flow. (The Yes from Prop. R3.10 is an LCK metric with potential through the cited
S¹-criterion; the Yes from Prop. R4.7 and Theorem R4.6 is a Vaisman metric, with complete proofs.)
In the remaining case Lemma R4.5(ii) reads ∫|L_Xω|² = ∫δ(δ + 2|θ|²).
The Lee field depends on the metric in the conformal class: X = θ^♯ changes when ω is replaced by
e^f ω. The following computation applies only if the metric of the Ricci gauge (u constant, w ≠ n/2)
is itself the one whose Lee field is holomorphic; that is an extra assumption. In that gauge the
divergence formula δ = 2 Re c_X + 2w|θ|² − Xu (part3_round3.md §4.3) and ∫δ ωⁿ = 0 give
Re c_X = −wm, with m := ∫|θ|²ωⁿ / ∫ωⁿ, so δ = 2w(|θ|² − m), and then
∫|L_Xω|²ωⁿ = 4w(w + 1) ∫(|θ|² − m)² ωⁿ. So in that gauge L_Xω = 0 iff |θ| is constant iff ω is
Gauduchon. Neither alternative was decided. **GAP.**

### 3.3 Status of (T′) and (P)

(T′) is still open. The new special cases above are instances of it: in Theorem R4.6 the Lee field
has, under (H_a), Re c_X = −w‖θ‖²/vol < 0 (integrate the divergence formula with δ = 0), and the
conclusion holds with no compactness assumption on the flow.
(Corrected after the round 4 check.) The non-diagonal Hopf case is **not** a (T′) case: on H_A the
field (log A)z has a periodic flow with Re c ≠ 0, so H_A satisfies the hypothesis of Theorem R3.9(ii)
(and indeed carries an LCK metric with potential, cited), while it is not Vaisman because the flow of
the J-rotated field is not relatively compact (Theorem R3.9(iii)). The same holds for the isotrivial
flat bundles of §1 with non-diagonalisable f: Theorem R3.9(ii) gives an LCK metric with potential
(cited), and what is undecided there is (V), not (T′). (P) is unchanged: it is an exact
reformulation.

## 4. What remains for part 3

A counterexample (M, ω, θ), n ≥ 3, must, in addition to part3_round3.md §5:

* not be of Vaisman type (Prop. R4.2), have no compact torus in Aut₀(M) whose Lie algebra contains
  some V and JV with c_V ≠ 0 (Theorem R3.9(i), complete proof), and have no compact torus in Aut₀(M)
  moving |Ω̃| (Theorem R3.9(ii), cited S¹-criterion);
* have non-holomorphic Lee field for the Gauduchon metric of every LCK metric with Lee class [θ]
  (Theorem R4.6);
* if it carries a nonzero closed holomorphic 1-form with discrete period group, fibre over a
  compact curve of genus ≥ 1 (after Stein factorisation of the map to the elliptic curve
  ℂ/p(π₁M)) with general fibre an LCK manifold with (H_a) and non-zero restricted Lee class
  (Hopf surfaces when n = 3) (Theorem R4.3, Corollary R4.3′), and not be a flat diagonal-Hopf bundle
  of the kind in Prop. R4.3″;
* if M = Γ\G: satisfy case (B) of Theorem R4.8, with θ_inv vanishing on every relatively compact
  holomorphic right-translation flow (Corollary R4.4′(a), cited S¹-criterion; on span(V, JV) when
  both flows are relatively compact, Corollary R4.4′(b), complete proof).

Open items: **(V)** in general (and its consequence GAP 1′ on Γ\G); the fibration case of
Theorem R4.3; **(T′)**; the holomorphic Lee field in a non-Gauduchon gauge (§3.2); convexity of Lee
classes along torus orbits (Lemma R4.9); the minor GAP of part3_round2.md §4. The case b₁(M) = 1 is
not treated separately: there (V) is automatic (Lemma R3.1(d)), but part 3 is not known.

## 5. Evidence and replay

Python: `python3 -I`, run from
`state/jobs/bucharest-unsolved/solve/OV47-63`, one core (OMP_NUM_THREADS=1).

```
OMP_NUM_THREADS=1 python -I r4_check.py > r4_check.log        # about 15 s, ends with "ALL PASS"
OMP_NUM_THREADS=1 python -I r4_lie.py 4 20 1 0 > r4_lie4s.log  # dim 4 solvable: 0 of 20 converge
OMP_NUM_THREADS=1 python -I r4_lie.py 4 10 0 0 > r4_lie4u.log  # dim 4 unimodular: 10 of 10 (Hopf type)
OMP_NUM_THREADS=1 python -I r4_lie.py 6 8 1 0 > r4_lie6s.log   # dim 6 solvable: 7 of 8, about 2 min
```

* r4_check.py part A: Lemma R4.5(iii) pointwise, |L_Uω|² = n g(JU, [U, JU]), on invariant LCK
  unimodular algebras produced from random starts (dim 4 and 6, solvable and not; non-Vaisman ones
  included); maximal error 7e-16.
* r4_check.py part B: Lemma R4.5(ii) and tr Π = δ on the non-homogeneous metrics ω = e^f ω_V on the
  Hopf manifolds (ℂⁿ∖0)/⟨e⟩, n = 2 with f depending on log|z|² and |z₁|²/|z|², and n = 3 with f
  depending on log|z|². Π is computed from Cartan's formula, not from (i). Both sides agree to 10
  digits; for f = 0 (Vaisman) Π = 0.
* r4_check.py part C (added after the round 4 check): the matrix identities of the corrected proof
  of Prop. R4.3″, exactly in sympy, for D = P diag(μ₁, μ₁, μ₂) P^{−1} (diagonalisable, not diagonal,
  repeated eigenvalue) and A₁, A₂ in its non-abelian commutant: D′ and D″ are polynomials in D, they
  commute with f, A₁, A₂; D = D′ + D″; exp(sD′) = f^k exp((s − k)D′) exp(−kD″); exp(isD′) and
  exp(−kD″) have unimodular eigenvalues on the eigenspaces of D (they lie in K).
* r4_lie.py: the numerical test of §2.3 (not a proof).
* The H_A counterexample (Theorem R3.9(iii)) is checked in r3_check.py part D, and independently in
  a separate check (not included)

The proofs of Lemma R4.1, Prop. R4.2, Theorem R4.3, Prop. R4.3″, Prop. R4.4, Lemma R4.5,
Theorem R4.6, Prop. R4.7 and Lemma R4.9 are analytic and do not depend on the scripts.

## 6. Handoff

* **Goal:** settle (V), push GAP 2 (part 3 of OV Question 47.63, n ≥ 3).
* **Assumptions:** reading (W), a < 0, [θ] ≠ 0, proof.md normalisation; conventions above.
* **Results:** (V) not settled; proved on manifolds of Vaisman type (Prop. R4.2, two cited facts),
  hence on the Theorem R3.9(i) class (tori containing V and JV with c_V ≠ 0) and on the Theorem R4.6
  class; not on the larger class of Theorem R3.9(ii), which gives only an LCK metric with potential.
  Theorem R4.3: maps to curves force a non-zero restricted Lee class on fibres, which satisfy (H_a)
  (Hopf surfaces for n = 3); Prop. R4.3″ excludes flat diagonal-Hopf bundles over elliptic curves
  (proof corrected, via Lemma R3.9a). Γ\G: Prop. R4.4, Corollary R4.4′ (a: potential, cited; b:
  Vaisman, proved), Theorem R4.8 (case (B) refined). GAP 2: Lemma R4.5 (integral identity), Theorem
  R4.6 (Gauduchon + holomorphic Lee field ⇒ Vaisman), Prop. R4.7 (holomorphic Lee field with
  relatively compact flow ⇒ Vaisman).
* **Failed attempts:** (V) by stability, by H^{0,1} vanishing, by degrees; closing GAP 1′ from the
  invariant data (C1), (C2) (numerically compatible on solvable 6-dimensional algebras); the
  holomorphic Lee field in a non-Gauduchon gauge.
* **Cited, not re-proved:** the Vaisman cohomology decomposition and transverse Hodge theory (V1);
  b₁ = 1 for Vaisman with a < 0 (V2); semipositivity of d^cθ_V; the Ornea–Verbitsky S¹-criterion
  (via Theorem R3.9(ii); recalled from memory, not re-checked); counter.md Theorem 4 (with its
  citations); Ehresmann; Stein factorisation; Bochner–Montgomery. The Kamishima–Ornea form used in the
  first version is no longer used (it was the source of the false implication).
* **Evidence:** this file; r4_check.py, r4_check.log; r4_lie.py, r4_lie4s.log, r4_lie4u.log,
  r4_lie6s.log (solutions saved in r4_lie_sol_m4_s0.npy, r4_lie_sol_m6_s1.npy); r3_check.py part D;
  a separate check (not included) (.
* **Replay:** §5.
* **Next tests:** (1) the fibration case of Theorem R4.3 for n = 3 (families of Hopf surfaces over an
  elliptic curve; isotriviality and the monodromy in Aut of the fibre); (2) whether a non-Gauduchon
  LCK metric with holomorphic Lee field and non-constant |θ| exists under (H_a); (3) convexity of Lee
  classes along the torus orbits of Lemma R4.9, or a proof of the character form on solvmanifolds;
  (4) the second check check of Lemma R4.5, Theorem R4.6 and Theorem R4.3 is done; still to do: check Theorem R4.6 against the literature (the
  second check recalls a published result of this form), check the S¹-criterion against its source, and
  have Lemma R3.9a and the corrected Prop. R4.3″ checked by a second check; (5) the flat bundles of §1
  with non-diagonalisable f, where Theorem R3.9(ii) gives only a potential and (V) is undecided.
