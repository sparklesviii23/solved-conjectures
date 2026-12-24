# OV Question 47.63, part 3, n ≥ 3: round 3

Status: **not peer reviewed**. The corrections made after the round 4 check (Lemma R3.9a, corrected Theorem R3.9, Prop. R4.3″, R4.4′, R4.7) were checked again by an independent second check. The Ornea–Verbitsky S¹-criterion is the only cited input not checked against its source.
Checked once by an independent second check; the corrections asked for there are applied.

**Correction (after round 4 check).** The round 4 second check found that the
implication (1) ⇒ (2) of the original Theorem R3.9 ("a holomorphic vector field with relatively
compact flow and Re c_V ≠ 0 gives a Vaisman metric") is **false**. Counterexample: the non-diagonal
linear Hopf manifold H_A = (ℂⁿ∖0)/⟨A⟩, A = λ(I + N), λ ∈ (0, 1), N ≠ 0 nilpotent, n ≥ 2
(proof.md Theorem 4). The field V = Dz, D := log A = (log λ)I + log(I + N), has a periodic flow
(exp D = A), so its closure in Aut(H_A) is a circle, and c_V = tr D = n log λ ≠ 0; but H_A carries
no Vaisman metric. What is missing is the relative compactness of the flow of JV (here
z ↦ exp(isD)z, which is not relatively compact). Theorem R3.9 below is the corrected statement:
(i) a Vaisman criterion that uses both V and JV, **proved** (Lemma R3.9a); (ii) "relatively compact
V-flow with Re c_V ≠ 0 ⇒ LCK metric with potential", whose last step is the Ornea–Verbitsky
S¹-criterion, **cited**; (iii) the H_A counterexample. Prop. R3.10, §0 item 5, §4.4 (T′), §5 and
§7 are changed accordingly. The answer "Yes for part 3" claimed from Theorem R3.9 survives (through
(ii)); the claims of a Vaisman metric survive only under the hypotheses of (i).

Proof gaps are marked **GAP**; results
taken from the literature are marked *(cited)*. "OV x.y" refers to arXiv:2208.07188 v6. This file
continues part3_round2.md and part3_higher.md and uses their notation, signs and normalisation
(proof.md normalisation; a < 0 is the case in question; w := −a > 0).

Conventions used below, all as in the earlier files: (H_a) means that the universal cover M̂ carries
a nowhere-zero holomorphic n-form Ω̃ with |γ*Ω̃/Ω̃| = χ(γ)^{−a} = χ(γ)^{w}, where γ*φ = χ(γ)φ for the
conformal factor φ of the Kähler cover (θ = −d log φ). Equivalently (counter.md Lemma A) there is a
volume form μ on M with Ric(μ) = −a d^cθ. On 1-forms, (Jα)(X) := α(JX) and d^cθ := d(Jθ), as in
part3_round2.md §1. On functions d^c f = ε J df for a fixed universal sign ε ∈ {±1}; only the fact
that d^c is ±J∘d is used. The weight bundle of a closed 1-form θ is L_θ; it depends only on [θ].

## 0. Summary

**Statement.** (M, ω, θ) compact LCK, dim_ℂ M = n ≥ 3, [θ] ≠ 0, (H_a) with a < 0. Does M carry an
LCK metric with potential? **Quantifiers** as in part3_round2.md §0: "Yes on a class 𝒞" means every
member of 𝒞 satisfying the hypothesis carries some LCK metric with potential; "vacuous on 𝒞" means
no member of 𝒞 satisfies the hypothesis.

**New results (complete proofs below; n ≥ 2 unless stated).**

1. **Lemma R3.1 (real parts of closed holomorphic 1-forms).** For a closed holomorphic 1-form σ on a
   compact complex manifold: d^c(Re σ) = 0; Re σ exact ⇒ σ = 0; on a compact LCK manifold,
   x[θ] + [Re σ] = 0 forces x = 0 and σ = 0; and L_{θ+Re σ} ≅ L_θ ⊗ (unitary flat), so (H_a)
   is unchanged when the Lee class is moved by [Re σ].
2. **Theorem R3.2 (GAP 1: structure of the Lee class on Γ\G).** M = Γ\G compact, J left-invariant,
   (ω, θ) any LCK structure with (H_a), a ≠ 0. Then the conformal class contains an LCK metric
   ω₁ with Lee form θ₁ = θ_inv + a^{−1} Re σ, where θ_inv = avg θ ≠ 0 is invariant, σ is a closed
   holomorphic 1-form with avg σ = 0, and Ric(μ_inv) = ρ = −a d^cθ₁ = −a d^cθ_inv. The Lee class
   has an invariant representative **iff σ = 0**.
3. **Corollary R3.3 (GAP 1 settled up to holomorphic 1-forms).** On Γ\G with (H_a), a < 0:
   (i) if M has no nonzero closed holomorphic 1-form whose invariant part vanishes (in particular if
   every closed holomorphic 1-form on M is invariant), the answer is **Yes**, by an invariant
   Vaisman metric, and the case is **vacuous** for solvable G;
   (ii) otherwise b₁(M) ≥ 3, and *(using a cited Vaisman fact)* the invariant part [θ_inv] is **not
   the Lee class of any LCK metric on M**. So no averaging procedure can produce an invariant LCK
   structure with Lee form θ_inv in that case: the averaging route asked for in GAP 1 cannot work
   there, and Corollary R2.7 is not available. For solvable G, (H_a) with a < 0 can only occur in
   case (ii).
4. **Theorem R3.6 (GAP 3 closed: Kato manifolds).** Let M be a Kato manifold (global spherical
   shell) built from Kato data (π, σ) with π a non-trivial proper modification of the ball, of any
   type (blow-up type or not), n ≥ 2. Then no cover of M carries a nowhere-zero holomorphic
   n-form. Hence (H_a) fails for **every** a ∈ ℝ and every LCK structure on M. Kato manifolds with
   trivial modification are Hopf manifolds, which carry LCK potentials *(cited)*. So part 3 has
   answer **Yes on all Kato manifolds**, and it is vacuous on those with non-trivial modification.
   Lemma R3.5 (local; it applies to any compact M that contains the full preimage of a non-trivial
   modification of a smooth point) does not apply directly to Kato manifolds: in the standard Kato
   data σ(0) lies over 0, so M need not contain the full preimage of any ball (a minimal Kato surface
   contains no (−1)-curve). Theorem R3.6 adapts the argument of Lemma R3.5 to the open set
   V = π^{−1}(B)∖σ(B̄), with a Hartogs extension across the shell and a maximum-principle step.
5. **Lemma R3.7, Prop. R3.8, Theorem R3.9 (GAP 2: tori in Aut M).** Under (H_a), every holomorphic
   vector field V on M has a constant Ω̃-divergence c_V ∈ ℂ, and for V in a compact torus T ⊂ Aut₀(M)
   one has Re c_V = a·θ_T(V) for every T-invariant Lee form θ_T in [θ] (the value θ_T(V) does not
   depend on the choice of θ_T; see Prop. R3.8). Consequently, for a ≠ 0 (Theorem R3.9, corrected
   after the round 4 check):
   (i) M carries a Vaisman metric with Lee class [θ] **iff** some holomorphic vector field V such
   that V **and** JV both have relatively compact flows has c_V ≠ 0 (complete proof, Lemma R3.9a);
   (ii) if some holomorphic vector field with relatively compact flow has Re c_V ≠ 0, then M carries
   an LCK metric with potential *(the reduction to a circle action is proved; the last step is the
   Ornea–Verbitsky S¹-criterion, cited)*. The non-diagonal Hopf manifolds satisfy the hypothesis of
   (ii) but are not Vaisman, so (ii) cannot be upgraded to a Vaisman conclusion.
   This settles part 3 (**Yes**, through the cited S¹-criterion) on every M whose automorphism group
   contains a compact torus that does not preserve |Ω̃|.
6. **GAP 2, precise sufficient statements** (§4.4): the vanishing statement (V) "(H_a) with a < 0
   ⇒ no nonzero closed holomorphic 1-form" would close GAP 1 completely, and it holds on the
   classes listed in §4.4; two further statements (T′), (P) are isolated.

**What is still open.** The general case of part 3. GAP 1 is reduced to (V) on Γ\G; GAP 2 is open;
GAP 3 is closed. §5 lists the updated profile of a counterexample.

## 1. Closed holomorphic 1-forms and the Lee class

**Lemma R3.1.** Let N be a compact complex manifold of dimension n ≥ 1 and σ a closed holomorphic
1-form on N.

(a) Jσ = iσ, so J(Re σ) = −Im σ. Hence d(J Re σ) = 0, i.e. d^c(Re σ) = 0.
(b) If Re σ is exact, then σ = 0.
(c) Conversely, if η is a real closed 1-form with Jη closed, then σ := η − iJη is a closed
    holomorphic 1-form with Re σ = η.
(d) If (N, ω, θ) is LCK with [θ] ≠ 0 and x[θ] + [Re σ] = 0 in H¹(N, ℝ) for some x ∈ ℝ, then x = 0
    and σ = 0. In particular [θ] is never in the real span of the classes [Re σ].
(e) For every closed real 1-form θ, the weight bundles satisfy L_{θ + Re σ} ≅ L_θ ⊗ U
    holomorphically, with U a unitary flat line bundle. Hence (H_a) holds for the Lee class [θ] iff
    it holds, with the same a, for [θ] + [Re σ].

*Proof.* (a) For a (1,0)-form, σ(JX) = iσ(X). Write σ = η + iη′ with η, η′ real; comparing real
parts of σ(JX) = iσ(X) gives η(JX) = −η′(X), i.e. Jη = −η′. Both η and η′ are closed.

(b) Let Re σ = dg. By (a), d(J dg) = 0, i.e. dd^c g = 0. A pluriharmonic function on a compact
connected manifold is constant, so Re σ = 0 and then Im σ = −J Re σ = 0.

(c) σ is closed, and Jσ = Jη − iJ²η = Jη + iη = i(η − iJη) = iσ, so σ has type (1,0). A closed
(1,0)-form is ∂̄-closed, hence holomorphic.

(d) Let g be the Gauduchon metric of the conformal class, with Lee form θ_g = θ + dh. By counter.md
Lemma B, ∫ d^cθ_g ∧ g^{n−1} = 2π deg_g L > 0, and the integral depends only on [θ] since
∫ d(J df)∧g^{n−1} = ±∫ dd^c f∧g^{n−1} = 0. Now xθ + Re σ = df gives x d^cθ = −d^c(Re σ) + d(J df)
= d(J df) by (a). Integrating against g^{n−1} gives x·2π deg_g L = 0, so x = 0, and then (b) gives
σ = 0.

(e) On M̂ write σ = dF with F holomorphic; then γ*F = F + p(γ), p: Γ → ℂ a homomorphism. The flat
real bundle L_{Re σ} has monodromy e^{±Re p}. The flat complex bundle with monodromy e^{±p} is
holomorphically trivial (its section e^{±F} has no zeros). Hence L_{Re σ} ≅ E_{e^{∓ i Im p}}, a
unitary flat bundle, and L_{θ+Re σ} = L_θ ⊗ L_{Re σ}. (H_a) asks for K ≅ L_θ^{a} ⊗ (unitary flat),
which is therefore unchanged. ∎

## 2. GAP 1: compact quotients Γ\G whose Lee class is not invariant

Setting: G a connected Lie group with a cocompact lattice Γ (so g is unimodular), J left-invariant,
M = Γ\G, n ≥ 2. avg denotes Belgun's symmetrisation (integration over M of the coefficients in a
left-invariant frame). It is a projection Ω^•(M) → Λ^•g*, commutes with d (unimodularity) and with
J, preserves positivity, and induces a left inverse of H^•(g) → H^•(M) (so this map is injective).
μ_inv is an invariant volume form and ρ := Ric(μ_inv) ∈ Λ²g* (part3_higher.md Lemma 4.1).

