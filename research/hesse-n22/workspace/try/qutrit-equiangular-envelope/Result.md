# A directional matrix bound at the Hesse threshold

**Exact computer-assisted theorem.** Let $v_i$ be nine unit vectors in $\mathbb C^3$, $P_i=v_i v_i^*$, and let $A_i\succeq 0$ with $A_iP_i=0$. Define

$$
 c=\cos(\pi/9),\quad v_H=(1+4c)/6,\quad \alpha=(1-v_H)/3,\quad
 x_{ij}=\operatorname{tr}(P_iP_j),\quad
 \delta=\max_{i\ne j}|x_{ij}-1/4|.
$$

If $\delta\le10^{-9}$, there is a labelled orthonormal basis with projections $R_i$ on three distinct labels $J$ such that

$$
 \boxed{\quad\sum_{i\in J}\operatorname{tr} A_i(R_i-\alpha I)\le0.\quad}
$$

The traces and the two plane eigenvalues of each cost are arbitrary. No resolution of the identity is needed in this theorem. The bound is sharp because of Hesse. This is a result for **dual contact rays**. The hypothesis on the rays is restrictive. The unrestricted Hesse conjecture remains open.

In particular, for contact systems with at most nine positive probabilities resolving $\sum p_iP_i=I/3$, a strict separator must have

$$
 \nu=\sum_{i,j}p_i p_j x_{ij}^2-1/6>10^{-20}.
$$

Indeed $\,\nu=\tfrac9{16}(\sum p_i^2-1/9)+\sum_{i\ne j}p_i p_j(x_{ij}-1/4)^2$ by the frame identity. Pad probabilities by zeros to nine positions. If $\nu\le10^{-20}$ then $|p_i-1/9|\le(4/3)10^{-10}$ for each position. All nine probabilities exceed $1/10$, and the overlap hypothesis follows.

