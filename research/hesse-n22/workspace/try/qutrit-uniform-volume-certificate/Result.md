# A quantitative simultaneous column bound for qutrit frames

## Theorem

Let $P_i=v_i v_i^*$ for unit vectors in $\mathbb C^3$. Let at most nine positive probabilities satisfy $\sum_i p_i P_i=I/3$. Draw three labels independently. Write $V$ for the matrix of their three unit vectors, $G=V^*V$, $D=\det G$ and
$$
 g_*=\max_{U^*U=I}\ \min_j |(U^*V)_{jj}|^2 .
$$
Define
$$
 \nu=\sum_{i,j}p_i p_j\operatorname{tr}(P_iP_j)^2-1/6,\qquad
 H=\sum_i p_i^2,\qquad
 \rho=\nu/200+3(H-1/9)/20 .
$$
Let $v_H=(1+4\cos(\pi/9))/6$ and $T=3+6v_H$. Then
$$
 \boxed{\quad \mathbb E[D^2(9g_*-T)]\ \ge\ \rho .\quad}                  \tag{1}
$$
In particular $\mathbb E[D^2(9g_*-T)]\ge0$, with equality exactly for Hesse up to a unitary, phases and permutation.

For $L=\mathbb E D^2>0$ there is an independent triple and an orthonormal basis with all three assigned fidelities at least
$$
 \frac T9+\frac{\rho}{9L}.
$$
Thus the contact inequality holds for **arbitrary nonnegative prices** $s_i$ and costs $s_i(I-P_i)/2$ at visibility $v_H+\rho/(6L)$. The expected value and the explicit gain strengthen the earlier [simultaneous column theorem](../qutrit-uniform-columns/Result.md). The [polar sum estimate](../qutrit-volume-coercivity/Result.md) gives a different, stronger gain in $\nu$ for a common price.

**Directional costs.** Let $A_i\succeq0$, $A_i P_i=0$. A zero cost gives a constant assignment of zero loss. Otherwise let $\beta_i$ be the eigenvalue difference on the complementary plane divided by $s_i=\operatorname{tr} A_i$. Then the contact inequality at $v_H$ follows if
$$
 (9-T)\,\mathbb E\left[D^2\max_{j=1,2,3}\frac{\beta_{i_j}}{1+\beta_{i_j}}\right]\le \rho .              \tag{2}
$$
In particular it suffices to have
$$
 \sum_i p_i\frac{\beta_i}{1+\beta_i}\le\frac{3\rho}{2(9-T)}.
$$
This criterion is sufficient. The unrestricted Hesse theorem remains open.

**Proof of the consequences.** The frame identity gives $\mathbb E[D\mid i,j]=(1-\operatorname{tr}P_iP_j)/3$ by measuring the third vector along the normal to the first two. Thus $\mathbb E[D\mid i]=2/9$ and $2/9=\mathbb E D>0$. Use $D^2\le D$ and bound the maximum in (2) by the sum. Under (2), averaging (1) gives a triple with $D>0$ and $9g_*-T\ge(9-T)\max_j\beta_{i_j}/(1+\beta_{i_j})$. Each assigned basis vector $e$ then satisfies
$$
 \langle e,A_i e\rangle\le s_i(1+\beta_i)(1-g_*)/2\le (1-v_H)s_i/3.
$$
For scalar costs apply (1) directly to the minimum fidelity and use $T/9=(1+2v_H)/3$.

## Exact replay

The proof is computer-assisted. Run the following in this directory with standard Python 3.10 or later.

~~~sh
python3 -IS replay.py
~~~

[replay.py](replay.py) reads [integer coefficients](coeff.json) and a [subdivision tree](proof.gz). It uses the standard library only. Its decisions use integers and fractions. Floating point is used only to display a few already bounded quantities. The [exact log](check.log) records 9,949 spatial cubes, 39,092 determinant intervals using interpolated bounds, 1,362 using the elementary bound and 16 local intervals. The checker used 32,619,275 weight triangles. The C++ program generated the tree. Its correctness is not assumed. The companion [replay details](Replay.md) specify the format and the checks.

## 1. Lower bounds on the worst assigned column

Write $x_i$ for the squared overlap of the two vectors opposite slot $i$. Use $x,y,z$ for $x_1,x_2,x_3$ and put $S=x+y+z$. Then
$$
 0\le D\le 1-\max_i x_i,\qquad |D+S-1|\le2\sqrt{xyz}.                \tag{3}
$$
The first bound follows from the area of each pair. The second follows by expanding the determinant. For $D>0$ the [weighted polar argument](../qutrit-uniform-columns/Result.md) gives
$$
 \sqrt{g_*}=\min\{\|V\operatorname{diag}(a)\|_*:\ 0\le a_i\le1/2,\ \sum_i a_i=1\}.