Theorem R3.2 needs only G connected, while Corollary R2.7, used in Corollary R3.3, assumes G simply
connected. This is no restriction: let p: G̃ → G be the universal cover and Γ̃ := p^{−1}(Γ). Then Γ̃
is a cocompact lattice in G̃, Γ̃\G̃ = Γ\G as complex manifolds (with J lifted, still left-invariant),
and G̃ has the same Lie algebra g, so the invariant forms, avg and μ_inv are unchanged. So Corollary
R2.7 may be applied to Γ̃\G̃ = M.

**Theorem R3.2.** Let (ω, θ) be an LCK structure on M satisfying (H_a) with a ≠ 0. Put
θ_inv := avg θ. Then:

(a) θ_inv is a closed invariant 1-form, θ_inv ≠ 0, and ρ = −a d^cθ_inv.
(b) There is a closed holomorphic 1-form σ on M with avg σ = 0 such that
    θ − θ_inv − a^{−1} Re σ is exact. Hence the conformal class of ω contains an LCK metric ω₁ with
    Lee form θ₁ := θ_inv + a^{−1} Re σ, and for it Ric(μ_inv) = −a d^cθ₁ exactly.
(c) [θ] contains an invariant closed 1-form iff σ = 0. σ is determined by [θ] (and a).
(d) There is an invariant Hermitian metric h on g (automatically Gauduchon) with
    ⟨d^cθ_inv ∧ h^{n−1}⟩ > 0, where ⟨·⟩ is the coefficient of an invariant top form; for it
    deg_h K = a·deg_h L < 0 when a < 0.

*Proof.* (a), (b). By counter.md Lemma A there is a volume form μ = e^{−v}μ_inv with
Ric(μ) = −a d^cθ. Since Ric(e^{−v}μ_inv) = ρ + ½ dd^c v,

  ρ + ½ dd^c v = −a d^cθ.                                                        (1)

