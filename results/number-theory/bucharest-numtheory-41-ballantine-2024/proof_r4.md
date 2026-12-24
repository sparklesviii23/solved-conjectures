# NUMTHEORY-41, round 4 — Conjecture 5 of Ballantine–Beck–Merca (arXiv 2408.13346)

Status: **partial result, gap reduced again**. Not peer reviewed. Every unproved step is marked **GAP**.
Notation, Lemmas 1–8, P1–P4 and Theorems B, C, C′, T are those of proof.md (round 2) and proof_r3.md
(round 3) and are not repeated. e_jp(n) = Σ_{λ⊢n} e_j(λ), a_j(n) = e_jp(n)/p(n), d = n − j, δ = d/n, and

  (ii) at (j, n):  Q := e_jp(n−1) e_jp(n+1)/e_jp(n)² ≤ (1 − 1/n²) p(n−1)p(n+1)/p(n)².

(ii) implies (i) (proof.md, Lemma 1). Quantifiers: j ≥ 1, n ≥ 2.

## 1. What this round proves

**Theorem T′ (extended band).** (ii) holds for every n ≥ 5000 and every j with n/5 ≤ j ≤ n/2
(that is 1/2 ≤ δ ≤ 4/5). Moreover (ii) holds for every n ≥ 50000 and every j with 0.15 n ≤ j ≤ n/5 (4/5 ≤ δ ≤ 0.85), and for every
n ≥ 200000 and every j with 0.12 n ≤ j ≤ 0.15 n (0.85 ≤ δ ≤ 0.88).

With Theorems B and T: **(ii) holds for all n ≥ 5000 and all j ≥ n/5, for all n ≥ 50000 and all j ≥ 0.15 n, and for all n ≥ 200000
and all j ≥ 0.12 n.**

**Theorem K (seven more columns).** (ii) holds for 14 ≤ j ≤ 20 and 5000 ≤ n ≤ 212073 (interval arithmetic with
directed rounding, r4_cols.c). With round 3's Theorem C′ (n₀(j) ≤ 212073 for j ≤ 20) and the exact check for
n ≤ 4999: **(ii) holds for every j ≤ 20 and every n.**

**Combined status of (ii) (hence of (i)).** Proved for
 1. n ≤ 4999, all j (round 2, exact);
 2. j ≤ 20, all n (rounds 2, 3 and Theorem K);
 3. j ≥ 21 and n ≥ n₀(j) (Theorem C′: n₀(j) from the round-3 table for j ≤ 40, n₀(j) = max(5001, ⌈1.6 j⁴⌉) for j > 40);
 4. n ≥ 5000 and j ≥ n/5 (Theorems B, T, T′), n ≥ 50000 with j ≥ 0.15 n, n ≥ 200000 with j ≥ 0.12 n;
 5. j = 1 (equality) and j ≥ n (right side 0).

**GAP (not proved).** n ≥ 5000, 21 ≤ j < c(n)·n, n < n₀(j), where c(n) = 1/5 for n < 50000, 0.15 for
50000 ≤ n < 200000 and 0.12 for n ≥ 200000; roughly (n/1.6)^{1/4} < j < 0.12 n–0.2 n.
Round 3's gap was 14 ≤ j ≤ n/2 (n < n₀(j)). No counterexample is known (exact search: none for n ≤ 4999; Theorem K's
interval search: none for j ≤ 20, n ≤ 212073).

Section 4 explains why the rest is hard and records the failed attempts of this round, with numbers.

## 2. Theorem T′

Fix n ≥ 5000 and j with d = n − j, 1/2 ≤ δ = d/n ≤ 4/5 (so d ≥ 2500 and j ≥ 1000). Theorem T's proof used
d ≤ (n−1)/2 in two places: the length condition of Lemma T1 and the inequality X ≥ 1 of Lemma T2. Both are
removed below, and the crude Boltzmann comparison of round 3 is replaced by an exact table of e_ip(s) for
s ≤ 3000.

### 2.1 Representation

**Lemma T1′.** For all m ≥ j ≥ 0,

  e_jp(m) = Σ_{s=0}^{m−j} Σ_{μ⊢s, ℓ(μ) ≤ m−s} Σ_{i=0}^{min(s,j)} e_i(μ) C(m − s − i, j − i).

*Proof.* As Lemma T1 (proof_r3.md): a partition λ ⊢ m with ℓ ≥ j parts is λ_t = 1 + μ_t (t ≤ ℓ), μ ⊢ s = m − ℓ,
ℓ(μ) ≤ ℓ = m − s, and e_j(1 + μ) = Σ_i e_i(μ) C(ℓ − i, j − i); partitions with fewer than j parts have e_j = 0.
Without the assumption s ≤ m/2 the condition ℓ(μ) ≤ m − s is kept. ∎ (Checked against the direct table for all
j ≤ m ≤ 80, r4_topT_check.log.)

