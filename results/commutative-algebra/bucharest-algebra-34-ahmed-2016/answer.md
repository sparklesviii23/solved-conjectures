# ALGEBRA-34 — Question 16 of Ahmed–Dumitrescu (arXiv:1612.01477)

Status of this note: complete proof written out, not peer reviewed (.md: all claims upheld; three short additions at the end).

## 1. Definitions and known results (copied from the source, papers/1612.01477.txt)

- **SP-domain** (Introduction): "an integral domain whose ideals are products of radical (also called semiprime) ideals".
- **Almost Dedekind** (Introduction): "every localization at a maximal ideal is a rank one discrete valuation domain (DVR)".
- **Definition 1 (ISP-domain).** "We say that a domain A is an ISP-domain (invertible semiprime domain) if every proper nonzero ideal I of A can be written as JQ1 · · · Qn where n ≥ 1, J is an invertible ideal and each Qi is a proper radical ideal."
  So ISP is a condition on *all* proper nonzero ideals, not only on principal or invertible ones. The factors Qi need not be invertible.
- **Critical** (Section 3, after [10]): for A almost Dedekind, "The maximal ideals of A containing a radical invertible ideal are called non-critical, while the others are called critical." Also Vn(I) = {M ∈ Max(A) | I ⊆ M^n}.
- **Theorem 11** ([10, Thm 2.1] plus (g)): for A almost Dedekind these are equivalent: (a) SP; (b) no critical maximal ideals; (c) the radical of an invertible ideal is invertible; (d) every principal ideal is a product of radical ideals; (e) for every nonzero proper (principal) I and n ≥ 1, Vn(I) is closed and Vm(I) = ∅ for large m; (f) unique factorization I = J1⋯Jn with radical J1 ⊆ ⋯ ⊆ Jn; (g) I = √I·H for some ideal H.
- **Corollary 4.** Any one-dimensional ISP-domain is almost Dedekind.
- **Theorem 5.** An ISP-domain is a strongly discrete Prüfer domain and each nonzero prime lies in a unique maximal ideal.
- **Theorem 13.** If A is almost Dedekind with weak factorization (each nonzero element lies in only finitely many noninvertible maximal ideals), then SP ⇔ ISP ⇔ (conditions on "clean" ideals).
- **Corollary 14.** Almost Dedekind with finitely many noninvertible maximal ideals: ISP ⇔ SP.
- **Question 16.** "Is every one-dimensional ISP-domain an SP-domain ?"

## 2. Answer

**No.** There is a one-dimensional Bezout (hence Prüfer, almost Dedekind) ISP-domain D that is not an SP-domain. Its maximal spectrum is βℕ. The points of ℕ give invertible maximal ideals; every point of ℕ* = βℕ∖ℕ gives a critical maximal ideal.

## 3. The example

Let E be the group of bounded sequences a: ℕ → ℤ with a(n) even for all but finitely many n. Order E pointwise. E is a lattice-ordered abelian group: (a∧b)(n) = min(a(n), b(n)) is again bounded and eventually even.

*(cited)* Krull–Jaffard–Ohm–Kaplansky theorem (Gilmer, Multiplicative Ideal Theory, §18): every lattice-ordered abelian group is the group of divisibility of a Bezout domain. So fix a Bezout domain D with quotient field K and a surjective map v: K* → E such that:
v(zw) = v(z)+v(w); z ∈ D ⇔ v(z) ≥ 0; zD ⊆ wD ⇔ v(z) ≥ v(w).
Bezout gives (z,w)D = dD with v(d) = v(z)∧v(w), hence v(z+w) ≥ v(z)∧v(w) when z+w ≠ 0.

For x ∈ X := βℕ (points: n ∈ ℕ and free ultrafilters q ∈ ℕ*) define λ_x: E → ℤ by
λ_n(a) = a(n), λ_q(a) = (lim_q a)/2.
lim_q a exists because a is bounded. It is even because a is eventually even and q is free. Each λ_x is a surjective group homomorphism that preserves ∧ (for λ_q: lim_q min(a,b) = min(lim_q a, lim_q b)). For a ∈ E write â(x) = λ_x(a).

**Lemma 0 (supports).** For 0 ≤ a ∈ E, Z(a) := {x : â(x) ≥ 1} equals cl_{βℕ}{n : a(n) ≥ 1}. For a ≠ 0 it is closed and nonempty, and Z(a∧b) = Z(a) ∩ Z(b).
*Proof.* On ℕ this is clear. For q: â(q) ≥ 1 ⇔ lim_q a ≥ 2 ⇔ {a ≥ 2} ∈ q ⇔ {a ≥ 1} ∈ q, because {a = 1} is finite. ∎

### 3.1 D is one-dimensional almost Dedekind with Max(D) = {P_x : x ∈ βℕ}

