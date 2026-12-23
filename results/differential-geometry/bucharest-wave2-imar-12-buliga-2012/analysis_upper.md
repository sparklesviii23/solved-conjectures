# WAVE2_IMAR-12 — upper bound on d_GH for 3D contact sub-Riemannian balls

Date: 2026-12-23. Worker: upper-bound worker (A and B of the brief).
Sources: Buliga, arXiv:1206.3093, Def. 2.16, Def. 2.23 and the Question after it (paper text at
`state/jobs/bucharest-unsolved/papers/1206.3093.txt`, lines 582–646). The normal form is from
Barilari–Beschastnyi–Lerario, arXiv:1802.10155, Thm 3 and Lemma 5, as summarized in `literature.md`.
Code is in `code_upper/`.

## 0. Result

**Theorem (upper bound).** Let (M, Δ, g) be a smooth 3-dimensional contact sub-Riemannian manifold. Let x₀ ∈ M be any point.
Let P(ε) = [B̄(x₀,1), d/ε, x₀] and let P(0) = [B̂, d̂, 0] be the unit ball of the tangent Heisenberg group.
Then there is a constant C = C(x₀) such that for all small ε > 0:

    d_GH(P(ε), P(0)) ≤ C ε²            (pointed Gromov–Hausdorff distance).

The bound is realised by the **identity correspondence** in privileged coordinates with no weight-0 term, followed by a nearest-point adjustment of the two balls.
Normal-form coordinates are one such choice. If κ(x₀) = χ(x₀) = 0, the bound improves to d_GH ≤ C ε³.

**Corollary.** curvdim(x₀) ≥ 2 at **every** point of a 3D contact sub-Riemannian manifold.
Hence the answer to Buliga's "is it 1?" is **no**: the exponent 1 is never the supremum.

What this file does **not** prove: the lower bound d_GH ≥ c ε² at points where (κ,χ) ≠ (0,0). That lower bound would give curvdim = 2 exactly; see §6 for the status.

The square-root loss flagged in the brief, and in the an earlier note on ABB Cor. 10.66, does **not** occur.
That loss comes from the same-control estimate, which compares endpoints of the same control in two structures.
If the control is re-adjusted through the implicit function theorem (Graves), a frame perturbation of size ε² changes distances by O(ε²), even near the vertical direction and the cut locus.
Numerically, in SU(2), the same-control endpoint defect is ≈ 0.50 ε, while the true distortion is ≈ 0.0635 ε² (§5).

## 1. Setup

- Privileged coordinates ξ = (x,y,z) are centred at x₀, with weights w(x) = w(y) = 1 and w(z) = 2.
- Dilations are δ_ε(x,y,z) = (εx, εy, ε²z).
- Let X₁, X₂ be a local orthonormal frame. The rescaled frame is X_i^ε := ε (δ_ε^{-1})_* X_i.
- d_ε is the Carnot–Carathéodory distance of X^ε. It satisfies d_ε(ξ,η) = ε^{-1} d(δ_ε ξ, δ_ε η).
- So P(ε) ≅ [B_ε, d_ε, 0] with B_ε = {d_ε(0,·) ≤ 1}.
- The tangent cone is Heisenberg: X̂₁ = ∂x − (y/2)∂z, X̂₂ = ∂y + (x/2)∂z.
- The group law is (p·q)_z = p_z + q_z + (p_x q_y − p_y q_x)/2, and d̂ is left-invariant.

A monomial x^a y^b z^c ∂_j has weight a + b + 2c − w_j, and it is multiplied by ε^{1+weight} in X^ε. Hence

    X_i^ε = X̂_i + ε R_i^1 + ε² R_i^2 + … ,   R^k homogeneous of weight k−1,

with remainder ε^k R^{(k)}(ε,ξ) smooth in (ε,ξ) ∈ [0,ε₀] × K (Taylor with remainder).
Minimisers between points of B_ε have length ≤ 2, so they stay in {d_ε(0,·) ≤ 3}.
This set lies in a fixed compact K for ε ≤ ε₀, because d_ε → d̂ locally uniformly (Mitchell; Bellaïche 1996, Thm 7.32; ABB Thm 10.65).

## 2. The weight-0 term can always be removed; the weight-1 term cannot (gauge count)

Gauge freedom at order k consists of two parts:
- a coordinate change exp(ε^k V), with V homogeneous of weight k (this keeps the coordinates privileged);
- a pointwise frame rotation by angle ε^k ω, with ω a weight-k polynomial.