Put I = {(s, i): 0 ≤ s ≤ d, 0 ≤ i ≤ min(s, j)}, B_m(s,i) = C(m − s − i, j − i) if s ≤ m − j and 0 otherwise,
and w(s,i) = Σ_{μ⊢s, ℓ(μ) ≤ n−1−s} e_i(μ) ≤ e_ip(s) (equality if s ≤ (n−1)/2). Let f(m) = e_jp(m),
f_w = Σ_I w B_n ≤ f(n), and π(s,i) = w(s,i)B_n(s,i)/f_w on I. By Lemma T1′:

 * f(n−1) = Σ_I w B_{n−1} (at m = n−1 the length condition is exactly the one in w, and s ≤ d − 1);
 * f(n+1) = Σ_I w B_{n+1} + Extra + New, where Extra collects μ ⊢ s ≤ d with n−1−s < ℓ(μ) ≤ n+1−s, and
   New = Σ_{μ⊢d+1, ℓ(μ)≤j} Π_t(1 + μ_t) (the terms s = d + 1, for which B_{n+1} = 1).

A partition μ ⊢ s with ℓ(μ) ≥ n − s exists only if s ≥ n/2, and B_{n+1}/B_n = (n+1−s−i)/(d+1−s) ≤ n + 1, so

  Extra ≤ (n+1) Σ_{n/2 ≤ s ≤ d} Σ_{μ⊢s, ℓ(μ) ≤ n+1−s} Σ_i e_i(μ) B_n(s,i).                         (2.1)

With g± = B_{n±1}/B_n on I, h = g⁺ = (n+1−s−i)/(d+1−s), g⁻ = (d−s)/(n−s−i) ≤ 1 and ν = New/f_w,
ν_x = Extra/f_w:

  Q ≤ E_π[g⁻] (E_π[g⁺] + ν + ν_x) ≤ E_π[g⁻] E_π[g⁺] + ν + ν_x.                                      (2.2)

### 2.2 Mixture inequality

Let G = (n+1)/(d+1), X = h/G = 1 + u, u = (s j − i(d+1))/((n+1)(d+1−s)), and c = 1 − g⁺g⁻ =
(j − i)/((d+1−s)(n−s−i)) (round 3).

**Lemma T3′.** For every real b, E[g⁺]E[g⁻] ≤ 1 + E[1/X] E[(X − b)²/X] − E[X](j − E[i])/(n(d+1)).

*Proof.* E[g⁺]E[g⁻] = E[h]E[1/h] − E[h]E[c/h] (as in Lemma T2). E[h]E[1/h] = E[X]E[1/X], and
E[X] − 2b + b²E[1/X] = E[(X − b)²/X] ≥ 0 for all b, with minimum E[X] − 1/E[1/X] at b = 1/E[1/X]; hence
E[X]E[1/X] − 1 = E[1/X](E[X] − 1/E[1/X]) ≤ E[1/X]E[(X−b)²/X]. Finally c/h = (j−i)/((n−s−i)(n+1−s−i)) ≥
(j−i)/(n(n+1)) and E[h] = G E[X]. ∎

No sign of u is needed (for δ > 1/2, u < 0 is possible). With Lemma T4 of round 3 ((1 − 1/n²)p(n−1)p(n+1)/p(n)²
≥ 1 − ρ_n, n(d+1)ρ_n ≤ A4(n) := 1 + δ + 1/5000 + (C/4)(1 + 10⁻³³)·1.0004·(δ√n + 1/√n) + 10⁻²⁰, valid for every δ):

**Proposition T5′.** (ii) holds at (j, n) if for some real b

  (T′)  n(d+1) [ E[1/X] E[(X−b)²/X] + ν + ν_x ] + A4(n) ≤ E[X] (j − E[i]).

We take b = 1 + c₀/(n+1) with a constant c₀ (chosen numerically; any value is valid). Then
X − b = u − u₀, u₀ = c₀/(n+1), and

  n(d+1)(u − u₀)² = κ(s) (a′s − i − c₀)²,  κ(s) = n(d+1)³/((n+1)²(d+1−s)²),  a′ = (j + c₀)/(d+1).        (2.3)

(Expand (n+1)(d+1−s)(u − u₀) = s(j + c₀) − i(d+1) − c₀(d+1).) The point is the centring by c₀ ≈ E[a′s − i]:
under the Boltzmann law at (δ, 1−δ), Var(a s − i) ≈ 27 at δ = 1/2 and ≈ 66 at δ = 4/5 (a = (1−δ)/δ), while the
uncentred second moment (a E s)² is ≈ 81 and ≈ 1200. Round 3 bounded E[(X−1)²] (uncentred) and failed for
δ > 0.62 at n = 5000.

### 2.3 Bounds on the π-moments