Put v_x = λ_x∘v: K* → ℤ. This is a surjective discrete valuation: it is multiplicative, and v_x(z+w) ≥ min(v_x z, v_x w) because λ_x preserves order and ∧. Let V_x be its valuation ring and P_x = {z ∈ D : v_x(z) ≥ 1} ∪ {0}. P_x is a nonzero prime of D.

(A) D_{P_x} = V_x. Write z ∈ K* as a/b with a, b ∈ D, and divide both by gcd(a,b). This gives a coprime representation: v(a)∧v(b) = 0. Then min(v_x a, v_x b) = 0. If v_x(z) ≥ 0 then v_x(b) = 0, so b ∉ P_x and z ∈ D_{P_x}. The inclusion D_{P_x} ⊆ V_x is clear. So D_{P_x} is a DVR.

(B) Every proper nonzero ideal I lies in some P_x. U_I := v(I∖0) ⊆ E^+ does not contain 0 and is closed under ∧ (gcds of elements of I lie in I). So by Lemma 0, {Z(u) : u ∈ U_I} is a family of closed sets of the compact space βℕ with the finite intersection property. Pick x in the intersection. Then v_x ≥ 1 on I∖0, so I ⊆ P_x.

(C) For x ≠ y pick A ⊆ ℕ with x ∈ cl A and y ∉ cl A, and take z with v(z) = 2·1_A. Then z ∈ P_x∖P_y.

From (A)–(C): the maximal ideals are exactly the P_x, they are pairwise distinct, and each localization is a DVR. So D is almost Dedekind and dim D = 1.

### 3.2 Ideals as profiles

For a nonzero ideal I put f_I(x) = min{v_x(z) : z ∈ I∖0}. Then I·D_{P_x} = {z : v_x(z) ≥ f_I(x)}.
*(cited, standard)* I = ∩_{M∈Max} I D_M for any ideal I of a domain. Hence I = {z ∈ D : v_x(z) ≥ f_I(x) ∀x} ∪ {0}, so **a nonzero ideal is determined by its profile.** Localization also gives:
- f_{IJ} = f_I + f_J;
- f_{zD} = (v(z))^;
- f_I = inf_{z∈I∖0} (v(z))^ (pointwise).
- *Invertible ideals* = principal ideals (Bezout) = profiles â with 0 ≤ a ∈ E.
- *Radical ideals.* A nonzero I is radical iff f_I takes values in {0,1}:
  - If I is radical, so is each localization I D_{P_x}, which is therefore P_xD_{P_x} or D_{P_x}.
  - Conversely, a {0,1}-valued profile makes I = ∩_{x∈V(I)} P_x.
- For every nonempty closed C ⊆ βℕ, R_C := ∩_{x∈C} P_x is a proper radical ideal with profile 1_C. For y ∉ C, compactness gives A ⊆ ℕ with C ⊆ cl A and y ∉ cl A. Then z with v(z) = 2·1_A lies in R_C and has v_y(z) = 0.

### 3.3 D is an ISP-domain

Let I be proper and nonzero, f = f_I, and T = v(I∖0) ⊆ E^+. Then:
- φ := f|ℕ = inf_{t∈T} t (pointwise). It is bounded, since φ ≤ t₀ for any t₀ ∈ T.
- ψ := f|ℕ* satisfies ψ(q) = inf_t (lim_q t)/2.

Two facts:
- (i) ψ(q) ≥ (lim_q φ)/2, because t ≥ φ for every t ∈ T.
- (ii) For each k, {q ∈ ℕ* : ψ(q) ≥ k} = ℕ* ∩ ⋂_{t∈T} cl{t ≥ 2k}, which is closed. This holds because ψ(q) ≥ k ⇔ ∀t: {t ≥ 2k} ∈ q.

Let a = ⌊φ/2⌋ and g = 2a. Then g ∈ E^+ (bounded, all values even). ĝ = 2a on ℕ, and ĝ(q) = L(q) := lim_q a. By (i), ĝ ≤ f. Choose z with v(z) = g and set J = zD (invertible).

The ideal Iz^{-1} is integral, because for w ∈ I∖0 we have v_x(w/z) ≥ f(x) − ĝ(x) ≥ 0 for all x, and D = ∩ D_{P_x}. Its profile is r = f − ĝ ≥ 0, and I = J·(Iz^{-1}).

The function r has the following properties:
- r(n) = φ(n) − 2⌊φ(n)/2⌋ ∈ {0,1} on ℕ.
- r(q) = ψ(q) − L(q) on ℕ*, which is bounded by sup t₀/2.
- L is locally constant on ℕ*: {L = m} = ℕ* ∩ cl{a = m}, and only finitely many values m occur.

