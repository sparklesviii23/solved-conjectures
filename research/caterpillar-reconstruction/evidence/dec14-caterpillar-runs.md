# A one-sided local contact criterion

A partial result for Bingham et al., arXiv:2610.31785v1, Conjecture 6.1. Use the full polynomial \(P_T(q,t)\). Consider caterpillars with at most one pendant leaf at each nonleaf-spine site and at least two pendant-bearing sites. Fix an integer \(b\ge2\); assume both trees have every distance between successive pendant-bearing sites either 1 (short) or b (long).

**Theorem.** If on **one** tree every run of consecutive short gaps has length at most
\[
                         \max\{1,b-2\},
\]
then equality of the polynomials forces isomorphism. There is no restriction on the other tree's short-run lengths. There is no bound on the number of gaps, on either total count or on order. For example, \(b=2\) permits any sequence avoiding two consecutive 1s on the first tree. No claim is made about comparisons with trees outside the indicated alphabet or with higher leaf multiplicities.

This is a local version of the binary-gap orientation problem. Unlike dec14-caterpillar-short.md it does not assume a small total number of shorts or even a bound on cumulative drift. The companion dec14-caterpillar-runs.py checks finite instances; its search is not part of the proof.

## 1. First discrepancies

Put \(c=b-1\). Write \(L\) for the number of marks (pendant-bearing sites), \(M\) for the number of spine edges. The ends are marks. Both numbers are determined by the content rule (dec14-caterpillar-five.md §1). Let \(x_j\) and \(y_j\) be the distances of the j-th successive mark from the left and right ends, starting at \(x_0=y_0=0\), so \(y_j=M-x_{L-1-j}\). The increments are the gaps. Use
\[
  P=1+z+\cdots+z^M+\sum_{j=1}^{L-2}z^{x_j},\qquad
  Q=1+z+\cdots+z^M+\sum_{j=1}^{L-2}z^{y_j}.
\]
These are the degree-minus-one polynomial and its reversal. Use primes on the second tree, while the unprimed tree satisfies the run bound. By dec14-caterpillar-binary.md §2 the unordered pair of increments at each index j agrees between the trees. By the variance calculation in its §1 or dec14-caterpillar-spaced.md §2, the polynomial \(C=PQ-P'Q'\) satisfies
\[
                  C(-p)\equiv0\pmod{p^M},\quad p=2,3.               \tag{1}
\]
Consequently if integral coefficients of C vanish before an index below M, its coefficient at that index must be divisible by six. This also applies after multiplication by any integer polynomial.

Suppose the trees are not isomorphic. Align them at the first asymmetric increment index j, and let k be the first ordered increment disagreement. Then \(j<k\le(L-1)/2\) by reflection. Reverse both trees if needed so that the unprimed left increment at k is short. Set \(h=\min(x_j,y_j)\).

Let i be the first index where the **unordered positions** differ, if there is one. The previous two positions can be aligned; to differ at i they must be distinct, with separation \(D\) a positive multiple of c, and the two increments at i must be swapped. At the smallest new position e one acceleration by a short increment from the nearer position occurs on just one tree. Thus \(S=P+Q-P'-Q'\) starts at \(z^e\) with coefficient of magnitude one, since no later position can contribute there. Such i is an interior-mark index. If there is no such i, \(S=0\).

Use
\[
            C=(P-P')(Q-P')+P'S.                                \tag{2}
\]
If \(i=k\), the first product starts strictly after e, since its first factor cannot occur before the least new position, and the second factor has zero constant term. This contradicts (1). Hence k preserves the unordered positions. The two preceding coordinates must agree, so at k let \(p_0=x_k=y'_k\) be the nearer position; the other is \(p_0+c\). The first factor in (2) starts at \(p_0\) with coefficient 1, the second starts at h with coefficient \(\pm1\). Indeed the unprimed and primed orders agree through k−1, and the first asymmetry is at j. We have \(2p_0+c\le M\) by reflection, \(h<p_0\). Therefore (1) forces i to exist,
\[
                       e=p_0+h,
\]
and the two leading signs in (2) to cancel. As S is reciprocal, \(e\le M/2\). The nearer side at j has to receive at least one long increment before k (to equalize the two coordinates at k−1), so \(p_0-h\ge c+2\). In particular \(e+c<M\).

## 2. A short polynomial trade

Normalize the two factors of the first product in (2) and S by removing their leading powers and signs. Call the resulting three polynomials \(U,V,W\), respectively. The leading cancellation means
\[
                 (UV-P'W)(-p)\equiv0\pmod{p^{M-e}},\quad p=2,3.
\]
Let \(u\) be the unprimed left short-run length starting at k, \(v\) the short-run length on the nearer side at j, \(w\) the short-run length on the nearer position's accelerating side at i, and g the length of the initial short run on the primed left (possibly zero). The key point is
\[
                 1\le u,v\le \max(1,c-1).
\]
For u this is by orientation; for v the first long on the nearer side already occurs before k, where the trees agree. No bound on w or g is imposed.

Write \(A_d=1+\cdots+z^{d-1}\) for \(d\ge1\). Through degree c inclusive we have
\[
\begin{array}{ll}
 U=A_u-z^c, & V=A_v-z^c,\\
 W=A_w-z^c-[D=c]z^c,&
 P'=(1+z-z^{g+1})/(1-z).
\end{array}                                                       \tag{3}
\]
Indeed a short-start branch visits consecutive positions for its run length, and the next long advance cannot contribute by degree c. Its paired long-start branch contributes exactly the delayed mark at c. At i there is one more comparison from the more distant position in the opposite sign, contributing exactly the one extra negative term shown if \(D=c\). All terms used are interior by \(e+c<M\). The formula for \(P'\) counts the baseline and its consecutive initial marks.

For \(c=1\) the coefficient of z in UV is \(-2\), while in \(P'W\) it is between \(-1\) and 2. The discrepancy cannot be divisible by six. Suppose \(c\ge2\). Multiplication by \((1-z)^2\) permits comparison through degree \(c-1\) as a polynomial:
\[
      (1-z^u)(1-z^v)\equiv(1+z-z^{g+1})(1-z^w)\pmod{z^c}.          \tag{4}
\]
Indeed the absolute coefficient difference is at most four, and a first nonzero difference there would be divisible by six by (1).

If \(g=0\), (4) is impossible since \(u,v<c\): the negative coefficients on the left have total magnitude two, but on the right at most one. If \(g>0\), the linear coefficients force \(w=1\) and \(u,v\ge2\), already excluding \(c=2\). Now the right side is \(1-z^2-z^{g+1}+z^{g+2}\). The negative coefficients on either side do not cancel within their own side; hence \(\{u,v\}=\{2,g+1\}\) as multisets and \(g+1<c\). The positive exponents \(u+v=g+3\) and \(g+2\) differ, so \(g+2\ge c\). Thus \(g=c-2\), \(\{u,v\}=\{2,c-1\}\).

Finally return to (3). The coefficient at c of UV is \(-2\), since \(A_u A_v\) has degree \(c-1\). That of \(P'W\) is \(1-1-[D=c]=-[D=c]\). All lower coefficients agree by (4). This contradicts (1), completing the proof.