Write R(s,i) = B_n(s,i)/C(n,d) = (d)_s (j)_i/(n)_{s+i} (falling factorials; r4_topT_check.py checks the identity).
All bounds are proved for every real (n, δ) in a box [n_lo, n_hi] × [δ_a, δ_b] (n_hi = ∞ allowed), d = δn, j = (1−δ)n.

**(a) Bulk s ≤ S** (S = min(3000, ⌊δ_a n_lo/2⌋), so s ≤ d/2 ≤ (n−1)/2 and w = e_ip(s)). R = Π_{t<s} f₁(t) Π_{t<i} f₂(s,t),
f₁ = (δn − t)/(n − t) (increasing in δ and in n), f₂ = ((1−δ)n − t)/(n − s − t) (decreasing in δ; monotone in n,
the sign of the n-derivative being that of δt − (1−δ)s). Hence R⁻(s,i) ≤ R(s,i) ≤ R⁺(s,i) with R^± the products of
the factor extremes at the corners of the box (n = ∞: f₁ = δ, f₂ = 1 − δ). The weights e_ip(s) are exact integers
(r4_etable.c, GMP), used through their logarithms. On the box,
X ≥ X_lo(s,i) := 1 + min(0, N_lo)/(δ_a n_lo + 1 − s), where N_lo ≤ (s j − i(d+1))/(n+1) is the corner bound
(the numerator is A(δ)n/(n+1) − i/(n+1), A(δ) = s(1−δ) − iδ decreasing in δ); a′ lies between its corner values
(monotone in δ and in n); κ(s) ≤ (δ_b + 1/(n_lo+1))(1 − s/(δ_a n_lo + 1))⁻². With Z_w = f_w/C(n,d) ≥ Z_low :=
Σ_{s≤S} e_ip(s)R⁻ the bulk parts of E[1/X], n(d+1)E[(X−b)²/X], E[i] are bounded by the sums of
e_ip(s)R⁺·(1/X_lo, κ⁺ max_{a′}(a′s − i − c₀)²/X_lo, i) divided by Z_low, and E[X] ≥ Σ e_ip(s)R⁻X_lo / Z_up,
Z_up = Σ e_ip R⁺ + (tail bounds). Floating-point: relative safety 10⁻⁹ on every sum (the terms are positive;
the table logarithms are accurate to 10⁻¹⁵), plus 10⁻²⁷⁰ for underflow.

**(b) Mid tail S < s ≤ θ₂n** with θ₂ = 0.999·min(δ_a/2, δ_a/(2μ+1), (1 − δ_b(1−δ_a)/(1−δ_b))/2),
μ = max(1 − δ_a, 2δ_b − 1 + 1/5000). There |u| ≤ (s/n)μ/(δ_a − θ₂) ≤ 1/2, so X ≥ 1/2 and
n(d+1)(X−b)²/X ≤ 4(δ_b + 1/n)(μ_X² s² + c₀²), μ_X = μ/(δ_a − θ₂). In s-chunks [s₁, s₂]:
(d)_s/(n)_s ≤ δ_b^s exp(−(1−δ_b)s₁(s₁−1)/(2δ_b n_hi)) (round 3, T3(b)), (j)_i/(n−s)_i ≤ y_c^i with
y_c = (1−δ_a)/(1 − min(s₂/n_lo, θ₂)), and Σ_i e_ip(s)y^i ≤ F(x,y)x^{−s} for every x with all factors
(1+ky)x^k < 1 (F = Π_k 1/(1 − (1+ky)x^k)); the s-sums Σ s^p (δ_b/x)^s are geometric closed forms.

**(c) Far tail s > max(S, θ₂n).** Let T(s) = Σ_{μ⊢s, ℓ(μ)≤n+1−s} Σ_i e_i(μ) B_n(s,i)/C(n,d) (this covers both w and
(2.1)). In σ-chunks [σ₁, σ₂] ⊂ [θ₂, δ_b] (ratio 1.03, width ≤ 0.003):
 * (d)_s/(n)_s = Π_{t<s}(δ − t/n)/(1 − t/n) ≤ exp(g_b(0) − g_b(σ₁) + nG_b(σ₁)) for s ≥ σ₁n, where
   g_b(v) = log((δ_b − v)/(1−v)) is negative and decreasing, G_b(σ) = ∫_0^σ g_b (sum ≤ g(0) + n∫ g, and
   G_b(σ₁ − 1/n) ≤ G_b(σ₁) − g_b(σ₁)/n);
 * if σ₂ < δ_a: (j)_i/(n−s)_i = Π_{t<i}(1−δ−t/n)/(1−σ−t/n) ≤ exp(h(0) − h(ι₀) + n(H(ι₀) − ι₀h(ι₀)))·y₀^i for every
   ι₀ ∈ [0, 1−δ_a), with h(v) = log((1−δ_a−v)/(1−σ₂−v)) decreasing, H = ∫_0 h concave (tangent line at ι₀), y₀ = e^{h(ι₀)};
   if σ₂ ≥ δ_a: (j)_i/(n−s)_i ≤ 1, y₀ = 1;
 * Σ_{μ⊢s, ℓ(μ)≤L} Σ_i e_i(μ)y^i ≤ z^{−L}x^{−s}Π_k 1/(1 − z(1+ky)x^k) for 0 < z ≤ 1 (z marks the number of parts;
   used for σ₁ ≥ 0.45, where the length condition matters), L = n + 1 − s ≤ (1 − σ₁)n + 1.
