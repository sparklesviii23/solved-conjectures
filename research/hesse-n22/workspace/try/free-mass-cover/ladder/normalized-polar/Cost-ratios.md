# Qutrit bounds by contact count and cost ratio

Every physical qutrit contact tuple with at most six rays passes at 0.725, including every jointly real qutrit input and every input with at most five reported outcomes of arbitrary rank. At visibility 0.71, all seven-contact tuples and all inputs with at most seven reported outcomes of arbitrary rank pass. At eight contacts 0.71 is certified for normalized minimum cost \(m\le44/125=0.352\) or \(m\ge 11/20=0.55\). At nine contacts the certified ranges are \(m\le44/125\) and \(m\ge5/8=0.625\). These are witness-side conditions. The independent [conditional-pair theorem](../../recovery/conditional-pair/Conditional-pair.md) gives unrestricted 0.705.

Use the [standalone verifier](verify_cost_ratios.pyz) with `python3 -ISB verify_cost_ratios.pyz`. It uses integer and rational arithmetic. The following argument supplies the geometric input to its new lower-tail tables.

## Optimal assignment in a two-ray plane

Use \(A_i,P_i,p_i,s_i\) from the [polar-pair proof](Polar-extension.md), and put \(B_i=A_i-\alpha s_i I\), \(\alpha=(1-v)/3\). Draw an ordered pair \((i,j)\) with probability \(3p_i p_j(1-x)/2\) where \(x=\operatorname{tr}(P_iP_j)\). Write \(a=\operatorname{tr}(A_iP_j)\), \(b=\operatorname{tr}(A_jP_i)\), and
\[
 u=\sqrt{1-x},\quad y=(a+b)/(s_i+s_j),\quad D=(a-b)/(s_i+s_j),\quad h=(s_i-s_j)/(s_i+s_j),\quad k=1-\alpha .
\]
Parallel rays have zero sampling probability. The compressed costs inside the ray plane are rank at most one, with traces \(a/u^2,b/u^2\). Their supported lines have squared overlap \(x\). Optimizing over the two orthogonal assigned columns gives total mean plane cost
\[
 3\sum_{i\ne j}\omega_{ij} y(1-Q)/2,\qquad
 Q=\sqrt{u^2+x(D/y)^2},\quad
 \omega_{ij}=p_i p_j(s_i+s_j)/2 .
\]
This follows by diagonalizing the difference of the two compressed costs and choosing its smaller eigenvector for the first report. Terms with \(y=0\) have zero cost. The complementary normal line keeps its minimum-cost label and mean projector \(I/3\). The label traces supplied by the two plane columns agree with those of the balanced polar assignment.

If every binary assignment fails, then \(\lVert B_i-B_j\rVert_1<v(s_i+s_j)\). Pinching the difference into the ray plane and its orthogonal normal line gives
\[
 yQ+|ku^2 h-D|\le vu^2 .
\]
Indeed the difference of the two plane eigenvalues is \((s_i+s_j)yQ/u^2\). Subtracting a scalar leaves this eigenvalue difference invariant. The trace norm of the plane compression is at least that difference. The normal contribution has absolute value \((s_i+s_j)|ku^2 h-D|/u^2\).

## Two explicit direction-sensitive bounds

The map \(D\mapsto\sqrt{u^2 y^2+xD^2}\) is 1-Lipschitz. The pinching inequality therefore implies
\[
  y\le u\sqrt{v^2-x k^2 h^2}.
\]
At \(v=71/100\), let \(B=33/250\), \(C=1671/100000\). The first bound is
\[
 (1-u)y/2\le Bx+Cy-\tfrac{2}{125}h^2 y .
\]
For its rational proof use \(y\le u(v-k^2 x h^2/(2v))\) from the square-root tangent. The verifier checks the polynomial \(Bx-u(v-k^2xh^2/(2v))[(1-u)/2-C+(2/125)h^2]\) over \(0\le u\le1\), \(0\le h^2\le(v/k)^2\). Binary failure implies this bound on the trace ratio.

