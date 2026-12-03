# A trace-dependent small-minimum bound

Write $p_i P_i$ for contact terms, normalized so that $\sum_i p_iP_i=I/3$. The complementary costs $A_i$ are positive, annihilate $P_i$, and have traces $s_i$ with $\sum_i p_i s_i=1$. Failure of every binary assignment implies $m\le s_i\le Rm$, where $m=\min_i s_i$ and $R=3/(1-v)-2$. There are at most nine terms. For $S=\sum_i p_i^2 s_i$, Cauchy–Schwarz and the secant of the square root give
\[
 S\ge\frac{(\sum_i p_i\sqrt{s_i})^2}{9}
 \ge\frac{(1+m\sqrt R)^2}{9m(1+\sqrt R)^2}.
\]
The last expression decreases up to $m=1/\sqrt R$. A bound evaluated at a smaller terminal value $m_0<1/\sqrt R$ therefore holds throughout $(0,m_0]$.

Sample the ordered pair with probability $3p_i p_j(1-x_{ij})/2$, $x_{ij}=\mathrm{tr}(P_iP_j)$. Use its two polar columns and assign the normal to a least-trace report. The archived polar calculation bounds its surplus from below by
\[
 [2(1-v)-vm]/3 - B-C+3BS
\]
whenever $B,C\ge0$ and $(1-\sqrt{1-x})y/2\le Bx+Cy$ for $0\le y\le\min(1-x,v\sqrt{1-x})$. The latter interval follows from positivity and the binary trace-norm bound, with $y=(a_{ij}+a_{ji})/(s_i+s_j)$. Tightness fixes its average. In the variable $u=\sqrt{1-x}$ the two parts of this scalar inequality are cubic polynomials. The checker bounds both on their full intervals and encloses $\sqrt R$ between consecutive rational grid points. At $v=3/4$, $B=13738/100000$ and $C=18198/1000000$ give a strictly positive lower bound through $m=1873/10000$. [Polar-pair calculation](../../free-mass-cover/recovery/Polar-pairs.md)

## Combining minimum trace with directional anisotropy at 3/4

Let the eigenvalues of $A_i/s_i$ on the two-dimensional complement be $1-e_i,e_i$, with $0\le e_i\le 1/2$. Set $\bar a=\sum_i p_i s_i(1-2e_i)$. For $e\in[0,1/2]$ put $d_i=(e-e_i)_+$. The actual pair variable $y=(a_{ij}+a_{ji})/(s_i+s_j)$ obeys
\[
 y\le (1-x)\left[1-e+\frac{s_id_i+s_jd_j}{s_i+s_j}\right],\qquad y\le v\sqrt{1-x}.
\]
Cap $y$ first at $(1-e)(1-x)$ and use the scalar majorant on that capped value. Restoring the excess costs at most $(\ell(x)-C)_+(1-x)(s_id_i+s_jd_j)/(s_i+s_j)$, where $\ell(x)=(1-\sqrt{1-x})/2$. The maximum of $(\ell(x)-C)_+(1-x)$ is $2(1-2C)^3/27$, by differentiation of a cubic. After summing unordered pairs and applying the factor three in the surplus, the total charge is at most $[2(1-2C)^3/9]\sum_i p_i s_i d_i$. This uses the two trace constraints on the same tuple. With $e=1/2$ the charged mean equals $\bar a/2$ exactly.

For $B=77343/10^6$ and $C=15594/10^6$, the verifier checks the capped scalar majorant at $3/4$. It then checks eight closed rectangles for $(m,\bar a)$, including $m\le1/4$, $\bar a\le7/25$, and $m\le3/10$, $\bar a\le4/25$. For $m$ past the minimum of the trace-dependent collision bound use its global infimum $4\sqrt R/[9(1+\sqrt R)^2]$. These are sufficient tests for any rank or orientation of the costs, including different eigenvalue ratios on different labels. [Rational checks](verify_mixed.py)

The bound without any anisotropy hypothesis extends through $m=1953/10000$ by keeping track of one minimum-cost label. In each interval $l\le m\le h$, binary failure forces $0\le p\le1/3$, $(1-v)/[v(2-3p)]\le s\le (1+2v)/(1-v+3vp)$, $p(s-l)+l\le1$, and $l\le s\le10h$. The distinguished label additionally has $s\le h$. For each type the checker proves $p^2s\ge\lambda ps+\mu p+c_{\rm type}$. On an interval of probabilities it bounds the admissible traces and minimizes the quadratic exactly at each trace endpoint. It bisects when needed. Summing gives $S\ge\lambda+\mu+c_b+8c_o$ because the ordinary count is at most eight and $c_o\le0$. Substitution in the polar surplus proves five consecutive bands starting at $1873/10000$. [Collision checker](verify_collision.py) · [Exact coefficients](collision_closed.json)
