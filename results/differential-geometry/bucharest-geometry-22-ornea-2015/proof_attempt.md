# GEOMETRY-22: Ornea–Verbitsky–Vuletescu Conjecture 1.5 (arXiv:1504.01501)

**Statement (paper, §1.3).** Let (M, ω, θ) be a compact LCK manifold, dω = θ∧ω. Assume ω is
d_θ-exact (d_θ = d − θ∧). Then ω is d_θ d^c_θ-exact, d^c_θ = I d_θ I^{-1}, "that is, M is LCK
with potential". The paper also notes that the conjecture "would trivially follow if the
d_θ d^c_θ-lemma were true". So ω itself is meant, not some other metric on M.

**Verdict.**

* The literal statement is **FALSE**. Counterexample: the Hopf manifold
  (C^n \ 0)/⟨z ↦ λz⟩ with n ≥ 2 and λ > 1 real, for example S^1 × S^3. It carries
  d_θ-exact LCK metrics ω_ε with Lee form θ = −d log|z|², and no function ψ satisfies
  ω_ε = d_θ d^c_θ ψ. This holds for ψ of either sign. See Theorem 3.
* The general mechanism is the exact obstruction group Q = coker(H^1_θ(M;R) → H^{0,1}_θ(M)).
  It is proved in Theorems 1 and 2:
  * ω is d_θd^c_θ-exact iff o(ω) = 0 in Q.
  * Suppose M has at least one d_θ-exact LCK metric with Lee form θ. Then the literal
    conjecture holds for all of them iff Q = 0.
* The weaker manifold-level reading stays **OPEN**. It says: if M has a d_θ-exact LCK metric,
  then M has some LCK metric with positive potential. The Hopf counterexample does not touch
  it, because Hopf manifolds are Vaisman. Theorem 4 reduces it to a cone statement in the
  finite-dimensional space Q.
* Side result (Theorem 5): no LCK metric on an Inoue surface S^0 is d_θ-exact. There the
  conjecture is vacuous.

Conventions. On functions, d^c_θ ψ = I d_θ ψ, and up to a global sign fixed by the convention
for I this is i(∂̄_θ − ∂_θ)ψ, where ∂_θ = ∂ − θ^{1,0}∧ and ∂̄_θ = ∂̄ − θ^{0,1}∧. Because dθ = 0
and θ is real, ∂_θ² = ∂̄_θ² = 0 and ∂_θ∂̄_θ + ∂̄_θ∂_θ = 0, so d_θ d^c_θ ψ = 2i ∂_θ∂̄_θ ψ. The
sign convention is irrelevant to every non-existence claim below. Those claims exclude ψ of
either sign.

Cover dictionary. Let π: M̃ → M be a cover with π*θ = df. Set Φ(β) := e^{−f} π*β. Then
d∘Φ = Φ∘d_θ, ∂̄∘Φ = Φ∘∂̄_θ and d^c∘Φ = Φ∘d^c_θ. So forms on M correspond to automorphic forms
on M̃ of weight χ(γ) = e^{f−f∘γ}. Under Φ, ω goes to the Kähler form Ω̃, and d_θ d^c_θ ψ goes
to dd^c(e^{−f}ψ).

## 1. The exact obstruction

Define H^{0,1}_θ(M) := ker(∂̄_θ on Λ^{0,1}) / ∂̄_θ C^∞(M, C). This is the Dolbeault group of the
flat holomorphic line bundle (L_C, ∂̄ − θ^{0,1}), so it is finite-dimensional because M is
compact. Define r: H^1_θ(M; R) → H^{0,1}_θ(M) by r[β] = [β^{0,1}]. It is well defined:
* d_θβ = 0 has (0,2)-part ∂̄_θβ^{0,1} = 0;
* β = d_θ g gives β^{0,1} = ∂̄_θ g.

Set **Q(M, θ) := H^{0,1}_θ(M) / r(H^1_θ(M; R))**. It is a finite-dimensional real vector space.
It depends only on the complex structure and the class [θ], because conformal changes
intertwine every operator above.

For a d_θ-exact real (1,1)-form ω, choose a real η with d_θη = ω. The (0,2)-part gives
∂̄_θ η^{0,1} = 0. Define **o(ω) := [η^{0,1}] ∈ Q**. Two choices of η differ by a d_θ-closed
real 1-form, so o(ω) does not depend on η. The map o is linear.

**Theorem 1.** Let ω be a d_θ-exact real (1,1)-form on compact M. Then ω = d_θ d^c_θ ψ for
some real function ψ iff o(ω) = 0.

*Proof.* (⇐) Suppose η^{0,1} + β^{0,1} = ∂̄_θ u, where u is a complex function and
d_θβ = 0 with β real. Set η' = η + β. Since η' is real, η' = ∂̄_θ u + ∂_θ ū. Then
ω = d_θη' = ∂_θ∂̄_θ u + ∂̄_θ∂_θ ū = ∂_θ∂̄_θ(u − ū) = 2i ∂_θ∂̄_θ(Im u) = d_θ d^c_θ(Im u).

