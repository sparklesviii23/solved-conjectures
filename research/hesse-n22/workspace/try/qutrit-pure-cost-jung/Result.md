# Five sixths for rank-one qutrit costs

**Exact theorem.** Let $Z_i=z_i z_i^*$ be any finite list of unit rays in complex dimension three. Suppose there are probabilities $\pi_i$ with
$$
 \left\|\sum_i\pi_iZ_i\right\|_{\rm op}\le 2/3.
$$
For **arbitrary** nonnegative prices $s_i$ there is an orthonormal basis with projectors $R_b$ and labels $i(b)$ such that
$$
 \boxed{\quad \sum_{b=1}^3 s_{i(b)}\operatorname{tr}(Z_{i(b)}R_b)
       \ \le\ \frac{1}{18}\sum_{b=1}^3s_{i(b)} .\quad} \tag{1}
$$
Labels may repeat. The constant $1/18$ corresponds to visibility $5/6$. There is no bound on the number of labels.

In particular this proves the N22 contact inequality at $5/6$ when **every cost** has rank one. Indeed if $\sum a_i P_i=I$ is a resolution by rank-one projectors, $A_i=s_i Z_i$ and $Z_iP_i=0$, then
$\sum (a_i/3)Z_i\preceq\sum(a_i/3)(I-P_i)=2I/3$.
A zero cost wins by constant assignment. The rank assumption here is on the **costs** of the separating problem. The [general contact criterion](../qutrit-three-quarters/Result.md) also has rank-two costs. Its unrestricted sharp visibility remains open.

The same proof gives (1) with $1/18$ replaced by $\alpha=(1-v)/3$ under each corresponding norm bound $L$.

| Visibility $v$ | Maximum norm $L$ | Enough total weight of good contacts | Maximum smaller cost eigenvalue divided by trace, for the good contacts |
| --- | --- | --- | --- |
| $5/6$ | $2/3$ | $3$ | $12061/800000$ |
| $41/50$ | $17/25$ | $50/17$ | $2687/264000$ |
| $81/100$ | $7/10$ | $20/7$ | $1687/262000$ |
| $4/5$ | $71/100$ | $200/71$ | $687/260000$ |
| $79313/100000$ | $143/200$ | $400/143$ | $0$ |

The last two columns concern the extension to mixed costs at $V=79313/100000>v_H$ in Section 6. The first two columns are the more general hypotheses for rank-one costs.

## Verification

The proof is analytic except for rational constant comparisons. The standard-library [checker](five_sixths.py) evaluates four scalar recurrences per row and checks all the final inequalities, using integer squares to bound square roots. The [log](proof.log) includes the rounded endpoints. The separate [shorter argument](Projection.md) gives a weaker $4/5$ version without the recurrence or the final basis dilation.

~~~sh
python3 -IS five_sixths.py
python3 -IS verify.py
python3 -IS audit.py
~~~

## 1. Binary test and centering

Fix one row of the table. Suppose every labelled basis strictly violates the desired inequality. For two labels of prices $s,t$, repeating the larger price, the minimum unshifted sum on that pair is
$$
 \frac{s+t-\sqrt{(s+t)^2-4st\,|\langle z_i,z_j\rangle|^2}}2 .
$$
Indeed optimize the single column against the difference of the two rank-one costs and use its smallest eigenvalue. With overlap amplitude at most $\sqrt{1-v^2}$ this is at most $(1-v)(s+t)/2\le\alpha(s+t+\max(s,t))$. Thus all distinct labels have overlap amplitude above $r_0=\sqrt{1-v^2}$.

Pass to a smallest subset admitting a convex mean of norm at most $L$. Among means on that subset choose a norm minimizer $\rho=\sum p_i Z_i$. Its eigenvalues are nonnegative of sum one. Every $p_i$ is positive by minimality. Write $\lambda=\|\rho\|_{\rm op}$. Then $1/2<\lambda\le L$. In fact if $\lambda\le1/2$ and the subset has at least four members, delete one with $p_i\le1/4$ and renormalize. The resulting norm is at most $2/3$. With at most three members, the pair overlap lower bound gives
$\operatorname{tr}(\rho^2)\ge(1+2r_0^2)/3>1/2$, impossible when $\lambda\le1/2$.

