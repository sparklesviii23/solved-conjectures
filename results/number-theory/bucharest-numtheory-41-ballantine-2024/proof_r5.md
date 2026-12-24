# NUMTHEORY-41, round 5 — Conjecture 5 of Ballantine–Beck–Merca (arXiv 2408.13346)

Status: **partial result, gap reduced to α = j/√n ≳ 0.3–0.4**. Not peer reviewed. Every unproved step is marked **GAP**.
Notation, Lemmas 1–8, P1–P4 and Theorems B, C, C′, T, T′, K are those of proof.md, proof_r3.md and proof_r4.md and are
not repeated. e_jp(n) = Σ_{λ⊢n} e_j(λ), a_j(n) = e_jp(n)/p(n), and

  (ii) at (j, n):  Q_e := e_jp(n−1)e_jp(n+1)/e_jp(n)² ≤ (1 − 1/n²)·p(n−1)p(n+1)/p(n)².

(ii) implies (i) (proof.md, Lemma 1). Quantifiers: j ≥ 1, n ≥ 2. ℓ = log M is the logarithm of the Rademacher main
term (proof.md §4), κ(y) := −ℓ″(y) > 0, and η(K) is the Rademacher error bound of proof.md (|log p(k) − ℓ(k)| ≤ η(k),
η decreasing for k ≥ 299). C = π√(2/3), c = C/2.

## 1. Results of this round

**Theorem S (small α, all large n).** Let j ≥ 21 be an integer and let X_j be the number computed by r5_xj.py from the
column table r5_columns.out (Section 6). Then (ii) holds at (j, n) for every n ≥ X_j + 1. Numerically
(r5_xj.py): X_21 ≤ 13320, X_100 ≤ 111472, and

  X_j ≤ 30.21 j² (21 ≤ j ≤ 100), 10.97 j² (101 ≤ j ≤ 300), 7.89 j² (301 ≤ j ≤ 1000), 6.75 j² (1001 ≤ j ≤ 5400),
  6.35 j² (j ≥ 5400).

So (ii) holds whenever j ≥ 21 and j ≤ 0.397 √(n−1) (j ≥ 5400), j ≤ 0.385 √(n−1) (j ≥ 1001), j ≤ 0.30 √(n−1) (j ≥ 101).
For comparison, Theorem C′ of round 3 needed n ≥ 1.6 j⁴.

**Theorem K2 (columns 21 ≤ j ≤ 100).** (ii) holds for 21 ≤ j ≤ 100 and 5000 ≤ n ≤ 111474 (interval arithmetic with
directed rounding, r5_cols.c, r5_cols.log): 8 518 000 pairs, no failure; smallest certified n²R/(j−1) = 0.975
(j = 21, n = 109315), interval width of R ≤ 1.74·10⁻¹⁰ (10.5 min, 183 MB).

**Combined status of (ii) (hence of (i)).** Proved for
 1. n ≤ 4999, all j (round 2, exact);
 2. j ≤ 20, all n (rounds 2–4);
 3. 21 ≤ j ≤ 100, all n (Theorem K2 for 5000 ≤ n ≤ 111474, Theorem S for n ≥ X_j + 1, X_j + 1 ≤ 111473);
 4. j ≥ 101 and n ≥ X_j + 1 (Theorem S);
 5. n ≥ 5000 and j ≥ c(n)·n, c(n) = 1/5 (n < 5·10⁴), 0.15 (n < 2·10⁵), 0.12 (n ≥ 2·10⁵) (Theorems B, T, T′);
 6. j = 1 (equality), j ≥ n (right side 0).

**GAP (not proved).** n ≥ 5000, 101 ≤ j < c(n)·n and n ≤ X_j (so n < 10.97 j² for j ≤ 300 and n < 6.75 j² for
j ≥ 1001). In terms of α = j/√n the open range is roughly 0.30–0.40 ≤ α ≤ 0.12√n – 0.2√n. For every fixed j only
finitely many n remain open. Round 4's gap was 21 ≤ j < c(n)n, n < n₀(j) ≈ 1.6 j⁴ (lower edge α ≈ n^{−1/4}).
No counterexample is known.

## 2. The marked mixture and the continuous second-difference identity

