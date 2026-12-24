# OV Question 47.63, part 3, n ≥ 3: round 5 — the S¹-criterion

Status: **not peer reviewed**.md: Theorem R5.3, Corollary R5.4 and the four reductions upheld; two wording fixes applied). This file proves the
"Ornea–Verbitsky S¹-criterion" that part3_round3.md Theorem R3.9(ii) cited from memory, in the exact
form in which it is used there and in Prop. R3.10, Corollary R4.4′(a) and Theorem R4.8, and in a
stronger form (the Lee form is kept). No literature was consulted; the proof is self-contained.
Proof gaps are marked **GAP** (there is none in the main line); results taken from textbooks are
marked *(cited)*. This file continues part3_round3.md and part3_round4.md; the earlier files are not
edited.

**Conventions (as in part3_round4.md).** LCK: dω = θ∧ω, θ closed, ω(Y, Z) = g(JY, Z). On 1-forms
(Jα)(Y) := α(JY); on functions d^c f := −J df, so that dd^c f = 2i∂∂̄f and dd^c|z|² = 4ω_eucl > 0;
dd^c f > 0 iff the complex Hessian (∂²f/∂z_j∂z̄_k) is positive definite. A real 2-form σ is of type
(1,1) iff σ(JY, JZ) = σ(Y, Z). A real vector field Y is holomorphic iff L_Y J = 0; then JY is
holomorphic too and [Y, JY] = (L_Y J)Y + J[Y, Y] = 0. Kähler cover: π: M̃ → M with deck group Γ on
which θ is exact, θ = −d log φ, ω̃ := φ π*ω Kähler, γ*φ = χ(γ)φ, hence γ*ω̃ = χ(γ)ω̃ (the minimal
cover, Γ = π₁(M)/ker χ, is enough; any such cover works). A function u on M̃ is *automorphic of weight
χ* if u∘γ = χ(γ)u for all γ ∈ Γ. **LCK metric with potential** (proof.md §1, "preferred gauge"):
ω″ = dd^cψ/ψ with ψ > 0 automorphic of weight χ on a Kähler cover and dd^cψ > 0; equivalently, an LCK
metric ω′ on M whose Kähler form on the cover, φ′π*ω′, equals dd^cψ for such a ψ (the two differ by
the positive factor ψ/φ′, a function on M). c_V, (H_a), w = −a: as in part3_round4.md.

## 0. Summary

1. **Lemma R5.1 (metric-free identity).** For a closed real (1,1)-form σ and a real holomorphic
   vector field Y on a complex manifold: dd^c(σ(Y, JY)) = L_Y²σ + L_{JY}²σ.
2. **Theorem R5.3 (S¹-criterion, strong form; complete proof).** Let (M, ω, θ) be compact connected
   LCK, n ≥ 2, and ζ a real holomorphic vector field with L_ζω = 0 and θ(ζ) ≢ 0. Then θ(ζ) ≡ −k is a
   non-zero constant, and with Ψ_s the flow of the lift of Jζ to the Kähler cover, c := |k|,
   a := π/(2c),

     ψ := ∫_{−a}^{a} cos(cs) · ω̃(ζ̃, Jζ̃)∘Ψ_s ds

   is a positive automorphic function of weight χ with dd^cψ = c(Ψ_a*ω̃ + Ψ_{−a}*ω̃) > 0. Hence
   ω′ := φ^{−1}dd^cψ is an LCK metric on M **with the same Lee form θ** and with potential ψ.
   No compactness of the flow of Jζ, no (H_a) and no averaging over Jζ is needed.
3. **Corollary R5.4.** Every form of the S¹-criterion used in rounds 3–4 holds, with the Lee class
   [θ]: Theorem R3.9(ii), Prop. R3.10 (first part), Corollary R4.4′(a) and the two alternatives of
   Theorem R4.8(B) are now **unconditional** (complete proofs; remaining cited input:
   Bochner–Montgomery, already used in rounds 3–4).
4. **Tests.** Example R5.5 (diagonal Hopf manifold): an S¹-invariant LCK metric ω_ε whose cover form
   has **no** automorphic potential; Theorem R5.3 turns it into the standard Vaisman potential. So the
   criterion cannot be proved by showing that the invariant metric itself has a potential (the route
   "ι_ζ̃ω̃ = d^cψ + exact" fails as stated). Example R5.6: ω̃(ζ̃, Jζ̃) alone need not be
   plurisubharmonic, so the cos-average over the Jζ-flow is needed. Example R5.7 (non-diagonal Hopf
   H_A): an elementary LCK potential, and the output of Theorem R5.3 on H_A, which is a potential and
   not a Vaisman metric (H_A has none, cited), consistent with the round 4 counterexample.

## 1. The exact version that rounds 3–4 use

Every use goes through part3_round3.md Theorem R3.9(ii); the others quote it.

