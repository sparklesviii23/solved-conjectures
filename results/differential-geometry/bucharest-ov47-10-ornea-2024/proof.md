# Ornea–Verbitsky Question 47.10: an LCK form with a d_θd^c_θ-potential but no positive one

Source: Ornea–Verbitsky, *Principles of LCK geometry* (arXiv 2208.07188, v6.0), Question 47.10 (p. 673),
Theorem 19.17, Definition 12.24 and Proposition 12.25. No literature search was made.

**Question.** Let (M, θ, ω) be compact LCK with ω = d_θd^c_θ φ for some real φ of any sign. Theorem 19.17
gives *some* LCK metric ω′ with an LCK potential. Does ω *itself* have a positive d_θd^c_θ-potential?
The authors expect that it need not.

**Answer: no.** There are counterexamples on every Hopf manifold (C^n∖0)/⟨z ↦ λz⟩ with real λ > 1 and
n ≥ 2. They exist in the Lee class of the standard Vaisman metric (Theorem B), where the potential is
not unique, and in other Lee classes (Theorem A), where it is unique. The failure is invariant under
conformal change. It is also open in the C² topology.

Quantifiers. In Theorem B: there exist n ≥ 2, λ > 1 and a smooth LCK form ω on M = (C^n∖0)/⟨λ⟩ with
ω = d_θd^c_θ φ_0 for a real φ_0, such that **every** real φ with d_θd^c_θ φ = ω has min φ < 0.

---

## 0. Conventions and the dictionary

The book uses d_θ = d − θ∧, d^c_θ = I d_θ I^{-1} and dω = θ∧ω. Let π: M̃ → M be the cover on which
π^*θ = dν. Proposition 12.25 shows e^{−ν}d_θη = d(e^{−ν}η). Since I commutes with multiplication by
functions, also e^{−ν}d^c_θη = d^c(e^{−ν}η). Hence

> (D) φ is a d_θd^c_θ-potential of ω ⇔ Φ := e^{−ν}π^*φ satisfies dd^cΦ = ω̃ := e^{−ν}π^*ω.

Φ is χ-automorphic, with γ^*Φ = χ(γ)Φ, and sign(Φ) = sign(φ). For n ≥ 2 the Lee form is determined by
ω, and ν is determined up to an additive constant. So the set of potentials of ω, and their signs,
depend on ω alone.

**Conformal invariance.** Put ω′ = e^{g}ω. Then θ′ = θ + dg, ν′ = ν + g and ω̃′ = ω̃. So the potentials
of ω′ are exactly e^{g}·(potentials of ω). In particular, "ω has a positive potential" is a property of
the conformal class of ω.

**Hopf set-up.** Take M = (C^n∖0)/⟨z ↦ λz⟩ with λ > 1 real and n ≥ 2. Let ψ be smooth and strictly psh
on C^n∖0, with ψ(λz) = λ^{2a}ψ(z) for some a > 0. Then

  π^*ω := |z|^{−2a} dd^cψ,  θ = −a·d log|z|²,  ν = −a log|z|²

define an LCK structure on M. Here ω̃ = dd^cψ is Kähler and the deck group acts by homotheties. M is not
Kähler, since b_1 = 1. The function φ_0 = ψ/|z|^{2a} is a d_θd^c_θ-potential of ω.

## 1. The kernel of d_θd^c_θ on a Hopf manifold

**Lemma 1.** Let n ≥ 2, λ > 1 real and a > 0. The real functions h on C^n∖0 that are pluriharmonic with
h(λz) = λ^{2a}h(z) are:
* h = Re p, with p a homogeneous holomorphic polynomial of degree 2a, if 2a ∈ Z_{≥1};
* h = 0 if 2a ∉ Z.

*Proof.* C^n∖0 is simply connected for n ≥ 2, and d(d^c h) = 0. So d^c h = dk for a real function k,
and f = h + ik (with the sign of k fixed by the convention) is holomorphic on C^n∖0. By Hartogs, f
extends to an entire function f = Σ_k f_k, written as a sum of homogeneous parts.

From Re f(λz) = λ^{2a}Re f(z), the holomorphic function f(λz) − λ^{2a}f(z) has zero real part. So it is
an imaginary constant ic_0. Uniqueness of the homogeneous expansion gives:
* (λ^k − λ^{2a})f_k = 0 for k ≥ 1;
* (1 − λ^{2a})f_0 = ic_0, so f_0 is imaginary.

