# WAVE2_IMAR-37: proof attempt for Conjecture 8.1 of arXiv:1509.02084 (Chevallier–Fruchard–Vîlcu)

**Conjecture 8.1.** Let K ⊂ L be convex bodies in R^d and α ∈ (0, 1/2). Then some α-section of L is a β-section of K for some β ≤ α.

Notation: for a body X and a unit vector u, t_X(u) is the level with |X ∩ {⟨x,u⟩ ≥ t_X(u)}| = α|X|. The α-cap is C^X_u = {⟨x,u⟩ ≥ t_X(u)}. Sections use the orientation of Fruchard–Magazinov (FM, arXiv:1509.02090): the K-mass is measured on the cap side. The conjecture holds for (K, L, α) if and only if t_K(u) ≤ t_L(u) for some u.

## Summary

1. **The conjecture is false for every d ≥ 11 (Theorem A, rigorous).** The counterexample is a pair of origin-symmetric C²₊ convex bodies K ⊂ L with K close to a cube, and α close to 1/2. For every u, the α-section of L cuts off a cap of K of mass β|K| with α < β < 1/2. This also holds in the unoriented reading of "β-section", because the other side has mass 1 − β > 1/2.
2. **Numerical evidence that it also fails for d = 9, 10, and probably d = 8** (Section A.5).
3. **No counterexample of this kind exists for d ≤ 4.** In d ≤ 4 every symmetric convex body is an intersection body, and that rules out the mechanism (Theorem B7). So the d = 3 case stays **open**. I did not prove it. Rigorous partial results that hold in every dimension, including d = 3, are listed below (B1–B7). The exact obstruction is stated in Section C.

---

## Part A. Counterexample for d ≥ 11

### A.1 Reduction near α = 1/2 for symmetric pairs

Let X be an origin-symmetric convex body and A_X(u) = vol_{d−1}(X ∩ u^⊥). Write ρ_X for the radial function. Polar coordinates give

  A_X(u) = (1/(d−1)) ∫_{S^{d−1}∩u^⊥} ρ_X^{d−1},  |X| = (1/d) ∫_{S^{d−1}} ρ_X^d.

**Lemma A1 (quantile expansion).** Let α = 1/2 − η. Then t_X(u) = η|X|/A_X(u) + O(η²), uniformly in u.

*Proof.* Let g_u(s) = vol_{d−1}(X ∩ {⟨x,u⟩ = s}). By symmetry and Brunn's principle, g_u is maximal at 0, with g_u(0) = A_X(u). Also g_u^{1/(d−1)} is concave on [−h_X(u), h_X(u)]. So g_u(0)(1 − s/r₀)^{d−1} ≤ g_u(s) ≤ g_u(0) for 0 ≤ s, where r₀ = min h_X > 0.

The level t = t_X(u) solves ∫₀^t g_u = η|X|. Therefore η|X|/A ≤ t ≤ η|X| / (A(1 − t/r₀)^{d−1}). The quantities A_X and |X| are bounded above and below uniformly in u. ∎

**Corollary A2.** Let K ⊂ L be origin-symmetric convex bodies with

  (★) A_L(u)/|L| > A_K(u)/|K| for every u ∈ S^{d−1}.

Then there is α₀ < 1/2 such that for every α ∈ (α₀, 1/2) and every u, t_L(u) < t_K(u). That is, every α-section of L is a β-section of K with α < β < 1/2, so Conjecture 8.1 fails.

*Proof.* By compactness, (★) holds with a uniform margin. Lemma A1 gives t_K − t_L = η(|K|/A_K − |L|/A_L) + O(η²) ≥ cη − Cη² > 0 for small η. Since t_L(u) > 0, the K-mass beyond t_L(u) is strictly between α|K| and |K|/2. ∎

### A.2 First-order (perturbative) criterion

Take a symmetric C²₊ body K and h > 0 a C² even function on S^{d−1}. Let L_ε be the body with ρ_{L_ε} = ρ_K + εh. Then:

- L_ε ⊃ K and L_ε ≠ K.
- L_ε is convex for small ε, because it is a C²-small perturbation of a body whose curvature is bounded below.
- A_{L_ε}(u) = A_K(u) + ε R(q)(u) + O(ε²), where q = ρ_K^{d−2}h and R is the spherical Radon (Funk) transform, R q(u) = ∫_{S∩u^⊥} q.
- |L_ε| = |K| + ε ∫_S ρ_K q + O(ε²).

