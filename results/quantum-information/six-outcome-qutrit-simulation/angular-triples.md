# A sharp determinant test with three different angular budgets

Let $u_1,u_2,u_3$ be unit qutrit columns and
$$
0<d_1\le d_2\le d_3\le 1/3,\qquad
\theta_i=\arcsin\sqrt{d_i},\qquad D=|\det(u_1,u_2,u_3)|^2.
$$
We seek an orthonormal basis $e_i$ with $|e_i^*u_i|^2\ge1-d_i$ for each $i$. Use the pair conditions
$$
|u_i^*u_j|^2\le\sin^2(\theta_i+\theta_j)\quad(i\ne j).        \tag{1}
$$

**Theorem.** Conditions (1) are necessary. Given (1), the sharp sufficient lower bound on $D$ alone is
$$
D\ge (1-d_3)\cos^2(\theta_1+\theta_2).                       \tag{2}
$$
With no pair conditions supplied, the sharp sufficient lower bound on $D$ alone is $\cos^2(\theta_1+\theta_2)$.

In the [six-contact test](six.md) use the budgets $d_i=\alpha\operatorname{tr}(A_i)/\lambda_{\max}(A_i)$, after sorting. Zero costs win by constant assignment. These budgets lie in $[\alpha,2\alpha]$. Since $A_i u_i=0$, a basis as above gives $e_i^* A_i e_i\le\alpha\operatorname{tr}(A_i)$ separately. The same test applies to any triple among arbitrarily many contacts. In particular at $V=.79313$ the uniform budget $d=\alpha$ yields thresholds
$$
\begin{aligned}
\sin^2(2\theta)&=4d(1-d)=.25680657\ldots,\\
(1-d)\cos^2(2\theta)&=(1-d)(1-2d)^2=.69194527\ldots,\\
\cos^2(2\theta)&=(1-2d)^2=.74319342\ldots .
\end{aligned}
$$
Thus in a strictly separating frame every triple with determinant at least the middle threshold has exactly one squared overlap above the first threshold. The two other overlaps are strictly below $d$, because $D\le (1-|u_i^*u_j|^2)(1-|u_i^*u_k|^2)$ by projection off $u_i$. This is an exclusion, not a proof of the six-outcome conjecture.

## Pairs

If a basis satisfies the three budgets, then $|e_j^*u_i|\le\sin\theta_i$ for $i\ne j$, while $|e_j^*u_j|\ge\cos\theta_j$. By projecting both columns on the line $e_j$ and its orthogonal complement, Cauchy–Schwarz gives
$$
|u_i^*u_j|\le ab+\sqrt{(1-a^2)(1-b^2)},\qquad
a=|e_j^*u_i|,\quad b=|e_j^*u_j|.
$$
The right side increases strictly in $a$ and decreases strictly in $b$ for $0\le a<b\le1$. This proves (1). Conversely for a pair satisfying (1), rephase to make the inner product nonnegative and rotate the two vectors apart in their real plane until orthogonal. The required rotations have sum $\arcsin |u_i^*u_j|\le\theta_i+\theta_j$, so each can be kept within its own budget. For strict (1) both can be made strict.

## The first contact of the weighted polar problem

Write $t_i=\sqrt{1-d_i}$. Let $G$ be the Gram matrix of the three columns, $G_s=(1-s)I+sG$ for $0\le s\le1$ and let $X_s=\sqrt{G_s}$, with columns $v_i$. We may take $G$ positive definite by (2). For $s<1$ all pair conditions are strict. Also
$$
\det G_s>D\quad (s<1)
$$
unless $G=I$, an immediate case. This follows by concavity of log determinant and Hadamard's inequality.

For $p_i\ge0$ summing to one, put
$$
f_s(p)=\|X_s\operatorname{diag}(p)\|_*-\sum_i p_i t_i,
$$
where the trace norm equals the maximum over unitary columns $e_i$ of $\sum_i p_i\Re(e_i^*v_i)$ before subtracting the last term. Thus $f_0>0$, and $f_s$ is strictly positive on the boundary of the simplex for $s<1$ by the pair argument. At an interior $p$, the unique maximizing unitary $U$ is the polar factor. The derivatives of $f_s$ are $\Re(U^* X_s)_{ii}-t_i$, by differentiating the maximum with a unique maximizer.

