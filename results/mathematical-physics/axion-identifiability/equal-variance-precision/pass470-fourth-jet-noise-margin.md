# A deterministic fourth-jet gain error bound at the sharp guard

In the [fourth-jet setting](pass469-fourth-jet-discriminator.md), suppose the first three science jets and all four affine monitor levels are exact. Only the fourth science jet h4 is observed with absolute error at most E. Restrict gains to positive values at most G_max, and retain only admissible candidates from the first-three-jet rule. If the measured R≥5/4, choosing the candidate whose predicted h4 is closer to its observation gives
  |1/G_selected−1/G_true| ≤ 40320 E / [d² ((4μ−1)(4−μ)+315 d²/G_max²)],
where d=G_true m1 is the measured normalized first science coefficient and μ=R−1. This bound holds even at R=5/4 when d>0. Errors in the other data are not covered.

Proof. Normalize first by the true gain G and use x,y,z,w,v,u from the companion fourth-jet inversion. Fix the alternative fourth moment by the exact fourth monitor rate. Combining the formulas for that moment and the Taylor intensity coefficient gives the signed prediction difference
  20160(h4_true−h4_alt)= G x u [7(2−R)²−21x(5y−R)−3(1−w)/(1−y)].
Here x=d/G and v=d/G_alt, so |G x u|=d²|1/G−1/G_alt|. The tilted W probability law has mean μ and variance nonnegative, giving
  3(1−w)/(1−y)−7(2−R)² ≥ (4μ−1)(4−μ) ≥ 0.
Also 21x(5y−R)=315 x v ≥315 d²/G_max². Thus the noise-free fourth predictions are separated by at least the denominator in the displayed bound times the gain-inverse separation divided by 20160. If the nearest-prediction rule chooses the wrong candidate, their predictions differed by at most 2E by the triangle inequality. If there is only one candidate, the rule already identifies it. The deterministic proof assumes the ideal common-affine monitor, no hardware data, and no precision claim when the calibrating first jet is nearly dark.

