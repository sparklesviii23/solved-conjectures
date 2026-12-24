# B-BC-3, part (1): the quotients. Conjecture 3.17(1): refutation

**Status (2026-12-23).** All regions are certified. R1 and R2: `qr2_cert.py`. R3: `qcert_R3.log`. R4
(|κ−κ*| ≤ 0.0301): `qcert.py R4only r4seg=…` in four segments, logs `qcert_R4_seg1.log` … `qcert_R4_seg4.log`,
4016 κ-boxes; `qcert_R4_post.py` checks that the boxes cover the whole of R4 without gaps. Constants and the phase
step (A): `qcert.py`, `qgap_cert.py`. Theorem Q and Corollary Q are therefore unconditional.

Correction made while finishing R4: an earlier version of `qcert.py` asserted G_κκ < 0 on all of R4. That is
false (G_κκ ≈ +5.4 at κ = 0.1346), and it is not needed: the Hessian of G is used only on boxes with a pair arc.
Boxes without a pair arc are covered exactly as in R3. The pair-arc boxes form the single interval
κ ∈ [0.157826, 0.171256], which contains κ*, and there G_κκ ≤ −2.525 (`qcert_R4_post.py`).

Log provenance. The four R4 segment logs were written by `qcert.py` before two later edits that change no
certificate logic (the `noR4` flag and a comment). Their segment ends were computed with κ* rounded to double
precision (…4546039923… instead of …4546197424…), which shifts R4 down by 1.6·10⁻¹⁷; `qcert_R4_junctions.log`
(current code, hashes in the log) certifies κ ∈ [0.13462, 0.134645] ∪ [0.19482, 0.194845] across both junctions
with R3, and `qcert_R4_post.py` checks the merged cover against the exact enclosure of κ*. `qcert_R3.log` was rerun
with the current code (hashes in the log); `qcert_R3_oldcode.log` is the earlier run. The principal value |ρ(t_c)|
< 1 used on the pair arc is checked numerically only (|ρ(t_c)| ≈ 0.547 at (c0, κ*)); on the pair arc itself
|ρ| < 1 is certified by `conc_ok`.


Date 2026-12-23. Not peer reviewed. Notation follows `proof_H.md` (the ideal case) and `asymptotics.md`.
S/I_n and S/J_n are the quotients by the edge ideals of the path and the cycle.

## 0. Result

The constants below are certified by `krawczyk.py` (w-plane) and re-derived by `qcert.py` (t-plane):

    c0 = 0.4381986761017090639070927485016132116064…
    κ* = 0.1647308492634546197424…
    F_c = 1.498424113314827935…
    c1^{S/I} = −0.6364949839164659407…,  c1^{S/J} = −0.9948544556571079360…
    δ_Q = c1^{S/I} − c1^{S/J} = 0.35835947174064199533982…
    θ_Q = arg(t_c)/2π = 0.1157879554869142085…

Write h_X(n) = hdepth(X_n).

**Theorem Q.** Let X ∈ {S/I, S/J}.
- (B) For every η > 0 there is N_B(η) such that h_X(n) ≥ ⌊c0 n + c1^X − η⌋ for all n ≥ N_B(η).
- (A) There is N_A such that h_X(n) ≤ ⌊c0 n + c1^X + 0.002⌋ for all n ≥ N_A.

**Corollary Q (refutation of Conjecture 3.17(1)).** Let E_Q(N) = #{n ≤ N : h_{S/I}(n) = h_{S/J}(n)}/N. Then

    0.63963 ≤ liminf E_Q(N) ≤ limsup E_Q(N) ≤ 0.64365 < 2/3.

The limit, if it exists, is therefore not 2/3. Under the same irrationality caveat as proof_H.md, it equals
1 − δ_Q = 0.641640528259358….

The refutation needs only two of the four bounds: (B) for S/I and (A) for S/J. Then every n with
frac(c0 n + c1^{S/I}) ∈ [η, δ_Q − 0.002) has h_{S/I} > h_{S/J}. The other two bounds are used in §7 for B-BC-2.

