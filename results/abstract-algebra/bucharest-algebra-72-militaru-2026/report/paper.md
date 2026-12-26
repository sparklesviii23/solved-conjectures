# A one-point extension from racks to quandles

**Pomirleanu Vlad-Andrei**

[Research files](https://github.com/sparklesviii23/solved-conjectures/tree/main/results/abstract-algebra/bucharest-algebra-72-militaru-2026/report) · Partial result

## Abstract

Let $X$ be a rack whose right translations have no common fixed point. The diagonal permutation of $X$ permits a one-point extension to a quandle with the same full automorphism group. The new point is distinguished by its translation properties, which prevents additional automorphisms. This sufficient condition allows arbitrary cardinality. The existence of a group realized by a rack and by no quandle remains open.

## Introduction

### The problem

Racks and quandles are algebraic structures with related symmetry rules. Adding one point can turn a rack construction into a quandle construction while preserving certain symmetry groups. Extra symmetries can appear, so the argument leaves the general separation question open.

### Method

Adjoining a point is useful only if every automorphism fixes it. A common fixed point for the original right translations could be indistinguishable from the new one. The hypothesis on the rack rules out precisely this ambiguity in the construction.

## The distinguished point

Question 4 asks if some group occurs as the full automorphism group of a rack but of no quandle. Earlier work gives negative answers for many classes of groups. Here is a sufficient criterion on the realizing rack, of arbitrary cardinality. It gives a negative answer whenever the rack has no common fixed point for its right translations.

Write $r_y(x)=x\triangleleft y$ and $t(x)=r_x(x)$. The rack identity says $r_{r_z y}=r_zr_y r_z^{-1}$. Thus $r_{t y}=r_y$ and every $r_z$ commutes with $t$. The map $x\mapsto r_x^{-1}x$ inverts $t$ since $r_{r_x^{-1}x}=r_x$ by the same identity. On $X$ put $s_y=t^{-1}r_y$ so $s_y(y)=y$. Extend to $X\sqcup\{e\}$ by having every $s_y$ fix $e$, and set $s_e|_X=t$, $s_e(e)=e$. This defines a quandle. For $y,z\in X$,
\[
 s_{s_z y}=t^{-1}r_{r_z y}=s_zs_y s_z^{-1}.
\]
The remaining instances follow since $t$ commutes with all $s_y$ and $s_{t y}=s_y$.

The stabilizer of $e$ in its full automorphism group is exactly the original rack group. Indeed it preserves both $t=s_e|_X$ and the $s_y$ and thereby the $r_y=t s_y$. Conversely every original automorphism commutes with $t$ by its diagonal definition and extends by fixing $e$.

A common fixed point in $X$ for the enlarged translations must be fixed by $t$ and every $r_y$. Thus, under the stated hypothesis, $e$ is the unique common fixed point, proving the claim. More generally the same proof works when for every common rack fixed point $y$, $t^{-1}r_y$ has order different from $t$, since conjugation preserves order.

The obstruction to this construction is concrete. In a rack with constant translation $t$ of order two and a fixed point, the original $s_y$ are identities, so here the order test works. But if a common fixed point $y$ has $r_y=t^2$, it has exactly the same enlarged translation as $e$ and the transposition swapping them is an extra automorphism. This can occur already in a nonempty trivial rack. The proof does not cover every group outside the archived classes.

The original question appears in [ALGEBRA-72](https://arxiv.org/abs/2612.01235). The prior comparison uses [the archived write-up](https://github.com/sparklesviii23/solved-conjectures/blob/main/results/abstract-algebra/bucharest-algebra-72-militaru-2026/README.md) and [the ledger](https://github.com/sparklesviii23/solved-conjectures/blob/main/README.md).

## References and supporting material

G. Militaru, *Which groups are automorphism groups of racks?* (2026), [arXiv:2612.01235](https://arxiv.org/abs/2612.01235).

[Problem statement](../problem.md) · [Earlier material](../README.md)
