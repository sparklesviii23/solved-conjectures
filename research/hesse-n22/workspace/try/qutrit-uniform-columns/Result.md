# Three simultaneous column bounds at the qutrit Hesse visibility

**Theorem.** Let $v_i$ be unit vectors in $\mathbb C^3$, with $P_i=v_i v_i^*$ and $\sum_i p_iP_i=I/3$ for at most nine positive probabilities. Work only with the positive slots. Put

$$
t_H=\frac{1+4\cos(\pi/9)}6,\quad T=3+6t_H,\quad q=\frac{\sqrt T}{3},\quad
\alpha=\frac{1-t_H}{3}=\frac{1-q^2}{2}.
$$

There are three distinct labels $i_1,i_2,i_3$ and an orthonormal basis $e_1,e_2,e_3$ such that

$$
\boxed{\quad |\langle e_j,v_{i_j}\rangle|^2\ \ge\ q^2=\frac{1+2t_H}{3}\quad (j=1,2,3).\quad}
$$

All three inequalities can be strict unless the frame is Hesse, up to unitary, phases and permutation. Hesse attains the bound.

**Consequence.** In the [contact reduction](../qutrit-three-quarters/Result.md), every system of costs $A_i=a_i(I-P_i)$ with arbitrary $a_i\ge0$ admits a basis of nonpositive loss at $t_H$. In fact each of the three assigned costs satisfies

$$
\langle e_j,A_{i_j}e_j\rangle\le 2\alpha a_{i_j}=\alpha\operatorname{tr} A_{i_j}.
$$

The [sharp polar sum theorem](../qutrit-sharp-polar/Result.md) previously gave this conclusion for a common coefficient. The new result controls each column at once. Costs with two different eigenvalues in the complementary plane are still outside this theorem. The unrestricted Hesse conjecture remains open.

## Verification

This proof is exact and computer-assisted. The finite inequalities use only [verify.py](verify.py). The optional [audit](audit.py) repeats the finite weight bounds by a separate calculation and runs additional consistency checks. Both scripts use Python 3.10 or later with the standard library only. From this directory run

~~~sh
D="$PWD"
cd "$(mktemp -d)"
python3 -IS "$D/verify.py"
python3 -IS "$D/audit.py"
~~~

The [primary log](exact.log) records 1,641 visited boxes, with maximum subdivision depth ten. The [audit log](audit.log) records 1,810 finite weight bounds checked on 81,910 triangles. Floating-point discovery is [separate](../qutrit-isotropic-rounding/Search.md).

## 1. When can a triple fail?

For an ordered triple write $V=[v_1,v_2,v_3]$, $G=V^*V$, and let $x_1=x,x_2=y,x_3=z$ be the squared overlaps opposite the respective columns. Put

$$
S=x+y+z,\qquad D=\det G,\qquad R=(D+S-1)/2.
$$

Here $R$ is the real part of $G_{12}G_{23}G_{31}$. In particular $0\le D\le 1-\max(x,y,z)$ and $4xyz\ge(D+S-1)^2$. The upper bound on $D$ follows by factoring out the squared area of any pair.

Call a triple bad if the three amplitudes cannot all be strictly greater than $q$. Every bad triple admits numbers $a_i\in[0,1/2]$ with $\sum a_i=1$ such that

$$
F=\alpha^2-2\alpha\sum_{i<j}a_i a_j
   +2(1-q\sqrt D)a_1a_2a_3
   +\sum_{\rm cyc}x_i a_j^2 a_k^2\ \ge 0. \tag{1}
$$

For $D=0$, take all $a_i=1/3$. The expression is positive even at $S=0$. Now let $D>0$. Minimize $\Psi(a)=\|V\operatorname{diag}(a)\|_*$, the sum of singular values, over the whole probability simplex. For positive $a$ the unique unitary polar factor $U$ maximizes $\operatorname{Re}\operatorname{tr}(U^*V\operatorname{diag}(a))$. The derivative in $a_j$ is $\operatorname{Re}(U^*V)_{jj}$, by uniqueness and compactness, or by differentiating the trace of the positive square root.

The minimum equals the largest possible minimum of the three assigned amplitudes. One direction follows by choosing column phases to make the three diagonal entries nonnegative and taking a weighted average. For the other, minimize subject to $a_j\ge\varepsilon$ for $0<\varepsilon<1/3$. At the minimum, the derivatives at free coordinates have a common value $\mu$, and those at the lower bound are at least $\mu$, by one-coordinate transfers. Since each derivative is at most one, the objective there is at most $\mu+3\varepsilon$. The polar basis attains at least $\mu$ on each column. Let $\varepsilon$ decrease to zero and use compactness. Thus the unconstrained minimum is at most $q$ on a bad triple.

