# Quadratic cost tests on six balanced contacts

**Floating-point negative result.** The sampled local search did not give a proof at $v_H=(1+4\cos(\pi/9))/6$. The separate [balanced quartet certificate](../qutrit-six-balanced/Result.md) proves the contact theorem for this class at the higher value 0.794. This comparison tests a method, and cannot disprove the conjecture.

## Method

The triples used for the search have a local Gram matrix $0\preceq G\preceq2I$, the necessary range for a balanced six-contact frame. The numerical filter allows $10^{-9}$ slack at the upper face. For one marked cost, use the conditional centering $(2I-P_i-P_j)/4$ for the third ray and the row centers $1/5,2/5$. The restoration term of the symmetrized pair covariance has denominator 8. There is no need to identify the six rays with the Hesse SIC. The Hesse point in the product unit test is a separate numerical control.

Fix a local triple. The [loss-product identity](../qutrit-loss-products/Result.md) gives a nonnegative determinant for any prescribed first column of a hypothetical strictly losing labelled basis. The quadratic oracle also tests the pairwise products among the losses of the polar basis, three bases obtained by anchoring a ray and orthonormalizing the remainder, and six binary assignments. With TERMS=3 this gives 45 cross-products and 18 determinant products. The lifting has 78 coordinates for symmetric products of 12 real cost coordinates. The [numerical unit test](verify.log) compares 540 products to the two exact eigenvalue expressions evaluated in double precision.

The program fits shared coefficients using finitely many local adversary problems. It skips failed local solves and filters residuals. The main quadratic loop uses a positive slack variable and a penalty on coefficients. The returned local costs or lifted moments need not be consistent between triples. Positive residuals certify neither an actual violating frame nor infeasibility of the full search.

## Observations

- The [linear fit](linear.log) clears all 324 retained responses on 431 training triples. A new [3,500-triple sample](hold.log) gives 28 positive responses among 2,366 retained. The largest lies near a coplanar triple with squared overlaps $(0.3361,0.3454,0.3148)$.
- The [first quadratic search](prod.log) still has a maximum reported value about $0.00354$ at the iteration limit. The [boundary-enriched search](prod2.log) ends near $0.224$. Their respective input sets have 123 and 343 triples. Neither run converged to a useful certificate. Differences of scale and samples prevent using these two values as a direct performance comparison.
- A [larger linear search](failure.log) encountered a solver error. The [norm-budget variant](bud.log) enforces a coefficient budget of ten. It clears 582 retained responses among 698 training triples, then gives 91 positive responses among 2,634 retained on the [new sample](hold2.log). Solver inaccuracy warnings are retained in the logs.

## Replay

Use Python with NumPy, SciPy, CVXPY and Clarabel. The two small saved coefficient arrays suffice to rerun the held-out diagnostics.

~~~sh
export PYTHONPATH=../qutrit-operator-moments
python products.py
python hold.py
python - <<'PY'
from hold import *
from points import testset
c=np.load('bud.npz')['c']
assess(testset(190),c,4,5,1)
assess(points(3500),c,4,5,1)
PY
~~~

For rediscovery use the same path. The last command encountered the solver error reported above. Numerical trajectories may vary.

~~~sh
TOL=.0005 SAVE=linear python spin.py 3 4 1 270 36 0
TERMS=3 SAVE=prod ST=1 python products.py 3 4 1 200 33 0
EDGE=1 TOL=.001 TERMS=3 SAVE=prod2 ST=1 python products.py 3 4 1 48 32 0
EDGE=1 TOL=.000001 SAVE=bud python budget.py 4 5 1 190 44 0
EDGE=1 TOL=.001 SAVE=lin2 python spin.py 4 5 1 190 35 0
~~~