## 1. Set-up

For k ≤ q, the definition (1.1) gives β^q_k(S/X_n) = Σ_{j≤k} (−1)^{k−j} C(q−j,k−j) i_j(G_X). This equals
γ_k := [t^k] p^X(t), with p^X(t) = (1−t)^q I(G_X; t/(1−t)), now a power series. By the real-root factorisation
of proof_H.md (1.2),

    p^X(t) = (1−t)^{−a} ∏_{l=1}^{D} (1 + x_l t),   a = D − q ≥ 1,   x_l ∈ (−1, 3).                    (1.1)

The Binet identities (1.3) of proof_H.md hold verbatim, with the same exponent
φ(t; c, κ) = log Λ+ − (1−c) log(1−t) − κ log t. For the cycle A_{S/J} = 1; for the path A_{S/I} = A_I.

**Pointwise bound (any t off the cuts, either branch).** Let M(t) = max(|Λ+|, |Λ−|) and
Φ(t) = log M − (1−c) log|1−t| − κ log|t|. Then

    |p^{S/I}(t) t^{−k}| ≤ (n+2) (M/|1−t|) e^{nΦ(t)},   |p^{S/J}(t) t^{−k}| ≤ 2 e^{nΦ(t)}.                  (1.2)

The first follows from (Λ+^{n+2} − Λ−^{n+2})/(Λ+ − Λ−) = Σ_{i=0}^{n+1} Λ+^i Λ−^{n+1−i}. M has the branch-free form

    M² = (|u|/4)(|u| + |v| + √(2(Re(ū v) + |u||v|))),   u = 1−t, v = 1+3t,

which `qlib.py` uses for interval evaluation.

So the circle concavity of proof_H.md is replaced by explicit evaluation of Φ. On the circle |t| = r this is
needed only off small arcs around the saddles, where Φ = Re φ and |ρ| < 1.

