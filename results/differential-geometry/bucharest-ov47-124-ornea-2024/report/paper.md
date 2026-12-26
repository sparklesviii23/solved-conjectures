# Compact Hopf leaves and the two possible spaces of closure

**Pomirleanu Vlad-Andrei**

[Research files](https://github.com/sparklesviii23/solved-conjectures/tree/main/results/differential-geometry/bucharest-ov47-124-ornea-2024/report) · Proposed proof

## Abstract

Every nonsingular holomorphic line foliation on a Hopf manifold has a compact leaf under the proposed argument. The proof includes nonlinear contractions and surfaces. For singular foliations two notions of closure enter. Closure in the compact ambient manifold is always compact. An explicit vector field shows that closure inside the regular locus can fail to be compact even on a classical Hopf manifold.

## Introduction

### The problem

A smooth holomorphic line foliation on a Hopf manifold has a compact leaf. Singularities introduce a separate question, since removing singular points can destroy compactness of a leaf closure. An example shows exactly why the space in which the closure is taken matters.

### Method

Removing the singular set changes the space in which a convergent sequence must have its limit. A leaf approaching that set can have compact ambient closure and noncompact closure in the regular locus.

## Statement of the problem

[Question 47.124, Chapter 47 of Ornea–Verbitsky v6](https://arxiv.org/pdf/2208.07188v6) has two different assertions. For every smooth holomorphic line foliation on every Hopf manifold the answer is **yes**, including nonlinear contractions and surfaces. For singular foliations the topological closure in the ambient Hopf manifold is compact for every leaf. If closure is taken in the regular locus the answer is **no**, even on a classical Hopf threefold. Requiring the ambient closure to be an analytic curve also gives **no**. The example below concerns ordinary one-dimensional leaves, so it avoids any convention of counting singular points as zero-dimensional leaves.

## A uniform proof for smooth foliations

This revises the weighted tangency argument in [the archived proof](https://github.com/sparklesviii23/solved-conjectures/blob/main/results/differential-geometry/bucharest-ov47-124-ornea-2024/paper.md). The argument uses meromorphic extension for the lifted line and a Chern class calculation on ordinary projective space. This handles $n=2$ without a separate classification theorem. Assume $n\ge2$ and let $\gamma$ be the invertible holomorphic contraction of $\mathbb C^n$ generating the deck group. A $\gamma$-invariant analytic germ of a curve through 0, nonsingular away from 0, with its punctured part tangent to the foliation gives a compact leaf. It suffices that a power preserve an irreducible germ. Indeed, the induced map of its normalization is an invertible contraction of a disc germ, so its multiplier has modulus in $(0,1)$ (compare the leading parametrization coefficient with the contracting derivative). Linearization on the disc gives a compact elliptic quotient of the punctured germ, using an annulus with boundary circles identified. Its immersion into a leaf is open and its image compact in leaf topology, so this is the entire leaf. The local factorization through a leaf in a flow box gives continuity in leaf topology. An elliptic curve in dimension one itself has the required conclusion.

Near 0 choose coordinates in which the deck map is $P$, a polynomial commuting with the semisimple part $S=\mathrm{diag}(s_i)$ of $A=DP(0)$. Here is a justification of the contraction normal form used in [the source, §17.4](https://arxiv.org/pdf/2208.07188v6). Successive degree-$d$ coordinate changes eliminate the monomials $z^m e_i$ with $s^m\ne s_i$, since the homological operator $K\mapsto K(Az)-AK(z)$ restricts to an invertible operator on these nonresonant blocks (triangular with diagonal $s^m-s_i$). The resonances are bounded in degree by $0<|s_i|<1$. Choose a norm with $\|A\|<q<1$, $L>\|A^{-1}\|$ and normalize through a degree $N$ above all resonances with $Lq^{N+1}<1$. Denote the resulting germ by $g=P+O(|z|^{N+1})$. On a small ball $|g(z)|\le q|z|$ and the local inverse of $P$ has Lipschitz bound $L$ on a neighborhood of the ball. The operator
\[
 h\longmapsto P^{-1}\circ(\mathrm{id}+h)\circ g-\mathrm{id}
\]
is a contraction in the norm $\sup |h(z)|/|z|^{N+1}$ on a sufficiently large closed norm ball of holomorphic corrections, shrinking the coordinate ball afterwards. Indeed its value at zero correction has bounded norm and its Lipschitz bound is $Lq^{N+1}$. Its fixed point supplies the conjugacy. Resonant nonlinear terms involve only variables with larger eigenvalue modulus, so $P$ is block triangular with invertible linear diagonal blocks and polynomial inverse.

The lifted holomorphic line field defines a holomorphic map of a punctured ball to $\mathbb P^{n-1}$. Its coordinate ratios with respect to a generically nonzero coordinate are meromorphic and extend meromorphically to zero. To see this, extend their polar hypersurfaces by Remmert–Stein, clear their poles by local equations with multiplicities, and apply Hartogs to the products. There are finitely many local components and each punctured irreducible component has constant generic pole order. Clear denominators simultaneously and cancel common factors in the local ring of convergent power series. The resulting holomorphic vector germ $V$ generates the line away from zero. Indeed where the line has a nonvanishing local frame any zero of $V$ would be a zero of a scalar multiplier and give a common divisor, contrary to the cancellation after shrinking. Now $DP(z)V(z)=a(z)V(Pz)$, and $a,a^{-1}$ extend by Hartogs. Set $k=\log(a/a(0))$ with $k(0)=0$ and multiply $V$ by $\exp(-\sum_{j\ge0}k(P^jz))$. Contraction gives local normal convergence and the new multiplier is $a(0)$. If $V(0)\ne0$, its integral curve through zero finishes the proof.

Otherwise consider the pullback operator $T_P W=(DP)^{-1}W\circ P$ on formal vector fields. On the span of $z^m e_i$ with $s^m/s_i=\chi$ the span is finite dimensional and $T_P$ acts with sole eigenvalue $\chi$. In fact it commutes with $T_S$ and $T_{S^{-1}P}$ is unipotent on this span by the order filtration and the unipotent linear part. The formal decomposition is componentwise valid because each finite jet depends only on finitely many input terms. Hence the eigenvector $V$ belongs to the single block $\chi=1/a(0)$ and is polynomial.

Choose positive integers $w_i$ and an integer $\delta$ such that
\[
 P_i(t^w z)=t^{w_i}P_i(z),\qquad V_i(t^w z)=t^{w_i+\delta}V_i(z).
\]
The corresponding finite homogeneous system of integer linear equations has the real solution $w_i=-\log|s_i|$, $\delta=-\log|\chi|$. Approximate within this rational linear subspace and clear denominators. Scaling now shows that $V$ has no nonzero zero anywhere. On a coordinate axis of maximal weight some nonzero monomial restricts to $z_j^a$ with $a\ge1$. Thus $\delta=a w_j-w_i\ge0$.

Let $E_i(z)=w_i z_i$. There is a nonzero point where $V$ is parallel to $E$. In fact on $\mathbb P^{n-1}$ with coordinates $x_i$, set $z_i=x_i^{w_i}$. The vectors $(w_i x_i^{w_i})$ define a subbundle $\mathcal O\subset\bigoplus_i\mathcal O(w_i)$ with quotient $Q$. Then $V(z)$ defines a section of $Q(\delta)$. If it never vanished the top Chern class would vanish, whereas with $h=c_1(\mathcal O(1))$,
\[
 c_{n-1}(Q(\delta))=h^{n-1}\sum_{a=0}^{n-1}e_a(w)\delta^{n-1-a}\ne0
\]
by the exact sequence and positivity of $e_{n-1}(w)$. This proves tangency.

The weighted projectivization $Y$ of $\{V\wedge E=0\}\setminus\{0\}$ is nonempty and projective. It is $P$-invariant since $P$ commutes with scaling and preserves the line field. The graded polynomial automorphisms form a linear algebraic group: each variable maps to a linear combination of same-weight variables plus a weighted polynomial in variables of strictly smaller weight, with invertible linear blocks. They act faithfully on the finite sum of homogeneous spaces through maximal weight and form a closed subgroup of its general linear group by the multiplication relations. The Zariski closure of the powers of $P$ is abelian and preserves $Y$. By the Borel fixed point theorem its connected identity component fixes a point of $Y$, and this component contains some $P^k$. The corresponding weighted orbit of $t\in\mathbb C^*$ is a punctured monomial curve tangent to $V$, preserved by $P^k$. Its closure near zero is the desired germ. This also proves the smooth assertion on finite free quotients by lifting and projecting a compact leaf.

## Singular foliations

On $(\mathbb C^3\setminus0)/\langle z\mapsto z/2\rangle$ use coordinates $(x,y,z)$ and the homogeneous field
\[
 V=y^2\partial_x+z^2\partial_y .
\]
It defines a descended saturated line foliation, since the coefficients have no common factor. The singular set is the $x$-axis modulo scaling. When $z=z_0\ne0$, every lifted leaf is parametrized by
\[
 y=y_0+t z_0^2,\quad
 x=x_0+t y_0^2+t^2 y_0 z_0^2+t^3 z_0^4/3 .
\]
When $z=0$, $y\ne0$, it is an affine line in $x$ with $y$ constant. In both cases unbounded $|t|$ gives projective direction tending to the singular axis. Rescale to a fixed annulus to obtain a subsequence converging in the ambient manifold to a singular point. Thus no regular leaf has compact closure in the regular locus.

For the analytic interpretation, every compact analytic curve on this scalar Hopf threefold lifts to an analytic curve extending over 0 by Remmert–Stein. The finite set of branches there is permuted by the deck contraction. On any branch, iterating a preserving power on any sufficiently small nonzero point leaves its projective direction constant, hence equal to the unique tangent direction of that branch at 0. Thus the lifted curve is a union of radial lines. The field above is never radial at a regular point, by its $z$ and $y$ components in succession. No regular leaf can have an analytic curve as its closure. In contrast, any ambient topological closure is a closed subset of a compact space.

**Checks and scope.** The nontrivial singular variants diverge from the literal ambient assertion. The ambiguity cannot be resolved by assuming all compact topological closures are analytic. Replay the formula for $V$ by differentiating the parametrizations and the smooth argument by the displayed top Chern class. A further question outside this statement is whether one can guarantee regular relatively compact leaves under extra conditions on the singular set.

## References and supporting material

Liviu Ornea, Misha Verbitsky, *Principles of Locally Conformally Kähler Geometry (v6), Chapter 47* (2024), [arXiv:2208.07188](https://arxiv.org/abs/2208.07188).

[Problem statement](../problem.md) · [Earlier material](../paper.pdf)