**Lemma S1.** Let x_k(q) = k q^k/(1 − q^k) and h_j(q) = [y^j] Π_{k≥1} (1 − y x_k(q))^{−1} = Σ_{b} Π_k x_k(q)^{b_k}
(sum over multisets b of size j). Write c_j(m) = [q^m] h_j(q) ≥ 0. Then e_jp(n) = Σ_{m=0}^{n} c_j(m) p(n − m).
*Proof.* 1/(1 − (1+ky)q^k) = (1 − q^k)^{−1}(1 − y x_k(q))^{−1}, so Σ e_jp(n) y^j q^n = P(q)·H(q, y). ∎
(Checked with exact integers for n ≤ 70, j ≤ 7: r5_checks.py (1).)

Fix j ≥ 21 and n, an integer K₀ ≥ 299 with K₀ + 2 ≤ n, and put m* = n − 1 − K₀. Split e(n′) := e_jp(n′) = A(n′) + B(n′)
(n′ ∈ {n−1, n, n+1}) with A(n′) = Σ_{m ≤ m*} c_j(m)p(n′−m) and B(n′) = Σ_{m*<m≤n′} c_j(m)p(n′−m). For m ≤ m* all
arguments n′ − m ≥ K₀. Let Ã(y) = Σ_{m≤m*} c_j(m) e^{ℓ(y−m)} for real y ∈ [n−1, n+1]; then A(n′) = Ã(n′)e^{θη(K₀)},
|θ| ≤ 1.

**Lemma S2 (reduction).** Put b± = B(n±1)/A(n±1) and Γ = −log(1 − 1/n²) + 4η(K₀) + 4η(n−1) + b₊ + b₋. If
(log Ã)″(y) − ℓ″(y) ≤ −Γ for every y ∈ [n−1, n+1], then (ii) holds at (j, n).
*Proof.* log Q_e ≤ log A(n+1) + log A(n−1) − 2 log A(n) + b₊ + b₋ ≤ Δ² log Ã(n) + 4η(K₀) + b₊ + b₋, and
log p(n−1)p(n+1)/p(n)² ≥ Δ²ℓ(n) − 4η(n−1). Both Δ² f(n) = ∫_{−1}^{1}(1−|u|) f″(n+u) du. ∎

**Lemma S3 (identity).** For y ∈ [n−1, n+1] let π_y(m) ∝ c_j(m) e^{ℓ(y−m)} on {0, …, m*}. Then
(log Ã)″(y) = E_π[ℓ″(y − M)] + Var_π(ℓ′(y − M)). Hence the hypothesis of Lemma S2 reads

  G(y) := E_π[κ(y − M)] − κ(y) − Var_π(ℓ′(y − M)) ≥ Γ.

*Proof.* Ã′/Ã = E_π[ℓ′], Ã″/Ã = E_π[ℓ″ + ℓ′²]. ∎

## 3. The marked law: cycle representation and its first two moments

For s > 0 let P_s(m) = c_j(m) e^{−sm}/h_j(e^{−s}) (the law of the marked mass M given J = j in the Boltzmann model at
q = e^{−s}). At q = e^{−s} put x_k = k/(e^{ks} − 1), w_k = k/(1 − e^{−ks}), v_k = k² e^{−ks}/(1 − e^{−ks})²,
p_r = Σ_k x_k^r, h_i = h_i(e^{−s}), H_r = h_{j−r}/h_j (H_r = 0 for r > j), ρ_m = h_{m−1}/h_m, μ₁ = Σ_k x_k w_k / p₁,
ā_r = Σ_k x_k^r (w_k − μ₁), Φ(ρ) = Σ_k ρx_k/(1 − ρx_k).

**Lemma V1 (representation).** Draw σ ∈ S_j with probability Π_r p_r^{c_r(σ)}/(j! h_j) (c_r = number of r-cycles);
give each cycle c of length r an independent label k_c with probability x_k^r/p_r; give each element i an independent
R_i ≥ 1 with P(R_i = t) ∝ e^{−s k t}, k the label of its cycle. Then M := Σ_i k_{c(i)} R_i has law P_s.
*Proof.* A label vector with multiset b is produced by exactly Π_k b_k! permutations, and there are j!/Π b_k! such
vectors, so the multiset has law Π_k x_k^{b_k}/h_j; given the labels the masses are independent with
x_k = k Σ_{t≥1} e^{−skt}, which is the factorisation of x_k^{b_k} in h_j. ∎

