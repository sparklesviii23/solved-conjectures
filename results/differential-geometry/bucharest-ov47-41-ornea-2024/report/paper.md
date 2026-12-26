# Two solvmanifold counterexamples

**Pomirleanu Vlad-Andrei**

[Research files](https://github.com/sparklesviii23/solved-conjectures/tree/main/results/differential-geometry/bucharest-ov47-41-ornea-2024/report) · Proposed counterexample

## Abstract

Two solvmanifolds distinguish local invariance of a locally conformally Kähler structure, the Vaisman condition and the existence of a nilmanifold presentation. An Inoue example answers the first implication negatively. A rotating Heisenberg construction gives a Vaisman example for the second question. The latter shows why the finite quotient in the classification cannot in general be omitted.

## Introduction

### The problem

A manifold can acquire extra geometric structure after passing to a finite cover. Examples built from an Inoue surface and a rotating Heisenberg group show which proposed implications fail and why the distinction between the manifold and its cover matters.

### Method

Local invariance is tested on the covering Lie group. A nilmanifold presentation also constrains the discrete group defining the quotient. The two examples use these different levels of information.

## Two solvmanifolds

**Questions.** Are locally invariant LCK structures on compact solvmanifolds always Vaisman, and are the Vaisman examples necessarily Heisenberg-type nilmanifolds? Both answers to [Question 47.41](https://arxiv.org/abs/2208.07188) are negative. The finite-quotient qualification in the previously cited classification is essential.

**First example.** Use the integer companion matrix of $t^3-t-1$, determinant one, with real root $a>1$ and nonreal roots $b,\bar b$, $a|b|^2=1$. Real linear conjugacy gives a lattice in $\mathbb R\times\mathbb C$ preserved by $(x,z)\mapsto(ax,bz)$. On $\mathbb H\times\mathbb C$, coordinates $w=x+iy,z$, quotient by these translations and $(w,z)\mapsto(aw,bz)$. This is a compact torus mapping torus. Real translations and the flow $(a^t w,e^{t\log b}z)$ act simply transitively as a solvable group preserving
\[
 g=y^{-2}|dw|^2+y|dz|^2 .
\]
Dividing its fundamental form by $y$ gives a closed form, so $\theta=d\log y$ is the invariant Lee form, with period $\log a$. Its dual $y\partial_y$ is not Killing since it changes the $z$-term of $g$, hence not parallel. This is the Inoue construction. It cannot admit even a different Vaisman structure: its first Betti number is one and its second zero by the mapping torus sequence, and the classification of Vaisman surfaces excludes Inoue (book §39.2).

**Second example.** Let $H$ be the real Heisenberg group with multiplication $(x,y,z)(x',y',z')=(x+x',y+y',z+z'+xy'-yx')$. Rotation of the first two coordinates by $\pi t$ fixes $z$ and acts by automorphisms. Take $G=\mathbb R\ltimes H$ and lattice $\Gamma=\mathbb Z\ltimes H(\mathbb Z)$. As a manifold $G=\mathbb R\times H$. The coframe $dt,dx,dy,\eta=dz-x\,dy+y\,dx$ defines the product metric making these orthonormal, and $(1,0)$-forms $dt+i\eta,dx+i\,dy$. They define an integrable structure since $d\eta=-2dx\wedge dy$ has type $(1,1)$. Rotations preserve the metric and complex structure, so both are left invariant for $G$. The fundamental form is $dt\wedge\eta+dx\wedge dy$, with parallel Lee form $2dt$. Thus $\Gamma\backslash G$ is compact Vaisman. But $\Gamma$ surjects onto $\mathbb Z\ltimes_{-I}\mathbb Z^2$, whose iterated commutators with the generator give all $2^j\mathbb Z^2$, never zero. Its fundamental group is not nilpotent, excluding any diffeomorphism to a nilmanifold. Doubling the period gives exactly the Heisenberg product cover.

## References and supporting material

Liviu Ornea, Misha Verbitsky, *Principles of Locally Conformally Kähler Geometry (v6), Chapter 47* (2024), [arXiv:2208.07188](https://arxiv.org/abs/2208.07188).

[Problem statement](../problem.md) · [Earlier material](../README.md)
