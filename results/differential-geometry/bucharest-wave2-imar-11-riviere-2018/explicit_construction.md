# WAVE2_IMAR-11: explicit construction (no Whitney extension)

Replay (about 50 s, 1 core): `sh run_all.sh`
(Python: `python -I`, numpy 2.5.5.) Logs are in `logs/`.

Files:
- `cantor_bump.py`: the function F, its exact gradient and Hessian, and the analytic bounds.
- `check_F.py M p q KMAX`: task 2 (λ = p/q).
- `check_body.py M p q L`: tasks 3 and 4.
- `run_all.sh`: runs both cases (M=3, λ=1/4) and (M=10, λ=1/11).

Target statement (arXiv:1804.07015, Remark 4): "in the case d = 2, dim_P L(K) cannot exceed 3/4 for any K ∈ K".
Here E = R^{d+1}, so d = 2 means convex bodies in R^3. L(K) is the set of lengths of double normals.

Result: for every integer M ≥ 2 and every 0 < λ < 1/M there is an explicit centrally symmetric convex body
K ⊂ R^3 with dim_P L(K) ≥ dim_H L(K) ≥ log M / log(1/λ). The case M = 3, λ = 1/4 already gives
log 3 / log 4 = 0.7925 > 3/4. The case M = 10, λ = 1/11 gives 0.9603. Every numerical check passes.

## 1. The function F

**Cantor dust.** Fix M ≥ 2, 0 < λ < 1/M (so λ < 1/2), N = M². Q_∅ = [0,1]². A stage-(k−1) square with lower-left
corner C and side s = λ^{k−1} has the N children with corners C + (s/M)(i, j), i, j ∈ {0,…,M−1}, side sλ = λ^k,
label a = i + M j ∈ {0,…,N−1}. E = ∩_k E_k, where E_k is the union of the stage-k squares. A point e ∈ E has digits
a_1, a_2, …, and f(e) = Σ_{k≥1} a_k λ^{2k}.

**Constants.** g_k = λ^{k−1}(1/M − λ). Siblings are at sup-norm distance exactly g_k. We take
r₂ = 0.45, r₁ = r₂/2 = 0.225, and w_k = (r₂ − r₁) g_k.

**Smooth step.** S(t) = 1/(1 + exp(1/t − 1/(1−t))) for 0 < t < 1. S = 0 for t ≤ 0 and S = 1 for t ≥ 1.
S is C^∞. We use S₁ = max|S'| = 2 (attained at t = 1/2, where S' = (1/4)·8) and S₂ = max|S''| ≈ 9.84104.
S₂ was found numerically on a 2·10⁶-point grid; any larger upper bound works equally well below.

**Plateau.** For an interval [α, β] at stage k:
p(t) = S((t − α + r₂g_k)/w_k) · S((β + r₂g_k − t)/w_k).
So p = 1 on [α − r₁g_k, β + r₁g_k], p = 0 off (α − r₂g_k, β + r₂g_k), and 0 ≤ p ≤ 1.
The two arguments sum to (λ^k + 2r₂g_k)/w_k > 4. So at most one factor is non-constant at any t.
Hence |p'| ≤ S₁/w_k and |p''| ≤ S₂/w_k².

**Bump.** For Q = [c₁, c₁+λ^k] × [c₂, c₂+λ^k]: β_Q(x) = p_{[c₁,c₁+λ^k]}(x₁) · p_{[c₂,c₂+λ^k]}(x₂).
Write Q^{+r} for the closed sup-norm r-neighbourhood of Q. Then β_Q = 1 on Q^{+r₁g_k} and supp β_Q = Q^{+r₂g_k}.

**Definition.**

    F(x) = Σ_{k≥1} F^{(k)}(x),   F^{(k)}(x) = Σ_{Q stage k} a(Q) λ^{2k} β_Q(x).

