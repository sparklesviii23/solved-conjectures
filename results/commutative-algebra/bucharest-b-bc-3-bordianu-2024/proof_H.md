# B-BC-3: a rigorous form of hypothesis (H) for the ideals; Conjecture 3.17(2) is false

Date 2026-12-23. Not peer reviewed. Notation and background are in `asymptotics.md`. The problem is
Bordianu–Cimpoeaş, arXiv:2411.10844, Conjecture 3.17. I_n and J_n are the edge ideals of the path P_n and the
cycle C_n in S = K[x_1,…,x_n].

## 0. Result

**Theorem 1.** Put c0 = 0.7842408178217176086454608235530786134… and κ* = 0.2395542041624290556…
(the certified tangency point of `krawczyk.py`). Put c1^I = −0.9413065020222698115821…,
c1^J = −1.0959342901129023167254…, and δ_I = c1^I − c1^J = 0.1546277880906325051433806… (all enclosed in
intervals of width < 10⁻²⁰ by `r4_cert.py`). Write h_X(n) = hdepth(X_n) for X ∈ {I, J}.

(B) For every η > 0 there is N_B(η) such that h_X(n) ≥ ⌊c0 n + c1^X − η⌋ for all n ≥ N_B(η) and X ∈ {I, J}.

(A) With η_A = 0.002 there is N_A such that h_X(n) ≤ ⌊c0 n + c1^X + η_A⌋ for all n ≥ N_A and X ∈ {I, J}.
The same holds for every η_A > 0 for which the phase certificate of §6 succeeds. All η_A > 0 work if
θ_I = arg(t_c)/2π is irrational.

**Corollary 2 (refutation of Conjecture 3.17(2)).** Let E(N) = #{n ≤ N : hdepth(I_n) = hdepth(J_n)}/N. Then

    0.84337 ≤ liminf E(N) ≤ limsup E(N) ≤ 0.84738.

In particular the limit, if it exists, is not 5/6 = 0.83333…. If c0 is irrational and θ_I is irrational, then
lim E(N) = 1 − δ_I = 0.8453722119093674948566194….

So the quantity hypothesis (H) of asymptotics.md is meant to control is now controlled rigorously for the ideals:
q*_X(n) − c0 n − c1^X has liminf ≥ 0, and limsup ≤ η_A for every certified η_A.
The quotient part, Conjecture 3.17(1) (2/3), is **not** proved here; see §8.

Quantifiers. N_B(η) and N_A exist but are not computed. Every inequality on which they rest is explicit or
certified, except the local Lemma 5, which uses compactness and continuity. The certificates assume n ≥ 10⁵.

**Weakest refuting statement.** The equality density is at least 5/6 + ε as soon as two things hold for large n,
up to errors a and b with a + b < 1/6 − δ_I = 0.0120:
- h_I ≤ c0 n + c1^I + a, which needs one negative coefficient (part A);
- h_J ≥ c0 n + c1^J − b, which needs all coefficients nonnegative (part B).

The hull argument of §7 also uses the crude bounds h_I ≥ c0 n + c1^I − δ_I − b and h_J ≤ c0 n + c1^J + δ_I + a.
These are again of type B and type A. Part (B) needs the same uniform analysis whatever its precision, so the
proof does both parts in full, for both ideals, with a = η_A = 0.002 and b = η → 0.

## 1. Exact set-up (t-form; checked by `tform_check.py`)

Let m = n − q and assume ⌈n/2⌉ ≤ q ≤ n − 1. Put D = deg I(P_n;u) = ⌊(n+1)/2⌋ (path) and D = ⌊n/2⌋ (cycle).
Define

    p^X(t) := (1−t)^q I(G_X; t/(1−t)),   G_I = P_n, G_J = C_n.

Then, for 0 ≤ k ≤ q,

    β^q_k(X_n) = C(m+k−1, k) − γ^X_k,   γ^X_k := [t^k] p^X(t).                               (1.1)

This is B-BC-1 §1 (with J_n(t) = (1−t)^m p(t)) and the cycle analogue of B-BC-2. `tform_check.py` verifies it
against the definition (1.1) of the paper for 3 ≤ n ≤ 30, every q ∈ [⌈n/2⌉, n−1] and every k ≤ q.

