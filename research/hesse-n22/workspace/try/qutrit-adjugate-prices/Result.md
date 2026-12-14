# Unequal positive rank-one scores near a scalar optimal upper bound

**Exact computer-assisted theorem.** Let $W_i$ be a nonempty finite family of positive semidefinite qutrit matrices of rank at most one. Let $Y$ minimize $\operatorname{tr}Y$ subject to $Y\succeq W_i$ for all $i$. Assume $Y\ne0$ and
$$
 \left\|\frac{3Y}{\operatorname{tr}Y}-I\right\|_F\le\frac15 .
$$
With $v=v_H=(1+4\cos(\pi/9))/6$ and $\alpha=(1-v)/3$, we have
$$
 \max_{\text{labelled bases}}\sum_i\operatorname{tr}W_i R_i
 \ge \max_{\text{POVMs}}\sum_i\operatorname{tr} W_i(v E_i+\alpha\operatorname{tr}(E_i)I).
$$
Here $R_i$ sums the columns reported as $i$. If $Y$ is nonscalar, the inequality is strict. The zero family is trivial. Adding a common Hermitian matrix to all the scores does not affect the comparison.

This allows arbitrary strengths within the stated condition on the **unnoised** upper bound. The [equal-strength result](../qutrit-adjugate-general/Result.md) has no condition on $Y$ and handles both signs. The two results do not settle arbitrary witnesses or N22.

Replay [verify.py](verify.py) with the standard library, Python 3.10+ and assertions enabled.

~~~sh
python3 -IS verify.py
~~~

The [exact replay](proof.log) checks 4,291 interval boxes. The two extra point diagnostics concern the lower estimate. A failed estimate has no implication for a physical frame.

## 1. Bounding the noisy score before selecting the triple

Rescale to $\operatorname{tr}Y=3$. Put $X=Y-I$, $d=\|X\|_F$, $t=\sqrt{2/3}\,d$, $q=v+\alpha$. The traceless condition gives $\|X\|_{\rm op}\le t$. At $d=0$ the optimal POVM uses only unit-strength rays resolving the identity, by complementary slackness. The [sharp polar theorem](../qutrit-sharp-polar/Result.md) gives $3q$ on a basis and each noisy score is bounded by $qI$. Henceforth $0<d\le1/5$.

Set
$$
 p=3\sqrt6\det(X)/d^3,\quad \delta=pd/(3\sqrt6),\quad
 \ell=v-(q+\alpha)t,\qquad
 \beta=1-(q+\alpha)t/v-3q^2 t^2/(2v\ell).
$$
For $J=X/d$ and $J'=\sqrt6(X^2-d^2 I/3)/d^2$, both matrices are traceless and have unit Frobenius norm. This follows from $\operatorname{tr}X^4=d^4/2$. Their inner product is $p$, so $|p|\le1$. Both $\ell,\beta$ are positive. Define
$$
 g=\frac{\alpha q}{v}\left[1+\frac{3\alpha\delta}{v}
 +\frac{d^2(q+2\alpha)^2}{24 v^2\beta}+\frac{3\alpha^2 t^2}{v\ell}\right],
 \qquad R=3q+gd^2. \tag{1}
$$
We first show that the noisy optimum is at most $R$.

For a rank-one probe $P=uu^*$ let $Q=I-P$, $x=u^*Xu$, $k=u^*X^2u$, $j=u^*X^3u$. Since $0\preceq W_i\preceq Y$ and the rank is at most one,
$$
 \operatorname{tr} W_i(vP+\alpha I)\le
 \lambda_{\max}\big((vP+\alpha I)^{1/2}Y(vP+\alpha I)^{1/2}\big).
$$
The top eigenvalue is at least the upper-left entry $q(1+x)$, separated from the spectrum on $Q$ by at least $\ell$. By the Schur complement it is at most
$$
 q(1+x)+\alpha q\,z^*(vI+H)^{-1}z,\quad
 z=QXu,\quad H=qx I-\alpha QXQ