$$
Here the norm is the sum of singular values. For completeness, on the full simplex the weighted average bounds the minimum amplitude from above after phases are adjusted. For the reverse inequality minimize the norm on $a_i\ge\varepsilon$ for $0<\varepsilon<1/3$. The unique unitary polar maximizer gives the derivatives, which are the real parts of its three assigned amplitudes. They agree on the free coordinates, with value $\mu$, and are at least $\mu$ on the others by directional optimality. Euler's identity bounds the norm by $\mu+3\varepsilon$. Let $\varepsilon$ go to zero. On an edge the norm squared is $a_i^2+a_j^2+2a_i a_j\sqrt{1-x_k}$, minimized at the midpoint. For a full interior minimum of value $s<1$, the Hermitian matrix $U^*V\operatorname{diag}(a)$ has diagonal $s a_i$ and off-diagonal squared column norms $(1-s^2)a_i^2$. By Hermitian symmetry each such squared norm is at most the sum of the other two. Thus $a_i\le 1/2$. If the minimum is 1, use equal weights.

For trial $0\le g\le1$ it suffices to check for every such $a$ that
$$
 F_+(g)=\frac{(g-\sum_i a_i^2)_+^2}{4}
 -\sum_i(1-x_i)a_j^2 a_k^2-2\sqrt{gD}\,a_1a_2a_3\le0.              \tag{4}
$$
Here $j,k$ are the other two indices. At the squared nuclear norm the left side vanishes by squaring the second elementary symmetric function of the singular values. As a function of $\sqrt g$ it is strictly increasing above this point. Indeed its derivative at the point equals twice the sum of the singular values times their second elementary symmetric function minus twice their product, which is positive for rank at least two. The derivative increases thereafter. Hence (4) implies $g_*\ge g$. The bound $1/3$ always satisfies (4). For $D=0$ the desired pointwise inequality below only requires a nonpositive polynomial.

The untruncated expression $F$ bounds $F_+$ above. Crucially, for fixed weights **$F_+$ is convex jointly in $(x,y,z,D,g)$**. The first term is convex, the middle terms are affine and the geometric mean is concave. Therefore one may interpolate different lower bounds on $g$ at different corners of a box. Condition (4) makes sense at all these corners, including those outside the physical region.

## 2. A scalar polynomial with known expectation

Set $Q=1/4$, $d_0=3/8$, $m=1/(T-2)$ and $a_0=T(T-6)m/3$. The polynomial $W$ will satisfy
$$
 \mathbb E W\ge\rho,\qquad W\le D^2(9g_*-T).                         \tag{5}
$$
The variables include indicators $J_i$ that the pair opposite slot $i$ has identical sampled indices. Write $\chi=(J_1+J_2+J_3)/3$ and $r_i=2(x_i-Q)$. The list in [poly.py](poly.py) starts at index zero.

* The first entries are $S-1$ and $D-2/9$. For $k=1,2,3,4$ append $\sum_i r_i^k(D-(1-x_i)/3)$ and $\sum_i r_i^k(S-x_i-2/3)$. Then append $\chi(S-5/3)$. All eleven have zero expectation by conditioning on the relevant pair. On a collision the repeated pair has overlap 1.
* The next two entries are $\sum_i x_i^2/3-1/6$ and $\chi-1/9$. Their coefficients are $1/200$ and at least $3/20$. Their expectations are $\nu$ and $H-1/9$. Both are nonnegative by Cauchy–Schwarz, since $\sum p_iP_i\otimes P_i$ has trace one on a space of dimension six and there are at most nine labels. The following two entries have coefficient zero.
* All remaining coefficients are nonnegative. They multiply cyclic means of kernels $K(x,y,z,D) f(y,J_y) f(z,J_z)$ for fixed real polynomials $f$. Write $R=(D+S-1)/2$, $t=R-yz$ and $u=(1-y)(1-z)-D$. The six choices of $K$ are
$$
 1,\ t,\ u-D,\ 2t^2-yzu,\ t(u-2D),\ u^2-4uD+D^2.
$$
Each has nonnegative conditional expectation after multiplication by the displayed functions. Fix the label common to the overlaps $y,z$. The other two labels are independent and identically distributed. The six kernels are positive semidefinite on these two labels, by the explicit [Gram representations in Section 2](../qutrit-uniform-columns/Result.md). This proves the expectation bound. The exact enumeration of $f$ is in the functions **profiles** and **template**.

