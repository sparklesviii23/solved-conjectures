# A qutrit discrimination and exclusion theorem from the adjugate

**Exact result.** Let $P_i=[u_i]$ be unit qutrit rays resolving $I/3$ with probabilities $p_i$. Suppose one ray $[e]$ has squared overlap $1/3$ with every $u_i$. After phase choices write
$$
 u_i=(1,\sqrt2\,z_i)/\sqrt3,\qquad z_i\in\mathbb C^2,\quad \|z_i\|=1,
$$
where $e$ is the first coordinate and $[u]=uu^*$ for unit $u$. Put
$$
 R_i=[(\sqrt2,-z_i)/\sqrt3],\qquad T_i=0\oplus (I_2-[z_i]).
$$
For **every common pair** $r,t\ge0$ of complementary-plane eigenvalues, let $A_i=r R_i+t T_i$. There is an orthonormal basis $B_j$ of projectors and an assignment of labels $i(j)$ with
$$
 \sum_{j=1}^3 \operatorname{tr}(A_{i(j)}B_j)\le(1-v)(r+t),\qquad v=\frac{159}{200}=0.795.
$$
This exceeds the Hesse visibility. The weights $p_i$ can be unequal and there is no symmetry assumption on the $z_i$.

**Corollary for unit rank-one scores.** Let $V_i$ be arbitrary unit projectors in $\mathbb C^3$ and let $Y$ minimize $\operatorname{tr}Y$ subject to $Y\succeq V_i$ for all $i$. If $Y$ is nonscalar with a repeated eigenvalue, the best labelled projective score is at least
$$
 1+\tfrac{159}{200}(\operatorname{tr}Y-1).
$$
If $Y$ is scalar, the [sharp polar theorem](../qutrit-sharp-polar/Result.md) gives the same conclusion with $v_H=(1+4\cos(\pi/9))/6$ in place of $159/200$. Thus every projective-score witness of this type passes the Hesse test. The case of three distinct eigenvalues and the unrestricted mixed-cost problem are open here.

## 1. One determinant estimate

The frame conditions are $\mathbb E z_i=0$ and $\mathbb E(z_i z_i^*)=I_2/2$. The real span of the $P_i$ lies in the hyperplane orthogonal to $[e]-I/3$. Reducing the convex representation of $I/3$ to a vertex therefore needs at most eight labels. All draws below use this reduced distribution.

Draw three independent slots, let $S=\sum P_i$ on them, and put $D=\det S$. Write $\langle X\rangle=\mathbb E[DX]/\mathbb E D$. The isotropic frame identities are
$$
 \mathbb E D=2/9,\qquad \mathbb E[D\mid i,j]=(1-\operatorname{tr}P_iP_j)/3 .
$$
We will use
$$
 \langle D\rangle\ge\frac{931}{2376},\qquad
 \langle\sqrt D\rangle>\frac{6093}{10000}. \tag{1}
$$

To prove this, put $M=\mathbb E(P_i\otimes P_i)$ on the symmetric square and $N(X)=\mathbb E(P_i\operatorname{tr}(P_iX))$ on the Hermitian space. Both have trace one and second moment $u=\mathbb E(\operatorname{tr}P_iP_j)^2=1/6+\nu$ with $\nu\ge0$. The identity obtained by expanding the Gram determinant in [Section 1 of the polar proof](../qutrit-sharp-polar/Result.md) is
$$
 \mathbb E D^2=2(\operatorname{tr}M^3+\operatorname{tr}N^3)-1/18-\nu .
$$
As $N(I)=I/3$, Cauchy on the remaining eigenvalues gives $\operatorname{tr}N^3\ge1/27+3(1/18+\nu)^2/2$.