A minimizing weight can be chosen with all entries at most $1/2$. Support one gives value one. On an edge the squared norm equals $a_i^2+a_j^2+2a_i a_j\sqrt{1-x_k}$, minimized at the midpoint. For an interior minimum with value $s\le q$, all diagonal entries of $U^*V$ equal $s$ because the diagonal of $U^*V\operatorname{diag}(a)$ is real and the derivatives are equal. The off-diagonal squared norms of the columns of this Hermitian matrix are $(1-s^2)a_i^2$. Each is at most the sum of the other two by Hermitian symmetry. Hence $a_i^2\le a_j^2+a_k^2$, which implies $a_i\le1/2$.

Let $s$ denote the sum of singular values at these minimizing weights. Squaring their second elementary symmetric function gives

$$
\left(\frac{s^2-\sum a_i^2}{2}\right)^2
 = \sum_{\rm cyc} a_j^2a_k^2(1-x_i)+2s a_1a_2a_3\sqrt D .
$$

The left side minus the right side is nondecreasing from $s$ onward. Its derivative there is twice the sum of singular values times their second elementary symmetric function minus twice their product, and the derivative is increasing. Evaluate at $q\ge s$ and expand to obtain (1).

## 2. A scalar polynomial with nonnegative expectation

Draw three labels independently with probabilities $p_i$. Let $J_i$ indicate equality of the two slot labels opposite position $i$, and put $\chi=(J_1+J_2+J_3)/3$. Equality refers to the sampled indices. Write $\langle f\rangle$ for the mean over the three cyclic orders of $(x,y,z)$, carrying the indicators with their variables. Put $Q=1/4$ and

$$
\nu=\mathbb E x^2-1/6,\qquad c=(T-6)/8.
$$

The operator $\sum p_iP_i\otimes P_i$ has trace one on the six-dimensional symmetric square and second moment $\mathbb E x^2$, hence $\nu\ge0$. Also $\mathbb E\chi=\sum p_i^2\ge 1/9$.

Define eleven polynomials $L_0,\ldots,L_{10}$ in the following order.

* Start with $\langle x\rangle-1/3$.
* For $h=0,1,2,3$ append $\langle(x-Q)^h(D-(1-x)/3)\rangle$. For each positive $h$ append $\langle(x-Q)^h(y+z-2/3)\rangle$ immediately after it.
* Append $\chi(S/3-5/9)$, $\langle x^2\rangle-1/6$ and $\chi-1/9$.

The first nine expectations vanish. Conditional on the pair giving $x$, the frame identity gives mean determinant $(1-x)/3$ and mean $y+z$ equal to $2/3$. Conditional on a prescribed collision the mean of $S/3$ is $5/9$.

For the cyclic order $(x,y,z)$ put $t=R-yz$ and $u=(1-y)(1-z)-D$. Define six kernels

$$
K=(1,\ t,\ u-D,\ 2t^2-yzu,\ t(u-2D),\ u^2-4uD+D^2).
$$

For each kernel $K_j$ and any real function $f$ of the indicated arguments,

$$
\mathbb E\langle K_j f(y,J_y) f(z,J_z)\rangle\ \ge 0. \tag{2}
$$

Here $J_y,J_z$ are the indicators carried by $y,z$. To verify (2), fix the label shared by the two overlaps $y,z$. Write $v$ for its unit representative. Project each of the other vectors $v_a$ to $w_a=(I-vv^*)v_a$. Write $\ell=w_a^*w_b$, $N=\|w_a\|^2\|w_b\|^2$, and $b_a=(v_a^*v)w_a$. Then $u=|\ell|^2$, $D=N-u$, $t=\operatorname{Re}(b_a^*b_b)$ and $|b_a^*b_b|^2=yzu$. Each entry of $K$ is a real positive semidefinite kernel on the two free labels.

