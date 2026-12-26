# A local obstruction on the unit cube in dimension 30

**Pomirleanu Vlad-Andrei**

[Research files](https://github.com/sparklesviii23/solved-conjectures/tree/main/results/logic/bucharest-logic-physics-1-lapenta-2014/report) · Proposed counterexample

## Abstract

A local obstruction for a polynomial in the entries of two symmetric matrices gives a piecewise polynomial function on $[0,1]^{30}$ outside the proposed formula class. The argument transports the obstruction to an interior point of the cube. Restriction to a coordinate slice preserves it in every dimension at least thirty. This refutes the proposed equality of the three classes for all dimensions at least three.

## Introduction

### The problem

A piecewise polynomial function on a cube need not admit the proposed description by formulas of many-valued logic. A local obstruction involving two symmetric matrices produces an example in dimension thirty. The obstruction persists when extra coordinates are added.

### Method

The obstruction is local. A formula valid on the cube would give a representation near each interior point. Transporting the polynomial example to such a point makes it possible to test the proposed equality with a single germ.

## Statement of the problem

Conjecture 5.1 asserts equality of three classes for **every** $n\ge3$. The [Lai–Lim–Ren counterexample, Lemma 5 and Proposition 6](https://arxiv.org/pdf/2609.10420) yields a negative answer for each $n\ge30$. The key transfer is local. Merely knowing a failure of a global lattice representation would not suffice. The following self-contained variant gives the transfer explicitly.

## Construction

Identify $\mathbb R^{30}$ with pairs of real symmetric $5\times5$ matrices $X,Y$. For $P=XY$ put
\[
 h(X,Y)=\max\{0,\min_i(P_{ii}-\sum_{j\ne i}|P_{ij}|)\},\qquad
 f(X,Y)=\begin{cases}h(X,Y)&\det X>0,\\0&\det X\le0.\end{cases}
\]
If $h>0$ then $P$ is strictly diagonally dominant and invertible by the largest-coordinate argument on a null vector. Thus $h=0$ at every singular $X$, proving continuity of $f$. It is a semialgebraic piecewise polynomial homogeneous of degree two under positive scaling. For cube coordinates $x$ use $F(x)=f(x-\frac12\mathbf1)/5$ with the 30 coordinates filling the two upper triangles. Each matrix entry has absolute value at most $1/2$, so $0\le F\le1$.

## Local sign obstruction

Let $D=\operatorname{diag}(1,1,0,0,0)$ and $E=\operatorname{diag}(0,0,1,1,0)$. Consider the orbit
$\mathcal O=\{(UDU^\top,U^{-\top}EU^{-1}):U\in GL_5(\mathbb R)\}$.
Every polynomial of degree at most two vanishing on $\mathcal O$ has form $L(XY)$ for a linear functional $L$. Here are details.

* The orbit consists of pairs of rank-two positive semidefinite matrices with orthogonal ranges. Given such a pair, choose two factor columns for $X$, then two columns dual to the two factor columns of $Y$ within their span, then a vector orthogonal to both ranges. This constructs $U$ as required.
* Independent positive scaling of the matrices separates every bidegree of the polynomial. The pure terms vanish on all positive semidefinite matrices of rank at most two by projection and closure. They vanish identically because rank-one matrices span the symmetric space and sums of two positive rank-one matrices suffice to polarize a quadratic form.
* The remaining bilinear part $B$ has $B(xx^\top,yy^\top)=0$ whenever $x^\top y=0$, by approximation with orthogonal rank-two pairs. Therefore this biquadratic polynomial is divisible by $x^\top y$. Indeed solve for $y_5$ when $x_5\ne0$, perform polynomial division there, then clear denominators using that the primitive linear polynomial $x^\top y$ is irreducible and does not divide $x_5$. The quotient is bilinear $x^\top C y$. It follows that $B(xx^\top,yy^\top)=L(xx^\top yy^\top)$ for $L(xy^\top)=x^\top C y$. Spanning proves the assertion.

For any finite family of polynomials of degree at most two choose $U$ generically so each member not identically zero on the orbit is nonzero at its selected point. This is possible by clearing the nonzero rational pullback denominators. For $\eta=\pm1$ replace $D,E$ in the orbit formula respectively by
\[
 D_\eta=\operatorname{diag}(1,1,\epsilon^2,\epsilon^2,\eta\epsilon),\qquad
 E_\eta=\operatorname{diag}(\epsilon^2,\epsilon^2,1,1,\eta\epsilon).
\]
For sufficiently small $\epsilon>0$ the nonvanishing family members retain their common signs. Every vanishing member takes the same value at both perturbations because $X_\eta Y_\eta=\epsilon^2 I$. Yet $f(X_+,Y_+)=\epsilon^2$ and $f(X_-,Y_-)=0$ by the determinant signs.

## Why arbitrary degrees and the cube do not help

Suppose a finite lattice expression in real polynomials represented $F$ on the cube. Translate and rescale to represent $f$ near zero. Evaluate on $tz$ and divide by $t^2$ for $t>0$. Each polynomial input has an extended-real limit as $t\downarrow0$, given by the sign of its constant or linear term if one is nonzero, and otherwise by its quadratic term. Finite min and max commute with these limits. Thus whether the resulting value is **strictly positive** is determined by the signs of finitely many polynomials in $z$ of degree at most two. The two perturbations above contradict this. Every fixed ray enters the neighborhood, so no uniform bound on the perturbations is needed.

Hence $F\in PWP(30)_u\setminus ISD(30)_u$. Ignoring the remaining coordinates gives the same contradiction in all higher dimensions, by restricting any proposed expression to a fixed slice. This refutes the universal claim independently of the earlier release's argument about the intermediate algebra. The construction alone says nothing about dimensions 3 through 29.

## Relation to earlier work

See [the source](https://arxiv.org/abs/1410.5593), [the prior entry](https://github.com/sparklesviii23/solved-conjectures/tree/main/results/logic/bucharest-logic-physics-1-lapenta-2014) and ledger row 532. Review the derivation against the indicated source statements. See [the source text](https://arxiv.org/pdf/1410.5593).

## References and supporting material

Serafina Lapenta, Ioana Leuştean, *Towards understanding the Pierce-Birkhoff conjecture via MV-algebras* (2014), [arXiv:1410.5593](https://arxiv.org/abs/1410.5593).

[Problem statement](../problem.md) · [Earlier material](../answer.md)
