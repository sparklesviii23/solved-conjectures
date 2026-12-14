# Sharp qutrit threshold for all equal-strength rank-one score witnesses

**Theorem.** Let $V_i$ be a nonempty finite collection of rank-one orthogonal projections on $\mathbb C^3$. Let $B_+$ and $B_-$ be the maximum and minimum of
$$
 \sum_{j=1}^3 \operatorname{tr}(V_{i(j)}R_j)
$$
over orthonormal bases of projections $R_j$ with arbitrary labels, allowing repetitions. Let $T_+$ and $T_-$ be the corresponding extrema of $\sum_i\operatorname{tr}(V_i E_i)$ over all POVMs. Then
$$
 B_+\ \ge\ 1+v_H(T_+-1),\qquad
 B_-\ \le\ 1+v_H(T_--1),\qquad
 v_H=(1+4\cos(\pi/9))/6.
$$
For the maximum with $T_+>1$, equality holds precisely for the Hesse SIC up to unitary, relabelling and duplicates. For the minimum, or for the maximum with a nonscalar optimal upper bound matrix, one may replace $v_H$ by $v=1587/2000=0.7935$.

**Scope for N22.** The extrema of the same scores after depolarization at $u$ are $1+u(T_\pm-1)$ because each score projector has trace one. Hence no separating witness of the form $W_i=W_0+\lambda V_i$ with common Hermitian $W_0$ and common real $\lambda$ can refute the Hesse threshold. The projectors need not resolve the identity and the optimal dual matrix can have three different eigenvalues. Different strengths per label, arbitrary individual offsets and general mixed score operators are outside this theorem. The unrestricted conjecture remains open.

The proof below is analytic except for a three-variable rational interval check. Run [verify.py](verify.py) under standard Python 3.10+ without optimization.

~~~sh
python3 -IS verify.py
~~~

[Exact log](verify.log) · 28,565 terminal boxes · depth at most 29. This extends the [two-eigenvalue theorem](../qutrit-adjugate-scores/Result.md), which gives the stronger constant 0.795 on its class.

## 1. Contact rays and a sign common to the two tests

By semidefinite duality $T_+$ is the minimum trace of $Y\succeq V_i$ for all $i$, and $T_-$ is the maximum trace of $Y\preceq V_i$ for all $i$. Strict feasibility on both sides gives optimal primal and dual matrices. For the moment take $Y$ invertible and nonscalar, with $0<T=\operatorname{tr}Y$. In the minimum-score case $Y$ has one positive and two negative eigenvalues since it is nonpositive on every $V_i^\perp$.

Complementary slackness and the rank-one update imply that each nonzero effect of an optimal POVM is proportional to a ray $P_i=[u_i]=u_i u_i^*$ with $(Y-V_i)u_i=0$. Thus $V_i=YP_iY/\operatorname{tr}(YP_i)$, and $\operatorname{tr}(YP_i)>0$. Set $\sigma=Y/T$ and $l_i=\operatorname{tr}(\sigma P_i)$. Taking the trace of this formula for $V_i$ and averaging over the resolving rays gives
$$
 \sum_i p_i P_i=I/3,\quad
 f=\operatorname{tr}\sigma^2=1/T,\quad
 \operatorname{tr}(\sigma^2 P_i)=f l_i,\quad
 V_i=\sigma P_i\sigma/(f l_i). \tag{1}
$$
The probabilities are the traces of the effects divided by three. We have $f<1$ for positive definite $Y$ and $f>1$ for the indefinite case. The nonzero traceless matrix $\sigma^2-f\sigma$ is orthogonal to every active projector. Passing to a vertex of the weight polytope retains at most eight active labels.

Now set
$$
 s=(1-f)/2,\qquad H=\operatorname{adj}(\sigma)/s,\qquad
 n=\operatorname{tr}H^2,\qquad x=\sqrt{6n-2}.
$$
The adjugate identity $\operatorname{adj}\sigma=\sigma^2-\sigma+sI$ gives
$$
 \operatorname{tr}H=1,\quad \operatorname{tr}(HP_i)=1-2l_i,\quad
 1-n=2\det(\sigma)/s^2>0,\quad 0\le x\le2. \tag{2}