Apply avg. It commutes with d and J, so avg(dd^c v) = dd^c(avg v) = 0 (avg v is a constant), and
avg(d^cθ) = d^cθ_inv. Since ρ is invariant, ρ = −a d^cθ_inv. Subtracting from (1):
½ dd^c v = −a d^c(θ − θ_inv), i.e. d J(a(θ − θ_inv) + (ε/2) dv) = 0. So
η := a(θ − θ_inv) + (ε/2) dv is a real closed 1-form with Jη closed. By Lemma R3.1(c),
σ := η − iJη is a closed holomorphic 1-form with Re σ = η, and

  θ = θ_inv + a^{−1} Re σ − (ε/2a) dv.

avg η = a(avg θ − θ_inv) + (ε/2) d(avg v) = 0, so avg σ = avg η − iJ avg η = 0. The conformal change
ω₁ := e^{εv/(2a)}ω has Lee form θ + d(εv/(2a)) = θ₁. Since d^c(Re σ) = 0 (Lemma R3.1(a)),
d^cθ₁ = d^cθ_inv, so Ric(μ_inv) = ρ = −a d^cθ₁. If θ_inv = 0 then ρ = 0, so deg_g K = 0 for every
Gauduchon metric g, and proof.md Lemma 5 gives a = 0, contrary to a ≠ 0.

(c) If σ = 0, then θ − θ_inv is exact. Conversely, if [θ] = [α] with α ∈ Λ¹g* closed, then
θ_inv = avg θ = α + avg(df) = α, so [θ − θ_inv] = 0 and [Re σ] = 0; Lemma R3.1(b) gives σ = 0.
Uniqueness: if σ, σ′ both work, [Re(σ − σ′)] = 0, so σ = σ′.

(d) Let g be the Gauduchon metric of [ω₁]. avg(g^{n−1}) is an invariant positive (n−1, n−1)-form, so
by Michelsohn's linear-algebra lemma it equals h^{n−1} for a unique invariant Hermitian metric h.
Every invariant Hermitian metric on a unimodular algebra is Gauduchon (dd^c h^{n−1} is an exact
invariant top form, hence 0). By Lemma R3.1(d)'s computation and (b),
2π deg_g L = ∫ d^cθ₁ ∧ g^{n−1} = ∫ d^cθ_inv ∧ g^{n−1} = vol·⟨d^cθ_inv ∧ h^{n−1}⟩ (the integrand
d^cθ_inv is invariant, so only the average of g^{n−1} enters). This is > 0 by counter.md Lemma B.
The same computation with ρ gives deg_g K = deg_h K = a deg_h L. ∎

**Remark (what invariance of ρ forces).** The task suggested that invariance of ρ might force the Lee
class to be invariant. Theorem R3.2 shows what it forces exactly: the non-invariant part of the Lee
class is a^{−1}[Re σ] for a closed holomorphic 1-form σ, and nothing more can be extracted from (1).
Non-invariant closed holomorphic 1-forms do exist on some Γ\G with left-invariant J
(Remark R3.4), so (1) alone does not decide GAP 1.

**Corollary R3.3 (GAP 1 dichotomy).** Let M = Γ\G, J left-invariant, n ≥ 2, and let (ω, θ) be LCK
with (H_a), a < 0. Let σ be the form of Theorem R3.2.

(i) If σ = 0, then (Corollary R2.7) M carries an invariant Vaisman metric with Lee class [θ], hence
    an LCK metric with potential, and G is not solvable (Theorem R2.6). σ = 0 holds in particular
    whenever M has no nonzero closed holomorphic 1-form with zero average, e.g. whenever every closed
    holomorphic 1-form on M is invariant, i.e. whenever
    dim_ℂ{closed holomorphic 1-forms on M} = dim_ℂ{closed (1,0)-forms in g*_ℂ}.
(ii) If σ ≠ 0, then b₁(M) ≥ 3, and [θ_inv] satisfies (H_a) but is not the Lee class of any LCK
    metric on M, provided the following cited fact holds: *a compact Vaisman manifold with (H_a),
    a < 0, has b₁ = 1 (cited)*.
(iii) Consequently, for solvable G, (H_a) with a < 0 implies σ ≠ 0: such an M must carry a nonzero
    closed holomorphic 1-form with zero average. If no such form exists, the solvable case is vacuous.

*Proof.* (i) is Corollary R2.7 plus Theorem R2.6; the criterion follows from avg σ = 0 (an invariant
form with zero average is 0) and the fact that avg restricted to closed holomorphic 1-forms is a
projection onto the invariant ones.

(ii) [θ_inv], [Re σ], [Im σ] = [Re(−iσ)] are linearly independent: if x[θ_inv] + [Re((y − iz)σ)] = 0,
then x[θ] + [Re((y − iz)σ − x a^{−1}σ)] = 0 by Theorem R3.2(b), so x = 0 by Lemma R3.1(d), and then
y = z = 0 by Lemma R3.1(b). So b₁ ≥ 3. By Lemma R3.1(e) and Theorem R3.2(b), K ≅ L_{θ_inv}^{a} ⊗
(unitary flat), i.e. (H_a) holds for [θ_inv]. Suppose an LCK metric ω′ on M had Lee class [θ_inv].
The metric ω′ need not be invariant, but its Lee class contains the invariant form θ_inv, so
Corollary R2.7 (with G replaced by G̃ as above) applies and gives an invariant Vaisman metric with (H_a),
a < 0. By the cited fact b₁(M) = 1, contradicting b₁ ≥ 3.

(iii) By Theorem R2.6, σ = 0 is impossible when G is solvable. ∎

The cited fact in (ii): proof.md Theorem 1A gives a Vaisman metric with transverse Ricci form
Ric^T = w ω₀, transversally positive. Basic harmonic 1-forms of the (Riemannian, taut) canonical
foliation then vanish by the transverse Bochner argument, and for compact Vaisman manifolds
H¹(M) = ℝ[θ] ⊕ H¹_B (Vaisman; Tsukada). This is the statement used in part3_higher.md §5. It enters
only (ii), not (i) or (iii).

**What this settles in GAP 1.** On Γ\G with left-invariant J, GAP 1 is exactly the case "M carries
a nonzero closed holomorphic 1-form with zero average". In that case the Lee class sits off the
invariant subspace in the direction a^{−1}[Re σ], the invariant class [θ_inv] has the right
canonical-bundle relation but is not a Lee class, and Lemma R2.1 has no invariant LCK structure to
act on. Whether this case actually occurs with a < 0 is **open (GAP 1′)**. It is excluded by the
vanishing statement (V) of §4.4.

**Remark R3.4 (non-invariant closed holomorphic 1-forms exist).** Let G be the universal cover of
E(2) times ℝ, with Lie algebra spanned by E_t, E_x, E_y, E_s, [E_t, E_x] = E_y, [E_t, E_y] = −E_x.
Let J E_t = E_s and J E_x = E_y, and Γ = ⟨(2π, 0, 0), (0, 1, 0), (0, i, 0), (0, 0, 1)⟩ in
coordinates (t, z, s). J is integrable, Γ\G = T⁴, and σ = dz is a closed holomorphic 1-form whose
coefficients in the invariant coframe are e^{it} and i e^{it}, with average 0 (r3_check.py, part B).
This M is a complex torus, hence Kähler, not LCK. It only shows that the space of closed holomorphic
1-forms with zero average can be nonzero on Γ\G with left-invariant J. No LCK example with σ ≠ 0
was found.

