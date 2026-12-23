# WAVE2_IMAR-12 — lower bound for d_GH(P(ε), P(0)) at a generic point of a 3D contact SR manifold

Problem: Buliga, arXiv:1206.3093, Definition 2.23 and the Question after it. The Question asks whether metric contact 3-manifolds have curvdimension 1.

curvdim(x) = sup{α > 0 : ε^{-α} d_GH(P(ε), P(0)) → 0}. Here P(ε) = [B̄(x,1), d/ε, x] and P(0) = the pointed closed unit ball B̂ of the Heisenberg group.

## 1. Result

**Theorem L (lower bound).** Let (M, D, g) be a 3D contact sub-Riemannian manifold and x ∈ M. Let κ = κ(x) and χ = χ(x) be the Agrachev–Barilari–Boscain (ABB) invariants. Then

    liminf_{ε→0} ε^{-2} d_GH(P(ε), P(0)) ≥ Λ(κ, χ),

where Λ(κ,χ) ≥ max( 2.96·10^{-3} |κ| , 1.52·10^{-2} χ ) and Λ(κ,χ) ≥ 2.96·10^{-3}|κ| + 0.98·10^{-2} χ. In particular, **d_GH(P(ε),P(0)) ≥ c ε² with c > 0 whenever (κ(x), χ(x)) ≠ (0,0)**. So curvdim(x) ≤ 2 at every such point.

The constants come from two optimised six-point configurations. They are not claimed to be sharp.

**Status of the proof.**
- The analytic structure of the proof (Sections 3–5) is complete. Two steps are standard but sketched here, not written in full: the regular-pair expansion (A) and the compactness lemma (B1).
- The nonvanishing of the obstruction ℓ_C is checked numerically. It is computed in double precision and again at 40 digits (mpmath), and it agrees with exact SU(2) distances. It is **not** an interval-arithmetic certificate. This is the one explicit proof gap (Section 7).

**Exact order and the answer to Buliga's question.**
- With the O(ε²) upper bound, d_GH(P(ε),P(0)) ≍ ε², so **curvdim = 2** at points with (κ,χ) ≠ 0. The upper bound is in the companion analysis; Section 6 gives first-order evidence for it.
- So the answer to "is curvdim = 1?" is **no**. Metric contact 3-manifolds behave like non-flat Riemannian manifolds here: curvdim = 2, curvature at relative order ε².
- The lower bound alone gives curvdim ≤ 2. It excludes "curvdim > 2" but not "curvdim = 1". Excluding 1 needs the upper bound d_GH = O(ε²), which gives curvdim ≥ 2.
- For left-invariant SU(2) (κ = 1, χ = 0), both bounds are confirmed numerically on exact SU(2) distances (Section 6).

## 2. Setting and conventions

- Heisenberg frame: X̂1 = ∂x − (y/2)∂z, X̂2 = ∂y + (x/2)∂z, [X̂1,X̂2] = ∂z.
- Group law: (x,y,z)·(x',y',z') = (x+x', y+y', z+z' + (xy'−yx')/2). Dilations: δ_λ(x,y,z) = (λx, λy, λ²z).
- d̂(0,(0,0,z)) = √(4π|z|).
- Normal coordinates at x (BBL Thm 3; see literature.md §1b) give the rescaled frame

      f_i^ε = X̂_i + ε² Y_i + O(ε³),   Y_1 = −(y/2) g ∂z,  Y_2 = (x/2) g ∂z,  g = a x² + 2b xy + c y².

  The remainder is smooth in (ε, ξ) on compact sets. There is no O(ε) term.
- For left-invariant SU(2) with [X1,X2]=X3, [X2,X3]=X1, [X3,X1]=X2, the rescaled structure is the group G_s with s = ε². G_s has [Y1,Y2]=Y3, [Y2,Y3]=sY1, [Y3,Y1]=sY2.
  - In exponential coordinates of the first kind its frame is X̂ + s Y^{SU2} + O(s²) exactly, with Y^{SU2}_1 = (−y²/12, xy/12 + z/2, xz/12) and Y^{SU2}_2 = (xy/12 − z/2, −x²/12, yz/12).
  - Check: perturb.su2_pert, verified against the full Bernoulli series of ψ(ad) = ad/(1−e^{−ad}) in validate.py.