* **(U1) Theorem R3.9(ii), proof.** Supplied hypothesis, verbatim: "The one-parameter group
  S := {exp(sζ)} is a circle (exp ζ = e), it acts holomorphically on M and preserves ω_T, and the
  lift ζ̂ of ζ to the Kähler cover (M̂, ω̂_T) satisfies L_ζ̂ ω̂_T = −θ_T(ζ) ω̂_T with θ_T(ζ) a non-zero
  constant." Conclusion needed: "M carries an LCK metric with potential" (Lee class left open).
  Here (M, ω_T, θ_T) is compact LCK, ω_T is invariant under the compact torus T (closure of the flow
  of V), and ζ ∈ Lie T.
* **(U2) Prop. R3.10.** "T ⊂ Isom(M, ω) preserves θ. If θ(ζ) ≠ 0 for some ζ ∈ Lie T, then Prop. R3.8
  with θ_T = θ gives Re c_ζ = aθ(ζ) ≠ 0, and the flow of ζ lies in T, so Theorem R3.9(ii) applies."
  Supplied: ζ in the Lie algebra of a compact torus of holomorphic isometries of ω, θ(ζ) ≠ 0.
* **(U3) Corollary R4.4′(a).** "Prop. R4.4(b) gives Re c_V = aθ_inv(V) ≠ 0, so Theorem R3.9(ii)
  applies." Supplied: V ∈ 𝔠_J with relatively compact flow and θ_inv(V) ≠ 0.
* **(U4) Theorem R4.8(B).** "either every compact torus in Aut₀(M) preserves |Ω̃|, or M carries an
  LCK metric with potential (Theorem R3.9(ii), cited S¹-criterion); and either θ_inv(V) = 0 for every
  V ∈ 𝔠_J with relatively compact flow …, or M carries an LCK metric with potential (Corollary
  R4.4′(a), cited S¹-criterion)." Same hypotheses as (U1), (U3).
* Statements that only repeat these: part3_round3.md §0 item 5, §4.4 (T′) (relatively compact case),
  §5 (fourth bullet); part3_round4.md §0 item 2, Task 2 paragraph, §2.2 last paragraph, §3.3 (flat
  bundles with non-diagonalisable f), §4 (first and last bullets).

So the statement needed is:

> **(S¹)** Let (M, ω, θ) be compact connected LCK, n ≥ 2, and ζ a real holomorphic vector field whose
> flow preserves ω (in (U1)–(U3) it generates a circle or lies in a compact torus) with θ(ζ) ≠ 0.
> Then M carries an LCK metric with potential.

Theorem R5.3 proves (S¹) without the circle, and with the Lee form θ kept.

## 2. Two identities

**Lemma R5.1.** Let X be a complex manifold, σ a closed real 2-form of type (1,1), and Y a real
holomorphic vector field. Put h := σ(Y, JY). Then L_Yσ and L_{JY}σ are closed (1,1)-forms and

(a) dh = ι_Y L_{JY}σ − ι_{JY} L_Yσ;
(b) d^c h = ι_Y L_Yσ + ι_{JY} L_{JY}σ;
(c) dd^c h = L_Y²σ + L_{JY}²σ;
(d) if σ = dd^c f on an open set, then h = Y(Yf) + (JY)((JY)f) there.

No metric and no positivity is used.

*Proof.* L_Yσ = dι_Yσ is exact, hence closed; since L_Y J = 0, (L_Yσ)(JU, JW) = L_Y(σ(J·, J·))(U, W)
= (L_Yσ)(U, W), so L_Yσ is (1,1); the same holds for JY. For a (1,1)-form τ and any vector U,
(Jι_Uτ)(W) = τ(U, JW) = τ(JU, J²W) = −(ι_{JU}τ)(W), i.e. **Jι_Uτ = −ι_{JU}τ**.

(a) h = ι_{JY}ι_Yσ. By Cartan, dh = L_{JY}(ι_Yσ) − ι_{JY}d(ι_Yσ). As [JY, Y] = 0,
L_{JY}ι_Yσ = ι_Y L_{JY}σ, and d ι_Yσ = L_Yσ (σ closed).

(b) Apply −J to (a) and use the boxed rule: −Jι_Y L_{JY}σ = ι_{JY}L_{JY}σ and
+Jι_{JY}L_Yσ = −ι_{J²Y}L_Yσ = ι_Y L_Yσ.

(c) d of (b): dι_Y(L_Yσ) = L_Y L_Yσ and dι_{JY}(L_{JY}σ) = L_{JY}L_{JY}σ, since L_Yσ, L_{JY}σ are
closed.

(d) L_Y commutes with d and, since L_Y J = 0, with J; so L_Y d^c f = d^c(Yf). Hence
ι_Y dd^c f = L_Y d^c f − d(ι_Y d^c f) = d^c(Yf) + d((JY)f), because ι_Y d^c f = −df(JY). Evaluating on
JY: d^c(Yf)(JY) = −d(Yf)(J²Y) = Y(Yf), and d((JY)f)(JY) = (JY)²f. ∎

Check: for the Euler field E on ℂⁿ and f = |z|², JE = R (rotation), h = ω̃(E, R) with ω̃ = dd^c|z|² is
(E² + R²)|z|² = 4|z|², matching part3_round3.md Lemma R3.9a (r5_S1_check.py Part D, ε = 0).

