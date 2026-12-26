# A factor-map test for rebracketing crossed products

**Pomirleanu Vlad-Andrei**

[Research files](https://github.com/sparklesviii23/solved-conjectures/tree/main/results/abstract-algebra/bucharest-algebra-4-agore-2008/report) · Criterion and reduction

## Abstract

Let $E=(H\mathbin{\#}G)\mathbin{\#}K$ be an iterated crossed product with both systems fixed. The question concerns the existence of an isomorphism to a crossed product with the other bracketing. A homomorphism on $H$ and two pointed maps determine a candidate projection onto $K$. Conditions on its kernel test whether the inner crossed product exists. Sections of the two projections determine the required actions and cocycles.

## Introduction

### The problem

Combining three groups in two stages raises a question about the order of the construction. A test on the three original groups detects when the parentheses can be moved. When the test succeeds, the same maps recover the multiplication rules for the new grouping.

### Method

A new bracketing requires a projection onto the outer group. Its values on the original factors determine it on the whole group. Its kernel must in turn admit the desired inner crossed product.

## Projections and factor maps

Problem 2 asks exactly when the two specified systems on $H,G,K$ admit *some* rebracketing isomorphism. An earlier argument gives a normal-subgroup criterion. The following test uses only maps on the incoming factors, multiplication tables and kernels, and also recovers the new cocycles. Use normalized sections, changing the incoming sections first if needed.

Write $B=H\#_\alpha^f G$, $E=B\#_\beta^g K$. Search for a homomorphism $u:H\to K$ and pointed set maps $v:G\to K,\ t:K\to K$ satisfying, for all arguments,
\[
v(x)u(h)v(x)^{-1}=u(\alpha_x(h)),\qquad
v(x)v(y)=u(f(x,y))v(xy),
\]
\[
t(z)U(b)t(z)^{-1}=U(\beta_z(b)),\qquad
t(z)t(z')=U(g(z,z'))t(zz'),\qquad U(h,x)=u(h)v(x).
\]
Require $U(B)t(K)=K$. Form the explicit list $F=\{(b,z):U(b)t(z)=1\}$. Finally search for labels $c_a\in G$ on this list with
\[
c_{(b\beta_z(b')g(z,z'),zz')}=c_{(b,z)}c_{(b',z')},\qquad
c_{(1,z)a(1,z)^{-1}}=1\ \text{and}\ c_{(b,1)a(b,1)^{-1}}=1
\quad\text{whenever } c_a=1 .
\]
Require all labels to occur and the subtable with label $1$ to be isomorphic to $H$. This is a finite decision test for finite input groups.

The first equations exactly say $(b,z)\mapsto U(b)t(z)$ is a surjection $E\to K$, by multiplying the section representatives. The second test gives a surjection $F\to G$ whose kernel $N$ is normal in $E$ since the indicated elements generate $E$ as a monoid. Hence $F/N\simeq G$ and $E/F\simeq K$. Use a pointed section $K\to E/N$, then a pointed section $E/N\to E$. For either section $s$ the new weak action is conjugation by $s(x)$, and the factor set is $s(x)s(y)s(xy)^{-1}$ transported to the identified kernel. Multiplication of kernel and section representatives gives the required isomorphisms. Conversely any rebracketing supplies $E\to K$ and $F\to G$ by projection, and evaluation on the incoming sections supplies the three maps. No preservation of the incoming $H$ is implicit.

Universal existence fails. Take $H=G=C_2$ with trivial first system, $K=C_3$ cyclically permuting the three nonidentity elements of $B=C_2^2$, and trivial outer cocycle. Every subgroup of order two lies in $B$ by projection to $K$ and none is normal. So no rebracketing exists.

The original question appears in [ALGEBRA-4](https://arxiv.org/abs/0805.4077). The prior comparison uses [the archived write-up](https://github.com/sparklesviii23/solved-conjectures/blob/main/results/abstract-algebra/bucharest-algebra-4-agore-2008/README.md) and [the ledger](https://github.com/sparklesviii23/solved-conjectures/blob/main/README.md).

## References and supporting material

A. L. Agore, G. Militaru, *Crossed product of groups. Applications* (2008), [arXiv:0805.4077](https://arxiv.org/abs/0805.4077).

[Problem statement](../problem.md) · [Earlier material](../README.md)
