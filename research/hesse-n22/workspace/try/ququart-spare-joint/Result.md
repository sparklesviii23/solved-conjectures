# Locating the limit of the unrotated ququart construction

**Floating-point diagnostics only.** These probes extend the [0.608 proof](../ququart-spare-adaptive/Result.md). None gave a cover at 0.610. A negative margin describes the chosen finite test, including its polynomial relaxation and the sampled positivity constraints when present. It gives no upper bound for measurements.

* [Trace knots](../ququart-spare-adaptive/knots.log) concentrated the price grid near one. At 0.61, some of the middle bands still had negative margins.
* [Binary plane tests](../ququart-spare-binary/test.log) added the tangent at 3/5 and evaluated the two-label inequality on the projection of ray j onto the complement of ray i. With $x,y,z$ as in the earlier proof, the new condition before bounding the prices is $s_i y-x s_j z\le((1-3\alpha)s_i-\alpha s_j)(1-x)$. All twelve probes at 0.610 and 0.612 returned negative margins for a subset of the constraints. The [fuller cutting-plane trace](../ququart-spare-binary/du.log) at minimum trace in [0.82,0.83] reached about $-1.35\cdot 10^{-4}$. It also reports the largest active dual weights of the sampled LP, using representative coordinates for Bernstein rows. These need not be physical configurations.
* [Price cutoffs](../ququart-spare-cut/scout.log) gave negative margins for all four choices at minimum trace in [0.82,0.83] and visibilities 0.610, 0.615 and 0.620. The conditional proposal switched to a cheapest label above the cutoff. The legacy verifier file in this directory of probes supplies the helpers for discovery only.
* [Joint search](main.log) treated all eleven coefficients of the ternary measurement as variables in the same band LP. It absorbs the spare mass into the probability variables. The sampled positive semidefinite constraints were augmented by Rayleigh quotients at newly detected violations. The 0.610 margin was about $-1.32\cdot10^{-4}$. A [different grid](grids.log) also returned a negative margin about $-5.01\cdot10^{-5}$. I stopped the next grid after the solver stalled.

Replay with NumPy, SciPy and highspy from this directory. The explicit grid command covers the completed case in the last log.

~~~sh
(cd ../ququart-spare-adaptive && python -u knots.py)
(cd ../ququart-spare-binary && python -u probes.py && python -u probes.py dual)
(cd ../ququart-spare-cut && python -u scout.py .61 .615 .62)
python -u fit4.py .61 .763 .82 .83 adaptive 6 8
python -u -c 'from knots import *; trygrid(".61",".82",F(83,100),3,8,True)'
~~~
