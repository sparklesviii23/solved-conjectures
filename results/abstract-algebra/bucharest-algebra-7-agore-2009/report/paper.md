# An explicit cofree Hopf algebra by iterating the antipode

**Pomirleanu Vlad-Andrei**

[Research files](https://github.com/sparklesviii23/solved-conjectures/tree/main/results/abstract-algebra/bucharest-algebra-7-agore-2009/report) · Proposed proof

## Abstract

The cofree Hopf algebra problem asks for a universal lift of algebra maps from Hopf algebras. A sequence of coordinates records alternating multiplication conventions under successive applications of the antipode. The coalgebra construction imposes the two antipode identities and realizes the antipode by a shift. Projection onto the first coordinate recovers the original map. Compatibility with the shift determines every other coordinate and gives uniqueness.

## Introduction

### The problem

A cofree Hopf algebra must accept a unique compatible map whenever the underlying algebra map is specified. The construction records successive applications of the antipode in a sequence. Shifting that sequence supplies the operation needed to prove the universal property.

### Method

The antipode reverses products. Successive coordinates must therefore alternate between an algebra and its opposite. The two antipode identities constrain the sequence before the shift can serve as an antipode.

## The universal construction

Agore's final problem asks for an explicit right adjoint on arbitrary bialgebras and on arbitrary unital associative algebras over a field. Here is a construction using tensor sequences, subcoalgebras and linear equations. It is not intended as a finite algorithm. It does not assert that the answer embeds into the input bialgebra. The archive had recorded explicit descriptions in special cases. No priority claim is intended.

**A concrete auxiliary coalgebra.** For a vector space $V$, in $\prod_{r\ge0}V^{\otimes r}$ take the linear span $C(V)$ of the sequences
\[
 j_f(d)_0=\epsilon_D(d),\qquad j_f(d)_r=f^{\otimes r}\Delta_D^{(r-1)}(d)\quad(r\ge1)
\]
for all finite dimensional coalgebra structures on $D=k^m$, $m\ge1$, linear $f:D\to V$, and $d\in D$. Use the zeroth coordinate as counit. Define the coproduct of $j_f(d)$ by $(j_f\otimes j_f)\Delta_D(d)$. This is well-defined because its bidegree $(i,j)$ is precisely the $(i+j)$-th coordinate split after $i$ slots. Bidegree projections separate tensors in $C(V)\otimes C(V)$, since on any finite-dimensional subspace finitely many projections already separate points. The coalgebra identities follow on generators. By the fundamental theorem of coalgebras every element of any coalgebra belongs to a finite-dimensional subcoalgebra. Thus the same formula defines the unique coalgebra lift of any linear $f:D\to V$ to $C(V)$, as the first coordinate and iterated comultiplications force all coordinates.

**Sequences of algebra maps.** For the input algebra $A$ put $V=\prod_{i\ge0}A_i$, with $A_i=A$ for even $i$ and $A^{op}$ for odd $i$, and componentwise multiplication. Write $p:C(V)\to V$ for the first tensor coordinate and $p_i$ for its component indexed by $i$. Give $C=C(V)$ the product obtained by coalgebra lifting $C\otimes C\xrightarrow{p\otimes p}V\otimes V\to V$, and unit by lifting $k\to V$. Uniqueness of lifts gives associativity and unit laws by composing both sides with $p$. This is a bialgebra. In particular every $p_i$ is multiplicative into $A_i$.

The shift $\sigma((a_i))=(a_{i+1})$ is anti-multiplicative. Define $S:C^{cop}\to C$ by lifting $\sigma p$. It is anti-coalgebra and anti-algebra on $C$. Indeed $S(xy)$ and $S(y)S(x)$ define coalgebra maps from $C^{cop}\otimes C^{cop}$ to $C$ agreeing after $p$, and the unit is treated the same way.

**Linear constraints.** Let $W\subset C$ consist of the elements $x$ for which every $y=S^j x$, $j\ge0$, satisfies
\[
 m(S\otimes1)\Delta y=\epsilon(y)1=m(1\otimes S)\Delta y.
\]
If $A$ carries the input bialgebra structure, impose also
\[
 (p_0\otimes p_0)\Delta y=\Delta_A p_0(y),\qquad
 \epsilon_A p_0(y)=\epsilon(y)
\]
for those same $y$. For a plain algebra omit the latter two equations.

Take $H$ to be the sum of all finite dimensional subcoalgebras contained in $W$. Equivalently it is the largest subcoalgebra in $W$. This is an explicit subspace test involving only $C$ and the displayed equations. Since $SW\subseteq W$ and $S$ reverses comultiplication, $S(H)\subset H$. The unit spans a subcoalgebra in $W$. Products of elements of $H$ satisfy the first two antipode equations, for example
\[
 \sum S(x_1y_1)x_2y_2=\sum S(y_1)[S(x_1)x_2]y_2
 =\epsilon(x)\epsilon(y)1.
\]
The right equation follows by grouping $y_1S(y_2)$ instead. The extra coalgebra constraints on $p_0$ are preserved by multiplication because $p_0$ is multiplicative and $A$ is a bialgebra. Applying the same argument to the iterates of $S$, reversing order as necessary, shows $HH\subset W$. The span of products is a subcoalgebra, so $HH\subset H$. Consequently $H$ is Hopf with antipode $S|_H$ and $p_0|_H$ has the required structure.

**Universality.** Given a Hopf algebra $D$ with antipode $T$ and an algebra map $f:D\to A$ (bialgebra map in that case), lift $d\mapsto(fT^i(d))_{i\ge0}$ to a coalgebra map $F:D\to C$. Each component is multiplicative into the indicated $A_i$. Uniqueness of coalgebra lifts applied to multiplication and unit gives a bialgebra map. The two maps $SF,FT:D^{cop}\to C$ agree after $p$, hence agree. Thus every iterate of $S$ takes $F(D)$ into $F(D)$, where the antipode equations follow from those on $D$ and the optional equations follow from $p_0F=f$. The image is a subcoalgebra in $W$, so $F$ lands in $H$. Conversely any Hopf lift commutes with antipodes and therefore has $p_i F=fT^i$ for all $i$, forcing uniqueness by the first construction. This proves both adjunctions, with no finite dimensionality, perfection, or bijectivity of the antipode required.

The original question appears in [ALGEBRA-7](https://arxiv.org/abs/0905.2613). The prior comparison uses [the archived write-up](https://github.com/sparklesviii23/solved-conjectures/blob/main/results/abstract-algebra/bucharest-algebra-7-agore-2009/README.md) and [the ledger](https://github.com/sparklesviii23/solved-conjectures/blob/main/README.md).

## References and supporting material

A. L. Agore, *Categorical constructions for Hopf algebras* (2009), [arXiv:0905.2613](https://arxiv.org/abs/0905.2613).

[Problem statement](../problem.md) · [Earlier material](../README.md)
