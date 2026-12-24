# OV Question 47.63, part 3, complex dimension n ≥ 3

Status: not peer reviewed. Proof gaps are marked **GAP**. "OV x.y" refers to arXiv:2208.07188 v6.
Standard results are cited by name only.

## Goal, reading, result

**Statement (reading of answers.md).** (M, ω, θ) is compact LCK, dim_ℂ M = n ≥ 3, [θ] ≠ 0, L the
weight bundle, and K_M = L^{−α} with α > 0 in reading (W). In the normalisation of proof.md this is
(H_a) with a = −α < 0: there is a nowhere-zero holomorphic volume form Ω̃ on the universal cover M̂
with |γ*Ω̃/Ω̃| = χ(γ)^{−a}, where γ*φ = χ(γ)φ for the conformal factor φ of the Kähler cover.
Write w := −a > 0. The Hopf manifold (ℂⁿ∖0)/⟨λ⟩ has w = n/2.

**Quantifiers.** "Yes" would mean: for every such (M, ω, θ), M carries some LCK metric with potential.
A counterexample is one compact (M, ω, θ) with (H_a), a < 0, such that M carries no LCK metric with
potential.

**Update (round 2, part3_round2.md).** Conjecture S is proved there (Theorem R2.6), and the homogeneous case
Γ\G with invariant J and invariant Lee class is settled as Yes (Corollary R2.7). The statements below that call
Conjecture S open are superseded.

**Result.** Still **open**. Nothing below proves the statement, and no counterexample was found.
New in this file:

1. The volume-density potential equals e^{u/(2w)}·(conformal factor), and the conformal factor
   itself in the Ricci gauge (Prop. 1.2). So that route reformulates the question; it does not
   answer it.
2. A general obstruction (Lemma N): if M has a volume form μ with Ric(μ) ≤ 0, then no LCK structure
   on M satisfies the hypothesis.
3. Lemma N disposes of all Oeljeklaus–Toma manifolds, every type (s, t), every LCK metric
   (Prop. 3.1), and of all almost abelian solvmanifolds with invariant complex structure, every LCK
   metric (Theorem 4.4).
4. For solvmanifolds Γ\G with a left-invariant complex structure, the invariant Chern–Ricci form
   satisfies ρ(Y, JY) = −tr(Q_Y²), where Q_Y is the J-antilinear part of ad_Y (Prop. 4.2). If the
   Lee class is invariant, a = tr(J ad_{JU})/(2|θ|²) (Prop. 4.3). With Milnor's theorem on scalar
   curvature this gives **a ≥ −¼** for every such solvmanifold (Cor. 4.3′).
5. Numerical searches over 6-dimensional unimodular solvable Hermitian Lie algebras with an
   invariant LCK structure found only a ∈ {0, ¼, ½, 1}. With a penalty pushing to a ≤ −0.1 (or
   a ≤ −0.01), no start converged. In dimension 4 the same penalised search without solvability
   finds a < 0 (Hopf type) at once (§4.5).
6. Lemma N cannot finish the solvmanifold case alone: random 6-dimensional solvable Hermitian
   algebras with a positive eigenvalue of ρ_inv exist numerically (§4.6).
7. Products, blow-ups, Kato manifolds of blow-up type, nilmanifolds, Vaisman and toric manifolds
   either fail the hypothesis or are already LCK with potential (§5).

The main remaining gaps are **Conjecture S** (§4.6: invariant LCK on a unimodular solvable algebra
with ρ = −a d^cθ forces a ≥ 0; known a ≥ −¼) and the non-homogeneous case. A counterexample would
have to be either a solvmanifold in the window −¼ ≤ a < 0, or a non-homogeneous, non-Kato LCK
manifold without potential, of a type not known to me.

## 1. Reformulations and the volume-density idea