All error terms are uniform in u. So (★) holds for small ε if

  (P) R(q)(u) > A_K(u) · (∫_S ρ_K q) / |K| for every u.

**Choice q ≡ 1** (h = ρ_K^{2−d}). Then R(q) ≡ |S^{d−2}| does not depend on u, and (P) reads

  (P₁) max_u A_K(u) · ∫_S ρ_K < |S^{d−2}| · |K|.

Sanity checks:
- For the Euclidean ball, the left side divided by the right side is d/(d−1) > 1, so (P₁) fails, as it must.
- For d = 2, (P) can never hold: multiply by ρ_K² and integrate, which gives ∫ρq > 2∫ρq. This is consistent with FM.

### A.3 The cube satisfies (P₁) strictly for d ≥ 11

Let Q = [−1/2, 1/2]^d, so |Q| = 1. By K. Ball's cube-slicing theorem (Ball 1986), max_u A_Q(u) = √2. So (P₁) for Q is equivalent to

  c_d := |S^{d−2}| / ∫_{S^{d−1}} ρ_Q > √2,  with ρ_Q(θ) = 1/(2‖θ‖_∞).

Write θ = G/|G| with G a standard Gaussian vector, and M = max_i |G_i|. Then ∫_S ρ_Q = ½|S^{d−1}| E[|G|/M].

- **11 ≤ d ≤ 14: one-dimensional quadrature** (`lp/cd_bound.py`, using E[1/M] = ∫₀^∞ s^{−2}(2Φ(s)−1)^d ds). The values are c₁₁ = 1.42774, c₁₂ = 1.46170, c₁₃ = 1.49239 and c₁₄ = 1.52036, each above √2 = 1.41421. The quadrature error is below 10⁻¹¹. For comparison, c₁₀ = 1.38980 < √2.
- **Independent Monte Carlo check** (10⁷ samples): c₁₀ = 1.38980, c₁₁ = 1.42775 and c₁₂ = 1.46161, each ± 7·10⁻⁵.
- **d ≥ 15: monotone bound.** Cauchy–Schwarz gives E[|G|/M] ≤ √(d E[M^{−2}]). Kershaw's inequality gives Γ(x+½)/Γ(x) > √(x − ¼). Together they give c_d ≥ B_d := √(2d−3) / √(π d E[M_d^{−2}]).
  - (2d−3)/d is increasing in d.
  - E[M_d^{−2}] is decreasing in d, because M_{d+1} ≥ M_d in the natural coupling.
  - So B_d is increasing, and B₁₅ = 1.4242 > √2 settles every d ≥ 15.

### A.4 Theorem A

**Theorem A.** For every d ≥ 11 there are origin-symmetric C²₊ convex bodies K ⊊ L in R^d and α₀ < 1/2 such that Conjecture 8.1 fails for (K, L, α) whenever α ∈ (α₀, 1/2).

*Proof.*
1. Let K_{p,δ} = {x : Σ|x_i|^p + δ|x|² ≤ 1}, with p ≥ 2, rescaled to have volume 1. This body is C²₊, because the defining function has Hessian ≥ 2δI and ⟨∇F(x), x⟩ ≥ 1 on the boundary.
2. As p → ∞ and δ → 0, K_{p,δ} converges to Q in the Hausdorff metric. All bodies involved contain a fixed ball around 0, so ρ converges uniformly. Hence A_K converges to A_Q uniformly, and |K| and ∫ρ_K converge too.
3. Section A.3 says (P₁) holds strictly for Q. So it holds for K = K_{p,δ} with p large and δ small.
4. Take L = L_ε from Section A.2 with ε small. Then (★) holds.
5. Apply Corollary A2. ∎

Remarks:
- The proof uses only Ball's theorem, the explicit one-dimensional integrals above, and first-order expansions.
- α₀ is not made explicit.
- The counterexample also answers FM's Remark 2 in the negative for d ≥ 11. FM's Theorem 1 says "an α-section of A is a β-section of B with β ≥ α", and it is equivalent to the conjecture.

### A.5 Lower dimensions (numerical only)

