# Two independent overlaps and either real sign

**Exact local theorem at \(V=79313/100000\).** Let \(t[e_0]\) be a positive anchor cost. For arbitrary \(x,y\in[0,16/25]\) and \(\sigma\in\{-1,1\}\) put
\[
 q_1=(\sqrt x,\sqrt{1-x},0),\qquad q_2=(\sqrt y,\sigma\sqrt{1-y},0).
\]
Use any positive semidefinite costs \(A_i\) on the complementary planes of \(q_i\). Suppose every labeled basis on the three labels has nonnegative shifted loss, with shift \((1-V)\operatorname{tr}A/3\) per column. The [435-term score](../qutrit-pure-symmetric-cone/coeff.json) is at least
\[
 10^{-4}\left(t^2+\sum_{i=1}^2(a_i^2+b_i^2+|c_i|^2)\right).
\]
Here \(a_i,b_i,c_i\) are the diagonal and upper off-diagonal entries in the frames below. With unit total price the bound is at least 1/50000. The result extends the [one-dimensional argument](../qutrit-pure-anchor-trace-witness/Result.md). It requires transverse inner product \(+1\) or \(-1\) in the gauge used to define the score. It does not settle the general complex disk of transverse inner products.

## Proof

Use the nineteen real variables, three binary pairs in both orders, three ternary slacks and 63 quadratic matrix tests of the one-dimensional argument. Parameterize each slot independently by \(w\in[0,1/2]\) and a sign \(\epsilon=1,\sigma\) in the first and second slot respectively. Write
\[
 U=1+w^2,\quad S=2w/U,\quad C=(1-w^2)/U,\qquad
 q=(S,\epsilon C,0),\quad h=(C,-\epsilon S,0),\quad \eta=\epsilon e_2.
\]
Use the complementary frame \((h,\eta)\). Since \(S^2\) is increasing from 0 to \(16/25\), the parameter square covers both claimed intervals.

For each slot, append to the variable vector \(X\) the six coordinates
\[
 aS^2,\quad \epsilon aSC,\quad\epsilon C\Re c,\quad S\Re c,\quad
 \epsilon C\Im c,\quad S\Im c.
\]
Then every entry of the ambient cost is linear in the enlarged vector. In particular its first row is \((a-aS^2,-\epsilon aSC,\epsilon Cc)\), and its second row ends in \(-Sc\). The quadratic tests become constant quadratic forms in 31 variables. The [exact expansion](lifted.py) obtains the 31-variable matrices by polarization and then substitutes their univariate factors.

For the score, if the second slot has parameters \(y=S_2^2\), the free factors in the first slot are \(y-1/3,\sigma S_2 C_2,(1-y)/2\). The other six free factors vanish. The second slot interchanges the roles. The three vector and tensor kernel factors are \(\sigma,1/2,1\) on the price and diagonal coordinates, and \(\sigma,2,2\) on \(\Re(c_1\bar c_2)\). The scalar degree-\(k\) kernel is \(\sigma^k\). These identities follow by substitution into [the original contractions](../qutrit-pure-quadratic-envelope/features.py). The coefficients are unchanged and expressed in units of \(10^{-10}\).

Denote the score by \(H\) and the quadratic tests by \(T_j\). With fixed symmetric multipliers form the real matrix of
\[
  2U_1^8 U_2^8\left(H(X)-10^{-4}\|X\|^2-
  \sum_{j=1}^{63}\langle Z_j,T_j(X)\rangle\right).
\]
This polynomial has degree at most 16 in each coordinate. The largest degree comes from a degree-four Chebyshev factor in one squared overlap. The factor involving the other overlap is separate. A test involves products of at most two appended functions. Thus the denominator divides \(U_1^8 U_2^8\). The sign test uses exact separated products of univariate polynomials.

The two files [left.json](left.json) and [right.json](right.json) store the signs −1 and +1 respectively. Nodes specify two rational parameter coordinates and flattened symmetric integer multipliers in units of \(10^{-9}\). A null leaf denotes one rectangle. An internal node splits the indicated axis at its midpoint and lists its two children. Every leaf therefore has known exact endpoints. Use bilinear interpolation of its four nodal lists. Positive multipliers at the vertices stay positive throughout. Distinct leaf interpolants need not agree on an edge, because each rectangle proves the same pointwise inequality.

Taking the tensor product of the [univariate conversion](../qutrit-pure-anchor-trace-witness/Result.md) with one linear interpolation factor per axis gives \(18^2\) Bernstein controls per rectangle. Every control is positive definite by integer elimination. The Bernstein partition of unity implies positivity everywhere on each closed rectangle. The tests are positive semidefinite on every tuple under consideration. Removing the multipliers and the ten auxiliary squared coordinates yields the claimed bound.

## Exact replay

Use standard Python 3 from this directory, keeping the adjacent qutrit-pure-anchor-trace-witness and qutrit-pure-symmetric-cone directories.

~~~sh
python3 -IS field.py left.json
python3 -IS field.py right.json
python3 -IS review.py left.json
python3 -IS review.py right.json
~~~

| Sign | Nodes | Multiplier matrices | Rectangles | Residual matrices |
|---|---:|---:|---:|---:|
| [−1](exactl.log) | 269 | 16,947 | 190 | 61,560 |
| [+1](exactr.log) | 208 | 13,104 | 151 | 48,924 |

The main checker floors controls at 46 binary places and subtracts 19 units on the diagonal, followed by lower integer Schur complements. The separate [negative-sign](reviewl.log) and [positive-sign](reviewr.log) reviews use Sylvester's criterion on unrounded integer numerators. They check the zero coupling between real and imaginary variables, test both principal blocks, and recompute the polynomial at one rational interior point per rectangle using the separate direct score expansion.

## Numerical discovery and failures

The first search used unconstrained multiplier traces and produced very small rectangles near the boundary of infeasibility. It eventually stopped on an imaginary-part assertion for both [negative](minus.log) and [positive](plus.log) signs. The final generator uses conjugation symmetry and a trace budget. In the numerical moment problem the allowance \(\eta I\) in the matrix tests is charged \(W\eta\) for \(\eta\ge0\), which caps total multiplier trace by \(W\) in the dual. The [budget test](budget.log) and [reduced test](real.log) use the same budgets. The latter subtracts the target squared norm margin. No numerical status enters the certificate. [The complex comparison](compare.log) checks all entries against the generic formulas on arbitrary symmetric multiplier lists.

~~~sh
python fit.py -1 testleft.json
python fit.py 1 testright.json
export PYTHONPATH=../qutrit-pure-anchor-field:../qutrit-pure-anchor-trace-witness:../qutrit-pure-anchor-free-pair:../qutrit-pure-quadratic-envelope:../qutrit-pure-anchor-envelope:../qutrit-anchor-game:../qutrit-coherent-anchor:../qutrit-six-adaptive-library
python compare_line.py
python bounded.py
python real.py
~~~

The generators use NumPy, SciPy and Clarabel. To reproduce the failed preliminary search run search.py with the same arguments as fit.py.