**Lemma 1.1 (proof.md Lemma 1, counter.md Lemma A).** Assume (H_a), a = −w < 0. Let u be the
function of proof.md Lemma 1, so that Ric(ω) = w d^cθ + ½ dd^c u. On the Kähler cover, ω̃ = φ π*ω
and d^cθ = dd^c log φ. Since Ric(ω) = Ric(ω̃) + (n/2) d^cθ (check2 C1),

  Ric(ω̃) = (w − n/2) dd^c log φ + ½ dd^c u,  and  |Ω̃|²_{ω̃} := i^{n²}Ω̃∧Ω̄̃/ω̃ⁿ = e^{u} φ^{2w−n}.

The second identity is the definition of u rewritten: i^{n²}Ω̃∧Ω̄̃/π*ωⁿ = e^{u}φ^{2w} and ω̃ⁿ = φⁿπ*ωⁿ.
Under a conformal change ω′ = e^{h}ω, u′ = u − (n − 2w)h + const. Hence:
* if w ≠ n/2, there is a metric in the conformal class, unique up to homothety, with u constant
  (the **Ricci gauge**: Ric(ω) = w d^cθ);
* if w = n/2 (the Hopf value), u mod constants is a conformal invariant, and a Ricci gauge exists
  iff u is constant. On the standard Hopf manifold u is constant and the cover is Ricci-flat.

**Prop. 1.2 (the volume-density potential is the conformal factor).** For a volume form μ on M put

  F_μ := (i^{n²} Ω̃∧Ω̄̃ / π*μ)^{1/(2w)}.

(a) F_μ is automorphic of weight χ, dd^c log F_μ = Ric(μ)/w, and every positive function of weight
χ is F_μ for exactly one μ.

(b) For every LCK metric ω in the class, F_{ωⁿ} = e^{u/(2w)} φ. In the Ricci gauge, F_{ωⁿ} = c·φ.

(c) M has an LCK metric with potential in the Lee class [θ] ⟺ dd^c F_μ > 0 for some μ ⟺
w^{−1}Ric(μ) + θ_μ∧θ_μ^c > 0 for some μ, with θ_μ = −d log F_μ (proof.md Prop. 3.1(c)).

*Proof.* (a) Ω̃∧Ω̄̃ has weight χ^{2w} and μ is invariant, so F_μ has weight χ. Locally
log|f|² is pluriharmonic for f holomorphic, which gives dd^c log F_μ = −(2w)^{−1} dd^c log(μ/|dz|²)
= Ric(μ)/w. If F has weight χ, then μ := Ω̃∧Ω̄̃/F^{2w} is Γ-invariant. (b) By Lemma 1.1,
F_{ωⁿ}^{2w} = i^{n²}Ω̃∧Ω̄̃/π*ωⁿ = e^{u}φ^{2w}. (c) dd^c F/F = dd^c log F + d log F ∧ d^c log F. ∎

**What this gives.** The candidate "(volume density)^{1/(nα)}" is the potential F_μ with μ the
volume form of ω, up to the normalisation of exponents. By Prop. 1.2(b) it equals e^{u/(2w)}φ, and
in the Ricci gauge it is the conformal factor φ itself. So the question "is F_{ωⁿ} psh?" is the
question whether this particular automorphic function is psh; and "does some F_μ work?" is the
original question (Prop. 1.2(c)). The hypothesis K = L^{−w} fixes only the *class* of Ric(μ): it is
w d^cθ up to dd^c of a function. It gives no sign for dd^c F_μ, since neither Ric(μ) nor d^cθ is
signed for a general LCK metric. So the volume-density route is an exact reformulation, not a
proof. **Failed attempt, recorded.**

**Sufficient conditions that follow.**
* If some volume form μ has Ric(μ) ≥ 0 and Ric(μ) > 0 on ker θ_μ ∩ ker θ_μ^c, then F_μ is a
  potential (Prop. 1.2(c)). This is "transversally Fano" in a strong pointwise sense. For a
  Vaisman metric with a < 0 it holds for the metric of proof.md Thm 1A (transverse Calabi–Yau with
  Ric^T = −a ω₀ > 0), consistent with Vaisman manifolds having potentials.
