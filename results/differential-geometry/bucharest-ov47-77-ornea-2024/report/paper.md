# Poisson tensors on quasi-regular Vaisman manifolds

**Pomirleanu Vlad-Andrei**

Bucharest report 442 · 25 December 2026 · Criterion and reduction

**Abstract.** A holomorphic Poisson tensor on a quasi-regular Vaisman manifold must satisfy compatibility conditions to descend to the base. Local equations give a test for descent. A separate example shows why the proposed weak Fano conclusion needs additional hypotheses.

## Question and argument

**Scope.** [Question 47.77](https://arxiv.org/abs/2208.07188) asks for existence on linear Hopf manifolds for a symplectic homothety, and for descent, classification and a weak Fano implication in the quasi-regular case. The first is affirmative by the prior OV47-77 construction. In Jordan blocks take the direct sum of the polynomial algebras of the individual blocks. It commutes with the deck map, has dimension equal to the ambient dimension, and simultaneous cyclic vectors form a dense open set. Pairing successive linear vector fields from a basis gives a sum of wedges of commuting fields, hence a maximal generic rank invariant Poisson tensor.

**Exact descent criterion.** A quasi-regular Vaisman fibration is an orbifold principal elliptic bundle. Use local additive elliptic coordinates $s_i$ with $s_j=s_i+g_{ij}(x)$, where only the well-defined differentials of the transitions enter. Set $Z=\partial_s$. In these charts coefficients of any holomorphic bivector are constant on the compact elliptic fibers. Thus every such bivector has local expression
\[
 \sigma=\beta+Z\wedge v_i
\]
using the *local* product lift. The horizontal $\beta$ is a global bivector on the orbifold. With $\beta^\sharp(\alpha)=\iota_\alpha\beta$, the necessary and sufficient transition and Jacobi equations are
\[
 v_j-v_i=\beta^\sharp(dg_{ij}),\qquad [\beta,\beta]=0,\qquad \mathcal L_{v_i}\beta=0 .
\]
Indeed each local coordinate vector in chart $i$ becomes its chart-$j$ counterpart plus $\partial g_{ij}\, Z$. Expansion gives the transition rule, and horizontal and vertical components of the Schouten square give the remaining equations. Impose these also on orbifold chart arrows. In dimension $2m$ generic full rank means $v_i\wedge\beta^{m-1}$ is not identically zero by expanding $\sigma^m$. In dimension $2m+1$ maximal rank means $\beta^m$ or $v_i\wedge\beta^{m-1}$ is nonzero somewhere. This is a classification by base data and the elliptic transition class, not an enumeration of all possible bases.

**Why the proposed global split fails.** Bivectors have no natural contravariant pullback along a submersion. With the Vaisman horizontal distribution the residual projected vector need not be holomorphic. For the scalar Hopf threefold over $\mathbb P^2$, put $E_j=z_j\partial_{z_j}$, $Z=\sum E_j$ and take $E_1\wedge E_2$. Horizontal projection for the standard metric subtracts $h_j Z$ from $E_j$, where $h_j=|z_j|^2/\sum|z_k|^2$. The vertical coefficient downstairs is $h_1\bar E_2-h_2\bar E_1$, using bars for *projected* fields. It is not holomorphic: the projected fields are a holomorphic frame on the dense torus and the coefficients are nonconstant real functions. Thus the claimed formula with a global holomorphic $\rho$ fails for that canonical lift.

**Weak Fano is false.** Take $X=\mathbb F_3\times\mathbb P^1$, a smooth projective toric threefold. On the negative dual $L^{-1}$ of a torus-linearized ample bundle remove the zero section and divide by a scalar contraction. This is a regular Vaisman fourfold by the standard circle bundle construction (a positive metric on $L$ yields the Kähler cone on its dual). Three lifted torus generators and the vertical Euler generator commute, descend, and frame the dense four-torus upstairs before the cyclic quotient. Pair them to get a holomorphic Poisson tensor of generic rank four. Yet $-K_X$ has degree $2-3=-1$ on the negative section of $\mathbb F_3$ times a point by adjunction. The base is not weak Fano. The criterion requires the bundle as well as the orbifold, and does not settle a separate general classification of nonlinear Hopf manifolds.

## Sources and evidence

[Original question](https://arxiv.org/abs/2208.07188) · [Problem statement](../problem.md) · [Earlier material](../paper.pdf)