Hence f_k = 0 unless k = 2a, and h = Re f_{2a}. ∎

By (D), the potentials of ω are exactly (ψ + h)/|z|^{2a}, with h as in Lemma 1. For a = 1 this means
ψ + Re q with q a holomorphic quadratic form.

## 2. Theorem A: a Lee class where the potential is unique

**Theorem A.** Let n ≥ 2, λ > 1 real and a ∈ [19/20, 21/20] with 2a ∉ Z, for example a = 21/20. Put

  Φ_a(z) = (|z|² + 4Re(z_1z_2))·|z|^{2(a−1)}.

Then ω_a := |z|^{−2a}dd^cΦ_a is an LCK form on (C^n∖0)/⟨λ⟩. Its only d_θd^c_θ-potential, up to a
positive constant factor, is φ = Φ_a/|z|^{2a}. That potential takes the value −1 at [(1,−1,0,…)/√2].

*Proof.* Φ_a is homogeneous of degree 2a under real dilations, so Φ_a(λz) = λ^{2a}Φ_a(z).

Strict psh. Its Levi matrix is homogeneous of degree 2a − 2, so it suffices to work on |z| = 1. Write
f = |z|² + 4Re(z_1z_2) and g = r^b, with r = |z|² and b = a − 1. Then

  L_{fg}(v) = gL_f(v) + fL_g(v) + 2Re(∂f(v)·conj ∂g(v)).

Here L_f(v) = |v|², because Re(z_1z_2) is pluriharmonic. Also L_g(v) = b|v|² + b(b−1)|⟨v,z⟩|² and
∂g(v) = b⟨v,z⟩. On the sphere |f| ≤ 3 and |∂f(v)| ≤ 3|v|. Hence

  L ≥ |v|²(1 − |b|(9 + 3|b−1|)) ≥ 0.39|v|²  for |b| ≤ 1/20.

Lemma 1 says the kernel is 0, so the potential is unique. The value of the potential is
f(1,−1)/2 = 1 − 2 = −1. ∎

The script `check_levi.py` samples the Levi eigenvalues: minimum ≈ 0.89 at a = 1.05, for n = 2 and 3.
Positivity holds up to about a ≈ 1.4.

## 3. Theorem B: the standard Vaisman Lee class, where the kernel {Re q} does not help

**Theorem B.** Let n ≥ 2, λ > 1 real, and

  ψ(z) = |z|² − Re(z_1³)/|z| − Re(z_1⁶)/(16|z|⁴)  on C^n∖0.

Then:
1. ψ is smooth, strictly psh and satisfies ψ(tz) = t²ψ(z) for t > 0. So ω := |z|^{−2}dd^cψ is an LCK
   form on M = (C^n∖0)/⟨λ⟩ with Lee form θ = −d log|z|². This is the Lee form of the standard Hopf
   metric ω_0 = |z|^{−2}dd^c|z|².
2. ω = d_θd^c_θ(ψ/|z|²), so ω has a real potential.
3. Every d_θd^c_θ-potential φ of ω, and of any conformal rescaling e^{g}ω, is negative somewhere on M.

Theorem 19.17 applies (ω′ = ω_0 has the positive potential 1), but ω itself has no positive potential.

### 3.1 Why this ψ: the one-variable obstruction

On the line z_2 = … = z_n = 0, write z_1 = ρe^{iα}. Then ψ = ρ²u(α) with

  u(α) = 1 − cos 3α − (1/16)cos 6α,  u″ + 4u = 4 + 5cos 3α + 2cos 6α = 4x² + 5x + 2 (x = cos 3α).

The discriminant is 25 − 32 < 0, so u″ + 4u ≥ 7/16 > 0, and ψ is strictly subharmonic on the line.
But u is 2π/3-periodic and u(0) = −1/16. Any added quadratic restricts to the line as Re(q_{11}z_1²), and
the three points ω_3^j·e_1 (cube roots of unity) average Re(q_{11}z_1²) to zero. So the pluriharmonic
freedom cannot lift the value −1/16. Without the cos 6α term the trade-off is impossible: one would need
t > 1 for the cos 3α coefficient, but u″ + 4u ≥ 0 forces t ≤ 4/5.

A randomized LP search found this structure. In the extremal one-variable measures, u″ + 4u is three
equally spaced point masses, and min u = −(1/2)max u.

### 3.2 Strict plurisubharmonicity: exact Levi form