* If w = n/2 and u is constant, the cover (M̂, ω̃) is Ricci-flat Kähler with Γ acting by
  homotheties. If it is moreover a Riemannian cone, φ = r² is a potential. Ricci-flatness alone
  does not give the cone structure. **GAP.**

## 2. A general obstruction

**Lemma N (non-positive Ricci volume).** Let M be compact complex and μ a volume form with
Ric(μ) ≤ 0 as a (1,1)-form. Then no LCK structure on M with [θ] ≠ 0 satisfies (H_a) with a < 0. If
Ric(μ) ≢ 0, any LCK structure with (H_a) has a > 0. If Ric(μ) ≡ 0, it has a = 0.

*Proof.* Let g be the Gauduchon metric of the LCK conformal class. Ric(μ) is the curvature form of
K^{−1} with the metric induced by μ, so deg_g K = −(2π)^{−1}∫ Ric(μ) ∧ g^{n−1} ≥ 0. The integrand
is (tr_g Ric(μ)/n) gⁿ with tr_g Ric(μ) ≤ 0. If Ric(μ) ≢ 0, the trace is negative on an open set,
and deg_g K > 0. By proof.md Lemma 5, sign a = sign deg_g K. ∎

The lemma does not use the LCK metric, only μ. So it rules out a complex manifold for *all* LCK
structures and all Lee classes at once.

## 3. Oeljeklaus–Toma manifolds, all types (s, t)

**Prop. 3.1.** Let X = X(K, U) be any OT manifold, s ≥ 1, t ≥ 1, U an admissible group of totally
positive units. Then (H_a) with a < 0 fails for every LCK structure on X. This includes t ≥ 2, where
LCK metrics exist only under the condition |σ_{s+1}(u)| = … = |σ_{s+t}(u)| for all u ∈ U
(Vuletescu; cited).

*Proof.* X = (Hˢ × ℂᵗ)/(U ⋉ O_K) with u·(w, z) = (σ_i(u)w_i, σ_{s+j}(u)z_j) and translations by
σ(O_K). Put σ = dw_1∧…∧dw_s∧dz_1∧…∧dz_t and μ = i^{n²}σ∧σ̄ · ∏ y_i^{−1}, y_i = Im w_i.
* Translations fix y and σ. Under u, i^{n²}σ∧σ̄ gains ∏σ_i(u)² ∏|σ_{s+j}(u)|² and ∏y_i^{−1}
  gains ∏σ_i(u)^{−1}. So μ gains ∏σ_i(u)·∏|σ_{s+j}(u)|² = N(u) = 1 (a totally positive unit has
  norm 1). So μ descends to X.
* Ric(μ) = −√−1 ∂∂̄ log ∏y_i^{−1} = Σ_i √−1 ∂∂̄ log y_i, and
  ∂_{w}∂_{w̄} log y = −1/(4y²). So Ric(μ) = −Σ_i (4y_i²)^{−1} √−1 dw_i∧dw̄_i ≤ 0, nonzero.
Lemma N gives a > 0 for every LCK structure. ∎

This is independent of t and of the existence of LCK metrics. It confirms counter.md §5 for t = 1
and extends it to all t. Checked in ot_check.py for (s, t) ∈ {(1,1), (2,1), (3,1), (2,2), (3,2), (4,3)}.
In the proof.md normalisation the OT metric of type (s, 1) has a = ½ (counter.md: K = L^{+1}).

## 4. Solvmanifolds with invariant complex structure

Throughout, G is a simply connected Lie group with a lattice Γ (so g is unimodular), J is a
left-invariant integrable complex structure, and M = Γ\G. Fix an invariant Hermitian metric and an
adapted orthonormal basis. Put ψ(Z) := tr(J ad_Z) and, for Y ∈ g, ad_Y = P_Y + Q_Y with P_Y
J-linear and Q_Y J-antilinear.