So the chunk contributes at most n·exp(cst + nψ) with explicit cst and ψ < 0 (all closed forms; ∫_0^σ log(c − v)dv
= c log c − (c−σ) log(c−σ) − σ). The parameters (ι₀, x, z) are chosen on grids. On chunks with σ₂ < δ_a/2,
|u| ≤ u_X := σ₂μ/(δ_a − σ₂) and n(d+1)(X−b)²/X ≤ (δ_b + 1/n)(n u_X + |c₀|)²/(1 − u_X); elsewhere X ≥ 1/(n+1),
|X − b| ≤ n + 2 and the factor is ≤ (n+3)⁵. These n-powers times n e^{nψ} decrease in n once n|ψ| ≥ 6 (checked).

**(d) ν.** New ≤ z^{−j}x^{−(d+1)}Π_k 1/(1 − z(1+k)x^k) (z ≤ 1 marks ℓ(μ) ≤ j), f_w ≥ C(n,d)Z_low,
C(n,d) ≥ e^{nH(δ)}/(n+1): n(d+1)ν ≤ (n+1)³x⁻¹Π_k(·)exp(n max_{δ∈{δ_a,δ_b}}[−(1−δ)log z − δ log x − H(δ)])/Z_low
(the bracket is convex in δ). Round 3's bound (z = 1, x < 1/2) fails for δ > 0.77; z-marking repairs it.
n(d+1)ν_x ≤ (n+1)³ Σ_far / Z_low by (2.1).

**(e) Monotonicity in n.** The bulk, mid-tail and ν bounds hold uniformly on the box; the far-tail terms decrease
in n (above); E[X](1 − δ_b) ≥ dA4/dn at n_lo (checked), so RHS − A4 increases in n. Hence (T′) at n = n_lo with
these bounds implies (T′) on the whole box.

### 2.4 The certificate

r4_topT.py covers δ ∈ [0.5, 0.8] × n ∈ [5000, ∞) by the n-bands [5000, 6250], [6250, 9375], [9375, 14063],
[14063, 21095], [21095, 31643], [31643, 47465], [47465, 71198], [71198, 100000], [100000, ∞) and δ-intervals
of width 0.01–0.02, bisected down to width ≥ 3·10⁻⁴ or 5·10⁻⁴ when (T′) fails; (T′) is required with relative margin 10⁻⁶.
Results (logs r4_topT_A1.log, r4_topT_A2.log, r4_topT_A3.log; times 3.3, 9.0, 3.1 min): every box passes;
263 boxes for δ ∈ [0.5, 0.8], n ≥ 5000; the largest ratio (left side of (T′))/(right side) is 0.987, in the
band [5000, 6250] near δ = 0.8; it is 0.934 in [6250, 9375], ≤ 0.92 for n ≥ 9375 and 0.56 for n ≥ 10⁵. Typical
box at δ ≈ 0.75, n ∈ [5000, 6250]: Z_low = 2.4·10⁴, E[1/X] ≤ 1.51, n(d+1)E[(X−b)²/X] ≤ 69, E[X] ≥ 0.66,
E[i] ≤ 15, A4 = 36, ν and ν_x negligible, left side 141 against right side 816.
Second part (log r4_topT_B.log, 3.3 min): δ ∈ [0.8, 0.85] and n ≥ 50000 (bands [50000, 75000], [75000, 120000],
[120000, ∞)), 52 boxes, largest ratio 0.857. At n = 5000 the scheme stops near δ = 0.8 (ratio 0.90 on
[0.8, 0.8025]), and δ = 0.85 fails on [20000, 30000] (the far tail is too heavy there).
Third part (logs r4_topT_C.log, r4_topT_D.log, r4_topT_E.log; 0.7, 1.7, 5 min): δ ∈ [0.85, 0.88] on [200000, 300000]
(E, second band), [300000, 600000], [600000, 10⁶] (D) and [10⁶, ∞) (C): all boxes pass, largest ratio 0.964, 0.872,
0.683. On [100000, 200000] (E, first band) the boxes pass for δ ≤ 0.8768 and fail above (not used).

**Proof of Theorem T′.** For (j, n) with n ≥ 5000 and 1/2 ≤ (n−j)/n ≤ 4/5, or n ≥ 50000 and 4/5 ≤ (n−j)/n ≤ 0.85,
or n ≥ 200000 and 0.85 ≤ (n−j)/n ≤ 0.88,
(n, (n−j)/n) lies in a certified box;
by 2.3 the left side of (T′) is at most the certified bound and the right side at least its bound, so (T′) holds
and Proposition T5′ gives (ii). ∎

