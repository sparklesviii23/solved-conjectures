# A rank-two effect of trace at least 0.70 in the six-outcome contact problem

**Exact computer-assisted result.** Suppose a positive qutrit resolution consists of a rank-two effect $B$ of trace at least $7/10$ and five rank-one effects. Assume complementary positive costs on these six labels. There is a labelled orthonormal basis satisfying
$$
 \sum_{j=1}^3 \operatorname{tr}(A_{i(j)}R_j)\le
 \frac{20687}{300000}\sum_{j=1}^3\operatorname{tr}(A_{i(j)}).
$$
Repetition is allowed. The test is at $V=0.79313>v_H$ and permits arbitrary directions and prices. More generally the proof works when $B$ has a complementary pure cost and the same trace bound. This is a result on contact configurations.

**Consequence.** If the six-outcome bound at $V$ fails, the [extreme input reduction](../qutrit-pure-cost-exclusion/Result.md#reduction) yields either six rank-one effects, or the rank pattern $(2,1,1,1,1,1)$ with $0.1295<\|B\|\le\operatorname{tr}B<0.70$. The [earlier arbitrary five-outcome theorem](../qutrit-five-outcome-796/Result.md) at $0.796$ treats resolutions on fewer labels and implies the lower cutoff by filtering. A rank-three effect or two effects of rank at least two are impossible in this reduction. The general six-contact and unrestricted qutrit problems remain open.

## Verification

The [proof](Proof.md) gives the analytic reduction and positive kernels. Use the linked five-outcome and four-outcome results for the two deletion constants. For the new computation run the following in this directory with Python 3.10+ and assertions on.

~~~sh
python3 -IS constants.py
python3 -IS coverage.py
python3 -IS audit.py
~~~

[Scalar checks](constants.log) · [eight exact interval checks](exact.log) · [Gaussian rational checks, twelve direct kernel sums and five rejected mutations](audit.log). The standalone checker uses integer elimination on 43,011 positive definite matrices, including 48 blocks for kernels on the perpendicular plane. The eight closed bands in $s=3-\operatorname{tr} B$ cover $1.56$ through $2.30$. A binary argument excludes $s\le1.56$. The last band required [numerical corrections](fix.log) after the [unadjusted candidate failed](rejected.log). All eight final data files pass the same exact check.

## Numerical record

All exploratory runs are floating point. They cannot certify infeasibility or existence of a counterexample. In a separate copy with the macOS numerical environment, [search.sh](search.sh) records the commands, including the relative paths to the earlier numerical modules.

* The unmodified ordered-pair calculation with five ordinary rays missed even on [1.56 to 1.8](l18.log). Adding positive kernels gave a [positive estimate](h18.log) there and ultimately certified the first four bands. The [1.975 to 2 trial](h2000.log) missed.
* The nine independent Bernstein products at the higher geometric degree succeeded through $2.30$. [First new band](t21.log) · [2.10 to 2.20](a220.log) · [2.20 to 2.25](a225.log) · [2.25 to 2.30](a230.log).
* [Conditioning on a second eigenvalue](s2475.log), [one extra product weight](plus24.log), [first-degree endpoint factors](m1d24.log), [the larger local weight factors](a240.log), [additional radial tests](c240.log) and [selected degree-twelve vectors](s1224.log) did not give a positive estimate near $2.4$. The [radial run near 2.7](c271.log) also missed. The higher degree for a [fixed ordinary weight](e48-10.log) showed a positive estimate. [Dual diagnostics](moments.log) include unconstrained moment coordinates, which need not be physical.
* [Cyclic tests](cyclic.log) used costs with a common fivefold symmetry. [Single-pair diagnostics](ghost.log) allow costly pairs at some imaginary overlaps. No extension of these individual pairs to strict failure on an entire resolution was established.