**Lemma V2 (cycle counts).** E[(c_r)_a] = (p_r/r)^a h_{j−ar}/h_j and E[c_r c_{r′}] = (p_r p_{r′}/(r r′)) h_{j−r−r′}/h_j
(r ≠ r′). The sequence (h_m)_{m≥0} is log-concave, hence Var(c_r) ≤ E c_r, Cov(c_r, c_{r′}) ≤ 0, ρ_m is
nondecreasing in m, and Newton's identity m h_m = Σ_{r≥1} p_r h_{m−r} holds.
*Proof.* Counting marked cycles: an ordered a-tuple of disjoint r-cycles can be chosen in j!/((j − ar)! r^a) ways.
(h_m) is a convolution of the geometric sequences (x_k^b)_b, so it is log-concave; then h_{j−2r}h_j ≤ h_{j−r}² and
h_{j−r−r′}h_j ≤ h_{j−r}h_{j−r′}. ∎

**Lemma V3 (mean and variance).** With Y_r the mass of one r-cycle (E Y_r = r E_r[w], E_r = law ∝ x_k^r):
 (a) E_s M = Σ_r H_r Σ_k x_k^r w_k = jμ₁ + Σ_{r≥2} H_r ā_r, and ā_r ≤ 0 for all r;
 (b) Var_s M ≤ Σ_{r≥1} H_r Σ_k x_k^r [v_k + r (w_k − μ₁)²];
 (c) ρ_lo := Φ^{−1}(j) ≤ ρ_j ≤ ρ_up := ρ_lo(1 + η), η := Σ_{r≥2} (p_r ρ_lo^{r−1}/p₁)·r(r−1)/(2j), and
     ρ_lo^r Π_{i<r}(1 − i/j)⁺ ≤ H_r ≤ ρ_up^r.
 Consequently, if z_k := ρ_up x_k < 1 for all k,
  V_up := Σ_k [v_k z_k/(1 − z_k) + (w_k − μ₁)² z_k/(1 − z_k)²] ≥ Var_s M,
 and with a := jμ₁ + Σ_{r≥2} ā_r (H_r^lo + H_r^hi)/2 (H^lo, H^hi the bounds of (c)),
  |E_s M − a| ≤ δ := ½ Σ_{r≥2} |ā_r| ρ_lo^r [(1+η)^r − 1 + r(r−1)/(2j)].