The two-dimensional mixed-coordinate block of $M$ is $2I_2/9$. Indeed the corresponding component of $u_i\otimes u_i$ is $2z_i/3$ in an orthonormal chart. By the min-max principle the two largest eigenvalues of $M$ are both at least $2/9$. Regard the eigenvalue $\lambda$ as an observation of probability $\lambda$. Its mean is $u$ and variance is $\operatorname{tr}M^3-u^2$. The top two values have total probability $p\ge4/9$ and conditional mean at least $2/9$. If $u<2/9$, the variance between this group and its complement is at least $p(2/9-u)^2/(1-p)$. Consequently
$$
 \langle D\rangle\ge \frac38+\frac{45}{2}\nu^2+
 \frac{36}{5}(1/18-\nu)_+^2\ge\frac{931}{2376}.
$$
The minimum occurs at $\nu=4/297$.

For $T=291/500$ and $c=(1+T/2)/(1+T)^2$,
$$
 d^{3/2}\ge T^3+\tfrac32T(d-T^2)+c(d-T^2)^2\quad (0\le d\le1).
$$
After subtracting the tangent line and dividing by $(d-T^2)^2$, the ratio is $(\sqrt d+T/2)/(\sqrt d+T)^2$, decreasing in $\sqrt d$. The constant coefficient $cT^4-T^3/2$ is negative. Use the inequality only on distinct draws. Their probability is at most $21/32$ by the third elementary symmetric mean inequality on eight weights. On repeated draws $D=0$. Dividing by $2/9$ gives
$$
 \langle\sqrt D\rangle\ge
 3T/2-2cT^2+c(931/2376)+(cT^4-T^3/2)(21/32)(9/2)
 =57976910797/95143555584 .
$$
This proves (1).

## 2. Two pair statistics

For a pair write $x=|z_i^*z_j|^2,\ y=\operatorname{Re}(z_i^*z_j)$. Let $A=\sum(1-x)$ and $B=\sum(1-y)$ over the three unordered pairs. The frame identities imply $\mathbb E x=1/2,\ \mathbb E y=0$. Also
$$
 \mathbb E x^2\ge1/3,\quad\mathbb E y^2\ge1/4,\quad\mathbb E xy\ge0.
$$
The first two are the purity bounds for the second complex symmetric tensor and the real second moment in dimension four. The last expectation equals $\|\mathbb E(z_i\otimes z_i\otimes\bar z_i)\|^2$. Now $\operatorname{tr}P_iP_j=(1+4x+4y)/9$. Conditioning $D$ on a pair gives
$$
 \langle A\rangle=1+2\mathbb E(x^2+xy)\ge5/3,\qquad
 \langle B\rangle=3+2\mathbb E(y^2+xy)\ge7/2. \tag{2}
$$

## 3. One formula with both signs

By homogeneity consider $t=1,\ r=3a,\ a>0$ with $a\ne1$. All missing endpoints follow by continuity, including $t=0$ by scaling. Define
$$
 b=(1-a)/2,\quad \sigma=\operatorname{diag}(a,b,b),\quad f=a^2+2b^2,\quad s=(1-f)/2,\qquad
 V_i=3\sigma P_i\sigma/f .
$$
Here $V_i$ is a unit projector, even for $b<0$. Direct multiplication gives
$$
 \sigma-fV_i=b(3a R_i+T_i),\qquad 1-f=b(3a+1).
$$
For $b>0$ we need a basis with assigned score $f\sum\operatorname{tr}(V_i B_i)\ge L$ where $L=v+(1-v)f$. For $b<0$ the inequality reverses.

Let $C=\sigma S\sigma=(f/3)\sum V_i$ on a sampled triple. Write $\lambda_1\ge\lambda_2\ge\lambda_3$ for its eigenvalues. In the first case a polar basis has scaled score at least $(\sum\sqrt{\lambda_j})^2$ by Cauchy. In the second case the [three-state exclusion lemma](../qutrit-pure-triple-sharp/Result.md) with all three probabilities $1/3$ and prices one gives a scaled score at most $[\sqrt{\lambda_1}-\sqrt{\lambda_2}-\sqrt{\lambda_3}]_+^2$.

Both tests succeed if
$$
 e_2(C)+2\sqrt{L\det C}\ge (L-f)^2/4=v^2 s^2. \tag{3}