Let $h$ be a top unit eigenvector. The eigenvalue is simple. Varying the probabilities in both directions between any two labels, the first derivative is their difference of expectations in $h$, so all $|\langle h,z_i\rangle|^2=\lambda$. This derivative follows by differentiating the eigenvector equation for a simple eigenvalue. Rephase and write
$$
 z_i=\sqrt\lambda h+\sqrt{1-\lambda}\,w_i,\qquad
 w_i\in h^\perp,\quad \|w_i\|=1,\quad \sum p_i w_i=0 .
$$
The last identity is the off-diagonal part of the eigenvector equation. On this two-dimensional complex plane put $\Omega=\sum p_i w_iw_i^*$ and $R=\operatorname{tr}\Omega^2\ge1/2$.

## 2. A small pair from the second moment

Let $r$ be the smallest pair amplitude on the subset. There are at least two labels because $L<1$. For independent indices distributed as $p$, set $s=\Re\langle w_i,w_j\rangle$, $t=|\langle w_i,w_j\rangle|^2$. Then $\mathbb E s=0$, $\mathbb E t=R$, and
$$
 \mathbb E s^2\ge R/2,\qquad \mathbb E(st)\ge0.
$$
For the first inequality use $2s^2=t+\Re\langle w_i,w_j\rangle^2$ and the squared norm of $\sum_i p_i w_i\otimes w_i$. For the second use the squared norm of $\sum_i p_i w_i\otimes w_i\otimes\bar w_i$.

For $x\ge1/2$ the function $x^2+2x(1-x)s+(1-x)^2 t$ is nondecreasing. Its derivative is $2[(2x-1)(1-s)+(1-x)(1-t)]$ on $[1/2,1]$. Bound $|\langle z_i,z_j\rangle|^2$ from above by this expression at $L$, multiply by $1-s\ge0$, and average. This gives
$$
 r^2\le L^2-2L(1-L)\mathbb E s^2+(1-L)^2(R-\mathbb E st)
 \le L^2-(1-L)(2L-1)R. \tag{2}
$$

## 3. If two tilted columns fail, every ray is close to their plane

For a pair attaining $r$, choose phases and orthonormal $a,b,n$ such that
$$
 z_1=\sqrt{(1+r)/2}\,a+\sqrt{(1-r)/2}\,b,\qquad
 z_2=\sqrt{(1+r)/2}\,a-\sqrt{(1-r)/2}\,b .
$$
Equation (2) ensures $r<1$. For any $0\le d\le1$ and phase $\eta$ set
$$
 u=\sqrt{1-d}\,a-\eta\sqrt d\,n,\quad
 b_1=(u-b)/\sqrt2,\quad b_2=(u+b)/\sqrt2,\quad
 b_3=\sqrt d\,a+\eta\sqrt{1-d}\,n .
$$
This is a basis. For labels 1,2 its first two amplitudes are the absolute value of
$(\sqrt{(1+r)(1-d)}-\sqrt{1-r})/2$.
Both are at most $\sqrt\alpha$ on
$$
 d_0=1-\frac{(\sqrt{1-r}+2\sqrt\alpha)^2}{1+r}
 \ \le d\le 9/10 .
$$
Indeed the signed expression decreases with $d$ and increases with $r$. The checker verifies $d_0>\alpha$ at the lower endpoint $r_0$, the negative inequality at $9/10,r_0$, and $d_0<9/10$ from (2).

For any third label $k$, including 1 or 2, put $A_k=|a^*z_k|$, $N_k=|n^*z_k|$. By averaging the squared overlaps with the two selected labels,
$$
 r^2\le (1-r)(1-N_k^2)/2+r A_k^2,\qquad
 A_k^2\ge (2r^2+r-1)/(2r)>1/10.
$$
The last lower bound increases with $r$ and is checked at $r_0$. Choose $\eta$ for destructive interference. The third amplitude becomes $|\sqrt d\,A_k-\sqrt{1-d}\,N_k|$. The signed difference increases with $d$ and is positive at $9/10$. If it is at most $\sqrt\alpha$ at $d_0$, continuity gives an allowed $d$ with all three costs below or at their individual thresholds. Consequently strict loss implies
$$
 \sqrt{d_0}\,A_k>\sqrt\alpha+\sqrt{1-d_0}\,N_k \qquad\text{for every } k. \tag{3}