**Lemma R5.2.** Let c > 0, a := π/(2c), and F: [−a, a] → W a C² curve in a finite-dimensional real
vector space. Then ∫_{−a}^{a} cos(cs)(F″(s) + c²F(s)) ds = c(F(a) + F(−a)).

*Proof.* d/ds[cos(cs)F′(s) + c sin(cs)F(s)] = cos(cs)(F″ + c²F), and the bracket equals c F(a) at
s = a and −c F(−a) at s = −a (cos(±π/2) = 0, sin(±π/2) = ±1). ∎

## 3. The theorem

**Theorem R5.3 (S¹-criterion, strong form).** Let (M, ω, θ) be a compact connected LCK manifold,
n = dim_ℂ M ≥ 2, and ζ a real holomorphic vector field on M with L_ζω = 0 and θ(ζ) ≢ 0. Then:

(a) L_ζθ = 0, θ(ζ) ≡ −k for a constant k ≠ 0, and ζ has no zeros.
(b) Let π: M̃ → M, φ, ω̃ = φπ*ω, χ be a Kähler cover as in the conventions. The lifts ζ̃ of ζ and Jζ̃
    of Jζ are complete holomorphic vector fields on M̃ that commute with each other and with Γ, and
    L_ζ̃ ω̃ = kω̃. Let Ψ_s be the flow of Jζ̃.
(c) Put c := |k|, a := π/(2c), h := ω̃(ζ̃, Jζ̃) = |ζ̃|²_{g̃} and
      ψ := ∫_{−a}^{a} cos(cs) · h∘Ψ_s ds.
    Then ψ is smooth, ψ > 0, ψ∘γ = χ(γ)ψ for all γ ∈ Γ, and
      dd^cψ = c (Ψ_a*ω̃ + Ψ_{−a}*ω̃),
    a Kähler form.
(d) ω′ := φ^{−1}dd^cψ descends to an LCK metric on M with Lee form θ, whose Kähler form on the cover
    is dd^cψ. So M carries an LCK metric with potential with Lee form θ; its preferred-gauge
    representative ψ^{−1}dd^cψ has Lee form θ − d log(ψ/φ) ∈ [θ]. Downstairs,
      ω′ = c Σ_{± } exp(−∫_0^{±a} θ(Jζ)∘Ψ^M_r dr) · (Ψ^M_{±a})*ω,
    where Ψ^M is the flow of Jζ on M.
(e) Special cases. If ω̃ = dd^cψ₀ with ψ₀ automorphic of weight χ and ζ̃ψ₀ = kψ₀, then
    ψ = c(ψ₀∘Ψ_a + ψ₀∘Ψ_{−a}). If Jζ̃ preserves ω̃, then ψ = (2/c) h = (2/c)|ζ̃|², a constant multiple
    of the potential of part3_round3.md Lemma R3.9a.

*Proof.* (a) L_ζ commutes with d, so 0 = d L_ζω = L_ζ(θ∧ω) = (L_ζθ)∧ω. For n ≥ 2, α∧ω = 0 forces
α = 0 for a 1-form α: at a point with α ≠ 0 take a symplectic basis with α = e¹ and
ω = Σ_j e^{2j−1}∧e^{2j}; then α∧ω contains e¹∧e³∧e⁴ ≠ 0. So L_ζθ = 0 and d(θ(ζ)) = L_ζθ − ι_ζdθ = 0;
M is connected, so θ(ζ) is a constant, non-zero by hypothesis; write it −k. At a zero of ζ, θ(ζ)
would vanish; so ζ has no zeros.

(b) A vector field on M lifts uniquely to a Γ-invariant vector field on M̃; π is a local
biholomorphism, so the lifts ζ̃ of ζ and of Jζ are holomorphic and the lift of Jζ is Jζ̃. M is
compact, so ζ and Jζ are complete, and integral curves lift (path lifting), so the lifts are
complete. [ζ̃, Jζ̃] = 0 as for any holomorphic field. Γ-invariance means γ_*ζ̃ = ζ̃, γ_*Jζ̃ = Jζ̃.
Finally dφ = −φθ gives ζ̃φ = −φ θ(ζ)∘π = kφ, so L_ζ̃ω̃ = (ζ̃φ)π*ω + φπ*L_ζω = kω̃.

(c) Since [Jζ̃, ζ̃] = 0 and Jζ̃ is Γ-invariant, each Ψ_s is a biholomorphism of M̃ with Ψ_{s*}ζ̃ = ζ̃,
Ψ_{s*}Jζ̃ = Jζ̃ and Ψ_s∘γ = γ∘Ψ_s. Put ω_s := Ψ_s*ω̃. Then:
* ω_s is a Kähler form (pull-back of a Kähler form by a biholomorphism), in particular closed and
  (1,1);
