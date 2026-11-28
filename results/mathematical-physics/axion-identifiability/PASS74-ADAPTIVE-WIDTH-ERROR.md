# Error propagation with a certified exterior bracket

Suppose each of the Pass74 width estimates has absolute error at most eta, also at the adaptively chosen third offset. Write d=c_R−c_L and impose ell≥ell_min>0, ell≤ell_max, p' between m>0 and M, and |p''|≥kappa>0 over the aperture with fixed sign. With eta≤d ell_min/4, ellhat=(What_L+What_R)/d≥ell_min/2. At the measured center chat=c_L+What_L/ellhat,
  |chat−c_*|≤eta/ellhat≤2eta/ell_min,
because the numerator before dividing by ellhat is a convex signed combination of the two exterior errors, using weights (c_*−c_L)/d and 1 minus that. W(c) is ell-Lipschitz over ALL offsets: it is the supremum of phase differences, each affine with slope of magnitude ≤ell.

Use the feasible parameter set of worlds matching all three estimates within eta, holding the actual chosen chat fixed. On simultaneous success it contains the truth. For any worlds 1 and 2 in this set, |ell1−ell2|≤4eta/d, |c*1−c*2|≤4eta/ell_min, and |Q(a1,ell1)−Q(a2,ell2)|≤2eta+4ell_max eta/ell_min. For fixed ell in the aperture, |Q_a|≥k0=kappa m² ell_min²/(8 M²), since tbar is at least m ell/2 away from either p endpoint, x=p⁻¹(tbar) is at least m ell/(2M) from either z endpoint, and the secant gap has magnitude ≥kappa(x−a)(b−x)/2. Also |Q_ell|=(x−a)(p(b)−tbar)/ell≤ell_max M. Compare both worlds at min(ell1,ell2), admissible at either a, giving
  |a1−a2| ≤ (2eta+4ell_max eta/ell_min+4ell_max M eta/d)/k0.
The mass diameter adds ≤4eta/ell_min+M|a1−a2|+4M eta/d, from tbar's Lipschitz bounds in a and ell. No assumption chat remains resonant is needed for this inference, though it does if 2eta/ell_min<m ell_min/2.

This is a conditional width-calibration theorem; exact widths require edge information, and arbitrary full-support fields have no uniform finite-band width estimator. A measured pressure range that fails to furnish both exterior brackets invalidates this protocol. No claim about existing CAST hardware, novelty, or experimental performance.