- **q = ρ_Q^{s}, cube** (`lp/power_q.py`, 69 directions including all k-diagonals (1,…,1,0,…,0)/√k, 10⁵ Monte Carlo points per great sphere). The best value of min_u (left side of (P)) / (right side) is:

  | d | best s | min ratio |
  |---|---|---|
  | 10 | −8 | 1.086 |
  | 9 | −6 | 1.039 |
  | 8 | −5 | 0.983 |
  | 7 | −3 | 0.928 |

  A ratio above 1 means a perturbative counterexample. So d = 9 and 10 are counterexamples numerically, but this is not certified for all u.
- **Linear program over B_d-invariant q, cube** (`lp/cube_lp.py`, then `lp/validate_q.py` on fresh directions):
  - d = 8: the margin stays positive on 308 fresh directions, minimum 0.064, attained at (1⁶,0²)/√6. This is evidence for a counterexample in d = 8.
  - d = 7: the LP margin was positive (0.061) but turned negative (−0.019) on fresh directions. This was overfitting, so d = 7 is inconclusive.
  - d = 3, 4, 5, 6: the optimal margin is negative (−0.39, −0.30, −0.17, −0.04). For d = 3, 4 this must happen (Theorem B7 below).
- Other bodies with q ≡ 1 (`lp/c_of_K.py`, d = 9) do not beat the cube by much: ℓ_p balls, cube ∩ ball, and B₂^k × cube give c(K) ≤ 0.963, against 0.957 for the cube.

---

## Part B. Rigorous positive results (all d, in particular d = 3)

