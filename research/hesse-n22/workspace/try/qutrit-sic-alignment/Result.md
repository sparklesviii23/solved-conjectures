# A quantitative phased-SIC alignment theorem

**Exact computer-assisted theorem.** Suppose at most nine positive probabilities and qutrit rank-one projectors resolve \(\sum p_iP_i=I/3\). Put \(x_{ij}=\operatorname{tr}(P_iP_j)\). If
\[
 \nu=\sum_{i,j}p_i p_j x_{ij}^2-\frac16\ \le\ \frac{1}{25\,000\,000\,000\,000}=4\cdot10^{-14},
\]
there are exactly nine labels. After a unitary and a permutation, there is a single phased qutrit SIC \(P_i^*\) such that
\[
                   \max_i\|P_i-P_i^*\|_{\rm op}\ \le\ 7/400 .
\]

**Consequence for N22.** At \(v_H=(1+4\cos(\pi/9))/6\) any strict separating contact system with at most nine slots has \(\nu>4\cdot10^{-14}\). This follows by the [phased-family theorem](../qutrit-hesse-cone/Result.md), applicable to arbitrary positive costs \(A_i\) with \(A_iP_i=0\). The previous [defect exclusion](../qutrit-equiangular-envelope/Result.md) used \(10^{-20}\). The argument below addresses the small-defect region. A global bound at the same visibility is still required.

See [Classification.md](Classification.md) for the exact zero-defect derivation and the phase identities. The estimates here include all perturbations. Complex phases of columns are free throughout. Matrix norms without a subscript are operator norms.

## Replay

All computations use standard-library Python 3.10+ without optimization. Start here.

~~~sh
python3 -IS identities.py
python3 -IS sharp.py
python3 -IS bounds.py
python3 -IS align.py
python3 -IS audit.py
python3 -IS ../qutrit-hesse-cone/check.py
python3 -IS ../qutrit-hesse-cone/phase.py
~~~

The [Laurent](identities.log) and [Bernstein](sharp.log) checks apply to the algebra of the exact case. The [constant check](bounds.log) and [61 interval boxes](align.log) establish the perturbation estimates. An [audit](audit.log) checks the arithmetic on rational inputs and covers the continuous parameter with a different subdivision. The final [two checks](local.log) recheck the application to separation and use the files specified in the phased-family theorem. The geometric alignment theorem is independent of those last two checks. All decimal constants in inequalities below are rationals.

## 1. Control of moments and phases

Pad the weights by zero to nine slots. Let \(h=1/5000000,\ u_i=9p_i\). From the resolution,
\[
 \nu=\frac9{16}\sum_i(p_i-1/9)^2+\sum_{i\ne j}p_i p_j(x_{ij}-1/4)^2.
\]
Thus \(\|u-\mathbf1\|_2\le12h\), all weights are positive, and the off-diagonal matrix \(F_{ij}=x_{ij}-1/4,\ F_{ii}=0\) satisfies \(\|F\|_F\le9.001h\) and \(|F_{ij}|\le6.4h\) by symmetry. For the unweighted sums \(S=\sum P_i,\ D_2=\sum P_i^{\otimes2}\),
\[
 \|S-3I\|_F\le10.4h,\qquad
 \|D_2-3\Pi_{\rm sym}/2\|_F\le11.65h.
\]
Indeed \(S-3I=\sum(1-u_i)P_i\) and the projectors have Gram matrix \((3I+\mathbf1\mathbf1^\top)/4+F\), so use \(\sum(1-u_i)=0\). The second squared norm equals \(\frac12\|S-3I\|_F^2+\|F\|_F^2\) by expansion.

Write \(G_{ij}=v_i^*v_j\) with unit representatives, \(W=2G\), and set \(Z_{ii}=2,\ Z_{ij}=W_{ij}/|W_{ij}|\) off the diagonal. Thus \(\|G-Z/2\|_F\le9.01h\) by division by \(\sqrt{x_{ij}}+1/2\). The row errors for \(W-Z\) and \(W^{\circ2}-Z^{\circ2}\) in Euclidean norm are at most \(12.75h\) and \(25.5h\), respectively. The second follows since the entry errors in modulus equal \(4|F_{ij}|\). In particular all moduli are nonzero.

