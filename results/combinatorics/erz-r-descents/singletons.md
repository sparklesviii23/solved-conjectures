# Adjacent-drop distributions for four single forbidden patterns

For a fixed integer \(r\ge0\), let \(F=F(x,t)\) count permutations avoiding one specified pattern by length and by the number of adjacent drops greater than \(r\). The empty permutation contributes 1. This note gives the distributions for \(132,231,213,312\) at every length. Reverse-complement takes \(132\) to \(213\) and \(231\) to \(312\), preserving the drop sizes. The usual \(r=1\) specialization and the maximum decompositions are prior work; see [Elizalde–Rivera–Zhuang, Sections 2 and 4](https://arxiv.org/html/2408.15111v2).

For a nonempty permutation of length \(n\), the first-entry deficit is \(D=n-\pi_1\). Let \(H_d\) count permutations with \(D=d\). Use separate \(F,H\) for each pattern. Write \(C_j\) for the Catalan numbers. Both classes have Catalan counts without the drop weight, by the usual split at the maximum: \(\pi=L\,n\,R\). For \(231\), the left side takes the lowest values. For \(132\), it takes the highest remaining values. Otherwise \(n\) and an inverted pair across the sides create the forbidden pattern. With the stipulated value ranges, no forbidden triple crosses the split, including triples not using \(n\). Each side is therefore an arbitrary shorter avoider after standardization.

## 231 (and 312)

Put \(K=\sum_{0\le j<r}C_jx^j\) and \(u=t-1\). The defining equation, with \(F(0,t)=1\), is
\[
(F-1)(1+uxK)=xF[1+t(F-1)].
\]

There is no drop into \(n\). If the right side is nonempty, the drop from \(n\) equals \(1+D_R\); give the right side the extra weight \(t\) exactly when \(D_R\ge r\), and call the resulting series \(G\). Then \(F=1+xFG\), and \(H_0=xG\) because deficit zero means an empty left side. If the left side is nonempty, the parent deficit is \(1+|R|+D_L\). For \(1\le d<r\) all right sides that can occur have length \(b\le d-1\), so neither their internal drops nor the outgoing drop from \(n\) can be marked. Thus
\[
H_d=x\sum_{b=0}^{d-1} C_b x^b H_{d-1-b}= C_d x^d H_0.
\]
The second equality follows by induction from the Catalan recurrence. The right-side series is \(G=1+t(F-1)-uxGK\). Substituting \(xG=(F-1)/F\) gives the displayed equation. At \(r=0\) the sum is empty. The equation determines coefficients successively because every term other than the isolated \(F-1\) has a factor \(x\).

## 132 (and 213)

Let \(C(x)=\sum_{a\ge0}C_ax^a\), \(A_a=C_a x^a\), and \(B_{a,d}=x^a[x^a](xC(x))^{d+1}\) for \(d\ge0\). Set \(B_{a,-1}=\mathbf1_{a=0}\), \(Z=x[1+t(F-1)]\), and \(H_{-1}=1\). The finite system is
\[
\begin{aligned}
H_d &= ZH_{d-1}+(1-t)x\sum_{a+j<r} B_{a,d-1}H_j, &0\le d<r,\\
F &= 1+ZF+(1-t)x\sum_{a+j<r} A_a H_j.
\end{aligned}
\]
The sums use nonnegative \(a,j\). There is again no drop into \(n\). If the right side is nonempty, the drop from \(n\) is \(a+1+j\) with \(a=|L|\), \(j=D_R\). The factor \(Z\) initially marks every nonempty right side, and the correction removes the extra \(t\) when \(a+j<r\). In those corrected terms the left length is less than \(r\), so internal left drops never count. The parent deficit is 0 for an empty left side, or \(1+D_L\) otherwise. With no drop weight the deficit-\(d\) series is \((xC)^{d+1}\): take \(d\) successive nonempty left descents in the decomposition tree, then one maximum with an empty left side, giving \(d+1\) arbitrary Catalan right sides. Thus the relevant left contribution in the correction is \(B_{a,d-1}\), with \(-1\) accounting for the empty left side.

Both equations calculate coefficients from lower degrees because all feedback has a factor \(x\). The finite \(H\)-system is linear in \(H_0,\dots,H_{r-1}\) for a fixed \(F\), with matrix equal to the identity at \(x=0\). Eliminating it and clearing the denominator yields a nonzero polynomial for \(F\) (its specialization at \(x=0\) is \(F-1\)).

## Exact replay and scope

Run `python3 verify_singletons.py` from this folder. The script constructs the unweighted and weighted data independently by direct permutation enumeration and checks 54 equations on coefficients through length eight. It uses integer encoding of polynomials in \(t\): the signed coefficients in these truncated checks are smaller in absolute value than half the encoding base, so equality of the encoded coefficients detects equality of the polynomials.

Example: for \(n=5,r=2\), the two representative polynomials are \(19+22t+t^2\) for \(132\) and \(29+13t\) for \(231\). These equations plus the [pair classification](all-pairs.md) leave the singleton cases \(123,321\) outside this entry. No priority or Lean claim is made.
