# A six-ray Gram test for arbitrary complex complementary costs

Suppose \(\sum_{i=1}^6 P_i=2I_3\), with rank-one projectors \(P_i\), and put \(\mu=\max_{j\ne k}\operatorname{tr}(P_jP_k)\). The following inclusions hold for **all** complementary costs on the six kernels. They also apply to arbitrary larger frames containing such a six-ray configuration.

| Upper bound on squared coherence \(\mu\) | Certified contact visibility |
|---|---|
| 0.27 | 0.70 |
| 0.25 | 0.712 |
| 0.20 | 0.743 |

All complex phases are unrestricted. The last case has exactly equal squared overlaps since each off-diagonal row sums to 1. The proof chooses among the 15 possible omitted pairs, followed by the certified four-ray simulator at \(b=41/50\).

## Pair response

Fix an omitted pair \(j,k\) and write \(x=\operatorname{tr}(P_jP_k)\), \(a=\sqrt{x}\), \(T=P_j+P_k\), \(C=P_jP_k+P_kP_j\), \(S=I-T/2\). The four remaining effects are whitened by \(S^{-1/2}\). At these coherence levels \(S\) is strictly positive. On diagonalizing \(T\), its nonzero eigenvalues are \(1\pm a\). Exact spectral interpolation gives
\[
 S^{-1/2}=I+A(a)T+B(a)C,\qquad S^{-1}=I+T^2/(1-a^2),
\]
where
\[
 g(a)=\frac1{1-a+\sqrt{2(1-a)}},\quad A(a)=\tfrac12(g(a)+g(-a)),\quad B(a)=\frac{g(a)-g(-a)}{2a}.
\]
The limiting value applies at zero. Use masses proportional to \(A(a)^{-2}\) over all 15 omissions. The function \(g\) is convex, being the reciprocal of a positive concave function. Hence \(A(a)\) is increasing for positive \(a\). With \(s=\sqrt{1+a}+\sqrt{1-a}\), the ratio \(q(a)=B(a)/A(a)=(2+2\sqrt2/s)/(2+\sqrt2s)\) increases from \(1/\sqrt2\) to \(q(\sqrt\mu)\).

For ray \(i\), let \(p\) be a unit generating vector and \(y\perp p\) any unit vector. Put
\[
 v_j=\langle y,P_jp\rangle,\qquad r_{jk}=\langle y,(P_jP_k+P_kP_j)p\rangle.
\]
All following pair sums exclude \(i\). After weighting, the common-label perpendicular leakage of the pure parts, divided by their total trace before depolarization, is at most
\[
 \frac{A(\sqrt\mu)^2\sum_{j<k}|v_j+v_k+q(a)r_{jk}|^2}
 {\sum_{j<k}\langle p,S_{jk}^{-1}p\rangle}.
\]
The factor \(1/2\) from each original frame effect cancels in this ratio. A bound \(L/D\) on the normalized leakage gives visibility \(b(1-3L/D)\).

## Tight-frame sums

Let \(K=\sum_j|v_j|^2\), \(R=\sum_{j<k}|r_{jk}|^2\). We have \(K\le2\mu\) by tightness. Since \(\sum v_j=0\), the sum of \(|v_j+v_k|^2\) over the ten pairs equals \(3K\). Furthermore
\[
 \sum_{j<k}\overline{(v_j+v_k)}r_{jk}=K.
\]
Indeed summing the anticommutator with \(P_j\) over \(k\ne i,j\) gives \(2P_j-P_iP_j-P_jP_i\), whose \(y,p\) matrix element is \(v_j\). The inequality \(|s+t|^2\le2|s|^2+2|t|^2\) and \(\sum_{k\ne i,j}\operatorname{tr}(P_jP_k)=1-\operatorname{tr}(P_iP_j)\) give
\[
 R\le2\mu\sum_{j\ne i}|\langle y,p_j\rangle|^2(1-\operatorname{tr}(P_iP_j))=2\mu(2-K).
\]
Choose \(q_0=0.72\), write \(q_+=q(\sqrt\mu)\), and bound \(|q(a)-q_0|\) by \(\varepsilon=\max(q_+-q_0,q_0-1/\sqrt2)\). The numerator sum is at most
\[
 (3+2q_0)K +2\varepsilon\sqrt{3KR}+q_+^2 R.
\]
After inserting the bound for \(R\) this increases with \(K\) up to \(2\mu\). For the equiangular case use \(q_0=q_+\) and \(\varepsilon=0\).

For the denominator put \(H_{jk}=\langle p,T^2p\rangle\). Its sum is 4, using \(\sum_{j\ne i}P_j=2I-P_i\) and the vanishing total sandwich of \(C\). As \(T^2\succeq(1-\sqrt\mu)T\),
\[
 \sum_{j<k}x_{jk}H_{jk}\ge(1-\sqrt\mu)\sum_{j\ne i}x_{ij}(1-x_{ij})\ge(1-\sqrt\mu)(1-\mu).
\]
Jensen's inequality for \(1/(1-x)\) with weights \(H_{jk}/4\) gives denominator at least \(10+4/[1-(1-\sqrt\mu)(1-\mu)/4]\). It is exactly 15 in the equiangular case. The [standard-library verifier](verify_six_rays.py) inserts one-sided rational square-root bounds in these scalar estimates.

Away from equal frame weights the four-ray responses depend on two separate leverages and their overlap, so the exact anticommutator cancellation no longer controls the same weighted sum. For six equal weights the four-ray coherence test leaves frames with a pair of squared overlap above 0.27. The [global qutrit certificate](../fixedframe/paircover/Pair-cover.md) also covers those frames at 0.70.