$$
on the complementary plane. Expand the inverse through the linear term using
$(vI+H)^{-1}=I/v-H/v^2+H^2(vI+H)^{-1}/v^2$.
Here $z^*z=k-x^2$ and $z^*QXQz=j-2xk+x^3$. The last remainder uses
$\|Hz\|^2\le((3/2)q^2x^2+3\alpha^2t^2)\|z\|^2$.
After factoring out $\alpha q/v$ the correction is bounded by
$$
 k-\beta x^2+\alpha j/v-(q+2\alpha)xk/v+
 \frac{3\alpha^2t^2}{v\ell}k .
$$
Indeed $x^3\le t x^2$ and $\|z\|^2\le\min(t^2,k)$.

Refine the POVM into probes with masses $m_u$ summing to three and $\sum m_u P=I$. Then $\sum m_u x=0$, $\sum m_u k=d^2$ and $\sum m_u j=3\det X$. Replace $k$ in the $xk$ term by $k-d^2/3$ and complete the square against $-\beta x^2$. The remaining term is bounded using
$\sum m_u(k-d^2/3)^2\le\operatorname{tr}(X^2-d^2I/3)^2=d^4/6$.
This proves (1).

## 2. A squared test for the unnoised score

The SDP duality between measurement optimization and minimum-trace majorants gives an optimal unnoised POVM. The nonzero effects have one-dimensional support, since $Y$ is positive definite and each $W_i$ has rank at most one. Choose a vertex of the resolving weights, leaving at most nine positive $p_i$ with
$$
 P_i=u_i u_i^*,\qquad \sum p_iP_i=I/3,\qquad
 W_i=\frac{Y P_i Y}{\operatorname{tr}(Y P_i)} .
$$
The last identity follows from $(Y-W_i)u_i=0$. Draw three labels independently from these weights. Write $S$ for the sum of the three projectors, $D=\det S$, $L=\operatorname{tr}(YS)$, $Z=(\operatorname{adj} Y)^2$, $\tau=\operatorname{tr}Z$, $F=\operatorname{tr}(Z\operatorname{adj}S)$, and
$$
 B=(3R-3-d^2)/2,\quad e=(RL-\operatorname{tr}(Y^2S))/2-B,\quad
 c=B^2-3\tau/4,\quad f=(B+e)^2-F-c .
$$
The polar basis of the three columns $Yu_i$ has score at least $(\operatorname{tr}\sqrt{YSY})^2/L$ by Cauchy. The second elementary symmetric function of $YSY$ is $F$, and its determinant is $(\det Y)^2D$. If no independent triple scores strictly more than $R$, the singular value identity in the [sharp polar proof](../qutrit-sharp-polar/Result.md) implies
$$
 (B+e)^2-F\ge2\det Y\sqrt{RLD}
 \quad(D>0).
$$
In detail, for singular values of the three columns with sum $s$ and squared sum $w$, $(s^2-w)^2/4-F=2s\det Y\sqrt D$. The left side divided by $s$ is increasing for $s\ge\sqrt w$. Use $\sqrt{RL}\ge s$.

Denote the expectation weighted by $D/\mathbb E D$ by angle brackets. The frame gives $\mathbb E D=2/9$, $\langle S\rangle=I$ and $\langle L\rangle=3$. Squaring and using an exact division gives
$$
 12R(\det Y)^2\langle D\rangle
 \le c^2+2c\langle f\rangle+
 \left\langle\frac3L(f-c(L-3)/3)^2\right\rangle . \tag{2}
$$
Indeed the pointwise expansion for $3(c+f)^2/L$ differs from the displayed right side before averaging by $-c^2(L-3)/3$. This division removes the need to bound the correlation between the determinant and the length $L$.

## 3. Moment notation and the scalar part of (2)

Use the moment operators of the [volume calculation](../qutrit-volume-coercivity/Result.md). On traceless Hermitians with the real Hilbert–Schmidt inner product let
$$
 \mathcal C(H)=\sum p_i(P_i-I/3)\operatorname{tr}(P_i H),\quad
 \mathcal D=\mathcal C-I/12,\quad r=\|\mathcal D\|_F .
$$
Thus $r^2=\nu=\mathbb E(\operatorname{tr}P_iP_j)^2-1/6\le1/6$. Put $M=\mathbb E(P_i\otimes P_i)$ on the symmetric square and $s_0=\sum_{\rm pairs}\operatorname{tr}(P_iP_j)-3/4$. The preceding volume calculation, Sections 1 and 2, gives
$$
 \langle D\rangle\ge3/8+9r^2(b_M+b_N),\quad
 b_M=\max(r^2,1/6-4r/\sqrt{30}),\quad b_N=3r^2/2,
