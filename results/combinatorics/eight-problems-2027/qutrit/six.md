# Stronger deletion bounds for six qutrit contacts

This partial result for problem 3 uses the [direct four-ray proof](direct_rays.md) here and [five-outcome 0.796 proof](https://github.com/sparklesviii23/solved-conjectures/blob/ea53375655aadf8d3ab74740504389733705e152/research/hesse-n22/workspace/try/qutrit-five-outcome-796/Result.md) as inputs. The external five-outcome certificate was not rerun here. We modify the existing [variance bound](https://github.com/sparklesviii23/solved-conjectures/blob/ab040699c7c07be8f4488724b4f98d29a6530dac/research/hesse-n22/workspace/try/qutrit-six-filter-cuts/Result.md) and [pair transfer](https://github.com/sparklesviii23/solved-conjectures/blob/d442d7d76231c1fc85c4ea0403c3bccccafa8acc/research/hesse-n22/workspace/try/qutrit-pair-transfer/Result.md). Their respective cutoffs were 0.13174 and 0.401.

## Claim

Fix $V=0.79313$, $\alpha=(1-V)/3$. Let $\sum_{j=1}^6 a_j P_j=I_3$ be a resolution by unit ray projectors with nonnegative weights. Suppose $A_j\succeq 0$, $A_j P_j=0$, $s_j=\operatorname{tr}A_j$, and every labelled orthonormal basis of column projectors $R_b$ has
$$
\sum_b \big(\operatorname{tr}(A_{j_b}R_b)-\alpha s_{j_b}\big)>0.
$$
Labels can repeat. Then
$$
a_i>0.133248,\qquad a_i+a_j>0.468\quad (i\ne j).
$$
The same conclusion holds for strict loss at $v_H=(1+4\cos(\pi/9))/6$, since it is smaller than $V$ by the triple-angle identity and monotonicity of $t(t-6)^2$ for $t>6$, with $t=3+6V$.

For context, a failure of simulation at a fixed visibility gives a strict separating functional between some noisy POVM and the compact convex hull of labelled bases. Minimize the functional over all noisy POVMs. The usual semidefinite dual for minimizing over the unnoised effects gives a common Hermitian shift of the depolarized cost matrices making them positive semidefinite and annihilating the optimizing effects (strict primal feasibility holds at equal effects). Inverting depolarization and multiplying by visibility gives exactly the shifted loss above. When the optimizing effects are six rays the bounds apply. The earlier [pure-anchor result](https://github.com/sparklesviii23/solved-conjectures/blob/49ea46511724b4eced9a6d866e8840045db65838/research/hesse-n22/workspace/try/qutrit-pure-anchor-polynomials/Result.md) addresses higher-rank active effects. The new exclusions leave a substantial range of six-ray frames unresolved.

## Clipping the prices

Normalize the smallest $s_j$ to one, possible because a constant label tests $V s_j>0$. Let $m_j$ be the smaller eigenvalue on the complementary plane of $P_j$. Assign both the contact ray and its $m_j$ eigenvector to $j$, the last column to a cheapest label. Strict loss gives
$$
m_j+1>2\alpha s_j+\alpha.
$$
Set $R=(1-\alpha)/(2\alpha)$, $c_j=\min(s_j,R)$ and $e_j=s_j-c_j$. Then
$$
A_j\preceq [c_j+(1-2\alpha)e_j](I-P_j).
$$
This makes it possible to cap prices at about 6.75 in the bounds below.

For $S=\sum_j w_jP_j\succ0$ using at most $k$ nonzero nonnegative weights, $k=4$ or $5$, put $Q_j=S^{-1/2}w_jP_j S^{-1/2}$. These form a POVM with at most $k$ rank-one effects, so the four-ray result is applicable for $k=4$. The cited simulation theorem at $W_4=.8460376$ or $W_5=.796$ gives, by averaging strict loss over its simulation,
$$
L=\sum_j\operatorname{tr}(A_j Q_j)>\gamma_k\sum_j s_j \operatorname{tr}Q_j,\qquad \gamma_k=(W_k-V)/(3 W_k).
$$
For any scalar $d$, putting $D=I-d\sqrt S$ permits replacing $Q_j$ by $D Q_j D$ on the left since $A_j\sqrt S Q_j=0$. Let $\lambda_-\le\lambda_0\le\lambda_+$ be the eigenvalues of $S$. Use $d=2/(\sqrt{\lambda_-}+\sqrt{\lambda_+})$. The eigenvalues of $D^2$ are $p,m,p$, with $p=(1-d\sqrt{\lambda_-})^2$ and $m=(1-d\sqrt{\lambda_0})^2\le p$. Necessarily $p>\gamma_k$ by $A_j\preceq s_j I$. Moreover, if $(1-2\alpha)p\le\gamma_k$, the $e_j$ terms can be dropped, giving
$$
\gamma_k<\frac{\operatorname{tr}(B D^2)}{\operatorname{tr}B}
\le (1-\alpha)p+\alpha m,\qquad B=\sum_j c_j Q_j .
$$
Indeed $I\preceq B\preceq RI$, so the middle eigenvector carries at least $1/(1+2R)=\alpha$ of the trace. To check a scalar bound on $p$, use $((\lambda_+-\lambda_-)/(\lambda_++\lambda_-))^2=4p/(1+p)^2$, increasing on $[0,1)$.

## A supporting line for the filtered errors

Write $Q_j=l_j[v_j]$ with unit columns, so the original directions are $\sqrt S v_j$ before normalization. Let $E(v)$ denote the squared distance of a unit $v$ to the line of $\sqrt S v$. Since $A_j$ kills that line,
$$
L\le \sum_j l_j [c_j+(1-2\alpha)e_j] E(v_j).
$$
Suppose $(1-2\alpha)p\le\gamma_k$, so the excess-price terms $e_j$ can again be discarded because $E(v)\le p$. For any fixed unit axis, put $x(v)$ equal to the squared projection onto that axis. Then $\sum l_j x(v_j)=1$ and $\sum l_j=3$. Hence a contradiction follows from a single supporting line
$$
c(E(v)-\gamma_k)\le A(x(v)-1/3)\qquad (1\le c\le R)
$$
valid on all unit columns. Only the two endpoints of the price interval have to be checked.

For an eigenvalue $1-r$ on the axis and one elsewhere, the error is
$$
f_r(x)=\frac{(1-\sqrt{1-r})^2 x(1-x)}{1-rx}.
$$
It is increasing in $r$. To verify the supporting line with $E\le f_r(x)+g$, write $C=(1-\sqrt{1-r})^2$ and clear $1-rx$. The required quadratic is
$$
(-c C+rA)x^2+[c(C+r(\gamma_k-g))-A(1+r/3)]x-c(\gamma_k-g)+A/3\le0 .
$$
Replacing $C$ by an upper bound is safe since its coefficient is $cx(1-x)$. The checker uses negative leading coefficient and negative discriminant on the whole line, or strict increase and negativity at the right endpoint on a short interval.

## Deleting one contact

For a deleted weight $a\le.133248$ with projector $X$ take $S=I-aX$. Use the five-outcome theorem. The supporting line passes for $r=.133248$, $A=.00313942$, $g=0$ and $0\le x\le1$, and $(1-2\alpha)p\le\gamma_5$ holds at the upper endpoint. Thus every weight exceeds $.133248$.

## Deleting two contacts and transferring one weight

Suppose the weights are $a\le b$ with $a+b\le s=.468$, projectors $X,Y$, $u=1-\operatorname{tr}(XY)$. Write $r\ge\mu$ for the two eigenvalues on a plane containing both rays of $aX+bY$. Thus $r+\mu=a+b$, $r\mu=ab u$.

First use $S=I-aX-bY$. The simple condition $p>\gamma_4$ forces $r>.44098$. We claim that $r>r_0=.45605$. Otherwise let $h=1-\sqrt{1-r}$, $k=1-\sqrt{1-\mu}$ and let $x,y,z$ be the squared projections of $v$ onto the eigenvectors with eigenvalues $1-r,1-\mu,1$. Use $x$ for the supporting line. The error is the variance of the three square roots with probabilities $x,y,z$, divided by their second moment. Subtracting $f_r$ gives
$$
E(v)-f_r(x)=
\frac{y[k^2 z-(2hk-k^2)x+\mu f_r(x)]}{1-rx-\mu y}
\le\frac{ky[k(1-y)-2(h-h^2)x]}{1-rx-\mu y}
$$
using $f_r(x)\le h^2x$ and $\mu\le2k$. Here $k\le k_0=1-\sqrt{1-s+.44098}$. The checker verifies $k_0<2(h-h^2)\cdot.04$. Thus $E\le f_{r_0}$ for $x\ge.04$ and $E\le f_{r_0}+g$ for $0\le x\le.04$ with $g=k_0^2/(4(1-r_0))$. Both supporting lines pass with $A=.06147$ and $(1-2\alpha)p\le\gamma_4$ holds at $r_0$. This proves the claim. Consequently
$$
\mu<M_0=s-r_0,\qquad ab u=r\mu\le M_0r_0.
$$

Next use $S=I-aX+k aY$ with $k=.855$, retaining five labels. The extreme eigenvalues have sum $2-(1-k)a$ and squared difference $(1-k)^2 a^2+4ka^2u$, and the middle eigenvalue is one. Hence
$$
\left(\frac{\lambda_+-\lambda_-}{\lambda_++\lambda_-}\right)^2
\le\frac{(1-k)^2s^2/4+4kM_0r_0}{(2-(1-k)s/2)^2}.
$$
This yields $p<P=.0012835$. Also $1\le d^2=(1+p)/(1-(1-k)a/2)$ gives $m=(1-d)^2<M=.000086$. Now $(1-2\alpha)P<\gamma_5$ and $(1-\alpha)P+\alpha M<\gamma_5$, contradicting the clipped bound.

Run `python3 -IS check_six.py` from this folder to check the scalar comparisons with exact fractions and integer square roots.