**Lemma 4.1 (invariant Chern–Ricci form).** The Chern–Ricci form of any invariant volume form is the
invariant 2-form ρ = ½ dψ, i.e. ρ(X, Y) = −½ ψ([X, Y]).

This is the unimodular case of the standard formula for the Chern–Ricci form of a left-invariant
Hermitian structure. liealg.py computes ρ independently, as 2 d(Im β) where dσ = β∧σ for
σ = ∧(e^{2k−1} + i e^{2k}). The constant 2 is calibrated on the Hopf surface ℝ ⊕ su(2), where
proof.md gives a = −1. Identity (I3) of analyse6.py checks the trace of Lemma 4.1 on all solutions.

**Prop. 4.2 (ρ in terms of the antilinear part).** For every Y ∈ g,

  ρ(Y, JY) = −tr(Q_Y²).

*Proof.* Integrability (N = 0, read as an operator identity in the second slot) gives
[ad_{JX}, J] = ad_X + J ad_X J = 2Q_X. The left side is 2Q_{JX}J, so Q_{JX} = J Q_X. Next,
ψ([Y, JY]) = tr(J[ad_Y, ad_{JY}]) = tr([J, ad_Y] ad_{JY}) = 2 tr(J Q_Y (P_{JY} + J Q_Y)).
J Q_Y P_{JY} anticommutes with J, so its trace is 0. J Q_Y J Q_Y = Q_Y². So
ψ([Y, JY]) = 2 tr(Q_Y²), and Lemma 4.1 gives the claim. ∎

Equivalently, with q = g^{1,0} ⊂ g_ℂ, y = Y^{1,0} and μ_q(z) := tr(ad_z|_q) (a character of q):
ρ(Y, JY) = −4 Re μ_q(pr_q[y, ȳ]). (Derivation: dσ = β∧σ where β on q̄ is minus the trace of the
action of q̄ on g_ℂ/q̄ ≅ q, and λ = −μ_q by unimodularity. Checked as (I7) in analyse6.py.)

Prop. 4.2 is metric-free, as it must be: all invariant volume forms are proportional. Checked
numerically as (I6) in analyse6.py.