Sanity checks (exact rationals, r4_topT_check.log): Lemma T1′ for j ≤ m ≤ 80; for eight pairs with
δ ∈ [0.6, 0.77] and n ≤ 158: f(n−1) = Σ w B_{n−1}, f(n+1) = Σ w B_{n+1} + Extra + New, (2.2), Lemma T3′ for three
values of b, (2.1), the z-marked bound for New, and R = (d)_s(j)_i/(n)_{s+i}.

## 3. Theorem K (interval computation)

r4_cols.c computes e_jp(n) for 0 ≤ j ≤ 20, n ≤ 212074 by the recurrence of the product
Π_k 1/(1 − (1+ky)q^k) (part k, in place: X[n][j] += X[n−k][j] + k X[n−k][j−1]) in two copies, one for upper and
one (negated) for lower bounds, with the FPU in round-upward mode throughout (so the upper copy is rounded up and
the lower copy is rounded down; only + and × by nonnegative numbers occur, so the bounds propagate). Rows are
scaled by exact powers of two (row exponent raised by 400 when the row maximum exceeds 2^400; a row is first
brought to the scale of row n − k when that one is larger, so every multiplier is ≤ 1). Terms with multiplier
< 2^−1070 are skipped; stored rows are ≤ 2^400 between updates, so the skipped terms of one entry total at most
2^−634 of the row scale, while every lower bound used in the check is ≥ lmin of it (lmin is printed; the program
requires 2^−633/lmin ≤ 2^−60). So the upper copy times 1 + 2^−633/lmin is an upper bound, and this factor moves
each logarithm below by less than 2^−59, which the 10⁻¹³ subtracted from R absorbs. (ii) is checked as R = log[e(n)²/(e(n−1)e(n+1))] −
log[p(n)²/(p(n−1)p(n+1))] + log(1 − 1/n²) > 0 from ratios of the bounds (scalings cancel), with 10⁻¹³ subtracted
for the final round-to-nearest logarithms.

Validation: for n ≤ 2999, j ≤ 19 the bounds enclose the exact values from r4_etable (0 mismatches, log-width
≤ 6.5·10⁻¹³).
Result (r4_cols.log; 8.7 min, 70 MB): 1 449 518 pairs (j, n), 14 ≤ j ≤ 20, 5000 ≤ n ≤ 212073, **no failure**. The
smallest certified lower bound of n²R/(j−1) is 0.448 (j = 14, n = 211647); the interval width of R grows linearly
with n and is ≤ 3.3·10⁻¹⁰ (n ≈ 2.1·10⁵), the true margin being ≈ (j−1)/n²·1.0. (For j = 21 one would need
n ≤ n₀(21) − 1 = 252080, where the width would exceed the margin; this is why the column check stops at j = 20.)

**Proof of Theorem K and of item 2.** For 14 ≤ j ≤ 20 and 5000 ≤ n ≤ 212073 the check passes. For n ≥ n₀(j)
(n₀ = 61222, 77632, 97050, 119711, 146200, 176910, 212073 for j = 14..20, round 3 table) Theorem C′ applies,
and n ≤ 4999 is the round-2 exact check. ∎

## 4. The remaining range (analysis; no proof)

**GAP.** n ≥ 5000, 21 ≤ j < n/5, n < n₀(j).

### 4.1 An exact identity and the Gaussian prediction

**Lemma W (identity).** For any q ∈ (0,1), y > 0 at which F(q,y) = Π_k 1/(1 − (1+ky)q^k) converges, let
P(n, j) = e_jp(n)q^n y^j/F. Then Q = P(n−1,j)P(n+1,j)/P(n,j)² ≤ (1 − W/2)² with
W := 2 − [P(n+1,j) + P(n−1,j)]/P(n,j) = (4π²P(n,j))⁻¹ ∬ φ(θ,ψ)·4 sin²(θ/2) e^{−i(nθ+jψ)} dθ dψ,
φ the characteristic function of (N, J) under P. (AM–GM: P(n−1)P(n+1) ≤ ((P(n−1)+P(n+1))/2)².) Hence (ii) holds if
W ≥ 2(1 − ((1−1/n²)p(n−1)p(n+1)/p(n)²)^{1/2}) ≈ C/(4n^{3/2}) + 1/n².
At the saddle point (E N = n, E J = j) the Gaussian approximation of the double integral gives
W ≈ (K⁻¹)_{NN} = 1/σ²_{N|J}, K the covariance matrix of (N, J). Making this rigorous needs an explicit two-variable
local limit theorem for the *ratio* of two integrals of φ, with errors of relative size O(1/j + n^{−1/2}).

