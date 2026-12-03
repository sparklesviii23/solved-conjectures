# Track 1 · Harmonic magic kernel on the qutrit flag space

The three listed inputs, read as convexity, specified tight-frame contact heights, and geometric harmonic moments, permit a strictly negative orthogonal-triangle sum at every $0\le v<1$. The counterexample satisfies the geometric moment identities at every degree. A second test retains the physical trace normalization and makes the invariant-kernel gate explicit as a finite linear program. That program fails on all benchmarks at $3/4$ and $t_3$.

## Gate 0 · The three listed inputs

Let $\omega$ be a primitive cube root of unity. The nine Hesse unit rays have representatives $(e_{g+1}-\omega^j e_{g+2})/\sqrt2$, with coordinates modulo three and $g,j\in\{0,1,2\}$. Their projectors satisfy

$$
\frac13\sum_a P_a=I,\qquad
\operatorname{Tr}(P_aP_b)=\frac14\quad(a\ne b).
$$

For $0\le v<1$, prescribe $s_a=1$, write $\alpha=(1-v)/3$, and take

$$
f_v(u)=\alpha-8\bigl(1-\max_a\operatorname{Tr}(P_a uu^\dagger)\bigr).
$$

This is a supremum of affine functions of $uu^\dagger$ with $f_v(\psi_a)=\alpha>0$ at all nine contacts. The Hesse frame also supplies the full Haar second-moment design with weights $c_a/3=1/9$. Indeed, $M=\sum_a P_a^{\otimes2}/9$ has support on the six-dimensional symmetric subspace, unit trace, and $\operatorname{Tr}M^2=(9+72/16)/81=1/6$. Equality in the trace-square inequality gives $M=(I+\mathsf F)/12$, where $\mathsf F$ swaps the tensor factors. Sampling the orthogonal triangle from actual Haar flags gives the exact flag moments, including

$$
\mathbb E Q_r=I/3,\qquad
\mathbb E Q_r\otimes Q_r=(I+\mathsf F)/12,\qquad
\mathbb E Q_r\otimes Q_s=(3I-\mathsf F)/24\quad(r\ne s).
$$

For orthogonal unit vectors $u,w$ and arbitrary labels $a,b$, set $P_u=uu^\dagger$ and $P_w=ww^\dagger$. Then

$$
\begin{aligned}
\operatorname{Tr}(P_aP_u)+\operatorname{Tr}(P_bP_w)
 &\le 1+\operatorname{Tr}((P_a-P_b)P_u)\\
 &\le 1+\sqrt{1-\operatorname{Tr}(P_aP_b)}
 \le 1+\sqrt3/2.
\end{aligned}
$$

The first inequality uses $P_w\preceq I-P_u$. The last inequality includes repeated labels. Apply this to the maximizing labels of the first two columns and use $\operatorname{Tr}(P_aQ_3)\le1$ for the third. Every orthonormal basis satisfies

$$
\sum_{r=1}^3 f_v(u_r)
\le 1-v-8(1-\sqrt3/2)<0.
$$

The strict sign follows from $49>48$.

Any moment relaxation whose constraints are consequences of the three listed inputs has this actual distribution as a feasible counterexample. Thus those inputs certify no visibility in $[0,1)$, already at Gate 0. This conclusion uses their literal information content. The trace relation $s_a=\operatorname{Tr}A_a$ of the physical dual problem couples each contact height to the slope of its supporting function. For the displayed counterexample the supporting matrices are $8(I-P_a)$, with trace $16$, while the prescribed contact traces are $1$. A physical moment model that includes the trace relation needs a separate test.

## Gate 0 · Fixed invariant linear kernel with physical dual costs

Write $X=U(3)/T^3$ for the space of ordered orthogonal projective triangles. Consider a fixed auxiliary density $K$ in the real span of products of three harmonics of degrees at most six, restricted to $X$. Impose diagonal $U(3)$-invariance, $K\ge0$, and $\int_XK\,d\mu=1$ for Haar probability $\mu$. The certificate for a physical input $\phi$ is the linear inequality

$$
\sup_K \int_X K(U)\bigl(\phi(u_1)+\phi(u_2)+\phi(u_3)\bigr)\,d\mu(U)\ \ge\ 0.
$$

Each $K$ has a finite expansion. Since the group acts transitively on $X$, invariance reduces the linear program to a scalar $K=1$. A sum-of-squares restriction contains this same constant. The certificate is therefore exactly the sign test on $3\mathbb E_{\mathbb{CP}^2}\phi$, independent of the degree bound. The same conclusion holds for an invariant positive linear functional on the flag space normalized on constants, by averaging the argument of the functional over the group. Polynomial kernels in additional variables, or auxiliary objects that depend jointly on the contact data and the flag, can express other tests. Their physical feasibility is unresolved here.