**Real roots.** Put u = −1/(4cos²ψ). Then μ± = e^{±iψ}/(2cos ψ), so

    I(P_n;u) = sin((n+2)ψ) / (sin ψ (2cos ψ)^{n+1})   and   I(C_n;u) = 2cos(nψ)/(2cos ψ)^n.

This gives D distinct negative roots u = −1/(4cos²ψ_l), with ψ_l = lπ/(n+2) for the path and
ψ_l = (2l−1)π/(2n) for the cycle. Hence

    p^X(t) = (1−t)^{q−D} ∏_{l=1}^{D} (1 + x_l t),   x_l = 4cos²ψ_l − 1 ∈ (−1, 3).                 (1.2)

Since q ≥ D, p^X is a real-rooted polynomial of degree ≤ q. `tform_check.py` checks (1.2) to 10⁻³⁰ for n ≤ 40.

**Binet form.** Let Λ± = ((1−t) ± √((1−t)(1+3t)))/2 (principal root) and ρ = Λ−/Λ+. Then, exactly,

    p^I(t) t^{−k} = e^{nφ(t)} A_I(t) (1 − ρ^{n+2}),   p^J(t) t^{−k} = e^{nφ(t)} (1 + ρ^n),
    φ(t) = φ(t; c, κ) = log Λ+(t) − (1−c) log(1−t) − κ log t,   c = q/n, κ = k/n,
    A_I = Λ+² / ((1−t)√((1−t)(1+3t))),   A_J = 1.                                               (1.3)

(This holds for either choice of the square root; it is used only at points where |ρ| < 1.)
The path and the cycle share the exponent φ. They differ only in the O(1) factor A_X.

**Downward closure.** β^{q−1}_k = Σ_{j≤k} β^q_j. So if q is feasible, every q' ≤ q is feasible, and a single
negative β^q_k shows that every q' ≥ q is infeasible.

**Stirling.** With μ = 1−c and nh₀(c,κ) = (m+k)log(m+k) − m log m − k log k, Robbins' bounds give

    C(m+k−1,k) = e^{n h₀} amp₀(c,κ) (2πn)^{−1/2} e^{θ},   amp₀ = √((μ+κ)/(μκ))·μ/(μ+κ),
    −1/(12m) − 1/(12k) < θ < 1/(12(m+k)).                                                       (1.4)

## 2. Concavity on circles (the key structural fact)

**Lemma 3.** Let p(t) = ∏_j(1 + x_j t) with real x_j, let r > 0 and c = cos θ. Then

    f(c) := log|p(r e^{iθ})|² = Σ_j log(1 + x_j² r² + 2 x_j r c)

is concave on [−1, 1], and −f''(c) ≥ Σ_j 4x_j²r²/(1+|x_j| r)⁴. For p^X, the (1−t)-factors alone give
−f'' ≥ M_q := (q−D)·4r²/(1+r)⁴ ≥ n(c − 0.501)·4r²/(1+r)⁴ for n ≥ 500.

*Proof.* Each summand is the logarithm of a positive affine function of c. ∎

**Consequences.**

(i) *Maximum on a circle.* For any c₁ ∈ [−1,1],
max_{[−1,1]} f ≤ f(c₁) + sup_{c∈[−1,1]} [f'(c₁)(c−c₁) − M_q(c−c₁)²/2].
The supremum is at most f'(c₁)²/(2M_q), and equals (min(f'(1),0))²/(2M_q) when c₁ = 1.

(ii) *The saddle is the maximum of its circle.* Let t_c = r e^{iθ_c}, 0 < θ_c < π, be a critical point of
the limit exponent φ. Then the n-scaled part of f'(cos θ_c) vanishes. So
max_{|t|=r} log|p t^{−k}| = n Re φ(t_c) + O(1), with no loss of a √n or of any constant factor in the rate.
This is the rigorous form of the numerical observation in asymptotics.md that the circle through w_c is optimal.

