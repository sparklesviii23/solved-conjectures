# Interval certificate for the obstruction ℓ_C ≠ 0 (WAVE2_IMAR-12, lower bound)

This file closes gap 1 of analysis_lower.md §7. That gap was the floating-point evaluation of ℓ_C.

## Result

Both stored configurations give a certified nonzero obstruction. The configurations are best_config_su2.json (C1) and best_config_chiamp.json (C2). Each JSON coordinate is read as the exact binary double.

Enclosures are at 60 digits. Every interval has width ≤ 2.3·10⁻⁴⁵. The digits below are common to both endpoints.

| quantity | C1 (su2-optimal) | C2 (χ-optimal) |
|---|---|---|
| ℓ_C(Y_SU2) | 2.9606385836638971677e-3 | 9.6273717148288425307e-4 |
| ℓ_a = ℓ_C(g = x²) | 3.0313523487202747747e-2 | −2.1835815563076969301e-2 |
| ℓ_b = ℓ_C(g = 2xy) | 3.0094642414626618954e-2 | −2.5467839887344041811e-2 |
| ℓ_c = ℓ_C(g = y²) | 5.2141395167640182654e-3 | 3.3388661620871580338e-2 |
| A_C = (ℓ_a+ℓ_c)/12, per unit κ | 2.96063858366390e-3 | 9.62737171482884e-4 |
| B_C = \|(ℓ_c−ℓ_a, ℓ_b)\|/4, per unit χ | 9.79689548326331e-3 | 1.52035229239144e-2 |

- The sign of ℓ depends on the sign of n. Here n is normalised so that n_{r0} = +1. analysis_lower.md uses the SVD sign, which gives −2.96e-3 for C1. Only |ℓ| matters.
- **Consequence.** These normalisations are used: κ = 6(a+c), χ = 2√((a−c)²+4b²), g = ax²+2bxy+cy². Then

      Λ(κ,χ) ≥ max( 2.9606·10⁻³|κ| + 9.7968·10⁻³ χ ,  9.6273·10⁻⁴|κ| + 1.52035·10⁻² χ ) > 0  for (κ,χ) ≠ 0.

  Both forms use sup over rotations α of |Aκ + Bχ cos(2α+β)|, which equals |A||κ| + Bχ.

## Regular-pair hypothesis (certified)

All 15 pairs of each configuration have p_i⁻¹p_j off the z-axis. The Heisenberg cut locus of the origin is the z-axis.

All 15 geodesic angles θ = cL satisfy |θ| < 2π with margin. The first conjugate time is also 2π/|c|, so every minimiser is unique and non-conjugate. Hence Δ̂ is real-analytic near C.

| | C1 | C2 |
|---|---|---|
| min_ij r_ij = \|horizontal part of p_i⁻¹p_j\| | ≥ 0.11364 | ≥ 0.32605 |
| min_ij r_ij / d̂(p_i,p_j) | ≥ 0.0634684713 | ≥ 0.1957017647 |
| max_ij \|θ_ij\| / 2π | ≤ 0.9399856199 | ≤ 0.8296216893 |
| min_ij \|θ_ij\| | ≥ 0.16235 | ≥ 0.12794 |
| max_i d̂(0,p_i) | ≤ 0.97000000000000004 | ≤ 0.97000000000000004 |

- rank J = 14 is certified; see "Cokernel" below.
- For comparison, the floating-point values are σ₁₄(J) = 0.0966 for C1 and 0.0653 for C2.

## What is enclosed and how (certify_iv.py)

1. **Pair data.** w = p_i⁻¹p_j, r² = x²+y² and m = z/r² are computed in interval arithmetic from exact inputs.
2. **θ.** θ is the root of μ(θ) = m with μ(θ) = (θ − sin θ)/(8 sin²(θ/2)).
   - μ is odd and strictly increasing on (−2π, 2π). Proof: μ = (θ − sin θ)/(4(1−cos θ)), so μ′ = N/(4(1−cos θ)²) with N = 2 − 2cos θ − θ sin θ.
   - Put θ = 2t: N = 4 sin t (sin t − t cos t). Here (sin t − t cos t)′ = t sin t > 0 and the value at 0 is 0, so N > 0 for t ∈ (0, π).
   - So a bracket [a,b] with μ(a) < |m| < μ(b), checked in intervals, encloses the unique root. The bracket has width 2·10⁻⁴⁸.
