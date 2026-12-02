# variance-ratio uncertainty and exact local identification

Keep the two fixed strictly bracketing pressures c_-<c_+, the even unknown apertures, calibrated relative gain, Poisson guards, and arbitrary independent pressure baselines. Let ν_j=E(D_j²) (twice the aperture variance) and suppose that the variance ratio is only certified to lie in [θ_-,θ_+]⊂(0,∞), rather than exactly 1. Sharp results below are about this ideal observation model.

## Exact identified interval from complete noiseless spectra

Any open real x interval per pressure analytically determines R'_j(0), with R'_j(0)=−2 A_j ν_j (s−c_j)². Thus the measured gain-corrected slope ratio R equals θ r, where θ=ν_-/ν_+, r=(s−c_-)²/(c_+−s)². Necessarily r∈[R/θ_+,R/θ_-], giving the mass interval by increasing inversion s=(c_-+√r c_+)/(1+√r), intersected with the prior. Unknown affine baselines do not affect the invariant.

This is a containment in general, not a claim that every mass is feasible for every observed spectrum. It is exact locally for a whole family of complete spectra: start from an interior baseline mass s0 and common smooth aperture with support strictly inside the guard and other nonbinding operating constraints, keeping the readout parameters fixed. At any alternate mass in a sufficiently small neighborhood, scale pressure j's spatial coordinates by d_j=|s0−c_j|/|s−c_j|. This leaves both entire spectra exactly unchanged, and the variance ratio becomes (d_-/d_+)²=r(s0)/r(s)=R/r(s), as required. Positivity, regularity, support and nonzero variance are preserved for sufficiently small shifts. Thus for small enough [θ_-,θ_+] around 1 every allowed mass in the corresponding invariant interval is realized for the same spectra, whenever that entire interval lies inside the strict deformation neighborhood. Fat support guards that prohibit dilation are outside the lower construction.

## Statistical and calibration errors

For ratio tolerance θ∈[1−τ,1+τ] with 0<τ≤τ0 small, let w_T be the uncalibrated-slope RMS bound from extrapolation for the chosen band. The estimator pretending θ=1 achieves O(τ+w_T) by applying the Lipschitz mass map to the guarded derivative ratio, because observed R=θ r and r lies in a fixed compact positive interval. A certified non-symmetric interval can instead be reported by applying the same monotone map to the confidence bounds on R and the endpoints θ_-, θ_+.

In the dilation family, a mass shift of order τ preserves every measured rate exactly while respecting the ratio tolerance. Any statistical strategy limited to these two pressures, including adaptive energy changes and arbitrarily high dose, therefore has worst-case RMS Ω(τ). The exactly equal-variance class is nested inside the stronger class and supplies the earlier adaptive statistical lower bounds. In a boundary-access band this gives the sharp uniform order Θ(τ+T^−1/2 (log T/log log T)^2). For a fixed positive band or moving edge, keep the exact statistical log order from the prior theorems and add the deterministic τ term to the corresponding calibrated upper/lower envelopes. There is no precision floor in the calibrated term alone, and no implication for a measured axion signal.

