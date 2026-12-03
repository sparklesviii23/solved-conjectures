# Directed moments, optimized pairs and the repaired trace bands

Write \(w_i=c_i/3\), \(p_{ij}=\operatorname{tr}(G_iP_j)\), \(G_i=A_i/s_i\), \(a_{ij}=s_ip_{ij}\), \(\mu_i=w_is_i\), and \(\sum_i\mu_i=1\). The binary, paired-plane and planted-qubit tests keep the same physical costs.

## Remove the fixed one-body marginal exactly

Set \(D=\sum_jc_jP_j^{\otimes2}-\Pi_{\rm sym}/2\). Then \(\|D\|_F^2=E\) and \(\operatorname{tr}_2D=0\). For \(K=\Pi K\Pi\) and \(C=\operatorname{tr}_2K\), remove \(T(B)=\Pi(B\otimes I)\Pi\), where \(B=(4C-I\operatorname{tr}C/2)/5\). Indeed \(\operatorname{tr}_2T(B)=(5B+I\operatorname{tr}B)/4\) and \(T\) is the adjoint of this marginal on the symmetric square. The squared residual norm is
\[
 \operatorname{tr}K^2-\tfrac45\operatorname{tr}C^2+\tfrac1{10}(\operatorname{tr}C)^2.
\]
The three choices \(K=\Pi(G_i\otimes G_i)\Pi,\ \Pi(H_i\otimes H_i)\Pi,\ \Pi(P_i\otimes G_i)\Pi\) with \(H_i=G_i-(I-P_i)/2\) give, by Cauchy–Schwarz,
\[
 |d_i-(1-2Q_i)|\le\sqrt{6E/5}(1-3d_i),\qquad
 |8V_i-h_i^2|\le\sqrt{54E/5}\,h_i^2,\qquad
 |T_i-1/4|\le\sqrt{E(7/40-2d_i/5)}.
\]
Here \(h_i=1-2e_i\), \(Q_i=\sum c_jp_{ij}^2\), \(V_i=\sum c_j[p_{ij}-(1-x_{ij})/2]^2\), and \(T_i=\sum c_jx_{ij}p_{ij}\). Each compression is diagonal in the symmetric tensor basis of the cost eigenvectors. The replay checks the norm polynomials, of degree at most four in \(e_i\), at five distinct rationals. One may bound \(T_i\) alternatively by \(b_i+[\kappa\sum_{j\ne i}c_j(x-b_i)^2+(Q_i-1/(3-c_i))/\kappa]/2\) with \(b_i=(1-c_i)/(3-c_i)\) and any \(\kappa>0\). This follows by centering both row variables and applying Young's inequality.

## An optimized-pair inequality on the full overlap interval

Let \(\ell(x)=(1-\sqrt{1-x})/2\), \(b=1/(2\sqrt3)\), and \(k=1/[2\sqrt3(1+\sqrt3/2)^2]\). The exact Taylor remainder after its tangent at \(1/4\) is \((x-1/4)^2/[2\sqrt3(\sqrt{1-x}+\sqrt3/2)^2]\). Multiplying by \(p_{ij}\le1-x\) bounds the remainder by \(k(x-1/4)^2\), including at \(x=1\). The tangent's linear term sums to \(b(T_i-1/4)\). Write \(R_i=\sum_{j\ne i}c_j(x_{ij}-1/4)^2\). The frame identity \(\sum_i c_iR_i=E+9(1-\sum_i c_i^2)/16\le E\) uses the support bound nine.

Average the exact conditional pair surplus over pivots of weights \(w_i\). Use a least-trace default \(d\) and retain \(+a_{di}/2\). The optimal default can additionally retain the gain from switching labels. Rationalization of the plane-cost radical gives a lower bound for the optimized-pair surplus
\[
 2(1-v)/3-vm/3-\ell(1/4)-b\sum_i\mu_i(T_i-1/4)
 -k\sum_i\mu_iR_i
 +\tfrac1{12}\sum_{i<j}c_ic_jx_{ij}
 \frac{(a_{ij}-a_{ji})^2}{a_{ij}+a_{ji}} .
\]
A zero denominator contributes zero. The radical gain uses the upper bound \(2(a_{ij}+a_{ji})\) on the rationalizing denominator. Binary failure gives \(\max s_i\le R_vm\). The replay uses these estimates to certify explicit \((m,E)\) rectangles. For the planted-qubit branch with \(\beta=(1-81649/100000)/2\), averaging the direct-report surplus gives \(1-v-\beta-(1-\beta)\sum_i\mu_iT_i\), with the nonnegative switch gains available in addition. This follows by exchanging both row indices and using the two Parseval sums.

