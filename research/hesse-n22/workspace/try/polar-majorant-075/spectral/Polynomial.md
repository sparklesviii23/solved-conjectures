# A pair-data majorant for a full Parseval frame

Use independent three-label volume sampling and the ordinary polar (all three steering weights one). For a fixed label \(i\) let \(G=A_i/s_i\), \(s_i=\operatorname{tr}A_i>0\), \(G P_i=0\), and \(d=\det(G|_{P_i^\perp})\). Write \(p_j=\operatorname{tr}(G P_j)\), \(x=x_{ij},y=x_{ik},z=x_{jk}\), and \(\delta=\det G_{ijk}\) for the three-ray Gram determinant. The row contribution before averaging is \(\delta B\), where \(B\) is the sharp directional envelope for the normalized cost. A zero trace already passes by a constant report. Our pointwise polynomial uses \(d\). Its frame-level version below eliminates \(d\) using only the supplied pair observables. [Previous sharp envelope](../../qutrit-075-direct/coupling/Coupling.md) · [Exact interval checker](envelope.py)

## Explicit pointwise polynomial

Use nodes \(L=237/800,\ I=3/8,\ H=321/800\), with node set \(N\). Write
\[
 f(u)=\prod_{t\in N}(u-t),\qquad
 l_t(u)=\prod_{w\in N\setminus\{t\}}\frac{u-w}{t-w},\qquad
 D(u)=d_M+(1/4-d_M)l_I(u),\qquad d_M=9559/40000 .
\]
The symmetric coefficients \(b_{tu}=b_{ut}\) are \(b_{LL}=1/1000,\ b_{LH}=9/1000,\ b_{HH}=23/2000,\ b_{II}=19/2000\), with all other entries zero. An explicit upper bound on \(\delta B\) is
\[
\begin{aligned}
 P={}&\delta/20+\sum_{t,u\in N}b_{tu}l_t(p_j)^2l_u(p_k)^2
       +10^{16}\sum_{\xi=x,y,z}(\xi-1/4)^2\\
    &+\sum_{v\in\{p_j,p_k\}}^{\rm slots}
       \left[10^{30} f(v)^2+10^{16}(d-D(v))^2\right].
\end{aligned}
\]
The slot sum counts both neighbors even if their values coincide. All decimal powers and coefficients are exact integers or rationals. Restoring \(s_i\) makes this homogeneous and rational in unnormalized costs. The large positive penalties allow the local enclosures to prove a global inequality. They materially weaken the bound away from the selected data.