**Calibration of κ, χ (computed here, invariants_num.py).** This uses ABB's definitions from structure constants, as transcribed in literature.md §1.
- Result: κ = 6(a+c) and χ = 2√((a−c)² + 4b²) for the jet above. Check: exact SU(2) gives κ = 1.000000000, χ = 0, and so does its weight-1 jet.
- **Flag:** literature.md quotes BBL Lemma 9 as κ = 2(a+c), χ = 2√(b² + (c−a)²). That χ formula is not rotation-invariant with g = ax² + 2bxy + cy², so the quote, or the quoted convention for γ^{[2]}, is off by normalisation.
- Only the zero set matters for Theorem L, and both agree on it: g ≡ 0 ⇔ κ = χ = 0.

## 3. The obstruction: six points, fifteen distances, fourteen moduli

Take a configuration C = (p_0 = 0, p_1, …, p_5) in the open Heisenberg ball B̂(0, ρ), ρ < 1. Let Δ̂(C) ∈ R^{15} be its 15 mutual distances.
- Δ̂ depends on 15 coordinates (p_0 fixed). It is invariant under rotations about the z-axis, so rank DΔ̂ ≤ 14.
- So 6-point distance matrices of the pointed Heisenberg ball satisfy, near C, one local equation. Its normal is the cokernel vector n:

      n ∈ R^{15},  n^T J = 0,  J = DΔ̂(C)  (15×15, rank 14, kernel = rotation generator).

- C is *regular* if no pair (p_i, p_j) lies in each other's cut locus, i.e. p_i^{-1}p_j is not on the z-axis. Δ̂ is then real-analytic near C.

For a perturbation Y, the first variation of d̂ on a regular pair (p,q) is

    D1_Y(p,q) = − ∫_0^L λ(t)( u_1 Y_1 + u_2 Y_2 )(γ(t)) dt.

Here γ is the unique unit-speed minimiser, u = (cos(φ+ct), sin(φ+ct)) its control, and λ = u_1 dx + u_2 dy + c(dz + (y/2)dx − (x/2)dy) its covector (h_3 = c). Define

    ℓ_C(Y) := n · D1_Y(C) / (2 |n|_1).

Facts, computed in lower_bound.py and checked against independent methods:
1. ℓ_C vanishes on gauge directions. These are the 25 directions [ψ, X̂] (ψ of weight 2) and θ·rotation (θ of weight 2). Observed max |ℓ_C| ≤ 5·10^{-16}. Expected, since a coordinate change moves Δ̂ tangentially: n·Jξ = 0.
2. On the full 28-dimensional space of weight-1 perturbations, the family {ℓ_C} over 7 random configurations has **rank exactly 3**. The singular values are 7.1e-3, 3.6e-3, 3.0e-3, then ≤ 1.5e-16.
   - So the joint kernel is exactly the 25-dimensional gauge space, and the quotient R³ is parametrised by the normal-form jet (a,b,c), i.e. (κ, χ, angle).
   - The ε² term is visible in 6-point distance data exactly when (κ, χ) ≠ 0.
3. The SU(2) jet is, modulo gauge, (a,b,c) = (1/12, 0, 1/12), i.e. κ = 1, χ = 0. The least-squares residual over 7 configurations is 8·10^{-18}.

## 4. Proof of Theorem L

Fix a regular configuration C ⊂ B̂(0,ρ) with rank J = 14, and let n be its cokernel vector. Write r_ε := d_GH,pointed(P(ε), P(0)). We show liminf r_ε/ε² ≥ |ℓ_C(Y)|. Rotating C (Heisenberg isometry) maps the jet class (κ; χ e^{iθ}) to (κ; χ e^{i(θ+2α)}). Taking the sup over C then gives Λ, and the two stated forms of the bound follow from the decomposition ℓ_C = A_C κ + Re(B_C e^{−2iα} χ̃) (Section 5).

**(A) Expansion on regular pairs.** For every compact set K of regular pairs, uniformly on K:

    d_ε(p,q) = d̂(p,q) + ε² D1_Y(p,q) + O(ε³),

with d_ε the distance of the frame f^ε. For SU(2) the expansion is in s = ε², with remainder O(s²).

Sketch:
- d_ε → d̂ locally uniformly (Mitchell/Bellaïche; or from f^ε → X̂ in C^∞).
- In a contact structure every nonconstant minimiser is normal (no abnormal curves). Minimisers of d_ε from p to q, with covectors bounded (a long geodesic with large |h_3| would pass its conjugate time ≈ 2π/|h_3|), subconverge to d̂-minimisers. For a regular pair the d̂-minimiser is unique and non-conjugate: its length is below the first conjugate time 2π/|c|.
- The exponential map Exp(ε, λ, t) is smooth in all variables and a local diffeomorphism at (0, λ*, L). By the implicit function theorem, d_ε(p,q) is the length of the unique nearby solution and is smooth in ε.
- Its ε-derivative vanishes because there is no O(ε) term in f^ε. Its ε²-coefficient is the first variation D1_Y (Pontryagin adjoint identity ⟨λ(L), P_{t→L} v⟩ = ⟨λ(t), v⟩).
- D1 is validated numerically against central differences of an independent PMP shooting solver. Agreement is 10^{-12}, for SU(2), a- and b-perturbations (validate.py).