**Lemma 1 (geometry).**
(a) Distinct stage-k squares are at sup-distance ≥ g_k. For siblings the distance is exactly λ^{k−1}/M − λ^k = g_k.
For non-siblings use induction: they lie in distinct stage-(k−1) squares, which are at distance ≥ g_{k−1} > g_k.
Since 2r₂ = 0.9 < 1, the supports of distinct stage-k bumps are at distance ≥ 0.1 g_k.
(b) Let Q' ⊂ Q be a stage-j descendant of a stage-k square Q (j > k). Then supp β_{Q'} ⊂ Q^{+r₂g_j} ⊂ Q^{+r₂λg_k}.
Also r₂λ < r₁, because λ < 1/2. So supp β_{Q'} lies inside the plateau interior of Q, at distance ≥ (r₁ − r₂λ)g_k > 0
from its edge. In particular supp β_{Q'} ⊂ supp β_Q.
(c) Let T_Q = Q^{+r₂g_k} \ int Q^{+r₁g_k} be the transition set of Q. Away from T_Q, β_Q is locally constant (1 or 0).
The sets T_Q, over all squares of all stages, are pairwise disjoint. On a neighbourhood of T_Q every other β_{Q'} is
locally constant. Proof, by cases on Q':
- Q' at the same stage: use (a).
- Q' an ancestor of Q: T_Q ⊂ supp β_Q, which lies in the plateau interior of Q' by (b).
- Q' a descendant of Q: supp β_{Q'} is at positive distance from T_Q by (b).
- Any other Q': the two squares have distinct ancestors at the stage min(j,k), and those ancestors' supports are
  disjoint by (a). By (b) each support contains the support of its descendant.

**Theorem 1.** F ∈ C^{1,1}(R²) and F ∈ C^∞(R² \ E). F = f and ∇F = 0 on E. For every x off E and every truncation
F_K = Σ_{k≤K} F^{(k)}:

    ‖D²F_K(x)‖_op ≤ B_F := (N−1) λ² (S₂ + S₁²) / ((r₂−r₁)² (1/M − λ)²),

and ∇F is B_F-Lipschitz. Also 0 ≤ F ≤ f_max := (N−1)λ²/(1−λ²) and
|∇F| ≤ G₁ := √2 S₁ (N−1)λ² / ((r₂−r₁)(1/M−λ)).

Proof.
1. By (a), at most one stage-k bump is non-zero at any x. So |F^{(k)}| ≤ (N−1)λ^{2k} and
   |∇F^{(k)}| ≤ (N−1)λ^{2k}√2 S₁/w_k = O(λ^{k+1}). Both series converge uniformly, so F ∈ C¹ and ∇F = Σ∇F^{(k)}.
   The bound G₁ is the k = 1 term, which is the largest, and the only non-zero gradient term at x (step 4).
2. Smoothness off E. Let x ∉ E. Then x ∉ E_k for some k, and δ := dist_∞(x, E_k) > 0.
   Stage-j supports lie within r₂g_j of E_j ⊂ E_k. Once r₂g_j < δ/2, they miss B_∞(x, δ/2).
   So only finitely many terms are non-zero near x, and F is C^∞ near x.
3. Values on E. Let e ∈ E with stage-k squares Q_k(e) ∋ e. For each k, β_{Q_k(e)} = 1 on a neighbourhood of e,
   because e ∈ Q_k ⊂ int Q_k^{+r₁g_k}. The other stage-k bumps vanish near e by (a). So every F^{(k)} is constant,
   equal to a_k λ^{2k}, near e. By step 1, F(e) = f(e) and ∇F(e) = Σ_k ∇F^{(k)}(e) = 0.
4. Hessian. F_K is C^∞. A bump has non-zero derivatives only on its transition set. By (c), at each x at most one
   term of F_K has non-zero first or second derivatives. For that term (stage k, label a ≤ N−1):
   D²β_Q = [[p₁''p₂, p₁'p₂'], [p₁'p₂', p₁p₂'']], so ‖D²β_Q‖ ≤ (S₂ + S₁²)/w_k².
   Hence ‖D²F_K‖ ≤ (N−1)λ^{2k}(S₂+S₁²)/w_k² = B_F. The powers λ^{2k}/λ^{2(k−1)} cancel, so the bound is the same at
   every stage. Thus ∇F_K is B_F-Lipschitz on the convex set R². Since ∇F_K → ∇F uniformly, ∇F is B_F-Lipschitz. ∎

No Whitney extension and no extra cutoff is needed. F is supported in [−r₂g₁, 1+r₂g₁]².

Values:
- M = 3, λ = 1/4: B_F = 19 685, G₁ = 75.42, f_max = 0.5333.
- M = 10, λ = 1/11: B_F = 2.7067·10⁶, G₁ = 1131.4, f_max = 0.825.

## 2. The body

Chart: central projection v = (z₁, z₂)/z₃ on z₃ > 0, and x = c + v/ρ with c = (1/2, 1/2) and ρ = 1.
On supp F(c + v/ρ) we have |v|² ≤ V₂ := 2ρ²(1/2 + r₂g₁)², which is ≈ 0.578 for M=3 and 0.508 for M=10.

    G(z) = |z| · F(c + (z₁,z₂)/(ρ z₃))   (z₃ > 0),   G(z) = G(−z)  (z₃ < 0),   G = 0 near z₃ = 0,
    h(z) = R|z| + ε G(z),   i.e. on S²:  g(u) = h(u) = R + ε F(φ(u)),  g(−u) = g(u).

(G vanishes on the cone |v|² > V₂, so the cap and the antipodal cap do not interact.)

Write J = ∂v/∂z = (1/z₃)[I₂ | −v]. Then at unit z:

    ∇G = F·u + Jᵀ∇F/ρ
    D²G = F (I − uuᵀ) + u (Jᵀ∇F/ρ)ᵀ + (Jᵀ∇F/ρ) uᵀ + Jᵀ (D²F/ρ²) J + Σ_i (∂_iF/ρ) D²v_i,

with ∂²v_i/∂z_i∂z₃ = −1/z₃² and ∂²v_i/∂z₃² = 2v_i/z₃². At unit z, ‖J‖ = 1 + |v|² and
Σ‖D²v_i‖_F² ≤ 4(1+|v|²)³. Hence

    ‖D²G‖ ≤ B_G := f_max + 2(1+V₂)G₁/ρ + (1+V₂)² B_F/ρ² + 2(1+V₂)^{3/2} G₁/ρ.

**Theorem 2.** Let 0 < ε < R/B_G. Then h is the support function of a centrally symmetric convex body K with
B(0,R) ⊂ K ⊂ B(0, R + εf_max), and L(K) ⊇ 2R + 2ε f(E).

Proof.
1. Convexity. Let h_K = R|z| + εG_K, built from F_K. It is C^∞ on R³\0 and 1-homogeneous, so D²h_K(z) z = 0.
   On u^⊥ it satisfies D²h_K ≥ (R − εB_G) I > 0, with B_G uniform in K by Theorem 1. So h_K is convex along every
   segment that avoids 0. On lines through 0, h_K(tz) = |t| h_K(±z), which is convex. By continuity h_K is
   midpoint-convex on R³, hence convex. Then h = lim h_K (uniform on compacts) is convex and 1-homogeneous, so
   h = h_K for K = {x : ⟨x,z⟩ ≤ h(z) ∀z}. K is symmetric because h is even. From 0 ≤ G ≤ f_max|z| we get the two
   balls. No a.e.-Hessian or mollification argument is needed.
2. Contact points. h ∈ C¹(R³\0), so the face of K with outer normal u is the single point ∇h(u). Since h is even,
   ∇h(−u) = −∇h(u).
3. Double normals. Let e ∈ E and u = (v,1)/|(v,1)| with v = ρ(e − c). Then ∇F(e) = 0 gives ∇h(u) = (R + εf(e))u.
   So x = ∇h(u) and y = ∇h(−u) satisfy x − y = 2(R + εf(e))u. The chord xy is orthogonal to the supporting planes
   at x and y, so it is a double normal of length 2R + 2εf(e). ∎

**Dimension.** f(E) = {Σ a_k ρ^k : a_k ∈ {0,…,N−1}} with ρ = λ². It is the attractor of t ↦ ρ(t + a).
The images of the hull [0, T], T = (N−1)ρ/(1−ρ), are disjoint because Nρ = (Mλ)² < 1.
So dim_H = dim_P = dim_B = log N / log(1/ρ) = log M / log(1/λ). Packing dimension is monotone, so
dim_P L(K) ≥ log M / log(1/λ).

Explicit instances, with R = 1 and ε = 0.99/B_G:
- M = 3, λ = 1/4: B_G = 49 543, ε = 1.998·10⁻⁵, dim = 0.79248 > 3/4.
- M = 10, λ = 1/11: B_G = 6.1646·10⁶, ε = 1.606·10⁻⁷, dim = 0.96025.

## 3. Numerical checks (all pass; logs in `logs/`)

### check_F (task 2)

| check | M=3, λ=1/4 | M=10, λ=1/11 |
|---|---|---|
| [0] brute force over all squares (stages ≤3 / ≤2) vs tree evaluator | discrepancy 0; ≤1 transition term and ≤1 support per stage at any point | same |
| [1] FD check of ∇F, D²F (relative) | 9e-8, 4e-7 | 5e-7, 4e-7 |
| [2a] uniform 1200² grid, sup‖D²F_K‖, K=1..8 | 14 367.4 for every K | 1.8434e6 (K=1), then 1.9022e6 (K≥2) |
| [2b] zoomed grids, sup‖D²F‖ on stage-k transitions | stages 1–10: 14 348, spread 2.5e-10 | stages 1–8: 1.95945e6, spread 2.2e-7 |
| analytic B_F | 19 685 (ratio 0.73) | 2.7067e6 (ratio 0.72) |
| [3] Cantor points: max \|F−f\|, \|∇F\|, \|D²F\| | 0, 0, 0 | 0, 0, 0 |
| [4] sup \|∇F(e+d)\|/\|d\|, all scales to λ¹¹ | 1.85e3 ≤ B_F | 2.56e5 ≤ B_F |
| [4] Lipschitz quotient of ∇F | 1.40e4 ≤ B_F | 1.88e6 ≤ B_F |

### check_body (tasks 3–4)

| check | M=3, λ=1/4, L=6 | M=10, λ=1/11, L=3 |
|---|---|---|
| [5] FD of ∇h, D²h (relative) | 6e-9, 1.6e-6 | 1.1e-7, 7.5e-7 |
| [6] min eigenvalue of ∇²_S g + g I | 0.506 over 3.5M directions | 0.377 over 2.9M directions |
| [6] measured sup ‖D²G\|_{u⊥}‖ | 24 937 (B_G 49 543) | 3.879e6 (B_G 6.165e6) |
| [6] control: ε = 1.5R/measured | min eigenvalue −0.49 (fails, as expected) | −0.50 |
| [7] min [h(u) − ⟨∇h(w),u⟩]/\|u−w\|², pairs at all scales | 0.351 > 0 | 0.278 > 0 |
| [8] Cantor directions (all N^L corner points) | 531 441 | 10⁶ |
| [8] max \|(x−y)×u\|/\|x−y\| | 1.2e-16 | 1.6e-16 |
| [8] max \|\|x−y\| − (2R+2εf)\| | 8.9e-16 | 8.9e-16 |
| [8] 200 000 generic Cantor points (all digits non-zero) | cross 1.2e-16, length error 8.9e-16 | same |
| [8] control: mid-transition directions, cross product per stage | 1.5e-4 … 3.2e-11 (non-zero) | 1.6e-6 … 6.6e-15 (non-zero) |
| [8] brute-force argmax of ⟨z,u⟩ over 40 401 boundary points ∇h(w) | equals ∇h(u) | equals ∇h(u) |
| [8] \|w(u_d) − w(u)\|/d², d = 1e-2…1e-8 | ≤ 2.3e-2 (Taylor bound 0.99) | ≤ 2.7e-3 (0.99) |
| [9] least-squares box-dimension slope | 0.7955 (target 0.79248) | 0.9615 (target 0.96025) |
| [9] slopes over full periods δ → ρδ | 0.7925–0.7985 | 0.9615 |

In [9] the lengths come from the body (|x−y|) and are normalised as (|x−y| − 2R)/(2ε). The normalisation error is
1.9e-11 (M=3) and 2.5e-9 (M=10), far below the finest scale used. The finest scale δ = Tρ^L is excluded from the fit,
because the finite truncated set saturates there.

## 4. Remarks and problems found

1. **Corner points are trivially critical.** At E-corner points, and at any point of E once F is truncated at a finite
   K, F_K is locally constant. So the exact zeros in [3] and [8] check the formulas, not the limit. The non-trivial
   content is that the limit F has ∇F = 0 on E with a C^{1,1} bound that does not depend on K. That rests on the proof
   (Theorem 1). Numerically it rests on:
   - [2b]: the Hessian sup is identical at every stage, relative spread ≤ 2.5e-7;
   - [4]: |∇F(e+d)| ≤ B_F|d| at generic points of E, down to |d| ~ λ¹¹;
   - the geodesic test: |w(u_d) − w(u)| = O(d²) at generic Cantor directions.
2. **Weak test.** The brute-force support test samples the grid point w = u itself. It only shows that no other
   sampled boundary point beats ∇h(u). Convexity is carried by [6] and [7].
3. **Chart.** I used the central projection instead of the orthogonal projection in notes.md. Any smooth chart works,
   and the formulas are cleaner this way.
4. **Constants.** The constants are large: B_F ∝ (1/M − λ)^{−2} and ε ~ 1/B_G. This is harmless, but the length set
   lives in a band of width ~2εf_max ≈ 2·10⁻⁵ (M=3) or 2.6·10⁻⁷ (M=10). As λ → 1/M the bound blows up. This matches
   Theorem A of the paper ([19]: L(K) has measure 0 for d ≤ 2): the construction gives dimensions arbitrarily close
   to 1, but never 1.
5. **S₂ is numerical.** S₂ ≈ 9.841 came from a fine grid, not interval arithmetic. The proof only needs some finite
   upper bound. For example, S₂ ≤ 10 raises B_F and B_G by about 1.2%. That is more than the 1% margin in
   ε = 0.99/B_G, so a rigorous version should either take ε = 0.95/B_G or certify max|S''| with a short
   interval-arithmetic check. The measured Hessian is only 50–63% of B_G, so the numerical convexity margin is large.
6. **Bugs in my scripts, now fixed.** The first draft of check_body.py had the wrong ∂²v_i/∂z₃² (2v_i/z₃³ instead of
   2v_i/z₃²). The FD test caught it: it showed up as a non-zero radial Hessian. Early FD and support tests also used
   steps below rounding. None of this affects the construction.
7. **Unjustified remark in notes.md.** Its last paragraph says the "general sharp bound min(1, d/2)" follows from
   Lemma 7. That is not justified by Lemma 7 alone: it would also need dim_P N(K) ≤ d, and the paper itself leaves
   that open ("one may think that dim_P D(K) = d"). It is not needed for the disproof. For d = 2 the upper bound 1 is
   trivial, since L(K) ⊂ R.