(⇒) Take η = d^c_θ ψ = i(∂̄_θ − ∂_θ)ψ. Then η^{0,1} = ∂̄_θ(iψ), so o(ω) = 0. ∎

So, setting positivity aside, Conjecture 1.5 for (M, ω, θ) is equivalent to o(ω) = 0.

**Theorem 2 (every obstruction class occurs).** Suppose (M, θ) carries one d_θ-exact LCK
metric ω_0 with Lee form θ, and let c ∈ Q. Then there are d_θ-exact LCK metrics
ω_ε = ω_0 + ε η_σ, with Lee form θ and all small |ε|, such that o(ω_ε) = o(ω_0) + εc.
Hence the literal Conjecture 1.5 holds for every d_θ-exact LCK metric with Lee form θ
**iff Q(M, [θ]) = 0**.

*Proof.* Lift c to [σ], where ∂̄_θσ = 0. Set η_σ := d_θ(σ + σ̄). It is real and d_θ-exact.
Its (0,2)-part is ∂̄_θσ = 0 and its (2,0)-part is ∂_θσ̄, the conjugate of ∂̄_θσ, which is also
0. So η_σ is of type (1,1), and o(η_σ) = [σ] = c.

On compact M the form ω_0 + εη_σ stays positive for small |ε|. It is d_θ-closed, so its Lee
form is θ. It is d_θ-exact.

If c ≠ 0, the affine line o(ω_0) + εc meets 0 for at most one value of ε. So some small
ε ≠ 0 gives o(ω_ε) ≠ 0. By Theorem 1, that ω_ε is not d_θd^c_θ-exact. ∎

The Liouville field from approach idea (ii) fits the same picture. Put α̃ = Φ(η). The vector
field ξ with ι_ξ Ω̃ = α̃ is Γ-invariant and satisfies L_ξ Ω̃ = Ω̃. The obstruction o(ω) is the
(0,1)-class of its Ω̃-dual, modulo closed automorphic forms. Approach idea (iii), Hodge theory
for Δ_θ, gives nothing beyond the harmonic representatives of Q.

## 2. Explicit counterexample (Hopf manifolds with real λ)

Take M_λ = (C^n \ 0)/⟨γ: z ↦ λz⟩ with n ≥ 2 and λ > 1 real. Define:

* L = log|z|²;
* Ω = Σ dx_j∧dy_j = dd^c(|z|²/4);
* θ = −dL, so f = −L and Φ(β) = |z|² π*β;
* ω_0 = Ω/|z|², the standard Vaisman metric, which is LCK with constant potential.

Automorphic means weight λ², that is, Tu := λ^{−2}γ*u = u.

Fix a nonzero homogeneous quadratic polynomial q(z) and let p = Im q. Then p is pluriharmonic
and homogeneous of degree 2. Set

    β_q := q ∂̄L + q̄ ∂L   (real 1-form),    η_q := dβ_q = dd^c(p·L),
    ω_ε := (Ω + ε η_q)/|z|².

Facts (a)–(c) are verified symbolically, and (d) numerically, in `hopf_counterexample.py`:

* (a) β_q is real and homogeneous of degree 2 under real dilations, so it is automorphic.
* (b) dβ_q = dd^c(pL) = η_q, and η_q is of type (1,1).
* (c) η_q is automorphic of weight λ². Indeed T(pL) = pL + 2 log λ·p, and dd^c p = 0.
* (d) Ω + εη_q > 0 for |ε| small. Both forms have degree-2 homogeneity, so a positivity check
  on S^{2n−1} is enough. The numerical threshold is |ε| < 1/4 for q = z1z2 and |ε| < 1/8 for
  q = z1², at n = 2.

So ω_ε is a Γ-invariant positive (1,1)-form on M_λ. Because Ω + εη_q is closed,
dω_ε = θ∧ω_ε. The metric ω_ε is d_θ-exact, since
ω_ε = d_θ( Φ^{-1}(d^c|z|²/4 + εβ_q) ).

**Theorem 3.** For every ε ≠ 0 with ω_ε > 0, the compact LCK manifold (M_λ, ω_ε, θ) has ω_ε
d_θ-exact, and no real function ψ (of any sign) satisfies ω_ε = d_θ d^c_θ ψ. So Conjecture 1.5
as stated is false. The same holds after any conformal change, because both exactness notions
are conformally covariant.

*Proof.* Suppose ω_ε = d_θd^c_θψ. Lift to the cover: Ω + εη_q = dd^c F with F = |z|²ψ
automorphic. Put F' = F − |z|²/4, which is automorphic with dd^c F' = εη_q.

Then εβ_q − d^c F' is a closed, real, automorphic 1-form on C^n \ 0. Since n ≥ 2, C^n \ 0 is
simply connected, so εβ_q − d^c F' = dh for a real function h. The difference Th − h is a
constant κ. Replace h by h + κ/(1 − λ^{−2}); then h is automorphic. This step uses λ² ≠ 1.