To first order, these change R^k by

    δR_1 = −[V, X̂₁] + ω X̂₂ ,   δR_2 = −[V, X̂₂] − ω X̂₁ .

The kernel of this linear map consists of weight-k infinitesimal SR isometries of Heisenberg. There are none for k ≥ 1:
the isometry algebra is spanned by left translations (weights −1, −2) and the rotation (weight 0).

Exact rank computation (`code_upper/gauge_rank.py`, sympy):

| k | dim (V, ω) | dim of weight-(k−1) frame pairs | rank | cokernel |
|---|---|---|---|---|
| 0 (control) | 9 | — | 8 | kernel 1 = rotation ✓ |
| **1** | 14 + 2 = 16 | 16 | **16** | **0** |
| **2** | 21 + 4 = 25 | 28 | 25 | **3** |
| 3 | 30 + 6 = 36 | 42 | 36 | 6 |

**Lemma 1.** In any 3D contact SR structure there are privileged coordinates and an orthonormal frame with R¹ = 0.
*Proof.* At k = 1 the gauge map is a bijection. Apply exp(εV) and a rotation by εω solving δR = −R¹.
The corrections to the ε¹ coefficient are linear; all other changes are O(ε²). ∎

The normal form of BBL Thm 3 / Lemma 5 is an explicit instance:

    X^ε₁ = X̂₁ − ε² (y/2) γ^{[2]} ∂z + O(ε³),   X^ε₂ = X̂₂ + ε² (x/2) γ^{[2]} ∂z + O(ε³),

with γ^{[2]} = a x² + 2b xy + c y², κ = 2(a+c) and χ = 2√(b² + (c−a)²).
The 3-dimensional cokernel at k = 2 is exactly (κ, χ cos 2θ, χ sin 2θ), equivalently (a, b, c).
So the order-ε² term can be gauged away **iff** κ(x₀) = χ(x₀) = 0.

Exponential coordinates of SU(2) and SL(2,ℝ) also have R¹ = 0.
BCH gives X_i = ∂_i + ½[ξ, e_i] + (1/12)[ξ,[ξ,e_i]] + … . The only weight-0 candidates are the e₃-components of [e₃, e_i] and of [ξ_h, e₃]. Both vanish because [e₃, e₁] = s e₂ and [e₃, e₂] = −s e₁.

## 3. Perturbation proposition (the heart of the argument)

Fix the compact Heisenberg ball Ω = {d̂(0,·) ≤ 4}. Consider a smooth frame Y = X̂ + W on a neighbourhood of Ω.
Let F_W : L²([0,1];ℝ²) → ℝ³ be the endpoint map from 0 of ξ̇ = Σ u_i Y_i(ξ).
(W is cut off outside a neighbourhood of Ω. Controls with ‖u‖ ≤ 3 keep trajectories in that neighbourhood once ‖W‖_{C⁰} is small, so the cutoff changes no distance used below.)

**Proposition 2.** There are η₀ > 0 and C₀ such that, if ‖W‖_{C²(Ω)} ≤ η ≤ η₀, then:
- (i) d_Y(0,ζ) ≤ 1 + C₀ η whenever d̂(0,ζ) = 1;
- (ii) d̂(0,ζ) ≤ 1 + C₀ η whenever d_Y(0,ζ) = 1.

*Ingredients.*

(a) **C¹ closeness of endpoint maps.** On the ball ‖u‖_{L²} ≤ 3:
- ‖F_W − F₀‖_{C⁰} ≤ C ‖W‖_{C⁰} and ‖DF_W − DF₀‖ ≤ C ‖W‖_{C¹};
- DF_W(·) is Lipschitz with a constant depending only on ‖X̂ + W‖_{C²}.

These follow from Gronwall applied to the state equation and to the variational equation DF(u)v = ∫₀¹ Φ(1,t) Σ v_i(t) Y_i(ξ(t)) dt (standard; ABB Ch. 8).

(b) **Uniform surjectivity on Heisenberg minimisers.** The unit-length minimisers from 0 are
S = {u_{φ,c}(t) = (cos(φ+ct), sin(φ+ct)) : φ ∈ S¹, |c| ≤ 2π}. S is compact in L².
For each u ∈ S, DF₀(u) is onto ℝ³, because a contact distribution has no non-constant abnormal curves.
Since u ↦ DF₀(u) is continuous, σ_min(DF₀(u)) ≥ σ₀ > 0 on a fixed L²-neighbourhood N_ρ(S).
Numerically σ₀ ≈ 0.157 (`code_upper/sigma_min.py`, exact Jacobian of the 400-piece discretisation, checked against finite differences to 1.5e-11).