(iii) *Gaussian decay at θ = 0.* If f'(1) ≥ 0, then |p(re^{iθ})| ≤ p(r) e^{−(f'(1)/2)(1−cos θ)}. Hence
(2π)^{−1}∫|p(re^{iθ})| dθ ≤ p(r)·√(π/(4f'(1))), using 1 − cos θ ≥ 2θ²/π².

All bounds on γ_k below come from Cauchy's formula
γ_k = (2π)^{−1} ∫ p(re^{iθ}) (re^{iθ})^{−k} dθ, together with Lemma 3 and (1.3)–(1.4).

## 3. The regions in k for part (B)

Fix η > 0 and q = ⌊c0 n + c1^X − η⌋, so x := q − c0 n ∈ [−2.1, −0.9] and c = q/n ∈ [c0 − 3·10⁻⁵, c0 + 3·10⁻⁵]
for n ≥ 10⁵. We show γ^X_k ≤ C(m+k−1,k) for every 0 ≤ k ≤ q.

| region | range of k | method | certificate |
|---|---|---|---|
| R1 | 0 ≤ k ≤ 0.2√n | alternating single sum | inequality below |
| R2 | 0.2√n < k ≤ 0.006 n | Lemma 3(iii) at r = k/(m+k) | `r2_cert.py` |
| R3 | 0.006 n < k ≤ q, \|κ−κ*\| ≥ 0.03 | Lemma 3(i), exponential margin | `r3_cert.py` |
| R4a | n^{−2/5} ≤ \|κ−κ*\| ≤ 0.03 | Lemma 3(ii) + Hessian of the gap | `r4_cert.py` |
| R4b | \|κ−κ*\| < n^{−2/5} | local saddle asymptotics (Lemma 5) | `r4_cert.py`, compactness |

**R1.** k = 0, 1 give β = 0. For 2 ≤ k ≤ 0.2√n we use B-BC-1 (1.1): γ(m,b,k) = Σ_s (−1)^s T_s with
T_s = C(b+s−1,s)C(m−s,k−2s) and b = q+1−k. For the cycle, γ^J = γ(m,b,k) − γ(m−2,b,k−2) for k ≤ 2m−1
(`tform_check.py`, part 3).

As in B-BC-1 §3a, T_{s+1}/T_s ≤ (b+1)(k−2)(k−3)/((2m−k)(m−k+2)) for s ≥ 1. For n ≥ 10⁵ this is at most
(0.7843n+4)(0.04n)/((0.4307n)(0.2150n)) < 0.34. So (T_s)_{s≥1} decreases and γ(m,b,k) ≤ T_0 = C(m,k) ≤ C(m+k−1,k).

For the cycle also T'_1/T'_0 = b k'(k'−1)/(m'(m'−k'+1)) ≤ 0.0314n²/(0.0463n²) < 1, with m' = m−2 and k' = k−2.
So γ(m−2,b,k−2) ≥ T'_0 − T'_1 ≥ 0, hence γ^J ≤ γ(m,b,k) ≤ C(m+k−1,k).

**R2.** Take r = k/(m+k) ≤ 0.02706. By (1.2), f'(1) = Σ 2x r/(1+xr)² over all linear factors. For y = xr ≥ 0 we
have 2y/(1+y)² ≥ 2y − 4y². For −r ≤ y < 0 we have 2y/(1+y)² ≥ 2y − 4y² − 7.1r³. The cosine sums are exact
geometric sums, valid for every n:
- path, l ≤ D = ⌊(n+1)/2⌋: Σ cos(2πl/(n+2)) = 0 (n even) or −½ (n odd), and Σ cos(4πl/(n+2)) = −1 (n even) or −½ (n odd);
- cycle, l ≤ D = ⌊n/2⌋: Σ cos((2l−1)π/n) = 0 (n even) or ½ (n odd), and Σ cos(2(2l−1)π/n) = 0 (n even) or −½ (n odd).

They give Σx ≥ m−1 and Σx² ≤ n+q+4. Hence

    f'(1) ≥ 2r(m−1) − 4r²(n+q+4) − 7.1 q r³ = 2rm(1 − ε_f).

Also |Λ−(r)| ≤ r and Λ+(r) ≥ 1−r, and log Λ+(r) ≤ −r² + 2r³ on [0, 1/20]: this follows from
(1+r−2r²+4r³)² − (1−r)(1+3r) = r³(4 + 12r − 16r² + 16r³) > 0. So

    (1−r)^m p^X(r) ≤ e^{−n r²(1−2r)} (1−r)^{−3/2} (1 + (r/(1−r))^n).

Lemma 3(iii), Cauchy at radius r, and (1.4) then give

    log(γ_k / C(m+k−1,k)) ≤ −n r²(1−2r) + log(π/2) − (5/2)log(1−r) − ½log(1−ε_f) + 1/(12m) + 1/(12k) + tiny.

`r2_cert.py` checks the following with interval arithmetic: the right side is ≤ −0.3639 for every r ∈ (0, 0.02706]
and every n ≥ 10⁵, using n r² ≥ max(0.854, 10⁵ r²) (from k ≥ 0.2√n). It also checks the polynomial fact. Its
cosine-sum loop (n ≤ 3000) is only a numerical sanity check of the closed forms above; the proof uses the closed forms.

**R3.** Each box [κ_i, κ_{i+1}] gets a fixed point t₁ = r_i e^{iθ_i}. At fixed t₁, Re φ is affine in (c, κ),
and so is X := ∂_{cos θ} Re φ = Im(t₁φ'(t₁))/sin θ_i. By Lemma 3(i) and (1.3),

    log(|γ_k|/C) ≤ n·ϱ₃(c,κ) + O(1) + ½ log n,   ϱ₃ = Re φ(t₁) + X_eff²/μ̃ − h₀(c,κ),

with μ̃ = (c−0.501)·4r²/(1+r)⁴, X_eff = X (or min(X,0) when θ_i = 0). The O(1) collects log|A_X(t₁)|,
log(1+|ρ(t₁)|^N) and the n-independent part of f'(c₁).

ϱ₃ is convex in (c, κ): an affine function, plus (affine)²/affine, minus the concave h₀. So its maximum over a
box is at a corner. `r3_cert.py` checks the 4 corners of 77 boxes, which cover κ ∈ [0.006, κ*−0.03] ∪
[κ*+0.03, c0+3·10⁻⁵], for c ∈ [c0 ± 3·10⁻⁵]. It finds ϱ₃ ≤ −4.77·10⁻⁴ and |ρ(t₁)| ≤ 0.616 < 1 at all box
points. Hence |γ_k|/C ≤ K√n e^{−4.77·10⁻⁴ n} → 0. The same rates serve the path and the cycle.

**R4a.** Let t_c(c,κ) be the complex saddle (tφ'(t) = 0) and G(c,κ) := Re φ(t_c) − h₀ the saddle gap.
`r4_cert.py` encloses t_c by a parametric complex Krawczyk test on 400 sub-boxes covering
|κ−κ*| ≤ 0.0301, |c−c0| ≤ 3·10⁻⁵ (this overlaps the R3 boxes, which stop at |κ−κ*| = 0.03). On this region it proves:
- G_κκ ≤ −1.0250, so a' = 0.512;
- G_cκ ∈ [3.28, 3.67] and G_cc ∈ [2.41, 2.59];
- |ρ(t_c)| ≤ 0.452, Im t_c > 0, and Re(t_c² φ''(t_c)) ≥ 0.2388.

The formulas are G_κκ = −Re(1/(tF')) + 1/κ − 1/(μ+κ), G_cκ = −Re(1/((1−t)F')) + 1/(μ+κ) and
G_cc = −Re(t/((1−t)²F')) + 1/μ − 1/(μ+κ), with F(t) = tφ'(t). They come from ∂_κ t_c = 1/(tφ'') and
∂_c t_c = 1/((1−t)φ'').

At the tangency point, G = 0 and G_κ = 0 (certified to 10⁻²⁹), and G_c = F_c = 0.9126308697…. Taylor's formula on
the convex region gives

    n G(q/n, k/n) ≤ F_c x + 1.3 x²/n + 3.7|x||κ−κ*| − 0.512 n (κ−κ*)².

By Lemma 3(ii), |γ_k|/C ≤ K√n e^{nG}. For |κ−κ*| ≥ n^{−2/5} the exponent is ≤ 3F_c + 0.4 − 0.512 n^{1/5} → −∞.

**R4b.** Here (q/n, k/n) → (c0, κ*), and Lemma 5 gives |γ_k| ≤ 2|Z_k|(1 + Kn^{−1/2}). By (1.4),

    2|Z_k| / C(m+k−1,k) = exp(nG + L_X(c,κ)) (1 + O(1/n)),   L_X = log(2|A_X(t_c)| / (√|t_c²φ''(t_c)| amp₀)).

L_X is continuous and equals −F_c c1^X at (c0, κ*); this is the definition of c1^X. The R4a bound gives
nG ≤ F_c x + o(1). So 2|Z_k|/C ≤ e^{F_c(x − c1^X) + o(1)} ≤ e^{−F_c η + o(1)} < 1 for large n.

Regions R1–R4 cover 0 ≤ k ≤ q, so q is feasible: h_X(n) ≥ ⌊c0 n + c1^X − η⌋. This proves (B). ∎

## 4. The local lemma

**Lemma 5.** Let U be a compact neighbourhood of (c0, κ*) inside the R4 region. There are K and n₁ such that,
for integers n ≥ n₁ and q, k with (c,κ) = (q/n, k/n) ∈ U,

    | γ^X_k − 2 Re Z^X_k | ≤ K n^{−1/2} |Z^X_k|,   Z^X_k = (2π)^{−1} e^{nφ(t_c)} A_X(t_c) √(2π / (n t_c² φ''(t_c))),

with the principal square root. Note Re(t_c²φ''(t_c)) > 0.

*Proof.* Use Cauchy's formula on |t| = r := |t_c(c,κ)|. On U, t_c is analytic: it is a simple root, since
t_c²φ'' = t_cF'(t_c) ≠ 0. Also θ_c = arg t_c lies in a compact subset of (0, π), and |ρ(t_c)| ≤ 0.452.

Fix τ > 0 so small that on the arcs |θ ∓ θ_c| ≤ τ the following hold for all of U: |ρ| ≤ ρ̄ < 1; Λ+, 1−t and
1+3t do not vanish; Re ψ''(θ) ≤ −0.2, where ψ(θ) = φ(re^{iθ}); and the third derivative of ψ and the first
derivative of B = A_X(1 ∓ ρ^N) are bounded by a constant M.

ψ'(θ_c) = i t_c φ'(t_c) = 0 and ψ''(θ_c) = −t_c²φ''(t_c). Taylor's formula and the standard Laplace estimate for a
complex phase with negative definite real part give

    ∫_{|s|≤τ} e^{nψ(θ_c+s)} B(θ_c+s) ds = e^{nψ(θ_c)} B(θ_c) √(2π/(−nψ''(θ_c))) (1 + O(n^{−1/2})),
    B(θ_c) = A_X(t_c)(1 + O(ρ̄^N)),

uniformly on U. The conjugate arc gives the complex conjugate.

Off the arcs, |cos θ − cos θ_c| ≥ ν(τ) > 0. Lemma 3 with c₁ = cos θ_c (where f'(c₁) = O(1)) gives
|p(re^{iθ})r^{−k}| ≤ |e^{nφ(t_c)}| e^{O(1) − nν² μ̃/4}, which is exponentially smaller than |Z|. ∎

`local_check.py` compares 2Re Z_k/C with the exact γ_k/C at n = 3000, q = round(c0 n + c1), and the 7 values of
k nearest κ*n. Agreement is to about 2·10⁻⁴ for both the path and the cycle, including the signs.

## 5. Part (A): one negative coefficient

Let q = ⌈c0 n + c1^X + η_A⌉, so x ≥ c1^X + η_A. Let k₀ = ⌊κ* n⌋ and k = k₀ + j with 0 ≤ j < L = 71.
By Lemma 5, β^q_k = C − γ_k ≤ C − 2|Z_k| cos ψ_k + K n^{−1/2}|Z_k|, where ψ_k = arg Z_k.
Also 2|Z_k|/C ≥ e^{F_c η_A − o(1)}, by the same expansion as R4b used from below: G(c, κ* + j/n) ≥
F_c(c−c0) − O(L²/n²), since G_κ(c, κ*) = O(c−c0).

**Phase.** ψ_k = n Im φ(t_c(c,κ); c, κ) + arg A_X(t_c) − ½ arg(t_c²φ''(t_c)). By the envelope identity
d/dκ φ(t_c(κ); κ) = ∂_κ φ = −log t_c, we get ψ_{k₀+j} = ψ_{k₀} − 2πθ_I j + O(L²/n).

The L = 71 points {jθ_I mod 1} leave no gap longer than g = 0.014634 (`gap_cert.py`, with ordering certified from
the 40-digit enclosure of θ_I). So some j < L has cos ψ_k ≥ cos(πg) − o(1). Then

    β^q_k / C ≤ 1 − e^{F_c η_A}cos(πg) + o(1) ≤ −0.00077 + o(1) < 0.

The constant is certified: e^{F_c η_A}cos(πg) − 1 ≥ 7.68·10⁻⁴. So q is infeasible, and by downward closure
h_X(n) ≤ q − 1 ≤ ⌊c0 n + c1^X + η_A⌋. ∎

## 6. Constants (certified)

From `krawczyk.py` (w-plane; it writes its certified enclosures to `krawczyk_ideal.txt`) and `r4_cert.py` (t-plane,
independent formulas, same values). `r4_cert.py` and `gap_cert.py` assert that their hard-coded intervals contain
the `krawczyk.py` enclosures:

    c0  ∈ [0.784240817821717608645460823553078613435913, …613436143]
    F_c = 0.9126308697426004402502917…,  c1^I = −0.9413065020222698115821049…,  c1^J = −1.095934290112902316725485…
    δ_I = 0.1546277880906325051433806…,  1 − δ_I = 0.8453722119093674948566194…
    θ_I = 0.2676422779842662125430741…

`ratcheck.py` shows that the enclosures of c0 and θ_I contain no rational with denominator ≤ 10⁶.

## 7. Density (proof of Corollary 2)

Let P_n = c0 n + c1^I, so c0 n + c1^J = P_n − δ_I. By Theorem 1, for large n each h_X lies between
⌊· − η_B⌋ and ⌊· + η_A⌋, where η_B > 0 is arbitrary.

If frac(P_n) ∈ [δ_I + η_B, 1 − η_A), then h_I = h_J = ⌊P_n⌋. If frac(P_n) ∈ [η_B, δ_I − η_A), then
h_I = ⌊P_n⌋ > h_J.

If c0 is irrational, frac(P_n) is equidistributed (Weyl). If c0 = p/r, then r > 10⁶, and the n with frac(P_n)
in an interval of length ℓ have upper and lower density within 1/r of ℓ. Hence

    1 − δ_I − η_A − η_B − 10⁻⁶ ≤ liminf E(N) ≤ limsup E(N) ≤ 1 − δ_I + η_A + η_B + 10⁻⁶.

Let η_B → 0 and take η_A = 0.002: 0.84337 ≤ liminf ≤ limsup ≤ 0.84738. Since 5/6 = 0.83333, the second
assertion of Conjecture 3.17 is false. ∎

This agrees with the data: the observed density is 0.8520 on [1000, 3019], and the exception structure of
asymptotics.md §6 accounts for the gap. The proof uses none of the data.

## 8. What is not proved

* **Quotients (Conjecture 3.17(1), 2/3).** For q < n/2 the factor (1−t)^{q−D} in (1.2) has a negative exponent.
  Then log|p| is concave plus convex in cos θ, and Lemma 3 fails. A real saddle competes with the pair, and the
  pair is invisible below the Stokes line κ_S.

  The weakest refuting statement there is one-sided twice:
  - h_{S/I} ≥ c0 n + c1^{S/I} − a for all large n, which needs nonnegativity of all coefficients;
  - h_{S/J} ≤ c0 n + c1^{S/J} + b for all large n, which needs one negative coefficient;
  - with a + b < δ_Q − 1/3 = 0.0250.

  Then the inequality density is ≥ δ_Q − a − b > 1/3, and the equality density is < 2/3. Neither bound is proved
  here, so part (1) stays conditional on (H) as in asymptotics.md.
* **Effective N.** N_A and N_B are not computed: Lemma 5's constants come from compactness. The certificates
  (R2, R3, R4a) are explicit for n ≥ 10⁵, apart from the bounded O(1) terms. These are finitely many explicit
  continuous functions on compact sets, but their numeric values were not tabulated.
* **Exact limit.** That lim E(N) exists and equals 1 − δ_I needs c0 ∉ ℚ and θ_I ∉ ℚ, or (A) for every η_A > 0.
  Neither is proved. Corollary 2 does not need them.
* Standard facts used: Robbins' Stirling bounds; Cauchy's formula; the Laplace method with explicit Taylor
  remainders; Weyl equidistribution; three-gap ordering; and the correctness of mpmath interval arithmetic.

## Replay

```
PY=python3
cd state/jobs/bucharest-unsolved/solve/B-BC-3
PY=$PY sh verify_H.sh     # tform_check, krawczyk, ratcheck, r2/r3/r4 certificates, gap_cert, local_check (~2 min)
```

Files: `tlib.py` (shared t-plane functions), `tform_check.py`, `r2_cert.py`, `r3_cert.py` (writes `r3_boxes.txt`),
`r4_cert.py` (writes `r4_consts.txt`), `gap_cert.py`, `local_check.py`, `verify_H.sh`.