$$
In fact equality holds with $L$ replaced by the corresponding nonzero spectral expression. For the upper-score case $L>f$, the function $((L-f)^2/4-e_2(C))/\sqrt L$ increases on $[f,\infty)$. For the exclusion case $L<f$, the left side in (3) increases while the right side decreases on $[0,f]$. A zero exclusion expression suffices immediately.

Put $h=b/(b+2a)=(1-a)/(1+3a)\in(-1/3,1)$, so $\operatorname{adj}\sigma/s=\operatorname{diag}(h,(1-h)/2,(1-h)/2)$. The diagonal entries of the adjugate of $S$ are the sums of squared two-row minors. The first is $4A/9$ and the remaining two sum to $4B/9$. Thus the left side of (3) divided by $s^2$ is
$$
 \frac{4h^2 A+(1-h)^2B}{9}
 +\frac{1-h}{2}\sqrt{1+(8v-2)h+9h^2}\sqrt D .
$$
Here $\det C=(ab^2)^2 D$. Averaging with determinant weights and applying (1) and (2) gives the lower bound
$$
 \frac{20h^2/3+7(1-h)^2/2}{9}
 +\frac{6093(1-h)}{20000}\sqrt{1+(8v-2)h+9h^2}>v^2
$$
throughout $[-1/3,1]$. [verify.py](verify.py) certifies this with ten rational Bernstein intervals. On each, the mean term exceeds $v^2$ or the squared radical term exceeds the squared difference. Some independent triple therefore passes (3), proving the claim.

## 4. Discrimination corollary

The optimum over arbitrary POVMs of $\sum_i\operatorname{tr}(V_i E_i)$ is $\operatorname{tr}Y$ by semidefinite duality. If $Y$ has full rank, complementary slackness gives an optimal resolving POVM supported on rays $P_i$ since each $Y-V_i$ has nullity at most one. For each such ray $V_i=YP_iY/\operatorname{tr}(YP_i)$. Put $\sigma=Y/\operatorname{tr}Y$. Unit trace of $V_i$ and averaging over the resolving rays give
$$
 \operatorname{tr}(\sigma^2P_i)=f\operatorname{tr}(\sigma P_i),\qquad
 f=\operatorname{tr}\sigma^2=1/\operatorname{tr}Y.
$$
If $\sigma$ is nonscalar with a repeated eigenvalue, choose its eigenbasis so it has entries $(a,b,b)$. The displayed identity is affine in $|\langle e,u_i\rangle|^2$, with nonzero slope $(a-b)(a+b-f)=3ab(a-b)$. Its weighted mean is attained at $1/3$, hence every active ray has that value. Section 3 now gives the promised score. If $Y$ is scalar, the active projectors themselves resolve $I/3$, as required by the sharp polar theorem.

For singular $Y$ all scores are supported on its range. A one-dimensional range is immediate. The rank-two repeated-eigenvalue case has $Y$ scalar on its range. The active unit qubit scores then resolve half the identity. Some pair has squared overlap at most $1/3$, by reducing their Bloch convex hull to at most four points and squaring a zero barycenter. The optimal binary score on that plane is at least $1+\sqrt{2/3}$. Extend the basis by the perpendicular line.

## Replay and limits

~~~sh
python3 -IS verify.py
python3 -IS examples.py
~~~

[Scalar proof log](verify.log) and [independent rational examples](examples.log). The examples include complex Gram matrices with nonzero $\mathbb E xy$, both signs of $b$ and dependent triples. They are diagnostics.

The earlier floating LP tried Jensen on squared pair statistics. Its margin became negative in the upper part of the $h$ interval ([scout](scout.log)). A conditional covariance relaxation did not close the gap ([second log](neg.log)). The proof above instead bounds the determinant-weighted square root directly. Numerical replay with NumPy and SciPy uses

~~~sh
python scout.py
python neg.py
~~~

The main contact statement requires that all slots use the same radial and transverse eigenvalues and the specified axes. It does not by itself certify simulation of all frames with a common constant overlap.
