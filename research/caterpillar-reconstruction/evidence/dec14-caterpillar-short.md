# Two spacing lengths, one of them equal to one

A partial reconstruction result for Bingham et al., arXiv:2610.31785v1, Conjecture 6.1. Only the scalar using all four colors at \(t=1\) is needed. It complements dec14-caterpillar-spaced.md §3 (there both allowed spacings are at least two).

**Theorem.** Suppose that every nonleaf-spine site has zero or one pendant leaf. Fix \(b\ge2\) and assume the distances along the spine between successive pendant-bearing sites are all in \(\{1,b\}\), with s occurrences of 1. If \(s<b\), the four-color scalar distinguishes this tree within the class with this palette of allowed distances. There is no bound on the number r of occurrences of b.

There is also a local sufficient condition in §4, allowing arbitrarily many short gaps. These results do not resolve arbitrary spacings or exclude rivals outside the alphabet.

## 1. Ordered labels and the scalar data

Put \(L=r+s+1,\ M=br+s,\ c=b-1\). The number of leaves L and the number of spine edges M are known by dec14-caterpillar-five.md §1, so r and s are known too. Number the \(L-1\) gaps from the left starting at 1. Let \(U_0<\cdots<U_{r-1}\) be the indices of the b-gaps, and \(V_i=L-U_{r-1-i}\) the corresponding list read from the right. By the mod-nine signature of dec14-caterpillar-binary.md §2 the **multiset union** of these two lists is known. Thus r or s at most one is trivial. Assume both at least two.

Write \(P(X)=\sum_{i=0}^M b_i X^i\) for the degree-minus-one profile. The two endpoint coefficients are one, all interior entries are two except for the blanks strictly inside b-gaps, where the entries are one. Set \(P^*=X^M P(1/X)\). By the distance evaluation of dec14-caterpillar-spaced.md §2,
\[
                    P(-3)P^*(-3)\pmod{3^M}
\]
is fixed. In fact the low coefficients of \(P P^*\) at \(X^j,\ 0\le j<M\), count pairs of vertices at distance \(M+2-j\).

The sequence of blanks in the \(i\)-th b-gap starts at \(U_i+ci\) and has length c. Hence
\[
 (1-X)P(X)=(1+X)(1-X^M)-(1-X^c)\sum_i X^{U_i+ci}
\]
and the analogous formula for \(P^*,V\). Write \(\beta=1+X\) and
\[
 A(t)=\sum_i X^{U_i}t^i-\frac{\beta}{1-t},\qquad
 B(t)=\sum_i X^{V_i}t^i-\frac{\beta}{1-t}.
\]
Evaluate at \(X=-3,\ t=X^c\). Then \(1-X^c\) is a 3-adic unit, and \((1-X)P(X)\equiv-(1-t)A(t)\pmod{3^M}\).

For two candidates use primes on the second word. By the known multiset union, the difference
\[
 D(t)=A(t)B(t)-A'(t)B'(t)=\sum_k D_k(X)t^k
\]
is a polynomial: the terms with denominator \((1-t)^2\) cancel, and the difference of the two linear numerators multiplying \(-\beta/(1-t)\) vanishes at 1. We obtain
\[
                 \sum_k D_k(-3)(-3)^{ck}\equiv0\pmod{3^M}.             \tag{1}
\]

## 2. A convolution inverse

In this section the spacing b plays no role. At \(X=-3\), the coefficients through \(t^{r-1}\) of \(A(t)B(t)\), together with the multiset union, determine the two lists up to exchange.

Suppose otherwise. Put \(j=\operatorname{ord}_t(A-A')\) and \(k=\operatorname{ord}_t(B-A')\), both finite. Let \(i=\operatorname{ord}_t((A+B)-(A'+B'))\), possibly infinite. At each index the sums of powers of \(-3\) determine their two positive exponents, since after equal powers are collected the smallest differing exponent would have nonzero coefficient of magnitude at most two. Thus i is precisely the first discrepancy in unordered pairs of indices.