(c) **Graves' theorem.** Let F be C¹, A = DF(u₀) with right-inverse bound μ, and ‖DF(u) − A‖ ≤ 1/(2μ) on B(u₀, ρ).
Then every y with |y − F(u₀)| ≤ ρ/(2μ) equals F(u) for some u with ‖u − u₀‖ ≤ 2μ |y − F(u₀)|.

*Proof of (i).* Let u₀ ∈ S with F₀(u₀) = ζ. By (a), |F_W(u₀) − ζ| ≤ Cη and ‖DF_W − DF₀(u₀)‖ ≤ Cη + Lip·‖u − u₀‖ on B(u₀, ρ).
For η ≤ η₀ and ρ small, (c) gives u with F_W(u) = ζ and ‖u − u₀‖ ≤ 2μCη.
Then d_Y(0,ζ) ≤ ∫|u| ≤ ‖u‖_{L²} ≤ 1 + 2μCη.

*Proof of (ii).* Suppose the Y-minimiser u (constant speed 1) satisfies dist_{L²}(u, S′) ≤ ρ′, where S′ is the set of Heisenberg minimisers of length near 1.
Then |F₀(u) − ζ| = |F₀(u) − F_W(u)| ≤ Cη, and (c) applied to F₀ at u gives d̂(0,ζ) ≤ 1 + 2μCη.

It remains to show the proximity holds for η ≤ η₁. Argue by contradiction with W_n → 0 in C² and minimisers u_n.
- Pass to a subsequence: u_n ⇀ u weakly and ζ_n → ζ.
- Endpoint maps of control-affine systems are weakly sequentially continuous, so F₀(u) = ζ.
- By (i), d_{Y_n} ≤ d̂ + o(1). Hence d̂(0,ζ) ≤ ‖u‖ ≤ liminf ‖u_n‖ = liminf d_{Y_n}(0,ζ_n) ≤ d̂(0,ζ).
- So u is a Heisenberg minimiser and ‖u_n‖ → ‖u‖, which gives strong convergence. Contradiction. ∎

The same proof works with ε^k in place of η.

## 4. Theorem A: sup_K |d_ε − d̂| ≤ C ε², and the GH bound

