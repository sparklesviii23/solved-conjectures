# The minimum braid-solution degree as a finite formula, and the exact value for the alternating group of degree five

**Pomirleanu Vlad-Andrei**

[Research files](https://github.com/sparklesviii23/solved-conjectures/tree/main/results/abstract-algebra/bucharest-algebra-75-militaru-2026/report) · Proposed proof

## Abstract

For a finite group $G$, let $\nu(G)$ be the least cardinality of a nonempty set admitting a solution of the braid equation with full automorphism group $G$. No bijectivity condition is imposed. A uniform construction makes the minimization finite. Subgroup and partition data give a test at each size and recover a realizing map. The calculation for the alternating group of degree five gives $\nu(A_5)=12$.

## Introduction

### The problem

How few points can carry a braid equation whose symmetries form a prescribed finite group? An explicit construction bounds the search, and a finite test finds a smallest example. For the alternating group on five letters the proposed minimum is twelve points.

### Method

Invariance under the prescribed group still allows extra symmetries. The test for each candidate table must exclude every proper enlargement of the group action.

## Scope

[Militaru, Remark 3.4, p. 9](https://arxiv.org/pdf/2611.03380#page=9) asks how to find, for a given finite group $G$, the smallest set carrying a solution of $R_{12}R_{23}R_{12}=R_{23}R_{12}R_{23}$ whose full automorphism group is isomorphic to $G$. No bijectivity, rack or nondegeneracy condition is imposed. Write $\nu(G)$ for the minimum nonempty size. Below is a finite formula from the group table, a general algorithm returning a witness, and the calculation $\nu(A_5)=12$. The formula is exact but potentially expensive. It does not assert that a short expression in familiar group invariants or a polynomial-time algorithm exists.

## A uniform upper bound

Let $m=|G|>1$ and choose distinct nonidentity generators $s_1,\ldots,s_d$. Put
\[
 b(1)=0,\qquad b(d)=\min\{j\ge2:j!\ge d-1\}\quad(d\ge2).
\]
Then
\[
                       \mu(G)\le \nu(G)\le N=m+d+b(d).
\]
The lower bound is the faithful permutation degree. A greedy generating list that only adjoins an element outside the subgroup so far gives $d\le\lfloor\log_2 m\rfloor$.

Use the bipartite solution of [Militaru, Theorem 2.1, pp. 3–4](https://arxiv.org/pdf/2611.03380#page=3). Put $Y=\{1,\ldots,d\}$ and $Z=G\sqcup W$ with $|W|=b(d)$. Let $f_i$ act on $G$ by right multiplication by $s_i$. If $d\ge2$, take $W=\{0,\ldots,b(d)-1\}$, put $f_1(j)=\max(0,j-1)$ there and use distinct permutations of $W$ for $f_2,\ldots,f_d$. On $Y\sqcup Z$ take $R(i,z)=(f_i(z),i)$ for $i\in Y,\ z\in Z$ and leave every other ordered pair fixed. This is idempotent and satisfies the braid equation. In a triple either side moves every $Y$-entry past all $Z$-entries to its right, without changing the order within each side. Each moved $Z$-entry encounters the same labels in the same order, so no commutation hypothesis is needed.

An automorphism preserves $Y,Z$ as the projections of the nonfixed pairs. Writing its parts as $\alpha,\beta$, the requirement is $\beta f_i=f_{\alpha(i)}\beta$. For $d\ge2$, $f_1$ alone is nonbijective. Its fixed point and all iterated preimages form exactly $W$, because $s_1\ne1$, and their distinct distances from the fixed point force $\beta$ to fix $W$ pointwise. The distinct permutations there force every remaining label to be fixed. For $d=1$ the only label is fixed anyway. Thus $\beta$ on $G$ commutes with the right translations by generators, so it is an arbitrary left translation and the group is precisely $G$.

## Exact formula using subgroups and partial tables

Here is a formula with no minimum over unknown braid solutions. For each $n\le N$ use $X=\{1,\ldots,n\}$. For $H\le S_n$ take an orbit representative $p_o$ from each orbit $o$ on $X^2$. Form a finite set
\[
                    D_o=(X^2)^{H_{p_o}}.
\]
A choice $z_o\in D_o$ specifies the whole $H$-equivariant row of values $R(hp_o)=h z_o$ and all choices are independent.

Define a finite collection $\mathcal B_H$ of forbidden partial assignments as follows. On each representative of a triple orbit, perform both three-step braid computations, branching only on the $D_o$ of a new queried input orbit and reusing a previous assignment whenever applicable. For unequal outputs record the partial assignment used in those computations. This involves at most six orbit variables per recorded assignment. Discard duplicates. For any compatible subcollection $J$ write $d(J)$ for the union of its domains. Put
\[
 P(H)=\sum_{\substack{J\subseteq\mathcal B_H\\J\ \mathrm{compatible}}}
       (-1)^{|J|}\prod_{o\notin d(J)}|D_o|,\qquad
 C_n(G)=\sum_{\substack{H\le S_n\\H\simeq G}}
                 \sum_{H\le L\le S_n}\mu_{\mathrm{sub}}(H,L)P(L).
\]
Compatibility means agreement on all common variables, and $\mu_{\mathrm{sub}}$ is the ordinary Möbius function of the finite subgroup lattice, recursively $\mu(H,H)=1$ and $\mu(H,L)=-\sum_{H\le J<L}\mu(H,J)$. Every input is obtainable from finite permutation multiplication and the given group table, with isomorphism decidable by testing table bijections.

By inclusion-exclusion $P(H)$ counts exactly the $H$-equivariant solutions: a violated triple is carried by equivariance to a violated representative, and a recorded bad computation remains bad under every completion. Möbius inversion therefore makes the inner sum in $C_n(G)$ count the labeled solutions with **exact** group $H$. There is no overcount from different abstract identifications with $G$. Thus
\[
 \boxed{\displaystyle
          \nu(G)=1+\sum_{j=1}^{N-1}
            \left[\sum_{n=1}^{j} C_n(G)=0\right].}
\]
Indeed an initial segment has zero total until the first realization and all later segments have positive totals. The cutoff proves eventual positivity. With $G=1$ take $N=1$; if empty solutions are admitted the corresponding minimum for $G=1$ is zero.

### Producing a table

The same counts with prescribed entries can be used to choose entries successively while retaining positive count. An alternative implementation [minimum.py](minimum.py) uses the orbit variables directly and stops at the first witness. It lists subgroup representatives of the abstract input up to conjugacy by adjoining generators, then forms disjoint unions of the corresponding left coset actions. Every faithful action occurs up to relabeling because each transitive constituent is a coset action. For each image $H$ it discards a forced additional symmetry when found, branches on orbit variables, rejects any determined failed triple and checks for extra commuting permutations by extending partial bijections. The latter rejection only uses the equations already determined by the partial bijection. This exhausts the possibilities through a proven finite bound.

Replay `python3 minimum.py` for the [small witnesses](minimum.log), or supply the path to a JSON multiplication table with entries $0,\ldots,m-1$ and identity 0. Output consists of the minimum and the table of ordered-pair values. This algorithm and the counting formula need not be efficient on large inputs.

## A nonabelian example where the lower bound is far from sharp

The earlier [degree-ten exclusion](https://github.com/sparklesviii23/solved-conjectures/blob/main/results/abstract-algebra/bucharest-algebra-75-militaru-2026/paper.md) left $11\le\nu(A_5)$ with no exact value. In fact
\[
                                \nu(A_5)=12 .
\]

**Lower bound.** The exact certificate [a5.py](a5.py) starts from even permutations of five letters and generates all subgroups by successive adjunction of an element. It checks that the only transitive actions of sizes through eleven have sizes $1,5,6,10$, each with a single conjugacy class of stabilizers. Representatives are a point, the natural action, conjugation on the six subgroups of order five, and the action on the ten unordered pairs of letters. These are all realized by restrictions from $S_5$. Every possible faithful action in this range is a sum of singleton orbits and one of the lists $(5),(6),(5,5),(5,6),(10)$.

For the first four lists, with every allowable number of singleton orbits, the certificate verifies on every possible orbit table that a fixed odd transposition of $S_5$ also commutes with it. For the last list it checks the braid condition on representatives of all triple orbits. On ten points there are 400 possible equivariant maps and six braid solutions. On eleven points there are 69,696 possible equivariant maps and 82 braid solutions. All admit the same odd extension, outside the intended group. This rules out every degree at most eleven.

**Upper bound.** Take the $A_5$ conjugacy class of a five-cycle. It has size $60/5=12$. The conjugation quandle has full automorphism group $A_5$ by [Militaru, the alternating group construction, pp. 14–15](https://arxiv.org/pdf/2612.01235#page=14). Explicitly the class generates the centerless simple group $A_5$, and the right translations are its faithful conjugation action. A quandle automorphism normalizes this group and carries the translation indexed by each point to the translation indexed by its image. Thus it induces an automorphism of $A_5$ preserving this class, and injectivity of the point-to-translation map recovers the original permutation. Every automorphism of $A_5$ comes from $S_5$ (also obtained from the five index-five subgroups above, on which $A_5$ acts faithfully). Odd conjugations cannot stabilize the class because the $S_5$-centralizer of a five-cycle is the cyclic subgroup it generates, entirely contained in $A_5$. Conversely the inner automorphisms work. The map $(x,y)\mapsto(y,yxy^{-1})$ is a braid solution by self-distributivity and has exactly that automorphism group.

Run `python3 a5.py` and compare [a5.log](a5.log). The check is finite and uses only permutation tables. The failure of the faithful-degree guess is particularly visible here, with $\mu(A_5)=5$. Further work could reduce the subgroup-lattice count to tractable structural expressions on larger simple families. The general formula above resolves the finite construction problem without claiming such a simplification.

## References and supporting material

G. Militaru, *Centralizers of maps as automorphism groups of Yang–Baxter solutions* (2026), [arXiv:2611.03380](https://arxiv.org/abs/2611.03380).

[Problem statement](../problem.md) · [Earlier material](../paper.pdf)

[a5.log](a5.log) · [a5.py](a5.py) · [minimum.log](minimum.log) · [minimum.py](minimum.py)