For the optimized assignment the stronger bound is
\[
 (1-Q)y/2\le Bx+Cy-\tfrac{9}{100}\min(h^2,4/25)y .
\]
Put \(z=|D|/y\) and replace \(h\) by its absolute value. The pinching inequality gives \(y(Q-z)\le u^2(v-kh)\) and \(y(Q+z)\le u^2(v+kh)\). These follow from the reverse triangle inequality even if \(D\) and the original \(h\) have opposite signs. Positivity gives \(y\le u^2\). Use \(Q\ge Q_0=u+xz^2/2\), since \(Q+u\le2\). Write \(J=(1-Q_0)/2-C+(9/100)\min(h^2,4/25)\). It suffices on each box to check one of
\[
 -J,\quad Bx-Ju^2,\quad Bx(Q_0-z)-Ju^2(v-kh),\quad Bx(Q_0+z)-Ju^2(v+kh)
\]
is nonnegative. When \(J>0\), \(u>0\) and \(h<v/k\), each of the last two sign checks forces its left factor \(Q_0\mp z\) to be positive. The endpoint bounds follow by continuity. The verifier checks all \((u,z,h)\in[0,1]^2\times[0,v/k]\), splitting at \(h=2/5\) before computing exact tensor Bernstein coefficients. This requires 105,929 leaf boxes.

## How the trace tables use the gain

Set \(S=\sum p_i^2s_i\) and choose the applicable gain \(g(h^2)=(2/125)h^2\) or \(g(h^2)=(9/100)\min(h^2,4/25)\). Tightness gives \(\sum\omega x=1/3-S\) and \(\sum\omega y=1/3\), so the surplus is at least
\[
 2\alpha-vm/3-B-C+3BS+
 3\sum_{i<j}p_i p_j(a+b)g(h^2).
\]
The inequality depends only on normalized traces, directional costs and physical weights. The tables use the row and pair potentials of the [original certificate](../../fixedframe/paircover/Pair-cover.md). In the pair inequality their target is \((s_i z_i+s_j z_j)g(h^2)\) for \(z_i=a/s_i,z_j=b/s_j\). Neighborhood bounds give a common lower enclosure for \(|h|\) at each interpolation vertex. Both gain functions are nondecreasing in \(h^2\). Four vertex tests then cover the box of allowed \(z_i,z_j\). The row uses the scalar surplus terms above. The ordinary polar theorem covers \(m\le0.330\), the quadratic gain covers [0.330,0.340], and optimized plane assignments cover [0.340,0.352].

For a contact cap \(N\), the original row proof uses \(\mu(1-Np_i)\). These terms sum to \(\mu(n-N)\ge0\). The small-tail bound becomes \(S\ge4r/[N(1+r)^2]\) for \(r=\sqrt{3/(1-v)-2}\). At seven contacts and \(v=0.71\) it covers \(m\le0.371\); four further tables cover [0.371,0.625] and the all-contact tables cover [0.625,1]. At six contacts and \(v=29/40=0.725\), the tail uses \(B=139/1000\) and \(C=13777/1000000\) and reaches \(m=171/500\). Ten further exact tables cover [0.342,1]. At eight contacts a separate table at 0.71 covers [0.550,0.625].

A real separating witness for a real input can be chosen by averaging conjugate witnesses. A real optimal contact frame has a weight vertex using at most six real symmetric projectors. More generally, an extremal complex optimizer obeys \(\sum r_i^2\le9\). Two rank-two supports in dimension three have a common line permitting a nonzero opposite perturbation, so at most one rank-two effect occurs. If it occurs there are at most six positive reports and at most seven rank-one contacts after splitting. At five reported outcomes the same count gives at most six contacts after splitting. This proves the arbitrary-rank five-report and seven-report claims at their respective visibilities.