All terms are nonnegative on the physical domain. When the penalty is at least one, \(P\ge1\ge\delta B\) by positivity, unit trace, and the Gram determinant bound. Otherwise all three overlaps lie within \(10^{-8}\) of \(1/4\). Let \(h\) be the minimum node separation. Every \(p_j\) lies within \(r=10^{-15}/(h/2)^2\) of its nearest node, since its other two distances are at least \(h/2\). With \(M=\max_{t}2/|\prod_{w\ne t}(t-w)|\), the derivative bound \(|l_t'|\le M\) holds throughout \([0,1]\). On a nearest-node pair the product of its squared Lagrange factors is at least \((1-Mr)^4>999/1000\). The determinant lies within \(10^{-7}\) of the corresponding node value (\(1/4\) at \(I\), \(d_M\) at \(L,H\)). Consequently a pair with just one \(I\) node cannot occur in the small-penalty region.

For each of the four remaining node pairs the verifier encloses \(x,y,z,p_j,p_k,d\) independently within \(10^{-7}\) of the corresponding constants. It subdivides the whole determinant interval \([0,1]\). On each cell it verifies \(\delta(B-1/20)\le999 b_{tu}/1000\) or excludes the cell using projective Gram or cost positivity. This covers a thick box around each node, including every complex orientation and every cost with those data. The 5,081, 953, 550 and 123 accepted intervals refer respectively to \(LL,LH,HH,II\). Very small determinant cells use \(B\le1\).

For the general cost branches put \(R=(1-x)(1-y)-\delta\), \(\tau=(\delta+x+y+z-1)/2-xy\) and \(h_c=((1-y)p_j+(1-x)p_k-\delta)/2\). Negative upper endpoints for \(R,\ xyR-\tau^2\), or \(R(p_jp_k-\delta d)-h_c^2\) exclude a physical cell. The other boxes use the exact polar coefficients and the upper choice of the imaginary cross term. With equal weights the singular-value sum \(U\) satisfies \((U^2-3)^2/4-(3-x-y-z)-2U\sqrt\delta=0\). On \([\sqrt3,3]\) the relevant root increases with both parameters on the negative side of this equation. Convexity, the negative value at \(\sqrt3\) for a positive-volume triple, and bisection enclose it. The code uses the lower and upper parameter endpoints separately and restricts the true root to \([\sqrt3,3]\). In the \(II\) branch it uses \(G\preceq(1+\sqrt{1-4d})Q_i/2\) and the actual overlap amplitude
\[
 \big[U^2-\ell-(1+x+y)+U\sqrt\delta\big]/(U\ell-\sqrt\delta),\qquad \ell=(U^2-3)/2 .
\]
This follows from the equal-weight polar numerator and \(\langle\psi_i,T^{-*}e_i\rangle=1\). All operations, including square roots and subdivisions, round outward. No floating-point fit is accepted as a bound.

## Elimination of the determinant using the whole frame

With \(\sum c_jP_j=I_3\), put \(M=\sum c_jP_j^{\otimes2}\) on the symmetric square and \(\Pi\) its identity projector. Its trace is 3 and the dimension is 6. Hence
\[
 E=\|M-\Pi/2\|_F^2=\sum_{j,k}c_jc_kx_{jk}^2-3/2\ge0,\qquad
 \hat d_i=1-2\sum_j c_jp_j^2 .
\]
The eigenvalues of \(G\) are \(0,e,1-e\). Accordingly \(\operatorname{tr}(\Pi G^{\otimes2})=1-d\), and \(\|G^{\otimes2}\|_F=\operatorname{tr}G^2\le1\). Pairing with \(M-\Pi/2\) gives \(|d-\hat d_i|\le2\sqrt E\). Thus the pointwise penalty can be enlarged by the following replacement:
\[
 (d-D(v))^2\ \longmapsto\ 2(\hat d_i-D(v))^2+8E .
\]
This step retains the joint physical constraint that all directed costs in the row come from one matrix. A single isolated triple does not determine \(\hat d_i\) or \(E\). [Earlier symmetric-square moment](../../qutrit-075/tails/Directional-moment.md)

## Exact contraction into a row

A conditional pair \((j,k)\), \(j<k,\ j,k\ne i\), contributes with prefactor \(c_jc_k\). The determinant is already included in \(P\). In a basis with \(\psi_i=e_1,\ \psi_j=(h,b,0)\), the third-column determinant has squared magnitude \((1-x_{ij})|(\psi_k)_3|^2\). Thus \(\sum_{k\ne i,j} c_k\delta_{ijk}=1-x_{ij}\), including collinear pairs by continuity. Tightness gives \(\sum_{j\ne i}c_j(1-x_{ij})=2,\ \sum_{j\ne i}c_jx_{ij}=1-c_i,\ \sum_{j\ne i}c_ja_{ij}=s_i\). In particular the unordered determinant sum is one.

Write \(C_i=3-c_i\). A term \(h(j)+h(k)\) sums to \(\sum_{j\ne i}c_j(C_i-c_j)h(j)\). A symmetric coefficient table multiplying \(f_t(j)f_u(k)\) contributes half the product of the separate weighted row sums, minus half the repeated-index sum with weight \(c_j^2\). The nonincident term \((x_{jk}-1/4)^2\) sums to its full unordered pair sum less the incident pairs. These formulas evaluate the complete upper bound \(U_i\) from pair data. The expanded profile uses directed **second moments and products of row sums**. Restricting certificates to the previous two features \((p_i,s_i)\) would discard these constraints. [Pair-only evaluator](contract.py) · [Parseval checks](parseval.py)

On both saved Hesse rows \(E=0\) and \(\hat d_i=d\). The node and angular penalties vanish. In the isotropic case all 28 pairs have the \(II\) coefficient. The mixed case has 1 \(LL\), 12 \(LH\), and 15 \(HH\) pairs. The conditional scores per unit trace are exactly
\[
 1/20+28b_{II}/9=179/2250,\qquad
 1/20+(b_{LL}+12b_{LH}+15b_{HH})/9=1463/18000.
\]
These exact values hold for independently varying positive traces. They are scores of the polynomial, distinct from the leakage of the actual ensemble. For the global test, B1 necessarily passes if \(\sum_i c_i s_i U_i\le (1-v)\sum_i c_i s_i/3\). [Integration with optimized-pair and planted-line tests](../profiles/joint.py)

For a Bernstein-profile implementation, the nonincident angular penalty can share the same scalar \(E\). Expanding the square, using \(\sum_{jk}c_jc_kx_{jk}=3\), and removing the diagonal gives
\[
 \sum_{j<k}c_jc_k(x_{jk}-1/4)^2
 =\frac12\left[E+\frac9{16}\left(1-\sum_jc_j^2\right)\right].
\]
The row features \(\sum_{j\ne i}c_j l_t(p_j)^2\) and \(\sum_j c_j p_j^2\) have degrees at most four in directed costs. The subtracted diagonal involves products of two squared Lagrange factors and hence degree at most eight. This identifies a finite set of moments for an expanded profile. One must preserve the same row sums in the optimized-pair and planted constraints. The replay evaluates the expanded test and those branches on shared tuples. Its trace-only bands use the lower-dimensional verified tables; it does not extrapolate a moment profile across the remaining gaps.