## 3. GAP 3: Kato manifolds of any type

**Lemma R3.5 (exceptional obstruction).** Let N be a complex manifold of dimension n ≥ 2, W ⊂ N an
open subset, D a connected complex manifold of dimension n, and π: W → D a proper holomorphic
bimeromorphic map that is not biholomorphic. Then W carries no nowhere-zero holomorphic n-form.
Consequently: if a compact complex manifold M contains such a W, then no cover of M carries a
nowhere-zero holomorphic n-form, K_M is not flat, and (H_a) fails for every a ∈ ℝ and every LCK
structure on M.

*Proof.* Suppose Ω is a nowhere-zero holomorphic n-form on W. Shrinking D to a coordinate ball
around a point of π(Exc π) and W to its preimage, we may assume D ⊂ ℂⁿ with coordinates z. Let
E := {x ∈ W : dπ_x is not invertible}, the zero divisor of π*(dz₁∧…∧dz_n). E ≠ ∅: otherwise π is a
proper local biholomorphism of degree 1, hence biholomorphic. Put g := π*(dz₁∧…∧dz_n)/Ω, a
holomorphic function on W whose zero set is exactly E. Let S := π(E). π is biholomorphic over D∖S,
and S has codimension ≥ 2 in D (the image of the exceptional set of a proper bimeromorphic map onto
a normal space). So h := g∘π^{−1} on D∖S extends holomorphically to D (Riemann–Hartogs), and
g = π*h. h vanishes on S ≠ ∅, and h ≢ 0. Its zero set Z(h) is a hypersurface, of pure codimension 1,
so Z(h) ⊄ S. Take z ∈ Z(h)∖S. Then π^{−1}(z) ∉ E and g(π^{−1}(z)) = 0, a contradiction.

For the consequence: W ≅ π^{−1}(ball) is simply connected (W∖E ≅ ball∖S is simply connected, as S
has real codimension ≥ 4, and π₁(W∖E) → π₁(W) is onto because E has real codimension 2). So every
cover of M contains a homeomorphic copy of W, biholomorphic to W. A nowhere-zero holomorphic n-form
on the universal cover would restrict to one on W. (H_a) for any a requires such a form on M̂. A flat
line bundle pulls back to a holomorphically trivial bundle on M̂, so K_M is not flat. ∎

Lemma R3.5 covers every M that contains a point blow-up, or more generally any compact divisor that
contracts to a smooth point. This extends the blow-up argument of part3_higher.md §5, and it gives
the stronger conclusion that (H_a) fails for every a.

Lemma R3.5 does **not** apply directly to Kato manifolds. In the standard Kato data σ(0) ∈ π^{−1}(0),
so σ(B̄) meets the exceptional set, and M need not contain the full preimage of any ball; for
example, a minimal Kato surface contains no (−1)-curve. Theorem R3.6 therefore adapts the argument
of Lemma R3.5 to the open set V = π^{−1}(B)∖σ(B̄), which every Kato manifold contains.

**Kato data.** Let B ⊂ ℂⁿ be the unit ball, n ≥ 2, π: B̂ → B a proper modification that is
biholomorphic over B∖S for a compact S ⊂ B, and σ a holomorphic embedding of a neighbourhood of B̄
into B̂ = π^{−1}(B). The Kato manifold M is obtained from π^{−1}(B̄)∖σ(B) by identifying
π^{−1}(∂B) with σ(∂B) through σ∘π. The usual definition takes S = {0} and σ(0) ∈ π^{−1}(0). Neither
condition is used below.

**Theorem R3.6 (Kato manifolds).** Let M be a Kato manifold with Kato data (π, σ) as above, n ≥ 2.

(a) If π is not biholomorphic (any modification, of blow-up type or not), then no cover of M carries
    a nowhere-zero holomorphic n-form. So K_M is not flat, and (H_a) fails for every a ∈ ℝ and every
    LCK structure on M.
(b) If π is biholomorphic, M is a Hopf manifold (ℂⁿ∖0)/⟨f⟩ with f a holomorphic contraction
    *(Kato; cited)*, and Hopf manifolds carry LCK metrics with potential *(OV; cited)*.

So part 3 has answer **Yes** on the class of all Kato manifolds. On those with non-trivial
modification it is **vacuous**. This closes GAP 3 of part3_round2.md.

*Proof of (a).* V := π^{−1}(B)∖σ(B̄) is an open subset of M. It is simply connected, since B̂ is
simply connected (as in the proof of Lemma R3.5) and removing a closed ball of real codimension 0
from a manifold of real dimension ≥ 4 does not change π₁. So, as in Lemma R3.5, it suffices to show
that V carries no nowhere-zero holomorphic n-form. Suppose Ω is one, and put
g := π*(dz₁∧…∧dz_n)/Ω, holomorphic on V, with zero set E ∩ V, where E is the critical divisor of π
as in Lemma R3.5.

* *Extension.* σ is defined on B_{1+δ} for some δ > 0, with σ(B_{1+δ}) ⊂ π^{−1}(B). Then
  σ(B_{1+δ}∖B̄) ⊂ V, and g∘σ extends from the shell B_{1+δ}∖B̄ to B_{1+δ} (Hartogs, n ≥ 2). So g
  extends to a holomorphic function ĝ on B̂. As in Lemma R3.5, ĝ = π*h with h holomorphic on B.
* *A zero on E ∩ V.* E is a non-empty compact hypersurface of B̂, since π is not biholomorphic and
  E ⊂ π^{−1}(S). E ⊄ σ(B̄): σ(B_{1+δ}) is biholomorphic to a ball, hence Stein, and a Stein manifold
  contains no compact analytic subset of positive dimension. Take x ∈ E∖σ(B̄) ⊂ V. Then g(x) = 0,
  so h(p) = 0 for p := π(x), and h ≢ 0.
* *Contradiction.* Choose r < 1 with S ∪ π(σ(B̄)) ⊂ B_r (both are compact in B). The irreducible
  component of Z(h) through p is a closed hypersurface of B of positive dimension. By the maximum
  principle for |z|² on it, it is not contained in B̄_r, so it contains a point z with r < |z| < 1.
  Then z ∉ S, π^{−1}(z) ∈ V∖E (as π^{−1}(B∖B̄_r) is disjoint from σ(B̄)), and g(π^{−1}(z)) = h(z) = 0.
  But g has no zeros on V∖E. Contradiction. ∎

**Check against known cases.** For Kato surfaces with b₂ > 0, c₁² = −b₂ ≠ 0, so K is not flat,
consistent with (a). For the blow-up type in dimension ≥ 3, part3_higher.md §5 found c₁(K)_ℝ ≠ 0.
A non-blow-up example in dimension 3 is the toric modification that blows up 0 and then a
torus-invariant line in the exceptional ℙ². It has exceptional divisors E₁, E₂ over 0 with
discrepancies 2 and 3. r3_check.py part A verifies the charts, the subdivision, and that the
Jacobian of π vanishes on E₁ and E₂ to orders 2 and 3. This example only illustrates the theorem.
It is not an input of the proof: there E is defined as the zero set of π*dz, so nothing about
the example is used.

