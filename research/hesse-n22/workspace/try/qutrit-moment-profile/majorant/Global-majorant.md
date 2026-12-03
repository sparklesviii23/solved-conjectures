# A bounded, pair-contractible upper envelope for the ordinary polar ensemble

Put \(G_i=A_i/s_i\), \(G_iP_i=0\), \(\operatorname{tr}G_i=1\), \(d_i=e_i(1-e_i)\) for \(0\le e_i\le1/2\). At pivot \(i\), unordered neighbors \(j,k\) have conditional masses \(c_jc_k\delta_{ijk}\), where \(\delta\) is the normalized triple Gram determinant. These masses sum to one. The required upper bound on the trace-weighted mean leakage is \((1-v)/3\), with trace weights \(c_is_i/3\). Every bound below concerns the same ordinary polar assignment and the same normalized costs.

## A global polynomial bound with small coefficients

Let \(G\) temporarily denote the three-column Gram matrix. The polar column's overlap amplitude with its kernel generator is \((\sqrt G)_{ii}\). For positive-volume triples the two largest eigenvalues have product at most \(9/4\) by the trace constraint. Hence \(\lambda_{\min}\ge4\delta/9\). Applying the scalar identity
\[
 \sqrt t=1+(t-1)/2-(t-1)^2/[2(1+\sqrt t)^2]
\]
in the pivot state gives amplitude at least \(1-u/2\), with \(u=(x_{ij}+x_{ik})/(1+2\sqrt\delta/3)^2\). Thus the cost is at most \((1-e_i)(u-u^2/4)\). The function of \(u\) is increasing and concave on \([0,2]\). The scalar factor in \(u\) is convex in \(\delta\) on \([0,1]\) by composition of a decreasing convex function and a concave function. Its endpoint chord gives the polynomial upper bound \(u\le (x_{ij}+x_{ik})(1-16\delta/25)\).

For \(x=x_{ij}<1\) let \(N\) project onto the common normal. Then \(\delta_{ijk}=(1-x)\operatorname{tr}(NP_k)\). Parseval gives \(\sum_k c_k\delta_{ijk}=1-x\) and
\[
 \sum_k c_k\delta_{ijk}^2\ge(1-x)^2
 \max\{1/(3-c_i-c_j),\,1/2-\sqrt{3E/10}\}.
\]
The first lower bound is Cauchy–Schwarz on the remaining labels. The second is the projected symmetric-square inequality applied to a rank-one projector. Terms at \(x=1\) vanish. Consequently the conditional mean of \(u\) is at most
\[
 U_i=\sum_{j\ne i} c_j x\big[(1-x)-\tfrac{16}{25}(1-x)^2
 \max\{1/(3-c_i-c_j),\,1/2-\sqrt{3E/10}\}\big].
\]
Jensen gives the global row majorant \((1-e_i)U_i(1-U_i/4)\). The code uses a rational upper bound for \(1-e_i\) from the moment enclosure. The row bound is at most one. It is zero for a coordinate basis. Dropping the negative terms gives \(U_i\le\sum c_j x(1-x)\). Thus if binary failure holds and \(R_v=3/(1-v)-2\), the normalized leakage is at most \(R_vm(3/2-E)/3\). This supplies an independent large-\(E\) branch at every visibility in the report.

## Local interval bounds with bounded charges for exceptional pairs

One alternative per row groups neighbors by directed cost. The isotropic interval centers are \(x=1/4,p=3/8,d=1/4\), with common radius \(10^{-4}\). The mixed centers are \(x=1/4,p\in\{237/800,321/800\},d=9559/40000\), with common radius \(10^{-5}\). Use a group test only when the full certified determinant interval is in its allowed interval. For a triple with both incident edges and its nonincident overlap in the accepted boxes, the outward-rounded polar envelope proves
\[
 \delta B\le\delta/20+b_{tu}.
\]
The offsets for \(LL,LH,HH,II\) are respectively \(1/1000,9/1000,23/2000,19/2000\). The archived equal-weight inverse-column calculation is reused with independent intervals on the three overlaps, the two costs and the cost determinant. All determinant subintervals are covered. For the \(LL\) box, the fraction of a projected neighbor on the larger cost eigenspace is at most \(r=((237/800+\epsilon)/(3/4-\epsilon)-e_{\min})/(1-2e_{\max})\). The two-by-two determinant of two such vectors has absolute value at most \(2\sqrt r\) after normalization. Thus \(\delta\le4(3/4+\epsilon)^2r\). This avoids dividing by a near-zero determinant.

Sum the offsets inside each group by its mass and its squared-weight sum. For an exceptional incident neighbor charge at most \((1-e_i-1/20)c_j(1-x_{ij})\) for all triples involving it. For an exceptional nonincident edge charge at most \((1-e_i-1/20)c_jc_k(1-x_{jk})\), using \(\delta\le1-x_{jk}\). Double charging is safe. Take the smaller of this row bound and the global polynomial bound. The resulting envelope uses only pair data, row sums and \(E,Q_i\). Numerical fitting plays no role in the envelope proof.

The Hesse scores are \(179/2250\) and \(1463/18000\), both below \(1/12\). Four exact off-Hesse fixtures, reconstructed from integer rays and costs, are also replayed. The new polar upper bound alone exceeds the budget on those fixtures. Their optimized conditional pairs pass. This remains the important limitation of this envelope on general geometries.