* L_ζ̃ ω_s = Ψ_s*L_ζ̃ω̃ = kω_s (Ψ_s preserves ζ̃), so L_ζ̃²ω_s = k²ω_s;
* ∂_s ω_s = Ψ_s*L_{Jζ̃}ω̃ = L_{Jζ̃}ω_s, so L_{Jζ̃}²ω_s = ∂_s²ω_s;
* ω_s(ζ̃, Jζ̃) = (ω̃(Ψ_{s*}ζ̃, Ψ_{s*}Jζ̃))∘Ψ_s = h∘Ψ_s.
Lemma R5.1(c) with σ = ω_s and Y = ζ̃ gives dd^c(h∘Ψ_s) = k²ω_s + ∂_s²ω_s. The map (s, x) ↦ h(Ψ_s x)
is smooth and [−a, a] is compact, so ψ is smooth and dd^c may be taken under the integral sign:
dd^cψ = ∫_{−a}^{a} cos(cs)(c²ω_s + ∂_s²ω_s) ds = c(ω_a + ω_{−a}), by Lemma R5.2 applied at each
point x to the curve s ↦ ω_s(x) in Λ²T*_xM̃. A sum of two Kähler forms is Kähler.
Positivity: h = ω̃(ζ̃, Jζ̃) = g̃(Jζ̃, Jζ̃) = |ζ̃|²_{g̃} > 0 because ζ̃ has no zeros (by (a)), and
cos(cs) > 0 on (−a, a); so ψ > 0. Automorphy: γ preserves ζ̃ and Jζ̃ and γ*ω̃ = χ(γ)ω̃, so
h∘γ = (γ*ω̃)(ζ̃, Jζ̃) = χ(γ)h, and h∘Ψ_s∘γ = h∘γ∘Ψ_s = χ(γ)h∘Ψ_s; integrate.

(d) γ is holomorphic, so γ*dd^cψ = dd^c(ψ∘γ) = χ(γ)dd^cψ, and φ^{−1}dd^cψ is Γ-invariant; it descends
to a positive (1,1)-form ω′ on M. d(φ^{−1}dd^cψ) = −φ^{−2}dφ∧dd^cψ = θ∧φ^{−1}dd^cψ, so ω′ is LCK with
Lee form θ, and its Kähler form on M̃ is φπ*ω′ = dd^cψ. Since ψ/φ is Γ-invariant and positive, it is
a function on M, ψ^{−1}dd^cψ = (φ/ψ)ω′ is conformal to ω′, and its Lee form −d log ψ differs from θ by
the exact form −d log(ψ/φ). For the downstairs formula: Ψ_s*ω̃ = (φ∘Ψ_s)π*(Ψ^M_s)*ω and
d/ds log φ(Ψ_s x) = d log φ(Jζ̃) = −θ(Jζ)∘π∘Ψ_s, so φ∘Ψ_s/φ = exp(−∫_0^s θ(Jζ)∘Ψ^M_r dr)∘π.

(e) If ω̃ = dd^cψ₀, then ω_s = dd^c(ψ₀∘Ψ_s), and Lemma R5.1(d) gives h∘Ψ_s = ζ̃²(ψ₀∘Ψ_s) +
(Jζ̃)²(ψ₀∘Ψ_s) = k²F(s) + F″(s) with F(s) := ψ₀∘Ψ_s (pointwise), because ζ̃ commutes with Ψ_s and
(Jζ̃)(u∘Ψ_s) = ∂_s(u∘Ψ_s). Lemma R5.2 gives ψ = c(F(a) + F(−a)). If L_{Jζ̃}ω̃ = 0, then ω_s = ω̃,
h∘Ψ_s = h, and ψ = h ∫_{−a}^{a}cos(cs) ds = (2/c)h. ∎

**Remarks.** (1) Besides L_ζ̃ω̃ = kω̃ (from L_ζω = 0 and θ(ζ) = −k), the only place where ω is used beyond being closed (1,1) is positivity in (c):
the two pulled-back forms Ψ_{±a}*ω̃ and |ζ̃|² > 0. The flow of Jζ may be unbounded (as on H_A); only its
existence is used. (2) The weight function cos(cs) on [−a, a] is the first Dirichlet eigenfunction
of −d²/ds² with eigenvalue c²; the boundary terms of Lemma R5.2 are what make dd^cψ positive. Any
non-negative ρ ∈ C⁰_c(ℝ), piecewise C², with ρ″ + c²ρ ≥ 0 as a measure and ρ ≢ 0 would do (giving
dd^cψ = ∫ω_s d(ρ″ + c²ρ)(s) > 0 as soon as that measure is non-zero); cos is the simplest choice.
(3) Lemma R3.9a is the case Jζ̃-invariant (Theorem R5.3(e)); the Vaisman conclusion there needs the
extra J-symmetry, Theorem R5.3 does not.

**Corollary R5.4 (all forms used in rounds 3–4).** Let (M, ω, θ) be compact connected LCK, n ≥ 2.

(i) *(S¹ form.)* If a holomorphic S¹-action preserves ω and its lift to the Kähler cover does not act
    by isometries of ω̃, then M carries an LCK metric with potential with Lee form θ.