For a contact with $s_a=\operatorname{Tr}A_a$ and $A_a\succeq s_a e_a(I-P_a)$, write $x_a=\operatorname{Tr}(P_a uu^\dagger)$. For a fixed Haar column, $\Pr(1-x_a<t)=t^2$ for $0\le t\le1$. For any cutoff $b$ with $r_a=(\alpha s_a-b)/(s_a e_a)\in[0,1]$,

$$
\mathbb E\phi
\le b+\sum_a \mathbb E\bigl[s_a(\alpha-e_a(1-x_a))-b\bigr]_+
=b+\frac13\sum_a s_a e_a r_a^3.
$$

For nine labels with $s_a=1$ and common $e>0$, choosing $b=\alpha-e/3$ gives $\mathbb E\phi\le\alpha-2e/9$. This holds for any nine contact rays, with any tight-frame weights.

| Benchmark | Physical costs used | Exact upper bound for $\mathbb E\phi$ at $3/4$ |
| --- | --- | --- |
| B1 · Isotropic Hesse | $(I-P_a)/2$ | $-1/36$ |
| B2 · Mixed Hesse | $e(I-P_a)+(1-2e)R_g$, $e=79/200$ | $-1/225$ |
| B2 · Rank-one Hesse | $R_g=e_ge_g^\dagger$ at each ray missing $e_g$ | $-1/36$, equality |
| B3 · $m=63/100$ | Archived flux, eigenspectra and contact traces | $<-1/50$ |
| B4 · $0.789921$ first-power frame | Isotropic lift $(I-P_a)/2$ of the archived nine rays | $-1/36$ |
| B4 · $0.623243$ squared-law counterexample frame | Isotropic lift $(I-P_a)/2$ of the archived nine rays | $-1/36$ |

For the B2 rank-one case, $\phi=\alpha-\min_g |u_g|^2$. The minimum of three coordinates uniform on the probability simplex has survival function $(1-3t)^2$ on $[0,1/3]$, so its mean is $1/9$. For B3, the archived tuple uses $e=(48,50,49)/100$ on its respective support planes, each with three phases. The small trace occurs in the first plane, where its frame weight is $6/25$. The other eight traces are $1187/1150$. With $b=-1/12$ the cap bound is $-11190911593452684967/470472169204967731200$. [Archived tuple](../../qutrit-moment-profile/moments/shared_tuple.py)

The B4 entries adopt a physical cost lift of two ray-only benchmarks. The cap bound applies to those rays directly as a universal nine-label inequality. [First-power ray frame](../../qutrit-partition-lemma/Result.md) · [Squared-law ray frame](../../qutrit-d2-global/Result.md)

All six entries stay strictly negative at $t_3$ by monotonicity in $v$. The comparison $t_3>3/4$ follows from $4(7/8)^3-3(7/8)<1/2$ and the monotonicity of $4x^3-3x$ for $x>1/2$. The Hesse test alone gives an upper bound of $2/3$ for the universal visibility of this linear program. There is also a smaller physical upper bound $5/12$ from an orthogonal three-ray frame with isotropic trace-one costs. For that frame, $\mathbb E\max_g |u_g|^2=11/18$ by integrating $3(1-t)_+^2-3(1-2t)_+^2+(1-3t)_+^2$. Its Haar sign changes exactly at $5/12$. These are upper bounds for the specified linear program. An exact universal optimum for physical inputs would require a matching lower bound.

## Contact reduction for the physical problem

For Hermitian support witnesses $W_a$ and $v>0$, put $B_a=vW_a+\alpha\operatorname{Tr}(W_a)I$. The maximum of $\sum_a\operatorname{Tr}(B_a E_a)$ over all POVMs $E$ is $\operatorname{Tr}Y$ for an optimal dual matrix $Y\succeq B_a$ for all $a$. This finite SDP has strict primal and dual feasible points. Complementary slackness gives $(Y-B_a)E_a=0$. Spectrally refine each nonzero $E_a$ into rank-one effects $c_aP_a$ with copies of the same witness on each refined label. Labels of zero effects may be dropped because the maximum over projective assignments can only decrease when those labels are removed. Set $A_a=Y-B_a$ and $s_a=\operatorname{Tr}A_a$. Then $A_a\succeq0$, $A_aP_a=0$, and

$$
v\langle u,W_a u\rangle
=\langle u,Yu\rangle-\alpha\operatorname{Tr}Y
 +\alpha s_a-\langle u,A_a u\rangle.
$$