If i is finite the two words have used the same multiset of labels before i. The least remaining label must be used at index i in both words, since each list is increasing. Consequently the first difference at index i is just \(X^g-X^{g'}\) for two distinct positive exponents. If i is infinite, reversal of the lists implies \(j,k\le(r-1)/2\): any discrepancy at a rank is also a discrepancy for the same comparison at the reflected rank, since the unordered pairs agree.

Use
\[
 D(t)=(A-A')(B-A')+A'\big((A+B)-(A'+B')\big).
\]
The first possible rank is \(l=\min(j+k,i)\le r-1\). Its coefficient is nonzero unless \(j+k=i\) and the two terms cancel. In such a cancellation, 3-adic valuation gives \(\min(g,g')\) equal to the sum of the two initial exponents in the differences of powers at j and k. Cancelling these powers of \(X=-3\) and choosing the sign modulo 3 would give
\[
             (X^u+2)(1-X^w)=-(1-X^a)(1-X^d),                    \tag{2}
\]
where \(u=U'_0\) and \(w,a,d\) are positive integers.

For \(u=1\) this requires \(1-X^w=(1-X^a)(1-X^d)\). Since \(8/9\le |1-X^{-v}|\le4/3\) for \(v\ge1\), the ratio of the magnitudes after removing the leading powers lies strictly between \(1/3\) and 3. Thus \(w=a+d\), which makes the two signs opposite. For \(u\ge2\) the same bounds and \(7/9\le |1+2X^{-u}|\le11/9\) imply \(u+w=a+d\): the possible correction ratio between the two sides lies between \(7/18\) and \(33/16\). Cancelling the leading terms now gives
\[
                   X^u+3=2X^w+X^a+X^d .
\]
Divide by X and reduce modulo 3. This forces either \(w=1,\ a,d>1\), or \(w>1,\ a=d=1\); the latter contradicts \(u+w=a+d\). In the former case \(u=a+d-1\ge3\) and \(3^u\le9+2\cdot 3^{u-1}\), so \(u=3\), \(a=d=2\), which fails by substitution.

This proves the claimed inverse. At its first rank l the integer polynomial \(D_l(X)\) has coefficient absolute sum at most ten, since it is a sum of at most one product of two differences of powers and one product of \(X^u-1-X\) with a difference of powers. This conclusion also holds before evaluation at \(X=-3\): the vanished lower unordered differences are identities of polynomials.

## 3. Separating the first rank

Every \(D_k(X)\) has order at least \(k+2\), and for \(k<r\) its degree is at most \(k+2+s\). For a product term use
\[
 U_i+V_j=L+U_i-U_{r-1-j},\qquad i+j=k.
\]
If \(k<r\) the rightmost U index is at least i, giving the claimed upper bound. If \(k\ge r\) the displayed upper bound need not hold, but the lower bound \(U_i+V_j\ge k+2\) always holds, which is all that is needed at those k. For the terms with factor \(-\beta\), the cumulative difference of label powers through rank k has degree at most \(k+1+s\), and has order at least \(k+2\) since every label of value \(\le k+1\) is already used by that rank in either word. At \(k\ge r-1\) it vanishes. Moreover \(D_{r-1}=0\) identically since every product exponent there equals L. Hence \(l\le r-2\).

At \(k=l\) we therefore have \(0<|D_l(-3)|\le10\cdot3^{l+2+s}\). The integer is also divisible by 4 since \(D_l(1)=0\). By (1) and the lower bounds for later terms, \(D_l(-3)\) is divisible by \(3^{l+3+c}\), since \(M-cl\ge l+3+c\) for \(l\le r-1,\ s\ge2\). When \(c\ge s\) this would give
\[
            |D_l(-3)|\ \ge\ 4\cdot3^{l+3+c}>10\cdot3^{l+2+s},
\]
a contradiction. This proves the theorem.

## 4. Local version

For \(0\le k\le2r-2\) let \(m_k,M_k\) be the minimum and maximum of \(U_i+V_j-k-2\) and \(U'_i+V'_j-k-2\) over \(i+j=k\). The minima are nondecreasing because \(U_i-i,V_j-j\) and their primed analogues are nondecreasing. Set \(n_k\) equal to the minimum of \(U_{k+1},V_{k+1},U'_{k+1},V'_{k+1}\) minus \(k+2\) when \(k+1<r\), and \(+\infty\) otherwise; these also are nondecreasing. Write \(m'_k=\min(m_k,n_k)\), where the prime here marks the refined minimum, **not** a different list.

By using the unused portion of the multiset union for the cumulative difference, \(\operatorname{ord}_X D_k\ge k+2+m'_k\). For \(k<r\), \(\deg_X D_k\le k+2+M_k\), since for instance \(U_k+1\le U_k+V_0\). Thus the same proof excludes a collision whenever at each \(0\le k\le r-2\) one has
\[
  \min\{M-ck,\ k+3+c+m'_{k+1}\}\ge k+3+M_k.                    \tag{3}
\]
The first bound is automatic. Thus it suffices that \(M_k-m'_{k+1}\le c\) throughout, regardless of s. These criteria are comparisons within the specified class of candidate pairs, not an assumption about the unknown tree's orientation.

For instance, put \(\rho=L/(r+1)\). If all long-index labels satisfy
\[
          |U_i-\rho(i+1)|\le\delta,\qquad 4\delta\le b+\rho-2 ,
\]
on both candidates, the same bound holds for their V lists by reflection. It is not assumed to transfer automatically by the union alone. For the comparison with the same bounds we have \(M_k\le(\rho-1)(k+2)+2\delta\) and \(m'_{k+1}\ge(\rho-1)(k+3)-2\delta\), yielding (3). In particular \(b=2,\ \delta=\rho/4\) works for arbitrarily many short and long gaps.

The companion dec14-caterpillar-short.py checks the convolution and its bounds on finite examples. No finite cutoff enters the argument.