(ii) *(Torus form.)* If V is a real holomorphic vector field whose flow has compact closure T in
    Aut(M), and θ_T(V) ≠ 0 for one (hence every) T-invariant closed θ_T ∈ [θ], then M carries an LCK
    metric with potential with Lee class [θ].
(iii) *(Divergence form, under (H_a), a ≠ 0.)* If V has relatively compact flow and Re c_V ≠ 0, the
    conclusion of (ii) holds.

*Proof.* (i) With ζ the generator, L_ζ̃ω̃ = −θ(ζ)ω̃ (proof of Theorem R5.3(b), which uses only
L_ζω = 0 and dφ = −φθ). Since L_ζ̃J = 0, L_ζ̃ g̃ = −θ(ζ)g̃; so the lift is isometric iff θ(ζ) ≡ 0.
Apply Theorem R5.3. (ii) T is a compact torus acting smoothly (Bochner–Montgomery, *cited*, as in
part3_round3.md). Prop. R3.8 (its averaging part, which does not use (H_a)) gives a T-invariant LCK
metric ω_T with Lee form θ_T ∈ [θ], and θ_T(V) does not depend on the choice of θ_T. V ∈ Lie T, so
L_Vω_T = 0; apply Theorem R5.3 to (ω_T, θ_T, V): the result has Lee form θ_T. (iii) Prop. R3.8:
Re c_V = aθ_T(V), so θ_T(V) ≠ 0; apply (ii). ∎

The statement (S¹) of §1, and the recalled statement in part3_round3.md Theorem R3.9(ii), are (i).
The passage to a circle subgroup S in the proof of Theorem R3.9(ii) is no longer needed.

## 4. Consequences for rounds 3–4

Each item below replaces "cited S¹-criterion" by a complete proof; the Lee class becomes [θ].

* **Theorem R3.9(ii)′.** Under (H_a), a ≠ 0: if some real holomorphic V has relatively compact flow
  and Re c_V ≠ 0, then M carries an LCK metric with potential **with Lee class [θ]** (Corollary
  R5.4(iii)). Equivalently: a compact torus in Aut₀(M) on which Re c ≢ 0 gives such a metric. Since
  (H_a) depends only on the Lee class, the new metric satisfies (H_a) with the same a. Theorem
  R3.9(iii) (H_A satisfies (1) but not (2)) is unchanged and consistent (§5, Example R5.7).
* **Prop. R3.10, first part.** If θ(ζ) ≠ 0 for some ζ ∈ Lie T, T the closure of the JX-flow, then
  M carries an LCK metric with potential **with Lee form θ** (Theorem R5.3 applied to ω, since
  T ⊂ Isom(M, ω) gives L_ζω = 0). Unconditional.
* **Corollary R4.4′(a).** If V ∈ 𝔠_J has relatively compact flow and θ_inv(V) ≠ 0, then M carries an
  LCK metric with potential with Lee class [θ]. Unconditional (Prop. R4.4(b) and Corollary
  R5.4(iii)).
