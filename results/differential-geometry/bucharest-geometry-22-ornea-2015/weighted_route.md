# GEOMETRY-22 — weighted Bott–Chern route, weak form of OVV Conjecture 1.5

Source: arXiv:1504.01501 (papers/1504.01501.txt), Conjecture 1.5. No literature search was done.
This file adds to proof_attempt.md, which already contains:
* Theorem 1: the obstruction o(ω) ∈ Q := coker(H^1(M;L_R) → H^{0,1}(M;L));
* Theorem 3: the Hopf counterexample to the literal form;
* Theorem 4: C := o(P) is an open convex cone in Q.

Conventions:
* d_θ = d − θ∧ and d^c_θ = I d_θ I^{-1}, normalised so that d_θ d^c_θ u = e^{φ} dd^c(e^{−φ}u) when θ = dφ locally, with dd^c = 2i∂∂̄;
* Jθ := d^cφ, a global 1-form;
* Q(θ) := d_θ d^c_θ 1 = θ∧Jθ − d(Jθ), a real (1,1)-form;
* Gauge rule: d_{θ+dg}(e^{g}u) = e^{g} d_θ u. So d_θ-exactness and d_θd^c_θ-exactness are conformally invariant.

**Weak form (W).** If compact M carries an LCK metric ω with ω = d_θη, then M carries some LCK
metric with positive potential (any Lee form).

**Verdict.** (W) is neither proved nor disproved here. What is proved:
* reductions, in §1 and §4;
* the case of compact complex surfaces, which reduces (W) to hypothetical class VII_0^+ surfaces with no rational curve (§3);
* the solvmanifold case, as a finite-dimensional criterion with the sign of the potential automatic (§2);
* partial positivity results, in §4.

A search for a counterexample among invariant structures (§5) found none.

---

## 1. Obstructions to a d_θ-exact LCK metric (new, rigorous)

**Lemma 1.1 (trace identity).** Let ω = d_θη be LCK on a compact M of complex dimension n. Then
∫_M ω^n = −n ∫_M θ∧η∧ω^{n−1}. In particular θ is not exact, and η has nonzero mean along Jθ.

*Proof.* ω^k = d_{kθ}(η∧ω^{k−1}) (expand using dω^{k−1} = (k−1)θ∧ω^{k−1}). Also
∫ d_{nθ}α = −n∫θ∧α for every (2n−1)-form α. ∎

**Lemma 1.2 (subvariety obstruction).** Let ω = d_θη be LCK. Let Z ⊂ M be an irreducible compact
subvariety of dimension k ≥ 1 with resolution μ: Ẑ → Z such that μ^*[θ] = 0 in H^1(Ẑ;R). This
holds for example for every rational curve, and for every Z whose resolution has b_1 = 0. Then we
get a contradiction. Hence a manifold with a d_θ-exact LCK metric contains no such Z. In particular
it contains no rational curve, nodal or cuspidal ones included.

*Proof.* Write μ^*θ = dg. Then e^{−kg}μ^*ω^k = d(e^{−kg}μ^*(η∧ω^{k−1})) is exact on the compact
manifold Ẑ. It is ≥ 0 and > 0 on a dense open set, so its integral is both 0 and > 0. ∎

Consistency check: LCK manifolds with potential contain no positive-dimensional compact
subvariety in their Kähler cover either, by the Stein completion. So Lemma 1.2 never contradicts (W).

**Lemma 1.3 (cohomological reformulation, bidegree (1,1), every compact LCK).** The paper's
Proposition 4.1 needs no Dolbeault vanishing in bidegree (1,1), because a 1-form has only two
Hodge components. This gives, for every compact LCK manifold and every weight a, an exact sequence

  H^{0,1}(L^a) ⊕ \overline{H^{0,1}(L^a)} → H^{1,1}_{BC}(M, L^a) → H^2(M, L^a).

The kernel of the real map Δ([β]) = [d_{aθ}(β + β̄)] is exactly the image of
r: H^1(M; L^a_R) → H^{0,1}(L^a), with r[γ] = [γ^{0,1}]. Hence:
* the paper's Conjecture 1.6 at weight a is equivalent to Δ = 0 on H^{0,1}(L^a);
* [ω]_{BC} = Δ(o(ω)). This is proof_attempt.md's Theorem 1.

For LCK manifolds with potential, H^*(M, L) = 0 and Δ is injective. This is what makes the Hopf
counterexample work.