$$
$$
 \langle s_0^2\rangle\le S_*r^2,\qquad
 S_*=\tfrac92[1+3\min(1/3,1/6+\sqrt{5/6}\,r)] . \tag{3}
$$
For the upper estimate use $\|M\|_{\rm op}\le1/3$ from $P_i\otimes P_i\preceq P_i\otimes I$ and the traceless six-dimensional bound on $M-I/6$.

For any traceless $H$, conditioning on one and two of the three slots gives
$$
 \langle(\operatorname{tr}(HS))^2\rangle
 =3\langle H,\mathcal C H\rangle_F-9\|\mathcal C H\|_F^2\le\|H\|_F^2/4
$$
for the triple matrix $S$. Let $E=\|(R-2)J-dJ'/\sqrt6\|_F/2$. Then $\langle e^2\rangle\le d^2 E^2/4$ and $|e|\le\sqrt6\,dE$ by the scalar trace bound on each projector.

Write $\operatorname{tf}$ for removing the scalar part in the relevant dimension. Set
$$
 V=-\operatorname{tf}(Z)/d=(2-\delta d^2)J-(3-d^2/2)dJ'/\sqrt6,
\quad
 W=\tfrac12\big[(B(R-2)-c/3)J-Bd J'/\sqrt6\big].
$$
Cayley–Hamilton gives the formula for $V$ and $\tau=3+d^2(-6\delta+d^2/4)$, $\det Y=1+d^2(-1/2+\delta)$. The adjugate identity (7) of the [equal-strength proof](../qutrit-adjugate-general/Result.md) yields
$$
 \langle f\rangle\le d^2 E^2/4-
 \tfrac92 r^2(\tau/3-2d\|V\|_F/\sqrt6). \tag{4}
$$
Indeed the positive matrix in that identity is a weighted sum of squares of unit traceless Hermitians, with total weight $r^2$. Each such square has traceless norm $1/\sqrt6$. Finally
$$
 f-c(L-3)/3=(\tau/3)s_0+e^2+d\,G,\qquad
 G=\operatorname{tr}(V\operatorname{adj}S)+2\operatorname{tr}(WS). \tag{5}
$$
The next step controls the variance of $G$.

## 4. A covariance bound on the space of traceless matrices

All operator norms on this real space use the Frobenius metric. Put $\mathcal L_H(A)=\operatorname{tf}(HA+AH)$ for traceless Hermitian $H$. Then
$$
 \operatorname{Tr}\mathcal L_H=0,\quad
 \operatorname{Tr}\mathcal L_H^2=\tfrac{10}{3}\|H\|_F^2,\quad
 \|\mathcal L_H\|_{\rm op}=\sqrt{2/3}\|H\|_F .
$$
In an eigenbasis of $H$, the six off-diagonal directions have eigenvalues minus the three eigenvalues of $H$, each twice. The traceless diagonal plane has trace zero and squared trace moment $4\|H\|_F^2/3$, by compressing twice the diagonal multiplication to the sum-zero plane.

The real operator $\mathcal D$ is orthogonal to the identity and to all $\mathcal L_H$ since $\mathbb E(P_i-I/3)^2=2I/9$. Project the rank-one real operator $A\mapsto J_0\langle J_0,A\rangle_F$ for a traceless unit Hermitian $J_0$ away from those spaces. The squared norm removed is $1/8+4\|\operatorname{tf}(J_0^2)\|_F^2/(10/3)=1/8+1/5$. Hence
$$
 \|\mathcal D\|_{\rm op}\le o=\sqrt{27/40}\,r . \tag{6}
$$
Also $\operatorname{Tr}(\mathcal D\mathcal L_H^2)=2\langle H,\mathcal D H\rangle_F/3$. To see this take a real orthonormal eigenbasis $F_a$ of $\mathcal D$ with eigenvalues $\epsilon_a$. We have $\sum\epsilon_aF_a^2=0$. Further,
$\sum\epsilon_a\operatorname{tr}(HF_aHF_a)=\langle H,\mathcal D H\rangle_F$.
For the covariance part, expand $\mathbb E\operatorname{tr}(H(P_i-I/3)H(P_i-I/3))=\langle H,\mathcal C H\rangle_F-\|H\|_F^2/9$. For the identity part use $\sum F_a H F_a=-H/3$, by completeness. Expanding $\sum\epsilon_a\|\mathcal L_H(F_a)\|_F^2$ now proves the identity.

## 5. The pair kernel

In this section lower-case $\mathbb E$ subscripts indicate ordinary independent draws. Define
$$
 G_i=-(V-W)-\operatorname{tr}(P_i(V-W))I+P_i V+V P_i,
 \qquad g_{ij}=\operatorname{tr}(G_i P_j).
$$
The pair adjugate formula gives $g_{ij}=\operatorname{tr}(V\operatorname{adj}(P_i+P_j))+\operatorname{tr}(W(P_i+P_j))$, symmetric, and $G$ in (5) is the sum of $g_{ij}$ on the three pairs.

Set $A=\|V\|_F$, $w=\|W\|_F$, $M_0=\|V-W\|_F$, $T=\|V-3W\|_F$, $H_0=\|3V-7W\|_F$, $a_+=\min(1/3,1/12+o)$ and $a_-=(1/12-o)_+$. The covariance is at most $I/3$ by the frame equation and scalar Cauchy. Splitting $G_i$ along $P_i$ and its plane gives
$$
 \mathbb E_i\operatorname{tr}G_i^2\le E_2=(1/3+a_+)(M_0^2+2w^2),\qquad
 \mathbb E_i(\operatorname{tr}G_i)^2\le a_+ T^2 .
$$
Indeed the plane block has the same squared norm as the compression of $V-W$, the top entry is $2\operatorname{tr}(P_iW)$, and the off-diagonal block is $(I-P_i)W P_i$. In particular $\mathbb E_{ij} g_{ij}^2\le g_2$ where
$$
 g_2=(E_2+a_+T^2)/12+
 \min\{o E_2,\ o(T^2/9+A^2/18)+2r^2 A^2/3\}.
$$
For the second alternative use $\operatorname{tf}(G_i)=W-V/3+\mathcal L_V(P_i-I/3)$. The correction from $\mathcal D$ after averaging over $i$ is exactly
$$
 \langle W-V/3,\mathcal D(W-V/3)\rangle_F
 +\langle V,\mathcal D V\rangle_F/18+
 \operatorname{Tr}(\mathcal D\mathcal L_V\mathcal D\mathcal L_V),
$$
by Section 4. Bound the last term by $r^2\|\mathcal L_V\|_{\rm op}^2$.

Let $Q_i=I-P_i$, $D_i=\mathbb E_j g_{ij}Q_iP_jQ_i$. Conditional independence and the determinant of two vectors in a plane give the identity
$$
 \langle G^2\rangle=\tfrac92\mathbb E_{ij}(1-x_{ij})g_{ij}^2
 +27\mathbb E_i\{(\operatorname{tr}D_i)^2/2-\|\operatorname{tf}D_i\|_F^2\},\quad
 x_{ij}=\operatorname{tr}(P_iP_j).
$$
For example a cross term at label $i$ before normalizing is $(\operatorname{tr}D_i)^2-\operatorname{tr}D_i^2$.

The full second moment map on $G_i$ is $(G_i+\operatorname{tr}(G_i)I)/12+\mathcal D(\operatorname{tf}G_i)$. Compress to the plane. The first term contributes $-\operatorname{tr}(P_i(3V-7W))/12$ to the trace and $-\operatorname{tf}(Q_i(V-W)Q_i)/12$ to the plane traceless part. The other term has traceless three-dimensional output, so its plane trace has magnitude at most $\sqrt{2/3}$ times its norm. Triangle inequalities in mean square give
$$
 \mathbb E_i(\operatorname{tr}D_i)^2\le m=(H_0\sqrt{a_+}/12+\sqrt{2/3}\,o\sqrt{E_2})^2 ,
$$
$$
 \mathbb E_i\|\operatorname{tf}D_i\|_F^2\ge
 n=(M_0\sqrt{1/3+a_-/2}/12-o\sqrt{E_2})_+^2 .
$$
The latter uses $\mathbb E\|\operatorname{tf}(Q_i H Q_i)\|_F^2=\|H\|_F^2/3+\langle H,\mathcal C H\rangle_F/2$ for traceless $H$.

Lastly $|g_{ij}|\le g_*=\sqrt{2/3}(A+2w)$ since the pair adjugate has trace $1-x_{ij}$. Equal labels contribute at least $1/16$ to $\mathbb E(x_{ij}-1/4)^2=1/16+r^2$ by the nine-label bound. Cauchy on the other pairs gives
$$
 \langle G^2\rangle\le \sigma=
 \tfrac92\min(g_2,3g_2/4+g_*\sqrt{g_2}r)+27m/2-27n . \tag{7}
$$

## 6. Strict comparison

Write $R_0=3q,\ B_0=3(R_0-1)/2,\ c_0=B_0^2-9/4$. The identity $72v^3-36v^2-18v+1=0$ gives $9R_0/2=c_0^2$. To divide out the scalar equality, use
$$
 u=-1/2+\delta,\quad b=(3g-1)/2,\quad c_u=b(B+B_0)+3(6\delta-d^2/4)/4,
$$
$$
 P=\frac{(9/2)R(\det Y)^2-c^2}{d^2}
 =\tfrac92(g+R(2u+d^2 u^2))-(c+c_0)c_u .
$$
Define $K=9c(\tau/3-2dA/\sqrt6)+108R(\det Y)^2(b_M+b_N)$. Using (3)–(7), $L\ge3(1-t)$, and the triangle inequality in mean square, (2) would imply
$$
 (1-t)(P-cE^2/2+K z^2)
 \le \left(\sqrt{\sigma}+\sqrt6\,d E^2/2+\sqrt{S_*}\,(\tau/3) z\right)^2,\quad z=r/d .
$$
The $e^2$ term uses $\sqrt{\langle e^4\rangle}\le\max |e|\sqrt{\langle e^2\rangle}$. The verifier proves the strict reverse over $0<d\le1/5$, $0\le r\le\sqrt{1/6}$ and $-1\le p\le1$.

All interval endpoints use integers divided by $10^{19}$ with outward rounding. The largest cubic root is isolated between the decimals printed in the source. Matrix norms reduce to $\|aJ+bJ'\|_F^2=a^2+2pab+b^2$. For each box use a lower quadratic $A_0+B_1 z^2-2K_1 z$, checking $B_1>0$. Evaluate it at the vertex if necessary, or at the nearer endpoint for $z$ in the interval induced by $r,d$. A zero lower endpoint of $d$ leaves the upper endpoint of $z$ unrestricted. This proves strictness and completes the theorem.

## Diagnostics and a failed average

A tempting simplification is to average the polar score with a single power of the determinant. It fails **exactly** for the SIC on cyclic shifts of $(0,1,-e^{i\pi/9}\omega^j)/\sqrt2$ with equal probabilities, where $\omega$ is a cube root of unity, $\omega\ne1$. Set $Y=I$. The opposite overlaps are all $1/4$ on distinct triples. Independent triples include determinants $1/8$ and $1/2$ (one ray of each shift), so $D$ is nonconstant under determinant weighting. But $\langle D\rangle=3/8$ by the design identity. Writing $U=(\operatorname{tr}\sqrt S)^2$, the singular-value equation becomes $\sqrt D=\sqrt U(U-6)/8$. Its right side is strictly increasing and strictly convex for $U\ge6$. Thus $\langle U\rangle<U_H=9q$, although some triple strictly clears $U_H$. This gives the failure for the polar score since all three amplitudes are equal within each independent triple. The squared necessary test and exact division avoid this loss.

[audit.py](audit.py) checks identities and inequalities on 600 frames, including general complex perturbations and examples with repeated eigenvalues ([log](audit.log)). These are floating-point diagnostics. [scout.py](scout.py) and [common.py](common.py) compare several averages on sampled frames ([first log](scout.log), [second log](common.log)). The sample with the largest mean is not a universal bound. The first two columns are algebraic tests before averaging, the next two are determinant and squared-determinant averages of polar lower bounds, and the last uses the best individual triple. [full3.py](full3.py) shows an earlier estimate before (6) ([log](float.log)).

~~~sh
python scout.py
python common.py
python full3.py
python audit.py
~~~
