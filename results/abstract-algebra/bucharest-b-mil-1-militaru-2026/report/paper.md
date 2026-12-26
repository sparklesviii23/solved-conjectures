# Natural extensions on a disjoint union of Yang–Baxter solutions

**Pomirleanu Vlad-Andrei**

[Research files](https://github.com/sparklesviii23/solved-conjectures/tree/main/results/abstract-algebra/bucharest-b-mil-1-militaru-2026/report) · Proposed proof

## Abstract

Suppose that each set in a disjoint family carries a solution of the quantum Yang–Baxter equation. On a pair from one component the extension uses the given map. On a pair from different components it acts as the identity. The equation reduces to the original component equation or to a single nontrivial operation according to the component labels of the three inputs. The choice of mixed operation depends on the convention for the equation.

## Introduction

### The problem

Two separate solutions of the Yang–Baxter equation specify what happens when both inputs come from the same set. A rule for mixed pairs extends the solutions to the union. Checking the possible locations of three inputs verifies compatibility with the quantum form of the equation.

### Method

With three different labels every pair operation is mixed. With two labels there is a single same-component pair. Only three identical labels require the original Yang–Baxter equation on a component.

## Extension on mixed pairs

Problem 1 uses the quantum equation $R_{12}R_{13}R_{23}=R_{23}R_{13}R_{12}$, equation (0.1) in the source. It asks for a natural extension of arbitrary prescribed $R_i$ on $X_i^2$ to the disjoint union. The earlier construction used a braid flip. In the source convention the mixed-block default is the **identity**.

Here is a family containing that canonical choice. For every $i\ne j$ choose endomorphisms $a_{ij}$ of $(X_i,R_i)$ and $b_{ij}$ of $(X_j,R_j)$. Require all chosen maps acting on any one block to commute, and require
\[
 (a_{ij}\times1)R_i(1\times b_{ji})=(1\times b_{ji})R_i(a_{ij}\times1)
\]
for each ordered pair of distinct indices. Set $R|_{X_i^2}=R_i$ and $R(x,y)=(a_{ij}x,b_{ij}y)$ on $X_i\times X_j$. These requirements always allow identities. For nontrivial choices one may take $a_{ij}=b_{ji}^{-1}$ to be commuting solution automorphisms on each block, since for invertible maps the displayed condition is equivalent to commutation of $R_i$ with $a_{ij}\times b_{ji}^{-1}$.

On three distinct blocks the three pair operations commute coordinatewise. On one block use the given equation. For colours $i,i,j$ the two mixed operations commute and act jointly on the repeated block as $a_{ij}\times a_{ij}$, which commutes with $R_i$ by the endomorphism property. For colours $j,i,i$ the corresponding map is $b_{ji}\times b_{ji}$. For $i,j,i$ the mixed operations commute on the middle coordinate, and the displayed condition is exactly the required equality on the two outer coordinates. For the canonical identities all these checks hold without extra assumptions on the $R_i$.

The canonical choice is functorial under blockwise morphisms with an injective map of block indices and remains bijective if every $R_i$ is bijective. A map that merges two blocks need not preserve a mixed identity. Bi-connectedness is impossible for any extension of a nontrivial partition since by definition the prescribed blocks themselves are closed on their squares.

The original question appears in [B-MIL-1](https://arxiv.org/abs/2610.30845). The prior comparison uses [the archived write-up](https://github.com/sparklesviii23/solved-conjectures/blob/main/results/abstract-algebra/bucharest-b-mil-1-militaru-2026/README.md) and [the ledger](https://github.com/sparklesviii23/solved-conjectures/blob/main/README.md).

## References and supporting material

Gigel Militaru, *Bipartite solutions of the set-theoretic Yang--Baxer equation* (2026), [arXiv:2610.30845](https://arxiv.org/abs/2610.30845).

[Problem statement](../problem.md) · [Earlier material](../README.md)