## 4. GAP 2: the general case

### 4.1 The divergence character

**Lemma R3.7.** Let (M, ω, θ) be compact LCK with (H_a), and Ω̃ as in (H_a) for the weight χ of
[θ]. Ω̃ is unique up to a constant factor. For every real holomorphic vector field V on M, with lift
Ṽ to M̂, one has L_Ṽ Ω̃ = c_V Ω̃ for a constant c_V ∈ ℂ. The map V ↦ c_V is a character of the
Lie algebra 𝔥𝔬𝔩(M) (c_{[V,W]} = 0), and c_{JV} = i c_V.

*Proof.* Uniqueness: Ω̃′/Ω̃ = e^{G} with G holomorphic on M̂ and |γ*e^{G}/e^{G}| = 1, so the periods
of dG are imaginary. Then Re dG is exact on M (Lemma R3.1(b) applied to the closed holomorphic
1-form dG, which descends), so dG = 0. Next, L_Ṽ Ω̃ = d ι_{Ṽ^{1,0}} Ω̃ is a holomorphic n-form, so it
equals fΩ̃ with f holomorphic on M̂. Since Ṽ commutes with deck transformations and γ*Ω̃ = c(γ)Ω̃ with
c(γ) ∈ ℂ^*, f is Γ-invariant, so it is a holomorphic function on compact M, hence constant. Then
c_{[V,W]} = V(c_W) − W(c_V) = 0, and (JV)^{1,0} = iV^{1,0} gives c_{JV} = i c_V. ∎

### 4.2 Compact tori

**Prop. R3.8.** In the setting of Lemma R3.7, let T ⊂ Aut₀(M) be a compact torus, and ω_T a
T-invariant LCK metric with Lee form θ_T ∈ [θ] (θ_T is then T-invariant). Such an ω_T exists:
average over T a metric in the class whose Lee form is the T-average of θ. Then, for every
ζ ∈ Lie T, θ_T(ζ) is constant, and

  Re c_ζ = a·θ_T(ζ) = −w θ_T(ζ).

Moreover θ_T(ζ) is the same for every T-invariant closed 1-form θ_T ∈ [θ], so the identity holds
for each of them. Indeed, two such forms differ by df, and L_ζ df = 0 gives d(ζf) = 0, so ζf is a
constant. It vanishes at a maximum of f, so ζf = 0.

*Proof.* T acts trivially on H¹(M). For a closed θ′ ∈ [θ], its T-average θ_T = θ′ + df is
T-invariant. If ω′ is LCK with Lee form θ_T, then t*ω′ is LCK with Lee form θ_T for t ∈ T, and so is
the average ω_T. L_ζθ_T = 0 gives d(θ_T(ζ)) = 0. Let φ_T be the conformal factor of ω_T on M̂, so
θ_T = −d log φ_T and ζ̃φ_T = −θ_T(ζ)φ_T. The function

  e^{u_T} := i^{n²} Ω̃∧Ω̄̃ / (π*ω_Tⁿ · φ_T^{2w})

is Γ-invariant (weights χ^{2w}/χ^{2w}; the weight χ depends only on [θ]), so it descends to M. ζ
preserves ω_T, so ζ(u_T) = 2 Re c_ζ + 2w θ_T(ζ), a constant. At a maximum of u_T it is 0. ∎

**Lemma R3.9a (Vaisman criterion from a torus containing V and JV; no (H_a) needed).** Let
(M, ω, θ) be a compact LCK manifold, n ≥ 2, and T ⊂ Aut₀(M) a compact torus whose Lie algebra 𝔱
contains V and JV for some real holomorphic vector field V. Let ω_T be a T-invariant LCK metric with
Lee form θ_T ∈ [θ] (as in Prop. R3.8; the values θ_T(ζ), ζ ∈ 𝔱, are constants that do not depend on
the choice of θ_T, and this part of Prop. R3.8 does not use (H_a)). If (θ_T(V), θ_T(JV)) ≠ (0, 0),
then:
(a) U := θ_T(V)V + θ_T(JV)JV ∈ 𝔱 satisfies θ_T(JU) = 0 and θ_T(U) = κ := θ_T(V)² + θ_T(JV)² > 0;
(b) on the universal cover M̂, with ω̂ = φ_T π*ω_T (θ_T = −d log φ_T) and Û the lift of U, the
    function ψ̂ := κ^{−2}|Û|²_{ω̂} is positive, satisfies ψ̂∘γ = χ(γ)ψ̂ for every deck transformation
    γ, and dd^c ψ̂ = ω̂. So ω_T is an LCK metric with (automorphic, positive) potential;
(c) ω′ := κ²ω_T/|U|²_{ω_T} is a Vaisman metric on M with Lee class [θ].

*Proof.* Sign conventions as in part3_round4.md: ω(Y, Z) = g(JY, Z), (Jα)(Y) = α(JY), d^c f = −J df.

(a) JU = θ_T(V)JV − θ_T(JV)V, so θ_T(JU) = θ_T(V)θ_T(JV) − θ_T(JV)θ_T(V) = 0, and θ_T(U) = κ.
U and JU lie in 𝔱 because V, JV do.

(b) Every ζ ∈ 𝔱 preserves ω_T and θ_T, and dφ_T = −φ_Tθ_T, so the lift satisfies
L_ζ̂ ω̂ = (ζ̂φ_T/φ_T) ω̂ = −θ_T(ζ) ω̂. Hence L_Û ω̂ = −κω̂ and L_{JÛ} ω̂ = 0 (the lift of JU is JÛ).
Since Û is holomorphic, L_Û g̃ = −κ g̃ for the Kähler metric g̃ of ω̂. From ω̂(JÛ, Y) = g̃(J²Û, Y) we
get ι_{JÛ}ω̂ = −Û^♭, and d ι_{JÛ}ω̂ = L_{JÛ}ω̂ = 0, so Û^♭ is closed. For any vector field,
∇Û^♭ = ½ L_Û g̃ + ½ dÛ^♭; here this gives ∇_Y Û = −(κ/2) Y for all Y. Therefore
d|Û|²(Y) = 2g̃(∇_Y Û, Û) = −κ Û^♭(Y), i.e. d|Û|² = −κ Û^♭. Next,
(JÛ^♭)(Y) = g̃(Û, JY) = −g̃(JÛ, Y) = −ω̂(Û, Y), so JÛ^♭ = −ι_Û ω̂ and
d^c|Û|² = −J d|Û|² = κ JÛ^♭ = −κ ι_Û ω̂. Hence dd^c|Û|² = −κ d ι_Û ω̂ = −κ L_Û ω̂ = κ² ω̂, i.e.
dd^c ψ̂ = ω̂. Positivity: θ_T(U) = κ ≠ 0 at every point, so U has no zeros and ψ̂ > 0. Automorphy:
Û commutes with the deck group and γ*ω̂ = χ(γ)ω̂, so |Û|²_{ω̂}∘γ = χ(γ)|Û|²_{ω̂}.

