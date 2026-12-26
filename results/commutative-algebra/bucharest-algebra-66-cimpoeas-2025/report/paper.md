# Exact Stanley length for arbitrary monomial ideals on three generators

**Pomirleanu Vlad-Andrei**

[Research files](https://github.com/sparklesviii23/solved-conjectures/tree/main/results/commutative-algebra/bucharest-algebra-66-cimpoeas-2025/report) · Proposed proof

## Abstract

Let $I$ be a monomial ideal with three minimal generators in a polynomial ring over a field. In each variable the three exponents determine two successive differences. Summing these differences according to the positions of the extreme exponents gives six integers. A partition into boxes expresses the Stanley length of $I$ in terms of these integers. The formula specializes to the degree formula for complete intersections and explains why degrees alone do not suffice in general.

## Introduction

### The problem

Three monomials can have the same degrees as another triple while sharing their variables differently. That overlap affects the shortest Stanley decomposition. Sorting the three exponents of each variable gives a formula that accounts for overlap and recovers the proposed degree formula in the complete intersection case.

### Method

A common monomial factor translates all exponent vectors. After translation, the two gaps between consecutive exponents in each variable play different roles in the lower bound and in the matching construction.

## Problem and results

[Cimpoeaş, Remark 3.12, pp. 17–18](https://arxiv.org/pdf/2507.17935#page=17) first asks for a formula on all triples, then proposes a degree formula with a reduction to disjoint supports. The latter reduction assumes a monomial complete intersection. The argument settles both readings. The conjectured formula holds for all complete intersections. For arbitrary triples it is false as a degree-only formula, and the following formula replaces it.

Over any field $K$ take $I=(u_1,u_2,u_3)\subset K[x_1,\ldots,x_n]$ with these three generators minimal. In each variable separately sort their exponents as
\[
                        e_i\le e_j\le e_k .
\]
Add $e_k-e_j$ to a counter $a_k$ and $e_j-e_i$ to a counter $b_i$, all six counters initially zero. Ties are harmless. Put $B=b_1+b_2+b_3$. Then the minimum number of Stanley spaces in a decomposition of $I$ is
\[
 \boxed{\displaystyle
 \operatorname{slength}(I)=
 1+B+\min\left(a_1+a_2+a_3,\
       \min_{k=1,2,3}\Big[a_k\big(1+\min_{i\ne k}a_i\big)-b_k\Big]\right).}
                                                                    \tag{1}
\]
In a complete intersection the supports are disjoint, $b_i=0$ and $a_i=\deg(u_i)$. Sorting degrees $d_1\le d_2\le d_3$ gives exactly $1+\min(d_1+d_1d_2,d_1+d_2+d_3)$. For $(xy,xz,yz)$ instead all $a_i=0$, all $b_i=1$, and the answer is three rather than seven.

## Reduction to boxes, including powers

Write $g$ for the exponent vector of $\operatorname{lcm}(u_1,u_2,u_3)$. In the grid $0\le y\le g$ use the reversed coordinates $y=g-v$ of a monomial $x^v$ with $v\le g$. Say generator $i$ is **excluded** at a coordinate level $y_j$ if $g_j-y_j<\deg_{x_j}(u_i)$. At zero nothing is excluded. The admissible points, corresponding to $x^v\in I$, are exactly those with some index not excluded by any coordinate.

A Stanley space $x^c K[x_j:j\in Z]$ intersects the grid either in the empty set or a box with each coordinate fixed or ranging from 0 to a specified upper bound. Conversely any partition of the admissible points into such boxes yields a Stanley decomposition of the same length. In the converse, make any coordinate with lower bound zero a free variable, even if its upper bound is also zero. Indeed one extends the grid to all exponents by replacing $v_j$ by $\min(v_j,g_j)$ before identifying a box. Membership in $I$ is unchanged by that truncation, and each box has a Stanley space as its preimage. Thus it suffices to find the minimum box count.

Call a positive coordinate level a single of class $S_i$ if it excludes exactly $i$, and a double of class $D_k$ if it excludes the two indices other than $k$. A level excluding all three is never admissible. Every positive level excludes at least one, since $g_j$ is a maximum. Counters $a_i,b_k$ count the levels in $S_i,D_k$ respectively, with different coordinates or heights counted separately. In one coordinate the levels, in increasing order, consist of zero, possibly one class of singles, possibly one class of doubles, and finally any inadmissible levels. Excluded sets increase by inclusion. In particular two distinct single classes always use different coordinates.

## Constructing the upper bounds

The following operations give actual boxes. To select a first occurrence of a class, order the variables once and specify both the first coordinate in that class and its positive level. Require earlier coordinates to avoid the class while respecting all other constraints. The argument spells out why the remaining ranges start at zero.

All points involving a double $D_k$ must allow generator $k$. Thus they have no doubles of other classes, and their singles are restricted to $S_i$ with $i\ne k$. The points having such a double split into $b_k$ boxes by first occurrence. Before that occurrence allow all levels compatible with generator $k$ except doubles, and after it all levels compatible with $k$. Those are initial segments by monotonicity of exclusion, even when single and double levels share a coordinate. This treatment can be applied independently to any chosen set of double classes.

* **Cyclic choice.** Treat all three double classes as above. Put zero in its own box. The remaining points use one or two of the three single classes. Read subscripts cyclically and classify by “$S_i$ occurs and $S_{i+1}$ does not”. Exactly one of these three tests holds for every nonempty proper subset of classes. Use first occurrence of $S_i$ to split this family into $a_i$ boxes. With all doubles forbidden and each coordinate carrying at most one class of singles, every unspecified range is an initial segment. The total is $1+B+\sum_i a_i$.

* **Choice of a surviving generator $k$.** Treat only the double classes $D_i$ with $i\ne k$ by first occurrence. All points compatible with generator $k$ form one box, including all remaining doubles, and disjoint from the previous boxes. The rest contain $S_k$, contain no doubles, and cannot use both other single classes. Denote the other indices by $i,j$ with $a_i\le a_j$. For each of the $a_k$ first occurrences of $S_k$, take one box where $S_i$ is absent, allowing $S_j$ freely, and $a_i$ boxes where $S_i$ occurs and $S_j$ is absent. In the latter specify the first occurrence of $S_i$ as well. The two first occurrences use different coordinates. The count is $1+B-b_k+a_k(1+a_i)$.

Taking the better choice gives the right side of (1).

## Lower bound from points of support at most two

In an arbitrary box partition call an axis point (one positive coordinate) absorbed if it belongs to the box containing zero. Charge one box for zero. Every unabsorbed axis point forces its own box: the positive coordinate must be fixed there, since otherwise the box contains zero. Two unabsorbed axis points cannot share a box. Charge one per such point. Mark it by any generator surviving at the top corner of its box. This generator survives everywhere in the box. In particular a double of class $D_k$ must be marked $k$ if unabsorbed.

Consider a pair of axis levels in different coordinates whose combined point allows a unique generator $k$. Unless both are absorbed, or one is unabsorbed and marked $k$, charge one more box. Indeed it is outside the origin box, and the only possible axis boxes are those of its two constituent levels. Neither can cover it if the marking test fails. Both positive coordinates must then be fixed in the box containing it, so distinct charged pairs require distinct additional boxes.

First ignore all doubles. The charge from the singles, excluding the origin, is at least
\[
          M=\min\left(\sum_i a_i,\ \min_k a_k(1+\min_{i\ne k} a_i)\right).       \tag{2}
\]
To see this, only use pairs from distinct single classes. Each class consists of levels marked absorbed or marked by one of the other two generators. For each nonempty class independently sample one of its levels uniformly and copy its mark to the whole class. A class of size zero can be assigned any unabsorbed mark. The expected charge is unchanged. For each pair of distinct classes the expected number of charged pairs equals their size product times the original fraction meeting the charge test. Axis charges are linear. At most two classes can be absorbed in any outcome, since the original origin box has a surviving generator.

If none are absorbed the axis charge is $\sum_i a_i$. With exactly one absorbed class the other two marks can each cover at most one of the three class pairs, so some full class pair is charged. With two absorbed classes the remaining mark covers at most one of its two incident pairs, so again some full class pair is charged. In either case the single-axis charge is at least the smallest $a_i$, and the pair charge at least the product of the two smallest $a_i$. Their sum gives the second entry in (2). This remains valid with zero sizes. Averaging proves (2).

If no doubles were absorbed, the additional $B$ axis charges give the required lower bound. Otherwise all absorbed doubles have the same class $D_k$, since any two different double classes would leave no surviving generator in the origin box. Let $h>0$ count these absorbed doubles. The origin box is compatible with $k$, hence every $S_k$ level is unabsorbed.

Suppose some unabsorbed level from a class $S_i$, $i\ne k$, is marked by a generator different from $k$. It pairs with **each** absorbed double to give a charged pair allowing exactly $k$. They cannot use the same coordinate, because in a coordinate containing an absorbed double all admissible single levels lie below it and are absorbed as well. These $h$ charges supplement the $B-h$ double-axis charges and restore the lower bound $1+B+M$.

In the only remaining case all unabsorbed singles outside $S_k$ are marked $k$. Each level in $S_k$ costs its own box and can have its mark cover the pairs to just one other single class. All pairs to the other class must be charged, since their unique surviving generator differs from $k$ and the partner cannot have that mark. This costs at least $\min_{i\ne k}a_i$ per level of $S_k$. Including $B-h\ge B-b_k$ double-axis charges gives at least $1+B-b_k+a_k(1+\min_{i\ne k}a_i)$. This proves (1).

## Limitations of the earlier argument

A polarization-only lower bound would not by itself give a matching construction upstairs for overlaps. The direct grid proof keeps different levels of the same coordinate mutually exclusive. That distinction is important in the double-axis argument. The earlier [disjoint-block calculation](background-403-research.md) is recovered when every $b_i=0$.

Run `python3 check.py` from the directory containing the source files. The [log](check.log) records independent exact-cover minimization for all 514 minimal triples in the indicated small grids, including generators with overlapping supports and powers. No finite search is needed for the proof. A further problem is to extend the marking argument to four generators, where two singles need not leave a unique survivor.

## References and supporting material

Mircea Cimpoeaş, *On the Stanley length of monomial ideals* (2025), [arXiv:2507.17935](https://arxiv.org/abs/2507.17935).

[Problem statement](../problem.md) · [Earlier material](../paper.pdf)

[check.log](check.log) · [check.py](check.py)
