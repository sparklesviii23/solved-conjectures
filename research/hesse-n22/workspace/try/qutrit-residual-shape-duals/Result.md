# Cost-independent exclusion for ten six-contact geometries

**Exact restricted theorem.** Fix \(V=79313/100000\). Consider six contacts \(\sum_{\ell=1}^6 a_\ell P_\ell=I\) with unit rank-one projectors. Choose a triple and renumber it \(0,1,2\). Write \(R=I-\sum_{i=0}^2 a_iP_i\). If the four matrices \((P_0,P_1,P_2,R)\) lie within one of the ten balls of [shape.json](shape.json), then there is a labeled basis with nonpositive shifted loss for **every** collection of complementary positive semidefinite costs. This gives the contact inequality at \(V>v_H\) on the stated region. The other three contacts need no geometric conditions beyond completing the resolution. The result is local in geometry.

## Proof

Assume strict separation. Use the same \(\alpha=(1-V)/3\), \(K=1/\alpha-2\), and [residual redistribution inequality](../qutrit-adaptive-filter-triples/Result.md). For each filter \(c\), the strict linear inequality \(f_c>0\) adds the following three coefficients against the indicated costs. Contributions to the same label are added.
\[
 \begin{array}{c|c}
 i& F-\gamma\operatorname{tr}(F) I\\
 j& G-\gamma\operatorname{tr}(G) I,\quad G=I-F-\theta TRT^*\\
 k& \theta\operatorname{tr}(RH_b)I/K
 \end{array}
\]
Here \(H_b=(T-bI)^*(T-bI)-\gamma T^*T\). The value of \(\gamma\) uses the four-outcome theorem if \(i=j\), otherwise the five-outcome theorem.

All ordered binary matrices \(B_{ij}=A_i-A_j-\alpha s_i I+(V+\alpha)s_j I\) are positive semidefinite. For positive filter weights \(\lambda_c\) and positive semidefinite matrices \(Y_{ij}\), define \(D_i(R)\) by the identity
\[
  \sum_i\operatorname{tr}(D_i(R) A_i)
  =\sum_c \lambda_c f_c+\sum_{i\ne j}\operatorname{tr}(Y_{ij} B_{ij})>0.        \tag{1}
\]
The rightmost sum uses the **plus** sign. The matrix coefficients contributed by each ordered binary term are \(Y_{ij}-\alpha\operatorname{tr}(Y_{ij})I\) at \(i\) and \(-Y_{ij}+(V+\alpha)\operatorname{tr}(Y_{ij})I\) at \(j\).

Let bars denote the stored rational center, and let \(\delta\) be the stored operator-norm radius in each of the four matrices. The verifier checks \(10^{-6}<\delta<10^{-4}\), \(\theta\le2\), \(\|T-I\|^2<\gamma\), \(\|T\|^2<3/2\), \(\|H_b\|<1\), \(F\succ0\) and \(\bar G\succ3\delta I\). Consequently \(\|G-\bar G\|\le3\delta\), so every filter is valid on the entire ball. The change to a coefficient \(D_i\) is at most
\[
 \sum_c\lambda_c\left(3(1+3\gamma_c)+6/K\right)\delta<4\delta,
\]
because \(\sum\lambda_c\le1.01,\ \gamma_c<1/50,\ K>12\). This estimate also permits repeated indices.

Write \(Q_i=I-P_i\) and \(\bar Q_i=I-\bar P_i\). The checker verifies \(\|\bar D_i\|<2\) and
\[
 \bar Q_i\bar D_i\bar Q_i-\bar P_i\prec-15\delta I.
\]
Use \(\|Q_i\|=1\) and \(\|\bar Q_i\|\le1+\delta\). The change in the left hand side has norm at most
\[
  4\delta+2(2+\delta)\delta+\delta<10\delta.
\]
Thus \(Q_i D_i Q_i-P_i\prec0\). Since \(A_i=Q_i A_i Q_i\succeq0\), every term on the left of (1) is nonpositive. This is a contradiction.

## Exact verification

Matrices are encoded as nine real entries followed by nine imaginary entries in row-major order. All numerical fields other than label and row indices are integers in units \(10^{-11}\). The verifier applies rational elimination to six-dimensional realifications. It uses no numerical solver. Standard Python suffices with the adjacent qutrit-adaptive-filter-triples directory.

~~~sh
python3 -IS shape.py
python3 -IS membership.py
~~~

[The main check](exact.log) verifies 36 filters and 60 binary multipliers in the ten balls. The radii range from \(0.00000129153\) to \(0.00003961587\). [Interval reconstruction](membership.log) places the ten archived triple rows inside their balls. The centers need not be exactly physical. The theorem quantifies over physical tuples in each ball. The cost-dependent proof in the adjacent experiment remains valid on its separate sixteen neighborhoods.

## Numerical discovery, including failures

The [initial search](search.log) alternates two steps. The first maximizes the minimum of the accumulated cut values over three positive plane costs with unit total trace and nonnegative binary matrices. The second searches for better filters for those costs. [Additional tilts](mix.log) provided negative numerical upper bounds on eight of sixteen rows. On rows 10 and 13 the direct exchange still gave positive values. Reusing the filters found while [attacking a specific quadratic score](../qutrit-tilted-residual-oracle/Result.md) instead gave [negative upper bounds](target.log) at both geometries. The [rounded witnesses](generate.log) use those two sets and the eight negative sets from the broader exchange. Rows 4, 5, 7, 8, 12 and 15 did not give a negative bound here. No actual separator follows from a positive value in the restricted optimization.

To regenerate the numerical searches in a separate copy use NumPy, SciPy and Clarabel.

~~~sh
export PYTHONPATH=../qutrit-tilted-residual-oracle:../qutrit-adaptive-filter-triples:../qutrit-triple-cost-continuum:../qutrit-triple-cost-pairs:../qutrit-pure-quadratic-envelope:../qutrit-matrix-outliers:../qutrit-matrix-distinct-six:../qutrit-matrix-game-six:../qutrit-pure-anchor-envelope:../qutrit-anchor-game:../qutrit-coherent-anchor:../qutrit-six-adaptive-library
python iter.py
python expand.py
python target.py
python generate.py
~~~