$$

## 4. Bounds and four scalar updates

Given any upper bound $d$ on $d_0$ with $d<1$, (3) continues to hold with $d$. Since $A_k^2\le1-N_k^2$, solving the inequality gives
$$
 N_k<z=\sqrt{d(1-\alpha)}-\sqrt{\alpha(1-d)} .
$$
Squaring (3), averaging and using $\sum p_k A_k^2\le L$ and $N_k\ge N_k^2/z$ now shows
$$
 n^*\rho n=\sum p_k N_k^2<
 q=\frac{Ld-\alpha}{1-d+2\sqrt{\alpha(1-d)}/z}. \tag{4}
$$
In particular $\lambda_{\min}(\rho)<q$. In the splitting at $h$ the matrix $\rho$ is $\lambda\oplus(1-\lambda)\Omega$, so the smaller eigenvalue of $\Omega$ is at most $t_*=\min(1/2,q/(1-L))$. Thus
$$
 R\ge(1-t_*)^2+t_*^2 . \tag{5}
$$
Start with $R\ge1/2$. Apply (2), the increasing formula for $d_0$, (4) and (5) four times, retaining the best lower bound on $R$. In code the variables **r, d, z, n, q** are upper bounds for the pair amplitude, $d_0$, $z$, $z^2$ and $q$. Each operation rounds in the weaker direction. For $v=5/6$ the last upper bounds on $r,z^2,q$ are respectively $0.599810665$, $0.072098151$, $0.044982786$.


## 5. A basis from two or three projected labels

Let $D$ denote the final upper bound on $z^2$ and let $q$ denote the last upper bound in (4). Project each $z_i$ onto the plane of $a,b$ and normalize to a unit vector $y_i$. The projected mean with weights proportional to $p_i(1-N_i^2)$ has norm at most
$$
 H=L/(1-q).
$$
Every distinct pair of projected vectors has amplitude at least
$$
 \frac{r_0-N_iN_j}{\sqrt{(1-N_i^2)(1-N_j^2)}}
 \ \ge\ \frac{r_0-N_iN_j}{1-N_iN_j}
 \ \ge\ w=\frac{r_0-D}{1-D} .
$$
Here $D<r_0$, and the checker uses an upper bound on $H$ and a lower bound on $w$ with $w>2H-1$.

There is a convex mean of **two or three** projected rays with norm $\ell\le H$ whose positive weights $p'_i$ have the following property. There is a common orthonormal pair $f,g$ on this plane and unit complex numbers $\xi_i$ such that, up to individual phases,
$$
 y_i=\sqrt\ell f+\sqrt{1-\ell}\,\xi_i g,\qquad
 \sum_i p'_i\xi_i=0. \tag{6}
$$
To see this, minimize the norm of the mean of the qubit projectors. If the minimum is above $1/2$, the derivative on the positive support gives common squared overlap with a top eigenvector, as in Section 1. This restricts the projectors to an affine plane in the three real dimensions of trace-one Hermitian matrices of size two. Reduce the mean to at most three points by linear dependence. If the minimum is $1/2$, first represent $I_2/2$ by at most four points by the same dimension count. If four are needed, discard one of weight at most $1/4$. The new mean has norm at most $2/3\le H$. Minimize again on the remaining three. If the resulting minimum is $1/2$, the centered projectors span at most two dimensions of the traceless Hermitians. Take a nonzero traceless Hermitian orthogonal to them. Its eigenbasis gives common overlap $1/2$. In all cases the off-diagonal entry of the mean gives the last identity in (6). A single point is impossible since $H<1$.

Each $p'_i\le1/2$ by (6). We also have
$$
 p'_i\ge p_*=\frac{k}{1+k},\qquad
 k=\sqrt{\frac{w^2-(2H-1)^2}{1-(2H-1)^2}}.