The exact SIC classification is due to [Hughston and Salamon](https://arxiv.org/abs/1410.5862). The proof here uses only the elementary Hesse special case after rounding and deals directly with the overlap errors.

## Main idea and replay

For each marked slot of a triple, a two-by-two matrix bounds its weighted polar loss. This matrix can have either sign. Summing it over both other labels gives zero for exactly equiangular rays. A positive remainder measures the distance of the cyclic phase from the odd sixth roots. Small remainders at just one marked label let us round the entire Gram matrix to Hesse.

Use Python 3.10+ and its standard library. The [cubic-field check](plane.py) proves the polynomial signs by rational Bernstein coefficients. The [Laurent check](laurent.py) independently verifies the phase expansion. The [constant check](estimates.py) verifies the perturbation bounds. The last call replays the [local theorem](../qutrit-hesse-local/Result.md), Section 4.

~~~sh
shasum -a 256 -c SHA256SUMS
D="$PWD"
cd "$(mktemp -d)"
python3 -IS "$D/plane.py"
python3 -IS "$D/laurent.py"
python3 -IS "$D/estimates.py"
python3 -IS "$D/../qutrit-hesse-local/verify.py"
~~~

The logs are [polynomial](plane.log), [Laurent](laurent.log), [constants](estimates.log) and [local](local.log). All estimates below use the operator norm unless marked F. All finite decimals in the proof denote rationals.

## 1. Equiangular triples

Initially take three distinct labels whose squared overlaps are exactly $1/4$. At mark $i$, rephase the other two columns to have positive inner product with $v_i$. Write $\zeta=2v_j^*v_k$ in this gauge. Thus $\zeta$ is the phase of the cyclic product of the three inner products. Let

$$
 t=\operatorname{Re}\zeta,\quad d=1+t,\quad J(t)=d(t-1/2)^2=|1+\zeta^3|^2/8 .
$$

The triple determinant is $d/4$. After cyclic permutation, or reversal if needed, an isometric model for the three columns is

$$
 (1,w,0)/\sqrt2,\quad(0,w,w^2)/\sqrt2,\quad(1,0,\bar w)/\sqrt2,
 \qquad w=e^{i\theta},\ 0\le\theta\le\pi/3,\quad \zeta=\bar w^3.
$$

Put $r=\cos\theta$, so $t=4r^3-3r$. Reversal conjugates the phase. Each cyclic mark has the same $r$. The polar basis has first column $(2,2,-1)/3$ and its cyclic translates up to phases. Indeed before rephasing the input matrix is $(I+wX)/\sqrt2$, with $X$ the cyclic shift. On its three Fourier modes the phases of $1+w e^{2\pi i k/3}$ for $k=0,\pm1$ are $w^{1/2}e^{\pi i k/3}$, with the continuous choice at zero. These are the eigenvalues of $w^{1/2}(2I+2X-X^2)/3$. This also provides a completion at the singular endpoint.

Use the orthonormal plane coordinates $(1,-w,0)/\sqrt2,(0,0,1)$ at the first mark. With $Q_i=I-P_i$, the two projected input columns and the compression of the first polar loss are

$$
 T=[Q_i v_j,Q_i v_k]=
 \begin{pmatrix}-1/2&1/2\\ w^2/\sqrt2&\bar w/\sqrt2\end{pmatrix},
 \qquad
 R=\begin{pmatrix}A&B_{12}\\\overline{B_{12}}&B\end{pmatrix},
$$
$$
 A=4(1-r)/9-\alpha,\qquad B=1/9-\alpha,\qquad B_{12}=-\sqrt2(1-\bar w)/9.
$$

Here $R$ denotes $Q_i(R_i-\alpha I)Q_i$ on the plane. The mark, the two ordered neighbors and their polar assignment will be implicit.

## 2. Interpolating a matrix with a controlled sum

The polynomials $U,V,W$ in a formal variable $y$ are quadratics vanishing at $-1$. Define

$$
 L(r)=-\tfrac94(1+2r)W(t).
$$

At $r=c$ impose $L=1,L'=31/4$. Choose $U(t),V(t)$ to have the same values and first derivatives there as $LA,LB$, respectively. Primes here differentiate in $r$. These are nonsingular two-equation interpolations because $t(c)=1/2$, $t'(c)>0$ and $1+2c>0$.

Choose $u(y)=u_0+u_1 y+u_2 y^2$ and $p(z)=p_0+p_1 z+p_- \bar z+p_2 z^2$ with real coefficients satisfying

$$
\begin{aligned}
 2U(y)&=u(y)-p_0-(p_1+p_-)y-p_2(2y^2-1),\\
 V(y)&=u(y)+p_1+(p_0+p_2)y+p_-(2y^2-1),\\
 W(y)&=u(y)-p_0+p_1+(p_2-p_-)(1+2y).
\end{aligned}
$$

The checker constructs them by first solving for $u_2,p_2,p_-$ from the three quadratic coefficients, then $u_1,p_1,p_0$ from the linear coefficients and finally $u_0$ from the first constant coefficient. It verifies all equations. In the order $u_0,u_1,u_2,p_0,p_1,p_-,p_2$ the absolute values are bounded by $(106,151,27,149,64,19,36)/1000$. Put

$$
 C=\begin{pmatrix}u(t)&p(\zeta)\\\overline{p(\zeta)}&u(t)\end{pmatrix},\qquad
 M=TCT^*=\begin{pmatrix}U(t)&L(r)B_{12}\\L(r)\overline{B_{12}}&V(t)\end{pmatrix}.
$$

The second identity follows by multiplication as a Laurent polynomial in $w$, using $w^{-1}=\bar w$. Swapping neighbors interchanges the columns and conjugates $p$, preserving $M$.

With $h=3(r-1/2)/100$ and $\lambda=L-hJ(t)$, the central estimate is

$$
 \boxed{\,M\succeq\lambda R+J(t)I_2/7500,\qquad d/4\le\lambda\le4d/5.\,} \tag{1}
$$

Here is the complete sign test. The coefficients lie in $\mathbb Q[c]$ with $8c^3=6c+1$. The root is bracketed in $(.939,.940)$ and refined by rational bisection. Write $H=d(r-c)^2$, $f=(t-1/2)/(r-c)$, with the quotient taken by polynomial division. In particular $J=Hf^2$. Both diagonal entries of $M-\lambda R-JI_2/7500$ are divisible by $H$. Call their quotients $D_1,D_2$. The off-diagonal after division has squared modulus $h^2 f^4\,4(1-r)/81$. Verify positive signs for

$$
 D_1,\quad D_2,\quad D_1D_2-h^2 f^4\,4(1-r)/81,\quad
 \lambda/d-1/4,\quad 4/5-\lambda/d
$$

on $1/2\le r\le1$. All quotients are checked as polynomial identities. After the affine substitution to $[0,1]$, a polynomial $\sum a_j x^j$ of degree $n$ has Bernstein coefficients $\sum_{j\le k}a_j\binom{k}{j}/\binom{n}{j}$. These have positive lower bounds from the root bracket, with a single midpoint subdivision for the determinant. Multiplying back by the nonnegative factors proves (1), including the endpoints.

The checker also gives $U+V\le .06(1+y)$ on $[-1,1]$. Thus $M\succeq-.8\alpha dI_2$ and $\|M\|\le .12d$ since $\alpha<.07$. The least squared singular value of $T$ is at least $d/6$ by the determinant $d/4$ of $T^*T$ and its trace $3/2$. Consequently $\|TC\|\le .3\sqrt d$ for $d>0$, and also at zero by continuity.

## 3. Passing to a perturbed triple

For actual squared overlaps within $\delta$ of $1/4$, let $\zeta$ be the normalized cyclic product, so it still has modulus one. Use the same functions of $\zeta$ as before. Take the unitary polar factor of the actual triple, allowing a unitary completion at singularity. For different orders choose the same assignment up to permutation and phases. At a fixed mark rephase the two neighbors as before. In the common coordinates of this actual polar factor, the input columns form the positive square root of their Gram matrix $G$. Give the ideal triple with off-diagonal moduli $1/2$ and the same phases the columns of $\sqrt{G_*}$ in those coordinates. It has the same polar basis, since $G_*$ is positive semidefinite by Section 1. If singular, its weight $\lambda$ and $J$ are zero.

The magnitude errors of the inner products are at most $1.01\delta$. Hence $\|G-G_*\|\le2.1\delta$. Let $e=\|\sqrt G-\sqrt{G_*}\|$. Then

$$
 e^2\le2.1\delta,\qquad \sqrt d\,e\le6.3\delta.
$$

The first bound follows from operator monotonicity of the square root applied in both directions. For the second, the smallest eigenvalue of $G_*$ is at least $d/9$, since its determinant is $d/4$ and the second elementary symmetric function is $9/4$. The square-root difference solves the Sylvester equation with left and right factors $\sqrt G,\sqrt{G_*}$ and right hand side $G-G_*$. For $d>0$ integrate $e^{-s\sqrt G}(G-G_*)e^{-s\sqrt{G_*}}$ over $s\ge0$ to get the claimed bound.

In ambient coordinates put $T'=[v_j-v_i/2,v_k-v_i/2]$. It differs from the ideal $T$ by at most $1.25 e$, since the two-column coefficient matrix has norm $\sqrt{3/2}$. Pairing $T'CT'^*$ with $A_i$ is the same as pairing

$$
 M_i(j,k)=[a_j,a_k]C[a_j,a_k]^*,\qquad a_j=Q_i v_j,\ a_k=Q_i v_k
$$

with it. The difference between the ideal $M$ and $T'CT'^*$ has norm at most $2(1.25)e\cdot .3\sqrt d+(1.25e)^2\cdot .56$ by the bound on $TC$ and the coefficient bounds on $C$.

Write $s_i=\operatorname{tr}A_i$. In (1), replacing the ideal compressed loss by the actual uncompressed loss in the pairing increases the upper bound by at most $2\lambda e s_i$. Indeed the actual $A_i$ annihilates its own ray and the norm of the ideal projector applied on the support of $A_i$ is at most $e$. The contribution from $-\alpha$ in this replacement is nonpositive. Also the ideal plane captures at least $(1-e^2)s_i$ of the trace. Combining these estimates using $d\le2$ and $J\le9/2$ gives

$$
 \lambda\operatorname{tr}A_i(R_i-\alpha I)
 \le\operatorname{tr}A_i M_i(j,k) + (21\delta-J/7500)s_i . \tag{2}
$$

Thus every cyclic mark has the same weight $\lambda$, which is essential to obtaining a total-loss bound.

## 4. Conditional matrix sum

We prove at every fixed mark that

$$
 \left\|\sum_{j,k\ne i,\ j\ne k} M_i(j,k)\right\|\le450\delta. \tag{3}
$$

All eight neighbors can be rephased at once to give positive inner products $\ell_j=v_i^* v_j$. Write $S_0=\sum_i P_i$, $D_0=\sum_i P_i\otimes P_i$. Let $\Pi$ project onto the symmetric square. Then

$$
 \|S_0-3I\|_F\le28\delta,\qquad
 \|D_0-3\Pi/2\|_F\le22\delta .
$$

Indeed the real Gram matrix of the nine Hermitian projectors has smallest eigenvalue at least $3/4-8\delta$ by comparison to $(3I+\mathbf1\mathbf1^\top)/4$. Thus they span, and each inner product of $S_0-3I$ with a projector is bounded by $8\delta$. This proves the first inequality. Expanding the second squared norm gives $\tfrac12\|S_0-3I\|_F^2+\sum_{i\ne j}(x_{ij}-1/4)^2$.

Let $S=\sum_j a_j a_j^*$ on the plane, summing over the eight neighbors. Then $\|S-3I_2\|\le28\delta$. Define

$$
 b=\sum_j a_j,\qquad F=\sum_j a_j a_j^\top,\qquad Z=\sum_j(a_j\otimes a_j)a_j^* .
$$

Their norms are at most $74\delta,120\delta,61\delta$ respectively. For $b$, project $S_0 v_i$ to the plane to bound $\sum_j\ell_j a_j$, then replace each $\ell_j$ by $1/2$. For $F$, apply $D_0$ to $v_i\otimes v_i$ and project both outputs to the plane, obtaining $\sum_j\ell_j^2 a_j\otimes a_j$. Replace $\ell_j^2$ by $1/4$. For $Z$, apply the same projected operator on $v_i\otimes u$ for any unit plane vector $u$, then replace $\ell_j$ by $1/2$. In each application of $D_0$ the ideal symmetric projection has zero projected output. The replacement errors per neighbor are at most $1.01\delta,\delta,1.01\delta$ respectively, before division by the replacement weight.

Set $z_{jk}=\zeta_{ijk}$ for $j\ne k$, $z_{jj}=2$, and $w_{jk}=1/2+2a_j^*a_k$. On and off the diagonal $|z_{jk}-w_{jk}|\le5\delta$. Off the diagonal compare both with $2v_j^*v_k$, using $|\ell_j-1/2|\le1.01\delta$. On the diagonal use $\|a_j\|^2=1-\ell_j^2$. The full row sums of $w$ and its entrywise square are

$$
 4+2a_j^*b,\qquad 2+2a_j^*b+4a_j^*F\bar a_j .
$$

Consequently the off-diagonal row sums of $z$ and of its entrywise square differ from $2$ and $-2$ by at most $193\delta$ and $853\delta$. These constants use up to nine terms and $|w|+|z|\le5$. Since $t^2=(1+\operatorname{Re}\zeta^2)/2$, the diagonal part of the sum in (3) differs from $2(7u_0+2u_1+5u_2/2)S$ by at most

$$
 2\cdot3.01(.151\cdot193+.027\cdot427)\delta .
$$

For the cross part, first consider $\sum_{j\ne k}p(z_{jk})a_j a_k^*$ without its adjoint. Compute the full sum with $w$ in place of $z$ and subtract the diagonal at $z=2$. Replacing $z$ by $w$ in the full sum costs at most $64\cdot5(.064+.019+5\cdot.036)\delta$. The four full sums, in the order $1,w,\bar w,w^2$, are

$$
 bb^*,\qquad bb^*/2+2S^2,\qquad bb^*/2+2FF^*,\qquad
 bb^*/4+2S^2+4Z^*Z .
$$

After subtracting the specified diagonal they are within the following combined error of the weighted sum $(-p_0+4p_1-2p_-+2p_2)S$,

$$
 .2(74\delta)^2+.2\cdot 3.01\cdot28\delta
 +.038(120\delta)^2+.144(61\delta)^2 .
$$

This uses $S^2-3S=S(S-3I_2)$. Doubling the cross estimates to include the adjoint, then adding the diagonal estimate, costs less than $450\delta$. The coefficients of $S$ cancel exactly since

$$
 7u_0+2u_1+5u_2/2-p_0+4p_1-2p_-+2p_2=0.
$$

This is checked in the cubic field. It also follows by summing $U(t)+V(t)$ with the reference moments of $1,t,t^2$ equal to $7,2,5/2$, because this quadratic vanishes at $-1,1/2$. This proves (3).

## 5. Rounding from one mark

Suppose every labelled basis in the theorem has positive total loss. The sum of the left sides of (2) over ordered distinct triples is nonnegative, by grouping cyclic orders. Put $J_i=\sum_{j,k\ne i,\ j\ne k} J(\operatorname{Re}\zeta_{ijk})$. Combining (2) and (3) gives

$$
 \sum_i s_i J_i\le7500(56\cdot21+450)\delta\sum_i s_i .
$$

Some $s_i$ is positive. Thus at one mark $m$, $J_m\le7500\cdot1626\delta$. Rephase the columns to have positive overlaps with this mark. Elsewhere the phases of the Gram matrix are precisely $\zeta_{mjk}$. Round each to a nearest odd sixth root and impose conjugate symmetry. The squared chordal error of rounding a unit $z$ is at most $|1+z^3|^2/4=2J(\operatorname{Re}z)$, because the angular error $\beta$ is at most $\pi/3$ and $1+2\cos\beta\ge2$.

Now let $G$ denote the full Gram matrix. Construct $H$ with unit diagonal, off-diagonal magnitudes $1/2$, positive off-diagonal entries in row and column $m$ and these rounded phases elsewhere. Therefore

$$
 \gamma=\|G-H\|_F\le9\delta+\tfrac12\sqrt{2J_m}<.08.
$$

Let $V_0$ contain the actual columns. Then $G^2-3G=V_0^*(S_0-3I)V_0$. Use $\|G-3I/2\|\le 3/2+28\delta$ to compare the squares of $G-3I/2$ and $H-3I/2$. This gives

$$
 \|H^2-3H\|\le(3+56\delta+\gamma)\gamma+(3+28\delta)28\delta<1/4 .
$$

Every entry is in $\tfrac14\mathbb Z[e^{2\pi i/3}]$, whose shortest nonzero modulus is $1/4$. Thus $H^2=3H$. This is a rank-three tight Gram matrix. Every distinct triple has phase an odd sixth root, since this is true away from the mark for the product of three such roots and is immediate through the mark. The determinants are zero or $3/8$. The [equality classification](../qutrit-sharp-polar/Result.md#4-equality-classification) now identifies $H$ as a Hesse Gram matrix. In detail the determinant sum is $9/4$ at every pair, giving exactly one dependent completion. A dependent triple is a trine, which can be put in coordinates $(1,-\omega^k,0)/\sqrt2$. Equal overlaps force the other rays onto the other two coordinate planes, three per plane. The dependent completions fix the remaining relative phase up to a cube root.

Write $H=W^*W$ with $WW^*=3I$. Let $P=H/3$, $C_0=V_0W^*/3$, and let $U_0$ be a unitary polar factor of $C_0$. As in the [polar stability proof](../qutrit-polar-stability/Result.md#3-recovering-a-true-hesse-gram-matrix),

$$
 \|V_0(I-P)\|_F\le\gamma/\sqrt{3-28\delta},\qquad
 \|C_0^* C_0-I\|_F\le\gamma/3.
$$

For the first inequality apply $V_0^*$ to $V_0(I-P)$ and use $H(I-P)=0$. For the second expand $W(G-H)W^*/9$. Every singular value of $C_0$ is greater than $.98$, so $\|C_0-U_0\|_F\le .51\gamma/3$. The two terms in $V_0-U_0W=V_0(I-P)+(C_0-U_0)W$ have orthogonal row supports. Therefore

$$
 \sum_i(1-\operatorname{tr}P_i P_i^{\rm Hesse})
 \le\|V_0-U_0W\|_F^2
 \le\left(\frac1{3-28\delta}+\frac{.51^2}{3}\right)\gamma^2
 <9/2500.
$$

Here the Hesse projectors are taken in the displayed alignment. Section 4 of the [local theorem](../qutrit-hesse-local/Result.md#4-arbitrary-directional-costs-near-hesse) uses its per-ray hypothesis only to give an upper bound $9/2500$ on this sum after minimization over rotations. We have that bound directly. The same 72-basis argument supplies a nonpositive total loss on three distinct labels, contradicting the assumption. This completes the proof.

## Numerical development

The first [linear radial interpolation](tangent.py) gave a negative sampled residual even at the aligned endpoint. The [quadratic version](second.py) was tested at several derivative values. The [sample log](trials.log) illustrates the failure of the first fit and the improvement at derivative $-2.65$ in the phase coordinate. Reproduce with NumPy and SciPy.

~~~sh
python tangent.py
python second.py -2.65
~~~

The exact construction uses derivative $31/4$ in the cosine coordinate and a specified weight polynomial. It does not rely on optimizing the weight on a grid.