## 2. Solvmanifolds: (W) becomes a finite-dimensional test, and positivity is automatic

Let M = Γ\G with G unimodular, J left-invariant, and H^1(M;R) = H^1(g) (true when G is completely
solvable, and for Inoue/OT). Symmetrisation μ (average of coefficients in an invariant coframe):
* commutes with d, with J and with ∧(invariant forms);
* preserves positivity;
* fixes invariant forms.

**Proposition 2.1.** The following are equivalent:
(a) M carries an LCK metric ω = d_{θ'}d^c_{θ'}ψ with real ψ of arbitrary sign;
(b) M is LCK with positive potential;
(c) there is a closed θ_0 ∈ g^* with Q(θ_0) > 0. Then the constant function 1 is a potential.

*Proof.* (c) ⇒ (b) ⇒ (a) is trivial. For (a) ⇒ (c):
* Gauge θ' = θ_0 + df with θ_0 invariant. Then e^{−f}ω = d_{θ_0}d^c_{θ_0}(e^{−f}ψ), and averaging gives
  0 < μ(e^{−f}ω) = c·Q(θ_0) with c = ∫e^{−f}ψ.
* c = 0 is impossible.
* c < 0 means d(Jθ_0) > θ_0∧Jθ_0 ≥ 0. Then d(Jθ_0) would be an exact positive (1,1)-form on a
  compact manifold, and ∫(dJθ_0)^n = 0 is a contradiction.
* So c > 0. ∎

Similarly, (M has a d_θ-exact LCK metric) ⟺ (some closed θ_0 ∈ g^* and η ∈ g^* give d_{θ_0}η > 0 of
type (1,1)). So on such M, (W) is a statement about the Lie algebra alone.

The pointwise criterion below is valid on any M. Put W := ker θ ∩ ker Jθ. Then
Q(λθ)|_W = −λ dJθ|_W, and Q(λθ) is positive on span(θ^♯, Jθ^♯) up to order λ². This gives:

**Lemma 2.2.** Suppose θ vanishes nowhere and dJθ|_W is definite with a fixed sign. Then
Q(λθ) > 0 for |λ| ≫ 0 of the opposite sign, so M is LCK with constant potential. On a Lie algebra
the converse also holds: Q(λθ) > 0 forces dJθ|_W to be definite. So on a solvmanifold with
H^1 = Rθ, (W) is equivalent to: dJθ|_W is definite.

