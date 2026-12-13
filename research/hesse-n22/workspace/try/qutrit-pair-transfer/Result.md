# Transferring weight before deleting a contact

**Exact restricted theorem.** Let $\sum_{i=1}^6 a_iP_i=I_3$ for rank-one projectors and nonnegative weights. Suppose $A_i\succeq0$, $A_iP_i=0$ and $s_i=\operatorname{tr}A_i$. If any two weights sum to at most $401/1000$, some labelled orthonormal basis of projectors $R_b$ satisfies
\[
  \sum_b\operatorname{tr}(A_{i(b)} R_b)\le
  \alpha\sum_b s_{i(b)},\qquad V=79313/100000,\quad \alpha=(1-V)/3 .
\]
This improves the [previous 0.38715 cutoff](../qutrit-six-filter-cuts/Result.md). Labels may repeat. As $V>v_H$, this also applies at the Hesse target. It leaves the general six-contact case open.

## A spectral test for any number of contacts

Assume strict failure on every labelled basis. A constant assignment forces every price positive. Take any $S=\sum_j w_jP_j\succ0$ using nonnegative weights supported on labels for which the unrestricted simulation theorem holds at $W>V$ by outcome count. Write
\[
 Q_j=S^{-1/2}w_jP_j S^{-1/2},\quad
 B=\sum_j s_j Q_j,\quad T=\operatorname{tr}B,\quad
 L=\sum_j\operatorname{tr}(A_j Q_j).
\]
The $Q_j$ form a POVM. Its simulation at $W$ and strict failure imply
$L/T>\gamma(W)=(W-V)/(3W)$ by averaging the shifted score.

Let $\lambda_-\le\lambda_0\le\lambda_+$ be the eigenvalues of $S$. Define
\[
 c=2/(\sqrt{\lambda_+}+\sqrt{\lambda_-}),\qquad
 p=(1-c\sqrt{\lambda_-})^2,\qquad m=(1-c\sqrt{\lambda_0})^2 .
\]
Here $0\le m\le p<1$. Since $A_j\sqrt S Q_j=0$, inserting $I-c\sqrt S$ on both sides of $Q_j$ does not change its pairing with $A_j$. Using $A_j\preceq s_j I$ gives
\[
 L\le\operatorname{tr}(B(I-c\sqrt S)^2)\le pT-(p-m)s_{\min}
\]
because $B\succeq s_{\min}I$ for the least original price.

For each nonzero $Q_j$, assign its normalized ray to $j$ and both remaining columns to a cheapest label $k$. Multiply strict loss by $\operatorname{tr} Q_j$ and sum. Completeness gives
$0<L-\alpha T+(3(1-2\alpha)-1)s_{\min}=L-\alpha T+2V s_{\min}$.
Consequently whenever $p\le P<\alpha$ and $m\le M\le P$, putting $k_*=(\alpha-P)/(2V)$ gives the necessary test
\[
 \gamma(W)< L/T\le P-(P-M)k_* .
\]
Indeed the two endpoint eigenspaces have loss bound $P$, and one middle eigenvector carries at least $k_*T$ in $B$. The same reasoning always gives $L/T\le p$. For numerical comparisons use
\[
 d=(\lambda_+-\lambda_-)/(\lambda_++\lambda_-),\qquad
 d^2=4p/(1+p)^2 ,
\]
which increases in $p$ on $[0,1)$.

## Two choices of weights

Let the pair be $aX,bY$ with $a\le b$, $a+b\le s=.401$, and $u=1-\operatorname{tr}(XY)$. Put $r=.386861$.

1. Delete both labels, so $S=I-aX-bY$. If the larger eigenvalue of $aX+bY$ were at most $r$, we would have $d\le r/(2-r)$ and $p<\gamma(.83)$, contradicting the [four-outcome theorem](../qutrit-four-outcomes-830/Result.md). Its two eigenvalues on a plane containing both rays have sum $a+b$ and product $abu$. The larger exceeds $r>s/2$. Thus $abu<r(s-r)$ by monotonicity of $z(s-z)$ above $s/2$.

2. Delete only $aX$ and increase the weight of $Y$ by $4a/5$. Then $S=I-aX+(4a/5)Y$ has middle eigenvalue one. On the same plane $S-I$ has trace $-a/5$ and determinant $-4a^2u/5$, so
\[
 d^2=\frac{a^2/25+16a^2u/5}{(2-a/5)^2}
 \le\frac{s^2/100+16r(s-r)/5}{(2-s/10)^2}.
\]
This gives $p\le P=.001247$. Also $1\le c$ and $c^2=(1+p)/(1-a/10)\le(1+P)/(1-s/20)$, hence $m\le M=.000118$. Both choices of $S$ are positive definite since $s<1$. The argument includes coincident rays and zero weights.

The necessary test for the [five-outcome theorem](../qutrit-five-outcome-796/Result.md) now gives the contradiction
\[
 \frac{287}{238800}=\gamma(.796)
 < P-(P-M)k_*=\frac{5704866019}{4758780000000}
 < \frac{287}{238800}.
\]
No claim of optimality is made for the transfer fraction. The proof uses binary assignments and the two earlier unrestricted theorems. It does not need the single-triple determinant test.

## Verification

Run `python3 -IS verify.py` in this directory. The [rational checker](verify.py) verifies the scalar comparisons in the analytic argument. See [proof.log](proof.log). The two input theorems have separate certificates linked above. The comparison with the Hesse target uses the increasing polynomial $t(t-6)^2$ for $t>6$, with $t=3+6V$ and value 24 at the target.