r4_middle_heuristic.log (not a proof): with α = j/√n, the predicted normalised margin
n²(W − C/(4n^{3/2}) − 1/n²)/(j−1) is 0.96–1.02 at α ≈ 0.02–0.05 (j ≥ 5), 1.04–1.12 at α ∈ [0.1, 0.6], 1.07 at α = 1, 0.98 at
α = 1.5, 0.91 at α = 2, for n = 10⁴…10⁷, matching round 2's one-variable heuristic (0.87–1.12) and the exact data
for n ≤ 4999 (minimum 0.908). New observation: the mean number of parts equal to 1 at the saddle,
ρ₁/(1 − ρ₁) with ρ₁ = (1+y)q, grows from ≈ 0.78√n (α → 0) to ≈ 10³–10⁴ at α = 2 (n = 10⁴…10⁶), and the Newton
solver finds no saddle point for α = 3 at n = 10⁶ and for α ≥ 2.5 at n = 10⁷ (ρ₁ → 1). This is consistent with a
condensation of the parts 1 at some α_c ≈ 2–3 in the limit (observed, not established): N then has a geometric
component of size comparable to n and the two-variable Gaussian picture breaks down. So the middle range consists of two
regimes: α below the condensation point (a genuinely two-variable saddle, margin ≈ 0.9–1.1, needed relative
accuracy ≈ 10–50 % for α ≥ 1 but ≈ α for α ≪ 1), and α above it up to j ≈ n/5, where the parts 1 must be summed
exactly (as Theorems T, T′ do through the binomials C(n − s − i, j − i)) and the remaining law of s = n − ℓ(λ) is
spread over a range ≫ √d (E s ≈ 0.4n at α = 6, n = 10⁶, round 3).

### 4.2 Failed attempt: the marked-mass mixture for small α (this round)

F = P(q)·H(q,y) with H = Π_k 1/(1 − y x_k(q)), x_k = kq^k/(1−q^k), gives the exact one-variable mixture

  e_jp(n) = Σ_m c_j(m) p(n − m),  c_j(m) = [q^m y^j] H ≥ 0,

so Q = E_π[g⁻](E_π[g⁺] + c_j(n+1)/e_jp(n)) with π(m) ∝ c_j(m)p(n−m) and g± = p(n±1−m)/p(n−m). Expanding as in
Section 2, (ii) follows from

  (C/4)√n·E_π[(1 − m/n)^{−3/2} − 1] − (C²/16)·n·Var_π((1 − m/n)^{−1/2})·(1 + small) ≥ 1   (heuristically
  1.5 j − 0.5 j ≥ 1 when α → 0: margin j, the exact asymptotic value).

Rigorous ingredients that do work: (1) ρ_j := h_{j−1}/h_j for h_j = [y^j]H satisfies Φ⁻¹(j) ≤ ρ_j ≤ j/p₁, from Newton's
identity j h_j = Σ_r p_r h_{j−r} and the log-concavity of (h_j) (convolution of geometric sequences), where
p_r = Σ_k x_k^r and Φ(ρ) = Σ_k x_kρ/(1 − x_kρ); this bounds E[J_k | J = j] between x_kρ_lo and z_k/(1−z_k), z_k = x_kρ_hi.
(2) Var(M | J = j) ≤ Σ_k v_k z_k/(1−z_k) + Σ_k (w_k − w_1)² z_k(1+z_k)/(1−z_k)², w_k = k/(1−q^k), v_k = k²q^k/(1−q^k)²,
using Σ J_k = j and the negative association of independent log-concave variables conditioned on their sum
(Joag-Dev–Proschan; cited, not re-proved). (3) Tangent-line tilting of p(n−m) at the centre m₀ (concavity of
log p, Lemma P2) and Chernoff tails with the moment generating function bounded by H(y)y^{−j}/(p₁^j/j!).
**Why it fails.** The negative-association bound is 3/2 times the true conditional variance (3/t² against 2/t² per
mark: with u = kt and the mark law ∝ u/(e^u − 1), E[(w − w₁)²] + E[v] = 3/t² while Var(w) + E[v] = 2/t²); together
with the curvature of p over the window and the linearised gain, the prototype (r4_smallalpha_proto.py, log) gives
n²(gain − loss)/j ≈ +0.36 at (n, j) = (10⁶, 20), +0.49 at (10⁸, 200), but −0.03 at (10⁸, 500) (α = 0.05), −0.08 at
(10⁶, 50) and −0.57 at (10⁵, 16). So the method only reaches α ≈ 0.03 for n ≥ 10⁶, which barely overlaps
Theorem C′ (j ≤ (n/1.6)^{1/4}, i.e. α ≤ 0.9 n^{−1/4}).