**Saddles.** t_r(c,κ) ∈ (0,1) is the real saddle (F(t_r) = 0, F = tφ'), and t_c is the complex saddle. The main
term and the pair term are

    M_k = (2π)^{−1} e^{nφ(t_r)} A_X(t_r) √(2π/(n t_r F'(t_r))) > 0,
    Z_k = (2π)^{−1} e^{nφ(t_c)} A_X(t_c) √(2π/(n t_c F'(t_c))).

At (c0, κ*) we have |t_c| = t_r and Re φ(t_c) = φ(t_r): this is the tangency (§3 of asymptotics.md). The
constant c1^X is defined by 2|Z_k|/M_k = e^{F_c(q − c0 n − c1^X) + o(1)} there.

`qlocal_check.py` compares γ_k/M_k with 1 + 2Re Z_k/M_k at n = 3000 and finds agreement to about 1%, for both
quotients and including the signs. The difference is the O(1/n) real-saddle correction.

## 2. Positivity on a small circle (R1, R2)

**R1 (k ≤ 0.8√n).** B-BC-1 (1.1) gives γ(m,b,k) = Σ_s (−1)^s T_s with m = n − q ≈ 0.562n and b = q+1−k.
For n ≥ 10⁶, T_1/T_0 = ρ_0 ≤ 0.89 and T_{s+1}/T_s ≤ 0.45 for s ≥ 1 (`qr2_cert.py`). So γ ≥ T_0 − T_1 > 0.

For the cycle, γ^J = γ(m,b,k) − γ(m−2,b,k−2) ≥ T_0(1 − ρ_0 − k(k−1)/(m(m−1))) > 0.
k = 0, 1 give γ = 1, m.

**Lemma Q3 (positivity on a small circle).** Let r be the smallest positive root of r p'(r)/p(r) = k, and let

    X = Σ_l x_l r/(1+x_l r)²,   b = X + a r/(1−r)²,   c3 = Σ_l |x_l| r (1+|x_l| r)/(1−|x_l| r)³ + a r(1+r)/(1−r)³.

Assume X > 0. Put ε = 1 and θ₀ = (6ε/c3)^{1/3} ≤ π. If

    e^{−ε} cos ε [√(2π/b) − 2e^{−bθ₀²/2}/(bθ₀)] > 2π e^{−X(1−cos θ₀)},

then γ_k > 0.

*Proof.* Put Ψ(θ) = log p(re^{iθ}) − log p(r) − ikθ. Then Ψ(0) = Ψ'(0) = 0, Ψ''(0) = −b, and |Ψ'''| ≤ c3. So on
|θ| ≤ θ₀ we have Re Ψ ≥ −bθ²/2 − ε and |Im Ψ| ≤ ε.

By (1.1), 2 Re Ψ = f(cos θ) − f(1) + g(cos θ) − g(1), where f = Σ log|1 + x_l t|² is concave and
g = −a log|1−t|² is increasing in cos θ. So Re Ψ ≤ −X(1 − cos θ) for all θ.

Now γ_k = (p(r)r^{−k}/2π) Re ∫ e^Ψ dθ. The arc |θ| ≤ θ₀ gives at least the left side of the criterion (times the
positive factor), and the rest is at most the right side. ∎

**R2 (0.8√n < k ≤ 0.02n).** The cosine sums of proof_H.md give root-sum bounds for X, b and c3: each is
s·(explicit function of r) with s = rn and r ≤ 0.045. Here σ₁(0.045) > 0.02n, so r ≤ 0.045.
`qr2_cert.py` checks the criterion of Lemma Q3 with interval arithmetic for all r ∈ (0, 0.045] and all
s ≥ max(s_min, 10⁶ r) up to s = 10¹², with s_min ≈ 750 coming from k ≥ 0.8√n. Beyond s = 10¹² the log-margin
is A s^{1/3} − ½ log s − B with A > 0, which increases in s.

## 3. Away from the tangency (R3: 0.02n < k ≤ q, |κ−κ*| ≥ 0.0301)

`qcert.py` covers κ ∈ [0.02, κ* − 0.0301] ∪ [κ* + 0.0301, c0 + 3·10⁻⁸] by boxes, uniformly in
c ∈ [c0 ± 3·10⁻⁸]. This range is |q − c0 n| ≤ 3 with n ≥ 10⁸.

On each box, t_r lies in [t_r(c_lo, κ_lo), t_r(c_hi, κ_hi)], because t_r increases in κ and in c
(∂_κF = −1, ∂_cF = −r/(1−r), F' > 0). The two corner roots are enclosed by point Krawczyk tests, and F' > 0 is
certified on the hull, which gives uniqueness.

Contour:
- the main arc |θ| ≤ θ₀ of the circle |t| = t_r(c,κ);
- radial segments at ±θ₀ out to a fixed radius ρ_i (the midpoint of the hull);
- the circle |t| = ρ_i for θ₀ ≤ |θ| ≤ π.

Certified:
- (M) Re(tF'(t)) > 0 and |ρ| < 1 on the main arc, for every radius in the hull. θ₀ is the largest value in
  {0.2, 0.15, 0.1, 0.07, 0.05, 0.035} that works. Just above the Stokes line the main arc must shrink, because
  Re(tF') on |t| = t_r changes sign near θ ≈ 0.2 once κ ≥ 0.124.
- (O) Φ < φ(t_r) on the segments and on the outer circle. The reference value φ(t_r) is taken in centred form.
  On the segments the radial variation is bounded by |∂_ρ Φ| ≤ max_b |F_b(t)|/ρ, where F_b is F for the
  branch b = Λ±.

By (M), Laplace's method on the main arc is uniform on this compact parameter set and gives M_k(1 + O(n^{−1/2})).
By (O) and compactness, Φ ≤ φ(t_r) − σ on the rest of the contour for some σ > 0. Then (1.2) gives
|rest| ≤ (n+2)K e^{n(φ(t_r) − σ)} = o(M_k). Hence γ_k > 0.

Above the Stokes line κ_S = 0.1236 the circle has a second local maximum near the pair angle. It is covered by (O):
for example the margin is −0.0013 at κ = 0.13 and −0.0004 at κ = 0.20. Below κ_S, Φ decreases monotonically in θ
along the circle (asymptotics.md §2).

## 4. Near the tangency (R4: |κ−κ*| ≤ 0.0301)

Contour:
- the circle |t| = t_r for |θ| ≤ θ_j;
- the circle |t| = |t_c| for θ_j ≤ |θ| ≤ π;
- radial segments at ±θ_j.

The angle θ_j = (θ₀ + θ_c,lo − 0.2)/2 (θ_c,lo the lower end of the enclosure of arg t_c) lies between the main arc
|θ| ≤ θ₀ and the pair arc |θ − θ_c| ≤ τ; the code checks θ_c − τ > θ_j for the chosen τ. θ₀ and τ are chosen per box
from {0.2, 0.15, 0.1, 0.07, 0.05, 0.035} and {0.2, 0.15, 0.1, 0.07, 0.05, 0.035, 0.025}. At κ = κ* − 0.03 the radii already differ by
0.036, and there θ_c = 0.49.

`qcert.py` encloses t_r (monotone hull) and t_c (parametric complex Krawczyk), subdividing κ adaptively. It
certifies:
- (M) as in R3;
- Φ < φ(t_r) on the inner arc θ₀ ≤ θ ≤ θ_j, on the segment (radially subdivided), and on the outer circle off
  the pair arc;
- on boxes away from κ* the script first tries Φ < φ(t_r) on the whole outer circle. Such boxes are as safe as
  R3 and need no pair arc; the log counts them as "boxes without pair arc";
- on the other boxes there is a pair arc with Re(tF'(t)) > 0 and |ρ| < 1, so Re φ is concave in θ there. Its
  critical point is θ_c (t_c is a saddle), so its maximum on the arc is Re φ(t_c) = φ(t_r) + G. On the arc Φ
  equals Re φ with the principal branch: the principal branch is continuous there (csq bounds Re √ away from 0)
  and |ρ| ≠ 1, so the principal |ρ| stays < 1, as it is at t_c;
- the Hessian of the saddle gap G = Re φ(t_c) − φ(t_r), on the boxes with a pair arc only (they form one interval
  around κ*, `qcert_R4_post.py`): the script prints bounds G_κκ ≤ −2a' < 0 (a' ≥ 1.26) and |G_cκ|,
  |G_cc| ≤ K. It also checks G = G_κ = 0 at (c0, κ*), and G_c = F_c there.

The formulas are G_κκ = −Re(1/(t_cF'(t_c))) + 1/(t_rF'(t_r)), G_cκ = −Re(1/((1−t_c)F'(t_c))) + 1/((1−t_r)F'(t_r))
and G_cc = −Re(t_c/((1−t_c)²F'(t_c))) + t_r/((1−t_r)²F'(t_r)). They follow from ∂_κ t = 1/F'(t) and
∂_c t = t/((1−t)F'(t)) at both saddles.

**R4a (n^{−2/5} ≤ |κ−κ*| ≤ 0.0301).** The pair arc contributes at most (n+2)K e^{n(φ(t_r) + G)}, with
nG ≤ F_c x + K'(|x|+1) − a' n^{1/5}. That is o(M_k), so γ_k > 0. The bound on nG is Taylor's formula at
(c0, κ*), where G = G_κ = 0 and G_c = F_c, with x = n(c − c0); it uses the Hessian bounds on the segment from κ* to
κ, which lies inside the pair-arc interval [0.157826, 0.171256]. For κ in R4 outside that interval the whole outer
circle satisfies Φ < φ(t_r) and the argument of R3 applies with no pair arc.

**Lemma Q5 (two saddles, local).** On a compact neighbourhood U of (c0, κ*), uniformly for (q/n, k/n) ∈ U:

    γ_k = M_k + 2 Re Z_k + O(n^{−1/2}(M_k + |Z_k|)).

*Proof.* Use the contour above with the radii t_r(q/n, k/n) and |t_c(q/n, k/n)|. Both saddles lie on it.
Apply Laplace's method with a complex phase on the main arc and on the two pair arcs, as in proof_H.md Lemma 5.
The rest of the contour is exponentially smaller by (1.2) and by the certified strict inequalities, which persist
on U by continuity. ∎

**R4b (|κ−κ*| < n^{−2/5}).** Here γ_k ≥ M_k(1 − 2|Z_k|/M_k − o(1)), and 2|Z_k|/M_k = e^{nG + L_X + o(1)}. This
is at most e^{F_c(x − c1^X) + o(1)} ≤ e^{−F_c η + o(1)} < 1 at q = ⌊c0 n + c1^X − η⌋.

R1–R4 cover 0 ≤ k ≤ q. This proves (B). ∎

## 5. One negative coefficient (A)

Take q = ⌈c0 n + c1^X + 0.002⌉, k₀ = ⌊κ* n⌋, k = k₀ + j with 0 ≤ j < L. Lemma Q5 gives

    γ_k/M_k = 1 + 2(|Z_k|/M_k) cos ψ_k + o(1),   with 2|Z_k|/M_k ≥ e^{F_c·0.002 − o(1)}.

Here ψ_k = arg Z_k, and ψ_{k₀+j} = ψ_{k₀} − 2πθ_Q j + o(1), by the envelope identity ∂_κ φ = −log t.
`qgap_cert.py` finds L such that the points {jθ_Q} leave no gap g with e^{F_c·0.002} cos(πg) ≤ 1. So some j has
cos ψ_k ≤ −cos(πg) + o(1), and then γ_k < 0. By downward closure, h_X(n) ≤ q − 1. ∎

## 6. Density (Corollary Q)

Let P_n = c0 n + c1^{S/I}. If frac(P_n) ∈ [η_B, δ_Q − 0.002), then h_{S/I}(n) ≥ ⌊P_n⌋ by (B) and
h_{S/J}(n) ≤ ⌊P_n − δ_Q + 0.002⌋ = ⌊P_n⌋ − 1 by (A). So the two depths differ.

If frac(P_n) ∈ [δ_Q + η_B, 1 − 0.002), both depths equal ⌊P_n⌋. The equidistribution argument of proof_H.md §7
(c0 has no rational approximant with denominator ≤ 10⁶) gives the bounds of Corollary Q as η_B → 0:
1 − δ_Q ∓ 0.002 ∓ 10⁻⁶, that is 0.6396395… and 0.6436415…. Since 0.64365 < 2/3, Conjecture 3.17(1) is false. ∎
(The certified enclosure of c0 contains no rational with denominator below 1.15·10¹⁹, a separate check (not included);
with that, the error term is below 10⁻¹⁹ and the lower bound improves to 0.6396405….)

## 7. Consequence for B-BC-2 (Conjecture 3.16(1),(2)) — see ../B-BC-2/proof_12.md

## 8. What is not proved

- N_A and N_B are not computed. Lemma Q5 and the uniform Laplace step on the main arc use compactness, and the
  certificates assume n ≥ 10⁸ (R3, R4) and n ≥ 10⁶ (R1, R2).
- That the limit exists needs c0 ∉ ℚ and θ_Q ∉ ℚ (or (A) for every η > 0).

## Replay

```
PY=python3
cd state/jobs/bucharest-unsolved/solve/B-BC-3
$PY qcert.py noR4   # R3 certificate and constants (log of the certified run: qcert_R3.log, with code hashes)
$PY qcert.py R4only r4seg=a,b verbose   # R4 on [a, b]; certified runs: qcert_R4_seg1..4.log and
                    # qcert_R4_junctions.log (see verify_quot.sh; about 1.5 h per segment)
$PY qcert_R4_post.py   # R4 coverage with no gap, pair-arc interval, G_kk < 0 there
$PY qr2_cert.py     # R1, R2
$PY qgap_cert.py    # phase selection for (A)
$PY qlocal_check.py 3000   # sanity: two-saddle formula vs exact coefficients
```
