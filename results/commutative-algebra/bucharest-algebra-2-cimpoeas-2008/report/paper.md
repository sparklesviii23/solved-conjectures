# Stanley depth of every power of the homogeneous maximal ideal

**Pomirleanu Vlad-Andrei**

[Research files](https://github.com/sparklesviii23/solved-conjectures/tree/main/results/commutative-algebra/bucharest-algebra-2-cimpoeas-2008/report) · Proposed proof

## Abstract

Let $\mathfrak m$ be the homogeneous maximal ideal in a polynomial ring in $n$ variables. For $k\geq1$ the proposed formula is $\operatorname{sdepth}(\mathfrak m^k)=\lceil n/(k+1)\rceil$. A circular marking rule partitions a family of hitting sets. The corresponding Stanley spaces give the required lower bound. Counting monomials in consecutive degrees gives the opposite inequality.

## Introduction

### The problem

The Stanley depth of a monomial ideal measures how many variables can remain free in each piece of a decomposition. A circular marking rule partitions the monomials in every power of the homogeneous maximal ideal. The proposed formula is the number of variables divided by one more than the power, rounded up.

### Method

A Stanley space permits arbitrary multiplication by the variables in a designated subset. To attain the depth bound, these subsets must be large throughout a disjoint decomposition. The cyclic marking rule supplies a unique assignment of monomials to the spaces.

## Statement of the problem

For every field $K$ and $n,k\ge1$, with $\mathfrak m=(x_1,\ldots,x_n)$,
\[
 \operatorname{sdepth}(\mathfrak m^k)=\lceil n/(k+1)\rceil .
\]
The archive reduced the question to cyclic hitting sets, with a gap starting at depth ten. The new interval construction below handles every parameter. For completeness the reduction in [the earlier proof, Sections 2–5](https://github.com/sparklesviii23/solved-conjectures/blob/main/results/commutative-algebra/bucharest-algebra-2-cimpoeas-2008/result.md) is included in full mathematical outline.

## 1. Cyclic hitting sets

Let $w\ge1,\ m\ge2,\ r=mw+1$. Consider the subsets of $\mathbb Z/r$ meeting every window of $w$ consecutive points. They have a disjoint partition into Boolean intervals with top sizes at least $w+1$.

Indeed a nonempty set hits every window iff each selected point has another selected point among its next $w$ positions. Multiply all labels by $m$ modulo $r$, a permutation since $r=mw+1$. In the new order draw an arrow from $x$ to $z$ if their positive forward distance belongs to $\{m,2m,\ldots,wm\}$. The condition becomes positive outdegree at every selected vertex in the induced directed graph.

In any nonempty selected set mark the vertices whose preceding cyclic gap is **not** divisible by $m$. Count the gap at a singleton as $r$. There is always a mark since the gaps sum to $r$. Suppose consecutive selected vertices $x,y$ have gap divisible by $m$. For each other selected $z$, the two forward distances from $x,y$ to $z$ differ by that multiple of $m$, and the same holds for the two distances from $z$. Thus $x,y$ have identical adjacencies to the external vertices. Also $x\to y$ but $y\not\to x$ since $m\nmid r$. Deleting $y$ preserves positive outdegree everywhere in both directions. The external vertices still have $x$ in place of $y$, and $y$ had an outgoing edge precisely when $x$ has one after the deletion. The following gap changes only by a multiple of $m$, preserving the marks. This includes the case of two selected vertices.

Iterate to leave exactly the mark set $T$. Conversely all sets with these marks form a single interval $[T,U]$. In each gap of length $g$ between consecutive marks one may independently insert any points at strictly intermediate forward distances divisible by $m$ from the left mark. The last gap before each mark remains nondivisible. Thus
\[
 |U|=\sum_{g}\lceil g/m\rceil\ \ge\ \lceil r/m\rceil=w+1.
\]
Keep the intervals whose mark set has positive outdegree everywhere and undo the permutation. This proves the claimed partition and, with $m=j+1,\ w=d-1$, every outstanding statement $\mathrm{HS}(d,j)$.

## 2. Reduction to tight monomial parameters

The upper bound follows by counting monomials of degrees $k,k+1$. Each degree-$k$ monomial must start its own Stanley space of dimension at least the proposed depth $d$. It contributes at least $d$ distinct monomials of degree $k+1$, disjoint across spaces. Thus $d\le\lfloor(n+k)/(k+1)\rfloor=\lceil n/(k+1)\rceil$.

For the lower bound it suffices to treat $n=(k+1)(d-1)+1$ for $d\ge2$. Otherwise induct on $n$, splitting at exponent $a$ of $x_n$. For $0\le a<k$ the remaining ideal is $\mathfrak m_{n-1}^{k-a}$, whose depth bound by induction is at least $\lceil(n-1)/(k+1)\rceil$; all $a\ge k$ give one full space. Outside the tight case the ceiling has not decreased for $n>1$. The case $n=1$ is principal.

Fix a tight case and put $w=d-1$. For an exponent vector $a$ on the $n$ cyclic positions assign step $c_i=w a_i-1$. A nonempty cut $P$ partitions the cyclic word into arcs beginning at its positions and ending just before the next cut. Call it valid if every arc has total $T\ge-1$, $T\equiv-1\bmod w$, and every proper nonempty prefix has sum strictly above $T$. The full cut always works.

For a vector $u$ with negative total, there is a unique cut $G(u)$ with arc totals $-1$ and proper nonempty prefixes nonnegative. Indeed lift the walk to the integers. It tends to $+\infty$ towards the past and steps down by at most one. Cut at strict new lows relative to the whole past. These are first visits to descending consecutive levels, periodic modulo $n$, numbering $n-w|u|$ per period. Between two records the walk stays at or above the starting level. Conversely arcs with the stated properties give exactly these records.

A valid cut of $a$ is uniquely expressible as
\[
 a=u+\beta,\qquad P=G(u),\qquad \operatorname{supp}\beta\subseteq P .
\]
In fact set $\beta_p=(T_p+1)/w$ at each start. On a singleton arc this equals $a_p$, and on longer arcs the first step exceeds $T_p$ so $a_p>\beta_p$. Subtraction gives exactly the record arcs. Conversely adding any such $\beta$ preserves validity by raising the first step of each arc.

## 3. Minimal cuts and the decomposition

Valid cuts are closed under intersection, which is always nonempty. To see the key nesting property, let $(x,x')$ be the interior between consecutive points of a valid cut $P$ in the periodic lift, and $W$ the walk of $a$. Then $W(t)>W(x')\ge W(x)-1$ there. If a valid cut $Q$ has points inside, the first must have predecessor $x$. A predecessor before $x$ would force $W(x)$ strictly above the first interior value, impossible by integrality. The last interior point must have successor $x'$, since a later successor would force $W(x')$ strictly above a value at least the last interior value minus one. Thus both endpoints are common. Between consecutive common points the cuts cannot both have interior points, since the first interior point of one cut lies inside an arc of the other, whose endpoints would have to be common. Each common arc is therefore already an arc of one cut. This proves the intersection assertion.

In particular a valid cut with $d$ points is unique if it exists. Splitting any arc into more than one valid arc requires at least $w+1=d$ smaller arcs, because all arc lengths are $1\bmod w$. If two distinct $d$-cuts existed, a split arc would contain at least $d-1$ interior points of the other cut as well as two distinct common endpoints, impossible.

For a valid cut of size $>d$ with data $\beta$, a proper valid coarsening exists exactly when some positive $\beta_p$ is followed by $w$ zero entries in cut order. Such $w+1$ arcs can be merged, since their totals are $w\beta_p-1,-1,\ldots,-1$ and every proper nonempty suffix of this list has negative total. Interior prefix tests follow from validity within each arc. Conversely a nontrivial merged block has at least $w+1$ arcs and must contain a positive entry or its total would be too small. The last positive entry must be followed by at least $w$ zeros: if it is first this follows by length, otherwise the suffix beginning at it must have strictly negative total.

For $|a|\ge k$, if there is a valid $d$-cut the monomial lies in exactly one space $x^uK[x_i:i\in G(u)]$, $|u|=k$, of dimension $d$. A valid singleton cut also implies a $d$-cut. Its record vector $v$ has degree $k+1$ and $v_p\ge1$ at the cut by the first-prefix condition. For $u=v-e_p$ the walk beginning at $p$ has total $-d$ and every proper prefix sum is greater than $-d$, so $p$ is a record position by periodicity. Thus $a-u$ is supported on $G(u)$.

Otherwise take the intersection of all valid cuts. Its size is $1\bmod w$ and neither one nor $d$, so it is $r=(j+1)w+1$ for some $1\le j\le k$. Its vector $u$ has degree $k-j$, hence $\beta$ is nonzero. The coarsening test says its support hits every $w$-window in the cyclically ordered $G(u)$. Conversely any such $\beta$ and $u$ give exactly this minimal cut, by the intersection and coarsening facts. They give degree at least $k$ since a hitting set has size at least $\lceil r/w\rceil=j+2$. Thus these pieces are disjoint from one another and the first spaces.

For each $u$ apply §1 on $G(u)$. Each interval $[T,U]$ yields the Stanley space $x^u(\prod_{i\in T}x_i)K[x_i:i\in U]$, exactly the required support range. Its dimension is at least $d$. Only finitely many $u$ occur. This finishes the lower bound.

The original question appears in [ALGEBRA-2](https://arxiv.org/abs/0808.2657). The prior comparison uses [the archived write-up](https://github.com/sparklesviii23/solved-conjectures/blob/main/results/commutative-algebra/bucharest-algebra-2-cimpoeas-2008/README.md) and [the ledger](https://github.com/sparklesviii23/solved-conjectures/blob/main/README.md).

**Finite check.** Run `python3 -I check.py` here for [the auxiliary check](check.log) of all 891,126 nonempty subsets in the 34 parameter pairs with cycle size at most 17. This tests the interval construction. The proof above handles unrestricted sizes.

## References and supporting material

Mircea Cimpoeaş, *Some remarks on the Stanley depth for multigraded modules* (2008), [arXiv:0808.2657](https://arxiv.org/abs/0808.2657).

[Problem statement](../problem.md) · [Earlier material](../result.md)

[check.log](check.log) · [check.py](check.py)