A second experiment (r4_exactvar.py, log) computes the exact conditional moments, Var(M | J = j) = Λ_j″(t) with
Λ_j(t) = log h_j(x(e^{−t})), by Newton's identity with derivatives. Numerically Var(M | J = j)·t²/(2j) = 1.0000 for
α ≤ 0.1 and 0.9993 at α = 0.2 (n = 10⁵…10⁸): the conditional law of M is, to this accuracy, that of j independent
marks (Gamma(2, t) each), collisions notwithstanding; the bound (2) is 1.51–1.64 times larger and the ρ-bounds leave a
relative uncertainty of ±2 % (α = 0.05) to ±9 % (α = 0.2) in the mean. With the exact moments inserted, the
prototype chain gives S/j = +0.32 (10⁵, 16), +0.55 (10⁶, 50), +0.15 (10⁶, 100), but −0.39 (10⁵, 32), −0.30 (10⁸, 1000),
−0.98 (10⁶, 200): the remaining losses are the linear lower bound for the gain (no convexity; at α = 0.2 the true gain
is ≈ 1.6 times L₃·E m) and the curvature bound over the window. The ideal values at (10⁶, 200) are gain ≈ 453,
loss ≈ 216 (net ≈ 1.19 j, as the heuristic predicts) against 214 and 411 in the prototype.
**Next step:** (i) bound Λ_j″(t) and Λ_j′(t) rigorously through a one-variable (in y) local limit theorem for
J = Σ_k J_k, J_k ~ Geometric(y x_k) independent, or through an expansion of log h_j in the collision sums
p_r/p₁^r (the numerics suggest Λ_j″ = 2j/t²·(1 + O(β² + βt)), β = jt); (ii) use the convex lower bound
κ(m) − κ₀ ≥ (C/4)(1 − 8/y_min)[λ_{n−m+1}^{−3} − λ_{n+1}^{−3}] − 8η* with Jensen; (iii) position-dependent curvature
bounds on both sides of m₀.

### 4.3 Reach of the T-scheme

Theorem T′ works because Var(a s − i) = O(1) under the Boltzmann law at (δ, 1 − δ) while j = (1 − δ)n. Its
limits: the bulk table must reach E s + O(sd) ≈ C/(1 − δ)² (s ≤ 3000 here), and the far tail is controlled only
when its exponent beats the size of the partition function: δ = 0.85 needs n ≳ 5·10⁴, δ = 0.88 needs n ≳ 2·10⁵
(certified above), δ = 0.9 needs n ≳ 10⁶ and is then near the table limit (single test box δ ∈ [0.899, 0.9],
n ≥ 10⁶: ratio 0.90; n ∈ [2, 3]·10⁵: fails). A larger table (s ≤ 6000 would need ≈ 6 GB in GMP) and a sharper
far-tail bound would push this further, but asymptotically the scheme cannot go below j ≈ n^{3/4} (round 3, §4),
because the comparison with the Boltzmann law needs E[s²] ≪ d.

## 5. Evidence and replay

Python: python3 -I (numpy, mpmath). C: cc.
The exact table et3000.bin (36 MB, log e_ip(s), s ≤ 3000) is not stored in this folder (disk); it is rebuilt by
r4_etable in about 80 s (1.6 GB RAM).

| file | what | log |
|---|---|---|
| r4_etable.c | exact GMP table of e_ip(s), s ≤ S, written as logarithms | (checksums printed) |
| r4_topT.py | Theorem T′ certificate (boxes, bisection) | r4_topT_A1.log, r4_topT_A2.log, r4_topT_A3.log, r4_topT_B.log, r4_topT_C.log, r4_topT_D.log, r4_topT_E.log |
| r4_topT_check.py | exact checks of Lemma T1′, (2.1), (2.2), Lemma T3′, New bound, R formula | r4_topT_check.log |
| r4_cols.c | Theorem K: interval (directed rounding) check, 14 ≤ j ≤ 20, n ≤ 212073 | r4_cols.log |
| r4_middle_heuristic.py | Section 4.1 Gaussian prediction (not a proof) | r4_middle_heuristic.log |
| r4_smallalpha_proto.py | Section 4.2 failed small-α attempt (float prototype, not a proof) | r4_smallalpha_proto.log |
| r4_exactvar.py | Section 4.2 exact conditional moments of M given J = j and the chain with them (not a proof) | r4_exactvar.log |