On the equal-trace Hesse frame, let the cost at each label have eigenvalue \(1-e\) on the missing coordinate and \(e\) on the other complementary axis. The two same-group directed entries are \(3e/4\) and the six different-group entries are \(1/2-e/4\). These entries are reciprocal at every \(0\le e\le1/2\). Thus \(Q_i\) ranges from \(3/8\) to \(1/2\) while the entire optimized-plane gain is zero. This exact family explains why a large directed second moment alone cannot force a positive gain. Changes of default label and the other simulation branches are still available.

## Full three-dimensional binary constraint

Put \(s=s_i,t=s_j,\alpha=(1-v)/3,\ K=(1-2\alpha)s-\alpha t,\ D=s^2d_i,\ L=t^2d_j\). Strict binary failure entails \(K I+A_j-A_i\succ0\). With \(u=\operatorname{tr}(A_iA_j)\), its determinant is
\[
 K^3+K^2(t-s)+K(D+L-st+u)+D a_{ji}-L a_{ij}.
\]
For \(x<1\), let \(Y=p_{ij}/(1-x)\), \(Z=p_{ji}/(1-x)\). In each complementary plane use the projection of the other kernel and the common normal as basis. The two in-plane axes have absolute inner product \(\sqrt x\). Therefore
\[
 u/(st)\le xYZ+(1-Y)(1-Z)+2\sqrt{x[Y(1-Y)-d_i][Z(1-Z)-d_j]}.
\]
Equality is attainable for a local pair by aligning phases. At \(K>0\) a negative resulting ceiling certifies a passing binary assignment. In fact this one local maximum of \(u\) works for testing both directions, since both second and third elementary symmetric polynomials of the shifted matrices increase in \(u\) when their shifts are positive. Global consistency of the phase choices across multiple pairs is an additional constraint.

For a concrete comparison with pinching, take \(s=t=1,x=1/4,Y=0,Z=5/8,d_i=d_j=0\). Such rank-one costs exist by choosing the first on the common normal and the second with squared in-plane component \(5/8\). After pinching out the common normal the difference has spectral radius \(5/8<143/200\). The full determinant is \((143/200)((143/200)^2-5/8)<0\). Thus the full test can win even when both pinched matrices are strictly positive. This is a local pair example.

## Trace-profile repair

The old positive mesh score on the low band missed a negative pair-polynomial value near \(x=0.785\) between two sampled overlaps. Increasing the rounding denominator does not change that sign. A staggered overlap mesh with a larger fitting cushion produced a new table. Its rational \(10^{-5}\) shift passes the continuous trace-slope verifier on 100 cells and 79,416 pair vertices from \(3887/12500\) through \(8/25\). The two upper-tail joins use separate rational tables. Only tables accepted by the exact replay enter the interval union.

## Simultaneous binary tests with no phase relaxation

For nine linearly independent contact projectors their real span is the full nine-dimensional space of qutrit Hermitian matrices. Put (X_{jk}=operatorname{tr}(P_jP_k)) and (Y_{ij}=p_{ij}). Solving the nine Gram systems gives **exactly** (Z=YX^{-1}Y^mathsf{T}) with (Z_{ij}=operatorname{tr}(G_iG_j)). In particular (d_i=(1-Z_{ii})/2) and (u=s_i s_jZ_{ij}) in the determinant above. All 72 tests use one and the same matrix (Z). This removes the local freedom to align a different phase for each pair. With fewer independent projectors the Schur complement (Z-YX^{-1}Y^mathsf{T}) is positive semidefinite with rank at most (9-operatorname{rank}X), on the independent list; equality need not hold then.

Let (L_2=D+L-st+u). The three elementary symmetric polynomials of (K I+A_j-A_i) are (3K+t-s, 3K^2+2K(t-s)+L_2), and the displayed determinant. A Hermitian matrix is positive definite exactly when all three are positive. Indeed the roots of its characteristic polynomial are real and the polynomial (det(zI+K I+A_j-A_i)) with positive coefficients cannot have a nonnegative root. This also handles a zero determinant as a passing assignment. For every archived off-Hesse fixture, the replay checks all reconstructed mixed cost traces against direct multiplication of the independently supplied matrices. On the central tuple all 72 binary assignments fail strictly and the ternary STAR surplus is positive.