**(B) Qualitative rigidity of the Heisenberg ball.** Let ℛ_ε be a pointed correspondence between P(ε) and P(0) with dis ℛ_ε ≤ 2r_ε + ε³.
- Choose g_ε : B̂(0,ρ) → B̂ with (ι(p), g_ε(p)) ∈ ℛ_ε and g_ε(0) = 0. Here ι is the coordinate identification; for small ε it maps B̂(0,ρ) into B_ε(x,1), since d_ε(0,p) ≤ d̂(0,p) + O(ε²).
- Then dis(g_ε) ≤ 2r_ε + ε³ + sup_{B̂(0,ρ)²} |d_ε − d̂| → 0.

B1. Almost-isometries with distortion → 0, from a compact metric space, subconverge uniformly to an isometric embedding. This is the Arzelà–Ascoli argument for almost-isometries. So g_ε is uniformly o(1)-close to some distance-preserving map A_ε : B̂(0,ρ) → B̂ with A_ε(0) = 0.

B2. A distance-preserving map of the open set B̂(0,ρ) ⊂ H is open by invariance of domain, hence an isometry between open sets. By Le Donne–Ottazzi (J. Geom. Anal. 26 (2016) 330–345, doi:10.1007/s12220-014-9552-8: isometries between open subsets of sub-Finsler Carnot groups are restrictions of affine maps), together with A_ε(0) = 0, A_ε is a metric-preserving graded automorphism. That is a rotation about the z-axis, possibly composed with (x,y,z) ↦ (x,−y,−z). Δ̂ is invariant under all of these.

**(C) Linearisation.** Put q_i := A_ε^{-1} g_ε(p_i) = p_i + ξ_i, so ξ → 0 in Euclidean coordinates.
- After one more small rotation (slice theorem for the free S¹-action at C), ξ ⊥ ker J. Hence |ξ| ≤ K |Jξ|.
- Since Δ̂ is smooth near C: Δ̂(C+ξ) = Δ̂(C) + Jξ + O(|ξ|²).
- Since ℛ_ε pairs ι(p_i) with g_ε(p_i), and by (A):

      | Jξ + O(|ξ|²) − ε² D1_Y(C) − O(ε³) |_∞ ≤ 2 r_ε + ε³.

- First, |ξ| ≤ K(ε²|D1| + 2r_ε + C|ξ|² + Cε³). Since |ξ| → 0, this gives |ξ| = O(ε² + r_ε).
- Second, apply n, using n·Jξ = 0 and |n·v| ≤ |n|_1 |v|_∞:

      ε² |n·D1_Y(C)| ≤ |n|_1 (2r_ε + ε³) + C(ε² + r_ε)² + Cε³.

- Since r_ε → 0, the r_ε² term is absorbed, and dividing by 2|n|_1 ε² gives liminf r_ε/ε² ≥ |ℓ_C(Y)|. ∎

Remarks.
- The argument uses only that the base point corresponds to the base point, i.e. pointed GH, which is Buliga's definition.
- The unpointed version would also need the centre of B̂ to be metrically distinguished. That is plausible but not proved here.
- The argument is a quantitative "local rigidity" bound. It avoids the trap of approximate-midpoint invariants, which are only √η-stable and would give just ε⁴. Every constraint here is a smooth distance at a regular configuration.

## 5. Numbers

The configurations have all points at Heisenberg radius 0.97 (stored in code_lower/best_config_*.json). ℓ_C is homogeneous of degree 3 under dilations, so the points are pushed to the boundary.

- **κ-direction, SU(2) jet (κ = 1, χ = 0):**
  - |ℓ_C| = 2.9606385836638971946·10^{-3} at 40 digits; 2.96063858366e-3 in double precision.
  - σ_14(J) = 0.0966 and σ_15 = 2·10^{-41}; regularity 0.063.
- **χ-amplitude, configuration best_config_chiamp.json:** the rotation-optimised |ℓ_C| per unit χ is 1.5204·10^{-2}.
  - ℓ_a = −0.0218358156, ℓ_b = −0.0254678399, ℓ_c = 0.0333886616 (40-digit values).
  - Amplitude = |(ℓ_c − ℓ_a, ℓ_b)|/4.
