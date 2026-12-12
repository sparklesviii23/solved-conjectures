# Quadratic products of qutrit basis losses

**Exact elimination lemma.** Set \(C_i=A_i-\alpha s_i I\), where \(A_i\succeq0,\ s_i=\operatorname{tr}A_i,\ \alpha=(1-v)/3\). Fix the first unit column h and its label i. Let U embed a two-dimensional orthonormal basis of its complement, \(J=U^*C_jU,\ K=U^*C_kU,\ c=h^*C_ih\). Define
\[
 T=(c+\operatorname{tr}K)I_2+J-K.
\]
The two extreme losses over completions with labels j and k are the two eigenvalues of T. Indeed the remaining projections are \(Urr^*U^*\) and \(U(I-rr^*)U^*\) for a unit vector r, so the loss is \(r^*Tr\). This allows repetitions. Every such loss is strictly positive if and only if both \(\operatorname{tr}T\) and \(\det T\) are positive. The determinant alone would miss the negative definite case.

In particular, for a strict separator,
\[
 0<\det T=c^2+c(\operatorname{tr}J+\operatorname{tr}K)
       +\operatorname{tr}(JK)+\det J+\det K.
\]
This follows from the two-dimensional characteristic identity. It is quadratic in the costs, independent of the complementary basis. With \(Q=I-hh^*\), \(\operatorname{tr}(JK)=\operatorname{tr}(C_jQC_kQ)\) and \(\det J=h^*\operatorname{adj}(C_j)h\) by the cofactor formula in the completed basis. The formula becomes quartic homogeneous in an unnormalized h after multiplication by \(\|h\|^4\) and evaluation at \(h/\|h\|\). It is exact for each h. A finite list of h gives necessary tests only.

## Floating-point attempts at the sharp bound

These runs ask for a contradiction to separation via a sum over ordered triples of distinct slots of an equal-weight nine-contact frame. They are restricted tests. No run below gives a certificate. In the [linear model](../qutrit-distinct-witness/family.py) the conditional mean of \(P_k\) at fixed i,j is \((3I-P_i-P_j)/7\). The [angular kernels](../qutrit-distinct-witness/spin.py) restore the diagonal of the full conditional square by adding the two self-products divided by 14. The sharp fit uses independent and dependent Hesse triples with ratio 6 to 1 and numerical first-order conditions.

For the quadratic fit write \(B_i=A_i-s_i(I-P_i)/2\). We use homogeneous coordinates z for the three compressed two-by-two costs and relax \(zz^\top\) to \(W\succeq0\). Normalize by the squared total trace. For each trace functional \(s_i\) require \(Ws_i\) to satisfy the linear losing tests for ternary and binary effects. Each ternary dual gauge is separate. The model also requires nonnegative two-by-two determinants and positive semidefinite tensor products of distinct costs and their partial transposes. See [qsol.py](../qutrit-decorated-draws/qsol.py).

The [quadratic witnesses](../qutrit-decorated-draws/colors.py) include linear witnesses multiplied by the marked trace, zero conditional moments multiplied by pair costs, and conditional squares of features weighted by \(s_i,\ s_j-s_i,\operatorname{tr}(B_iP_j),\operatorname{tr}(B_jP_i)\). [products.py](products.py) adds pairwise products of ten losses from the polar, three anchored polar and six binary choices. It also adds the determinant at 18 assigned pivots. The last run adds a list of 24 further determinant evaluations, some repeated, and requires the four polar or anchored loss functionals times W to pass the linear tests.

| Run | Last regularized objective | Last sampled maximum |
|---|---:|---:|
| [Linear, smaller](../qutrit-distinct-witness/small.log) | .019003 | .019003 |
| [Linear, larger](../qutrit-distinct-witness/big.log) | .006170 | .006286 |
| [Quadratic](../qutrit-decorated-draws/q1.log) | .00190949 | .00371041 |
| [With products](prod.log) | .00052133 | .00274055 |
| [With extra tests](extra.log) | .00047840 | .00159981 |

The last three rows use the same 549 coefficients. The reduction in regularized objective measures a change in a sampled optimization problem. It is not a visibility gain. There were 90 sampled geometries and 80 returned oracle points on each last iteration. The number of returned points need not equal the number of geometries since the local constraints can be infeasible, and the search also discards unreliable solves. The [sanity check](sanity.log) compares 540 products to eigenvalue calculations with maximum error below \(8\cdot10^{-15}\). [Cost tests](../qutrit-decorated-draws/sanity.log) include a tight nine-ray example. Separate linear tests with a requested unit margin ended with positive sampled maxima at [.75](../qutrit-distinct-witness/open.75.log), [.76](../qutrit-distinct-witness/open.76.log), [.77](../qutrit-distinct-witness/open.77.log), [.78](../qutrit-distinct-witness/open.78.log) and [.79](../qutrit-distinct-witness/open.79.log).

## Replay

From this directory use Python with NumPy, SciPy, CVXPY and Clarabel. Output paths for saved trial iterates are optional. These are exploratory computations and platform-dependent last digits are expected.

~~~sh
cd ../qutrit-distinct-witness
export PYTHONPATH=../qutrit-operator-moments
python3 spin.py 4 5 1 50 18
python3 spin.py 6 8 2 50 18
for v in .75 .76 .77 .78 .79
do
  VS=$v CAP=2000 PEN=1e-6 TOL=.001 python3 spin.py 4 5 1 50 21 0
done
cd ../qutrit-decorated-draws
export PYTHONPATH=../qutrit-distinct-witness:../qutrit-operator-moments
python3 qsol.py
python3 colors.py
ST=1 python3 seek.py 3 4 1 50 32
cd ../qutrit-loss-products
export PYTHONPATH=../qutrit-decorated-draws:$PYTHONPATH
python3 products.py
TERMS=3 ST=1 python3 products.py 3 4 1 50 32
TERMS=7 EXTRA=1 ST=1 python3 products.py 3 4 1 50 42
~~~