The support of the projective-simulable set is the maximum over bases and deterministic assignments of labels to columns, with repeated labels allowed. Summing the displayed identity over columns after maximizing over labels gives $v\operatorname{Tr}Y+\max_U\sum_r\phi(u_r)$. Thus the contact inequality implies the support inequality for every witness. Conversely, each tight physical contact tuple defines $B_a=-A_a$ with noisy-POVM support $0$, attained by $c_aP_a$. Taking $W_a=(\alpha s_a I-A_a)/v$ inverts the depolarization on the witnesses. Universal projective simulability consequently implies the same contact inequality. A zero contact trace makes $A_a=0$ and hence $\phi\ge0$, so the positive-trace case suffices.

## Spectrum

Let $\mathcal H_k$ be the restrictions to unit vectors of the kernel of $\Delta=\sum_{a=1}^3\partial_{z_a}\partial_{\bar z_a}$ on bihomogeneous polynomials of degree $(k,k)$. The dimension is $(k+1)^3$. A stabilizer average about a fixed $u$ makes a harmonic zonal and preserves its value at $u$. Zonal polynomials of degree $k$ are orthogonal to the lower-degree polynomials for $x=|\langle u,w\rangle|^2$, which has Haar density $2(1-x)$. Their normalized representative is

$$
\frac{J_k(x)}{J_k(1)},\qquad J_k(x)=P_k^{(1,0)}(2x-1)
=\sum_{a=0}^k(-1)^{k-a}\binom{k}{a}\binom{k+a+1}{a}x^a.
$$

Orthogonality averaging evaluates this stabilizer average at $x=0$. As $J_k(0)=(-1)^k$ and $J_k(1)=k+1$, the eigenvalues at $k=0,\ldots,6$ are $1,-1/2,1/3,-1/4,1/5,-1/6,1/7$.

## Exact ordered-triangle harmonic tensor

For the three zonals about any common axis, their three arguments $x_1,x_2,x_3$ are the squared moduli of one Haar row, uniform on the simplex. Writing $J_i(x)=\sum_a j_{ia}x^a$, every common-axis coefficient is

$$
C^{\rm zonal}_{ijk}=\sum_{a,b,c} j_{ia}j_{jb}j_{kc}
\frac{2a!b!c!}{(a+b+c+2)!}.
$$

There are 84 common-axis coefficients up to column permutation. For example, $C^{\rm zonal}_{011}=-1/4$, $C^{\rm zonal}_{111}=1/5$, and $C^{\rm zonal}_{666}=-100393/11316305$. [Rational table](zonal-triangle.csv)

An axis for each argument or an arbitrary harmonic on each column requires a tensor with vector indices. Use independent polynomial variables $z,w$, specialize $w=\bar z$ on evaluation, and write $R=z\cdot w$. For each $k\le6$, the basis is

$$
H_{ab}(z,w)=\sum_{l=0}^k
  \frac{(-1)^l(2k+1-l)!}{l!(2k+1)!}\,R^l\Delta^l(z^a w^b),
\quad |a|=|b|=k,\quad \min(a_3,b_3)=0.
$$

The formula gives the harmonic representative modulo $R$, by the product rule $\Delta(R^l F)=R^l\Delta F+l(2k+2-l)R^{l-1}F$ for $F$ of bidegree $(k-l,k-l)$. Eliminating $z_3w_3$ modulo $R$ gives the displayed monomial basis in the quotient. Each $\mathcal H_k$ therefore has a rational basis of size $(k+1)^3$, with a total of 784 basis functions through degree six.

Expand the three harmonics into monomials and view each $z_a w_b$ as a projector entry. For every monomial of the third projector use $Q_3=I-Q_1-Q_2$ and expand. For a resulting product of $m$ entries of $Q_2$, conditional on $Q_1$, replace that product by

$$
\mathbb E\left[\prod_{p=1}^m (Q_2)_{a_pb_p}\mid Q_1\right]
 =\frac{1}{(m+1)!}\sum_{\pi\in S_m}
      \prod_{p=1}^m (I-Q_1)_{a_p b_{\pi(p)}}.
$$

This follows by expressing the uniform projective vector in the rank-two range of $I-Q_1$ as a normalized complex Gaussian. The Gaussian entry moments pair each unbarred factor with a barred factor. Dividing by the radial moment $(m+1)!$ gives the displayed expression. Expand it as a polynomial in $Q_1$, and replace each $z^a\bar z^b$ by $0$ when $a\ne b$ and $2a_1!a_2!a_3!/(|a|+2)!$ otherwise. The latter step is Haar phase averaging followed by the simplex moment. This yields the tensor over all triples of harmonic basis elements, including independently chosen zonal axes by polynomial contraction. The same one-column moments give the Hermitian Gram matrix for changing to an orthonormal harmonic basis.

The verifier computes arbitrary tensor entries using exact fractions. It checks the dimensions and harmonic projection for all 784 basis elements, independently evaluates all 84 common-axis contractions by both the projector calculation and the simplex formula, checks a nonzonal cyclic contraction, and replays the exact Gate 0 inequalities. [Standard-library verifier](verify_track1.py)