$$
Here $e_2(\operatorname{adj}\sigma)=\det(\sigma)\operatorname{tr}\sigma$, where $e_2$ is the second elementary symmetric function. In particular we use $H^2$ even when $H$ is indefinite.

We also have $f\ge(1+n)/4$. This is automatic for $f\ge1/2$. Otherwise it is equivalent to $\det\sigma\ge(1-2f)s^2$. At fixed trace one and purity $f<1/2$ all eigenvalues stay positive, and the least product occurs at eigenvalues $(1-2r,1+r,1+r)/3$ with $r=\sqrt{(3f-1)/2}$. Indeed the multiplier equations for the sum of logarithms put all three eigenvalues among the roots of a common quadratic, and the other sign of $r$ yields a larger product. The difference in the claimed inequality there is $(1+r)^2(1-2r)r^2(3-2r)/27\ge0$.

Draw three independent slots from $p$. Let
$$
 S=P_i+P_j+P_k,\quad D=\det S,\quad L=\operatorname{tr}(\sigma S),\quad
 F=\operatorname{tr}(H^2\operatorname{adj}S),\quad R=v+(1-v)f.
$$
A sufficient test in **either** case is
$$
 F+(1-n)\sqrt{R L D}\ge v^2 L^2 . \tag{3}
$$
To see this put $C=\sigma S\sigma$. Its trace is $fL$, its second elementary symmetric function is $s^2 F$, and its determinant is $(\det\sigma)^2 D$. Equation (3) says
$$
 e_2(C)+2\sqrt{RL\det C}\ge(RL-fL)^2/4.
$$
Write the eigenvalues of $C$ in decreasing order. For $f<1$ use the polar basis of the three columns $\sigma u_i$. Weighted Cauchy with denominators $l_i$ gives a score at least $(\operatorname{tr}\sqrt C)^2/(fL)$. For $f>1$ use the [three-state exclusion lemma](../qutrit-pure-triple-sharp/Result.md) with prices one and probabilities $l_i/L$ on the selected slots. Their mixture of $V_i$ is $C/(fL)$, so there is a basis with score at most
$$
 [\sqrt{\lambda_1(C)}-\sqrt{\lambda_2(C)}-\sqrt{\lambda_3(C)}]_+^2/(fL).
$$
For each nonzero numerator the displayed test is an equality with $RL$ replaced by that numerator. In the first case $RL>fL$ and the function $((z-fL)^2/4-e_2(C))/\sqrt z$ is increasing for $z\ge fL$. In the second case $RL<fL$ and the left and right sides of the test are respectively increasing and decreasing on $[0,fL]$. A zero numerator in the second case already suffices. Thus (3) gives the desired comparison with $R/f=1+v(T-1)$.

## 2. A stronger volume moment for eight active labels

Let $\langle X\rangle=\mathbb E(DX)/\mathbb E D$. The frame identity gives $\mathbb E D=2/9$ and $\mathbb E[D\mid i,j]=(1-\operatorname{tr}(P_iP_j))/3$. Write
$$
 \nu=\mathbb E(\operatorname{tr}(P_iP_j))^2-1/6,\qquad z=\langle D\rangle .
$$
We prove
$$
 5/486\le\nu\le1/6,\qquad
 z\ge \max\{931/2376,\ 3/8+(45/2)\nu^2\}. \tag{4}
$$
In the eigenbasis of $\sigma$, (1) confines the diagonals to a line. Write $\operatorname{diag} P_i=\mathbf1/3+t_i w$ with real unit $w\perp\mathbf1$, $\mathbb E t_i=0$ and $q=\mathbb E t_i^2$. The population covariance of the traceless projectors is bounded by $I/3$ since $(\operatorname{tr} P_i A)^2\le\operatorname{tr}(P_i A^2)$. In particular $0\le q\le1/3$.

Use $M=\mathbb E(P_i\otimes P_i)$ on the symmetric square and $N(A)=\mathbb E(P_i\operatorname{tr}(P_i A))$ on the Hermitian space. Both have trace one and squared norm $u=1/6+\nu$. In the symmetric eigenbasis the six diagonal entries of $M$ are
$$
 1/9+q w_j^2,\qquad 2/9-q+2q w_j^2\quad (j=1,2,3).
$$
Indeed $w_k w_l=w_j^2-1/2$ for distinct indices. Since $\sum w_j^4=1/2$, the sum of their squares proves $\nu\ge1/54-2q/9+3q^2/2\ge5/486$. The upper bound follows from squared overlaps being at most one.

