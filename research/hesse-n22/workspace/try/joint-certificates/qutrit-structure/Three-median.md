# An exact joint reformulation as rounding a geometric median

For nonzero qutrit costs $A_i$ admitting a kernel POVM, put $s_i=\operatorname{tr}A_i$, $T_i=A_i-s_iI/3$. On the eight-dimensional real vector space of traceless Hermitians use the asymmetric gauge $\nu(H)=\lambda_{\max}(H)$. It is subadditive, nonnegative and positive except at zero, and $\nu(-H)\le2\nu(H)$ by the traceless three-eigenvalue identity.

Define the homogeneous concave function on nonnegative weights
$$
 L(p)=\min_{\operatorname{tr}X=0}\sum_i p_i\nu(X-T_i).
$$
For positive total weight its minimum is attained since $\nu(X-T_i)\ge \nu(X)-\nu(T_i)$. Write $p_i=c_i/3$, where $c_i$ are traces of the kernel POVM. Then $L(p)=\sum_i p_i s_i/3$. Indeed $X=0$ gives that value. If $\rho_i$ are the normalized kernel effects, $\lambda_{\max}(X-T_i)\ge\operatorname{tr}(\rho_i X)+s_i/3$. Sum using $\sum p_i\rho_i=I/3$ to prove the reverse inequality.

For a multiset of three slots let $q_i$ be the multiplicity divided by three. The greatest dual lower bound for the assigned projective cost equals
$$
 \sum_{j=1}^3 s_{i_j}/3-3L(q).
$$
To see this, dualize the exact trace-one three-slot SDP. In $A_{i_j}-Y-t_jI\succeq0$ absorb $\operatorname{tr}(Y)/3$ in the $t_j$, leaving a traceless $X$. Each largest allowed scalar is $s_{i_j}/3-\lambda_{\max}(X-T_{i_j})$. Strong duality then gives the identity. Consequently the shared-certificate question is a single rounding statement: there exists a weight $q$ with $3q_i$ nonnegative integral and $\sum q_i=1$ for which
$$
 L(q)\ge\frac v3\sum_i q_i s_i.
$$
The original physical $p$ passes at one. The sharp conjecture asks how much is lost upon replacing it by three empirical slots; all $q$ must use the same input points $T_i$. This reformulation removes all scalar dual offsets and all projective-basis variables. It leaves the matrix geometry of the physical tuple to constrain the minimizers $X$, which may differ among multisets.

For $(a,a,b)$ the unnormalized minimum is exactly $\nu(T_a-T_b)$. The choice $X=T_a$ attains it; every other $X$ satisfies $\nu(T_a-T_b)\le\nu(T_a-X)+\nu(X-T_b)\le2\nu(X-T_a)+\nu(X-T_b)$. Thus repeated slots require no continuous minimization. With nine labels, the 9 constant and 72 two-label multisets have analytic costs, leaving 84 genuinely distinct triples. The reduction by itself does not bound the maximum of their ratios at the Hesse threshold.