1. The constant and $t$ are Gram kernels.
2. $u-D$ is the Gram kernel of $Z_a=\sqrt2(w_aw_a^*-\|w_a\|^2 I_2/2)$ on the complementary plane.
3. $2t^2-yzu$ is the real part of the Gram kernel of $b_a\otimes b_a$.
4. On $\operatorname{Sym}^2\mathbb C^2\otimes\overline{\mathbb C^2}$ use the contraction $(C H)_i=\sum_j H_{ij\bar j}$. Its adjoint sends $r$ to $(r_i\delta_{jk}+r_j\delta_{ik})/2$, so $CC^*=3I/2$. Project $w_a\otimes w_a\otimes\bar w_a$ by $I-2C^*C/3$, and multiply the result by $\sqrt3(v_a^*v)$. The real Gram kernel is $t(3u-2N)=t(u-2D)$.
5. The $Z_a$ lie in a real three-dimensional inner product space, with $\|Z_a\|^2=\|w_a\|^4$. The traceless parts of $Z_a\otimes Z_a$ have Gram kernel $(2u-N)^2-N^2/3$. Multiplication by $3/2$ gives the last entry of $K$.

Apply each Gram inequality to the real weights given by the conditional probabilities times $f$. This proves (2).

## 3. Exact coefficients and equality constraints

The rows below give the six functions $f_j$ in (2). Divide each dot product by $10000$. Write $r=y-Q$.

| $j$ | Arguments | Row |
|---|---|---|
| 0 | $(J_y-1/9,r(y-1),r^2(y-1))$ | $(75,-36423,-52327)$ |
| 1 | $(r,r^2)$ | $(-9544,99543)$ |
| 2 | $(r,r^2)$ | $(3766,63462)$ |
| 3 | $(1,r,r^2)$ | $(-4488,-80428,2485)$ |
| 4 | $(1,r,r^2)$ | $(-5300,45742,86153)$ |
| 5 | $(1,r,r^2)$ | $(-7056,51088,52785)$ |

Set

$$
W=\sum_{i=0}^{10} z_i L_i+\sum_{j=0}^5\langle K_j f_j(y,J_y) f_j(z,J_z)\rangle .
$$

Use $(z_4,z_5,z_6,z_7,z_9,z_{10})=(183302,-153833,-204190,202850,10,7894)/10000$.
The remaining five coefficients enforce the following equalities. Use $W_0$ when all labels are distinct and $A(x)$ for $W$ at $(x,x,1,0)$ with only the pair of overlap one repeated. The arguments of $W_0$ are $(x,y,z,D)$. Write $H_s=(Q,Q,Q,s)$.

$$
W_0(H_0)=W_0(H_{3/8})=A(Q)=0,\qquad
(\partial_x+c\partial_D)W_0(H_{3/8})=A'(Q)=0.
$$

For exact arithmetic, bracket $T$ by 75 bisections of $u(u-6)^2-24$ on $[31/4,194/25]$ and take the corresponding endpoints for $c$. The identity for $T$ follows from the triple-angle formula. Solve the five equations by rational elimination separately at both endpoints. Interpolate the resulting coefficient vectors linearly at the actual $c$. The verifier checks that the two values of $\partial_D W_0(H_{3/8})$ are identical and positive, so the derivative equation is preserved. It also checks full permutation symmetry of $W_0$ and zero value for a triple collision at both endpoints.

It follows from Section 2 that

$$
\mathbb E W\ge \nu/1000+\frac{7894}{10000}\left(\sum_i p_i^2-\frac19\right)\ge0. \tag{3}
$$

The rest of the certificate proves $W\le0$ on bad triples. A triple collision already gives zero. For a double collision, $A(x)$ is divisible by $(x-Q)^2$. The verifier proves strict negativity of the quotient on $[0,1]$ for both endpoint polynomials by univariate Bernstein subdivision. This argument also allows two different labels to carry identical vectors.

## 4. The central box

Suppose all three labels are distinct and $|x_i-Q|\le\delta=1/64$. Write

$$
h=S-3/4,\quad m=S/3,\quad E=\sum_i(x_i-Q)^2,\quad
V_0=\sum_i(x_i-m)^2=E-h^2/3,\quad b=T(T-6)/4 .
$$

A bad triple in this box satisfies

$$
\max(0,-h)\le D\le 3/8+ch+9E/20. \tag{4}
$$

The lower bound follows from $D\ge1-S-2\sqrt{xyz}$ and $\sqrt{xyz}\le(S/3)^{3/2}\le1/8$ when $h\le0$.