If any $f_s$ is negative somewhere, continuity gives $s_0<1$ with minimum zero, attained at an interior $p$. At this minimizer the derivatives agree and their weighted sum is zero, so they vanish. Consequently
$$
B=U^*X_{s_0},\quad B_{ii}=t_i,\quad B\operatorname{diag}(p)\succ0 .
$$
Here the positive definite polar product makes the diagonal real. We will contradict the strict inequality $\det G_{s_0}>D$.

For completeness, if $f_1\ge0$ everywhere, a desired basis exists even when its minimum is attained on the boundary. Minimize $f_1(p)-\epsilon\sum_i\log p_i$ in the simplex interior for $\epsilon>0$. The polar factor at the minimizer satisfies
$$
\Re(U^*X_1)_{ii}-t_i=f_1(p)-3\epsilon+\epsilon/p_i\ge-3\epsilon.
$$
Take a convergent subsequence of unitaries as $\epsilon\downarrow0$, and transfer back to the original columns by a unitary since their Gram matrices agree.

## A reversible three-state matrix

At the hypothetical interior minimizer define
$$
q_{ii}=0,\qquad q_{ij}=|B_{ji}|^2/d_i\quad(i\ne j),\qquad
z_{ij}=\sqrt{q_{ij}q_{ji}} .
$$
Then $q$ is row stochastic since $B$ has unit columns. Hermiticity of $B\operatorname{diag}(p)$ gives detailed balance with positive weights $p_i^2d_i$. Thus the symmetric matrix $Z=(z_{ij})$ is diagonally similar to $q$. Write $x,y,z$ for its three upper off-diagonal entries and $r=xyz$.

Its eigenvalue one gives $x^2+y^2+z^2+2r=1$ by expansion of $\det(I-Z)$. For every pair, Cauchy–Schwarz gives
$$
1-z_{ij}\ge \sqrt{(1-q_{ij})(1-q_{ji})}.
$$
Multiplying the three inequalities gives $(1-x)(1-y)(1-z)\ge r$, since each row of $q$ has just two off-diagonal entries summing to one. Hence
$$
(x+y+z-1)^2\ge2r.
$$
Indeed the difference is $2((1-x)(1-y)(1-z)-r)$. Also $x+y+z\ge1$, since it bounds the largest row sum of $Z$. We conclude that
$$
x+y+z\ge1+\sqrt{2r}.                                         \tag{3}
$$

Put $w_i=\sqrt{d_i}/t_i$, so $0<w_1\le w_2\le w_3\le1/\sqrt2$. Expand the positive determinant of $B$. Each transposition uses $B_{ij}B_{ji}=\sqrt{d_i d_j}z_{ij}$ by Hermiticity of the polar product. The cycle products each have modulus $\sqrt{d_1d_2d_3 r}$ by detailed balance. Thus
$$
\begin{aligned}
\frac{\det B}{t_1t_2t_3}
&\le1-\sum_{i<j} w_i w_j z_{ij}+2w_1w_2w_3\sqrt r\\
&\le1-w_1w_2(x+y+z-\sqrt{2r})
\le1-w_1w_2 .
\end{aligned}
$$
The last step is (3). Therefore $\det G_{s_0}=(\det B)^2\le (1-d_3)\cos^2(\theta_1+\theta_2)$, the required contradiction.

## Sharpness

In the standard basis $f_1,f_2,f_3$, take
$$
u_1=t_1 f_1+\sqrt{d_1} f_2,\qquad
u_2=\sqrt{d_2} f_1+t_2 f_2,\qquad
u_3=\sqrt{d_3+\delta} f_1+\sqrt{1-d_3-\delta} f_3
$$
for arbitrarily small $\delta>0$. The first pair saturates (1), and the other two satisfy it strictly for small $\delta$. Any feasible orthonormal pair must span the first two coordinates. Indeed equality in the pair proof gives $|e_2^*u_1|=\sin\theta_1$, $|e_2^*u_2|=\cos\theta_2$, and the two projections to $e_2^\perp$ are parallel. Thus $e_2$ is in the plane of $u_1,u_2$ and $e_1$ lies along the projection of $u_1$ perpendicular to $e_2$. The remaining column then violates its budget. The determinant tends to (2) from below.

Finally $D\le1-|u_i^*u_j|^2$ for every pair, so $D\ge\cos^2(\theta_1+\theta_2)$ forces (1) and (2) together. Sharpness with no pair data follows by taking a pair just violating its condition and a perpendicular third column.