(c) ψ̂ = κ^{−2}φ_T|U|²_{ω_T}, so ω′ = ω̂/ψ̂ descends to M. It is LCK with Lee form
θ′ = −d log ψ̂ = θ_T − d log(κ^{−2}|U|²_{ω_T}), so [θ′] = [θ_T] = [θ]. Let g′ = g̃/ψ̂ (on M̂). Using
L_Û g̃ = −κ g̃ and Û(ψ̂) = d ψ̂(Û) = −κψ̂:
L_Û g′ = −κ g̃/ψ̂ + κψ̂ g̃/ψ̂² = 0, so U is Killing for g′. Also θ′ = −d log ψ̂ = κ Û^♭/|Û|² =
κ^{−1} g′(Û, ·), so the g′-dual of θ′ is κ^{−1}U, a Killing field. θ′ is closed, so ∇′θ′ is
symmetric; its dual is Killing, so ∇′θ′ is skew. Hence ∇′θ′ = 0 and ω′ is Vaisman. ∎

Check: on the standard Hopf manifold with ω̂ = dd^c|z|², V the Euler field, θ_T(V) = −2,
θ_T(JV) = 0, U = −2V, κ = 4, and κ^{−2}|Û|²_{ω̂} = |z|² (r3_check.py part E checks the identity
|Û|²_{g̃} = κ²ψ behind (b), with these sign conventions, on a non-radial homogeneous potential).

**Theorem R3.9 (torus criterion; corrected after the round 4 check).** Let (M, ω, θ) be compact LCK
with (H_a), a ≠ 0, n ≥ 2.

(i) *(complete proof)* The following are equivalent:
   (1′) there is a real holomorphic vector field V on M such that the flows of V and of JV both have
        compact closure in Aut(M), and c_V ≠ 0;
   (2) M carries a Vaisman metric whose Lee class is [θ].
(ii) *(reduction proved, last step cited)* If
   (1) there is a real holomorphic vector field V on M whose flow has compact closure in Aut(M) and
       Re c_V ≠ 0,
   then M carries an LCK metric with potential. Equivalently: if Aut₀(M) contains a compact torus T
   on which Re c does not vanish identically (a torus that does not preserve |Ω̃|), then M carries an
   LCK metric with potential. The Lee class of that metric is not determined here.
(iii) (1) does **not** imply (2): the non-diagonal Hopf manifolds H_A (below) satisfy (1) and are
   not of Vaisman type. (1′) implies (1).

In particular, part 3 has answer **Yes** on every M (with (H_a), a < 0) whose automorphism group
contains a compact torus T on which Re c does not vanish identically, i.e. a torus that does not
preserve |Ω̃| (by (ii); its last step is the cited S¹-criterion). If the torus contains V and JV
with c_V ≠ 0, the answer is Yes by a Vaisman metric with Lee class [θ], with a complete proof (by (i)).

*Proof.* (i), (1′) ⇒ (2). The flows of V and JV commute ([V, JW] = J[V, W] for holomorphic V, W).
Their closures T_V, T_{JV} are compact and commute, so the closure T of the group they generate lies
in the compact group T_V T_{JV}. T is a compact connected abelian subgroup of the Lie group Aut(M)
*(Bochner–Montgomery, cited)*, hence a torus, and V, JV ∈ 𝔱. By Prop. R3.8,
Re c_V = a θ_T(V) and Re c_{JV} = a θ_T(JV). By Lemma R3.7, c_{JV} = i c_V, so
Re c_{JV} = −Im c_V. Hence c_V ≠ 0 gives (θ_T(V), θ_T(JV)) ≠ (0, 0), and Lemma R3.9a(c) gives a
Vaisman metric with Lee class [θ].

(i), (2) ⇒ (1′). Let ω′ be Vaisman with Lee form θ′ ∈ [θ] and Lee field X. X is parallel, hence
Killing, and holomorphic *(standard Vaisman fact, cited)*. Then JX is holomorphic and Killing (the
computation in the proof of Prop. R3.10 below; it uses only that X is a holomorphic Lee field). So
both flows lie in the compact group Isom(M, g′) ∩ Aut(M). The closure T of the group they generate
preserves ω′, hence θ′, so θ_T = θ′ in Prop. R3.8 and Re c_X = a θ′(X) = a|θ′|²_{g′} ≠ 0 (|θ′| is a
non-zero constant since θ′ is parallel and [θ′] ≠ 0). So c_X ≠ 0 and V := X satisfies (1′).

(ii). Let T be the closure of the flow of V, a compact torus (Bochner–Montgomery, cited), and ω_T,
θ_T as in Prop. R3.8. Then θ_T(V) = Re c_V/a ≠ 0. The kernel Λ of exp: 𝔱 → T is a lattice that spans
𝔱. The linear form θ_T|_𝔱 is non-zero, so it is non-zero on some ζ ∈ Λ. The one-parameter group
S := {exp(sζ)} is a circle (exp ζ = e), it acts holomorphically on M and preserves ω_T, and the lift
ζ̂ of ζ to the Kähler cover (M̂, ω̂_T) satisfies L_ζ̂ ω̂_T = −θ_T(ζ) ω̂_T with θ_T(ζ) a non-zero
constant. So the lifted action is by holomorphic homotheties that are not isometries. Now apply:

*Ornea–Verbitsky S¹-criterion (CITED, recalled from memory; the source and its exact hypotheses
were not re-checked and no literature search was made).* Let (M, ω, θ) be a compact LCK manifold
with a holomorphic action of S¹ that preserves ω. If the lift of the action to the Kähler cover
(M̂, ω̂) does not act by isometries of ω̂ (equivalently, θ(ζ) ≠ 0 for the generator ζ; θ(ζ) is then a
non-zero constant), then M carries an LCK metric with potential.

This gives an LCK metric with potential on M. The second formulation of (ii) is the same statement:
V ∈ 𝔱 with θ_T(V) ≠ 0 has its flow inside T.