**Prop. 4.3 (reduction to the Lie algebra).** Suppose the Lee class of an LCK structure on M has an
invariant representative θ ∈ g* (automatic when G is completely solvable, by Hattori's theorem, or
nilpotent, by Nomizu's theorem). Then:

(a) M carries an invariant LCK metric ω_inv with Lee form θ. It is Gauduchon.

(b) (H_a) holds ⟺ ρ = −a d^cθ in Λ²g*, with d^cθ := d(θ∘J).

(c) With U = θ^♯: Ĥ := ½ Σ_i [e_i, Je_i] = (n−1) JU. In particular JU ∈ [g, g]. Moreover
tr_ω d^cθ = (n−1)|θ|², and

  a = ψ(JU) / (2|θ|²) = tr(J ad_{JU}) / (2|θ|²).

*Proof.* (a) Conformally change ω so that its Lee form is θ. Then apply Belgun's symmetrisation
(averaging over Γ\G with the bi-invariant measure). It commutes with d and J, preserves positivity,
and is linear over invariant forms, so the average of dω = θ∧ω is dω_inv = θ∧ω_inv. On a unimodular
Lie algebra every exact invariant top-degree form vanishes, so dd^c ω_inv^{n−1} = 0.
(b) (H_a) depends only on K and χ, so it can be tested with ω_inv. By Lemma A (counter.md), (H_a)
holds iff some volume form μ has Ric(μ) = −a d^cθ. Write μ = e^{−u} μ_inv, so that
Ric(μ) = ρ + ½dd^c u. Averaging gives ρ = −a d^cθ, since the average of dd^c u is dd^c of a constant.
The converse is immediate.
(c) Contract dω = θ∧ω against (e_i, Je_i). On a unimodular algebra the trace terms tr ad_X vanish,
which gives −2ω(Ĥ, X) = (2n−2)θ(X), i.e. Ĥ = (n−1)JU. Ĥ is a sum of brackets. Then
tr_ω d^cθ = −θ(JĤ) = (n−1)|θ|². By (b), ½ψ + a θ∘J vanishes on [g, g]. Evaluating at JU ∈ [g, g]
gives ½ψ(JU) − a|θ|² = 0. ∎

Checked numerically: (I1), (I5) in analyse6.py.

**Corollary 4.3′ (a ≥ −¼ on solvable groups).** In the setting of Prop. 4.3 with G solvable,
a ≥ −¼, with equality only if the invariant metric is flat.

*Proof.* For an LCK metric, the conformal-change formulas for the Riemannian and Chern scalar
curvatures give s_C = s_Riem − (n−1)δθ + ((n−1)/2)|θ|², with s_C := 2 tr_ω Ric(ω). For ω_inv,
δθ = 0 (Gauduchon). By (b) and (c), s_C = −2a tr_ω d^cθ = −2a(n−1)|θ|². Hence

  a = −¼ − s_Riem / (2(n−1)|θ|²).

Milnor's theorem (a left-invariant metric on a solvable Lie group has s_Riem < 0 unless it is flat)
gives a ≥ −¼. ∎

The identity s_C = s_Riem + ((n−1)/2)|θ|² is (I2) in analyse6.py. Corollary 4.3′ leaves the window
−¼ ≤ a < 0 open: Milnor's bound alone does not give the sign. **Failed attempt at a full sign
lemma, recorded.**

**Theorem 4.4 (almost abelian solvmanifolds).** Let g = ℝf₀ ⋉_A h with h abelian of codimension 1,
J integrable, and any invariant metric. Then ρ = −½ a₀² f⁰∧f¹ ≤ 0 with a₀ = f¹(A f₁), f₁ = J f₀,
f₀ ⊥ h. Hence by Lemma N no compact almost abelian solvmanifold with invariant complex structure
satisfies part 3's hypothesis, for any LCK structure. For the invariant LCK structures (θ = λf⁰,
A = diag((n−1)λ, −λ/2 + C), C ∈ u(n−1)) the exponent is a = (n−1)/2.

*Proof.* Choose f₀ ⊥ h, |f₀| = 1. Then f₁ := Jf₀ ⊥ f₀, so f₁ ∈ h, and V := ⟨f₀, f₁⟩^⊥ ⊂ h is
J-invariant. For x ∈ V, N(f₀, x) = −(JAJx + Ax) = 0, since f₁, x, Jx lie in the abelian ideal h.
So A|_V commutes with J; and AJx = JAx ∈ h forces the f₁-component of Ax to vanish. Hence AV ⊂ V, so A = [[a₀, 0], [v, B]] on
h = ℝf₁ ⊕ V. Then ψ(x) = f¹(Ax) for x ∈ h, so ψ = c f⁰ + a₀ f¹, and
ρ = ½dψ = ½a₀ df¹ = −½a₀² f⁰∧f¹. For the LCK case, dω = θ∧ω with θ = λf⁰ forces v = 0 and
B = −(λ/2)Id + C with C ∈ u(n−1). Unimodularity gives a₀ = (n−1)λ. Then
d^cθ = d(θ∘J) = −λ df¹ = (n−1)λ² f⁰∧f¹, so a = (n−1)/2. ∎

Checked in almost_abelian.py for n = 2, …, 5 (a = (n−1)/2, ρ ≤ 0), and in almost_abelian_general.py for random
integrable A with v ≠ 0 and no LCK condition, n = 2, 3, 4 (ρ ≤ 0, rank 2). This family contains Inoue S⁰ (n = 2, a = ½), the OT manifolds of
type (1, n−1), and the LCK generalised Inoue manifolds of Endo–Pajitnov type.

