# Simple factors with a nonsplit tensor square over an involutory Hopf algebra

**Pomirleanu Vlad-Andrei**

[Research files](https://github.com/sparklesviii23/solved-conjectures/tree/main/results/abstract-algebra/bucharest-algebra-8-militaru-2009/report) · Proposed counterexample

## Abstract

In characteristic zero, the equation $S^2=1$ for the antipode of a Hopf algebra does not by itself imply semisimplicity of tensor products of simple modules. The proposed example uses a nonprimitive generator whose coproduct has a mixed term. On a tensor square this term prevents an invariant subspace from having an invariant complement. The finite-dimensional coefficient construction gives the corresponding obstruction for comodules.

## Introduction

### The problem

A representation may split into simple pieces while its tensor square contains a piece that cannot be separated from the rest. An explicit Hopf algebra exhibits this failure even when applying the antipode twice gives the identity. The construction also treats the corresponding question for comodules.

### Method

Each factor separately misses the mixed term in the coproduct. On the tensor product the term acts between subspaces preserved by the primitive generators. A complement invariant under the entire algebra must respect both actions.

## Problem and results

[Militaru, *Serre theorem for involutory Hopf algebras*, question after Theorem 1.5, p. 7](https://arxiv.org/pdf/0906.2479#page=7) asks whether the tensor product of finite-dimensional semisimple modules, or of cosemisimple comodules, over an involutory Hopf algebra in characteristic zero must again be semisimple or cosemisimple respectively. **Both answers are negative.** The following example works over every field $k$ of characteristic zero. The factors can be identical and simple of dimension three.

## An involutory Hopf algebra

Take the free unital associative algebra on $P_{ij}$ for $1\le i,j\le3$ and $Z$, modulo the single relation $XY=YX$, where $X=P_{12}$ and $Y=P_{13}$. Declare all $P_{ij}$ primitive and set
\[
 \Delta Z=Z\otimes1+1\otimes Z+X\otimes Y,\quad
 \epsilon Z=0,\quad S(Z)=-Z+XY .
\]
Thus $\epsilon(P_{ij})=0$ and $S(P_{ij})=-P_{ij}$. Extend the coproduct and counit multiplicatively and $S$ anti-multiplicatively. The relation is respected: the commutator of the two primitives is primitive and its antipode is its negative.

Both iterated coproducts of $Z$ give the three single placements of $Z$ plus
\[
 X\otimes Y\otimes1+X\otimes1\otimes Y+1\otimes X\otimes Y.
\]
The counit identities are immediate. For $Z$, both antipode convolution identities reduce to $-Z+XY+Z-XY=0$. These identities hold on products by multiplicativity of $\Delta$ and anti-multiplicativity of $S$. Finally
\[
                        S^2(Z)=Z-XY+YX=Z,
\]
and the square fixes every primitive. This defines an involutory Hopf algebra $H$. It is infinite dimensional, for instance by the quotient sending the primitives to zero and $Z$ to a polynomial indeterminate.

## The module obstruction

On $V=k^3$ let $P_{ij}$ act by the matrix unit $E_{ij}$ and $Z$ by zero. The two products $E_{12}E_{13}$ and $E_{13}E_{12}$ vanish, so this is a module. It is simple because the matrix units span all endomorphisms.

Write $e_{ij}=e_i\otimes e_j$ in $V\otimes V$. Each primitive acts as $E_{ij}\otimes I+I\otimes E_{ij}$, and $Z$ acts as $E_{12}\otimes E_{13}$. Thus $Z$ sends $e_{23}$ to $e_{11}$ and kills every other basis tensor. The symmetric subspace
\[
         U=\langle e_{ii},\ e_{ij}+e_{ji}\ (i<j)\rangle
\]
is an $H$-submodule. The primitives commute with the flip, and $Z$ has image in $U$.

Suppose $V\otimes V=U\oplus W$ as modules. Choose a vector of $W$ mapping to the class of $e_{23}$ modulo $U$. Apply the product of the actions of $P_{22}$ and $P_{33}$. It projects onto $\langle e_{23},e_{32}\rangle$ and preserves the specified class. This gives $w=c e_{23}+d e_{32}\in W$ with $c-d=1$. Necessarily $Zw=c e_{11}\in W\cap U=0$, so $c=0$. But $P_{23}w=(c+d)e_{22}\in W\cap U=0$, so $d=0$ as well. This contradicts $c-d=1$. The tensor product is not semisimple.

## Comodules

Use the finite dual $H^\circ$, the span of matrix coefficients of finite-dimensional representations of $H$. To spell out the construction, it is closed under convolution since products of coefficients are coefficients of tensor products. Its coproduct is dual to multiplication: for coefficients $f_{ij}$ of a representation it gives $\Delta f_{ij}=\sum_l f_{il}\otimes f_{lj}$. The counit evaluates at 1, the unit is $\epsilon_H$, and composing with $S_H$ gives the antipode, since transposing the representing matrices after $S_H$ gives the dual representation. The Hopf identities follow by evaluation on $H$, and $S^2=1$.

The original $V$ is a right $H^\circ$-comodule via $e_j\mapsto\sum_i e_i\otimes f_{ij}$. A subspace is a subcomodule exactly when it is stable under every evaluation at $h\in H$: after projecting to the vector-space quotient, a coefficient vanishing on all $h$ is the zero functional. The same holds for the tensor product, where evaluation is precisely the module tensor action above. Thus $V$ is simple and the same subcomodule $U$ has no complement. This resolves the comodule half. If a single algebra for both examples is preferred, use $H\otimes H^\circ$, inflating the module along $\operatorname{id}\otimes\epsilon$ and embedding the comodule along $f\mapsto1\otimes f$. The same subspaces and obstructions remain.

## Verification and scope

The previous [dimension obstruction](background-406-research.md) made small summands split. Here the symmetric subspace has dimension six and the quotient dimension three. The example exploits a noncocommutative coproduct on an element acting by zero on $V$. Treating every generator as primitive would preserve the alternating complement too.

Run `python3 check.py` to check the tensor operators by integer matrices and compare [check.log](check.log). The proof of nonsplitting above excludes *all* complementary subspaces. A further test is whether examples exist with two-dimensional simple factors. No finite-dimensional Hopf algebra counterexample is claimed.

## References and supporting material

G. Militaru, *Serre theorem for involutory Hopf algebras* (2009), [arXiv:0906.2479](https://arxiv.org/abs/0906.2479).

[Problem statement](../problem.md) · [Earlier material](../README.md)

[check.log](check.log) · [check.py](check.py)
