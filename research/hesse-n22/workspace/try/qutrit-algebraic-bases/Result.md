# Polynomial upper bounds for the true polar and anchored bases

**Exact result.** For every triple of unit columns in $\mathbb C^3$, there are explicit polynomial matrices which majorize the three assigned polar losses after a common positive scaling. The construction also works for the anchored Löwdin basis of the two unnormalized projected columns. At an independent Hesse triple the bounds are equalities. On the region $\det(V^*V)\ge1/6$, four steps give normalized operator error at most $3/1073741824$ per column. There is no lower determinant assumption for validity.

**Scope.** These bounds avoid imposing polynomial balance equations on three approximating effects. They do not prove N22. Even ideal use of these two types of bases alone fails on an [extreme six-contact example](../qutrit-six-offplane/Result.md). An alternate low-degree algebraic representation was tested in the six-contact relaxation. Those searches did not give positive margins.

## A matrix inequality

Use $E_i=e_ie_i^*$ for the coordinate projections and $\alpha=(1-v)/3$. Let $Y$ be any square complex matrix and $U$ a unitary polar factor, with arbitrary polar completion if needed. Set $W_0=Y,d_0=1$, and iterate
$$
 B_m=d_m^2 I+W_m^* W_m,\qquad
 d_{m+1}=\det B_m,\qquad
 W_{m+1}=2d_m W_m\operatorname{adj} B_m .
$$
Each $d_m$ is positive. Each entry is polynomial in the real and imaginary parts of $Y$. The normalized matrices $F_m=W_m/d_m$ keep the same polar factor, since the singular values update by $s\mapsto2s/(1+s^2)$. In particular $0\le s_m\le1$ for $m\ge1$ and
$$
 \frac{1-s_m}{1+s_m}=\left(\frac{1-s_0}{1+s_0}\right)^{2^m}.
$$
For any $m\ge1$ write $d=d_m,W=W_m,F=W/d,w_i=W e_i$ and put
$$
 S=d^2 I-WW^*,\qquad \epsilon_i=d^2-\|w_i\|^2,\qquad
 M_i=w_iw_i^*+S+\epsilon_i I-\alpha d^2 I .
$$
Then $S\succeq0,\epsilon_i\ge0$ and
$$
 M_i\succeq d^2(UE_iU^*-\alpha I).
$$
Indeed $F=U(I-H)$ with $0\preceq H\preceq I$. The difference between the true and approximate projections is
$$
 UE_iU^*-F E_iF^*=U(E_iH+HE_i-HE_iH)U^*.
$$
For every vector $x$, Cauchy–Schwarz gives
$2\operatorname{Re}(\overline{x_i}(Hx)_i)\le |x_i|^2 H_{ii}+x^*Hx$. Use $UHU^*\preceq S/d^2$ and $H_{ii}\le\epsilon_i/d^2$. The inequality survives compression by $Q_i=I-P_i$ and contraction against any positive cost supported on $Q_i$.

The operator norm of the excess after division by $d^2$ is at most $6(1-\min s_m)$. The rank-one difference has norm at most $2\|U-F\|$, and each of the two correction terms has norm at most $1-(\min s_m)^2$. When all initial singular values lie in $[3/5,5/3]$, the excess is therefore at most $12(1/4)^{2^m}$. For a unitary initial matrix the excess is zero.

## Preconditioning the two bases

Let $V=[v_0,v_1,v_2]$ have unit columns, $P_i=v_iv_i^*$, $B=VV^*$, $D=\det B$, $x_{ij}=\operatorname{tr}(P_iP_j)$ and $K=3-x_{01}-x_{02}-x_{12}$. For singular values $a,b,c$ of $V$ put
$$
 p=a+b+c,\quad q=ab+bc+ca=(p^2-3)/2,\quad r=abc=\sqrt D,\quad g=pr .
$$
Then $q^2=K+2g$ and $g^2=D(3+2q)$ by expanding. The reference constants at an independent Hesse triple are
$$
 K_*=9/4,\quad D_*=3/8,\quad p_*=\sqrt{4+4\cos(\pi/9)},\quad
 q_*=(p_*^2-3)/2,\quad r_*=\sqrt{3/8},\quad
 h_*=p_*q_*-r_*,\quad t_*=\sqrt{3/2+2r_*}.
