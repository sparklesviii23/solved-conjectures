# An exact collision obstruction at six contacts

The rounded [quadratic candidate](../qutrit-triple-cost-pairs/Result.md) fails its local test at \(v=79313/100000\). The counterexample concerns this specific local score. It does not refute the Hesse conjecture.

## Exact example

Use \(q=(e_0,e_1,e_1)\), \(a=(87/100,97/500,97/500)\), and \(A_i=s_i[e_2]\) with \(s=(77/100,23/200,23/200)\). Here \([u]=uu^*\). These three effects admit a rank-one completion with three more effects, since the residual is diagonal with entries \(0.13,0.612,1\). The selected weights pass the individual floor and pair-sum screens. The two coincident effects can be merged, so a global bad frame would contradict the five-label bound.

Let \(\alpha=20687/300000\). For any orthonormal basis \(u_j\) with any labeling \(\ell(j)\) by the selected labels the shifted loss is
\[
  \sum_j s_{\ell(j)}(|\langle u_j,e_2\rangle|^2-\alpha)
  \ \ge\ (1-\alpha)\min_i s_i-2\alpha\max_i s_i
  =52603/60000000.
\]
Indeed the three squared projections are a probability vector. For fixed labels a linear function attains its minimum at a vertex. The bound is attained by placing the cheapest label on \(e_2\) and a most expensive label on each remaining vector. This checks all binary and ternary assignments, including repetitions.

The file quadratic.json stores integer coefficients in units of \(10^{-11}\). For each ordered permutation let \(X,Y\in\{0,1\}\) denote the first two coordinate indices and \(x=1_{X=Y}\). The diagonal of \(D\) in the paired construction is delta in collapse.py. The contractions \(E,f,g,h\) are the trace, entries \(X,Y\) and \(xf\). The two biased cost contractions are \(d_i=-s_i(1-x)\), \(d_j=-s_j(1-x)\). Also
\[
 \operatorname{tr}(B_iB_j)=s_i s_j(1+x),\quad
 \operatorname{tr}(B_iD)=s_i(D_{22}-D_{1-X,1-X}),\quad
 \operatorname{tr}(B_iP_jD)=d_i g .
\]
The remaining terms with \(B_iP_jP_i\) and \(A_iP_jP_i\) vanish. The sole surviving angular channel has a factor \(\sqrt{x(1-x)}\) on each contributing edge and vanishes on this configuration. The verifier expands the 522 signed terms, sums the six permutations with factor \(1/2\) and checks the score
\[
 -3145615566945418389133127423/62500000000000000000000000000 < -0.0503 .
\]

Run the standard-library verifier from this directory.

~~~sh
python3 -IS collapse.py
~~~

See [exact output](collapse.log).

## Numerical discovery and cross-checks

An independent vectorized expansion of the score and a constrained search over both angles and costs gave 129 retained points in 536 attempts. The lowest value was about \(-0.11854\) near a collision. Failed attempts provide no bound. The rational sample above was chosen separately for direct checking. See [search](hunt.log), [implementation checks](audit.log) and [rounding](export.log). With NumPy, SciPy and Clarabel run

~~~sh
export PYTHONPATH=../qutrit-triple-cost-pairs:../qutrit-pure-quadratic-envelope:../qutrit-matrix-outliers:../qutrit-matrix-distinct-six:../qutrit-matrix-game-six:../qutrit-pure-anchor-envelope:../qutrit-anchor-game:../qutrit-coherent-anchor:../qutrit-six-adaptive-library
python fast.py
python optimize.py
python hunt.py 8192 8 hunt
python export.py
~~~