Use coordinates from Lemma 1, so X^ε = X̂ + ε² R^ε with ‖R^ε‖_{C²(K')} ≤ C uniformly in ε.
Write R^ε = a X̂₁ + b X̂₂ + c ∂z.

**Blow-up at scale r around p.** Let Φ = δ_{1/r} ∘ L_{p^{-1}}. Then Φ_* X̂_i = r^{-1} X̂_i and Φ_* ∂z = r^{-2} ∂z, so

    Y_i := r Φ_* X^ε_i = X̂_i + ε² ( a′ X̂₁ + b′ X̂₂ + r^{-1} c′ ∂z ),

with a′ = a ∘ Φ^{-1}, and so on. Derivatives in the blown-up coordinates bring factors r or r², so ‖W‖_{C²(Ω)} ≤ C ε²/r for r ≤ 6.
In particular, **the vertical part costs only a factor 1/r, not a square root.**

- **Case d̂(p,q) = r ≥ M ε²** (M = C/η₀). Proposition 2(i) with η = Cε²/r gives d_ε(p,q) = r d_Y(0, Φq) ≤ r(1 + C₀Cε²/r) = d̂(p,q) + C₁ε².
- **Case d_ε(p,q) = r ≥ M ε²**: blow up with r = d_ε(p,q). Proposition 2(ii) gives d̂(p,q) ≤ d_ε(p,q) + C₁ε².
- **Short pairs.** If d̂(p,q) < Mε², take m = p·(2Mε², 0, 0). Then d̂(m,q) ∈ [Mε², 3Mε²], and d_ε(p,q) ≤ d̂(p,m) + d̂(m,q) + 2C₁ε² ≤ (5M + 2C₁)ε².
- If d_ε(p,q) < Mε², use a point m on a d_ε-sphere of radius 2Mε² about p in the same way.

In all cases:

    sup_{p,q∈K} |d_ε(p,q) − d̂(p,q)| ≤ C₂ ε².      (Theorem A)

**GH bound.** Let Δ = C₂ε².
- For ξ ∈ B_ε, d̂(0,ξ) ≤ 1 + Δ. Let π(ξ) be the point at d̂-distance 1 on a d̂-geodesic from 0 to ξ, so d̂(ξ, πξ) ≤ Δ.
- For η ∈ B̂, define π′(η) ∈ B_ε symmetrically, using that d_ε is a length metric. Then d_ε(η, π′η) ≤ Δ.
- The correspondence {(ξ, πξ)} ∪ {(π′η, η)} ∪ {(0,0)} has distortion ≤ 5Δ.

So d_GH(P(ε), P(0)) ≤ (5/2) C₂ ε². ∎

If κ(x₀) = χ(x₀) = 0, then γ^{[2]} = 0 and X^ε = X̂ + O(ε³) in C². The same proof gives d_GH ≤ C ε³.

## 5. Numerical evidence

Replay commands, from `code_upper/`, with python = `python`:
- `python gauge_rank.py` (seconds)
- `python test_srdist.py`
- `python sigma_min.py`
- `python -u experiment.py > experiment.log` (≈10 min)
- `python -u experiment_nf.py > experiment_nf.log` (≈4 min)

**Method.**
- **SU(2)/SO(3) (κ > 0, χ = 0) and SL(2,ℝ) (κ < 0, χ = 0).** Left-invariant isotropic contact structures. Distances use the closed-form geodesics γ(t) = exp(t(u₀ + s w e₃)) exp(−t s w e₃), checked against ODE integration to 1e-13.
- Newton shooting starts from the Heisenberg minimiser. Points are in rescaled exponential coordinates exp(εx e₁ + εy e₂ + ε²z e₃).
- **Truncated normal form with χ ≠ 0** (`normalform.py`). Distances use PMP shooting with DOP853 at rtol 1e-12.
- **Heisenberg** uses the closed form.
- **Pair set.** 20 random pairs in the unit ball, 10 pairs from the origin, 10 near-vertical pairs p, p·(0,0,t), and 3 exactly vertical pairs from 0. All are in a fixed K, and the same set is used at every ε.

### SU(2) (s = +1)

| ε | sup\|d_ε − d̂\| | /ε² | identity in bad coords (weight-0 gauge x → x+εz), err/ε | same-control endpoint defect d̂(F_ε(u*), q)/ε |
|---|---|---|---|---|
| 0.4 | 1.014e-2 | 0.0634 | 0.121 | 0.490 |
| 0.2 | 2.542e-3 | 0.0635 | 0.115 | 0.499 |
| 0.1 | 6.358e-4 | 0.0636 | 0.112 | 0.502 |
| 0.05 | 1.588e-4 | 0.0635 | 0.110 | 0.504 |
| 0.025 | 3.957e-5 | 0.0633 | 0.110 | 0.505 |

### SL(2,ℝ) (s = −1)

| ε | sup\|d_ε − d̂\| | /ε² | bad coords err/ε | same-control defect /ε |
|---|---|---|---|---|
| 0.4 | 4.873e-3 | 0.0305 | 0.109 | 0.495 |
| 0.2 | 1.220e-3 | 0.0305 | 0.106 | 0.500 |
| 0.1 | 3.052e-4 | 0.0305 | 0.107 | 0.503 |
| 0.05 | 7.631e-5 | 0.0305 | 0.108 | 0.504 |
| 0.025 | 1.908e-5 | 0.0305 | 0.108† | 0.505 |

†One bad-coordinate pair at ε = 0.025 had a Newton failure and was skipped. That column is illustrative only.

Checks on these runs:
- **Short pairs.** At distances r ∈ {ε², ε, 0.3}, SU(2) gives worst/ε² = 0.037, 0.024 and 0.022 at ε = 0.2, 0.1 and 0.05. SL(2) gives 0.031, 0.044 and 0.026. The O(ε²) bound is uniform down to r ~ ε², as in §4.
- **Minimality spot-check** (Newton from 13 × 4 starts, ε = 0.1). No shorter geodesic was found (margin 6e-13 for SU(2), 1e-12 for SL(2)).
- **Exact vertical check.** In SO(3) the vertical distance is closed-form: d_ε(0,(0,0,z)) = 2π sinθ/ε with 2π(1 − cosθ) = ε²z. Hence d̂ − d_ε = √(4πz) · z/(8π) · ε² + O(ε⁴).
  - At z = 0.05 and ε = 0.1, the predicted difference is 1.577e-5; the measured value is 1.577e-5.
  - At z = 0.0795 the coefficient is 0.00316; the measured value is 0.0032.

### Truncated normal form, X^ε = X̂ + ε²(−(y/2)γ^{[2]}, (x/2)γ^{[2]})∂z exactly

| case | ε = 0.4 | 0.2 | 0.1 | 0.05 |
|---|---|---|---|---|
| χ only, (a,b,c) = (1,0,−1), κ = 0, χ = 4 | 0.270* | 0.408 | 0.395 | 0.392 |
| κ only, (1,0,1), κ = 4, χ = 0 | 0.400 | 0.415 | 0.429 | 0.433 |
| mixed, (1,0.5,0), κ = 2, χ = 2.236 | 0.476 | 0.456 | 0.449 | 0.448 |

Entries are sup|d_ε − d̂|/ε². *At ε = 0.4, 2 of 17 Newton runs failed; all ran at the smaller ε. The ratio /ε halves with each halving of ε (0.039 → 0.020 in the χ-only case).

**Reading.**
1. In R¹-free coordinates the identity distortion is Θ(ε²), with a stable coefficient in all five structures. This includes near-vertical and cut-locus pairs.
2. In coordinates with a weight-0 term it is Θ(ε). That term is pure gauge (§2).
3. The same-control endpoint defect is Θ(ε). This is the square-root loss: a vertical shift of size ε² read in d̂. It is an artifact of not re-solving for the control.

## 6. (B) Non-identity correspondences

1. **Order ε.** Every weight-0 term is pure gauge (rank 16 = 16). So in arbitrary privileged coordinates the identity may give only Θ(ε), as in the bad-coordinate column.
   The non-identity correspondence δ_ε^{-1} ∘ ψ ∘ δ_ε, where ψ is the Lemma 1 gauge map, brings this down to O(ε²). Nothing better than ε² is available at order 1.
2. **Order ε².** At points with (κ,χ) ≠ (0,0), the ε²-coefficient of the frame lies outside the image of the gauge map (cokernel dimension 3 = (a,b,c) ↔ (κ, χ, angle)).
   So no smooth ε-family of coordinate changes and frame rotations makes the frames agree to o(ε²). Families of the form ψ_ε = δ_ε^{-1}(id + εV₁ + ε²V₂ + …)δ_ε are included.
   Consistent with this, the identity distortion coefficient sup|D| is nonzero in every computed example. Here D = lim (d_ε − d̂)/ε²; numerically sup|D| ≈ 0.0635 for SU(2), 0.0305 for SL(2), and 0.39–0.45 for the normal forms.
3. **Not proved here.** A non-smooth or non-structure-preserving correspondence achieving o(ε²) has not been excluded.
   Proving d_GH ≥ c ε² needs a GH-stable invariant that detects κ or χ at order ε².
   - Natural candidates use the cut-locus geometry: ABB Thm 19.6/19.7, ℓ_cut = 2π|ν| − π(κ + 2χ sin²θ)|ν|³ + …, a relative correction of order ε² at radius ε.
   - Another candidate is the size of approximate-midpoint sets of 0 and the "vertical" sphere points. These form a circle family in Heisenberg and in SU(2).
   - The difficulty: approximate-midpoint sets grow like √tolerance. A Lipschitz functional must be built with care, for example sup_{p,q,q′}[d(q,q′) − L·(defects)].

   This is the open half: curvdim = 2 exactly ⇔ d_GH ≥ c ε² along a sequence of ε.

## 7. Gaps and caveats

- Proposition 2 uses standard facts that are quoted, not re-proved:
  - C^∞ smoothness and weak continuity of endpoint maps;
  - Graves' theorem;
  - absence of abnormal curves in contact distributions;
  - local uniform convergence d_ε → d̂, used only to keep everything inside a fixed K.
- The constants are not explicit, except σ₀ ≈ 0.157 (numerical).
- The numerics test the identity correspondence on a finite pair set. They support Theorem A (upper bound on the identity distortion), and they show the identity distortion is not o(ε²). They do **not** bound d_GH from below.
- Smoothness: C⁴ coordinates/frame suffice (C² control of R^ε after one Taylor order).

Next test: build a GH-Lipschitz invariant from cut-locus or approximate-midpoint data and evaluate it on SU(2) vs Heisenberg at order ε².