Define \(\zeta(i,j,k)=Z_{ij}Z_{jk}Z_{ki}\) on distinct indices. The following bounds hold at every pair, with the two endpoints excluded from the sums,
\[
 \left|\sum_k\zeta(i,j,k)-2\right|\le119h,\qquad
 \left|\sum_k\zeta(i,j,k)^2+2\right|\le365h. \tag{1}
\]
To see this, the individual entries of \(W^2-6W\) and \((W^{\circ2})^2-6W^{\circ2}\) are bounded by \(4(10.4h)\) and \(16(11.65h)\) using the respective moment bounds. Compare squares after subtracting \(3I\) from each matrix. For Z and \(Z^{\circ2}\) the centered row norms are \(3,\sqrt{12}\). The row errors above and Cauchy bound the change in each entry of the square by \(2r(L+r)\) for row error r and reference row length L. The resulting off-diagonal bounds give (1) as in the exact case.

We also need the mixed estimate at distinct i,j,k,
\[
 \left|\sum_l Z_{kl}^2Z_{lj}Z_{li}-6Z_{kj}Z_{ki}\right|\le465h \tag{2}
\]
with all nine l included. The expression with W is bounded by \(16(11.65h)\) from \(D_2\). View the expression as row k of \(Z^{\circ2}-6I\) times the entrywise product of columns j and i. The reference product has norm \(\sqrt{15}\), the row error is at most \(25.5h\), and the row for W has norm at most \(\sqrt{12}+25.5h\). The product error is at most \(4.001(12.75h)\) by the two column errors and the entry bounds. This proves (2). [bounds.py](bounds.py) checks these numerical inequalities.

## 2. When all real parts are at most .506

At each pair put \(a_k=1-2\operatorname{Re}\zeta(i,j,k)\). The seven values have sum within \(E_0=238h\) of 3 and sum of squares within \(V_0=1206h\) of 9 by (1). In this case each lies in \([-q,3]\), \(q=.012\). If the maximum is \(M=3-d\), summing \((M-a_k)(a_k+q)\ge0\) gives
\[
 M\ge \frac{9-V_0+q(3-E_0)}{3+E_0+7q}>2.8.
\]
The remaining six have sum at most \(d+E_0\) and squared sum at most \((d+b)^2+5q^2\), \(b=5q+E_0\). Indeed adding q to each makes them nonnegative, so their squared sum is maximized by putting all shifted mass in one entry. Equivalently for the actual unshifted sum r the upper bound is \((r+5q)^2+5q^2\), and \(-E_0\le r\le d+E_0\). Hence for any current upper bound \(d\le d_0\),
\[
 d\le (V_0+b^2+5q^2)/(6-2d_0-2b).
\]
Two iterations from the first inequality give \(d<.0008,\ d+b<.061\).

Round the maximal phase to \(-1\), meaning the phase with maximal \(a_k\). Its squared chord error is d. Round each remaining phase to \(e^{\pm i\pi/3}\) on the same semicircle. Its squared chord error is at most \(.34a_k^2\) by the derivative of arccosine on the real parts in \([.4695,.506]\). Choose one mark, rephase all other columns to have positive overlap with it, and round each other pair phase as just described, respecting conjugation. This is consistent because at the fixed pair of mark and column the maximum is unique and the other phases have positive real part. Let H have the resulting phases, unit diagonal and off-diagonal moduli \(1/2\).

The error in each column of phases is bounded in squared norm by \(d+.34(6d+V_0)\), and is zero for the marked column. Accounting for the modulus errors gives column errors of \(G-H\) below .025 and \(\gamma=\|G-H\|_F<.071\). For the marked column only the modulus errors enter. Now \(\|G-3I/2\|\le3/2+10.4h\), and
\[
 \|H^2-3H\|\le(3+2\cdot10.4h+\gamma)\gamma+(3+10.4h)10.4h<1/4.
\]
Every entry is in \(\tfrac14\mathbb Z[\omega]\), whose shortest nonzero modulus is \(1/4\). Thus \(H^2=3H\). As H has trace 9, it is the Gram matrix of a three-dimensional SIC. Every triple has phase \(-1\) or \(e^{\pm i\pi/3}\) by multiplication of the rounded entries, so it is Hesse by Section 1 of [Classification.md](Classification.md).

