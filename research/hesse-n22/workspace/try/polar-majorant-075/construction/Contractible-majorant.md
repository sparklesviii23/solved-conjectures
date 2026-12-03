# An explicit volume-polar majorant

Put $p_{ij}=1-x_{ij}$ and let $B_i(j,k)$ be the sharp two-cost envelope for equal polar weights. The polynomial

$$
M_i(j,k)=\frac{s_i(x_{ij}+x_{ik})}{24389}
\bigl(9261\det G_{ijk}+1152\bigr)
$$

majorizes $\delta B_i(j,k)$ throughout the physical domain. Its contracted row bound is

$$
\sum_{j<k:\ j,k\ne i}c_jc_kM_i(j,k)
=\frac{s_i}{24389}\sum_{j\ne i}c_jx_{ij}
\bigl[9261(1-x_{ij})+1152(3-c_i-c_j)\bigr].
$$

The normalized Hesse score for this universal polynomial is $12845/48778$, both with isotropic costs and with the mixed costs at $e_i=79/200$. If the cost is known to be isotropic, halving the polynomial still gives a universal bound in that subclass and scores $12845/97556$. These scores exceed $1/12$.

## Pointwise proof

Assume $\delta>0$. Every point of the stated physical domain is realized by a positive-definite Gram matrix $G$ of three unit rays. For $xy>0$, choose $G_{ij}=\sqrt{x}$, $G_{ik}=\sqrt{y}$, and $G_{jk}=\sqrt{xy}+r$, where $r=(\tau_{\rm r}+{\rm i}\sqrt{xyR-\tau_{\rm r}^2})/\sqrt{xy}$. For $xy=0$, take $r=\sqrt R$ and the same expression for $G_{jk}$. The domain enforces $\tau_{\rm r}=0$. In both cases $|G_{jk}|^2=z$, and the Schur complement of the $i$ entry has determinant $\delta$ and positive diagonal entries.

Write $T$ for the three unit columns and $Q=T G^{-1/2}$ for their polar factor. Set $\sigma=(G^{1/2})_{ii}$. Since $T^*Q=G^{1/2}$, the squared norm of the projected column $(I-P_i)Q_i$ is $L=1-\sigma^2$. The cost of any physical $A_i$ is at most $s_i L$, by $0\preceq A_i\preceq s_i(I-P_i)$. The same bound applies to $B_i(j,k)$ because that envelope takes the larger cost of physical completions of the two known directed costs. For positive $\delta$ the projected rays are independent, and each admissible phase in the compressed cost gives a Hermitian matrix with trace $s_i$, determinant $d_i$, and nonnegative spectrum. The isotropic case has cost exactly $s_iL/2$.

Let $\lambda$ be the least eigenvalue of $G$. The $i$-th diagonal entry of $G$ is one, so

$$
\begin{aligned}
L&\le 2(1-\sigma)=[(I-G^{1/2})^2]_{ii}\\
&\le \frac{[(I-G)^2]_{ii}}{(1+\sqrt\lambda)^2}
=\frac{x_{ij}+x_{ik}}{(1+\sqrt\lambda)^2}.
\end{aligned}
$$

The matrix inequality follows eigenvalue by eigenvalue from $(1-\sqrt t)^2=(1-t)^2/(1+\sqrt t)^2$. The two other eigenvalues multiply to at most $9/4$ because their sum is at most three. Thus $\sqrt\lambda\ge(2/3)\sqrt\delta$.

For $u=(2/3)\sqrt\delta$ and $u_0=8/21$, the polynomial identity

$$
\begin{aligned}
&(u^2+u_0^3)(1+u)^2-u^2(1+u_0)^3\\
&\qquad=(u-u_0)^2[u^2+2(1+u_0)u+u_0]\ge0
\end{aligned}
$$

gives $\delta/(1+(2/3)\sqrt\delta)^2\le (9261\delta+1152)/24389$ after dividing by the positive factors. This proves the inequality. At $\delta=0$, the volume-weighted left side is zero and the right side is nonnegative.

## Contraction and Hesse evaluation

For $j\ne i$, the determinant is $\det G_{ijk} = p_{ij}\langle n_{ij},P_kn_{ij}\rangle$ when $p_{ij}>0$, where $n_{ij}$ is a unit normal to the span of $i,j$. Parseval gives $\sum_{k\ne i,j}c_k\det G_{ijk}=p_{ij}$. If $p_{ij}=0$, each term is zero and the same identity holds. Taking the trace of Parseval gives $\sum_{k\ne i,j}c_k=3-c_i-c_j$. Expanding $x_{ij}+x_{ik}$ in the symmetric unordered pair sum gives the stated contraction.

At Hesse, $c_i=1/3$, all distinct overlaps are $1/4$, and $\sum_{j\ne i}c_j x_{ij}(1-x_{ij})=1/2$. Also $\sum_{j\ne i}c_jx_{ij}(3-c_i-c_j)=14/9$. Each row therefore has the normalized score above, independent of the choice of unit-trace costs.

Run the accompanying verifier with python3 -IS for exact rational verification of the tangent identity, coefficients and Hesse contractions. The physical-domain bound has the analytic proof above.
