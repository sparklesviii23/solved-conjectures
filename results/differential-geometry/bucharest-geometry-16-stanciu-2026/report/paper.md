# Products of positive-dimensional compact complex spaces

**Pomirleanu Vlad-Andrei**

[Research files](https://github.com/sparklesviii23/solved-conjectures/tree/main/results/differential-geometry/bucharest-geometry-16-stanciu-2026/report) · Proposed proof

## Abstract

Let $X,Y$ be connected compact complex spaces of positive dimension. Under the local-potential definition of a locally conformally Kähler metric, the proposed proof excludes a strict structure on $X\times Y$. Normalized positive trace functionals on the factors control the mixed terms. The argument allows reducible local germs. It also applies componentwise when every component of each factor has positive dimension.

## Introduction

### The problem

The product of two connected compact complex spaces of positive dimension cannot carry a strict locally conformally Kähler structure under the stated definition. The proposed obstruction uses positive currents on the factors and allows singularities without assuming local irreducibility.

### Method

Restriction to one factor controls the Lee class in that direction. Pairing the mixed equation with positive closed functionals on both factors then links the two restrictions. This formulation avoids a smoothness assumption on the whole product.

## Statement of the problem

[Stanciu's final question, p. 7](https://arxiv.org/pdf/2609.05964) asks whether $X\times Y$ can carry a strict LCK structure for positive-dimensional compact complex spaces $X,Y$. For **connected** factors the answer is no, without local irreducibility. The same holds if every connected component of each factor has positive dimension. The argument uses [Preda–Stanciu, §2.1, pp. 4–5](https://arxiv.org/pdf/2109.01000), which takes connected spaces and smooth strictly plurisubharmonic local Kähler potentials. At the end the argument gives the exception if one instead accepts disconnected factors with zero-dimensional components. Strict means that the Lee class is nonexact. Weak structures allowed to degenerate on analytic sets are outside the claim.

The following proof rechecks and extends the [earlier positive-current argument](background-491-research.md), in particular the restriction to strata, the positive trace normalization, and the final treatment of loops through singular points.

## Reductions

Local LCK data give local Kähler forms glued by positive locally constant multipliers, i.e. a Kähler form with values in a positive flat real line. Its character on $\pi_1(X\times Y)$ factors into the two restrictions. Smooth positive trivializations of the two flat lines exist by a partition of unity in positive frames. Their product expresses the structure as a smooth positive form $\Omega$ such that
\[
 d\Omega=(\alpha+\beta)\wedge\Omega
\]
where $\alpha,\beta$ are closed forms from $X,Y$, each given by smooth local primitives differing by real constants.

Choose positive-dimensional irreducible compact reduced analytic subspaces $P\subset X$, $Q\subset Y$ of least positive dimension in their respective factors. Their singular sets are finite, as any positive-dimensional irreducible component of a singular set would contradict minimality. Restrict the data to $P\times Q$. This is valid even if these spaces lie in singular strata of the original factors. Indeed a difference of two ambient smooth forms vanishing on the regular part of a reduced space pulls back to zero on a resolution by continuity. For a map from another reduced space, form its fiber product with the resolution. Over a dense open part of each smooth source component a resolution of a dominating component of the fiber product maps submersively to it, by properness, surjectivity and generic smoothness. Thus the difference pulls back to zero on that dense open and then everywhere on the regular source. Strict positivity of the local potentials persists by restriction in ambient coordinates.

Choose smooth reference Hermitian forms $h_P,h_Q$ by partitions of unity. Relative to $h_P\oplus h_Q$ the blocks of $\Omega$ are uniformly bounded on the regular locus and $\Omega\ge c(h_P\oplus h_Q)$ there, for some $c>0$. This follows on finitely many relatively compact embedding charts from strict ambient positivity and smooth changes of gauge. In particular comparisons are made before any potentially degenerate pullback to a resolution.

## Closed positive trace functionals

There is a positive functional $T_P$ on smooth real $(1,1)$ forms with $T_P(h_P)=1$ and $T_P((d\gamma)^{1,1})=0$ for every smooth one-form $\gamma$. For the proof give the forms the supremum operator norm on the regular part relative to $h_P$. The subspace of the displayed exact components is disjoint from the open convex cone of forms uniformly bounded below by a positive multiple of $h_P$. Otherwise $d\gamma$ would tame the complex structure everywhere on $P_{\rm reg}$. Its top power would be strictly positive in the complex orientation, since reducing the $(2,0)+(0,2)$ part continuously to zero preserves taming and nondegeneracy. Pull to a compact resolution. The top power is nonnegative by continuity and positive on a dense open set, contradicting Stokes. Hahn–Banach separation gives the desired functional after normalization. Nonzero positivity forces a positive value on $h_P$ since it is an order unit.

Extend complex linearly. On embedding charts this defines a positive closed current of bidimension $(1,1)$ and order zero. It has no point mass. In local coordinates centered at a point take a primitive of the Euclidean Kähler form vanishing linearly at the center. Multiply it by a cutoff supported in the ball of radius $2\epsilon$ equal to one on the ball of radius $\epsilon$, with derivatives $O(1/\epsilon)$. Its differential stays uniformly bounded, goes to zero off the point and equals the Euclidean form at the point. Pairing with the closed current and using bounded convergence gives zero trace mass at the point. Hence the finite singular locus is negligible. On the regular part the pairing is a positive Hermitian matrix contraction of trace one against the probability measure $\mu_P=h_P\wedge T_P$: this is the Radon–Nikodym decomposition with respect to the trace. Similarly fix $T_Q,\mu_Q$.

Write the matrix of $\Omega$ as
\[
 \begin{pmatrix} A&B^*\\ B&D\end{pmatrix}.
\]
Below the pairing with a matrix means the pairing with its $(1,1)$ form including $i$. For a continuous $h\ge0$ on $P$ of $\mu_P$-integral one put
\[
 f_h(y)=T_P(h(x)A(x,y)),\qquad H_h(x)=T_Q(D(x,y)/f_h(y)).
\]
Uniform positivity and boundedness bound both functions above and away from zero independently of $h$. They are smooth in the free variable. This follows by differentiation under the integral in product embedding charts, using partitions of unity in the integration variable. At a singular value of the free variable the partial block is the intrinsic restriction to that slice.

The map $h\mapsto H_h^{-1}/\int H_h^{-1}\,d\mu_P$ on this closed convex subset of $C(P)$ is continuous and has relatively compact range by the uniform bounds and equicontinuity, using the bounded ambient derivatives of $D$ in $x$. Schauder's fixed point theorem gives a fixed $h$, automatically smooth and positive. Change $\Omega$ to $h\Omega$ and $\alpha$ to $\alpha+d\log h$ on the restricted product. Keeping the same block notation gives
\[
 f(y)=T_P(A(x,y))>0,\qquad
 T_Q(D(x,y)/f(y))=C_0>0                                                \tag{1}
\]
with $C_0$ independent of $x$.

## Mixed derivatives and cancellation

Locally on $Q$ write $\beta=db$ and denote multiplication by $e^{-b}$ by a hat, so $d\widehat\Omega=\alpha\wedge\widehat\Omega$. Write $a=\alpha^{1,0}$, $j,k$ for $P$ indices and $u$ for a constant coordinate direction on $Q_{\rm reg}$. Then
\[
 \partial_u\widehat A_{j\bar k}=(\partial_j-a_j)\widehat B_{u\bar k},
 \qquad
 \partial_{\bar u}\widehat B_{u\bar k}=(\partial_{\bar k}-\bar a_k)\widehat D_{u\bar u}.
\]
Use $T_P$ and integrate by parts in $P$. The pure derivative terms are contractions of $\partial$ or $\bar\partial$ of global smooth slice forms, so they vanish by closedness. This gives
\[
 \widehat f_u=-T_P(a_j\widehat B_{u\bar k}),\quad
 \widehat f_{u\bar u}
 =T_P\big((a_j\bar a_k+R_{j\bar k})\widehat D_{u\bar u}\big),
 \qquad R_{j\bar k}=\partial_{\bar k}a_j .
\]
In particular $T_P(R)=0$. Closedness of $\alpha$ makes $R$ Hermitian. The equations hold through the pairings since the singular sets have zero trace mass and the forms are smooth restrictions. It follows that
\[
 i\partial\bar\partial\log\widehat f=T_P(RD/f)+S,\qquad
 S_{u\bar u}=\frac{T_P(a_j\bar a_k\widehat D_{u\bar u})}{\widehat f}
       -\frac{|T_P(a_j\widehat B_{u\bar k})|^2}{\widehat f^2}.
\]
The right side is independent of the chosen $b$. There is $\epsilon>0$ with
\[
 |T_P(a_j\widehat B_{u\bar k})|^2
 \le (1-\epsilon)\widehat f\,T_P(a_j\bar a_k\widehat D_{u\bar u}).
\]
Indeed subtract a small uniform fraction of the block diagonal from the positive matrix, preserving positivity by the uniform bounds. Its Schur complement gives $\widehat B_u^*\widehat B_u\le (1-\epsilon)\widehat D_{u\bar u}\widehat A$. Apply Cauchy–Schwarz in the positive trace density, then again with respect to its measure. Hence $S\ge\epsilon\, T_P(a_j\bar a_k D/f)$ as forms.

Pair with $T_Q$. The left side integrates to zero since the local $\log\widehat f$ differ by constants, so their $d^c$ derivatives give a global primitive up to normalization. The first term on the right integrates to $C_0T_P(R)=0$ by (1) and Fubini. Thus
\[
 0=T_Q(S)\ge \epsilon C_0 T_P(a_j\bar a_k)\ge0.
\]
The same Cauchy–Schwarz estimate forces $\widehat f_u=0$ for every $u$, since $\widehat D_{u\bar u}$ is bounded on each fixed slice. Consequently $\beta=d\log f$ on $Q_{\rm reg}$ and its pullback to a compact resolution $\widetilde Q$ is exact by continuity.

## All loops, including those through singularities

On $X\times\widetilde Q$ use the original product form and remove the exact $Q$ factor from the Lee form by a global smooth conformal change. In each open set of $X$ with a Lee primitive, rescale again by its negative exponential, giving a closed form. The integral of its $\dim Q$ power on $\{x\}\times\widetilde Q$ is strictly positive, since the pullback is positive on the dense smooth part. It is locally constant in that gauge by Stokes on the product of the resolution with a piecewise smooth path in the open set. Equivalently pull to a resolution of each local branch in $X$, where the integral has zero differential, and use continuity where branches meet. Complex spaces are locally path connected. Continuation around any loop in $X$ now multiplies this positive constant by the corresponding character raised to $\dim Q$. A positive real multiplier with that power equal to one is one. Thus the original character is trivial on all of $X$. Interchanging factors and using a resolution of $P$ gives triviality on all of $Y$. The product Lee class is exact.

## If zero-dimensional components are allowed

Take $X$ to be $\mathbb P^2$ with two points identified to a node, as in the gluing principle of [Preda–Stanciu, Example 4.5](https://arxiv.org/pdf/2109.01000). It carries a Kähler form induced by Fubini–Study, using the sum of branch potentials in a product embedding at the node. It also carries a strict LCK metric: on the normalization multiply Fubini–Study by $e^f$ for a smooth $f$ constant with different values near the two preimages. The scaled branches themselves are Kähler near the node and have a strictly plurisubharmonic sum of scaled local potentials. On the smooth part the Lee primitive is $f$. A global primitive would differ from $f$ there by one constant and could not take equal limiting values at the node. If $Y=\mathbb P^1\sqcup\{\mathrm{point}\}$, take a Kähler form on $X\times\mathbb P^1$ and the strict form on the other component. This gives a positive-dimensional disconnected interpretation with nonexact global Lee class. It does not apply to the connected convention in the cited definition.

**Checks and scope.** The normalization (1) is essential: a single unweighted trace leaves a variable factor in front of $R$ and no cancellation. The Schur inequality is used on the singular spaces with their ambient metric bounds, before pulling back to a resolution. A further question is whether any version persists for weak LCK where this uniform estimate can fail.

## References and supporting material

Miron Stanciu, *On products of locally conformally Kähler manifolds* (2026), [arXiv:2609.05964](https://arxiv.org/abs/2609.05964).

[Problem statement](../problem.md) · [Earlier material](../proof.md)
