# A joint constraint on angular costs and frame geometry

Let $G_i=A_i/s_i$, $x_{ij}=\operatorname{tr}(P_iP_j)$, $y_{ij}=\operatorname{tr}(G_iP_j)$ and $a_i=1-2\lambda_2(G_i)$. Define $D=\sum_jp_jP_j^{\otimes 2}-I_{\rm sym}/6$ on the six-dimensional symmetric square. Its exact squared Frobenius norm is $Q=\sum_{i,j}p_ip_jx_{ij}^2-1/6$. For nonnegative $t_i$ with $\sum_i p_it_i=1$,
\[
 \left|\sum_{ij}p_ip_jt_i x_{ij}\left(y_{ij}-\frac{1-x_{ij}}2\right)\right|
 \le \left(\sum_i p_i t_i a_i\right)\sqrt{Q/8}.
\]
This constrains the directional costs of the same physical tuple as its frame potential. For $t_i=s_i$ its coefficient is precisely the trace-weighted mean anisotropy in the volume-polar test.

Indeed, if $S$ is the symmetrizing projector, set $K_i=S[P_i\otimes(G_i-(I-P_i)/2)]S$. In an eigenbasis of $G_i$ whose first vector generates $P_i$, $K_i$ is supported on the two symmetric products of the first vector with the other two. Their eigenvalues are $+a_i/4$ and $-a_i/4$. Thus $\operatorname{tr}K_i=0$ and $\|K_i\|_F=a_i/\sqrt8$. Its pairing with $P_j^{\otimes2}$ is exactly $x_{ij}[y_{ij}-(1-x_{ij})/2]$. Apply Hilbert–Schmidt Cauchy–Schwarz to $D$ and $\sum p_i t_i K_i$, followed by the triangle inequality. This proof covers arbitrary complex phases by unitary covariance. [Exact compression and polynomial checks](verify_directional.py)

A direct test involving only the worst pair overlap is also available. Let $X=\max_{i\ne j}x_{ij}$. Using $\sum_{j\ne i}p_jy_{ij}=1/3$ in the unconditional pair surplus gives the lower bound $(2(1-v)-vm)/3-(1-\sqrt{1-X})/2$. At $v=3/4$ every physical tuple passes if $X\le1-(2/3+m/2)^2$. Thus, for example, $m\le1/4$ and $X\le215/576$ suffice even for different eigenvalue ratios at every label. The directional-moment inequality is a possible further constraint in fitting the two strategies jointly. It is independent of the unrestricted numerical threshold reported in the main proof.