[weights.py](weights.py) divides the input coefficients by $10^9$ and replaces indices $9,181,0,42,1,12$ by solving six linear equations. Write $W_0$ when all labels differ, $A(x)$ when only the pair of overlap one repeats at $(x,x,1,0)$ and $H_s=(Q,Q,Q,s)$. The equations are
$$
 W_0(H_{d_0})=W_0(H_0)=A(Q)=A'(Q)=0,\quad
 \partial_D W_0(H_{d_0})=a_0d_0,\quad
 \partial_x W_0(H_{d_0})=-m d_0 .
$$
The triple-angle identity gives $T(T-6)^2=24$. Rational endpoints $7.75877048314363$ and $7.75877048314364$ bracket $T$ on the increasing branch. Use the resulting interval bounds on $(m,a_0)$. The solution is affine in these two parameters. We may check linear bounds at all four corners and interpolate to the actual solution. The script checks coefficient signs, full symmetry of $W_0$, the zero value on a triple collision and strict negativity of $A(x)/(x-Q)^2$ by subdividing its Bernstein coefficients on $[0,1]$. The quotient is a polynomial by the enforced equations. It remains to check $W_0$ for distinct labels.

## 3. Two exact local inequalities

Use $d=D-s$, $h_i=x_i-Q$, $h=\sum h_i$, $r=\sum h_i^2$, $n=S/3$, $V_0=r-h^2/3$, $E=r+d^2$. The box radius $\delta$ bounds $|h_i|$ and $|d|$. At each $H_s$ expand
$$
 W_0=L_1 h+M_1 d+A r+B h^2+C hd+U d^2+R_{\ge3}.
$$
The polynomial calculations in [local.py](local.py) use this convention. The names $L_1,M_1$ here denote Taylor coefficients, unrelated to the average $L$.

### 3.1 Singular shape

Take $s=0$, $\delta=1/256$. Then
$$
 D\ge -3h/2-0.18h^2+0.93 V_0.                                        \tag{6}
$$
In fact let $z_i=x_i-n$ and $M=4\delta/3$. Then $|z_i|\le M$ and
$$
 xyz=n^3-nV_0/2+z_1z_2z_3,\qquad 3|z_1z_2z_3|\le M V_0.
$$
The latter follows by bounding each pair product by half the sum of its squares. By concavity of the square root,
$$
 2\sqrt{xyz}\le 2n^{3/2}-(n/2-M/3)V_0/n^{3/2}.
$$
The subtracted coefficient is at least $0.93$. Taylor's theorem gives $2n^{3/2}\le1/4+h/2+0.18h^2$, since the coefficient bound in $h$ is $1/(12\sqrt{Q-\delta})$. Apply (3). In particular $D\ge|h|$ if $h\le0$.

It is enough to prove $W_0+(T-3)D^2\le0$ by the elementary bound $g_*\ge1/3$ when $D>0$. Add $0.022(D+3h/2+0.18h^2-0.93V_0)$ to the left side, which increases it by (6). In $R_{\ge3}$ isolate the terms of degree three independent of $D$ as
$$
 d_3\sum_i h_i^3+b_3 h r+c_3h^3.
$$
The three absolute contributions are at most $|d_3|\delta r$, $3|b_3|\delta^2|h|$, $9|c_3|\delta^2|h|$. Each remaining degree-$k$ monomial with a factor $D$ has modulus at most $\delta^{k-1}D$. Each remaining term independent of $D$ admits the bound $\delta^{k-2}r/3$ after averaging its cyclic rotations. To see the factor $1/3$, retain two factors, bound their product by half the sum of their squares, and average. All expansions are symmetric in the three overlaps.

With $D\le\delta$, $|h|\le3\delta$ the resulting upper bound is $R r+M' D+L' h+N|h|$. The script checks $R<0$, $M'<0$, $N+L'<0$, $M'+N-L'<0$. This proves the claim on both signs of $h$.

### 3.2 Positive shape

Take $s=d_0$, $\delta=1/512$. It suffices to prove (4) for
$$
 g=g_0+w,\quad g_0=T/9,\quad w=W_0/(9D^2).
$$
For simplex weights $a_i$ from Section 1 put $u_i=3a_i-1$, $e=\sum u_i^2$ and $p=u_1u_2u_3$. Thus $\sum u_i=0$, $-1\le u_i\le1/2$, $e\le3/2$ by convexity, and $p\le e/12$. For positive $p$ the positive coordinate $b$ gives $p\le b^3/4$ and $e\ge3b^2/2$. Let $\alpha=(1-g)/2$, $z=\sqrt{gD}$. Expansion of $F$ in Section 1 gives
$$
\begin{aligned}
 27 F={}&F_c+[3\alpha-(1-z)]e+[2(1-z)-2n]p+n e^2/12\\
        &+\tfrac13\sum_i(x_i-n)(1+u_j)^2(1+u_k)^2,\\
 F_c={}&27\alpha^2-18\alpha+2(1-z)+n .