**B1 (averaging lemma; FM's proof idea in d dimensions).** For a probability measure μ on S^{d−1}, define φ_μ(x) = μ{u : x ∈ C^K_u}. Then ∫_K φ_μ = α|K|. If φ_μ ≥ α a.e. on L∖K, the conjecture holds for (K, L).

*Proof.* ∫|L ∩ C^K_u| dμ(u) = ∫_L φ_μ ≥ α|K| + α|L∖K| = α|L|. So some u has |L ∩ C^K_u| ≥ α|L|, which means t_L(u) ≥ t_K(u). ∎

FM's planar proof is exactly this argument. There μ is the empirical measure of a long chain of α-chords of K, and it satisfies φ ≥ k/n outside K and ≤ (k+1)/n inside.

**B2 (radial monotonicity).** Let c lie in the α-core of K, meaning ⟨c,u⟩ ≤ t_K(u) for all u. Then for every μ, φ_μ is nondecreasing along every ray from c.

*Proof.* If ⟨x,u⟩ ≥ t_K(u) ≥ ⟨c,u⟩, then ⟨x − c, u⟩ ≥ 0, so x + s(x − c) ∈ C_u for every s ≥ 0. ∎

The core contains the centroid when α ≤ (d/(d+1))^d, by Grünbaum's theorem. For symmetric K it contains the center for every α < 1/2.

**B3 (constant-cover criterion).** Suppose the core of K is nonempty and there is μ with φ_μ ≡ κ on ∂K. Then the conjecture holds for K and *every* measurable L ⊃ K of finite volume.

*Proof.* By B2, α = avg_K φ ≤ sup_K φ ≤ κ, and φ ≥ κ outside K. Then apply B1. ∎

**B4 (ellipsoids).** If K is an ellipsoid, the conjecture holds for every α ∈ (0, 1/2) and every measurable L ⊃ K.

*Proof.* The problem is affine invariant, so take K = B^d. Let μ be the uniform measure. Then φ_μ on the sphere is the surface fraction of the α-cap of the ball. The surface density of the first coordinate is proportional to (1−s²)^{(d−3)/2} and the volume density to (1−s²)^{(d−1)/2}. Their likelihood ratio increases in |s|, so the surface fraction is greater than α. Apply B3. ∎

**B5 (homothets).** If L = c + λ(K − c) with c ∈ K and λ ≥ 1, then every u with ⟨c,u⟩ ≤ t_K(u) works.

*Proof.* The map x ↦ c + λ(x − c) sends K ∩ C_u into L ∩ C_u. So |L ∩ C_u| ≥ λ^d α|K| = α|L|. ∎

**B6 (α near 1/2, generic pairs).** Let m_X(u) = t_X(u) at α = 1/2, the median level. The function f = m_K − m_L is odd and continuous. If f ≢ 0, pick u₀ with f(u₀) < 0. Since t^α_X(u) is jointly continuous in (α, u) up to α = 1/2, the conjecture holds for α ∈ (α₁(K,L), 1/2).

**B7 (α near 1/2, symmetric pairs, K an intersection body; includes every symmetric pair in d = 3, 4).** Let K ⊊ L be symmetric about the same center, and let K be an intersection body, i.e. ρ_K = R(g) with g ≥ 0. By Gardner 1994 and Zhang 1999, this holds for every symmetric convex body when d ≤ 4. Then the conjecture holds for all α in some interval (α₁, 1/2).

*Proof.* Suppose it fails along a sequence α_n → 1/2. Lemma A1 gives A_K/|K| ≤ A_L/|L| everywhere. Integrate against g:
- The left side gives (1/(d−1)) ∫ρ_K^d / |K| = d/(d−1).
- The right side gives (1/(d−1)) ∫ρ_L^{d−1}ρ_K / |L|, which is at most (d/(d−1))(|K|/|L|)^{1/d} by Hölder.

So |L| ≤ |K|, hence L = K. That is a contradiction. ∎

The same Hölder step shows something more. For the perturbative mechanism of Part A, the exact obstruction is the dual of condition (P):

  (F_K) there is g ≥ 0 with R g ≤ ρ_K and ∫ρ_K^{d−1} R g ≥ ((d−1)/d) ∫ρ_K^d.

By Farkas' lemma, (P) has a solution q ≥ 0 exactly when (F_K) fails. Intersection bodies satisfy (F_K) with room to spare. The cube fails it for d ≥ 11.

---

## Part C. Status of d = 3 and the exact gap

- By B1 and B2, the conjecture for a given K holds when the "α-cap covering game" has value at least α:
  v(K, α) = max_μ min_{x ∈ ∂K} φ_μ(x).
  By minimax this is equivalent to (Q): every probability measure ν on ∂K gives mass ≥ α to some α-cap of K. When K is strictly convex, (Q) is also essentially necessary: approximate ν by tents conv(K ∪ {p_i}). I only sketched this direction.
- **Numerics in d = 3** (`lp/game.py`: 800 directions, 1200+ boundary points, Monte Carlo quantiles from 3·10⁵ points). v(K, α) ≥ α for the cube, the regular, flat and skew simplices, the triangular prism, a long wedge, the square pyramid and the octahedron, at α ∈ {0.15, 0.25, 0.35, 0.45, 0.49}. The margin shrinks to about 0.003 at α = 0.49. The zeros at α = 0.05 are a discretization artifact: no sampled direction reaches some boundary points.
- **Exact gap.** A proof for d = 3 needs a positive solution μ of the covering inequality φ_μ ≥ α on ∂K for every convex K ⊂ R³ and every α. B3 would make "φ_μ ≡ const on ∂K" enough. This is the α-analogue of positivity of the inverse Funk transform. At first order as α → 1/2, for symmetric K, it is exactly the statement that K is an intersection body (Gardner's theorem in R³). I found no positivity mechanism for general α in R³. The 2-D chain/rotation-number construction has no evident analogue, because cap boundaries are curves, not points.
- **Further gaps.**
  - Non-symmetric pairs with f ≡ 0 as α → 1/2. This needs a Busemann–Petty statement for median sections that are not central.
  - Fixed α away from 1/2 for general K.
  - Small α is covered by FM Remark 2 (economic cap covering), with a non-explicit α₀(d). I did not reprove it.
- Dimensions 5–10: open apart from the numerics in A.5.

## Replay

```
PY=python; cd lp
$PY cd_bound.py            # c_d and B_d table (Theorem A certificate)
$PY cube_bp.py             # c_d by E[1/M] quadrature (independent route)
SLIST=-8,-6,-5,-4,-3 $PY power_q.py 9   # d=9,10 numerical counterexample family
$PY cube_lp.py 8 400 500 10000 && $PY validate_q.py 8 300
$PY game.py 800            # d=3 covering-game values (about 4 min)
```

## Next tests

1. Certify d = 9, 10 with q = ρ^{−6}. This needs a rigorous bound on min_u R(q)(u)/A_Q(u), for example by interval arithmetic on the fundamental domain.
2. Search d = 5–8 with non-cube K, such as cylinders or ℓ_p sums, and LP-optimised q, then validate with cutting planes.
3. d = 3: try to prove v(K, α) ≥ α for polytopes by an explicit symmetric μ (cube first), or find a ν with margin < 0.
