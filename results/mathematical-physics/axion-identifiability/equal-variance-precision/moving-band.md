# the moving lower band edge has a sharp crossover

Keep the independently variable, even, equal-aperture-variance model of [the fixed-band note](fixed-positive-band.md) and [the boundary-band note](boundary-band.md) with calibrated relative gain, fixed upper endpoint b, and accessible x in [a_T,b] (arbitrarily small positive x when a_T=0). Assume 0≤a_T≤a_max<b, the same smooth interior lower-bound class, a fixed compact bracketing mass prior and Poisson guards. Put L=log T/log log T and α_T=log((√b+√a_T)/(√b−√a_T)). The minimax RMS r_T obeys:

1. If α_T L=O(1), r_T=Θ(L²/√T), equivalently access down to order b/L² suffices for the boundary rate.
2. If α_T L→∞, log(√T r_T/L²)/(α_T L)→1/4. This describes the leading extra cost even if a_T shrinks toward zero arbitrarily slowly or on an intermediate scale. It does not give a sharp multiplicative constant.

## Near-boundary regime

For the upper, use the [the boundary-band note](boundary-band.md) Chebyshev extreme nodes on [max(a_T,b/(m+1)²),b] for m≈cL with c>1/4. Their derivative weight norm is O(m²) by the exact alternating-weight formula and m α=O(1). The factorial approximation error is negligible. The lower bound from the larger allowable interval (0,b] remains valid under restriction to any smaller interval.

## Upper away from the crossover

At the extreme nodes on [a_T,b], Chebyshev derivative weight norm is proportional to m sinh(mα_T)/sinh α_T, bounded by C m exp(mα_T)/α_T. The upper endpoint, detuning and field support are fixed, so the factorial remainder (C b)^(m+1)/(2m+2)! times this weight norm is negligible for m=floor(cL), c>1/4. With the usual proportional exposure allocation and Lipschitz guarded ratio, normalize the RMS by L²/√T; its logarithm is at most c α_T L−log(α_T L)+O(1). This gives limsup ≤1/4 as c decreases.

## Lower with a constrained exterior Chebyshev polynomial

Begin as in [the fixed-band note](fixed-positive-band.md) with pressure-wise exact dilation at mass s0+δ, then compensate its variance by a signed bump. At that pressure write A=2|s−c_j|√a_T, B=2|s−c_j|√b, h=h0/m. The cosine coordinate Y_h(t)=(2cos(ht)−cos(hA)−cos(hB))/(cos(hA)−cos(hB)) maps the band to [−1,1]. For y0=Y_h(0)=cosh α_h, one has α_h=α_T(1+O(h²)) uniformly: use y0−1=2(1−cos(hA))/(cos(hA)−cos(hB)), the expansion of cosine differences uniformly for A≤B with A/B bounded away from 1, and the derivative of arcosh(1+u). Also |Y_h''(0)| is bounded above and away from zero uniformly.

Fix m=floor(cL), 0<c<1/4. Since mα_T→∞, choose integer k with 1≤k≤m/2, k≈1/α_h (with constants depending on a_max/b), kα_h=O(1). The polynomial
      P(y)=T_m(y)−[T_m(y0)/T_(m−k)(y0)] T_(m−k)(y)
vanishes at y0 and has sup norm O(1) on [−1,1], since the ratio of these hyperbolic cosines is uniformly bounded. Its derivative at y0 equals
      cosh(mα_h)[m tanh(mα_h)−(m−k)tanh((m−k)α_h)]/sinh(α_h).
The bracket is at least k tanh((m−k)α_h)≥k/2 for large T. Thus P'(y0)≥c_0 exp(mα_T)/α_T², using m(α_h−α_T)=O(mh²) and bounded α_T. Compose P(Y_h(t)) with the transform of a fixed smooth even normalized bump, and divide by −P'(y0)Y_h''(0). The resulting signed density has mass zero, second moment 1, band sup O(α_T² exp(−mα_T)), and each fixed smoothness norm at most (C m²)^m. The latter follows from the Chebyshev recurrence, signed translation mass O(h^−2), bounded combination ratio, and a bounded total translation budget mh=h0. The dividing factor is at least constant for large T.

Choose δ=κ exp(mα_T)/(α_T²√T) with small fixed κ. Because α_T L≫1, α_T^−2=O(L²), exp(mα_T)=T^o(1), and δ(Cm²)^m=T^(−1/2+2c+o(1))→0. Hence the exact variance compensation δ times a uniformly bounded scalar times this signed density satisfies all positivity and regularity guards. The in-band rate difference is O(δ α_T² exp(−mα_T)), so adaptive Poisson KL is O(κ²). The testing lower bound after normalizing by L²/√T and taking logarithms is at least c α_T L−2log(α_T L)+O(1). Let c increase toward 1/4 to match the upper. The same proof works along subsequences with these asymptotic conditions.

This is an ideal-model design theorem. ρ or α_T is geometric in squared inverse energy, not an instrument specification or a measured axion signal.