Expanding the Gram determinant as in the [sharp polar proof](../qutrit-sharp-polar/Result.md) gives
$$
 \mathbb E D^2=2(\operatorname{tr}M^3+\operatorname{tr}N^3)-1/18-\nu,\qquad
 \operatorname{tr}N^3\ge 1/27+3(1/18+\nu)^2/2.
$$
The second bound removes the eigenvector $I$ before using Cauchy. Using $\operatorname{tr}M^3\ge u^2$ already gives the second lower bound on $z$ in (4).

For the first bound put $b=29/198$ and $g(d)=d(d-b)_+^2$ on the nonnegative axis. Then
$$
 \operatorname{tr}M^3-u^2
 =\sum_\lambda\lambda(\lambda-b)^2-(u-b)^2
 \ge 2g(2/9)-(u-b)^2 . \tag{5}
$$
Here is the detail behind the factor two. Jensen in the eigenbasis gives $\operatorname{tr}g(M)\ge\sum_j g(M_{jj})$. Retain the three mixed-coordinate entries. For $\phi(r)=g(2/9-q+2qr)$ extend $g$ by zero to negative arguments. Its second derivative is nondecreasing. The quadratic matching $\phi$ at $0,1/2$ and matching its derivative at $1/2$ minorizes $\phi$ on $r\ge0$. Indeed the tangent-line remainder divided by $(r-1/2)^2$ is the integral of $(1-t)\phi''(1/2+t(r-1/2))$ from 0 to 1, nondecreasing even across the join. The three numbers $w_j^2$ have the same first two power sums as $(0,1/2,1/2)$. Summing this minorant yields at least $2g(2/9)$. This proves (5).

Combining the bounds on the cubic moments gives
$$
 z\ge 3/8+(45/2)\nu^2+4(2/9-b)^2-9(1/6+\nu-b)^2\ge931/2376
$$
by minimizing at $\nu=4/297$.

For $\mu=\langle\sqrt D\rangle$ put $t=291/500$ and $c=(1+t/2)/(1+t)^2$. Subtracting the tangent line to $d^{3/2}$ at $t^2$ leaves $(d-t^2)^2(\sqrt d+t/2)/(\sqrt d+t)^2\ge c(d-t^2)^2$ on $[0,1]$. The constant term of this quadratic lower bound is negative. Apply it only on triples of distinct labels, whose probability is at most $21/32$ by the elementary symmetric mean inequality on eight weights. On repeated draws $D=0$. Hence
$$
 \mu\ge m(z)=a+c z,\qquad
 a=3t/2-2ct^2+(ct^4-t^3/2)(189/64). \tag{6}
$$

## 3. Two lower bounds on the adjugate

Let $\mathcal C$ be the restriction of $N$ to traceless Hermitians. Choose an orthonormal eigenbasis $E_k$ for it with eigenvalues $c_k$. Then
$$
 \sum E_k^2=8I/3,\quad\sum c_k E_k^2=2I/9,\quad
 W=\sum(c_k-1/12)^2 E_k^2,\quad\operatorname{tr}W=\nu .
$$
The first identity is the completeness relation on traceless Hermitians, or follows by unitary invariance and trace. The second follows by expanding $\mathbb E(P_i-I/3)^2$. For the last use $\sum c_k=2/3,\ \sum c_k^2=1/18+\nu$.

The average adjugate obeys
$$
 \langle\operatorname{adj} S\rangle=3I/4+(9/2)(\nu I-2W). \tag{7}
$$
In detail, for $P=P_i,Q=P_j$ and $d=\operatorname{tr}PQ$ the pair adjugate is $(1-d)I-P-Q+PQ+QP$. Its ordinary mean is $2I/9$. Expanding in $E_k$ gives $\mathbb E(dPQ)=I/27+\sum c_k^2 E_k^2$. Therefore the mean of $d$ times the pair adjugate is $I/18-\nu I+2W$. The adjugate of $S$ sums the three pair adjugates since the single-ray adjugates vanish. Conditioning on each pair gives (7).