3. **Closed forms.**
   - L = rθ/(2 sin(θ/2)) and c = 2 sin(θ/2)/r.
   - e^{iφ} = (x+iy)/r · e^{−iθ/2} and e^{i(φ+θ)} = (x+iy)/r · e^{iθ/2}.
   - This last form is algebraically the same as heis1.geod_params.
   - Check: the geodesic evaluated at t = L encloses q in all 3 coordinates, for every pair.
4. **Gradients.** ∂_q d = λ(L) and ∂_p d = −λ(0), with λ = h₁dx + h₂dy + c(dz + (y/2)dx − (x/2)dy).
5. **D1 without quadrature.**
   - x, y, z along γ, u₁, u₂ and λ are finite sums Σ a_{kj} t^k e^{ijct} with interval-complex coefficients. Here z contains the term t/(2c).
   - The Y fields are polynomials with rational coefficients, so the integrand λ·(u₁Y₁+u₂Y₂)(γ) is again such a finite sum. It is expanded exactly.
   - Each term is integrated in closed form: ∫₀^L t^k e^{iωt} dt with ω = jc ≠ 0, by the recurrence J_k = L^k e^{ijθ}/(iω) − (k/(iω)) J_{k−1}; for j = 0 the integral is L^{k+1}/(k+1).
   - So there is no quadrature error. The imaginary part is checked to enclose 0.
6. **Cokernel.**
   - v = (−y_i, x_i, 0)_{i=1..5} is the rotation generator, so Jv = 0 exactly by rotation invariance of Δ̂. The enclosure of Jv contains 0, with |·| ≤ 5.5·10⁻⁴⁸.
   - Drop a column k with v_k ≠ 0 (certified) to get J_S (15×14). Fix a row r₀ and set n_{r₀} = 1.
   - The other 14 entries solve Mᵀn′ = −(row r₀ of J_S)ᵀ, where M is J_S without row r₀. They are enclosed by the Krawczyk/Rump test on A = Mᵀ with R = mid(A)⁻¹.
   - The test gives ‖I − RA‖_∞ ≤ 6.8·10⁻⁴⁷ (C1) and 8.8·10⁻⁴⁷ (C2), plus the inclusion K(box) ⊆ box.
   - This proves A nonsingular for every matrix in the enclosure, hence rank J_S = 14 = rank J, and n is unique up to scale.
   - Lemma: n·J = 0 also on column k. Indeed 0 = nᵀJv = v_k (nᵀJ e_k), since nᵀJ_S = 0. So coker J = span(n). The enclosure of nᵀJ contains 0 on all 15 columns.
7. **Obstruction.** ℓ = n·D1/(2|n|₁), using rigorous interval absolute values.

**Trust base.** The certificate relies on the following, and on nothing else:
- mpmath 1.3.0 `iv` interval arithmetic (outward rounding for +, −, ×, ÷, sqrt, sin, cos, π);
- the analytic facts in step 2;
- the standard description of Heisenberg minimisers: off-axis targets have a unique minimiser, with |cL| < 2π;
- rotation invariance in step 6.

Floating point is used only to choose brackets, r₀, k and R. Any choice that passes the interval tests is valid.

## Re-derivation of the formulas (task 1)

The following checks were made by hand.
- The geodesic γ₀ solves the X̂-control system: z′ = (xy′ − yx′)/2 gives z = (ct − sin ct)/(2c²).
- The covector λ satisfies the Hamiltonian equations for H = ½(h₁²+h₂²). This checks λ̇_x = −c u₂/2, λ̇_y = c u₁/2, h₁ = u₁, h₂ = u₂ and h₃ = c.
- The endpoint gives |w| = 2|sin(θ/2)|/|c| and z/r² = μ(θ). The on-axis value is √(4π|z|).
- D1 = −∫⟨λ, u₁Y₁+u₂Y₂⟩ dt is the Pontryagin first variation of the same control, followed by endpoint correction with ∂_q d = λ(L).
- The SU(2) field d/ds ψ(ad) = A₁/2 + (A₀A₁+A₁A₀)/12 is exact. Every higher Bernoulli term contains A₀² = 0 or has B₃ = 0.
- The decomposition ℓ = (ℓ_a+ℓ_c)κ/12 + ⟨((ℓ_a−ℓ_c)/2, ℓ_b/2), (a−c, 2b)⟩ holds. Rotating C by α rotates (a−c, 2b) by 2α, which gives B_C = |(ℓ_c−ℓ_a, ℓ_b)|/4 per unit χ.