Take (0,1)-parts:

    ε q ∂̄L − i ∂̄F' = ∂̄h,   so   ∂̄(εqL − h − iF') = 0.

Hence E := εqL − h − iF' is holomorphic on C^n \ 0. By Hartogs (n ≥ 2), E extends to an
entire function. Now Th = h and TF' = F', while T(qL) = qL + 2 log λ·q. So

    TE − E = 2ε log λ · q.

Expand E = Σ E_d into homogeneous components. Then (TE)_d = λ^{d−2} E_d, so the degree-2
component of TE − E vanishes. But the right side is 2ε log λ·q, a nonzero quadratic. This is a
contradiction. ∎

Corollary. The real-linear map q ↦ [σ_q], with σ_q := Φ^{-1}(q∂̄L), a ∂̄_θ-closed (0,1)-form on M_λ, is
injective into Q(M_λ, θ) by the same argument. So dim_R Q ≥ n(n+1). This is an instance of
Goto-type failure of the d_θd^c_θ-lemma, and it already happens in bidegree (1,1) at weight
a = 1. That fits the paper's restriction of Conjecture 1.6 to a outside a discrete set.

For λ ∉ R the same construction needs a holomorphic q with q(λz) = |λ|² q(z). Generically no
such q exists, and this mechanism then gives no counterexample.

## 3. What survives: the manifold-level (weak) form

Weak form: if M admits a d_θ-exact LCK metric with Lee class [θ], then M admits an LCK metric
with potential.

**Theorem 4 (cone reduction).** Let P be the set of d_θ-exact LCK metrics with Lee form θ.
It is an open convex cone in the Fréchet space E of d_θ-exact real (1,1)-forms. By Theorem 2,
o: E → Q is a continuous linear surjection onto a finite-dimensional space, so it is open.
Hence C := o(P) is an open convex cone in Q.

Leaving aside positivity of ψ, the weak form for (M, [θ]) holds iff 0 ∈ C, iff C = Q, iff
C ∩ (−C) ≠ ∅. Equivalently, the weak form fails iff there is a linear functional ℓ ≠ 0 on Q
with ℓ∘o > 0 on P. By Serre duality, ℓ is a ∂̄-closed L^{-1}-valued (n, n−1) class pairing
positively with every exact positive (1,1)-form. That is a Harvey–Lawson-type
positive-current obstruction.

**Proof gaps for the weak form.**
* We could not show that such an ℓ cannot exist.
* Separately, o(ω) = 0 gives a potential ψ, but positivity of ψ does not follow. On M_λ,
  |z|²/4 + c·Re(z1²) is an automorphic potential of Ω that is negative somewhere when c is
  large. Producing a positive potential needs a further argument, for instance the
  Ornea–Verbitsky deformation theory, which is not reproduced here.

## 4. Side result: Inoue surfaces S^0 (the conjecture is vacuous there)

S^0 = Γ\G, where G = {(w, z) ↦ (e^s w + a, e^{(−1/2 + iψ)s} z + b)} acts simply transitively
on H × C. Here ψ log α = arg β ∉ πZ.

Invariant coframe:
* e1 = dw2/w2, e2 = dw1/w2, e3 + ie4 = w2^{1/2 − iψ} dz;
* de2 = −e1∧e2, d(e3 + ie4) = (1/2 − iψ) e1∧(e3 + ie4);
* the (1,0)-forms are e2 + ie1 and e3 + ie4.

Symmetrization μ(α) := ∫_{Γ\G} α(X_1, …) for left-invariant X_i has these properties:
* it commutes with d, because G is unimodular, being a group with a lattice;
* it commutes with J and with wedge by invariant forms;
* it preserves positivity;
* it is the identity on invariant forms.

We also have H^1(S^0; R) = Hom(Γ, R) = R·[e1], because g0 acts on the Z³ of translations
with no eigenvalue 1.

Given any LCK metric, first change it conformally so that its Lee form is t e1. Then μ(ω) is
an invariant positive LCK form with Lee form t e1. The invariant computation in
`invariant_check.py` gives:
* t = 1 and μ(ω) = w0 e1∧e2 + w5 e3∧e4 with w0, w5 ≠ 0;
* d_θ-exactness forces w5 = 0.

If ω were d_θ-exact, μ(ω) = d_θ μ(η) would be too. So **no LCK metric on S^0 is d_θ-exact**,
and every LCK metric on S^0 has Lee class [e1]. The same computation for the S^+ Lie algebra
gives the same conclusion: d_θ-exactness forces the e3∧e4 coefficient to vanish. That
statement holds for those S^+ that are lattice quotients of the group used there
(Tricerri's case).

## Replay

    cd 
    uv run -q --with sympy --with numpy python hopf_counterexample.py   # (a)-(d) for 3 choices of q
    uv run -q --with sympy python invariant_check.py                     # Inoue S^0 / S^+ invariant LCK forms

Next test: decide whether the cone C of Theorem 4 can be a proper half-space cone on some
non-Vaisman LCK manifold. Candidates are OT manifolds and Kato surfaces. That would refute the
weak form too.
