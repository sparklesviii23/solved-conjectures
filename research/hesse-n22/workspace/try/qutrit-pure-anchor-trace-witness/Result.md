# Arbitrary complex plane costs on opposite horizontal rays

**Exact theorem for the local score.** Set \(V=79313/100000,\ \alpha=(1-V)/3\) and use the [435 fixed coefficients](../qutrit-pure-symmetric-cone/coeff.json) in units of \(10^{-10}\). Take any nonnegative anchor cost \(t[e_0]\) and the two rays
\[
 q_\pm=(\sqrt x,\ \pm\sqrt{1-x},\ 0),\qquad 0\le x\le16/25.
\]
Let \(h_\pm=(\sqrt{1-x},\mp\sqrt x,0)\), \(\eta_\pm=\pm e_2\). The two other costs may be arbitrary positive semidefinite matrices on their orthogonal planes, represented by
\(D_\pm=\begin{pmatrix}a_\pm&c_\pm\\\bar c_\pm&b_\pm\end{pmatrix}\)
in the ordered frames \((h_\pm,\eta_\pm)\). In particular neither the eigenvalues nor the phases have to agree.

If every labeled orthonormal basis has nonnegative shifted loss, the quadratic score is at least
\[
 10^{-4}\left(t^2+\sum_\pm(a_\pm^2+b_\pm^2+|c_\pm|^2)\right).
\]
With prices normalized to sum to one this is at least \(1/50000\) by Cauchy. This is a local statement. It does not certify arbitrary pairs or the Hesse conjecture.

## Coordinates and tests

Use the [pair reduction](../qutrit-pure-anchor-envelope/Result.md). The score is the quadratic form of profile(row,5,6,2,1) from [the general definition](../qutrit-pure-quadratic-envelope/features.py) at row \((x,x,-1,0)\). Here the horizontal vectors are opposite. The six free features involving \(\eta_i^* w_j\) vanish at each Chebyshev degree. The other free factors are \(x-1/3,-\sqrt{x(1-x)},(1-x)/2\). The three Gram families on the price and diagonal coordinates have factors \(-1,1/2,1\) respectively. On the cross coordinates their factors are \(-1,2,2\) multiplying \(\Re(c_+\overline{c_-})\). Price-cross contractions vanish. A normalized spherical kernel of total degree \(k\) evaluates to \((-1)^k\). The function score in [forms.py](forms.py) implements these contractions.

Write \(C_i=A_i-\alpha s_i I\), where \(s_i=\operatorname{tr}A_i\). All six ordered binary matrices \(B_{ij}=C_i-C_j+Vs_j I\) are positive semidefinite. There exist three positive semidefinite ternary slacks \(L_i=C_i-Y-g_iI\) with traceless Hermitian \(Y\) and \(g=(g_0,g_1,-g_0-g_1)\). The justification is the unit-trace three-label dual in the pair reduction. Use the real vector
\[
 X=(t,a_+,b_+,\Re c_+,\Im c_+,a_-,b_-,\Re c_-,\Im c_-,
 k,l,m,n,o,p,r,s,g_0,g_1),\qquad
 Y=\begin{pmatrix} k&m+in&o+ip\\m-in&l&r+is\\o-ip&r-is&-k-l\end{pmatrix}.
\]

The 63 homogeneous quadratic tests \(T_j(X)\) are as follows.

* Two determinants of \(D_\pm\), the tensors \(D_+\otimes D_-\) and \(D_+\otimes\bar D_-\), and \(tD_\pm\).
* For every binary matrix, its second exterior power, the matrix multiplied by \(t\), and its products with each of the four plane diagonals.
* For every ternary slack, its second exterior power, the slack multiplied by \(t\) and the tensors with each plane cost.
* The three unordered products \(\operatorname{tr}L_i\operatorname{tr}L_j\) and six ordered matrices \((\operatorname{tr}L_i)L_j\), \(i\ne j\).

These are positive semidefinite for every admissible tuple. Exterior powers use the ordered pairs of coordinate indices \((1,2),(2,0),(0,1)\). Real multipliers act on real parts, which are positive semidefinite on real vectors. No restriction to real cost matrices is imposed.

## Polynomial proof

Write \(w\in[0,1/2]\), \(U=1+w^2\), \(C=1-w^2\), \(S=2w\). Then \(x=S^2/U^2\) increases from zero to \(16/25\) and \(\sqrt{x(1-x)}=SC/U^2\). The signed rational functions \(C/U,S/U\) are used throughout polynomial interpolation, including outside this interval. If \(H(X)\) denotes the score, for fixed dual multipliers \(Z_j\) define the real symmetric matrix \(R_Z(w)\) by
\[
 X^\top R_Z(w)X=2U^{10}\left(H(X)-10^{-4}X^\top X-\sum_j\langle Z_j,T_j(X)\rangle\right).
\]
The right side has degree at most 20 in \(w\). In fact each cleared quadratic test \(U^4T_j\) has degree at most 8, and each free score coefficient uses at most four Chebyshev powers in \(x\) followed by a factor of denominator \(U^2\). The Gram coefficients here have at most two such powers. Polarization on the nineteen coordinate vectors and their pair sums gives every matrix entry. The code checks the integer inverse interpolation transform on all monomials through its specified degree.

The [field](field.json) consists of 24 ordered rational nodes, with each multiplier stored in row-major order in units \(10^{-9}\). Interpolate the multipliers linearly on each segment. They stay positive semidefinite. If \(A_k,B_k\) denote degree-20 Bernstein controls for the left and right fixed-multiplier residuals on the same segment, the resulting controls are
\[
 R_k=((21-k)A_k+kB_{k-1})/21,\quad 0\le k\le21,
\]
with zero-weight terms omitted. This follows from multiplying by the two linear Bernstein functions. Positivity of every control implies positivity throughout by the nonnegative Bernstein partition of unity. Restoring the nonnegative test terms gives the stated inequality.

## Exact verification

Run from this directory. Python's standard library suffices. The file coeff.json in the adjacent qutrit-pure-symmetric-cone directory is required.

~~~sh
python3 -IS envelope.py field.json
python3 -IS audit.py field.json
~~~

[The main check](exact.log) verifies 1,512 multiplier matrices and 506 residual controls. It floors entries and subtracts a diagonal penalty equal to the matrix dimension in the last unit. This bounds the spectral norm of any entrywise rounding error by the maximum absolute row sum. The integer Schur steps use the same lower bound on each smaller complement. [The second check](audit.log) applies fraction-free elimination and Sylvester's criterion directly to every unrounded integer numerator. It also checks the contraction of the interpolated result against the direct rational formula at two interior points per segment.

## Numerical discovery

The [pointwise search](point.py) extracts positive dual multipliers from second-moment relaxations using NumPy, SciPy and Clarabel. No status or objective reported by a solver is an assumption of the proof. [The generic comparison](compare.log) tests the score and all 63 quadratic forms against the complex implementation. To rerun the discovery use

~~~sh
export PYTHONPATH=../qutrit-pure-anchor-free-pair:../qutrit-pure-quadratic-envelope:../qutrit-pure-anchor-envelope:../qutrit-anchor-game:../qutrit-coherent-anchor:../qutrit-six-adaptive-library
python point.py
python compare.py
python generate.py candidate.json
python3 -IS envelope.py candidate.json
~~~

The [search log](generate.log) records the first verified grid. The [general-pair tests](../qutrit-pure-anchor-free-pair/Result.md) remain numerical.