\end{aligned}
$$
The product in the sum is $1-2u_i+3u_i^2-e-2p+(u_i^2-e/2)^2$. Use $\sum_i(u_i^2-e/2)^2=e^2/4$, $|x_i-n|\le4\delta/3$ and Cauchy–Schwarz. With $1-z>n$ and a positive lower bound $\kappa$ on
$$
 (1-z)-3\alpha-\frac{2(1-z)-2n}{12}-\frac n8-\frac{4\delta}3\frac98,
$$
we obtain
$$
 27F\le F_c-\kappa e+\tfrac23\sqrt{V_0 e}\le F_c+V_0/(9\kappa).
$$

Write $\theta=T(T-6)/24=\sqrt{g_0 d_0}$ and $K=3d_0/m=9-27(1-g_0)/2-d_0/\theta$. The constant part of $F_c$ at the center vanishes. Set
$$
 w_1=(a_0d-m h)/(9d_0),\qquad
 w_2=(A r+B h^2+C h d+U d^2)/(9d_0^2)-2d w_1/d_0 .
$$
Then $K w_1=g_0d/\theta-h/3$. For $gD\ge1/4$, Taylor's theorem gives $\sqrt{gD}\ge\theta+(gD-\theta^2)/(2\theta)-(gD-\theta^2)^2$. Thus
$$
 F_c\le K(w-w_1)+27w^2/4-d w/\theta+2(g_0d+D w)^2 .                   \tag{7}
$$
These cancellations use the true $T,m,a_0$. With $T$ fixed, the right side is convex in $(w,w_1)$, affine functions of the interpolation parameters. After the cancellation we can bound it at the four rational parameter corners.

Here are the details of the coefficient bounds in **positive_shape**. At a corner write $w_1=b h+c d$ and $w_2=A_2 V_0+B_2 h^2+C_2 hd+U_2 d^2$. Use $|h|\le(7/4)\sqrt E$ and $|hd|\le h^2/3+d^2$. The script obtains $|w_1|\le l_1\sqrt E$, $|w_2|\le l_2 E$. The identity
$$
 D^2(w-w_1-w_2)=R_{\ge3}/9-d^2 w_1-(2d_0+d)d w_2
$$
gives $|w-w_1-w_2|\le l_3\delta E$, using $\delta^{k-2}E$ for degree $k$ terms. With $l_a=l_2+\delta l_3$ and $l_w=l_1+2\delta l_a$ we have $|w-w_1|\le l_a E$ and $|w|\le l_w\sqrt E$. All four corners give bounds on $g$ and $z$ with $1/2<g<1$, $0.56\le z\le0.58$ and $\kappa>0.144$. The script uses the common upper bound $l_w\le2/5$ at every corner, so the same $g,z,\kappa$ bounds apply after interpolation.

In (7) keep the quadratic part and add $V_0/(9\kappa)$. The resulting expression is
$$
 K w_2+27w_1^2/4-d w_1/\theta+2(g_0 d+d_0 w_1)^2+V_0/(9\kappa).
$$
The code checks the signs of $A_2,B_2,C_2,U_2,b,c$. It bounds the absolute mixed coefficient by the larger of the sums of positive and negative magnitudes, and uses $|hd|\le h^2/4+d^2$. This gives the bound **top** times $E$. The residual is at most **rem** times $\delta E$ by factoring differences of squares, using $\sqrt E\le2\delta$ and
$$
 |D w-d_0 w_1|\le(d_0 l_a+l_w)E .
$$
The net upper coefficient is below $-0.15$. This proves (5) throughout the positive box.

## 4. Completion and equality

Outside these two boxes, the [integer subdivision proof](Replay.md) verifies (5). Taking expectations proves (1).

If the left side of (1) is zero, $H=1/9$ and $\nu=0$. Hence all nine weights equal $1/9$ and
$$
 \sum_{i\ne j}p_i p_j(\operatorname{tr}P_iP_j-1/4)^2
 =\nu-\frac9{16}(H-1/9)=0 .
$$
Every distinct triple has three equal squared overlaps. The diagonal entries of $\sqrt G$ coincide, since it is a polynomial in $G$ of degree at most two and both $G$ and $G^2$ have constant diagonal. On independent triples the polar basis and the equal-weight upper bound then give $9g_*=(\operatorname{tr}\sqrt G)^2$. The [polar equality theorem](../qutrit-volume-coercivity/Result.md) implies Hesse. Conversely all independent Hesse triples have $9g_*=T$. This proves the stated equality characterization.
