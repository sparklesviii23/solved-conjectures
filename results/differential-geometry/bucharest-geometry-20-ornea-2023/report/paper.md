# Kodaira dimension in a smooth real family of compact Vaisman manifolds

**Pomirleanu Vlad-Andrei**

[Research files](https://github.com/sparklesviii23/solved-conjectures/tree/main/results/differential-geometry/bucharest-geometry-20-ornea-2023/report) · Proposed proof

## Abstract

Let $M_t$ be a smooth family of compact Vaisman manifolds with real parameter $t$. The proposed proof of constancy of the Kodaira dimension uses a common differentiable description and a finite-dimensional perturbation argument. The reduction to logarithmic plurigenera invokes the cited theorem of Hu and Liu. No continuous family of Vaisman metrics is assumed.

## Introduction

### The problem

Kodaira dimension measures the growth of spaces of canonical forms. The proposed argument shows why it stays constant in a smooth real family of compact Vaisman manifolds even when the metrics are chosen separately. It makes explicit where a recent theorem on logarithmic plurigenera is needed.

### Method

The family is smooth over a real parameter, while the invariance theorem used in the proof is formulated over a complex base. A local deformation argument connects these settings. Constancy along the full real parameter then follows from local constancy.

## Statement of the problem

[Ornea–Verbitsky, Conjecture 6.4](https://arxiv.org/pdf/2301.01077) concerns a smooth family of compact Vaisman complex manifolds parametrized by $\mathbb R$. The argument shows that $\kappa$ is constant. **No continuous choice of Vaisman metrics is assumed.** The argument uses as an external theorem [Z. Hu and K. Liu, Theorem 1.1, p. 1](https://arxiv.org/pdf/2611.34933), a recent preprint asserting invariance of log plurigenera over a connected complex base for a proper holomorphic submersion with connected compact Kähler fibers and relative SNC boundary with coefficients in $[0,1]$. The proof below depends on that result, whose proof is not certified here. The other major geometric input is algebraicity of the central rank-one Vaisman cone.

This proof develops [the archived reduction](https://github.com/sparklesviii23/solved-conjectures/blob/main/results/differential-geometry/bucharest-geometry-20-ornea-2023/closing_gaps.md) and [the transfer argument](https://github.com/sparklesviii23/solved-conjectures/blob/main/results/differential-geometry/bucharest-geometry-20-ornea-2023/proof_attempt.md). In particular the argument uses generalized spectral subspaces throughout the perturbation, so only the **central** deck map needs to be semisimple. This avoids inferring semisimplicity of a fixed cover from the existence of some other Vaisman cover.

## 1. Central geometry

Work near $t=0$ after translation, identify the compact differentiable manifolds smoothly there and write $I_t$ for the complex structures. First assume complex dimension $n\ge3$ and strict Vaisman type. Use [the book, Theorems 8.7, 12.50, 16.14](https://arxiv.org/pdf/2208.07188v6) and [Ornea–Verbitsky, Theorem 6.3 and §7](https://arxiv.org/pdf/2208.05833) at zero. Choose a rank-one Vaisman metric. Its connected cyclic Kähler cover $U$, with contracting deck generator $\gamma$, completes to a normal affine Stein cone $C=U\cup\{o\}$. The coordinate algebra $R$ consists of $\gamma^*$-finite holomorphic functions. The action there is semisimple, its nonconstant eigenvalues have modulus below 1 and eigenspaces are finite dimensional. One way to see the last two facts from diagonal coordinates is to use finite eigenfunction generators vanishing at $o$ and to observe that only finitely many monomials can have eigenvalue of modulus above any fixed positive threshold. Normality gives holomorphic extension across the point. In particular every generalized eigenfunction on $U$ is covered by this description. The argument keeps the same differentiable cover for all $I_t$.

Choose a positive integral grading commuting with $\gamma$: on the finitely generated group of generator eigenvalues approximate the homomorphism $-\log|\cdot|$ by a rational one positive on these eigenvalues and clear denominators. Relations split by eigenvalue, so the resulting $\mathbb C^*$ action is well defined. The punctured cone is a principal orbifold $\mathbb C^*$ bundle over a projective orbifold $X$ of dimension $n-1$, with the convention that functions of weight $j$ are sections of $L^j$ for an ample orbifold line $L$.

Let $F_\nu$ denote the flat holomorphic line whose sections are functions satisfying $\gamma^*f=\nu f$ for $\nu\in\mathbb C^*$. At $t=0$ there is $0<r<1$ such that
\[
  h^1(M_0,F_\nu)=h^0(M_0,F_\nu)\qquad(0<|\nu|<r).                  \tag{1}
\]
Indeed the cyclic Cartan–Leray exact sequence expresses $H^1$ as an extension of the kernel of $\gamma^*-\nu$ on $H^1(U,\mathcal O)$ by the cokernel on $H^0(U,\mathcal O)$. Apply this separately in each circle weight. This computation can be made on an equivariant Čech double complex using the Stein opens of the cone where each of the diagonal coordinate generators is nonzero and the two-term cyclic resolution. Their intersections are invariant and Stein. Circle averaging is a commuting chain projection, and a weight-$j$ section on these opens descends to a section of $L^j$. The quotient charts are affine with finite stabilizers, so this computes $H^i(X,L^j)$. On the compact quotient $M_0$ the cohomology is a finite-dimensional representation and the weight projections exhaust it. This step requires no algebraic direct sum decomposition of arbitrary analytic cohomology on $U$.

Only finitely many $j$ have $H^1(X,L^j)\ne0$, by Serre vanishing and Serre duality using $n-2>0$. For orbifolds one may use a common power of $L$ descending to an ample line on the coarse space, with finitely many residue classes of exponents and exact finite-group invariants. Choose $r$ below the moduli of all eigenvalues on this finite list. On $H^0(X,L^j)$ kernel and cokernel dimensions agree, proving (1).

## 2. A finite-dimensional perturbation calculation

Choose a real smooth function $\tau$ on $U$ with $\gamma^*\tau=\tau+1$, writing $d\tau=\pi^*\beta$ for the corresponding closed one-form on the compact quotient. Locally in $\nu\ne0$ multiply lifted sections by $e^{\tau\log\nu}$. In this gauge the Dolbeault differential on functions is $D(t,\nu)=\bar\partial_t+(\log\nu)\beta_t^{0,1}$, with the analogous next differential $D_1$ and $D_1D=0$. Identify nearby bundles smoothly.

Fix an eigenvalue $0<|\nu_0|<r$ with multiplicity $m$ at zero. The claim is the sum of **generalized** holomorphic eigenspaces for eigenvalues in a small disc $D_*$ about $\nu_0$ has dimension $m$ for all nearby $t$, and admits a continuous basis in $C^1$ on compact sets. For a noneigenvalue the statement is the zero-dimensional one.

Use the central Hodge splitting in degree one into $\operatorname{im}D_0$, the harmonic space $H^1$, and $\operatorname{im}D_{1,0}^*$, with $D_0=D(0,\nu_0)$. Write $H^0=\ker D_0$. The projection onto $\operatorname{im}D_0$ of $D$ restricted to $(H^0)^\perp$ is invertible to that image by small perturbation, in Sobolev orders $s\to s-1$ with $s>n+3$. Thus there is a graph $B(t,\nu):H^0\to H^0\oplus(H^0)^\perp$ with first component the identity, such that $DB=\Phi+N$ takes values in $H^1\oplus\operatorname{im}D_{1,0}^*$. All operators so obtained are continuous in $t$, holomorphic in $\nu$. By (1) $\Phi$ is square of size $m$. On the coexact summand the elliptic estimate gives
\[
 \|Nv\|_{s-1}\le C\|D_{1,0}Nv\|_{s-2}
 \le o(1)(\|Nv\|_{s-1}+\|\Phi v\|_{s-1}),
\]
using $D_1DB=0$ and $D_{1,0}\Phi=0$. Hence $N\Phi^{-1}$ extends holomorphically wherever $\det\Phi$ has isolated zeros.

At the central pair $\Phi=0$ and $\partial_\nu\Phi$ is multiplication by $\nu_0^{-1}\beta^{0,1}$ followed by harmonic projection. It is injective: if $\beta^{0,1}v=D_0w$, the holomorphic function $e^{\tau\log\nu_0}(w-\tau v)$ is a generalized eigenfunction with first defect $-\nu_0 e^{\tau\log\nu_0}v$. Central semisimplicity forces $v=0$. Thus the central determinant has a zero of exact order $m$. On shrinking $D_*$, Rouché gives exactly $m$ nearby zeros counted with multiplicity and none on its boundary.

The total dimension of generalized eigenfunctions above these zeros is at most $m$. To verify the count at $\lambda$ write $T=\gamma^*-\lambda$, take $T^l f=0$, and form
\[
 \sum_{j=0}^{l-1}(\nu-\lambda)^{-j-1}T^j f .
\]
This principal part is $\nu$-equivariant modulo holomorphic terms, by telescoping. After multiplying by $e^{-\tau\log\nu}$ it descends coefficientwise to the compact manifold and is annihilated by $D$ modulo holomorphic terms. This is an injective map on generalized eigenfunctions because the gauge is invertible on principal parts and the original residue was $f$. By the graph construction it is uniquely determined by its $H^0$ projection, a principal part annihilated by $\Phi$ modulo holomorphic terms. The dimension of the latter space is $\operatorname{ord}_\lambda\det\Phi$ by the local Smith form. The same calculation excludes any other eigenvalues in the disc.

For the matching lower bound integrate the operator
\[
 \frac1{2\pi i}\int_{\partial D_*}
 e^{\tau\log\nu} B(t,\nu)\Phi(t,\nu)^{-1}\,d\nu
 \quad\text{on }H^1.
\]
The output is holomorphic on $U$ since its $\bar\partial_t$ integrand is $e^{\tau\log\nu}(1+N\Phi^{-1})$. Residues are generalized eigenfunctions by $\nu$-equivariance. At zero this operator is injective by invertibility of $\partial_\nu\Phi$, hence stays injective by continuity on a fixed compact fundamental band. This proves the claim. If $m=0$ one uses the invertible projection on the complement directly.

## 3. A common grading for embedded punctured cones

Let $I$ be the sum of central eigenspaces of modulus less than $r$ and $S=\mathbb C+I$. The ideal $I$ in $R$ is primary to the vertex ideal because sufficiently high monomials in the nonconstant generators belong to it. Then $R/I$ is finite dimensional, so $R$ is finite over $S$ and $S$ is finitely generated by Artin–Tate. For $g\in I$, $R_g=S_g$. Thus the map of cones given by $S$ embeds the punctured cone and is an isomorphism there to its image. Take entire finitely many eigenblocks $R[c_i]$ generating $S$, $0<|c_i|<r$.

Use the preceding bases in disjoint discs about $c_i$ to form maps $P_t:U\to\mathbb C^N$ satisfying $P_t\gamma=A_tP_t$. The block diagonal matrices $A_t$ are continuous by evaluation in a basis at finitely many points. At zero each block is scalar. For nearby $t$, $\|A_t^j\|\le Cq^j$ for $j\ge0$ and some $q<1$. The maps embed $U$ properly into $\mathbb C^N\setminus0$. Indeed on a compact fundamental band the norms of the images have uniform positive lower and finite upper bounds and the maps remain immersions. Any coincidence between translates reduces, after interchanging points, to one with a uniformly bounded nonnegative translate by the contraction estimate. On the resulting fixed compact set injectivity persists by convergence in $C^1$ to an embedding. Properness also follows since $\|A_t^{-j}v\|\ge\|v\|/(Cq^j)$. Let $Y_t$ be the image with the origin added. This is a closed irreducible analytic set by Remmert–Stein.

Grade the polynomial ring in the coordinates by the group generated by the **central** $c_i$, giving a coordinate in block $i$ degree $c_i$. Denote its degree-$c$ part by $Q_c$, finite dimensional since $|c_i|<1$. Choose a positive integral grading $w$ on these blocks by the rational approximation above. Take the finite set of group degrees $c$ of homogeneous generators of the central ideal of $Y_0$. For each such $c$ the evaluation of $Q_c$ at zero surjects onto $R[c]$, since every monomial has modulus of degree below $r$ and $S$ contains the full eigenblock. For nearby $t$ evaluations of $Q_c$ lie in the persistent generalized eigencluster about $c$: products of generalized eigenfunctions have generalized product eigenvalues, and there are only finitely many monomials under consideration. The rank is at most $\dim R[c]$ and at least this by continuity. The kernels thus vary continuously with constant dimensions.

The common zero set of these finitely many moving kernels is $w$-homogeneous and contains $Y_t$. Its dimension at the origin is at most $n$ by upper semicontinuity of local fiber dimension on the incidence variety over the product of Grassmannians, since at zero the equations generate the whole ideal. Every component passes through the origin by positive weights and connected scaling. Thus $Y_t$ is a component, and is algebraic and invariant under the fixed weighted scaling $\rho$. For this conclusion the analytic and algebraic components agree, since an irreducible complex algebraic variety has connected smooth locus. Block diagonality gives $A_t\rho=\rho A_t$. No Zariski closure of the deck maps has been assumed constant.

## 4. Transfer of Kodaira dimension

Choose $0<q_0<1$. The quotients $Z_t=(Y_t\setminus0)/\langle\rho(q_0)\rangle$ are compact smooth submanifolds of one weighted Hopf manifold $H$. The elliptic group $E=\mathbb C^*/q_0^{\mathbb Z}$ acts with finite stabilizers, giving a projective orbifold $X_t=Z_t/E$ in weighted projective space. The vertical canonical bundle is trivialized by the infinitesimal action.

A connected complex Lie group on a compact complex manifold acts trivially on every pluricanonical space. The integral of the density $|s|^{2/k}$ for a $k$-canonical section is invariant and comparable to any norm raised to $2/k$ by finite dimensionality. The resulting bounded holomorphic representation is constant along every complex one-parameter subgroup by Liouville. Thus $E$ invariance identifies the pluricanonical spaces of $Z_t$ and the orbifold $X_t$. Applying the same observation to the weighted scaling on $M_t$ and lifting to the common punctured cone identifies the pluricanonical ring of $M_t$ with the $A_t$-invariant part of the one for $Z_t$.

Some power $A_t^d$ acts trivially on the latter ring: the Zariski closure of its powers in the block linear group preserves the algebraic cone, acts on $Z_t$, and has finitely many components. Its identity component acts trivially by the preceding argument. Thus
\[
 P_k(M_t)\le P_k(Z_t)\le d\,P_{dk}(M_t).
\]
For the second inequality take a largest eigenspace and multiply it by the $(d-1)$st power of a nonzero member, giving an injection into invariant sections. The all-zero case is immediate. Therefore $\kappa(M_t)=\kappa^{\rm orb}(X_t)$.

## 5. From a real path to holomorphic log-smooth families

The embedded $Z_t$ are $C^1$-small graphs over $Z_0$ in $H$. This follows from the embedding convergence on compact sets: the inverse images of a fixed compact $\rho(q_0)$-fundamental annulus lie in finitely many original deck bands uniformly by the two bounds in §3. Hence they determine nearby points in the Douady space of $H$, by its local description by holomorphic graphs. They belong to the analytic fixed locus of $E$. Use a small reduced representative there with smooth fibers of the universal family. Each nearby point is joined to the central point by a chain of holomorphic discs in this representative. Indeed take local finite projections of the irreducible germs to balls with the central point the full central fiber. Lift a line disc through the two projected points and normalize its curve components. The component containing the chosen point maps finitely onto the disc and meets the central fiber. Coordinate discs on its normalization give the chain.

Over each disc the universal family is flat with smooth fibers, hence smooth. Its fiberwise proper elliptic action has finite stabilizers. A local holomorphic transverse slice at an orbit can be chosen invariant under its finite stabilizer and submersive to the disc by averaging linearizing coordinates, keeping the base parameter fixed. The inverse function theorem for the orbit action and properness give a quotient chart by just this finite stabilizer. Thus the quotient orbifold is locally a product over the disc. Its coarse family is projective in weighted projective space, with branch boundary $\Delta$ of multiplicities $1-1/e$ along generic order-$e$ divisors. The pair is locally a finite quotient of a smooth space with the canonical divisor formula, hence klt with relative $\mathbb Q$-Cartier log canonical class.

Apply functorial projective log resolution to the pair over a smaller disc. Compatibility with smooth pullbacks and the product charts make the resolution $\pi:\mathcal Y\to\mathcal X$ smooth over the disc with relative SNC divisors. Write
\[
 K_{\mathcal Y/D}+B=\pi^*(K_{\mathcal X/D}+\Delta)+F
\]
by separating positive and negative discrepancies, with $B,F\ge0$ disjoint in components, $F$ exceptional and coefficients of $B$ below 1. Fibers of the resolution are smooth connected projective varieties. All hypotheses of Hu–Liu Theorem 1.1 quoted above hold. For sufficiently divisible $m$ the section space of $m(K_{Y_s}+B_s)$ equals the orbifold $m$-canonical space downstairs. Indeed $\pi_*\mathcal O(mF_s)=\mathcal O$ on a normal target, and the change of coordinates $x=z^e$ verifies the branch rule in codimension one. Reflexivity gives the extension across higher codimension. A common denominator exists locally by compactness and product charts. Constancy for these multiples suffices for Iitaka dimension by passage to a Veronese ring. This proves constancy along each disc, hence near zero on the real path.

For surfaces use [Iitaka, *Deformations of compact complex surfaces II*, p. 247](https://doi.org/10.2969/jmsj/02220247), passing from nearby complex structures to the reduced Kuranishi germ and then to holomorphic discs as above. Curves have constant genus. If zero Lee forms are admitted in the definition, Kähler fibers form a separate case by the odd first Betti number of compact strict Vaisman manifolds and the even one of compact Kähler manifolds. Then use Kähler stability in the Kuranishi family and Hu–Liu with empty boundary. Local constancy proves constancy on $\mathbb R$.

**Scope of the proof.** Check the determinant count in §2 by mapping each nilpotent tower to its principal part and by the contour lower bound. Check the transfer on a disconnected cyclic closure using the power $d$ in §4. Simply applying a complex deformation theorem to the given smooth real path, or assuming that the Zariski closure is fixed, would leave a gap. The next independent check is the cited preprint's log-plurigenus theorem in the projective SNC setting. This argument claims constancy of $\kappa$, not of every $P_k(M_t)$.

## References and supporting material

Liviu Ornea, Misha Verbitsky, *Holomorphic tensors on Vaisman manifolds* (2023), [arXiv:2301.01077](https://arxiv.org/abs/2301.01077).

[Problem statement](../problem.md) · [Earlier material](../README.md)