For the upper bound put $u_i=3a_i-1$ with $a$ from (1), $e=\sum u_i^2$, $p=u_1u_2u_3$ and $\Pi=\prod(1+u_i)=1-e/2+p$. Here $-1\le u_i\le1/2$, $\sum u_i=0$, and $e\le3/2$ by convexity on this triangle. If $p>0$, the positive entry $s$ gives $p\le s^3/4$ and $e\ge3s^2/2$. Consequently $p/e\le\min(1/12,\sqrt{2e/3}/6)$ when $e>0$. The negative case also gives $p\ge-e/6$ by the same argument with signs reversed.

Define $L=2q\sqrt D-(b+h)/3$ and $C=2-(b+h)/3$. If $L\le0$ then $D\le(b+h)^2/(4T)$. For $L>0$, expand (1) to obtain

$$
27F=-L\Pi+(3\alpha-C/2)e+(C-2m)p+me^2/12
+\tfrac13\sum_i(x_i-m)(1+u_j)^2(1+u_k)^2 ,
$$

where $j,k$ are the other two indices. In the last term the product is $1-2u_i+3u_i^2-e-2p+(u_i^2-e/2)^2$. Use $\sum(u_i^2-e/2)^2=e^2/4$, $|x_i-m|\le4\delta/3$ and Cauchy–Schwarz. For $e\le e_*$ and $p\le r_*e$ this gives

$$
0\le 27F\le -L\Pi-\kappa e+\tfrac23\sqrt{V_0 e},
\qquad
\kappa=C/2-3\alpha-(C-2m)r_* -me_*/12
-\tfrac{4\delta}3(1+e_*/12).
$$

The function **arithmetic** checks the following bounds using rational endpoints. The factor $C-2m$ is positive. With $(e_*,r_*)=(3/2,1/12)$ one has $\kappa>1/8$. The variance satisfies $V_0\le8\delta^2/3$, by maximizing a convex quadratic at the corners of the cube. Thus $e<1/32$. For $(e_*,r_*)=(1/32,1/40)$ one has $\kappa>9/50$ and $\Pi\ge1-2e/3$. Maximizing over $\sqrt e$ yields $L\Pi\le V_0/(9\kappa)$, so $L\le16 V_0/25$. Now

$$
D\le \frac{(b+h+3\cdot16 V_0/25)^2}{4T}
\le \frac{(b+h)^2}{4T}+\frac9{20}V_0
\le \frac38+ch+\frac9{20}E .
$$

Here $b^2=3T/2$ and $b/(2T)=c$. This proves (4).

The function **local** proves $W_0\le0$ throughout (4). It first certifies strict convexity in $D$ throughout the box by bounding the absolute sum of the nonconstant terms of the centered second derivative. It checks the three possible endpoint substitutions $D=0$ for $h\ge0$, $D=-h$ for $h\le0$, and $D=3/8+ch+9E/20$ without a sign restriction. In the centered variables each substitution has the form

$$
\ell h+A E+B h^2+\text{terms of degree at least three}.
$$

The coefficients can depend on the interpolation parameter in $[0,1]$. The verifier bounds these coefficients from above by the constant plus all positive higher coefficients. It checks $\ell h+B h^2\le0$ using $|h|\le3\delta$ on the first two branches and $\ell=0,\ B<0$ on the third. For each higher term of overlap degree $k$ use the absolute coefficient times $\delta^{k-2} E$. For the third branch one can divide this estimate by three after averaging the three cyclic rotations. Indeed any two factors have product bounded in modulus by half the sum of their squares, and the remaining factors have modulus at most $\delta$. Symmetry is checked before this improvement. In each branch the remaining upper bound is a strictly negative multiple of $E$.

## 5. The rest of the cube

The function **check_global** subdivides $[0,1]^3$ in the squared overlaps. At each level only boxes with nondecreasing left endpoints need to be visited by symmetry. A box contained in Section 4 is discharged there. The other boxes use the following certificates.

### 5.1 Bounds from the column weights

Write $a_i=(1-v_i)/2$, where now the $v_i$ are nonnegative **scalar** coordinates summing to one. This describes exactly the triangle of weights in (1). For $s=\sum v_i$ and $b_i=s-v_i$, homogenization gives $16F=A-\sqrt D\,B$ on $s=1$, with

$$
A=16\alpha^2s^4-8\alpha s^2\sum_{i<j}b_i b_j
 +4s b_1b_2b_3+\sum_i x_i b_j^2 b_k^2,\qquad
B=4q s b_1b_2b_3.
$$