$$
Indeed when there are two labels both weights are $1/2$. For three, the other two phases $\xi_j,\xi_l$ obey
$$
 |\langle y_j,y_l\rangle|^2
  =(2\ell-1)^2+(1-(2\ell-1)^2)|(\xi_j+\xi_l)/2|^2 .
$$
Their midpoint therefore has modulus at least $k$, using $\ell\le H$. Every point on the chord has modulus at least the midpoint modulus. The mean of those two phases with their weights normalized has modulus $p'_i/(1-p'_i)$ by (6).

In the plane use the columns $c_i=\sqrt{p'_i}(f-\xi_i g)$. Equation (6) gives $\sum c_ic_i^*=I_2$. With three columns the two rows are orthonormal, so complete them by a unit third row $(\gamma_i)$, obtaining basis vectors $c_i+\gamma_i n$. Their normal weights are $|\gamma_i|^2=1-2p'_i$. With two columns they already form a basis in the plane and one can add $n$ as a third column. In fact two labels would have opposite phases and projected amplitude $2\ell-1\le 2H-1<w$, so only the three-column case can occur.

Average the two bases formed by the two signs of the third row. For each of the three active costs the expected squared amplitude is
$$
 p'_i(\sqrt{\ell}-\sqrt{1-\ell})^2(1-N_i^2)+(1-2p'_i)N_i^2
 \le 2p'_i A(1-N_i^2)+(1-2p'_i)N_i^2,
 \quad A=\tfrac12-\sqrt{H(1-H)}.
$$
The last expression is affine separately in $p'_i\in[p_*,1/2]$ and $N_i^2\in[0,D]$. Its maximum is at most
$$
 \max\{A,\ 2p_*A(1-D)+(1-2p_*)D\}<\alpha .
$$
The final rational comparisons are in [five_sixths.py](five_sixths.py). They include the downward rounding of $p_*$ and upward rounding of $A$. For $v=5/6$ the bound is at most $0.053891907<1/18$. At least one choice of sign thus has total loss at most zero, for any prices. This contradicts strict loss and finishes the proof.

## 6. Consequences for mixed complementary costs

Take an arbitrary resolution $\sum_i a_iP_i=I$ with complementary positive costs $A_i$. Again a zero cost is immediate. Write $s_i=\operatorname{tr} A_i$ and decompose on the complementary plane
$$
 A_i=s_i[(1-2e_i)Z_i+e_i(I-P_i)],\qquad 0\le e_i\le1/2,
$$
where $Z_i$ is a top rank-one eigenprojector and $e_i$ is the smaller plane eigenvalue divided by the trace. Fix a row of the table and set $V=79313/100000$. It suffices that a nonempty subset $J$ satisfies
$$
 e_i\le\frac{v-V}{1+2v}\quad(i\in J),\qquad
 \min_{\pi\text{ on }J}\left\|\sum_{i\in J}\pi_i Z_i\right\|\le L. \tag{7}
$$
Apply (1) at $v$ with prices $(1-2e_i)s_i$ on that subset. Since $\operatorname{tr}((I-P_i)R_b)\le1$, the cost bound for each occurrence in the sum uses
$$
 (1-2e_i)\frac{1-v}{3}+e_i\le \frac{1-V}{3}.
$$
Hence some labelled basis attains the contact inequality at $V$. In (7) the displayed norm bound follows whenever $\sum_{i\in J}a_i\ge2/L$, because $\sum_{i\in J}a_i Z_i\preceq\sum_i a_i(I-P_i)=2I$. This gives the last two columns of the table.

In particular every strict separator at $V$ must have some complementary cost with smaller plane eigenvalue above $12061/800000$ of its trace. More generally the subset of costs meeting each row's eigenvalue bound, when nonempty, must have all its top rays inside a common cap $|\langle h,z_i\rangle|^2>L$. Indeed a norm-minimizing mean on this subset would have norm $>L>1/2$. The derivative towards any vertex in a simple top eigenvector $h$ gives the cap inequality. Thus the corresponding contact rays have $|\langle h,v_i\rangle|^2<1-L$.

Finally $t=3+6V>6$ satisfies $t(t-6)^2>24$, while the increasing polynomial equals 24 at $3+6v_H$. This proves all stated contact exclusions also at the Hesse visibility.