- **Single configuration, both invariants:** the SU(2)-optimal configuration has ℓ_a = 0.0303135235, ℓ_b = 0.0300946424, ℓ_c = 0.0052141395. This gives A_C = |ℓ_a+ℓ_c|/12 = 2.96·10^{-3} per unit κ and B_C = |(ℓ_c−ℓ_a, ℓ_b)|/4 = 0.98·10^{-2} per unit χ. Hence Λ ≥ 2.96·10^{-3}|κ| + 0.98·10^{-2}χ.

**Independent check with exact SU(2) distances** (matrix-exponential shooting in code_upper/srdist.py, not the first-variation formula). It reports n·(Δ_ε(C) − Δ̂(C))/(2|n|_1 ε²):

| ε | random config #5 (ℓ = +4.27486e-4) | optimised (ℓ = −2.96064e-3) |
|---|---|---|
| 0.2 | +4.27315e-4 | −3.00826e-3 |
| 0.1 | +4.27443e-4 | −2.97253e-3 |
| 0.05 | +4.27475e-4 | −2.96361e-3 |
| 0.025 | +4.27483e-4 | −2.96138e-3 |

The convergence is O(ε²) towards ℓ_C. This confirms step (A) and the value of the obstruction on the actual SU(2) metric.

## 6. Evidence for the matching upper bound (companion's task; here only first-order)

- On exact SU(2), max over the 15 pairs of |Δ_ε − Δ̂|/ε² is constant in ε (0.0172 and 0.093 for the two configurations).
- sup |D1_Y(p,q)| over 600 random pairs, 600 near-diagonal pairs (separation 10^{-4} to 10^{-1}) and 600 near-cut pairs in the unit ball (sup_D1.py):

  | perturbation | generic | near-diagonal | near-cut |
  |---|---|---|---|
  | SU(2) | 0.090 | 0.038 | 0.118 |
  | a-direction | 0.59 | 0.26 | 1.10 |
  | b-direction | 0.64 | 0.29 | 1.15 |

  No blow-up near the diagonal or the cut locus. This is consistent with the identity map in normal coordinates having distortion O(ε²), i.e. d_GH = O(ε²).
- Heuristic for uniformity: a short pair of length L has |h_3| ≲ 2π/L, so |D1| ≲ L·|h_3|·O(1) = O(1).
- For pairs at distance ≲ ε², use ball-box for the family f^ε directly.

## 7. Gaps and what would close them

1. **Certificate.** The nonvanishing of ℓ_C (≈ 3·10^{-3} and 1.5·10^{-2}) rests on floating-point evaluation. The error budget is small: 40-digit recomputation agrees to 12 or more digits, the gauge directions give 10^{-16}, and exact SU(2) distances agree. Closing it needs interval arithmetic (e.g. python-flint/arb) on certify_mp.py. Every ingredient is closed-form except a 1D root (θ ↦ μ(θ) monotone) and quadratures of analytic integrands, so this is routine but not done.
2. **(A) and (B1)** are standard, but only sketched above.
3. **(B2)** cites Le Donne–Ottazzi; the exact theorem statement was not re-read in this run.
4. **Normalisation discrepancy** with the BBL Lemma 9 quote (Section 2). It does not affect the theorem.
5. Points with κ = χ = 0 but a non-flat structure are non-generic and not treated. There the first deviation is at order ≥ ε³.

## 8. Failed or discarded routes

- Three-point invariants. For both spaces the triangle-shape set is the full triangle cone, so they carry no information.
- Approximate-midpoint invariants, e.g. the diameter of the midpoint circle of the vertical cut point. They are only √η-stable under GH perturbation, which gives just d_GH ≳ ε⁴.
- An early mis-assignment of the gauge weight (ψ of weight 1 instead of 2) wrongly suggested a 10-dimensional quotient. The corrected count, 28 − 25 = 3, matches the numerics (rank 3) and the normal form.

## 9. Replay

    sh code_lower/run_all.sh

The run takes about 6 minutes on one core and uses python. The scripts in code_lower/:
- heis1.py: closed-form Heisenberg geodesics, gradients, D1, Jacobian and cokernel.
- perturb.py: weight-1 perturbations, gauge basis, SU(2) jet, PMP shooting.
- validate.py, invariants_num.py, lower_bound.py, optimize_const.py, certify_mp.py.
- crosscheck_su2.py, which uses the companion's code_upper/srdist.py read-only.
- sup_D1.py.

Next test: an interval-arithmetic version of certify_mp.py for the two stored configurations.