Replay:
```
cc -O2 -o r4_etable r4_etable.c -I/opt/homebrew/include -L/opt/homebrew/lib -lgmp -lm
./r4_etable 3000 $TMP/et3000.bin                                    # ~80 s, 1.6 GB
PY=python3
$PY -I r4_topT.py $TMP/et3000.bin 3000 bands 0.5 0.8 0.01 0.0003 5000:6250                              # A1
$PY -I r4_topT.py $TMP/et3000.bin 3000 bands 0.5 0.8 0.02 0.0005 6250:9375 9375:14063 14063:21095 21095:31643   # A2
$PY -I r4_topT.py $TMP/et3000.bin 3000 bands 0.5 0.8 0.02 0.0005 31643:47465 47465:71198 71198:100000 100000:inf  # A3
$PY -I r4_topT.py $TMP/et3000.bin 3000 bands 0.8 0.85 0.01 0.00025 50000:75000 75000:120000 120000:inf          # B
$PY -I r4_topT.py $TMP/et3000.bin 3000 bands 0.85 0.88 0.005 0.0002 1000000:inf                                  # C
$PY -I r4_topT.py $TMP/et3000.bin 3000 bands 0.85 0.88 0.005 0.0002 300000:600000 600000:1000000               # D
$PY -I r4_topT.py $TMP/et3000.bin 3000 bands 0.85 0.88 0.005 0.0002 100000:200000 200000:300000                # E (band 1 fails above 0.8768)
$PY -I r4_topT_check.py
cc -O2 -frounding-math -o r4_cols r4_cols.c -lm && ./r4_cols 212073 20 14 5000               # ~15 min, 70 MB
$PY -I r4_middle_heuristic.py; $PY -I r4_smallalpha_proto.py; $PY -I r4_exactvar.py
```
Each run takes 1–10 min (one process at a time). In the r4_topT logs, lines ending in FAIL are boxes that were then
bisected; a run is a proof only if its final RESULT line reports "all boxes OK = True" (A1, A2, A3, B, C, D; E only for
its second band, as stated in 2.4). The tables et300/et1500/et3000 of r4_etable printed the checksums
Σ_i e_ip(s) mod 10⁹+7 = 2, 7, 18, 50, 118 (s = 1..5) and p(100) mod 10⁹+7 = 190569292.

## 6. Handoff

- **Goal.** Prove Conjecture 5(ii) (hence (i)) for all j ≥ 1, n ≥ 2.
- **Assumptions.** Rademacher's series for p(n) (cited, as in rounds 2–3). Floating-point evaluation of explicit
  bounds with stated safety margins (numpy float64 with relative 10⁻⁹ on positive sums; mpmath 30 digits for
  closed forms; directed rounding in r4_cols.c, compiled with -frounding-math). Section 4 cites Joag-Dev–Proschan only
  inside the failed attempt; no proved statement depends on it.
- **Result.** New: Theorem T′ ((ii) for n ≥ 5000 and n/5 ≤ j ≤ n/2; n ≥ 50000 and 0.15 n ≤ j ≤ n/5; n ≥ 200000
  and 0.12 n ≤ j ≤ 0.15 n) and Theorem K ((ii) for 14 ≤ j ≤ 20, 5000 ≤ n ≤ 212073). So (ii) holds for all j ≤ 20,
  and for n ≥ 5000 for all j ≥ c(n)n (c = 1/5, 0.15, 0.12 for n < 5·10⁴, < 2·10⁵, ≥ 2·10⁵). Remaining GAP:
  n ≥ 5000, 21 ≤ j < c(n)n, n < n₀(j). Not settled; no counterexample.
- **Failed attempts.** (1) The marked-mass mixture with negative-association variance bounds (Section 4.2): loses a
  factor 3/2 in the variance and only works for α = j/√n ≲ 0.03, n ≥ 10⁶; with the exact conditional moments it
  still reaches only α ≈ 0.1 (linear gain bound, curvature window). (2) The two-variable Gaussian saddle in the
  (q, y) coordinates of F: no saddle point found for α ≳ 2.5–3 (condensation of parts 1, Section 4.1).
  (3) Theorem T′ beyond δ ≈ 0.8 at n = 5000, beyond 0.85 below n = 5·10⁴ and beyond 0.877 below n = 2·10⁵:
  far-tail and table-size (s ≤ 3000) limits (Section 4.3). (4) Floating-point column checks beyond j = 20: the
  interval width of R (≈ 1.6·10⁻¹⁵·n) exceeds the margin ≈ (j−1)/n² for n ≳ 2.5·10⁵, and n₀(21) = 252081.
- **Evidence.** This folder; files in Section 5.
- **Replay command.** Section 5.
- **Next test.** (a) Exact conditional variance Var(M | J = j) via a one-variable local limit theorem for J (4.2), which
  would turn the small-α mixture into a proof for j ≤ ε√n, n ≥ N_S, ε ≈ 0.2 (prototype with the factor 3/2 removed);
  (b) a rigorous version of Lemma W (ratio of two double integrals) for α between ≈ 0.2 and the condensation point,
  certified on boxes in the scaled saddle variables (t√n, j t), with Euler–Maclaurin (total variation) bounds
  |t Σ_k g(kt) − ∫_0^∞ g| ≤ t·TV(g) for all k-sums; (c) for α above the condensation point, the T-representation
  with the 1-parts summed exactly and a one-variable saddle in y for [y^j](1+y)^n G_T(y), G_T(y) = F(1/(1+y), y/(1+y)),
  with the truncation s ≤ d handled as in Theorem T′.