On |z| = 1, decompose v = cz + w with Σ z̄_jw_j = 0. Write P = Re z_1³, P_6 = Re z_1⁶, s = |z_1|,
t = s³, x = cos(3 arg z_1). Use the rule for L(Re(z_1^k)r^m) with m = 1 − k/2:
* m = −1/2 for k = 3;
* m = −2 for k = 6.

This gives

  L_ψ(v) = D_1|c|² + A|w|² + Re(c̄ w_1 B),
  D_1 = 1 + (5/4)P + (1/2)P_6,  A = 1 + (1/2)P + (1/8)P_6,  B = (3/2)z_1² + (3/4)z_1⁵.

`verify_B.py` part (1) checks this formula against sympy's ∂²ψ/∂z_j∂z̄_k at 3000 random points of S⁵.
The maximum error is 1e−14.

Bounds:
* D_1 = 1 + (5/4)tx + t²x² − t²/2 ≥ 7/64. The minimum is at t = 1, x = −5/8. For t < 5/8 the minimum
  is at x = −1, with value ≥ 0.41.
* A = 1 + y/2 + y²/4 − t²/8 with y = tx ∈ [−t, t]. Hence A ≥ 1 − t/2 + t²/8 ≥ 5/8.
* |w_1| ≤ (1 − s²)^{1/2}|w| for w ⊥ z.
* |B|² = (9/4)s⁴(1 + tx + t²/4).

So L_ψ > 0 iff the following holds on [0,1]×[−1,1]:

  G(s,x) := D_1A − (9/16)(1 − s²)s⁴(1 + tx + t²/4) > 0.

`verify_B.py` part (2) proves G > 0 by exact-rational interval branch-and-bound. It uses 37 boxes, and
the smallest certified lower bound is 0.0012. The grid minimum of G is 0.072. The sampled minimum
Levi eigenvalue on S⁵ is 0.13, and the value 7/64 ≈ 0.109 is attained on the line z_2 = 0.

Homogeneity of degree 0 of the Levi matrix extends positivity to all of C^n∖0. Smoothness holds because
|z|^{−1} and |z|^{−4} are smooth on C^n∖0.

### 3.3 No positive potential

By (D) and Lemma 1 with a = 1, every potential of ω is φ_q = (ψ + Re q)/|z|², for a holomorphic quadratic
form q. Put p_j = e^{2πij/3}e_1 for j = 0, 1, 2. These points lie on the unit sphere, and their images
in M are distinct. Then

  Σ_j φ_q(p_j) = Σ_j ψ(p_j) + Re(q_{11}Σ_j e^{4πij/3}) = 3·(−1/16) + 0 < 0.

So min φ_q < 0 for every q. Conformal invariance (§0) extends this to e^{g}ω. ∎

### 3.4 Stability and the dual certificate

Both conditions are open in the C² topology on degree-2 homogeneous ψ (equivalently, on the C² topology
of ω on M):
* strict psh, a compact-sphere condition;
* Σ_j ψ(p_j) < 0.

So no-positive-potential is an open, non-empty condition within the Lee class [θ_0]. In the language of
GEOMETRY-22 §4.4, the obstructing object is the measure μ = Σ_j δ_{p_j}. It annihilates the kernel of
d_θd^c_θ, and ∫φ dμ < 0 for every potential φ. This is the finite-dimensional form of the duality there.

## 4. What is and is not settled

* **Settled.** Question 47.10 has a negative answer, by explicit and replayable counterexamples in every
  complex dimension n ≥ 2. They occur both when the potential is unique (Theorem A) and when it is not
  (Theorem B).
* **Not done.**
  - A counterexample on a non-Vaisman LCK-with-potential manifold, for example a non-diagonal Hopf
    manifold.
  - A counterexample with a Vaisman ω. Whether the ω above are Vaisman was not checked; they are not U(n)-invariant.
  - A characterisation of the Lee classes or of the ω that admit positive potentials. A natural
    sufficient condition is GEOMETRY-22 §4.3.
* **Reported limitation.** The quadratic-form step "D_1, A > 0 and |B|²(1−s²) < 4D_1A ⇒ positive
  definite" is elementary (Cauchy–Schwarz plus a 2×2 determinant). Positivity of G is a computer
  certificate in exact rational interval arithmetic, not a hand proof.

## Replay

```
PY=python
cd 
$PY verify_B.py     # (1) Levi formula check, (2) interval certificate G>0, (3) psi(p_j) = -1/16
$PY check_levi.py   # Theorem A sampled Levi eigenvalues, Phi_a(1,-1)/sqrt2 = -1
```