The following are machine checks and are consistent:
- The interval D1 midpoints agree with heis1.D1 (200-point Gauss–Legendre) to ≤ 5.3·10⁻¹⁵ on all 60 (pair, field) values.
- D1 agrees with finite differences of the independent PMP shooter on the 4 most near-cut pairs (|θ| up to 5.906), for the a, b and c fields. The difference is ≤ 8·10⁻⁸, which is the FD/shooting tolerance.
- D1(p,q) = D1(q,p) on 4 pairs (field a): the enclosure of the difference contains 0.
- All 25 gauge directions give enclosures of ℓ that contain 0, with |·| ≤ 3·10⁻⁴⁵.
- ℓ_SU2 − (ℓ_a+ℓ_c)/12 contains 0, with width ≤ 4.7·10⁻⁴⁶, on both configurations. This is consistent with the SU(2) jet being (a,b,c) = (1/12, 0, 1/12) mod gauge, i.e. κ = 1 and χ = 0. It is a consistency check, not a proof of that identity.
- Precision independence: the dps 30, 60 and 100 enclosures are nested and agree.

## Discrepancies found

1. **Rounding in the headline constant.** The analysis states Λ ≥ 2.96·10⁻³|κ| + **0.98**·10⁻² χ. The certified B_{C1} = 9.7969·10⁻³ is *less than* 0.98·10⁻². The correct statement is Λ ≥ 2.96·10⁻³|κ| + 0.979·10⁻² χ. The constants 2.96·10⁻³ (A_{C1} = 2.96064·10⁻³) and 1.52·10⁻² (B_{C2} = 1.52035·10⁻²) are correct.
2. **Wrong configuration in the "40-digit" value.** The 40-digit value 2.9606385836638971946e-3 in analysis §5 belongs to the *decimal* configuration. certify_mp.py parses `repr(double)` strings. The stored binary doubles give 2.9606385836638971677e-3.
   - Rerunning with decimal input (check_iv_precision.py 60 dec) reproduces …71946 exactly.
   - Either value is a valid certificate. The certificate here is for the exact binary configuration.
3. **κ, χ normalisation.** The docstring of perturb.gamma2_pert still says κ = 2(a+c) and χ = 2√(b²+(c−a)²) (BBL Lemma 9). The analysis and optimize_const use κ = 6(a+c) and χ = 2√((a−c)²+4b²).
   - The quoted χ is rotation-invariant only if g = ax² + **b**xy + cy², not 2bxy. That is a likely source of the mismatch.
   - Positivity of Λ is unaffected. The numerical constants per unit κ, χ depend on which normalisation of ABB's invariants is adopted.
   - Under κ = 2(a+c), the C1 constant would be (ℓ_a+ℓ_c)/4 = 8.88·10⁻³.
4. **Matrix shape.** The full Jacobian is 15×15 of rank 14, with kernel equal to the rotation generator. The 15×14 matrix is J_S, J with one column removed. No error in the analysis; the brief says "15×14".
5. **Precision bug, fixed.** The bisection in theta_root originally used a fixed 230 iterations, which is too few for dps > 65. It now uses int(3.4·dps)+30. Results at dps 60 were unaffected.

Nothing in the formulas (distance, gradients, D1, cokernel) was found to be wrong.

## Remaining gaps (not touched here)

This certificate is about the finite computation only. analysis §7 items 2–5 are unchanged:
- (A) and (B1) are sketched, not written in full;
- the Le Donne–Ottazzi statement was not re-read;
- the BBL normal-form normalisation is item 3 above;
- the κ = χ = 0 non-flat case is not treated.

## Replay

    cd code_lower
    PY=python
    $PY certify_iv.py                  # ~8 s; prints enclosures, writes certificate_iv.json (+ certify_iv.log via run_all.sh)
    $PY check_iv_vs_float.py           # interval closed form vs float quadrature
    $PY check_iv_precision.py 30; $PY check_iv_precision.py 100; $PY check_iv_precision.py 60 dec
    $PY check_D1_nearcut.py            # D1 vs FD of PMP shooting, near-cut pairs (~1 min)

These commands are also appended to run_all.sh.
