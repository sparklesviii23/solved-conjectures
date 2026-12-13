# Arbitrary pairs with one pure cost

All numerical statements here are floating-point diagnostics at \(V=0.79313\). The [fixed score](../qutrit-pure-symmetric-cone/coeff.json) has 435 coefficients in units of \(10^{-10}\). The [pair reduction](../qutrit-pure-anchor-envelope/Result.md) explains the geometry and the necessary slack inequalities.

## Free geometry and costs

The angular implementation evaluates the same quadratic score using contractions in the two horizontal dimensions. The [cross-check](audit.log) compares it with the original implementation, including random coefficient lists. The constrained local search varied four geometric parameters, nine cost coordinates and the ten parameters of a ternary dual witness. Of 998 starting points, 228 passed the numerical acceptance tests. The smallest retained score was about 0.00169416, near \(x=y=0\) with real horizontal inner product about 0.48817. See [the search log](runs.log). The remaining attempts supply no bound.

## Second moments

For a fixed geometry we relax the products of the nineteen non-geometric variables to a positive semidefinite moment matrix. The square of the sum of prices is one. Scalar determinant tests and tensor products of positive matrices give linear inequalities on the moments. Rank one would recover genuine variables. Negativity in the relaxation alone does not produce a violating cost tuple.

On 30 separated rows selected from the intermediate search and 32 further geometries, the earlier tests at levels [3](test3.log), [5](test5.log) and [6](test6.log) returned 29, 54 and 47 accepted rows and 1, 4 and 0 negatives respectively. Different rows were skipped. On [512 fresh geometries](strong.log) level 6 returned 447 accepted rows, two of them negative, with minimum about −0.0035104. The other 65 were skipped.

The negative moment data violate products of the ternary slacks. Let \(L_i\) be the three positive ternary slacks. The new sc system in blocks.py imposes
\[
  \operatorname{tr}L_i\operatorname{tr}L_j\ge0,\qquad
  (\operatorname{tr}L_i)L_j\succeq0\qquad (i\ne j).
\]
It retains plane determinants, tensor products and exterior squares. The compact system returned positive values on [both flagged geometries](compact.log). Across [the same new set](trace.log), 436 rows passed the acceptance tests with minimum 0.00243494. The other 76 were skipped. Even a full set of successful numerical solves would leave a continuum to check. The [exact certificate](../qutrit-pure-anchor-trace-witness/Result.md) deals with one such restriction.

## Replay

Run using NumPy, SciPy and Clarabel. The checkpoint interim.npz is retained for the first three tests. Conic solver status and tolerances can affect retained counts.

~~~sh
export PYTHONPATH=../qutrit-pure-quadratic-envelope:../qutrit-pure-anchor-envelope:../qutrit-anchor-game:../qutrit-coherent-anchor:../qutrit-six-adaptive-library
python formula.py
python scan.py 437 10 runs
for g in 3 5 6
do
  python testrelax.py "$g"
done
python stress.py 6 9 9961 strong
python blocks.py base P F FP T FPT
python blocks.py s sc sch scP scPh scTv
python reprobe.py sc 9 9961 trace
~~~