(iii). For (1′) ⇒ (1): if Re c_V = 0, then Re c_{JV} = −Im c_V ≠ 0, and JV has relatively compact flow.
The counterexample: let A = λ(I + N), λ ∈ (0, 1), N ≠ 0 nilpotent, n ≥ 2, H_A = (ℂⁿ∖0)/⟨A⟩, and
D := log A = (log λ)I + log(I + N) (a finite series). D commutes with A and exp D = A, so the flow
z ↦ exp(sD)z of V := Dz descends to H_A and has period 1 there: its closure in Aut(H_A) is a circle.
dz₁∧…∧dz_n satisfies |A*(dz)/dz| = λⁿ, a positive power of the weight of A, so by uniqueness
(Lemma R3.7) it is the form Ω̃ of (H_a), and c_V = tr D = n log λ, Re c_V ≠ 0. So (1) holds. H_A is LCK
with potential, satisfies (H_a) with a < 0, and is **not** of Vaisman type (proof.md Theorem 4, from
OV, cited). So (2) fails. Consistently, (1′) fails for V: the flow z ↦ exp(isD)z of JV is not
relatively compact. Indeed, a sequence of automorphisms of H_A induced by linear maps g_k commuting
with A converges in Aut(H_A) only if, after composing with suitable powers A^{m_k} (deck
transformations of the universal cover ℂⁿ∖0, n ≥ 2), the lifts converge. Suppose {exp(isD)} were
relatively compact, and take any sequence s_k → ∞. A subsequence converges in Aut(H_A), so for suitable
integers m_k the matrices B_k := A^{m_k}exp(is_kD) converge to an invertible matrix B. Then
|det B_k| = λ^{n m_k}·|e^{is_k n log λ}| = λ^{n m_k} converges to |det B| ∈ (0, ∞), so m_k is eventually
constant, m_k = m, and exp(is_kD) = A^{−m}B_k stays bounded. Since s_k → ∞ was arbitrary, exp(isD) would
be bounded for s ≥ 0. But exp(isD) = λ^{is} exp(is log(I + N)) has entries that grow polynomially in s
(for n = 2 the (1,2) entry is λ^{is}·is). r3_check.py part D checks these facts exactly. ∎