Round $\alpha$ upward in its positive term and downward in the negative term, and $q$ downward. Continue to write $A,B$ for these relaxed polynomials. Thus a bad triple still satisfies $A-\sqrt D B\ge0$ at some weight.

At a fixed corner of an overlap box, **contact_limit** forms degree-four Bernstein coefficients of $A$ and $B$ on the triangle. A monomial coefficient at $(i,j,k)$ is multiplied by $i!j!k!/4!$, with common factors canceled in ratios. If $A$ is nonnegative at any vertex, where $B=0$, this bound is left unused. Otherwise $B>0$ off the vertices. A bound for $\max(0,A/B)$ is the largest nonnegative coefficient ratio, because the Bernstein basis is nonnegative. Subtriangles with negative coefficients of $A$ throughout can be discarded. The other triangles can be split at the edge midpoints. The routine **children** uses the symmetric four-linear form of each homogeneous quartic to evaluate child coefficients, omitting a common factor $1/16$. At termination the largest remaining rounded-up ratio is squared and rounded upward. Stopping early only weakens the bound.

For fixed weights with $B>0$, $(\max(0,A/B))^2$ is convex and nondecreasing in the three squared overlaps. Thus the bound at the largest corner applies throughout the box. If bounds are available on all corners, trilinear interpolation gives a sharper upper bound throughout by convexity. The vertex case $B=0$ remains excluded by linearity in the overlaps. The separate audit reconstructs the control nets by polarization on the original weights and checks each finite bound by substitution in the power basis and integer comparisons of squares.

### 5.2 Bounds from the Gram matrix

For any positive rational $r$, the arithmetic-geometric mean inequality gives

$$
1-S-r-xyz/r\le D\le1-S+r+xyz/r.
$$

Both sides are affine in each overlap separately. The verifier takes a positive dyadic approximation to the square root of the product at the box center for $r$. It also uses $0\le D\le1-\max(x,y,z)$. A box with an empty determinant interval can be discarded.

### 5.3 Checking the sign

Use the tensor product of the degree-four Bernstein bases in $x,y,z$. For a power $x^k$ the coefficient at index $j$ is $\binom{j}{k}/\binom4k$. Each coefficient of $W_0$ in this basis is a quadratic in $D$. Take the larger of the two rational endpoint coefficients separately in each power of $D$, rounding upward on a scale of $2^{36}$. This gives a valid upper bound since $D\ge0$ and the interpolated polynomial is a convex combination. De Casteljau subdivision at midpoints preserves the bound with upward rounding. The procedure **goodquad** checks strict negativity on a determinant interval using the endpoints and any interior maximum.

A second test uses one of the separately affine bounds, written as $\sigma(U-D)\ge0$, with $\sigma=1$ for an upper bound or $-1$ for a lower bound. Elevation to degree four in each overlap evaluates $U$ on the local grid $\{0,1/4,1/2,3/4,1\}^3$, with outward rounding. Add a common nonnegative multiple of $\sigma(U-D)$ to the polynomial. For a quadratic $aD^2+bD+d$ on $[l,h]$ its three Bernstein coefficients are $arp+b(r+p)/2+d$ for $(r,p)=(l,l),(l,h),(h,h)$. Requiring every adjusted coefficient to be strictly negative gives open half-lines in the multiplier. **multiplier** intersects them by integer cross products, allowing further subdivision in $D$. This proves strict negativity on the feasible set. An inconclusive box is subdivided. An unresolved box raises an error, so a depth limit cannot produce acceptance.

## 6. Conclusion and equality

If all triples were bad, (3) and Sections 3–5 would force $\nu=0$ and $W=0$ on every sampled triple. Since

$$
\nu=\frac9{16}\left(\sum_i p_i^2-\frac19\right)+
\sum_{i\ne j}p_i p_j\left(|v_i^*v_j|^2-\frac14\right)^2 ,
$$

there are nine weights $1/9$ and every off-diagonal squared overlap is $1/4$. For these overlaps $W_0$ is a strictly convex quadratic in $D$ with zeros at $0,3/8$, so every distinct triple has one of those two determinants. The [equality classification](../qutrit-sharp-polar/Result.md) identifies precisely Hesse. Conversely each independent Hesse triple has polar amplitudes $q$ on all three assigned columns, and the sharp sum bound there excludes three strictly larger amplitudes. Repeated or dependent labels cannot attain three amplitudes above $q$, since the squared sum is then at most two. This completes the proof.
