# Allowing the conditional multiplier to decrease with trace

Use the earlier conditional-pair proof with a nonnegative bilinear multiplier $\lambda_i(p_i,s_i)$. At fixed $p$ in a cell with trace endpoints $s_l,s_h$ put $u=(s-s_l)/(s_h-s_l)$. The exact interpolation error in $s\lambda(p,s)$ is
\[
 s\lambda(p,s)-I(s\lambda)=u(1-u)(s_h-s_l)[\lambda(p,s_l)-\lambda(p,s_h)] .
\]
At the two probability knots replace the bracket by its positive part, then linearly interpolate those two values at $p$. Denote the resulting upper bound on the whole interpolation error by $D_i$. In the pair inequality only terms where the multiplier and trace belong to the same label incur this error. For $y_{ij}=\operatorname{tr}(A_iP_j)/s_i$, its total unaccounted cost is at most
\[
 \frac32\sum_i p_i D_i\sum_{j\ne i}p_j\ell(x_{ij})y_{ij}
 \le \frac14\sum_i p_iD_i.
\]
Indeed $\ell\le1/2$ and tightness gives $\sum_j p_j y_{ij}=1/3$. Subtract $p_iD_i/4$ in each row. The resulting row polynomial still has bidegree at most $(3,2)$, so the same exact Bernstein transformation proves it on the whole rectangle. No monotonicity assumption on the fitted multipliers is needed. [Exact checker](slope.py)