*Proof.* (a) E[M|σ] = Σ_r c_r E Y_r, E c_r = (p_r/r)H_r, and j = Σ_r p_r H_r (Newton). ā_r ≤ 0: the weights x_k^r
have monotone likelihood ratio x_k^{r−1} in k (x_k decreasing in k), w_k is increasing in k. (b) Law of total variance
over σ: given σ the cycles are independent, so Var M = Σ_r E c_r Var Y_r + Var(Σ_r c_r a_r) with
a_r = E Y_r − rμ₁ = r ā_r/p_r ≤ 0 (all of one sign, using Σ r c_r = j); by Lemma V2 the last variance is
≤ Σ_r a_r² E c_r, and Var Y_r + a_r² = E(Y_r − rμ₁)² = (r/p_r) Σ_k x_k^r (v_k + r(w_k − μ₁)²). (c) j = Σ_r p_r H_r ≤
Σ_r p_r ρ_j^r = Φ(ρ_j) because H_r = Π_{i<r} ρ_{j−i} ≤ ρ_j^r. Conversely Φ^{−1} is concave with Φ^{−1}(0) = 0, so
ρ_{j−i} ≥ Φ^{−1}(j−i) ≥ (1 − i/j)ρ_lo, and j ≥ ρ_j Σ_r p_r Π_{1≤i<r} ρ_{j−i} gives ρ_j ≤ j/Σ_r p_r ρ_lo^{r−1}Π(1−i/j);
then 1 − Π_{i<r}(1 − i/j) ≤ r(r−1)/(2j). For r > j, H_r = 0 and r(r−1)/(2j) ≥ 1. V_up: Σ_r ρ_up^r x_k^r = z/(1−z),
Σ_r r ρ_up^r x_k^r = z/(1 − z)². δ: |H_r − mid| ≤ (H^hi − H^lo)/2. ∎
(Exact checks with the law computed from exact c_j(m): r5_checks.py (2); float comparison with the exact conditional
moments from Newton's identity at 52 points: r5_crosscheck.log, no inconsistency.)

**Lemma V4 (tilts).** For θ < s: E_s[F(M)e^{θM}] = E_s[e^{θM}]·E_{s−θ}[F(M)]; (d/ds) E_s M = −Var_s M;
log E_s e^{θ(M−a)} = ∫_0^θ (E_{s−g}M − a) dg. Hence for θ ≥ 0, with V̄ ≥ sup_{s′ ∈ [s−θ, s]} V_up(s′),
 log E_s e^{θ(M−a)} ≤ θδ + ∫_0^θ (θ − h) V_up(s − h) dh ≤ θδ + θ² V̄/2, |E_{s−θ}M − a| ≤ δ + ∫_0^θ V_up(s−h) dh,
and the same with s − h replaced by s + h for θ < 0. ∎

## 4. Analytic lemmas on ℓ

**Lemma L1.** For x ≥ 299 (y = Cλ_x ≥ 44): ℓ⁗(x) = (C⁸/(16y⁷))(R(y) + τ₄), R(y) = −3(5y⁵ − 52y⁴ + 193y³ − 288y² + 192y
− 48)/(y(y−1)⁴) ≤ −12, |τ₄| ≤ 2.2·10⁻³¹. So ℓ⁗ < 0 and m ↦ κ(y − m) is convex. (r5_lemmas.py (A): symbolic
derivation, coefficient signs after y = 44 + u, Cauchy bounds |T^{(k)}| ≤ 17k! e^{−2y}.)

**Lemma L2 (κ ratios).** κ(y) = (C/(4λ_y³))(k(Y) + τ₂), Y = Cλ_y, k(Y) = 1 − 6/Y + (2Y−1)/(Y−1)² (increasing, in
[1 − 4/Y, 1]), |τ₂| ≤ 110Y²e^{−2Y}. With N″ = N′ − 1/24 and v = h/N″, for h < N′:
 κ(N′ − h)/κ(N′) ≤ (1 − v)^{−3/2}(1 + 3·10⁻³³) for h ≥ 0, and ≤ (1 − v)^{−3/2}(1 + 2.05|v|/(Y k(Y)))(1 + 3·10⁻³³) for h < 0,
using k′(y) ≤ 4.1/y² (y ≥ 300) and 1 − (1 + |v|)^{−1/2} ≤ |v|/2.

**Lemma L3 (majorants, r5_lemmas.py (B)).** G₀(v) = ((2/v)((1−v)^{−1/2} − 1))² ≤ e^{1.5v} + b_L v² and
G_D(v) = (2/v²)(4 − 2v − 4√(1−v)) ≤ e^{0.5v} + b_D v² on [−0.95, 0.25], with b_L = 1.23061, b_D = 0.24962
(exact rational Taylor coefficients, 420 terms, tail bound, float grid with Lipschitz constant); G_D(v) ≤ e^{g₂v} on
[0, 0.25] with g₂ = 0.59500. U(u) = u³e^{2u}/(e^u − 1)³ is log-concave with max ≤ U_max = 1.67857.
(1/u)∫_0^u (1 − h/N″)^{−3/2} dh = G₀(v)^{1/2} and (2/u²)∫_0^u (u−h)(1 − h/N″)^{−3/2} dh = G_D(v), v = u/N″.

## 5. Proposition S (the chain at one point)

Fix y = x ∈ [n−1, n+1], a ∈ (0, m*) and s := ℓ′(x − a); put N′ = x − a, N″ = N′ − 1/24, κ_a = κ(N′), u = M − a, and
K₀ = ⌈n/KD⌉ (KD ∈ {10, 12, 16}). For m ≤ m*, ℓ(x − m) = ℓ(N′) − s(m − a) − D(m), D(m) = ∫_a^m (m−v)κ(x−v)dv ≥ 0, so
π_x(m) = P_s(m)e^{−D(m)}1{m ≤ m*}/Z with Z = E_s[e^{−D}; M ≤ m*]. Let u₁ = N″/4 and levels 0.25 < 0.4 < 0.55 < 0.7 < 0.85
(times N″); assume a/N″ ≤ 0.95 and K₀ + 2 ≤ 0.15 N″ (then a + 0.85N″ ≤ m*). Then:

 (L) Var_π(ℓ′(x−M)) ≤ E_π[(ℓ′(x−M) − s)²] ≤ L/Z_lo with
  L = κ_a²(1+3·10⁻³³) E_s[u²(e^{1.5u/N″} + b_L u²/N″² + (4.2|u|/(N″Y k(Y)))(1 + b_L·0.95²))]
    + Σ_{i} κ_a² (1 − v_{i+1})^{−3} E_s[u²; u > v_i N″] + ℓ′(K₀)² P_s(u > 0.85 N″)
  (Lemmas L2, L3 for −a ≤ u ≤ u₁; (∫_0^u ρ)² ≤ u²ρ(u)² on the levels; ℓ′(x − m) ≤ ℓ′(K₀) on the last range).
 (Z) Z ≥ Z_lo := 1 − P_s(u > u₁) − (κ_a/2) E_s[u²(e^{0.5u/N″} + b_D u²/N″² + (2.05|u|/(N″Yk(Y)))(1 + b_D·0.95²))]
  (e^{−D} ≥ 1 − D on u ≤ u₁, D(a+u) ≤ κ_a(u²/2)G_D(v)(1 + 2.05|v|/(Yk)) there).
 (M) E_π M ≥ a − d, d := [δ + 2E_s(u⁺; u > u₁) + (κ_a/2)E_s(u⁺³ e^{g₂u/N″})]/Z_lo
  (E[u e^{−D}1] ≥ E u − E[u⁺1{M>m*}] − E[u⁺D 1{0≤u≤u₁}] − E[u⁺1{u>u₁}], D ≤ κ_a(u²/2)e^{g₂u/N″} for 0 ≤ u ≤ u₁).
 (G) E_π[κ(x−M)] − κ(x) ≥ κ(N′ + d) − κ(N′ + a) ≥ κ_a[(1 + d/N″)^{−3/2} − (1 + a/N″)^{−3/2}(1 + 2.05 (a/N″)/(Yk(Y)))
  − 4τ₂] (Jensen with Lemma L1; Lemma L2 with Y_{N′+a} = Y√(1 + a/N″)).
 (B) log b± ≤ 2η(K₀) + 2ℓ′(K₀) + ℓ(K₀ + 1) − ℓ(N′) + s(N′ + 2) − log Z_lo
  (B(n′) ≤ h_j e^{s(n+1)} p(K₀+1); A(n′) ≥ e^{−η(K₀) − 2ℓ′(K₀)} Ã(x) and Ã(x) = e^{ℓ(N′) + sa} h_j Z).
 The expectations of u², u²e^{θu}, u⁴ (via u⁴ ≤ 12(e^{ζu} + e^{−ζu})/ζ⁴), u⁺³e^{γu} (via u⁺ ≤ e^{ζu}/(eζ)) and the
 tails (Chernoff, θ = f s, 0 < f < 1) are bounded by Lemma V4 with V_up, δ. If G := (G)-bound − L/Z_lo ≥ Γ, then (ii)
 holds at every n with |n − x| ≤ 1 for which this x is used (Lemmas S2, S3).

## 6. Scaled form, uniformity in s, and the certificate

**Scaled sums.** For F on [0, ∞) write Ŝ_t[F] = t Σ_{k≥1} F(kt). If F ≥ 0 is decreasing then for 0 < t ≤ t_b,
Ŝ_t[F] ∈ [Ŝ_{t_b}[F] − t_b F(0), Ŝ_{t_b}[F] + t_b F(0)] (both lie within t F(0) of ∫_0^∞ F); for F of bounded variation,
Ŝ_t[F] ∈ Ŝ_{t_b}[F] ± 2t_b TV(F). With f(u) = u/(e^u − 1) (decreasing), g(u) = u/(1 − e^{−u}) (increasing), h = fg
(decreasing), U = gh: x_k = f(ks)/s, w_k = g(ks)/s, v_k = h(ks)/s². All sums of Section 3 are Ŝ-sums of decreasing
functions (f^r, f^r g = f^{r−1}h, ρ̂f/(1−ρ̂f), hf/(1−ẑ), h/(1−ẑ)², f/(1−ẑ)²) except U/(1−ẑ)², whose variation is
≤ 3U_max/(1 − ρ̂)² (U unimodal, 1/(1−ẑ)² decreasing). (w_k − μ₁)² is expanded, μ̂₁ = sμ₁ = Ŝ[h]/Ŝ[f].

**Scaling.** With β = js: ρ = sρ̂ (Ŝ_s[ρ̂f/(1−ρ̂f)] = β), η ≤ s η̂ with η̂ = Σ_{r≥2} P̂_r ρ̂^{r−2}(ρ̂/β) r(r−1)/(2P̂₁)
(P̂_r = Ŝ[f^r], and ρ̂/β ≤ 1/P̂₁ because Φ̂(ρ̂) ≥ ρ̂P̂₁), a = βã/s², Var ≤ V_up = βṼ/s³, δ ≤ βδ̃/s, N″ = N̂″/s² with
N̂″ = c²ω², ω = h₁(Y) + T′(Y) ∈ [1 − 2/Y_b − 17e^{−2Y_b}, 1], κ_a = s³κ̂_a, κ̂_a ∈ [(k(Y_b) − τ)/(2c²), (1+τ)/(2c²ω_lo³)].
Every term of Proposition S divided by βκ_a becomes a positive combination of box-bounded scaled quantities times
nonnegative powers of s, √(βs) or 1/j ≤ 1/21, plus terms of the form s^{−p}e^{−E/s} (tails, η(K₀), b±) which are
increasing in s on (0, s_b] when s_b ≤ E/(p+1) (checked in the script). Gains and losses are both proportional to β,
which makes β → 0 harmless. Hence one evaluation per β-box bounds the whole column s ∈ (0, s_b].

**Certificate (r5_cert.py, driven by r5_columns.py).** For each column s_b = c/(N′_b − 1/24)^{1/2} (≥ ℓ′(N′_b)) and each
box [β₀, β₁] ((0, 0.002], then steps 0.002 to 0.02, then ratio 1.01) the script computes the bounds above in float64 with
relative safety 10⁻¹⁰ on every positive sum and the sandwich widths, and requires gain − loss − Γ > 0 (per βκ_a). The
largest β_c such that every box of (0, β_c] passes is (r5_columns.out):

| N′_b | 6·10³ | 7·10³ | 8·10³ | 10⁴ | 1.2·10⁴ | 1.5·10⁴ | 2·10⁴ | 2.5·10⁴ | 3·10⁴ | 4·10⁴ | 5·10⁴ |
|---|---|---|---|---|---|---|---|---|---|---|---|
| β_c | 0.2178 | 0.2383 | 0.2554 | 0.2822 | 0.3086 | 0.3409 | 0.3803 | 0.4078 | 0.4328 | 0.4641 | 0.4829 |

| N′_b | 7·10⁴ | 10⁵ | 1.5·10⁵ | 2·10⁵ | 3·10⁵ | 5·10⁵ | 10⁶ | 3·10⁶ | 10⁷ | 10⁸ |
|---|---|---|---|---|---|---|---|---|---|---|
| β_c | 0.5126 | 0.5388 | 0.5606 | 0.5776 | 0.6011 | 0.6193 | 0.6445 | 0.6640 | 0.6773 | 0.6909 |

(KD = 10 for N′_b = 6000, 12 for N′_b ≤ 1.5·10⁴, 16 otherwise. Logs r5_cert_N.log; each column 10–40 s; the first failing box is printed. Near the end of each column the ratio
(loss + Γ)/gain reaches 0.99–1.00.)

**Coverage (proof of Theorem S).** Fix an integer j ≥ 21. For s ∈ (0, s_b] put x(s) = N′(s) + a(s, j) with
N′(s) = (ℓ′)^{−1}(s) and a(s, j) the explicit center of Lemma V3 (continuous in s). Let s_top(j) = max_c min(s_c, β_c/j).
Let c* be a column attaining s_top. For every s ∈ (0, s_top] the point (s, js) lies in a certified box of c*
(s ≤ s_{c*}, js ≤ β_{c*}), so with the cutoff K₀ = ⌈n/KD_{c*}⌉ (the same for all three values n − 1, n, n + 1 and all
points y ∈ [n−1, n+1]) G(x(s)) ≥ Γ for every n with |n − x(s)| ≤ 1. As s → 0, x(s) → ∞, so by continuity every x ≥ x(s_top) is some x(s). Hence the hypothesis of Lemma S2
holds at every n ≥ X_j + 1, where X_j := (c² + s_top²/24 + j s_top ã_max)/s_top² ≥ x(s_top) (ã_max = ATMAX of the
column, ≥ the mean bound of every box). ∎

## 7. Theorem K2 (interval columns 21 ≤ j ≤ 100)

r5_cols.c is r4_cols.c with fixed column offsets 2^{F[j]}, F[j] = round(j log₂ 24000 − log₂ j!), exact powers of two
that cancel in the ratios e(n)²/(e(n−1)e(n+1)) of one column. They keep all columns j ≤ 100 inside the double range
(the skip argument of r4_cols.c requires 2^{−633}/l_min ≤ 2^{−60}, printed by the program). Validation: for n ≤ 1500,
j ≤ 100 the bounds enclose the exact values of r4_etable (0 mismatches, log-width ≤ 4·10⁻¹³). Timing: N = 3·10⁴,
J = 100 took 43 s. The run ./r5_cols 111474 100 21 5000 24000 checks 21 ≤ j ≤ 100, 5000 ≤ n ≤ 111474.

## 8. Outcome of the K2 run

r5_cols.log: max U 2.57·10¹²⁰, smallest lower bound 5.35·10⁻⁴⁷ (row units), skip factor 2⁻⁶³³/l_min = 5.2·10⁻¹⁴⁵
(≤ 2⁻⁶⁰ required); 8 518 000 pairs (j, n) checked, failures 0. Per column the smallest certified n²R/(j−1) lies in
[0.975, 1.04] (minimum 0.97522 at j = 21, n = 109315); max interval width 1.74·10⁻¹⁰ against margins ≥ 1.6·10⁻⁹.
r5_cols.err: 632 s, 183 MB. **Proof of Theorem K2 and of item 3 of Section 1:** for 21 ≤ j ≤ 100 the check covers
5000 ≤ n ≤ 111474 ≥ max_j X_j + 1 = 111473, Theorem S covers n ≥ X_j + 1 and round 2 covers n ≤ 4999. ∎

## 9. Limits of the method, failed attempts

 * The column limit β ≈ 0.69 (α ≈ 0.40) as N′_b → ∞ is the loss bound: Var_π ≤ E_s[(ψ − s)²]/Z ignores that π is
   more concentrated than P_s by the factor ≈ 1/(1 + κ_a Var_s M) (Z ≈ 0.78 there), so the bound overestimates the
   loss by ≈ 1.5 near β = 0.7 while the true gain/loss ratio is ≈ 1.6–2 (r5_proto.py). Capturing this needs a
   distributional (Lindeberg or local limit) comparison of P_s with a Gaussian for smooth test functions
   g(u) = u²e^{−κu²/2}; with it the chain should reach the condensation point of the marks on parts of size 1
   (ρ_up x₁ → 1), β ≈ 1.3–1.6. **GAP** for β beyond 0.69.
 * Cruder variants that failed (prototypes r5_proto2.py, r5_proto3.py): a single exponential majorant with the worst
   slope of log κ on the whole range (loses 2.4γσ), Chernoff tails with the variance at s/2 (useless at 9σ because
   the mark masses have exponential tails of rate s), and the negative-association variance bound of round 4
   (factor 1.5; replaced by the cycle bound V3(b), which is within 1 + O(β) of the true variance:
   V_up/Var = 1.003 at β = 0.14, 1.03 at β = 0.68, r5_proto.py).
 * Column checks beyond j = 100 would need n up to X_j ≈ 11j²; at j = 120 this is 1.5·10⁵ (about 25 min with
   r5_cols.c), beyond the time limit of this round.

## 10. Evidence and replay

Python: python3 -I (numpy, scipy, mpmath, sympy). C: cc.

| file | what | log / output |
|---|---|---|
| r5_lemmas.py | Lemma L1 (ℓ⁗ < 0), Lemma L3 constants b_L, b_D, g₂, U_max | r5_lemmas.log, r5_lemmas.out |
| r5_checks.py | exact checks: Lemma S1; Lemma V3 (mean identity, ā_r ≤ 0, ρ and H bounds, Var ≤ V_up, log-concavity) | r5_checks.log |
| r5_cert.py | Theorem S certificate for one column (Proposition S in scaled form) | r5_cert_N.log |
| r5_columns.py | runs all 21 columns | r5_columns.log, r5_columns.out |
| r5_xj.py | X_j and s_top(j) from the column table | (printed) |
| r5_crosscheck.py | certificate bounds versus exact conditional moments (float, not part of the proof) | r5_crosscheck.log |
| r5_cols.c | Theorem K2 interval column check with column offsets | r5_cols.log, r5_cols.err |
| r5_proto.py, r5_proto2.py, r5_proto3.py | float prototypes (not proofs) | — |

Replay:
```
PY=python3
$PY -I r5_lemmas.py; $PY -I r5_checks.py           # ~1 min each
$PY -I r5_columns.py                                 # ~6 min (332 s), 21 columns, writes r5_columns.out
$PY -I r5_xj.py 10000; $PY -I r5_crosscheck.py
cc -O2 -frounding-math -o r5_cols r5_cols.c -lm && ./r5_cols 111474 100 21 5000 24000   # 632 s, 183 MB
# validation of r5_cols against exact values (scratch directory, delete afterwards):
cc -O2 -o r4_etable r4_etable.c -I/opt/homebrew/include -L/opt/homebrew/lib -lgmp -lm && ./r4_etable 1500 et1500.bin
./r5_cols 1600 100 21 1000 20000 et1500.bin 1500
```

## 11. Handoff

- **Goal.** Prove Conjecture 5(ii) (hence (i)) for all j ≥ 1, n ≥ 2.
- **Assumptions.** Rademacher's series for p(n) (cited, as in rounds 2–4); log-concavity of convolutions of log-concave
  sequences (standard). Floating-point evaluation of explicit bounds with stated safety margins (float64 with
  relative 10⁻¹⁰ on positive sums, sandwich widths for all scaled sums; mpmath for η; directed rounding in r5_cols.c).
- **Result.** New: Theorem S — (ii) for j ≥ 21 and n ≥ X_j + 1, X_j ≤ 30.2j², ≤ 11j² for j ≥ 101, ≤ 6.35j² for j ≥ 5400
  (i.e. α ≲ 0.30–0.40); Theorem K2 — (ii) for 21 ≤ j ≤ 100, 5000 ≤ n ≤ 111474 (no failure). Together: all j ≤ 100.
  Remaining GAP: n ≥ 5000, 101 ≤ j < c(n)n, n ≤ X_j.
- **Failed attempts.** Section 9: loss bound without the curvature reduction (limit β ≈ 0.69); single-slope majorant;
  variance-at-s/2 tails; negative-association variance.
- **Evidence.** This folder; files in Section 10.
- **Replay command.** Section 10.
- **Next test.** (a) Replace Var_π ≤ E_s[·]/Z by a Lindeberg comparison of E_s[g(M)] with a Gaussian of the same mean
  and variance for g(u) = u²e^{−κu²/2} and e^{−κu²/2} (third absolute moments of the cycle masses are explicit); this
  should move β_c to the condensation point. (b) Past condensation, split off the marks on parts of size 1 exactly
  (factor 1/(1 − (1+y)q)) and redo the cycle bounds for parts ≥ 2. (c) Larger T′ tables or a T-type argument for
  j ≥ C√n with C ≈ 10 to close the middle α ∈ [0.4, 10].


## Notes after a second check

* F1 (Theorem T): the lower bound for Z uses the positive part of the bracket.
* F2 (Theorems K, K2): the written skip argument must account for propagation of the interval error.
* F3 (Theorems K, K2): in the subnormal range one product may round the lower copy the wrong way; the
  effect (about 2^-450) is far below the 10^-13 allowance.
* F4 (Lemma V3(c)): one omitted step; the stated eta remains valid.
* F5 (log F): one tail assertion is missing in the text.
* F6 (Theorem S): factors (1 + 3·10⁻³³) are dropped in two places; negligible (see the report).
* Additional check by the second check: an interval column run for j = 101, 5000 <= n <= 113000 has no
  failures; with Theorem S this proves (ii) for j = 101 and every n.