**Remark (what the old proof missed).** The old proof of (1) ⇒ (2) was correct up to the citation:
ω_T exists, V is Killing for ω_T, and the lift of V is a non-isometric homothety of ω̂_T. The cited
"Kamishima–Ornea" form (holomorphic conformal flow with non-isometric homothetic lift ⇒ Vaisman) does
not hold with these hypotheses, as H_A shows. What separates the Vaisman case is that JV is also
Killing for an invariant metric, which makes Û^♭ closed and the cover a Kähler cone (Lemma R3.9a).
The old remark here ("on a non-diagonal Hopf manifold the Euler field has a non-relatively-compact
flow, so the compactness hypothesis cannot be dropped") was a wrong diagnosis: on H_A the field
log A has a periodic flow with Re c ≠ 0, and the hypothesis that fails is the relative compactness of
the JV-flow. Check on the standard Hopf manifold: the Euler field has c_V = n, θ(V) = −2 and
a = −n/2, so Re c_V = a θ(V) (r3_check.py part C).

### 4.3 Holomorphic Lee field: partial result and failed attempt

**Prop. R3.10.** Let (M, ω, θ) be LCK with (H_a), a ≠ 0, and suppose its Lee field X = θ^♯ is
holomorphic. Then JX is a holomorphic Killing field of ω, preserves φ, and is Hamiltonian on the
Kähler cover with ι_{JX}ω̃ = dφ (sign as in §0). Let T be the closure of its flow. If θ(ζ) ≠ 0 for
some ζ ∈ Lie T, then M carries an LCK metric with potential *(through Theorem R3.9(ii), whose last
step is the cited S¹-criterion)*. If moreover the flow of X is relatively compact in Aut(M), then M
carries a Vaisman metric with Lee class [θ] (complete proof: part3_round4.md Prop. R4.7, via Lemma
R3.9a).

(Corrected after the round 4 check: the earlier conclusion "Vaisman metric with Lee class [θ]" in the
first case rested on the false implication (1) ⇒ (2) of the old Theorem R3.9.)

*Proof.* L_{JX}ω = −dθ + ι_{JX}(θ∧ω) = θ(JX)ω + θ∧θ = 0, using ι_{JX}ω = −θ and θ(JX) = 0 (as in
part3_round2.md Lemma R2.1(g)). JX is holomorphic because X is, so JX is Killing. JX φ = −φθ(JX) = 0,
and ι_{JX}ω̃ = φ ι_{JX}ω = −φθ = dφ. T ⊂ Isom(M, ω) preserves θ. If θ(ζ) ≠ 0 for some ζ ∈ Lie T,
then Prop. R3.8 with θ_T = θ gives Re c_ζ = aθ(ζ) ≠ 0, and the flow of ζ lies in T, so Theorem
R3.9(ii) applies. The last sentence is part3_round4.md Prop. R4.7. ∎

**Failed attempt, recorded.** If θ vanishes on Lie T (for instance T is the circle generated by JX),
every element of T lifts to an isometry of ω̃ that fixes φ, and Theorem R3.9 gives nothing. In that
case the question is whether the Hamiltonian φ of the holomorphic Killing field JX is strictly
plurisubharmonic. Since X = −grad_{ω̃} φ is holomorphic, the Hessian of φ is J-invariant, but its
sign was not determined. Using the identity div_{ωⁿ}X = 2 Re c_X + 2w|θ|² − Xu (from Lemma R3.7 and
part3_higher.md Lemma 1.1) did not decide it either.

### 4.4 Precise statements that would suffice

* **(V) Vanishing of closed holomorphic 1-forms.** *If (M, ω, θ) is compact LCK with (H_a), a < 0,
  then M carries no nonzero closed holomorphic 1-form.*
  By Corollary R3.3, (V) implies **Yes on every Γ\G with left-invariant J** and vacuity for solvable
  G; this closes GAP 1. (V) is known on these classes: Hopf manifolds, linear or not (b₁ = 1 and
  Lemma R3.1(d)); Vaisman manifolds with a < 0 (cited b₁ = 1); Γ\G with invariant Lee class
  (Corollary R2.7 and the same fact); and trivially on every class where the hypothesis is vacuous.
  It was **not** checked on general LCK manifolds with potential and a < 0. (V) is the analogue of
  "Fano manifolds have no holomorphic 1-forms". A proof would need a vanishing theorem for
  holomorphic 1-forms under the transversally positive condition K ≅ L^{−w} ⊗ (unitary flat). For
  example, it would follow from a Bochner formula for holomorphic 1-forms on the Kähler cover with
  a sign controlled by w > 0. **GAP**: no such formula was found. Pointwise, Ric(ω̃) =
  (w − n/2) dd^c log φ + ½ dd^c u has no sign.
* **(T′) Non-compact flows.** *If (H_a) holds with a < 0 and some holomorphic vector field V on M has
  Re c_V ≠ 0, then M carries an LCK metric with potential.* Theorem R3.9(ii) gives this when the
  flow of V is relatively compact (last step cited: the Ornea–Verbitsky S¹-criterion). The
  non-diagonal Hopf manifolds H_A are an instance of that relatively compact case (V = log A has a
  periodic flow), and there the conclusion is "potential" without "Vaisman" (Theorem R3.9(iii)).
  The case of a flow that is not relatively compact is **open**.
* **(P) Potential criterion** (part3_higher.md Prop. 1.2(c), unchanged): Yes for M with Lee class
  [θ] iff some volume form μ satisfies w^{−1}Ric(μ) + θ_μ∧Jθ_μ > 0 with θ_μ = −d log F_μ. This is an
  exact reformulation, not a reduction.

## 5. What remains for part 3

Combining part3_higher.md, part3_round2.md and this file, a counterexample (M, ω, θ), n ≥ 3, must
satisfy all of the following:

* K_M flat, deg_g K < 0, c₁(M)_ℝ = 0, kod M = −∞, no volume form with Ric ≤ 0 (Lemma N);
* M contains no open subset that is the full preimage of a non-trivial modification of a smooth
  point (Lemma R3.5): no blow-ups, no contractible exceptional divisors;
* M is not a Kato manifold (Theorem R3.6), not OT, not a product with a curve or a Kähler factor,
  not Vaisman, not toric, not a nilmanifold;
* every compact torus in Aut₀(M) preserves |Ω̃| (Theorem R3.9(ii); its last step is the cited
  S¹-criterion); no compact torus in Aut₀(M) contains V and JV with c_V ≠ 0 (Theorem R3.9(i),
  complete proof); in particular M is not of Vaisman type;
* if M = Γ\G with left-invariant J: M carries a nonzero closed holomorphic 1-form σ with zero
  average, b₁(M) ≥ 3, and [θ_inv] is not a Lee class (Corollary R3.3(ii), cited fact). This
  contradicts (V).

Open items: **GAP 1′** (decide (V) on Γ\G, or find an LCK Γ\G with a non-invariant closed
holomorphic 1-form and a < 0); **GAP 2** (the general case; (V), (T′)); the minor GAP of
part3_round2.md §4 (v = 0 for solvable algebras) is unchanged. **GAP 3 is closed.**

## 6. Evidence and replay

Python: `python3 -I`, run from
`state/jobs/bucharest-unsolved/solve/OV47-63`, one core (OMP_NUM_THREADS=1), a few seconds.

```
OMP_NUM_THREADS=1 python -I r3_check.py > r3_check.log    # ends with "ALL PASS"
```

r3_check.py (sympy) checks the following.
* Part A (Theorem R3.6, the example of a non-blow-up modification): the five charts of the toric
  modification of ℂ³ (blow up 0, then the line given by the cone {(1,1,1), e₃}) are unimodular and
  subdivide the orthant. Both exceptional rays lie over 0, and the Jacobian of each chart is
  ± x^{(|r|₁ − 1)} with exponents 2 and 3 on E₁ and E₂ (discrepancies).
* Part B (Remark R3.4): the brackets of the frame, the integrability of J, that dz has type (1,0),
  that dz is closed (dσ computed symbolically, in coordinates and on all frame pairs), and that its
  coefficients in the invariant coframe are non-constant with average 0 over Γ\G.
* Part C (Prop. R3.8): Re c_V = w k for the Euler field on the standard Hopf manifold.
* Part D (Theorem R3.9(iii), the H_A counterexample, added after the round 4 check), exactly in
  sympy for n = 2, 3 with N the standard nilpotent Jordan block and λ symbolic: D = log A is a finite
  series, exp(D) = A, [D, A] = 0, c_V = tr D = n log λ; the flow exp(isD) of JV has an entry
  λ^{is}·is (polynomial growth), and |det exp(isD)| = 1.
* Part E (Lemma R3.9a(b), the potential identity), in real coordinates with the conventions of
  Lemma R3.9a: on ℂ² minus {z₁z₂ = 0}, ω̂ = dd^cψ for the non-radial potential
  ψ = |z₁|^{2q₁} + |z₂|^{2q₂} + b|z₁|^{q₁}|z₂|^{q₂} (d₁ = −1, d₂ = −3/2, κ = 3, q_j = κ/(2|d_j|),
  b = 1/5), which is homogeneous of weight −κ for the real flow of Û = D′z, D′ = diag(d₁, d₂), and
  invariant under JÛ. sympy verifies Ûψ = −κψ, (JÛ)ψ = 0 and |Û|²_{g̃} = κ²ψ exactly, so
  dd^c(κ^{−2}|Û|²) = ω̂; and g̃ > 0 at a sample point (which also fixes the sign conventions). This
  checks the constants of Lemma R3.9a(b) on an example; it is not an input of the proof.

The proofs of Theorems R3.2, R3.6, R3.9 and Lemma R3.9a are analytic and do not depend on these
scripts. The scripts check the computational inputs and the examples.

## 7. Handoff

* **Goal:** part 3 of OV Question 47.63 for n ≥ 3, GAPs 1–3 of part3_round2.md.
* **Assumptions:** reading (W), a < 0, [θ] ≠ 0, proof.md normalisation.
* **Results:** GAP 3 closed (Theorem R3.6: Kato manifolds with non-trivial modification violate
  (H_a) for every a; trivial modification gives Hopf, which has potential). GAP 1 reduced: on Γ\G,
  the Lee class is invariant iff a certain closed holomorphic 1-form σ vanishes (Theorem R3.2). If
  σ ≠ 0, the invariant part is not a Lee class, so averaging cannot work (Corollary R3.3). GAP 2:
  Yes whenever a compact torus of automorphisms does not preserve |Ω̃| (Theorem R3.9(ii), last step
  cited); a Vaisman metric with Lee class [θ] iff some V with V and JV relatively compact has
  c_V ≠ 0 (Theorem R3.9(i) and Lemma R3.9a, complete proofs). The old claim "relatively compact V
  with Re c_V ≠ 0 ⇒ Vaisman" is false (H_A, Theorem R3.9(iii)).
* **Failed attempts:** a proof of (V) by a Bochner or degree argument; the holomorphic-Lee-field
  case when θ vanishes on the torus generated by JX (§4.3).
* **Cited, not re-proved:** Kato's description of trivial-modification Kato manifolds as Hopf
  manifolds; LCK potentials on Hopf manifolds (OV); the Ornea–Verbitsky S¹-criterion (Theorem
  R3.9(ii), recalled from memory, not re-checked); holomorphy of the Lee field of a Vaisman metric
  (Theorem R3.9(i), (2) ⇒ (1′)); H_A is not of Vaisman type (proof.md Theorem 4, from OV); b₁ = 1
  for Vaisman with a < 0 (used only in Corollary R3.3(ii)); Michelsohn's lemma; Bochner–Montgomery.
  The Kamishima–Ornea form used in the first version of Theorem R3.9 is no longer used.
* **Evidence:** this file; r3_check.py, r3_check.log; a separate check (not included) (one independent
  second check check, all points FIXABLE, corrections applied); a separate check (not included) (found the
  H_A counterexample to the old Theorem R3.9 (1) ⇒ (2); corrections applied, see the note at the top).
* **Replay:** §6.
* **Next tests:** (1) prove or refute (V), first on Γ\G with G solvable (Kasuya-type models for
  H¹(Γ\G) describe the non-invariant classes as e^{iκ}·(twisted-closed invariant forms), a natural
  place to look for σ); (2) (T′) for non-compact flows, starting with linear contractions of ℂⁿ
  composed with nilpotent automorphisms; (3) the second check check of Lemma R3.5, Theorem R3.6 and
  Theorem R3.2 is done; still to do: check the Ornea–Verbitsky
  S¹-criterion against its source (Theorem R3.9(ii)), or give a self-contained proof of it; a
  direct proof would have to construct an automorphic potential without JV being Killing (on H_A
  the JV-flow is not relatively compact, so the cone argument of Lemma R3.9a is not available).