Put $\delta=n-1/3=x^2/6$. A traceless Hermitian $J$ of size three satisfies $\operatorname{tr}J^4=(\operatorname{tr}J^2)^2/2$. Consequently the traceless part of $J^2$ has Hilbert–Schmidt norm $\operatorname{tr}J^2/\sqrt6$. Expanding $H^2$ around $I/3$, Cauchy gives
$$
 \operatorname{tr}(H^2 E_k^2)
 \le n/3+(2/3)\sqrt{\delta/6}+\delta/6.
$$
Insert this into (7) to obtain the first bound
$$
 \langle F\rangle\ge 3n/4+(1/2-x)\nu . \tag{8}
$$

For the second bound take a coordinate vector $e$ in the eigenbasis of $\sigma$. Split the traceless space into the direction $J=\sqrt{3/2}([e]-I/3)$, the three traceless Hermitians supported on $e^\perp$ with orthonormal basis $G_1,G_2,G_3$, and the four off-diagonal directions between the two spaces. For a traceless unit Hermitian $E$,
$$
 2e^*E^2e-1=\tfrac13\langle E,J\rangle_{\rm HS}^2-\sum_j\langle E,G_j\rangle_{\rm HS}^2 .
$$
Indeed the off-diagonal contribution cancels. Set $c_e=\langle J,\mathcal C J\rangle_{\rm HS}=(3/2)q w_e^2\le q$ and $\mathcal D=\mathcal C-I/12$. Applying the decomposition to $E_k$ yields
$$
 2e^*We-\nu=\|\mathcal D J\|^2/3-\sum_j\|\mathcal D G_j\|^2.
$$
Since $0\preceq\mathcal C\preceq I/3$, the first term is at most $c_e/18+1/432$. Also
$$
 \sum_j\langle G_j,\mathcal C G_j\rangle_{\rm HS}
 =\tfrac12\mathbb E(1-e^*P_i e)^2=2/9+c_e/3.
$$
The equality follows from the squared norm of the traceless part of a rank-one compression on a plane. Cauchy therefore bounds the subtracted term below by $(c_e-1/12)^2/27$. The resulting upper bound is increasing up to $c_e=1/3$. Replace $c_e$ by $q$, multiply by the corresponding nonnegative diagonal of $H^2$, and sum in (7). With $y=|6q-1|$ this gives
$$
 \langle F\rangle\ge n(151-8y+y^2)/216. \tag{9}
$$
Replacing $6q-1$ by its absolute value can only weaken this lower bound.

## 4. Fluctuations of the trace

By (2), $l_i=1/3-\beta t_i/2$ where $\beta$ is the scalar product of $w$ with the diagonal of $H$, so $\beta^2\le\delta$. Conditioning on one or two of the three slots gives $\langle L\rangle=1$ and
$$
 \langle(L-1)^2\rangle
 =\tfrac{\beta^2}4(3q-9\|\mathbb E(t_i P_i)\|_{\rm HS}^2)
 \le\tfrac{\delta}4(3q-9q^2)
 =\frac{x^2(1-y^2)}{96}=:V.
$$
The norm inequality uses just the diagonal $qw$. Since $L\ge0$, we have $\sqrt L\ge1+(L-1)/2-(L-1)^2/2$. Multiply by $\sqrt D\le1$, use Cauchy on the centered product, then (6), to get
$$
 \langle\sqrt{LD}\rangle\ge
 m(z)-\tfrac12\sqrt{V(z-m(z)^2)}-V/2=:E(z,V). \tag{10}
$$
For fixed $z$ the lower estimate increases with the value used for $\mu$. The final expression increases with $z$ on $[931/2376,1]$. Indeed $0<2c(a+c)<1$, so $z-m(z)^2$ is increasing and exceeds $1/50$, while $c-\sqrt{V}/(4\sqrt{1/50})>0$ for $V\le1/24$. Thus in (10) one may use the lower bound on $z$ from (4). The result is decreasing in $V$ and positive.

## 5. Final comparison

Take $n=(2+x^2)/6$, $V=x^2(1-y^2)/96$ and $z_*=\max(931/2376,3/8+(45/2)\nu^2)$. Equations (8)–(10) and $f\ge(1+n)/4$ show that the weighted mean of left minus right in (3) is at least
$$
 \max\{3n/4+(1/2-x)\nu,\ n(151-8y+y^2)/216\}
 +(1-n)\sqrt{v+(1-v)(1+n)/4}\,E(z_*,V)-v^2(1+V).