* **Theorem R4.8(B).** Both alternatives ("every compact torus in Aut₀(M) preserves |Ω̃|, or M carries
  an LCK metric with potential"; "θ_inv(V) = 0 for every V ∈ 𝔠_J with relatively compact flow, or M
  carries an LCK metric with potential") are unconditional, with Lee class [θ] in the second branch.
  The closing sentence of part3_round4.md §2.2 ("given the cited S¹-criterion") is now unconditional:
  a counterexample to part 3 on Γ\G has θ_inv = 0 on every relatively compact right-translation flow.
* **Counterexample profile** (part3_round3.md §5, part3_round4.md §4): "every compact torus in
  Aut₀(M) preserves |Ω̃|", i.e. Re c_V = 0 for every holomorphic V with relatively compact flow, is now
  a proved necessary condition. (T′) remains open exactly for flows that are **not** relatively
  compact; Theorem R5.3 does not reach them, since a V-invariant LCK metric forces the flow into the
  compact group Isom(M, g) ∩ Aut(M).
* part3_round4.md §3.3: on the isotrivial flat bundles with non-diagonalisable f, the LCK metric with
  potential from Theorem R3.9(ii) is now proved (Lee class [θ]); (V) there is still undecided.

Cited inputs left in these statements: Bochner–Montgomery (closure of a one-parameter group of
biholomorphisms of a compact complex manifold is a compact torus acting smoothly), as before.

## 5. Test cases

**Example R5.5 (diagonal Hopf manifold; an invariant metric without potential).** Let
M = (ℂⁿ∖0)/⟨z ↦ λz⟩, n ≥ 2, λ ∈ (0, 1), with universal (= minimal Kähler) cover ℂⁿ∖0 and deck group
ℤ. For ε ∈ ℝ put

  f_ε := |z|² + ε Im(z₁²) log|z|²,  ω̃_ε := dd^c f_ε  on ℂⁿ∖0.

(i) For |ε| < 1/3, ω̃_ε is Kähler. On the unit sphere the complex Hessian of Im(wL), w = z₁²,
L = log|z|², has norm ≤ |w|‖(L_{jk̄})‖ + |∂w||∂̄L| ≤ 1·1 + 2·1 = 3 (‖(L_{jk̄})‖ = 1, |∂̄L| = 1 at
|z| = 1); the Hessian of |z|² is I. Under z ↦ rz (r > 0), f_ε(rz) = r²f_ε(z) + 2εr² log r Im z₁², and
Im z₁² is pluriharmonic, so the Hessian of f_ε at rz is that at z; hence it is ≥ (1 − 3|ε|)I
everywhere.
(ii) The same scaling identity gives (rz)*ω̃_ε = r²ω̃_ε; with r = λ the form descends to an LCK metric
ω_ε := ω̃_ε/|z|² with Lee form θ = −d log|z|², weight χ(λ) = λ², and the S¹ generated by the real Euler
field E (flow z ↦ e^t z, period −log λ on M) preserves ω_ε, with L_E ω̃_ε = 2ω̃_ε (k = 2).
(iii) **No automorphic potential.** Suppose ω̃_ε = dd^cψ with ψ∘λ = λ²ψ, ε ≠ 0. Put G := z₁² log|z|².
Since f_ε = |z|² + ε Im G and dd^cψ = dd^c f_ε,
h := ψ − |z|² − ε Im G is pluriharmonic on ℂⁿ∖0. For n ≥ 2, ℂⁿ∖0 is simply connected and holomorphic
functions extend over 0 (Hartogs, *cited*), so h = Re F with F holomorphic on ℂⁿ. Now
Im G(λz) = λ²Im G(z) + 2λ² log λ Im z₁², and ψ, |z|² have weight λ²; so
Re(F(λz) − λ²F(z)) = −2ελ² log λ Im z₁² = Re(2iελ² log λ z₁²). Two holomorphic functions with equal
real parts differ by an imaginary constant, so F(λz) − λ²F(z) = 2iελ² log λ z₁² + ib. Comparing
homogeneous parts of degree 2: (λ² − λ²)F₂ = 2iελ² log λ z₁², impossible. So ω_ε, and (since the cover
form φπ*ω is a conformal invariant) every metric conformal to ω_ε, has no potential on the minimal
cover; a potential on a larger cover with weight χ∘(projection) would be invariant under the extra
deck transformations and descend, so there is none on any Kähler cover.
(iv) **Output of Theorem R5.3.** ζ̃ = E, Jζ̃ = R (rotation, Ψ_s z = e^{is}z), c = 2, a = π/4. By Lemma
R5.1(d), h = (E² + R²)f_ε = 4|z|² + 8ε Im z₁², and
  ψ = ∫_{−π/4}^{π/4} cos(2s)(4|z|² + 8ε Im(e^{2is}z₁²)) ds = 4|z|² + 2πε Im z₁²,
so dd^cψ = 4dd^c|z|² = 2(Ψ_{π/4}*ω̃_ε + Ψ_{−π/4}*ω̃_ε): the standard Vaisman potential (×4), with
Lee form θ. (r5_S1_check.py Part D checks (ii)–(iv) exactly, n = 2, and positivity at sample points.)

So the S¹-invariant metric need not have a potential; Theorem R5.3 changes the metric. This also
shows why the route of writing ι_ζ̃ω̃ = d^cψ + (exact) for the given ω̃, cannot work in
general: with ψ and the exact term automorphic, such a ψ would satisfy dd^c(ψ/k) = k^{−1}dι_ζ̃ω̃ =
k^{−1}L_ζ̃ω̃ = ω̃, which (iii) excludes. (Heuristic, not used: the obstruction is the class of ι_{ζ^{1,0}}ω in the Dolbeault
cohomology H^{0,1}(M, L) of the weight bundle, which contains the image of the degree-2 polynomials
on the Hopf manifold.)

**Example R5.6 (|ζ̃|² alone is not a potential).** On the same Hopf manifold let
ψ₀ := |z|² + ε Re(z₁⁴)/|z|², ε = 3/20. On the unit sphere the complex Hessian of Re(w)/|z|², w = z₁⁴,
has norm ≤ |w|‖∂∂̄|z|^{−2}‖ + |∂w||∂̄|z|^{−2}| ≤ 1 + 4 = 5, so ψ₀ is strictly psh (Hessian ≥ (1 − 5ε)I
= I/4, by real homogeneity of degree 2) and gives an LCK metric with potential, invariant under the
radial S¹. Lemma R5.1(d): h = |E|²_{ω̃} = (E² + R²)ψ₀ = 4|z|² − 12ε Re(z₁⁴)/|z|² = 4ψ₀|_{ε→−3ε}. Its
Levi form is negative on the radial direction of the z₁-plane at z = (1 + i, 0) (value −56/5,
exact). The averaged ψ of Theorem R5.3 is 4(|z|² − ε Re(z₁⁴)/|z|²) = 2(ψ₀∘Ψ_{π/4} + ψ₀∘Ψ_{−π/4}),
strictly psh. (Part E.) So the first guess "ψ = const·|ζ̃|²", which is the Vaisman potential of Lemma
R3.9a, fails without Jζ̃-invariance even when a potential exists.

**Example R5.7 (non-diagonal Hopf manifold H_A).** A = λ(I + N), λ ∈ (0, 1), N ≠ 0 nilpotent, n ≥ 2,
D := log A = (log λ)I + N′, N′ := log(I + N) nilpotent, ℓ := log λ < 0.

(i) **Elementary LCK potential on H_A.** Let F(u) := ½ log(1 + u²) and
  ψ₁(z) := ∫_ℝ λ^{−2t} F(|e^{tD}z|²) dt,  z ∈ ℂⁿ∖0.
Then ψ₁ is smooth, positive, strictly psh and ψ₁(e^{sD}z) = λ^{2s}ψ₁(z) for s ∈ ℝ; in particular
ψ₁(Az) = λ²ψ₁(z), so dd^cψ₁/ψ₁ is an LCK metric with potential on H_A, invariant under the circle
z ↦ e^{sD}z (s ∈ ℝ/ℤ).
*Proof.* Homogeneity: substitute t ↦ t − s. Bounds: e^{tD} = λ^t e^{tN′} and ‖e^{±tN′}‖ ≤ C(1+|t|)^{n−1},
so u_t := |e^{tD}z|² lies between λ^{2t}|z|²C^{∓2}(1+|t|)^{∓2(n−1)}, and ‖e^{tD}‖² ≤ C²λ^{2t}(1+|t|)^{2n−2}.
F(u) ≤ min(u²/2, log(1+u)); for j ≥ 1, |F^{(j)}(u)| is bounded for u ≤ 1 with F′(u) ≤ u, and is
O(u^{−j}) for u ≥ 1. A z-derivative of order m of F(u_t) is a sum of terms F^{(j)}(u_t)·Π_{r≤j}∂^{i_r}u_t
with i_r ∈ {1, 2}, |∂u_t| ≤ 2‖e^{tD}‖√u_t, |∂²u_t| ≤ 2‖e^{tD}‖². For t ≥ 0 (u_t small) every such term
is O(λ^{4t}poly(t)) (each factor is O(‖e^{tD}‖²) since √u_t ≤ ‖e^{tD}‖|z|, and F′(u) ≤ u), and
λ^{−2t}λ^{4t} = λ^{2t} is integrable on [0, ∞); for t ≤ 0 (u_t large), F^{(j)} = O(u^{−j}) and
‖e^{tD}‖²/u_t ≤ ‖e^{tD}‖²‖e^{−tD}‖²/|z|² ≤ C⁴(1+|t|)^{4n−4}/|z|² make every term with j ≥ 1
O(poly(t)) and the term F(u_t) O(1 + |t| + |log|z||), while λ^{−2t} = e^{2|ℓ|t} is integrable on
(−∞, 0]. The bounds are locally uniform in z ≠ 0, so ψ₁ is C^∞ and derivatives pass under the
integral. Levi form: for w ≠ 0 the complex Hessian of F(|w|²) has eigenvalues F′(u) = u/(1+u²) on w^⊥
and (uF′)′ = 2u/(1+u²)² on ℂw, both > 0; so its Levi form at w on a vector y is
≥ m(|w|²)|y|² with m := min(F′, (uF′)′) > 0. As e^{tD} is complex linear, the Levi form of ψ₁ at z on
v ≠ 0 is ∫λ^{−2t}·(Levi form of F(|·|²) at e^{tD}z on e^{tD}v) dt ≥ ∫λ^{−2t}m(u_t)|e^{tD}v|² dt > 0
(continuous positive integrand). Positivity: F > 0 on (0, ∞). ∎
This removes the citation for "H_A is LCK with potential" in Theorem R3.9(iii); "H_A is not of
Vaisman type" stays cited (proof.md Theorem 4).

(ii) **Theorem R5.3 on H_A.** ζ := (the field z ↦ Dz), period 1 on H_A, preserves the metric of (i);
ζ̃ψ₁ = 2ℓψ₁, so k = 2ℓ, c = 2|ℓ|, a = π/(4|ℓ|), Ψ_s z = e^{isD}z. By Theorem R5.3(e),
  ψ = 2|ℓ| (ψ₁(e^{iaD}z) + ψ₁(e^{−iaD}z)),
automorphic of weight λ² because e^{±iaD} commutes with A. This is a potential, not a Vaisman metric:
H_A has no Vaisman metric (cited), and indeed the input fails the hypothesis of Lemma R3.9a, since the
Jζ-flow e^{isD} is unbounded (part3_round3.md Theorem R3.9(iii), r3_check.py part D) and ω̃ is not
Jζ̃-invariant (Part F: (Jζ̃)ψ₀ ≈ 0.0695 ≠ 0 at the test point). Theorem R5.3 uses only that the
Jζ̃-flow exists. This is consistent with the round 4 correction: (1) ⇒ "potential" holds, (1) ⇒
"Vaisman" fails.

(iii) **Numerical end-to-end test** (Part F, 30 digits). Conjugate A to λ(I + εN), ε = 2ℓ/10, n = 2,
λ = 1/2, and use the implicit D-homogeneous potential ψ₀ defined by
ψ₀ = |z₁ − (1/10) z₂ log ψ₀|² + |z₂|² (the radial coordinate of the D-flow through the unit sphere;
Part C checks the homogeneity identity exactly and the positivity of its Levi form at six exact
sphere points, Part F at 200 random sphere points). At z = (0.3 − 0.2i, 0.7 + 0.4i): the quadrature
∫cos(cs)·ω̃(ζ̃, Jζ̃)(Ψ_s z) ds, with ω̃(ζ̃, Jζ̃) computed from the Hessian of ψ₀ (not from Lemma R5.1(d)),
equals c(ψ₀(Ψ_a z) + ψ₀(Ψ_{−a} z)) to 30 digits; dd^cψ = c(Ψ_a* + Ψ_{−a}*)dd^cψ₀ is positive definite
there; and ψ(e^{D}z) = λ²ψ(z).

## 6. Evidence and replay

Python: `python3 -I`, run from
`state/jobs/bucharest-unsolved/solve/OV47-63`, one core.

```
OMP_NUM_THREADS=1 python -I r5_S1_check.py > r5_S1_check.log   # about 3.5 min, ends with "ALL PASS"
```

* Part A (exact): Lemma R5.1 (a)–(d) for σ = dd^c f with f an arbitrary (undefined) smooth function of
  4 real variables and ζ̃ the linear holomorphic field z ↦ Dz, for D = ℓI + N (H_A), D diagonal, and D
  a generic complex 2×2 matrix (8 symbols). Since every closed real (1,1)-form is locally dd^c f
  (local ∂∂̄-lemma, *cited*) and the identities are local, Part A checks Lemma R5.1 for linear fields
  in all cases; the proof in §2 is general and does not depend on it.
* Part B (exact): Lemma R5.2 for an arbitrary function F.
* Part C (exact): exp D = A, exp(isD) commutes with A and exp(tD); homogeneity of the implicit ψ₀;
  Levi positivity of ψ₀ at 6 exact points.
* Part D (exact): Example R5.5 (ii)–(iv) and the obstruction identity of (iii); positivity of
  ω̃_{1/4} at 6 points.
* Part E (exact): Example R5.6.
* Part F (numerical, mpmath 30 digits): Example R5.7 (iii).

The proofs of Lemma R5.1, Lemma R5.2, Theorem R5.3, Corollary R5.4 and Examples R5.5–R5.7(i) are
analytic and do not depend on the script.

## 7. Handoff

* **Goal:** prove the S¹-criterion used (cited) in Theorem R3.9(ii), Prop. R3.10, Corollary R4.4′(a),
  Theorem R4.8.
* **Assumptions:** compact connected LCK, n ≥ 2, ζ holomorphic with L_ζω = 0 and θ(ζ) ≠ 0; no (H_a).
  Quantifiers: for every such (M, ω, θ, ζ) there exists an LCK metric with potential with Lee form θ,
  given by the explicit formula of Theorem R5.3(c)–(d).
* **Result:** Theorem R5.3 (complete proof). Corollary R5.4 covers every use; R3.9(ii), R3.10 (first
  part), R4.4′(a), R4.8(B) are unconditional, now with Lee class [θ]. Elementary potential on H_A
  (Example R5.7(i)).
* **Failed attempts, recorded:** (1) ψ = const·|ζ̃|²_{ω̃}: not psh in general (Example R5.6).
  (2) Showing that the given invariant ω̃ is dd^c-exact by an automorphic function (the route
  ι_ζ̃ω̃ = d^cψ + exact): false in general (Example R5.5(iii)). (3) Averaging ω̃ over the Jζ̃-flow: the
  flow need not be relatively compact (H_A). What works is the cos-weighted average of |ζ̃|² over a
  half-period window of the Jζ̃-flow (Lemma R5.1(c) + Lemma R5.2).
* **GAP:** none in Theorem R5.3 or Corollary R5.4. Cited: Bochner–Montgomery (for (ii), (iii)),
  Hartogs and the local ∂∂̄-lemma (only in Example R5.5(iii) and the comment on Part A), "H_A not of
  Vaisman type" (proof.md Theorem 4; only in Example R5.7(ii)).
* **Evidence:** this file; r5_S1_check.py, r5_S1_check.log.
* **Replay:** §6.
* **Next tests:** (1) an independent second check check of Lemma R5.1, Theorem R5.3 and Example R5.5(iii);
  (2) whether a variant reaches (T′) (non-relatively-compact V with Re c_V ≠ 0): Theorem R5.3 needs a
  V-invariant LCK metric, which forces relative compactness, so a new idea is needed there; (3) since
  the output keeps the Lee form, check whether it combines with the Ricci gauge of counter.md Lemma
  A(iii) on the R3.9(ii) class.
