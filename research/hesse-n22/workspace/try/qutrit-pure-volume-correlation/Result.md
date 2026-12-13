# Determinant correlation for pure qutrit costs

**Exact theorem with rational arithmetic checks.** Let $Z_i$ be pure qutrit projectors whose convex hull contains a state of purity at most $1/2$. For arbitrary nonnegative prices $s_i$ there is an orthonormal basis of projectors $R_j$ with labels $i(j)$, repetitions allowed, such that
\[
 \sum_j s_{i(j)}\operatorname{tr}(Z_{i(j)}R_j)\le\frac{1-U}{3}\sum_j s_{i(j)}.
\]
It suffices to count the support of a minimum-purity mixture.

| Maximum support | Guaranteed $U$ | Sufficient upper bound on the smaller complementary eigenvalue fraction at $V=79313/100000$ |
|---|---:|---:|
| 5 | $2\sqrt{2}/3$ (sharp) | $(U-V)/(1+2U)$ |
| 6 | .9419 | $14877/288380$ |
| 7 | .9403 | $14717/288060$ |
| unrestricted | .9391 | $14597/287820$ |

These improve the [previous guarantees](../qutrit-pure-triple-sharp/Result.md). Its four-direction qubit tetrahedron already proves sharpness for the five-direction class. The last column applies to contact costs $A_i\succeq0$ with $A_iE_i=0$ on a resolution $\sum E_i=I$. Take $Z_i$ on a largest eigenvector of $A_i$ and omit zero effects. The [minimum-purity argument](../qutrit-pure-triple-sharp/Result.md) ensures the hypothesis. For eigenvalues $s_i(1-\epsilon_i),s_i\epsilon_i,0$, use $A_i\preceq s_i[(1-2\epsilon_i)Z_i+\epsilon_i I]$ and apply the theorem with prices $s_i(1-2\epsilon_i)$. A zero cost wins immediately. In particular at the Hesse visibility, strict separation requires at least one cost with smaller fraction above $14597/287820$. This restriction concerns all costs simultaneously. The unrestricted Hesse theorem remains open.

Run from this directory using standard Python 3.10+ and assertions.

~~~sh
python3 -IS verify.py
~~~

