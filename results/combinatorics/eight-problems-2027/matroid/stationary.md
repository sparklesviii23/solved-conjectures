# A distance matrix at a smallest binary violation

Suppose there is a weighted binary violation of $C=8/7$ and choose one with the least number of elements. Maximize its odds ratio at fixed matroid and marks. The face argument in [rank6.md](rank6.md) gives attainment at positive weights, since every proper minor satisfies the bound. Denote the attained ratio by $R$, the number of ordinary elements by $n$ and the rank by $k$. We have $k,n+2-k\ge6$ by the sharp small-rank bounds. The arguments below use only the assumptions of minimality and maximality just stated.

Let $a_x,b_x,c_x,d_x$ be the inclusion probabilities for an ordinary column $x$, conditionally on mark states $11,10,01,00$ respectively. Define
$$
u_x=b_x-a_x,\quad v_x=c_x-a_x,\quad
s_x=(u_x+v_x)/2,\quad h_x=(u_x-v_x)/2,\quad
m_x=(a_x+d_x)/2.
$$
Logarithmic differentiation at the maximum gives $a_x+d_x=b_x+c_x$. Thus $s_x=(d_x-a_x)/2$ and $h_x=(b_x-c_x)/2$, with $\sum s_x=1$, $\sum h_x=0$ and $\sum m_x=k-1$.

## Both one-element minors

Put $\epsilon=1-C/R>0$. Contracting and deleting $x$ gives
$$
u_xv_x=b_xc_x-a_xd_x
\ge\epsilon\max\{b_xc_x,(1-b_x)(1-c_x)\}.
$$
The inequality holds when a minor has a zero cell as well, by symmetric exchange. Equivalently
$$
s_x^2\ge\epsilon\max(m_x,1-m_x)^2+(1-\epsilon)h_x^2. \tag{1}
$$
In fact $u_xv_x>0$. Otherwise $b_x,c_x$ are zero and one in some order. Then the contraction by the mark that is present in the cell with conditional probability zero forces $a_x=0$, since the odds bound in that contraction gives $a_x(1-b_x)\le C b_x(1-a_x)$ or the version with $c_x$. Likewise deletion of a mark gives $b_x(1-d_x)\le C d_x(1-b_x)$ or its counterpart, forcing $d_x=1$. The case $a_x=b_x=0$, $c_x=d_x=1$ makes $x$ the complement of the first mark on every basis. The other case is symmetric. Such a pair is a two-element direct summand, forcing mark ratio one. Indeed choose a basis containing the mark. The fundamental circuit of $x$ has to be just this pair, since otherwise one could exchange out a different member to include both. The two parallel columns can therefore be interchanged in every basis, proving independence of the marks. This contradiction proves strictness.

If $s_x<0$, the same conditional odds inequalities with the smaller and larger of $b_x,c_x$ give
$$
a_x\le\frac{8m_x}{7+m_x},\qquad d_x\ge\frac{7m_x}{8-m_x}.
$$
Consequently with $M_x=\max(m_x,1-m_x)$,
$$
\sqrt\epsilon M_x\le |s_x|\le\frac{M_x(1-M_x)}{7+M_x}.
$$
This forces $\epsilon\le1/225$. If all $s_x>0$, summing (1) instead gives
$$
1\ge\sqrt\epsilon\sum M_x\ge\sqrt\epsilon\max(k-1,n-k+1).
$$
Hence a smallest violation with $R>225/196$ would have both rank and corank at most 15 and $n\le28$. Equivalently, if either rank or corank of the smallest violation is at least 16, its maximum ratio is at most $225/196$. This statement is specific to a **smallest violation**. Larger examples with violating proper minors do not have the same induction hypothesis.

## Second-order geometry

Let $T_{xy}$ be the sum of inclusion probabilities of $\{x,y\}$ conditional on $11$ and $00$, minus the corresponding sum conditional on $10$ and $01$. Use single-element inclusion for the diagonal, so $T_{xx}=0$. Differentiating a second time in the logarithms of the ordinary weights gives the Hessian
$$
T-aa^\top-dd^\top+bb^\top+cc^\top
=T-2ss^\top+2hh^\top\preceq0.
$$
Also $T\mathbf1=2s$ by the four fixed set sizes. Hence $G=ss^\top-T/2\succeq hh^\top$, with $G\mathbf1=0$ and $G_{xx}=s_x^2$. Factor $G-hh^\top$ as a Gram matrix and adjoin $h_x$ as the first coordinate in each row. Dividing row $x$ by the signed number $s_x$ gives unit vectors $z_x$ with
$$
\sum_x s_x z_x=0,\qquad (z_x)_1=h_x/s_x,\qquad
T_{xy}=s_xs_y\|z_x-z_y\|^2. \tag{2}
$$
In particular $T_{xy}$ has the weak sign of $s_xs_y$. If $T_{xy}=0$, the two vectors coincide and the rows $T_{x\bullet}/s_x,T_{y\bullet}/s_y$ agree. A two-by-two principal minor of the negative Hessian also gives
$$
\big(\sqrt{|u_xv_y|}-\sqrt{|v_xu_y|}\big)^2\le |T_{xy}|
\le\big(\sqrt{|u_xv_y|}+\sqrt{|v_xu_y|}\big)^2.
$$

These necessary conditions are independent of scalar equality in [fibers.md](fibers.md). They leave positive slack and both possible signs of $s_x$ in a sufficiently narrow violation.
