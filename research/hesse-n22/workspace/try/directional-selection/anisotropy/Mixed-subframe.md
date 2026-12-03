# Qutrits with arbitrary cost spectra on discarded labels

Let the positive qutrit costs be $A_i$ with traces $s_i>0$. A contact ray $P_i$ is a rank-one projector supported in the kernel of $A_i$. Multiple contact rays can be associated to the same label by duplication. An ONB with reported labels $i_j$ passes at visibility $v$ if

\[
  3\sum_j \langle u_j,A_{i_j}u_j\rangle
  \le (1-v)\sum_j s_{i_j}.
\]

Select any set of labels $G$ on which the smaller eigenvalue on the contact complement is at most $\epsilon s_i$, with $0\le\epsilon<1/2$. Assign any nonnegative weights to the corresponding contact rays. Write $C=\sum_{i\in G}w_iP_i$ and suppose it is positive definite. Set $k=\lambda_{\min}(C)/\lambda_{\max}(C)$. Then a basis using only labels from $G$ passes at

\[
  v\;=\;(1-2\epsilon)u(k)-\epsilon,\qquad
  u(k)=\frac4{\sqrt{21}}\frac{\sqrt{k(k+8)}}{k+2}.
\]

The remaining costs can have arbitrary positive spectra on their contact complements and arbitrary traces. The selected weights can differ from the original POVM weights. Any particular choice gives a certificate. The best $k$ for these contact rays on $G$ is the optimum of the small SDP $kI\preceq\sum w_iP_i\preceq I$, $w_i\ge0$, maximizing $k$.

The argument also allows auxiliary directions. After choosing the top cost rays $Q_i$, use any positive matrices $X_i$ supported on $Q_i^\perp$ and set $C=\sum_{i\in G}X_i$. Their spectral resolutions give the same proof below. This can only improve the best certified $k$ and makes the criterion depend solely on the selected costs. In particular, any POVM excluding their top cost rays gives $k=1$, even when the original contact rays on that subset span poorly.

## A sharp conditioning bound for the cost hull

For each selected cost choose its top eigenprojector $Q_i$, orthogonal to $P_i$. The minimum-purity state $\rho$ in their convex hull satisfies

\[
 t=\operatorname{tr}\rho^2\;\le\;T(k)=\frac{4+k^2/2}{(2+k)^2}.
\]

As $T(k)\ge 1/2$, consider $t>1/2$. The case $t=1$ would make every top ray identical and $C$ singular. Write the ordered eigenvalues of $\rho$ as $r_1,r_2,r_3$. Then $r_1>t>r_2\ge r_3$. Indeed $r_1\ge t$ with equality only when $\rho$ is uniform on its support, and $r_2<1/2$. For $B=\rho-tI$, first-order hull optimality gives $\operatorname{tr} Q_i B\ge0$. Thus $B^{-1}$ is nonpositive on the orthogonal complement of $Q_i$. To see this, express $B=|B|^{1/2}J|B|^{1/2}$ with $J=\operatorname{diag}(1,-1,-1)$. The Euclidean orthogonal complement of any vector of nonnegative $J$-form has nonpositive $J$-form by Cauchy–Schwarz. Apply this to $ |B|^{1/2}\phi_i$ and $ |B|^{-1/2}p_i$, where $Q_i=|\phi_i\rangle\langle\phi_i|$ and $P_i=|p_i\rangle\langle p_i|$.

Consequently $\operatorname{tr}(CB^{-1})\le0$. Normalize $\lambda_{\max}(C)=1$. The diagonal entries of $C$ in the eigenbasis of $B$ are between $k$ and 1. Therefore

\[
 \frac{k}{r_1-t}\le\frac1{t-r_2}+\frac1{t-r_3},\qquad
 k\le 1-\frac{(3t-1)(2t-1)/2}{(t-r_2)(t-r_3)}.
\]

Here the numerator is the second elementary symmetric function of $B$. For fixed $t$ the denominator equals

\[
 r_1^2+(t-1)r_1+t^2-3t/2+1/2.
\]

It increases with $r_1\ge t>1/2$. The largest possible $r_1$ at fixed purity satisfies $r_2=r_3$, from $t\ge r_1^2+(1-r_1)^2/2$. Write $z=\sqrt{(3t-1)/2}$. At these extremal eigenvalues $r_1=(1+2z)/3$, $r_2=r_3=(1-z)/3$, the last upper bound on $k$ is $4(1-z)/(1+2z)$. Rearranging gives the claimed $t\le T(k)$.

The bound on purity is attained at every $0<k\le1$. Set $r=2/(2+k)$ and use the four unit vectors $e\in\{e_2,-e_2,e_3,-e_3\}$. Choose the cost and contact rays along $\sqrt r\,e_1+\sqrt{1-r}\,e$ and $\sqrt{1-r}\,e_1-\sqrt r\,e$, respectively. Their uniform contact mean is $\operatorname{diag}(1-r,r/2,r/2)$, of condition ratio $k$. The uniform cost mean is $\rho=\operatorname{diag}(r,(1-r)/2,(1-r)/2)$, and all four cost projectors have inner product $t$ with it. Hence it minimizes purity and has $t=T(k)$.

## Selecting the basis and restoring the mixed costs

Use the binary or three-label argument of [Pure-pole.md](Pure-pole.md) with threshold $u(k)^2=32(1-T(k))/21$. If $t=1/3$, ordinary independent sampling already gives $\sqrt{8/9}>u(k)$. For $t>1/3$ the active support has at most eight rays. If all binary separations are below $u(k)^2$, every active weight is at most $1-(1-t)/u(k)^2\le11/32$. Conditional distinct sampling therefore yields a triple with $2(1-\operatorname{tr}\tau^2)\ge32(1-t)/21\ge u(k)^2$, as required. This whole argument uses arbitrary positive assigned traces.

Write $\epsilon_i$ for the smaller cost eigenvalue divided by $s_i$. For the selected labels $A_i\preceq s_i[(1-2\epsilon_i)Q_i+\epsilon_i I]$. Apply the pure selection result with assigned traces $s_i(1-2\epsilon_i)$. Substituting this estimate in the pass condition gives $v\ge u(k)-(1+2u(k))\epsilon$.

The exact comparisons in `verify_pole.py` show that the Hesse target is met for each row below. The discarded labels are unrestricted in every row.

| Subframe condition ratio at least | Secondary spectral fraction on chosen labels at most |
| --- | --- |
| 0.69 | 0.0005 |
| 0.75 | 0.007 |
| 0.80 | 0.012 |
| 0.90 | 0.020 |
| 1 | 0.029 |

This sufficient condition leaves tuples with diffuse lower eigenvalues or poorly spanning low-rank-cost contacts open. Sharpness above concerns only the intermediate purity bound.