$$
Here $x_{ij}=1/4$ and the real part of the cyclic overlap product is $1/16$, which gives $D_*$. The constants satisfy $q_*^2-K_*=2p_*r_*$ by the triple-angle identity and positivity. The equation $q^2-K-2r\sqrt{3+2q}=0$ is strictly convex in $q\ge0$ and starts negative at these reference parameters, so has exactly one positive root.

**Polar basis.** Use
$$
 Y=\frac{(3+q_*)I-B+(p_*/r_*)\operatorname{adj} B}{h_*}\ V .
$$
Its left multiplier is positive definite and commutes with $B$. Therefore $Y$ has exactly the polar factors of $V$, including the freedom of completion at deficient rank. At the reference the multiplier is $B^{-1/2}$. Indeed for $r>0$
$$
 B^{-1/2}=\frac{(3+q)I-B+(p/r)\operatorname{adj} B}{pq-r}.
$$
On an eigenvector with eigenvalue $a^2$, multiply the numerator by $a$ and expand $a(3+q-a^2)+pbc=pq-r$.

**Anchored basis.** Keep $v_0$ and take the polar factor in its orthogonal plane of the projected pair $Qv_1,Qv_2$, where $Q=I-P_0$. Write $B'=Q(P_1+P_2)Q$, $V'=[v_0,Qv_1,Qv_2]$. Use
$$
 Y'=\left(P_0+\frac{Q+((\operatorname{tr} B')Q-B')/r_*}{t_*}\right)V'.
$$
The positivity and commutation argument applies to $V'$. On the plane the product of the eigenvalues of $B'$ is $D$ by orthogonal projection along $v_0$. At an independent Hesse triple their sum is $3/2$. For positive plane eigenvalues $\lambda,\lambda'$ the identity
$\sqrt\lambda(1+\lambda'/\sqrt{\lambda\lambda'})=\sqrt{\lambda+\lambda'+2\sqrt{\lambda\lambda'}}$
proves exactness there.

## Uniform error on $D\ge1/6$

For the polar matrix, at a positive eigenvalue $\lambda$ of $B$ the singular value of $Y$ is
$$
 \frac{\sqrt\lambda(3+q_*-\lambda)+(p_*/r_*)D/\sqrt\lambda}{h_*}.
$$
For $\lambda\le1$ the numerator is at least $2\sqrt{(2+q_*)p_*/(6r_*)}$ by AM–GM. For $1\le\lambda\le3$ the first term is concave, so its minimum is at an endpoint. For the upper bound use $D/\lambda\le (3-\lambda)^2/4$. The maxima on $[0,3]$ of $\sqrt\lambda(3+q_*-\lambda)$ and $\sqrt\lambda(3-\lambda)^2/4$ are $2((3+q_*)/3)^{3/2}$ and $\sqrt{3/5}\,(36/25)$, respectively.

