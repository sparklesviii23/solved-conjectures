# Comparing candidate bounds for unequal rank-one scores

**Floating diagnostics only.** Fix a positive diagonal optimum $Y$ of trace three and generate contact scores $Y P_i Y/\operatorname{tr}(Y P_i)$ on resolving frames. Compare candidate basis lower bounds to a numerical upper estimate for the noisy score from the three pairs of eigenvalues. The upper estimate uses an SLSQP search. An upper estimate need not be attained by the given scores, so all failures below are failures of sufficient tests. NumPy and SciPy suffice.

* [Upper fits](best.log) record the correction parameters and a preliminary average estimate. [Binary choices](binary.log) missed the numerical benchmark even for highly anisotropic filters.
* [Linearized trace tests](linear.log) replace the trace norm of $Y\sqrt S$ by $\operatorname{tr}(Y\sqrt S)$ for the sum $S$ of three projectors, with the scalar multiplier fixed in column a or optimized in b. Both shortcuts left negative differences on the SIC examples for $d=1.4$ on the first axis.
* [The direct comparison](pretest.log) scans six frames with 80 orientations at each spectrum including the unrotated frame. The first two entries take the best triple for the full polar and a choice of rescalings. The third uses the unsquared determinant condition averaged under determinant weighting. The last uses a squared test divided by the triple length. The two averages missed in different regions, even though taking the best triple with the full polar expression met the numerical benchmark on the sample.
* [First moments](gains.log) and [squared moments without the division](gain2.log) compare two differently phased SICs. The latter agree much more closely. [A crude estimate](sec.log) missed several spectral regions. [Combining the two tests](shape.log) in the exact SIC model gave positive estimates on a coarse grid away from the scalar point.
* The [initial plane estimate](tail.log) and [tilted ellipsoid](sphere.log) comparison led to a [separate analytic proof](../qutrit-ellipsoid/Result.md).

The columns in the frame comparisons are ordered as in **frames** in [the source](../qutrit-adjugate-prices/scout.py). Run from this directory.

~~~sh
for f in best binary linear pretest gains gain2 sec shape tail sphere; do python "$f.py"; done
~~~
