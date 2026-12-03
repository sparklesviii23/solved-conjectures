# A qutrit normal-report bound for any subset of default labels

Use the kernel costs of [the pair-polar argument](../Polar-pairs.md). Write \(m=\min s_i\), \(\sum_i p_i s_i=1\), \(\alpha=(1-v)/3\), and \(h_a(Q)=\operatorname{tr}(A_aQ)-\alpha s_a\). Sample two proposals with probability proportional to \(p_i p_j(1-x_{ij})\), and let \(Q\) project onto the line perpendicular to both. For every nonempty subset \(L\) of \(k\) labels define \(S_L=\sum_{i\in L}p_i s_i\) and \(\bar s_L=\sum_{i\in L}s_i/k\). If all binary assignments fail, the adaptive choice of label on the normal satisfies
\[
 \mathbb E\min_a h_a(Q)
 \le \frac v3\bar s_L-\frac{v S_L-(2v/3)\bar s_L+\alpha}{k}.
\]
In particular this gives a family of exact subset tests to use alongside the fixed least-trace default when several cheap reports are available. Coupled with the matched polar-column cost bound \(F=\sum_i p_i s_i(1-1/\sqrt{2-3p_i})/2\), the right side plus \(F\le2\alpha\) guarantees a passing labeled basis.

Indeed write \(\bar A=\sum_{a\in L}A_a/k\), \(t_i=\operatorname{tr}(\bar A P_i)\) and \(\bar h=\sum_{a\in L}h_a/k\). Both proposal slots have marginal \(p_i\), are distinct, and conditional on either slot \(i\), the mean normal is \((I-P_i)/2\). The latter follows by summing the unnormalized exterior-product projector against the tight mean \(I/3\) of the other proposal. Pointwise truncate \(\bar h-\min h=\sum_{a\in L}(h_a-\min h)/k\) to the sampled labels that belong to \(L\). Conditionally \(\mathbb E[h_i-\bar h\mid i]=(1/2-\alpha)(s_i-\bar s_L)+t_i/2\), and \(\bar h-\min h\ge0\). Therefore \(k\mathbb E(\bar h-\min h)\ge(1-2\alpha)(S_L-\bar s_L\sum_{i\in L}p_i)+\sum_{i\in L}p_i t_i\). Tightness gives \(\sum_i p_i t_i=\bar s_L/3\). For each \(i\notin L\) the binary bound gives \(t_i\le(1-2\alpha)\bar s_L-\alpha s_i\). Substitution and \(\mathbb E\bar h=v\bar s_L/3\) give the displayed inequality.

Since its right-hand side is affine in the indicator vector of \(L\) at fixed cardinality \(k\), fractional inclusions \(w_i\in[0,1]\) with \(\sum_iw_i=k\) are valid by convexity of the hypersimplex. This bound is independent of the certified 7/10 global result.