For the projected pair, $\lambda+\lambda'\le2$ and $\lambda\lambda'=D$. The numerator $\sqrt\lambda(1+\lambda'/r_*)$ is at least $2\sqrt{1/(6r_*)}$ and at most $2((2+r_*)/3)^{3/2}/r_*$. The latter follows by maximizing $\sqrt\lambda(2+r_*-\lambda)/r_*$. Divide by $t_*$. The anchor has singular value one.

The [rational comparisons](bounds.py) put both ranges in $[3/5,5/3]$. They use $8z^3-6z-1=0$ on $1/2<z<1$ for $z=\cos(\pi/9)$. The region includes at least one triple of any resolving frame. For three independent draws with mean projector $I/3$, multilinearity of the determinant in the three rank-one contributions (or the Gram determinant expansion) gives $\mathbb E D=2/9$.

## A lower-degree algebraic implementation

Direct polynomial iteration grows rapidly in degree. The six-contact experiment [lift.py](lift.py) represents exact scaled losses by adjoining two scalars, with products reduced using $q^2=K+2g,\ g^2=D(3+2q)$. One needs only $1,q,g,qg$ over the polynomial ring. Both substitutions decrease total exponent in $q,g$. Valid scalar inequalities include $0\le q\le3$ and $0\le g\le q$. For $r>0$ the last bound follows from $p\le 1/a+1/b+1/c$ by Cauchy–Schwarz and $p^2\le9$.

For the polar factor $U$ of $V$, put
$$
 C=P_1+P_2,\qquad N=(1-x_{12})I-C+P_1P_2+P_2P_1,\qquad
 \Lambda=D\{(3+2q)K+6g+2qg+D\}=D(pq-r)^2 .
$$
Here $N=\operatorname{adj} C$ and $NP_0N=DN$. For $D>0$ also $\operatorname{adj}(B)v_0=Nv_0$, since $BNv_0=Dv_0$. Apply the inverse-root formula, discard multiples of $v_0$ under compression and expand. This yields
$$
 \Lambda Q_0(UE_0U^*-\alpha I)Q_0 =
 Q_0\big[D(3+2q)N+DCP_0C-g(NP_0C+CP_0N)-\alpha\Lambda I\big]Q_0 .
$$
For $D=0$ both sides vanish.

The second lift uses a related anchored choice. Normalize the projected columns separately before taking their polar factor. Set $b=1-x_{01}$, $a=1-x_{02}$, $\rho=\sqrt{abD}$ and $L=Q_0(aP_1-bP_2)Q_0$. For $\rho>0$ the basis projections are $P_0,(Q_0+L/\rho)/2,(Q_0-L/\rho)/2$. Indeed the difference of the two normalized projections has eigenvalues $\pm\sqrt{D/(ab)}$ and the symmetric polar assignment uses its positive and negative eigenspaces. Equivalently, rephase to real inner product and take the sum and difference axes. For $\rho=0$, $L=0$, so the effects scaled by $2\rho$ extend by zero. The packed implementation accounts for both neighbor slots by doubling one term and summing over swapped neighbors.

The lift adds scalar multiples of these losses and matrix squares containing the new variables to the [six-contact relaxation](../qutrit-support-descent/Six-seven.md). The true polar and normalized anchored choices here are exact algebraic tests. The numerical search still uses the other strategy blocks. No run below produced a strictly positive margin.

## Replay

The first command verifies the endpoints with Python 3.10+ and the standard library. See [bounds.log](bounds.log).

~~~sh
python3 -IS bounds.py
~~~

For the supplementary [numerical matrix checks](unit.log) and [three](both.log) [discovery](higher.log) [runs](qboth.log), use the existing numerical environment from the six-contact experiments with the sibling directories and a macOS C compiler. The checks include an independent Hesse triple, an orthogonal triple, rank-deficient examples and random complex inputs.

~~~sh
export PYTHONPATH="../qutrit-support-descent:../qutrit-conditional-harmonics:../qutrit-aggregate-bases:../qutrit-beyond755:../qutrit-four-kernels:../qutrit-four-minors:../qutrit-independent-labels:../qutrit-four-gram:../qutrit-mean-fields:../qutrit-color-blocks:../qutrit-gram-stream:../qutrit-weight-five:../qutrit-weight-four:../qutrit-three-weights:../qutrit-anchor-lift:../qutrit-anchor-weights:../qutrit-nested-anchor:../qutrit-schur:../qutrit-gram-higher:../qutrit-cost-quadratic:../qutrit-trace-sos:../qutrit-cost-colors:../qutrit-distinct-triples:../qutrit-weighted-triples:../qutrit-projected-sos:../qutrit-tilted-bands"
export DYLIB=../qutrit-anchor-weights/scatter.dylib
cc -O3 -dynamiclib ../qutrit-anchor-weights/scatter.c -o "$DYLIB"
export CONTACTS=6
python unit.py
SAVE=both EXT=8 IT=45 TOL=2e-8 python lift.py .79313 3 8 6 4
SAVE=higher EXT=11 LEV=5 IT=48 TOL=2e-8 python lift.py .79313 3 8 6 4
SAVE=qboth EXT=11 LEV=5 IT=48 TOL=2e-8 python lift.py .79313 4 8 6 4
~~~