Write \(V=[v_i]\), \(H=Y^*Y,\ YY^*=3I,\ P=H/3,\ C_0=VY^*/3\). Then
\[
 \|V(I-P)\|\le\gamma/\sqrt{3-10.4h},\qquad
 \|C_0 C_0^*-I\|\le 10.4h/3+\gamma^2/(3(3-10.4h)).
\]
For the first bound apply \(V^*\) and use \(H(I-P)=0\). For the second use \(C_0 C_0^*=VPV^*/3\). The least singular value of \(C_0\) exceeds .99. Its unitary polar factor U satisfies \(\|C_0-U\|\le\|C_0 C_0^*-I\|/1.99\). Since \(C_0^*V-Y=Y(G-H)/3\), each column of \(U^*V-Y\) has norm below \(7/400\). This implies the projector bound.

## 3. When some real part exceeds .506

Select the maximum x as in [Classification.md](Classification.md), with \(z=x+is=\overline{\zeta(i,j,k)},\ s\ge0\). For each remaining l take the same three phases \(z_1,z_2,z_3\) and write
\[
 u=z_1+z_2+z_3=w(p+it),\quad w=2-\bar z,\quad A=5-4x.
\]
Here p denotes the local real coordinate. The weights \(p_i\) do not enter this parameterization.

The determinant of the corresponding four-by-four principal block of \(Z/2\) equals \(A(p-1/2)/8\). The true Gram block has rank at most three, so the smallest eigenvalue of the ideal-modulus block has absolute value at most \(9.01h\). The absolute product of the other eigenvalues is at most \(2+3(2.5)^2\,9.01h\). Indeed the sum of the four principal triple determinants has absolute value at most 2, and all eigenvalues have magnitude at most 2.5 by the row sums. It follows that
\[
 |p-1/2|\le E=145h/A.
\]
Equation (1) implies \(|\sum_l u-3w|\le357h\). By (2) and the three explicit excluded terms, \(|\sum_l z_1\bar z_2-(2-4x)|\le465h\), likewise cyclically. Thus \(|\sum_l|u|^2-6A|\le2790h\), and
\[
 |\sum t_l|\le W_0=357h/\sqrt A,\qquad
 |\sum t_l^2-9/2|\le U_0=2790h/A+6E(1+E). \tag{3}
\]

Put \(c=\sqrt3/2,\ e=x-1/2\). The exact product identity (3) of [Classification.md](Classification.md) gives \(|t|\ge s(1-E/e)\), since \(E<e\). Hence initially
\[
 |t|\le T=\sqrt{9/2-5s^2(1-E/e)^2+U_0}.
\]
The next bounds in [align.py](align.py) are applied on **whole closed intervals** of x. The following details specify each operation.

* Bound the excess of \(|t|\) above c separately for each sign. For the positive sign consider \(c\le t\le T\), for the negative sign \(-T\le t\le-c\). With \(C=14x-2x^2-11\) and D, K, Q from the exact classification, the derivative of the discriminant in p is
\[
 -36Ap-4A^2p(p^2+t^2)+24C(p^2-t^2)-48Dpt .
\]
Let M bound its absolute value on this interval of t with \(p\in[1/2-E,1/2+E]\). The minimum of Q on the interval occurs at the point \(4D/A^2\) clipped to \([c,T]\) for the positive sign, or at \(-c\) for the negative sign. Check a strictly positive lower bound q there. As the actual discriminant is nonnegative, its factorization at \(1/2\) gives \(|t|\le\sqrt{3/4+ME/q}\). Intersect with the previous bound and repeat up to twelve times. This gives bounds \(a,b\) for \(|t|-c\) with positive and negative signs, respectively, also valid when \(|t|<c\).
* Put \(g=\max(a,b)\). Using the other five completions in (3) gives
\[
 c-|t|\le L=c-\sqrt{3/4-5(2c+g)g-U_0}.
\]
Check \(6\max(L,g)+W_0<2c\). Each t is nonzero and the counts of positive and negative signs must be equal, since any imbalance would give absolute sum at least \(2c-6\max(L,g)\).
* For each sign bound \(c-|t|\) by \(l,m\) initialized to L. Put \(\delta_l=|t_l|-c\), using l as a completion index here. The sum of their squares is at most \(R=3(\max(l,a)^2+\max(m,b)^2)\). By (3) the sum of all deviations has absolute value at most \((U_0+R)/(2c)\). The difference of their two sign-group sums has absolute value at most \(W_0\). Each group sum therefore has absolute value at most \(J=(W_0+(U_0+R)/(2c))/2\). Replace l by \(\min(l,J+2a)\) and m by \(\min(m,J+2b)\) since there are two other entries in each group. Eight iterations suffice.

