# Quadratic prices on independent qutrit draws

**Floating-point negative results.** Six-contact test at 0.79313. Neither fitted score clears the fresh local tests. The rows below describe individual triples and need not extend to a resolving frame. There is no counterexample to N22 here.

In a putative separator let \(p_i=a_i/3\), \(\sum p_iP_i=I/3\), \(A_i\succeq0,\ A_iP_i=0,\ s_i=\operatorname{tr}A_i\). Take three independent draws with replacement. Keep equality flags for repeated labels. Use
\(B_i=2A_i-s_i(I-P_i)\).
The fit seeks a homogeneous quadratic score in the costs that has nonpositive average by construction and is positive on every locally losing triple after normalizing the three price traces to sum to one. The local cone uses all binary bases and the three-label unit-trace SDP in [triples.py](../qutrit-matrix-game-six/triples.py). It is sampled by conic linear optimization and conditional-gradient searches for adverse prices. This procedure can miss minima.

The [first version](../qutrit-iid-cost-grams/features.py) includes the following terms.

* Conditional contractions with the centered third draw and arbitrary signed coefficients. The pair polynomials use shifted Chebyshev polynomials in the squared overlap. Repeated-label flags involving just the two conditioning variables are allowed.
* Negative conditional Gram terms, using scalar prices, traceless costs, tangent matrices, and higher angular kernels. With a fixed center i and two further independent labels j,k, the kernel of two copies of a feature has nonnegative mean by squaring the mean feature. If the feature vanishes on the center, multiplying by \(1/5-\mathbf1_{j=k}\) gives a nonpositive expectation by Cauchy on the five remaining labels. Angular features use complex sphere kernels with Jacobi polynomials.
* Trace and matrix terms weighted by \(1/6-\mathbf1_{j=k}\), using \(\sum p_i^2\ge1/6\).

[average.py](average.py) adds the scalar \(t=\sum p_is_i\), zero-mean differences \(s_k-t\), signed contractions involving t, and kernels that use t. At six it uses the necessary inequalities \(\sum p_i^2>.168,\ \sum p_i^2s_i<(.55/3)t\) from the [weight window](../qutrit-six-weight-window/Result.md) and [cost moment](../qutrit-six-cost-moment/Result.md). The single and pair lower screens .1295 and .3868 for the physical weights are weakened forms of [the filtering estimates](../qutrit-six-filter-cuts/Result.md). The optional extra pair screens were used in the audit. The saved mean fit has its extra-pair option off.

The mean oracle restricts the allowed t by averaging binary inequalities. For instance, assigning the exact column \(P_j\) to j and its complement to i gives
\[
 b_{ij}=(1-2\alpha)s_i-\alpha s_j-\operatorname{tr}A_iP_j\ge0,\qquad
 \sum_j p_j b_{ij}=2Vs_i/3-\alpha t.
\]
Keep the contributions of known distinct labels with their weight lower bounds. Swapping the roles and dropping unknown nonnegative evaluations gives another bound. Starting rows in the mean search include heuristic initializations of t. The reported objective is only the finite LP value. Fresh tests use the mean oracle.

## Results

| fit | training geometry count | restricted gap | fresh rows below −1e−7 | minimum |
| --- | ---: | ---: | ---: | ---: |
| [dense](../qutrit-iid-cost-grams/dense.log) | 710 | 0.000979929 | [43 / 1138](../qutrit-iid-cost-grams/fresha.log) | −0.0187670 |
| [global price mean](base.log) | 492 | 0.000003213 | [119 / 1138](fresh.log) | −0.00108618 |

Both minima occur on coplanar triples. The first has squared overlaps near (.31818, .31818, .29001), the second near (.04545, .04545, .82645). The [direct recalculation](checks.log) prints the coordinates, costs, and residuals. The scores use different normalizations. The fresh grid has 1,198 rows, including repeated symmetric tests. The oracle returned prices on 1,138 of them. A missing row carries no feasibility conclusion.

The earlier [diagonal and fixed-direction pilot](../qutrit-iid-cost-grams/pilot.log) reached zero. [Adaptive Gram directions](../qutrit-iid-cost-grams/cones.log) gave a small positive finite value while missing new prices. [Refitting](../qutrit-iid-cost-grams/a1.log) after appending 140 rows to the dense run brought the restricted value to \(1.27\cdot10^{-8}\) at iteration 9, with further missed prices. The next LP was stopped after more than ten minutes without a new iterate. No infeasibility or upper bound for the full cone follows.

## Replay

From this directory use Python 3.11 or newer with NumPy, SciPy and Clarabel. Original versions were Python 3.13.5, NumPy 2.5.5, SciPy 1.18.1, Clarabel 0.11.1. The short check rebuilds the scores on the saved prices. The two audits evaluate finite resolved frames and arbitrary complementary costs.

~~~sh
export PYTHONPATH="../qutrit-iid-cost-grams:../qutrit-matrix-game-six:../qutrit-pure-anchor-envelope:../qutrit-anchor-game:../qutrit-coherent-anchor:../qutrit-six-adaptive-library"
python3 ../qutrit-iid-cost-grams/features.py
python3 average.py
python3 replay.py
~~~

See [cost audit](../qutrit-iid-cost-grams/audit.log), [mean audit](audit.log) and [score replay](checks.log). The following additional commands run fresh oracle searches and the two final fitting passes. Solver-dependent results can differ. The last command intentionally stops after ten LP iterations.

~~~sh
python3 stress_mean.py base rerun_mean 9 992 1 36 3
python3 refine_mean.py initial rerun_fit 65 6 4 4 0 0
cd ../qutrit-iid-cost-grams
python3 stress.py dense rerun_dense 9 992 1 36 3
python3 combine.py dense fresha rerun_seed 140
python3 refine.py rerun_seed rerun_refit 10 6 6 6 1 1
~~~