Inoue S^0 (proof_attempt.md's Theorem 5, re-derived independently): dJθ|_W = 0 and dζ = κθ∧ζ. So the
ζζ̄-part is never d_θ-exact, and there is no d_θ-exact LCK metric. (W) is vacuous there.

## 3. Compact complex surfaces: (W) holds outside the hypothetical "no rational curve" class VII_0^+

Let S be a compact surface with a d_θ-exact LCK metric. By Lemma 1.1, θ is not exact. Vaisman's
theorem (LCK on a Kähler manifold forces exact θ) then shows S is non-Kähler, so b_1 is odd.

The following lists S by type, using classification facts recalled from memory, with no search:
* Elliptic non-Kähler surfaces and Kodaira surfaces: Vaisman, hence LCK with potential.
* Hopf surfaces: LCK with potential.
* Inoue S^0: no exact LCK metric (§2).
* Inoue S^+ carrying LCK metrics (the Tricerri parameters): no exact LCK metric, by proof_attempt.md's S^+
  computation.
* Inoue S^−: double covered by such an S^+, and exactness pulls back.
* Class VII with b_2 > 0 containing a rational curve, in particular all Kato (GSS) surfaces: excluded by Lemma 1.2.

**Corollary 3.1.** (W) holds for every compact complex surface, except possibly a class VII_0^+
surface with no rational curve. No such surface is known; the GSS conjecture says there are none.

## 4. Positivity of the potential (task item 2)

**4.1 The potential can change sign.** On (C^n∖0)/⟨z ↦ 2z⟩ with n ≥ 2, take
Φ = |z|² + 4Re(z_1z_2). It is strictly psh, and Φ(2z) = 4Φ(z). The function ψ = Φ/|z|² is a
d_θd^c_θ-potential of the standard Vaisman form ω_0, yet ψ(1,−1,0,…) = −1. There is also a
nonnegative potential with zeros: |z|² + 2Re(z_1z_2) = |z_1 + z̄_2|² + … for n = 2. So no maximum
principle forces ψ > 0. Note that ψ' = 1 is another potential, differing by a pluriharmonic
automorphic function.

**4.2 Lemma (ψ is positive somewhere).** If ω = d_θd^c_θψ > 0 then max ψ > 0.

*Proof.* If ψ < 0 everywhere, write −ψ = e^{−g}. Then −e^{g}ω = Q(θ − dg), so
d(Jθ') > θ'∧Jθ' ≥ 0 for θ' = θ − dg. That is an exact positive form, a contradiction. ψ ≤ 0
with max ψ = 0 attained at p is also impossible. Locally Φ = e^{−φ}ψ is strictly psh with a local
maximum Φ(p) = 0, which contradicts the positive Levi form. ∎

**4.3 Sufficient condition.** Let t_0 := sup{t : ω + sQ(θ) > 0 for all s ∈ [0,t]}. If
−min ψ < t_0, then ψ + t is a positive potential of the LCK form ω + tQ(θ). The quantity
(−min ψ)·(1/t_0) is invariant under scaling, so this is a genuine condition.

**4.4 Duality (Hahn–Banach plus Krein extension; the Slater point is any real potential).** Assume
a real potential exists for Lee form θ. Then no positive potential exists for Lee form θ if and only
if there is a positive (n−1,n−1)-current T of weight −θ whose twisted dd^c is a nonzero negative
measure: P_θ^*T = −μ with μ ≥ 0 and μ ≠ 0.

Then T(Q(θ)) = −μ(M) < 0, and T(e^{g}Q(θ − dg)) < 0 for all g. So positivity fails exactly when
there is a twisted-plurisuperharmonic positive current, not pluriharmonic, that is negative on every
conformal gauge of Q.

The analogue for the real-potential step is proof_attempt.md's Theorem 4: (W) with fixed class [θ] and a
sign-free potential fails iff there is a positive current T of weight −θ that is twisted-pluriharmonic
(Aeppli-closed) and positive on all d_θ-exact LCK forms. Here is why. T(Q(θ)) = 0, and
T(d_θη) = 2Re⟨[∂_{−θ}T], o(ω)⟩ under Serre duality H^{n,n−1}(L^{-1}) ≅ H^{0,1}(L)^*. So ℓ = [∂_{−θ}T]
is exactly the functional that separates the cone C.

## 5. Search for a Lie-algebra counterexample (numerical, negative)

Family searched: g = RT ⋉_D n, where
* n runs over all 5-dimensional nilpotent algebras L_{5,2..9};
* D is diagonal and traceless (unimodular), at zero weights, at the basis of the weight space, and
  at 4 random weights;
* J is any integrable "pairing" complex structure (all 15 pairings × 8 signs).

For every integrable case and every closed θ sampled, the script maximised λ_min of d_θη over η.

Result (weak/search2.log): the only cases with a d_θ-exact invariant LCK form are Vaisman
R × h_5 (L_{5,4}, D = 0), and all of them have Q(λθ) > 0. There is no candidate counterexample.
This is evidence only, not a proof. The family excludes rotation-type weights (Inoue/OT style) and
abelian factors a of dimension ≥ 2.

## 6. Exact remaining obstruction for (W)

(W) for (M, [θ]) is the conjunction of two statements:

**(A) Real potential.** The cone C = o(P) ⊂ Q = H^{0,1}(L)/r(H^1(M;L_R)) contains 0. Equivalently,
no Aeppli-closed positive current T of weight −θ pairs positively with all d_θ-exact LCK forms.

**(B) Positivity.** Some real potential from (A) can be made positive, possibly after changing the
metric or the Lee class. Equivalently, there is no current T as in §4.4.

Both hold automatically:
* when H^{0,1}(M,L) = 0, for (A);
* on solvmanifolds with H^1 = H^1(g), for (B) (Proposition 2.1);
* on all surfaces outside the GSS-exceptional class (Corollary 3.1).

Neither is proved in general. A counterexample to (W) needs M with:
* no rational curves and no b_1 = 0 subvarieties;
* H^{0,1}(L) ≠ 0;
* C contained in a half-space.

The next test: OT manifolds of type (s,1) via Proposition 2.1, which reduces the question to
"dJθ|_W definite for some closed θ ∈ a^*". Also LCK solvmanifolds with rotation weights and
dim a ≥ 2, extending weak/search2.py.

## Replay

    cd weak
    python sanity.py    # Vaisman R×h5: exact and Q>0
    python search2.py   # §5 search, about 2 min