So by (ii) each set ℕ* ∩ {r ≥ k} = ⋃_m ({L = m} ∩ {ψ ≥ k+m}) is closed. Next, let O = {n : φ(n) odd}. If O ∈ q, then lim_q φ = 2L(q)+1, so (i) gives ψ(q) ≥ L(q) + ½. Since ψ(q) is an integer, r(q) ≥ 1. Hence cl(O) ∩ ℕ* ⊆ {r ≥ 1}, so {r ≥ 1} = O ∪ (ℕ* ∩ {r ≥ 1}) is closed. For k ≥ 2, {r ≥ k} ⊆ ℕ* is closed.

Let m = max r and C_k = {r ≥ k} for 1 ≤ k ≤ m. These sets are nonempty and closed, and r = Σ_{k=1}^m 1_{C_k}. By §3.2, Iz^{-1} = R_{C_1}⋯R_{C_m}, since both sides have profile r. So I = J·R_{C_1}⋯R_{C_m}.

If m = 0, then I = zD with g ≠ 0. Pick n with g(n) ≥ 2. Then I = z'D·P_n with v(z') = g − 1_{{n}} ∈ E^+, and P_n = R_{{n}}. In all cases n ≥ 1 and the radical factors are proper. **So D is ISP.**

### 3.4 D is not an SP-domain

Take z with v(z) = 2·1_ℕ. Its profile is 2 on ℕ and 1 on ℕ*. Suppose zD = Q_1⋯Q_m with Q_i radical. Then the profile equals Σ 1_{C_i} with each C_i = V(Q_i) closed, so {profile ≥ 2} = ⋃_{i<j}(C_i ∩ C_j) is closed. But that set is ℕ, which is not closed in βℕ. Contradiction.

Equivalently, by Theorem 11(c): √(zD) = R_{βℕ} has profile 1_{βℕ}, which is not of the form â (no a ∈ E has a ≡ 1), so it is not invertible.

Remark: an invertible radical ideal has profile â with a ∈ {0,1}^ℕ eventually even, so a has finite support and â vanishes on ℕ*. Hence every P_q (q ∈ ℕ*) is critical, and these are exactly the noninvertible maximal ideals. This agrees with Theorem 13: z lies in all 2^𝔠 noninvertible maximal ideals, so D has no weak factorization.

**GAPs:** none in the argument. The only external inputs are the cited textbook facts: the Krull–Jaffard–Ohm–Kaplansky realization theorem, I = ∩_M I D_M, D = ∩_M D_M, invertible ⇒ f.g. ⇒ principal in a Bezout domain, and basic βℕ topology.

## 4. Handoff

- **Goal:** decide Question 16: is every one-dimensional ISP-domain SP?
- **Assumptions:** ZFC (free ultrafilters / βℕ). The cited realization theorem for lattice-ordered groups.
- **Result:** negative answer. The Bezout domain with group of divisibility E (bounded, eventually even integer sequences) is one-dimensional, almost Dedekind and ISP, but not SP (§3).
- **Failed attempts:**
  1. One-point-compactification models (G = continuous functions on a locally compact Y plus one function jumping at ∞) are never ISP. Removing h on half of the blocks gives an ideal h·1_{X∖U} that cannot be factored.
  2. The βℕ model with h = 2 on βℕ∖{p} also fails: splitting ℕ against ℕ*∖{p}.
  3. A general obstruction for critical x: if some union U of supports avoiding x has x ∈ cl(U) and x ∈ cl(V_2(h)∖U), then ISP fails. Any counterexample therefore needs ultrafilter-like behaviour at the critical points. That led to E.
- **Evidence:** this file. Pure proof; no code, no replay command.
- **Next test:**
  - (a) Get a second check-style check of §3.3. It is the only nontrivial step.
  - (b) Find a concrete realization, e.g. D = {z ∈ k(E) : Gauss valuations ≥ 0}, to avoid the cited realization theorem.
  - (c) Decide whether a counterexample exists with only countably many maximal ideals, or one that is a union of Dedekind domains.


## Additions after a second check

* **F1 (spectrum, §3.1).** Maximality: if P_x ⊆ P_y then V_y ⊆ V_x for the valuation rings; a DVR has no
  proper overrings except K, so V_x = V_y and x = y. Dimension: every nonzero prime P lies in some
  P_x, and P·D_{P_x} is a nonzero prime of the DVR D_{P_x}, hence equals P_x·D_{P_x}; so P = P_x and
  dim D = 1.
* **F2 (profiles, §3.2).** The ideal R_C attached to a closed set C has profile 1 on C because R_C is
  radical (its profile is {0,1}-valued); the element with value 2·1_A does not by itself show this.
* **F3 (SP failure, §3.4).** V(Q) is closed in βℕ because it is the intersection of the sets
  Z(v(w)), w ∈ Q, each closed by Lemma 0.