[Exact checks](proof.log) · [checker](verify.py). The checker verifies two polynomial identities by a full degree grid and the scalar inequalities by rational bounds. It uses a lower rational bound for each square root and an upper bound on the sharp visibility when a weaker test is needed. The analytic input for single triples is [Section 1 of the earlier proof](../qutrit-pure-triple-sharp/Result.md#1-tests-on-two-and-three-labels).

## 1. Small subsets

Suppose all assignments lose. Put $K=9U^2/4$, $w=\sqrt{12(1-U)}$, $x_{ij}=\operatorname{tr} Z_i Z_j$, and let $d$ be the sum of the three pairwise $1-x_{ij}$ on a triple with Gram determinant $D$. The earlier tests imply
\[
 d+w\sqrt D<K,\qquad 1-x_{ij}<U^2. \tag{1}
\]
On a triple with probabilities $q_i$ and $L=(\sum_i\sqrt{q_i})^2/3$, every mixture has purity greater than $1-[1-(1-U)L]^2/2$.

For any subset take a minimum-purity mixture $\rho=\sum p_i Z_i$, discard zero weights, and denote its purity by $t$. Then $\operatorname{tr}(\rho Z_i)=t$ on the support by first variation. At least two active points imply $p_i\le1/2$, since the centered equal-length vectors $Z_i-\rho$ have zero mean. The pure singleton case is trivial. Deleting a point of weight $p$ and renormalizing gives purity $t+(1-t)(p/(1-p))^2$.

Choose $B=.341,.3398,.3376,.336$ respectively for the four rows, $H=.43$, $\ell=.095$, and
\[
 T=1/2+2(1/2-B)^2,\qquad T_4=1/2+2(1/2-H)^2=.5098 .
\]
No mixture on at most three points can have purity at most $T$. Indeed a two-point minimum exceeds $1-U^2/2$. If the smallest of three active probabilities is below $\ell$, deletion would violate this bound. Otherwise majorization by $(1/2,1/2-\ell,\ell)$ gives a lower bound on $L$ sufficient for the three-slot test. See the first scalar inequalities in [verify.py](verify.py).

### Projection observation

Write $a\ge b\ge c$ for the eigenvalues of $\rho$. A state with diagonal $a',b',c'$ in this eigenbasis and entry $(1,2)$ zero has purity at most
\[
 a'^2+b'^2+c'^2+2c'\max(a',b')=1/2+2(1/2-\min(a',b'))^2
\]
by the Schur complement. Minimize $c'$ over mixtures of the active rays with that entry zero. A vertex uses at most three labels, and $c'\le c$. If $a>b$, the active trace equality gives
\[
 b'\ge b,\qquad a'=\frac{t-b+(b-c)c'}{a-b}.
\]
Thus $b\ge B$ forces $t-b<B(a-b)$. When $a=b$ the latter holds if $t<b$. The exceptional $a=b=t=1/2$ corresponds to a qubit subspace with a balanced mixture, which reduces to four labels and is covered by the earlier sharp four-label theorem. The scalar state also wins since the independent-draw mean of $d$ is then 2.

### Four-label improvement

We show that no mixture on four labels can have purity at most $T_4$. Its subset minimizer must use all four and have $t>1/2$ by the sharp four-label result. Then $a>1/2$, $b<1/2$ and $t-b\ge(a-b)/2$ since $a+b\le1$. The projection observation forces $b<B$. Also $a\le\sqrt{T_4}<3/4$ gives $b>1/8$. Write $\Delta=\det\rho$. From $ac=(1/2-b)^2+(1/2-t)/2$,
\[
 \Delta\ge \min\{(1/8)(3/8)^2,B(1/2-B)^2\}-B(1/2-H)^2=:D_{\min}.
\]
This uses the single interior maximum of $b(1/2-b)^2$.

Each weight must exceed $.22$, since deletion would otherwise give a triple of purity below $T$. Set $p_i=1/4+y_i$. Then $-.03<y_i<.09$ and $\sum y_i^2\le .09^2+3(.03)^2$ by convexity on the translated simplex. With $A=\sum p_i^2$, $B_3=\sum p_i^3$, independent draws have $\mathbb E D=6\Delta$ by Cauchy–Binet. Distinct draws contribute $3(1-t)(1-2A)$ to $\mathbb E d$ by the active row equations. Hence (1), $K\le2$, and $\sqrt D\ge D$ imply
\[
\begin{aligned}
 6w D_{\min}&<2(1-3A+2B_3)-3(1-t)(1-2A)\\
 &=\tfrac32(t-1/2)-6(t-1/2)\sum y_i^2+4\sum y_i^3\\
 &\le\tfrac32(T_4-1/2)+4(.09)(.09^2+3(.03)^2).
\end{aligned}
\]
The checker verifies the strictly opposite inequality.

## 2. A determinant-weighted distance inequality

Return to the full minimum, so $t\le1/2$. We can assume $5\le n\le m$ with $m$ the stated support limit, using $m=8$ in the unrestricted case. Indeed the active trace equality places the rays in an affine space of dimension at most seven for nonscalar $\rho$. A rank-two $\rho$ of purity at most $1/2$ reduces to the balanced qubit case. In particular $\Delta>0$.

Set $f=1/2-t$. We prove
\[
 \frac{\mathbb E[Dd]}{\mathbb E D}\ \ge\
 \frac74+\frac72f-\frac{1-6f}{8k},\qquad k=\frac{27}2-\frac{3f}{\Delta}>0,        \tag{2}
\]
whenever the displayed $k$ is positive. The final scalar checks guarantee this positivity in the required region.

Let $M=\sum p_i Z_i^{\otimes2}$ on the symmetric square. Define $E=\operatorname{tr}[(I-\rho\otimes I-I\otimes\rho)M^2]$. Condition first on $i,j$ and average the third draw in the determinant formula. One gets $1-x_{ij}-2t+2\operatorname{Re}\operatorname{tr}(\rho Z_i Z_j)$. Multiplying by $x_{ij}$ and averaging yields
\[
 \mathbb E[Dx_{ij}]=(1-2t)t-E,\qquad
 \frac{\mathbb E[Dd]}{\mathbb E D}=3+\frac{E-2ft}{2\Delta}.
\]

In the eigenbasis of $\rho$ let $\lambda=(a,b,c)$, $h=(b-c,c-a,a-b)$. The diagonal vector of each active projector has sum one and dot product $t$ with $\lambda$. Its second moment is therefore $\lambda\lambda^\top+s hh^\top$ for some $s\ge0$. Denote its entries by $m_{ij}$. The diagonal of $M$ in the orthonormal symmetric basis has entries $m_{ii}$ and $2m_{ij}$ for $i<j$. Its diagonal contribution $E_0$ satisfies
\[
\begin{aligned}
 E_0&=\sum_{i,j}(2-\mathbf1_{i=j})(1-\lambda_i-\lambda_j)m_{ij}^2,\\
 E_0-2ft&=\Delta(-5/2+7f)+(1-6f)[(27\Delta/2-3f)s^2-\Delta s].
\end{aligned}
\]
The identity is polynomial of degree at most five in each of $a,b$ after $c=1-a-b$, and degree at most two in $s$. The exact grid in the checker proves the identity by interpolation.

Although $I-\rho\otimes I-I\otimes\rho$ may have a negative eigenvalue, $E\ge E_0$. Off-diagonal entries connecting two different double indices or two different mixed indices have nonnegative combined coefficient. Group the others by a coherence between coordinates 1 and 2, and permute cyclically. For a random active unit ket $z$, the vector with entries $\mathbb E[|z_j|^2 z_1\bar z_2]$ is a complex multiple $\xi h$ by the active equations and the zero mean coherence. The entries of $M$ between $11,12$, between $12,22$ and between $13,23$ have absolute values $\sqrt2|\xi h_1|,\sqrt2|\xi h_2|,2|\xi h_3|$. Include the last, mixed-to-mixed term just once in this group. Their total contribution is
\[
 2|\xi|^2[(1-2a+c)(b-c)^2+(1-2b+c)(c-a)^2+2(a+b)(a-b)^2]
 =2|\xi|^2[c(1-3c)^2+(3-4c)(a-b)^2]\ge0 .
\]
Every permutation satisfies the bound since $a\le2/3$ by $t\le1/2$. The remaining double-to-disjoint-mixed coefficient is $1-\lambda_i\ge0$ for the double index $ii$. This proves $E\ge E_0$. Completing the square in $ks^2-s$ proves (2).

## 3. Closing the scalar ranges

The probability of three distinct labels is at most $q=(m-1)(m-2)/m^2$ by averaging any two probabilities at fixed sum. Jensen on distinct draws gives $\mathbb E D^{3/2}/\mathbb E D\ge\sqrt{6\Delta/q}$. Multiply (1) by $D$ and apply (2) to get
\[
 7/4+7f/2-(1-6f)/(8k)+w\sqrt{6\Delta/q}<K. \tag{3}
\]

Here $1/6\le b\le1/2$. The distinct-draw mean of $d$ is at least $3(1-t)m/(m-1)$ by [the weight averaging argument in Section 3](../qutrit-pure-triple-sharp/Result.md#3-distinct-triples-with-volume). Its assumptions follow from the same pair test (1) there with our $K\le2$ and $t\le1/2$. Thus $0\le f<K(m-1)/(3m)-1/2$.

Preserving the diagonal of $\rho$ and zero entry $(1,2)$ takes at most four active rays, since the active diagonal has only one free coordinate. The four-label improvement and the projection observation give $b<H$. When $b\ge B$, write $e=a-1/2$ and $d_0=1/2-b$. The inequality $t-b<B(a-b)$ and $t-b=e+2(d_0^2-d_0e+e^2)\ge e+3d_0^2/2$ imply
\[
 f>d_0(1-2B+3B d_0/2)/(1-B).
\]
Finally $\Delta=b((1/2-b)^2+f/2)$. The checker covers the two rectangles split at $B$, clipping the lower bound on $f$ in the second. On a box $b\in[l,r],\ f\in[u,v]$ it uses $\Delta\ge r(1/2-r)^2+lu/2$ by monotonicity on $[1/6,1/2]$. It bounds $k$ below using $v$ and this determinant lower bound. Every retained box has $k>0$ and the left side of (3) strictly above $K$. This contradiction proves the table.
