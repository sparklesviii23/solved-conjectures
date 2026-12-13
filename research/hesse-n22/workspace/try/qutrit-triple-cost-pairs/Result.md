# Quadratic cost pairs on six contacts

This is a numerical test at \(v=79313/100000\). The exact obstruction to the fitted coefficients is in [the continuum test](../qutrit-triple-cost-continuum/Result.md).

Let \(\sum a_i P_i=I\) be a six-label rank-one POVM and \(Q_i=I-P_i\).
Write \(A_i\succeq0\), \(A_iP_i=0\), \(s_i=\operatorname{tr}A_i\), and \(B_i=2A_i-s_iQ_i\).
For a uniformly sampled ordered triple of distinct labels \(i,j,k\), set
\[
  D=a_kP_k-\tfrac14(I-a_iP_i-a_jP_j).
\]
Its conditional expectation given \(i,j\) is zero. Hence the expectation of any linear contraction of \(D\) with a quadratic function of the selected pair of costs and geometry is zero. This also applies when that contraction is multiplied by arbitrary functions of \(a_i,a_j,x=\operatorname{tr} P_iP_j\). The code sums the three choices of first slot and averages the two orientations.

The larger fit uses 252 new signed channels. They use \(\operatorname{tr}(B_iP_j)\), \(\operatorname{tr}(B_iB_j)\), \(\operatorname{tr}(B_iD)\) and related products in paired.py. The other 270 signed channels are the earlier linear matrix contractions multiplied by \(s_i\). The fit also uses angular inequalities from [the matrix test](../qutrit-matrix-distinct-six/Result.md). Only angular coefficient 79 survives rounding to units of \(10^{-11}\). The three selected prices are normalized to sum to one during the adversarial search. The homogeneous score uses the original prices when averaging over triples.

The local cost search uses a linear semidefinite oracle for binary and ternary assignments, followed by exact minimization of a scalar quadratic along each proposed segment in floating-point arithmetic. The inner problem need not be convex. The gap printed by the outer linear program concerns only the accumulated rows. At iteration 99 the gap is 0.0013643184, but three fresh or active rows already fail. On a new batch, 894 of 993 rows were evaluated. Eight failed, including five with all weights at least 0.13174 and all pair sums at least 0.38715. The other 99 have no conclusion.

For numerical reproduction use Python with NumPy, SciPy and Clarabel. From this directory run

~~~sh
export PYTHONPATH=../qutrit-triple-cost-pairs:../qutrit-pure-quadratic-envelope:../qutrit-matrix-outliers:../qutrit-matrix-distinct-six:../qutrit-matrix-game-six:../qutrit-pure-anchor-envelope:../qutrit-anchor-game:../qutrit-coherent-anchor:../qutrit-six-adaptive-library
python paired.py
python train.py ../qutrit-matrix-distinct-six/deepen trial 3 2 2 2 1 0 8 80 8737 .0000002
python train.py trial richer 3 3 3 3 1 0 8 100 42903 .00000005
python attack.py richer freshq 10 11931 10 2
~~~

See [the fit](richer.log), [the fresh rows](freshq.log) and [the implementation check](audit.log). Solver versions may change the generated cuts.