**Nilmanifolds.** For nilpotent g there is an invariant closed (n,0)-form (Salamon's theorem), so
K_M is holomorphically trivial. Under (W) this forces χ^{−a} = 1, so a = 0. The hypothesis fails.
(Invariant LCK nilmanifolds are of Vaisman type, Sawai's theorem, and already have a potential.)

### 4.5 Numerical search, real dimension 6

Unknowns: all structure constants of a 6-dimensional Lie algebra (standard J and metric, which is no
loss of generality for an adapted orthonormal basis), the Lee form θ and the exponent a. Equations:
Jacobi, N = 0, unimodular, dθ = 0, dω = θ∧ω, ρ = −a d^cθ, ‖d^cθ‖ = 1 (scale; d^cθ ≠ 0 on a compact
non-Kähler LCK manifold since deg L > 0), and optionally Cartan's solvability criterion
B(g, [g, g]) = 0. Solver: scipy least_squares from random starts.

| run | starts | converged | exponents a found |
|---|---|---|---|
| dim 4, solvable (control) | 30 | 30 | 0, ½, 1 only (Kodaira–Thurston/Heisenberg×ℝ, Inoue S⁰, S⁺) |
| dim 4, unimodular, any | 30 | 30 | negatives (−0.21) and a continuum in [0, 0.57] |
| dim 4, unimodular, penalty a ≤ −0.1 | 30 | 29 | all a < 0, all with ad_θ skew (Hopf type ℝ ⊕ su(2)) |
| dim 4, solvable, penalty a ≤ −0.1 | 30 | 0 | none |
| dim 6, solvable | 80 | 77 | 0 (41), ¼ (24), ½ (11), 1 (1) |
| dim 6, solvable, penalty a ≤ −0.1 | 80 | 0 | none |
| dim 6, solvable, penalty a ≤ −0.01 | 60 | 0 | none |
| dim 6, seeded by the positive-ρ algebras of §4.6, a ≤ −0.1 | 24 | 0 | none |

The dim-4 rows reproduce the known answer (proof.md Thm 3, Inoue weights of check2 C3), which
validates the solver. The penalised solvable runs never converge, while the penalised
non-solvable run in dimension 4 converges at once to Hopf-type algebras. (A dimension-6
non-solvable control was started and stopped after 72 minutes without output; it is not used.)

Random solvable unimodular Hermitian algebras *without* the LCK condition (rho_sign6.py): in
dimension 4, 30 of 30 converged and all had ρ ≤ 0 (largest eigenvalue of ρ(·, J·) ≤ 3.5e−9; rho_sign6.py 4 30 0).
In dimension 6, 30 of 30 converged; 27 had ρ ≤ 0 up to 2e−11, and 3 had a positive eigenvalue
(see §4.6).

### 4.6 Sign of ρ_inv: Lemma N does not cover all solvmanifolds

A natural guess is **(S′)**: ρ_inv ≤ 0 on every unimodular solvable Lie algebra with integrable J,
i.e. tr(Q_Y²) ≥ 0 for all Y. With Lemma N it would exclude every solvmanifold with invariant
complex structure, for every LCK structure. It holds for nilpotent algebras (ρ = 0) and for almost
abelian ones (Thm 4.4). It fails for non-solvable algebras: on ℝ ⊕ su(2) (Hopf), ρ ≥ 0.

**(S′) is false numerically in real dimension 6.** rho_sign6.py found 30 random solvable
unimodular Hermitian algebras (no LCK condition). Three of them (starts 2, 26, 29 of seed 1) have a
positive eigenvalue of ρ(·, J·), up to 2.9e−4 at ‖C‖ = 1. The Jacobi, Nijenhuis, unimodularity and
Cartan residuals are all below 2e−16 (rho_pos6.py, rho_pos6.log). In start 29 the trace is
positive too (+5.7e−4). These algebras have dim [g, g] = 4, and ad_Y has nearly imaginary
eigenvalues; they are close to the flat (rotation-type) solvable algebras. So Lemma N alone cannot
dispose of all solvmanifolds, and the LCK condition must be used.

**Conjecture S (what is left for solvmanifolds).** Every invariant LCK structure on a unimodular
solvable Lie algebra satisfying ρ = −a d^cθ has a ≥ 0.

Known: a ≥ −¼ (Cor. 4.3′). Evidence: the penalised searches of §4.5. In addition, the three
positive-ρ algebras above were used as seeds (8 rescaled and perturbed starts each, random θ) for
the LCK + (H_a) system with a ≤ −0.1: 0 of 24 converged (seeded_lck6.py). Proved cases: nilpotent
(a = 0) and almost abelian (a = (n−1)/2).

Complex form of Prop. 4.2, for a future proof. Put q = g^{1,0}, a complex subalgebra with
g_ℂ = q ⊕ q̄. For y ∈ q let B_y: q̄ → q, w̄ ↦ pr_q[y, w̄]. Then Q_Y swaps q and q̄ by B_y and
B̄_y, so tr(Q_Y²) = 2 Re tr_q(B_y B̄_y). Equivalently, ρ(Y, JY) = −4 Re μ_q(pr_q[y, ȳ]), with
μ_q(z) = tr(ad_z|_q) the trace character of q (identity (I7) in analyse6.py). Proving Conjecture S
needs the LCK input of Prop. 4.3(c) (JU ∈ [g, g], and ad_{JU} ∈ sp(ω) because L_{JU}ω = i_{JU}(θ∧ω) + d(i_{JU}ω) = θ∧θ − dθ = 0) on top of
this. **GAP.**

## 5. Other families

* **Products C × N with C a curve.** If C × N is LCK, then N is LCK with potential (OV Thm 37.14).
  More directly, C × N → N is a smooth elliptic fibration when C is elliptic, so C × N is a finite
  quotient of a Vaisman manifold (OV Prop. 37.11), hence LCK with potential. If g(C) ≥ 2, K is not
  flat. If C = ℙ¹, the fibres of C × N → N are genus-0 curves and the metric is GCK (OV Rem. 37.10).
  A finite quotient of a manifold with an LCK potential again has one, by the averaging argument of
  counter.md Thm 4, step 6. (The normal core Z′ of the deck group ℤ is central because
  χ(γzγ^{−1}) = χ(z) ≠ 1 rules out γzγ^{−1} = z^{−1}.) So no product with a curve is a
  counterexample. (Remark: on E × N reading (W) is *not* automatically violated, because flat bundles on an elliptic curve with any modulus character can
  be holomorphically trivial after a unitary twist.)
* **Products with a Kähler factor of dimension ≥ 2.** Not LCK (OV Cor. 37.13). **Products of two
  quasi-regular Vaisman manifolds.** Not LCK (OV Cor. 37.12).
* **Blow-ups.** A line ℓ in the exceptional divisor has K·ℓ = −(n − 1) ≠ 0, so K is not flat.
* **Kato manifolds.** If the modification is a composite of point blow-ups, the Kato manifold is a
  small deformation of a Hopf manifold blown up at N points (Kato's theorem; cited, not re-checked
  here in dimension ≥ 3). The real first Chern class is a deformation invariant. On the blow-up,
  c₁(K)_ℝ = π*c₁(K_H)_ℝ + (n−1)Σ_j [E_j] with E_j the total transforms, and its pairing with a
  line in the last exceptional divisor is −(n−1) ≠ 0. So c₁(K)_ℝ ≠ 0 and K is not flat.
  For a general modification, K = O(D) ⊗ (flat) with D the effective image of the exceptional
  divisors. An effective divisor can carry a flat bundle (z₁ = 0 on a Hopf manifold does), so this
  alone does not exclude flatness. **GAP** for Kato manifolds of non-blow-up type.
* **Vaisman, LCK with potential, Hopf, toric.** Already LCK with potential (toric LCK are Vaisman,
  Madani–Moroianu–Pilca). For Vaisman with a < 0 the leaf space is orbifold-Fano, so b₁ = 1, and no
  twisted Lee class exists. This matters only for the stronger reading "the given ω has a
  potential".
* **Mixed Hopf–OT constructions.** On W = (ℂ^p∖0) × Hˢ × ℂᵗ, add a scaling ζ ↦ ρ(u)ζ (or an
  extra generator λ). Cocompactness needs units of rank s + 1. For a field of signature (s, t) this
  forces t ≥ 2. An automorphic Kähler form then needs |σ_{s+1}(u)| = |σ_{s+2}(u)| on a rank-(s+1)
  lattice of units, which is impossible since that condition cuts the unit lattice to rank s. With an
  extra generator λ, the ℂᵗ-terms have weight 1 under λ while the ζ-terms do not. With torus
  fibres of dimension ≥ 2 the total space is GCK by OV Prop. 37.8. **No LCK example produced.**
  Failed attempt.

## 6. Where a counterexample would have to live

Combining §§2–5, a counterexample (M, ω, θ), n ≥ 3, must have all of the following:
* K_M flat with deg_g K < 0, so c₁(M)_ℝ = 0, kod M = −∞, and M has no volume form with Ric ≤ 0;
* M not a solvmanifold of almost abelian or nilpotent type, not OT, not a blow-up, not a product
  with a curve or with a Kähler factor, not Kato of blow-up type, not Vaisman or toric;
* if M is a solvmanifold with invariant J and invariant Lee class, then −¼ ≤ a < 0 and
  Conjecture S fails for its Lie algebra.

## 7. Evidence, replay, next test

Scripts (venv python `python3 -I`):

```
cd state/jobs/bucharest-unsolved/solve/OV47-63
python -I liealg.py                  # calibration c0 = 2 on Hopf R+su(2); Inoue S0 gives a = 1/2
python -I almost_abelian.py          # Thm 4.4: a = (n-1)/2, rho <= 0, n = 2..5: PASS
python -I almost_abelian_general.py  # Thm 4.4 without LCK: rho <= 0 for random integrable A
python -I ot_check.py                # Prop 3.1: invariance and rho <= 0 for six (s,t): PASS
python -I search_free.py 4 30 1 0    # dim-4 solvable: a in {0, 1/2, 1}       (sf4s.log)
python -I search_free.py 4 30 0 0 1  # dim-4 unimodular, a <= -0.1: Hopf type (sf4u_neg.log)
python -I search_free.py 4 30 1 0 1  # dim-4 solvable, a <= -0.1: 0 converged (sf4s_neg.log)
python -I search_free.py 6 80 1 1    # dim-6 solvable: a in {0, 1/4, 1/2, 1}  (sf6s_seed1.log)
python -I search_free.py 6 80 1 2 1  # dim-6 solvable, a <= -0.1: 0 converged (sf6s_neg.log)
python -I search_free.py 6 60 1 4 1 0.01  # dim-6 solvable, a <= -0.01: 0 converged (sf6s_neg001.log)
python -I rho_sign6.py 6 30 1        # random solvable Hermitian algebras: 27/30 rho <= 0 (rho6.log)
python -I rho_pos6.py                # the 3 with a positive rho eigenvalue      (rho_pos6.log)
python -I seeded_lck6.py             # LCK + a <= -0.1 seeded by them: 0/24     (seeded_lck6.log)
python -I analyse6.py 15 7           # identities I1-I7 on 15 dim-6 solutions: PASS (analyse6.log)
```

**Next tests.**
1. Prove Conjecture S (start with 2-step solvable g, and with g = ℝ ⋉ n for n Heisenberg), using
   JU ∈ [g, g], L_{JU}ω = 0 and Cor. 4.3′.
2. Identify the a = ¼ family in dimension 6 (it is not almost abelian, which gives a = 1) and check
   whether it has lattices.
3. Kato manifolds with non-blow-up modifications: compute K on an explicit example.
