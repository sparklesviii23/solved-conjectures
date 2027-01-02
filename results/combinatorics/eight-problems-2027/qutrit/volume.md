# Six-ray determinant bound

**Theorem.** Suppose a qutrit resolution has at most six ray labels. Write $\sum p_iP_i=I/3$ for probabilities $p_i$ and unit projectors $P_i$. Draw three indices independently with this law. With $D$ the determinant of the three-column Gram matrix,
$$
\frac{\mathbb E D^2}{\mathbb E D}>\frac{41}{96}.
$$
In particular at least one triple of distinct labels has squared volume greater than $41/96$. This is a geometric constraint for problem 3. It does not assert a simulation for arbitrary costs.

This uses the two moment tensors in the earlier [cubic moment argument](https://github.com/sparklesviii23/solved-conjectures/blob/dfafffdea12dacf4b93e39e7454694f1a9dc71b6/research/hesse-n22/workspace/try/qutrit-symmetric-cubic/Result.md), in particular two combinations of its quartic identities. The changes here are to exploit a kernel of dimension at least three, optimize the linear combination of the tensors in two ranges, and use an upper fourth moment bound on a five-dimensional space. The accompanying checker independently verifies the two polynomial identities and the scalar inequalities.

## Moments

Write $P$ for the projector on the symmetric square of $\mathbb C^3$, $\Gamma$ for partial transpose on the second factor and $r$ for partial trace on that factor. Use the Hermitian Hilbert–Schmidt inner product. Define
$$
M=\sum p_iP_i\otimes P_i,\qquad N=M^\Gamma,\qquad
X=12M-2P,\qquad Y=X^\Gamma,\qquad
m=\operatorname{tr} X^2=\operatorname{tr} Y^2 .
$$
Here $PXP=X$ and $rX=0$. On vectorized matrices $N$ acts by $H\mapsto\sum p_iP_i\operatorname{tr}(P_i H)$, with eigenvalue $1/3$ on $I$ and rank at most six. Since $2P^\Gamma$ acts by four on $I$ and one on traceless matrices, $Y$ kills $I$ and has at least three eigenvalues $-1$ on the eight-dimensional traceless space.

Write $x,y,z$ for the cyclic squared overlaps of the rays, and $B_0=\operatorname{tr}(P_iP_jP_k)$. Thus $D=1-x-y-z+2\Re B_0$. Each overlap has mean $1/3$, mean square $\operatorname{tr}M^2=1/6+m/144$ and mean product $1/9$ with each other overlap. Also $\mathbb E[B_0\mid i,j]=x/3$ when $x=\operatorname{tr}(P_iP_j)$, while $\mathbb E B_0^2=\operatorname{tr}M^3$ and $\mathbb E |B_0|^2=\operatorname{tr}N^3$ by multiplication. Therefore
$$
\mathbb E D=2/9,\qquad
\mathbb E D^2=2(\operatorname{tr}M^3+\operatorname{tr}N^3)-1/18-m/144.
$$
Expanding the cubes gives
$$
\frac{\mathbb E D^2}{\mathbb E D}
=\frac38+\frac{3m+\operatorname{tr} X^3+\operatorname{tr} Y^3}{192}.
$$
For $m\ge 7$ use $\operatorname{tr}M^3\ge(1/6+m/144)^2$ and $\operatorname{tr}N^3\ge1/27+\tfrac32(1/18+m/144)^2$ from Cauchy–Schwarz on the eigenvalues, separating the identity direction of $N$. The numerator of the correction term after $3/8$ is then at least $5m^2/24>10$, which suffices.

## Coupling

Let $\Pi$ project orthogonally to the space of operators supported on the symmetric square with partial trace zero. Write
$$
A=\Pi(X^2),\quad B=\Pi((Y^2)^\Gamma),\quad
w=\|r(X^2)-m I/3\|^2 .
$$
The following identities are proved by coefficient comparison below, where $J$ is a squared norm.
$$
\|A\|^2+4\|B\|^2=\tfrac23 m^2+\tfrac{12}5 w-J/16,
\qquad
\|A\|^2+4\langle A,B\rangle=-\tfrac{12}5 w .
$$
For $1\le b\le 2$, the coefficient of $w$ in $\|A+bB\|^2$ after elimination is $12(1-b)/5\le0$. The coefficient of $J$ is also nonpositive. Suppose $b^2+2b-4\ge0$. Since partial transpose preserves the norm, and takes the target space of $\Pi$ into traceless operators annihilating the identity direction, $\|B\|^2\le\operatorname{tr}Y^4-m^2/8$. Thus
$$
\|A+bB\|^2
\le\frac{2-b}{3}m^2+(b^2+2b-4)(\operatorname{tr}Y^4-m^2/8).
$$
We have $\langle X,A+bB\rangle=\operatorname{tr}X^3+b\operatorname{tr}Y^3$.

## Dimension five

After removing the identity direction and three eigenvalues $-1$, the remaining five eigenvalues of $Y$ have mean $3/5$. In particular $m\ge24/5$. Put $m=24/5+20t^2$, $t\ge0$. Both the third and fourth powers have sums at most those obtained with remaining eigenvalues
$$
x=3/5+4t,\qquad y=3/5-t\quad\text{(four times)} .
$$
Indeed subtract the mean. For five real numbers of sum zero and squared sum $20t^2$, maximizing the cubic by Lagrange multipliers gives at most two values. For the fourth power there are at most three values. When there are three, the stationarity cubic has positive derivative at its two outer roots. Neither can occur twice, since opposite variations on two equal coordinates are tangent to both constraints and would give positive second variation for the Lagrangian. The middle root is repeated three times. It must be zero since the unweighted sum of the three roots and the sum over all coordinates are both zero. The fourth moment is then $200t^4$, smaller than $260t^4$. With two values the multiplicities up to exchange are $(1,4)$ or $(2,3)$. Direct substitution gives maximum cubic $60t^3$ and fourth moment $260t^4$, both attained by $(4t,-t,-t,-t,-t)$. Restoring the positive mean preserves the maximizer of the fourth moment. The case $t=0$ is immediate.

Let $p=x^3+4y^3-3$, $q=x^4+4y^4+3$ and
$$
L=3m-10-(b-1)p,\qquad U=(2-b)m^2/3+(b^2+2b-4)(q-m^2/8).
$$
On $[0,.176]$ use $b=1.38$ and on $[.176,1/3]$ use $b=1.2361$. The checker proves $L>0$ and $L^2-mU>0$ throughout, by positive degree-six Bernstein coefficients. It evaluates each polynomial of degree at most six at the seven equidistant points and uses Newton differences to recover the power coefficients exactly. These intervals include every $m\le7$. Cauchy–Schwarz now gives
$$
3m+\operatorname{tr} X^3+\operatorname{tr} Y^3
\ge 3m-(b-1)p-\sqrt{mU}>10.
$$

## Quartic replay

In tensor indices set
$$
T(s,t)=\sum_{ijklb cde}\epsilon_{ijk}X_{lb,jc}X_{de,kl}\,s_i s_b s_d s_e t_c,\qquad
Z=\sum s_i t_i,\quad \Delta=\sum\partial_{s_i}\partial_{t_i} .
$$
Here $s,t$ are triples of formal variables unrelated to the scalar parameter above. Define $J=64\|(1-Z\Delta/6)T\|^2$ where the bidegree $(4,1)$ monomials $s^a t_c$ are orthogonal with squared norm $\prod a_i!/24$. All that is needed about this expression is its nonnegativity and the coefficient identities.

Use indices $0,1,2$ and symmetry within each pair of tensor indices. Among the 36 entries with sorted pairs eliminate every $X_{i2,k2}$ by $-X_{i0,k0}-X_{i1,k1}$, leaving 27 scalar variables. On a Hermitian tensor conjugation exchanges the two sorted pairs. For $U,V$ supported on the symmetric square, the projection pairing is
$$
\langle\Pi U,\Pi V\rangle=\operatorname{tr}(UV)-\tfrac45\operatorname{tr}((rU)(rV))+\tfrac1{10}\operatorname{tr}(U)\operatorname{tr}(V).
$$
Indeed $r(P(H\otimes I)P)=(5H+\operatorname{tr}(H)I)/4$. Subtracting $P(H\otimes I)P$ for $H=(4rU-\operatorname{tr}(U)I/2)/5$ removes the component orthogonal to the target space. Before this formula the checker compresses both inputs with $2P$ on each side. Its three inner products are consequently scaled by $160$. It stores the norm terms for $(6-Z\Delta)T$ with the factorial weights, so dividing their sum by $216$ gives $J/16$. These integer polynomial expansions check both identities on all $\binom{30}{4}=27405$ monomials. Run `python3 -IS check_volume.py`.
