# Joint fourth- and fifth-jet noise margin without a contrast guard

In the [five-jet common-affine model](pass471-five-jet-identifiability.md), assume the first three science jets and all five monitor levels are exact. Only science jets four and five are noisy. Let E4,E5 be the candidate prediction differences scaled in absolute units by 8!/2,10!/2 as in the companion proof. For any two admissible candidate gains at most G_max, with d=Gm1 exact, one has
  315 d^4/G_max² * |1/G−1/G'| ≤ 6|E4|+(5/12)|E5|.
There is no lower contrast guard.

For μ≥1/4, N≤0, so 315xv |Gxu|≤|E4|. For μ<1/4 the formula for F gives N≤(1−4μ)(4−μ)≤(5/12)|F|. Thus
  315xv |Gxu|≤|E4|+(5/12)|E5−6R E4| ≤6|E4|+(5/12)|E5|,
using R≤2. Finally xv≥d²/G_max² and Gx|u|=d²|1/G−1/G'|. Choose the closest candidate in the weighted discrepancy 6|·|+(5/12)|·| on the signed, scaled fourth and fifth coefficients. If their scaled absolute observation errors are e4,e5, the estimator's inverse-gain error is at most 2G_max²(6e4+(5/12)e5)/(315d^4) by the triangle inequality. Noise in the other coefficients and monitor rates is not covered; this cannot establish tolerances for a nearly dark first jet or a laboratory receiver.

