# B-BC-4: proof of Conjecture 3.4 of Bordianu–Cimpoeaş (arXiv:2607.11691)

Status: **PROVED** (2026-12-23). Not peer reviewed. The proof combines explicit analytic
estimates (Sections 3–4), a finite interval-arithmetic certificate (`rigorous.py`) and an exact
integer check for small n (`smalln.py`). Replay: `PY=<python with mpmath> sh verify.sh` (about 8 s).

Notation. I_{n,n} = x_1⋯x_{n−1}(x_n,…,x_{2n−1}) ⊂ S = K[x_1,…,x_{2n−1}], N = 2n−1.
For an integer 0 ≤ q ≤ N, call q *feasible* when β^q_k(S/I_{n,n}) ≥ 0 for every 0 ≤ k ≤ q.
By formula (1.2) of the paper, hdepth(S/I_{n,n}) = max{q : q feasible}.

## Main results

Define the entropy functions h(m,y) = m log m − y log y − (m−y) log(m−y) and
g(a,v) = (a+v) log(a+v) − a log a − v log v, and, for 1 < α < 2,

    φ_α(y) = h(α−1, y) − g(2−α, 1+y),      0 < y < α−1.

**Definition of α.** α is the unique α ∈ (1,2) with max_y φ_α(y) = 0. Equivalently (α, y*) is the
unique solution with 0 < y* < α−1 of the explicit system

    2y² + (5−2α) y − (α−1) = 0                         (saddle equation φ'_α(y) = 0)
    (α−1)log(α−1) − y log y − (α−1−y)log(α−1−y)
        = (3−α+y)log(3−α+y) − (2−α)log(2−α) − (1+y)log(1+y)      (φ_α(y) = 0).

So y* = (2α−5 + √((5−2α)² + 8(α−1)))/4 and α is the root of a single explicit equation.
Here φ_α(y) is the exponential rate (per n) of D/A at q = αn, j = yn, where D, A are the binomials below.

    α  = 1.817007037584595592822279773856016241229…
    y* = 0.383157481363082543166976615524578190510…

(certified enclosure of width < 10⁻⁵⁴ in `rigorous.py`).

**Theorem A (Conjecture 3.4).** For every n ≥ 2, hdepth(S/I_{n,n}) ∈ {⌊αn⌋ − 2, ⌊αn⌋ − 1}.
Moreover α is the only real constant with this property for all large n.

**Theorem B (sharp asymptotics).** Let q*(n) be the real crossing defined in Section 5 (the quantity
computed by `crossing.py`). Then hdepth(S/I_{n,n}) = ⌊q*(n)⌋ for every n ≥ 3 (at n = 2, q*(2) = 2 but hdepth = 1; see check.md), and

    |q*(n) − αn − c| ≤ 0.2   for every n ≥ 25,

where c = −E₀/κ with

    κ  = log[ (α−1)(3−α+y*) / ((α−1−y*)(2−α)) ]                       = 2.779878124808151485545080240870…
    E₀ = (3/2)log(α−1) − (3/2)log(α−1−y*) + (5/2)log(3−α+y*) − ½log(1+y*) − (3/2)log(2−α) − ½log y*
                                                                      = 4.935907989106038922780853992550…
    c  = −1.775584312512507049360604060347971285…

Since c − 0.2 > −2 and c + 0.2 < −1, Theorem B gives Theorem A again for n ≥ 25, with the
explanation of the two values: hdepth = ⌊αn⌋ − 1 exactly when the fractional part of αn is above
about −c − 1 = 0.7756 (observed: 450 of the 1999 values n ≤ 2000, i.e. 22.5 %).

Quantifiers. α, y*, κ, E₀, c are absolute constants. Theorem A: ∀ n ≥ 2. Theorem B: the identity
hdepth = ⌊q*(n)⌋ for ∀ n ≥ 3; the window for ∀ n ≥ 25. Numerically q*(n) − αn − c = O(1/n), with
n(q*(n) − αn − c) ∈ [−0.0002, 0.75] in the table of notes.md (an oscillating term that comes from the parity
of the maximising j); this finer statement is not proved here.

## 1. The 3-term formula

Let s = N − q = 2n−1−q, and for k ≥ n−1 put j = k − n + 1 (so k = n−1+j). Then

    β^q_k(S/I_{n,n}) = A − B + (−1)^j D,   A = C(s+k−1, k), B = C(s+k−n, j), D = C(q−n+1, j),     (n−1 ≤ k ≤ q)
    β^q_k(S/I_{n,n}) = A = C(s+k−1, k),                                                             (0 ≤ k ≤ n−2)

with generalized binomials C(a,b) = a(a−1)⋯(a−b+1)/b! (they only matter for q = N, k = n−1).

Derivation. By Lemma 2.2, α_i(I_{n,n}) = C(n, i−n+1) for i ≥ n and 0 below, and α_i(S/I) = C(N,i) − α_i(I).
Lemma 2.3 (Σ_i (−1)^{k−i} C(q−i,k−i) C(M,i) = C(M−q+k−1,k)) applied with M = N gives the term A.
For the ideal, the substitution ℓ = i − n + 1 and Lemma 2.3 with M = n give
Σ_{ℓ≥1}(−1)^{j−ℓ} C(q−n+1−ℓ, j−ℓ) C(n,ℓ) = C(2n−q+j−2, j) − (−1)^j C(q−n+1, j), and 2n−q+j−2 = n−q+k−1 = s+k−n.
Subtracting gives the formula (this is Proposition 2.4(3,4) of the paper with r = n).

Check: `formula_check.py` computes β^q_k directly from (1.1) with α_i from Lemma 2.2, for every
2 ≤ n ≤ 40 and every 0 ≤ k ≤ q ≤ N, and compares with the formula: 0 mismatches. It also computes
hdepth from (1.2) directly, and confirms the reduced criterion of Lemma 2.2 below and the downward
closure of Lemma 2.3 below for each n ≤ 40.

In terms of j: A = C(s+n+j−2, n−1+j), B = C(s+j−1, j), D = C(m, j) with m = q−n+1.

## 2. Reduction, monotonicity in q, and the B-term

**Lemma 2.1.** For integers s ≥ 2 and 0 ≤ j: A − B = Σ_{i=j+1}^{n−1+j} C(s−2+i, i) > 0.
*Proof.* Hockey stick: Σ_{i=0}^{K} C(s−2+i, i) = C(s−1+K, K) for K = n−1+j and for K = j. ∎

**Lemma 2.2 (criterion).** (a) q ≤ n−1 is feasible. (b) q ∈ {2n−2, 2n−1} is infeasible.
(c) For n ≤ q ≤ 2n−3: q is feasible iff D ≤ A − B for every odd j with 1 ≤ j ≤ m = q−n+1.
*Proof.* For k ≤ n−2, β = A ≥ 0; for k = n−1 (j = 0) β = A − 1 + 1 = A. (a) then follows since all
k ≤ q ≤ n−1. For even j, β = A − B + D ≥ 0 by Lemma 2.1; for odd j, β = A − B − D. (b) q = 2n−2
(s = 1), j = 1: A = B = 1, β = −D = −(n−1) < 0; q = 2n−1 (s = 0), j = 1: A = B = 0, β = −n < 0. ∎

**Lemma 2.3 (downward closure).** If q is feasible and q' ≤ q then q' is feasible. Hence the feasible
set is {0,…,hdepth}, and q is infeasible for every q ≥ q₀ as soon as q₀ is infeasible.
*Proof.* Fix odd j. Going from q to q−1, m drops by 1 and s rises by 1. D = C(m,j) does not increase;
A − B increases, each summand C(s−2+i,i) of Lemma 2.1 increasing in s; the range of j shrinks. So
D ≤ A − B at q implies it at q−1 (cases q−1 ≤ n−1 and q ≥ 2n−2 by Lemma 2.2). ∎

**Lemma 2.4 (B is negligible).** (a) Integer s ≥ 2, 0 ≤ j ≤ m: B/A ≤ 2^{−(s−1)}.
(b) Real s > 1, real 0 ≤ j ≤ m (Gamma-function binomials): B/A ≤ ((2n−1)/n)^{−(s−1)}.
*Proof.* (a) B/A = C(s+j−1, s−1)/C(s+n+j−2, s−1) = ∏_{i=1}^{s−1} (j+i)/(n+j−1+i), and each factor is
at most τ/(τ+n−1) with τ = j+s−1 ≤ m+s−1 = n−1, so at most 1/2.
(b) log(A/B) = ∫_j^{j+n−1} [ψ(s+v) − ψ(v+1)] dv ≥ (s−1)∫_j^{j+n−1} ψ'(s+v) dv
≥ (s−1)∫_j^{j+n−1} dv/(s+v) = (s−1)log((s+j+n−1)/(s+j)), and s+j ≤ s+m = n. ∎

## 3. The saddle point and the constants

Extend D, A to real q, j by Gamma functions and put E(n,q,j) = log D − log A, i.e.

    E = logΓ(m+1) − logΓ(j+1) − logΓ(m−j+1) − logΓ(s+K) + logΓ(K+1) + logΓ(s),   m = q−n+1, s = 2n−1−q, K = n−1+j.

**Lemma 3.1.** (a) ∂E/∂q = [ψ(m+1) − ψ(m−j+1)] + [ψ(s+K) − ψ(s)] ≥ 0 (0 ≤ j ≤ m, s > 0): E increases in q.
(b) ∂²E/∂j² = −ψ'(j+1) − ψ'(m−j+1) + ψ'(n+j) − ψ'(s+n+j−1) ≤ −μ on [0,m], with
μ = 1/(m+1) + 1/(2n−1): drop ψ'(j+1) − ψ'(n+j) ≥ 0 and use ψ'(w) > 1/w, m−j+1 ≤ m+1, s+n+j−1 ≤ 2n−1.
(c) φ_α''(y) = −1/y − 1/(m−y) + 1/(1+y) − 1/(a+1+y) < 0 (m = α−1, a = 2−α): φ_α is strictly concave,
so its maximum is at the unique root y* of φ'_α(y) = log((m−y)/y) − log((a+1+y)/(1+y)) = 0, which is
the quadratic of the definition. (d) F(α) := φ_α(y*(α)) has F'(α) = ∂φ/∂α = κ(α) > 0 (envelope), so α
is unique. Numerically φ''(y*) = −4.8304 and F'(α) = κ.

**Stirling at fixed scale.** Write a Gamma argument as z = nu + U (u > 0 fixed, U = O(1)). Binet's formula
gives logΓ(z+1) = (z+½)log z − z + ½log 2π + μ(z) with 0 < μ(z) < 1/(12z) for every real z > 0
(the real-argument form of Robbins' bound). Expanding log z = log n + log u + log(1+ε), ε = U/(nu):

    (z+½)log z − z = (nu+U+½)(log n + log u) − nu + τ(n,u,U),
    τ = nu[(1+ε)log(1+ε) − ε] + ½log(1+ε),    |τ| ≤ |U|(|U|+1) / (2(nu − |U|))   (|U| < nu),

using 0 ≤ (1+ε)log(1+ε) − ε ≤ ε²/(2(1−|ε|)) and |log(1+ε)| ≤ |ε|/(1−|ε|).
For log C(N,K) with N = np+P, K = nr+R this gives

    log C(N,K) = n[p log p − r log r − (p−r)log(p−r)] + (P+½)log p − (R+½)log r − (P−R+½)log(p−r) − ½log(2πn) + ρ,

with ρ = ±τ ±μ over the three arguments. (The log n parts cancel except −½ log n.)

**The six arguments** of E at q = αn + x, j = y*n (real x, y = y*):

| factor            | sign in E | u          | U      |
|-------------------|-----------|------------|--------|
| Γ(m+1), m         | +         | α−1        | x+1    |
| Γ(j+1), j         | −         | y          | 0      |
| Γ(m−j+1), m−j     | −         | α−1−y      | x+1    |
| Γ(s+K), s+K−1     | −         | 3−α+y      | −3−x   |
| Γ(K+1), K         | +         | 1+y        | −1     |
| Γ(s), s−1         | +         | 2−α        | −2−x   |

The order-n part is nφ_α(y*) = 0 (definition of α), the −½log(2πn) terms cancel between D and A,
and the order-1 part equals xκ + E₀ = (x − c)κ. Hence

**Lemma 3.2.** E(n, αn+x, y*n) = (x−c)κ + ρ, with
−Σ|τ_i| − Σ_{sign −} 1/(12(nu_i+U_i)) ≤ ρ ≤ Σ|τ_i| + Σ_{sign +} 1/(12(nu_i+U_i)).

So c is the O(1) shift that makes the prefactor terms vanish: the Stirling √-prefactors give
½log[(α−1)(1+y)(2−α)/(y(α−1−y)(3−α+y))], the −1, −2, −3 offsets of the binomial arguments give the
rest of E₀, and κ = ∂E/∂q at leading order. The B-term contributes nothing at O(1): by Lemma 2.4 it
changes log(A−B) by at most 2·2^{−(2−α)n+…}, exponentially small. No log n term appears because the
two −½log(2πn) cancel.

## 4. Explicit bounds

**Lemma 4.1 (derivative at the saddle).** With log w < ψ(w+1) < log w + 1/(2w) (w > 0) and
z₁ = m−j, z₂ = j, z₃ = n+j−1, z₄ = s+n+j−2,

    Λ − 1/(2z₂) − 1/(2z₄) < ∂E/∂j < Λ + 1/(2z₁) + 1/(2z₃),   Λ = log(z₁z₃/(z₂z₄)).

At q = αn+x, j = y*n the saddle identity (α−1−y)(1+y) = y(3−α+y) gives exactly
Λ = log(1+a₁/n) + log(1−a₂/n) − log(1−a₃/n), a₁ = (x+1)/(α−1−y), a₂ = 1/(1+y), a₃ = (3+x)/(3−α+y),
and log(1+e)/e lies between 1 and 1/(1+e). So |∂E/∂j(y*n)| ≤ P(n,x)/n with P explicit.

**Upper bound (all j).** By Lemma 3.1(b) and concavity, for every real j ∈ [0,m]:
E(j) ≤ E(y*n) + E'(y*n)(j−y*n) − μ(j−y*n)²/2 ≤ E(y*n) + E'(y*n)²/(2μ). Therefore

    max_{0≤j≤m} E(n, αn+x, j) ≤ G⁺(n,x) := (x−c)κ + ρ⁺ + P²/(2nW),   W = 1/((α−1)+(x+2)/n) + 1/(2−1/n).

This one estimate controls every j at once, including j far from the saddle (j = 1, j near m): no
separate crude bound is needed, because concavity in j is global (Lemma 3.1(b)).

**Lower bound (one odd j).** Take an odd integer j with |j − y*n| ≤ 1. Since
−E'' ≤ ψ'(j+1) + ψ'(m−j+1) + ψ'(s+n+j−1) < 1/j + 1/(m−j) + 1/(s+n+j−2) (ψ'(w+1) < 1/w),

    E(n, αn+x, j) ≥ G⁻(n,x) := (x−c)κ − ρ⁻ − P/n − ½[1/(y n−1) + 1/((α−1−y)n+x) + 1/((3−α+y)n−4−x)].

**Proposition 4.2 (certificate, `rigorous.py`).** With outward-rounded interval arithmetic (mpmath.iv,
70 digits), α, y*, κ, E₀, c enclosed in intervals of width < 10⁻⁵⁴:

    (F)  G⁺(n,−2) + 2·2^{−(2−α)n} < 0     and     (I)  G⁻(n,−1) > 0           for every n ≥ N₀ = 23;
    (W)  G⁺(n,c−0.2) + 2((2n−1)/n)^{−((2−α)n−2−c+0.2)} < 0 and G⁻(n,c+0.2) > 0   for every n ≥ N₀' = 25.

How "every n" is covered: each n with N₀ ≤ n < 4000 is checked at the point t = 1/n; the tail n ≥ 4000
is one interval evaluation with t ∈ [0, 1/4000] (all bounds are written as functions of t = 1/n that
are finite at t = 0; the B-terms decrease in n and are bounded by their value at 4000). The side
conditions y*n − 1 ≥ 1 and y*n + 1 ≤ (α−1)n + x + 1 and αn ≤ 2n−3 hold at N₀ and are monotone in n.
Values: at n = 23, G⁺(23,−2) + B-term ≤ −0.028 and G⁻(23,−1) ≥ 1.47; on the tail ≤ −0.621 and ≥ 2.15
(limits −(2+c)κ = −0.6239 and −(1+c)κ = 2.1560). At n = 22 the bound for (F) is +0.011, so it fails
because the constants are crude; (I) still holds there. For (W), n = 24 fails by 0.005.

Sanity check against the true values (mpmath loggamma, not part of the proof): at n = 23, the true
max_j E(n, αn−2, j) = −0.589 ≤ G⁺ = −0.136, and the true E(n, αn−1, 9) = 2.135 ≥ G⁻ = 1.475; at n = 1000:
−0.6230 ≤ −0.6136 and 2.1554 ≥ 2.1426.

## 5. Proofs of Theorems A and B

**Theorem A for n ≥ 23.** Let q_F = ⌊αn⌋ − 2 ≤ αn − 2 and q_I = ⌊αn⌋ ≥ αn − 1 (both ≤ 2n−3).

*q_F is feasible.* For odd j ≤ q_F − n + 1 ≤ (α−1)n − 1 = m(αn−2), Lemma 3.1(a) and (F) give
log(D/A)(q_F, j) ≤ E(n, αn−2, j) ≤ G⁺(n,−2) < −2·2^{−(2−α)n}. Since s_F − 1 = 2n−2−q_F ≥ (2−α)n,
Lemma 2.4(a) gives B/A ≤ 2^{−(2−α)n} ≤ ½, so log(1 − B/A) ≥ −2·2^{−(2−α)n} > log(D/A): D < A − B.
By Lemma 2.2(c), q_F is feasible, so hdepth ≥ ⌊αn⌋ − 2.

*q_I is infeasible.* Take the odd j with |j − y*n| ≤ 1; then 1 ≤ j ≤ (α−1)n ≤ q_I − n + 1, and by
Lemma 3.1(a) and (I), log(D/A)(q_I, j) ≥ E(n, αn−1, j) ≥ G⁻(n,−1) > 0, so D > A and
β^{q_I}_{n−1+j} = A − B − D < 0. By Lemma 2.3 every q ≥ ⌊αn⌋ is infeasible: hdepth ≤ ⌊αn⌋ − 1. ∎

**Theorem A for 2 ≤ n ≤ 2000 (covers n < 23).** `smalln.py` checks with exact integers (Python
big integers; D, A, B advanced by exact recurrences in j) that ⌊αn⌋−2 is feasible and ⌊αn⌋ is
infeasible, using Lemmas 2.2–2.3, for every 2 ≤ n ≤ 2000. ⌊αn⌋ is certified with the rational bracket
1.817007037584595592822279773856016241229733425929620023 < α < …025 (asserted in `rigorous.py`).
0 failures. For n ≤ 40, hdepth is also computed straight from definition (1.1)–(1.2) and agrees.
Hdepth for n = 2..40 (offset from ⌊αn⌋ in brackets):
2:1(−2) 3:3(−2) 4:5(−2) 5:7(−2) 6:9(−1) 7:10(−2) 8:12(−2) 9:14(−2) 10:16(−2) 11:18(−1) 12:20(−1)
13:21(−2) 14:23(−2) 15:25(−2) 16:27(−2) 17:29(−1) 18:30(−2) 19:32(−2) 20:34(−2) 21:36(−2) 22:38(−1)
23:40(−1) 24:41(−2) … 40:70(−2). The values at n = 250, 500, …, 2000 agree with run40k.log.

**Uniqueness of α.** By Theorem B, hdepth − αn is bounded. If α' also satisfied the conclusion for all
large n then (α' − α)n would be bounded, so α' = α.

**Theorem B.** Define, for real q with s = 2n−1−q > 1,

    G_B(n,q) = max over odd j with 1 ≤ j ≤ q−n+1 of [log D − log(A−B)]   (Gamma-function binomials),

(−∞ if there is no such j, +∞ if s ≤ 1), and q*(n) = sup{q : G_B(n,q) ≤ 0}. This is the crossing
computed by `crossing.py`. G_B is nondecreasing in q: D increases (Lemma 3.1(a)); A > B for s > 1
(log A − log B = ∫_j^K[ψ(s+v) − ψ(v+1)]dv > 0) and d(A−B)/ds = A(ψ(s+K) − ψ(s)) − B(ψ(s+j) − ψ(s)) > 0,
so A − B decreases in q; and the range of j grows. At integer q, G_B ≤ 0 is exactly feasibility
(Lemma 2.2). G_B is continuous except at integers q where a new j = m enters, and the entering term
equals −log(A−B) ≤ 0 (A − B ≥ 1 by Lemma 2.1), so G_B(n,q*) ≤ 0 when q* is an integer. Hence
hdepth = max{q ∈ ℤ : G_B(n,q) ≤ 0} = ⌊q*(n)⌋ for every n ≥ 3. (For n ≥ 3 and q ∈ (2n−3, 2n−2) the
index j = 1 is in range and A − B = Σ_{i=j+1}^{n−1+j} Γ(s−1+i)/(Γ(i+1)Γ(s−1)) → 0⁺ as s → 1⁺, so
G_B → +∞ and q* < 2n−2; at n = 2 there is no odd j on (1,2) and q*(2) = 2 while hdepth = 1.)

Window: at q = αn + c − 0.2, every odd j satisfies log D − log(A−B) = E − log(1 − B/A) ≤ G⁺ + 2B/A < 0 by
(W) and Lemma 2.4(b); here u = B/A ≤ ½ (asserted in `rigorous.py`; u ≈ 0.05 at n = 25), which
is what log(1−u) ≥ −2u needs. The shift 0.2 is used exactly: `rigorous.py` evaluates the bounds on an
interval enclosing 1/5, so the result holds for every x in it, so q* ≥ αn + c − 0.2. At q = αn + c + 0.2 the odd j next to y*n gives
log D − log(A−B) > E ≥ G⁻ > 0, so q* ≤ αn + c + 0.2. Hence |q*(n) − αn − c| ≤ 0.2 for n ≥ 25. ∎

Agreement with notes.md (alpha.py): q*(n) − αn − c = 3.0e−5, 3.7e−4, 1.2e−4, −2.1e−8, 3.9e−5, 2.8e−6,
6.4e−6 at n = 1000, 2000, …, 64000; n times these lies in [−0.0002, 0.75]. The notes' estimates
α ≈ 1.817007 and c ≈ −1.776 are confirmed.

## 6. Remark 3.5 (heuristic)

For I_{a,r} (a linear variables, r−1 in the monomial, N = a+r−1) the same computation gives, with
s = N−q, j = k−r+1: β = A − B + (−1)^j D, A = C(s+r+j−2, r−1+j), B = C(s+j−1, j), D = C(q−r+1, j)
(Proposition 2.4(4)). Lemmas 2.1–2.4 hold verbatim (with n replaced by r in A and by a in the B/A bound:
B/A ≤ ((a−1)/(a+r−2))^{s−1}, exponentially small when r and s are of order n).
For a = ⌊tn⌋ + n₀, r = ⌊(1−t)n⌋ + r₀, q = θn, the leading order is

    Φ(θ,t) = max_y [ h(u,y) − g(1−θ, b+y) ],   u = θ+t−1, b = 1−t,
    saddle: 2y² + ((1−θ) + 2b − u) y − ub = 0,

and the prediction is lim hdepth(S/I_{a,r})/n = θ(t), the root of Φ(θ,t) = 0 (Φ increases in θ).
`remark35.py` gives θ(0.25) = 0.96464, θ(0.5) = 0.908503518792… = α/2 (consistency with Theorem B),
θ(0.75) = 0.82103, θ(0.9) = 0.72938, θ(0.99) = 0.5937, θ(0.9999) = 0.5134, θ(0.001) = 0.99994:
decreasing, from 1 at t = 0 to ½ at t = 1, consistent with Corollaries 2.11 and 2.14. Exact hdepth
(n₀ = r₀ = 2, n up to 3200) satisfies hdepth − θ(t)n ∈ [0, 2.1] at t = 0.25, 0.5, 0.75, 0.9.
θ(t) is real-analytic on (0,1): it is defined by analytic equations with nonzero Jacobian
(∂Φ/∂θ > 0, φ'' < 0). For fixed t ∈ (0,1) the argument of Sections 3–5 should carry over and give
hdepth = θ(t)n + O(1). This has not been written out. The endpoints t → 0, 1 are degenerate,
since r or a is no longer of order n there.

## 7. Files and trust base

- `formula_check.py` — exact check of the formula, criterion and downward closure, n ≤ 40.
- `alpha.py` — α, y*, κ, E₀, c at 60 digits; comparison with the notes.md table.
- `rigorous.py` — interval certificate for Proposition 4.2; writes `N0.txt` (23 25).
- `smalln.py` — exact check for 2 ≤ n ≤ 2000; writes `smalln_hdepth.txt`.
- `remark35.py` — Remark 3.5 heuristic and exact samples.
- `verify.sh` — runs everything (`PY=… sh verify.sh`; mpmath needed for 2, 3, 6).

The proof relies on these standard facts. (i) Binet: 0 < μ(z) < 1/(12z) for real z > 0.
(ii) 1/(2w) < log w − ψ(w) < 1/w, which gives log w < ψ(w+1) < log w + 1/(2w).
(iii) 1/w + 1/(2w²) < ψ'(w) < 1/w + 1/w², which gives ψ'(w) > 1/w and ψ'(w+1) < 1/w.
(iv) The correctness of mpmath's interval arithmetic and of Python's big integers.
There is no remaining proof gap for Theorems A and B.
The O(1/n) refinement (end of Main results) and the general-t statement of Section 6 are heuristic.