## 4. Recovering all six approximate completions

For the given sign take \(\tau=1/2\pm ic\), \(\sigma=-\tau\bar z\). Write \(\delta\) for the corresponding bound \(\max(l,a)\) or \(\max(m,b)\). With the same cubic P as in the exact classification,
\[
 |u-w\tau|\le d_u=\sqrt A\sqrt{E^2+\delta^2},\qquad
 |P(\tau)|\le f=2\sqrt A E+\sqrt3\,|z-\tau|\,\delta .
\]
For the second inequality use \(|\tau w+\bar z\bar w|=\sqrt3|z-\tau|\) in the coefficient of the imaginary deviation. This factor is important when x is close to \(1/2\).

Let \(g_0=|\tau-\sigma|=\sqrt{2+2x}\). The root \(\xi\) farthest from \(\tau\) is at distance at least \(d=(g_0-d_u)/3\) from it by summing the roots. Every root satisfies \(|(\xi-\tau)^2(\xi-\sigma)|\le2d_u\) by comparison to the reference cubic. Thus \(|\xi-\sigma|\le f_0=2d_u/d^2\), allowing \(d\gets\max(d,g_0-f_0)\). Use three rounds. For the other roots the sum of their deviations from \(\tau\) is at most \(d_u+f_0\) in modulus and the product at most \(f/d\) by evaluating P at \(\tau\). The total squared error of the three phases in this matching is at most
\[
                     J_0=(d_u+f_0)^2+2f/d+f_0^2.
\]
The checker verifies \(d_u,f_0<.02,\ J_0<.001\) and
\[
                     .61\sqrt{J_0}+60h<7/400 . \tag{4}
\]

To convert (4) to a column bound, take the three base columns of the family (1) in [Classification.md](Classification.md) with \(b=-z\). Rephase the actual base so that the three inner product phases match. The ideal base Gram has minimum eigenvalue above .232, since its characteristic equation is \(y(3/2-y)^2=(1+x)/4\). Both least singular values exceed .48. In aligned polar coordinates the bases differ by at most \(10h\) in Frobenius norm. Indeed the two Gram matrices differ by at most \(9.01h\), and for the square roots the difference is bounded by this error divided by the sum of their least eigenvalues. This follows by diagonalizing the two square roots on the left and right of their Sylvester equation.

Match each actual completion to the ideal column with the indicated sign and position of \(\sigma\). For each of its overlaps with the base take the ratio of actual to ideal **unit phases**, denoted \(r_1,r_2,r_3\). The three squared phase errors above are \(|r_i-r_j|^2\) for the three unordered pairs. Thus \(9-|\sum r_i|^2\le J_0\), and after a common phase adjustment the squared sum of the single-phase errors is at most \(2J_0/(3+\sqrt{9-J_0})\). The overlap vector error is at most \(6.4h\) in modulus contributions plus half the square root of that last bound. Changing the actual base to the ideal base costs another \(10h\). Dividing by .48 gives a column distance at most \(.61\sqrt{J_0}+60h\), as claimed. Here the modulus error bound uses the row estimate \(12.75h/2\) above.

Projector distance is no greater than the aligned column distance. Distinct actual rays are more than .86 apart in projector distance, so two cannot match the same ideal ray. All six remaining ideal labels are therefore used. This finishes the proof.

## 5. Arithmetic

[boxes.py](boxes.py) uses closed intervals with integer endpoints on the grid \(2^{-96}\mathbb Z\). Multiplication takes the four endpoint products with outward rounding. Inversion requires a strictly positive lower endpoint. Square roots use integer square roots and round outwards. Arithmetic used in acceptance is entirely integral or rational. Floating-point conversions in printed box endpoints are for display. The initial interval covers \([.506,1]\) and every subdivision retains both halves including their shared endpoint. Failure of an inequality causes subdivision or a hard failure. No unchecked boxes are discarded.