$$
[verify.py](verify.py) certifies strict positivity on the entire product $[0,2]\times[0,1]\times[5/486,1/6]$ for $(x,y,\nu)$. Each box takes the largest $V$, smallest $z_*$ and smallest positive square-root prefactor there, using integer square roots rounded outwards at 48 binary places. Call the resulting lower bound for the product excluding $1-n$ by the letter $p$. It bounds each term $kn+(1-n)p$ below by the smaller endpoint value of $p+(k-p)n$. For $(1/2-x)\nu$ it uses the largest $x$ and the appropriate endpoint of $\nu$. For (9) it uses the largest $y$. Each unresolved box splits exactly in half. The proof checks all terminal boxes with rational arithmetic, so there is an independent triple that wins (3).

## 6. Boundary cases and equality

For the maximizing problem, if $Y$ is singular all score rays lie in its range. In one dimension the claim is immediate. On a two-dimensional range the qubit visibility $\sqrt{2/3}$ suffices. For completeness write $V_i=(I+r_i\cdot\sigma_{\rm P})/2$ with unit Bloch vectors and the Pauli matrices. The optimum is $1+\rho$, with $\rho$ the smallest enclosing radius of the $r_i$, by writing the majorant in the same coordinates. A projective pair scores $1+\operatorname{diam}\{r_i\}/2$. The center of a smallest ball lies in the convex hull of at most four contact points. Squaring a zero barycenter of their unit displacements gives a pair with inner product at most $-1/3$, so the diameter is at least $\sqrt{8/3}\rho$. Extend by the perpendicular line.

For the minimizing problem $T_-\ge0$. If it is positive, $Y$ has a positive eigenvalue and at most one. A nonzero kernel vector would have to be orthogonal to every score ray. Otherwise a combination of that vector with a positive eigenvector could lie perpendicular to some score ray while having positive quadratic form. If every score ray is orthogonal to this kernel vector, compressing to their span could in principle leave a two-dimensional problem. We handle this possibility directly below.

In fact if a common perpendicular subspace is present, choose optimal lower bounds supported on the score span by compression. In dimension two the dual minimum is $1-\rho$ and the projective pair has minimum $1-\operatorname{diam}/2$ by the preceding Bloch argument with the opposite signs. The perpendicular line costs zero. Thus when the score span has dimension three, positive trace forces $Y$ to be invertible. If $T_-=0$, a POVM excludes the rays perfectly. The [minimum-purity argument](../qutrit-pure-triple-sharp/Result.md) and [sharp pure-cost theorem](../qutrit-pure-opposite/Result.md) imply $B_-\le1-2\sqrt2/3<1-v$. The one-dimensional score span gives $T_-=B_-=1$.

It remains to consider a scalar optimal upper bound. Necessarily $Y=I$ and $T_+=3$. Complementary slackness implies $I/3$ is in the convex hull of the score rays. The [sharp polar theorem](../qutrit-sharp-polar/Result.md) on any vertex support gives $B_+\ge1+2v_H$, with equality possible only for a Hesse support. This support cannot coexist with an additional distinct score in an equality example. Indeed the nine Hesse projectors form a real basis. Expand the extra projector as $\sum b_j P_j$ with $\sum b_j=1$. Put weight $\epsilon$ on it and $1/9-\epsilon b_j$ on the old projectors, increasing $\epsilon$ until the first old weight vanishes. At most nine labels remain. Equality in the sharp polar theorem forces exactly nine positive weights, all $1/9$. Hence the extra projector coincides with the single omitted one. Conversely the Hesse equality computation gives $B_+=1+2v_H$, unchanged by duplicates. For $T_+>1$ all other cases give a strict improvement because $v>v_H$.

## Diagnostics

The initial floating bound without (9) had a large negative margin for nearly rank-one adjugates ([log](probe.log)). A coarse cap removed that obstruction but left a small negative region ([log](cap.log)). The improved determinant bound and the use of the diagonal line variance remove the remaining deficit ([log](q3.log)). [audit.py](audit.py) compares the matrix identities by direct summation over 186 positive-spectrum and 70 indefinite examples ([floating log](audit.log)). These are diagnostics, independent of the exact box proof.

~~~sh
python probe.py
python cap.py
python q3.py
python audit.py
~~~
