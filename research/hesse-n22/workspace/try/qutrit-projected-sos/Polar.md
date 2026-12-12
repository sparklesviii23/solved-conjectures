# A triple with large polar trace for arbitrary contact weights

**Exact.** For any rank-one resolution \(\sum_{i=1}^n p_i P_i=I/3\) with positive weights and \(n\le9\), some three distinct indices admit an orthonormal basis with projectors \(R_i\) satisfying
\[
 \sum_{i\text{ selected}}(1-\operatorname{tr}P_iR_i)<137/300 .
\]
There is no weight-balance hypothesis. Thus if \(A_iP_i=0\), \(A_i\succeq0\), and the sum of the three smallest traces is S, then
\[
 \max_i \|A_i\|_{\mathrm{op}}\le (25/137)S
\]
suffices to exclude a strict separator at 3/4. Indeed the total cost is at most the maximum norm times the displayed error, at most S/12. For equal traces s this allows largest eigenvalues up to \(75s/137\). For \(A_i=s(I-P_i)/2\) the same argument gives visibility **463/600**. These are restrictions on the dual costs. The unrestricted 3/4 problem remains open.

## Proof

Choose unit representatives and let G be the Gram matrix of an ordered triple. Write D for its determinant, x for the sum of its three squared overlaps, and \(t=\operatorname{tr}\sqrt G\). Set \(T=763/100\), \(a=167/1000\), \(b=204/1000\).

First, \(t^2\le T\) implies \(D\le a+bx\). To see this, write the three nonnegative square roots of the eigenvalues as u,v,w. Their squares sum to 3 and the second elementary symmetric function of the eigenvalues is \(3-x\). Thus
\[
 ((t^2-3)/2)^2=(uv+vw+wu)^2=3-x+2t\sqrt D .
\]
The function \((((r^2-3)/2)^2-3+x)/(2r)\) increases for \(r\ge\sqrt3\), since its derivative has numerator \(3(r^2-1)^2-4x\) over \(8r^2\), and \(x\le3\). Hence
\[
 D\le f(x)=\frac{(x+((T-3)/2)^2-3)^2}{4T}.
\]
The determinant expansion and the arithmetic-geometric mean inequality give
\(1-x-2(x/3)^{3/2}\le D\le1-x+2(x/3)^{3/2}\).
At \(x=9/20\) the lower bound is greater than f, excluding all smaller x by monotonicity. On \([9/20,21/20]\) the convex quadratic f lies below the line at both endpoints, hence throughout. Above \(21/20\) the upper determinant bound is nonincreasing and already below the line. All scalar comparisons are checked by [polar.py](polar.py).

Now draw three labels independently with probabilities p. By Cauchy–Binet the mean determinant is \(6\det(I/3)=2/9\), and repetitions give determinant zero. Put \(S_k=\sum p_i^k\). The probability of distinct labels is \(1-3S_2+2S_3\), and the unnormalized expectation of x on distinct draws is \(1-5S_2+6S_3\). Indeed for the first pair sum \(p_i p_j(1-p_i-p_j)\operatorname{tr}(P_iP_j)\) over \(i\ne j\) and multiply by three.

The expectation of the line on distinct draws is therefore
\[
 a+b- C S_2+ E S_3,\quad C=3a+5b,\quad E=2a+6b .
\]
Pad the probabilities with zeros to nine entries and set \(r=1/9\). On \([0,1/3]\) the cubic \(-Cp^2+Ep^3\) lies below its tangent at r, since the remainder is \((p-r)^2[-C+E(p+2r)]\le0\). Completeness gives \(p_i\le1/3\). Thus the last display is at most \(a+b-Cr+Er^2=2/9-2/2025\). Some distinct triple has \(D>a+bx\), hence \(t^2>T\).

For this triple take the columns of the unitary polar factor of the matrix of representatives. They give a basis with squared overlaps equal to the squares of the diagonal entries of \(\sqrt G\). The sum of those squares is at least \(t^2/3\) by Cauchy–Schwarz. This proves the claimed error bound. The [exact log](polar.log) is reproduced by running `python3 -IS polar.py`.

## Separate numerical test of the earlier certificate

The [balanced-contact certificate](Result.md) also suggests trading residuals across an edge instead of proving each directed row positive. For equal cost traces set \(E_{ij}=G_{ij}+G_{ji}\). The floating LP tests lower bounds
\[
 E_{ij}\ge A_i+B_i x+C_i y+D_i/q+A_j+B_j x+C_j z+D_j/p ,
\]
where x now means one pair's squared overlap, y and z are its normalized directed costs, and the node functions depend on weight. The count term is used only for nine positive labels. Summation gives a row value \(R_i=A_i(1-p)+B_i(1/3-p)+C_i/3+8D_i\). Impose \(pR_i\ge p\epsilon+\mu(1-9p)\) for \(\mu\le0\). The test rounds the local surplus down to 0.00154 after division by 2^44. It uses necessary binary constraints and, in the second and third runs, the additional normal-direction bound \(|y-z|\le3(1-x)/4\) obtained by testing the difference of the two costs on the pair normal.

**Floating only.** Coarse grids yielded positive trial margins. Finer grids gave negative margins even with the count term. This is a failure of the fitted bounds, without a physical counterexample. From this directory with NumPy and SciPy installed and the sibling directory available, replay with `python trade.py`, `python normaltrade.py`, `python counttrade.py`. See [first log](trade.log), [normal constraint](normaltrade.log) and [count constraint](counttrade.log).
