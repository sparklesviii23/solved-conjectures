# Diameter of the parabolic-taxicab sphere

**Pomirleanu Vlad-Andrei**

[Research files](https://github.com/sparklesviii23/solved-conjectures/tree/main/results/number-theory/bucharest-b-crz-1-cobeli-2024/report) · Proposed proof

## Abstract

Write $T_j=j(j+1)/2$, $\epsilon=r\bmod 2$ and $m=(r+\epsilon)/2$. The diameter of the parabolic taxicab sphere of integer radius $r\geq1$ is twice the least nonnegative integer $k$ satisfying $T_{k+\epsilon}\geq2T_m+\epsilon$. The necessary inequality comes from a pair of boundary points. A covering argument for the possible coordinates supplies the reverse bound and accounts for the change at odd radii.

## Introduction

### The problem

The diameter of a sphere depends on how distance is measured. In the parabolic taxicab metric, the answer can be read from the first triangular number to cross an explicit threshold. The odd-radius case requires a strict comparison that can change the answer by an entire step.

### Method

A pair of boundary points gives the lower bound. For the upper bound every admissible pair must be covered within the proposed distance. An interval test reduces the remaining small radii to a finite verification.

## Statement of the problem

[Cobeli et al., Problem 2.1(i)](https://arxiv.org/abs/2408.01864). Put $T_j=j(j+1)/2$, $\epsilon=r\bmod 2$, and $m=(r+\epsilon)/2$. For every integer $r\ge1$ the diameter is
$$\boxed{\,2\min\{k\in\mathbb Z_{\ge0}:T_{k+\epsilon}\ge 2T_m+\epsilon\}\,}.$$
Equivalently it is $2(\lceil(\sqrt{1+8(2T_m+\epsilon)}-1)/2\rceil-\epsilon)$. Below, $k$ denotes this minimum. The strict improvement by one in the odd triangular-number comparison matters at $r=3,27$.

## Coordinates and a lower bound

Use the height $h=|x-y|$, the integer $z=(x+y-h^2)/2$, and, for $h>0$, the sign of $x-y$. These determine the point. In addition to the four unit translations the graph has the two involutions replacing $x$ by $2y+1-x$ or $y$ by $2x+1-y$. Every edge changes height by one. On crossing from height $i$ to $i+1$ an involution changes $z$ by zero and reverses the sign, while a translation preserves the sign and changes $z$ by $-i$ or $-i-1$. Downward moves are the reverses. At height zero there is no sign restriction and either outgoing sign is possible with either type of step. These rules follow by substitution.

From height $h$ to height $l$ in $s$ steps, put $H=(s+h+l)/2$. The increase in $z$ is at most $T_H-T_l$. Indeed upward steps contribute at most zero and a downward step contributes at most its starting height. Moving every ascent before every descent maximizes the latter sum. If both moves occur and their order contains a descent before an ascent, exchanging a consecutive down-up pair increases the sum strictly. Thus at positive heights equality forces all ascents first, using involutions, followed by descents using translations. By reversal the decrease is at most $T_H-T_h$.

Every point on the sphere has $h\le r$, $h\equiv r\bmod 2$ and
$$-T_{(r+h)/2}\le z\le T_{(r+h)/2}-T_h.$$
Both extrema are attained for either possible sign by a path ascending to $(r+h)/2$ and descending to $h$, selecting the appropriate maximal or minimal changes at each step. No shorter path can reach them since lengths have fixed parity and a smaller peak gives strictly tighter bounds.

Take both extrema at height $\epsilon$. Every chord has even length, and a chord of length $2j$ connecting these extrema needs $T_{j+\epsilon}\ge2T_m$. If $\epsilon=1$ and equality holds, all its heights are positive and equality forces the sign relation between the endpoints (one reversal per ascent). The endpoints can instead be chosen with the other sign relation. This proves the claimed lower bound, including the strict odd case.

## A sufficient interval test

For an ordered pair of sphere points at heights $h,l$ choose the order so the desired increase in $z$ is nonnegative. It is at most
$$M=T_{(r+h)/2}+T_{(r+l)/2}-T_l.$$
Consider only paths ascending to $H=k+(h+l)/2$ then descending. Set $a=H-h$, $b=H-l$. Take exactly $u$ translations among the $a$ up steps and $d$ among the $b$ down steps. The sums of $d$ distinct integers from $l,\ldots,H-1$ fill the integer interval between their extreme sums (increment a movable entry one at a time). The independent extra choices of $0$ or $1$ add every integer from 0 to $d$. Subtracting the analogous ascent losses gives the entire integer interval
$$I_{d,u}=[dl+T_{d-1}-uH+T_{u-1},\ dH-T_{d-1}-uh-T_{u-1}],$$
where $T_{-1}=0$. The sign relation is determined by $d+u$ modulo 2 since $2k$ is even. When either endpoint has height zero the parity constraint disappears. It suffices to cover $[0,M]$ in each required parity.

## Uniform coverage for $r\ge400$

Here $k\ge 7r/10$ by the defining triangular inequality (substituting $7r/10+\epsilon$ gives less than $2T_m$). Thus $a,b\ge r/5$ and $H=b+l\le b+r$.

Fix a parity and choose $d_0=20$ or 21 of that parity. Use $d=d_0$ and $u=0,2,\ldots,20$. The width of $I_{d,0}$ is $d(b-d+1)\ge20(b-20)\ge2H$. Successive lower endpoints decrease by at most $2H$ and widths only increase from the initial width, by $u(a-u+1)$. The last lower endpoint is at most $21l+210-20H+190\le r+400-20b<0$. These intervals cover from 0 through the top of $I_{d_0,0}$.

Now increase $d$ by twos with $u=0$. Consecutive integer intervals meet or are adjacent precisely when
$$d(b-d-1)\ge2l.$$
For $d_0\le d\le b-14$ this holds since the concave left side has minimum at an endpoint, bounded below by $\min(20(b-22),13(b-14))\ge2r$. Hence coverage reaches at least $d=b-13$ or $b-12$ of the given parity. The deficit of the upper endpoint at $d=b-j$ from $T_H-T_l$ is $jl+T_j$.

Write $S=T_H-T_{(r+h)/2}-T_{(r+l)/2}$. At $h=l=\epsilon$ it is at least $\epsilon$. Increasing either height by 2 increases $S$ by at least $k-r/2\ge r/5$. Consequently $S\ge\epsilon+(h+l-2\epsilon)r/10$.

* If $2l\le b-2$, the interval-overlap inequality continues up to $d=b-2$ by concavity. The argument reaches $b$ or $b-1$ and the deficit is at most $l+1\le S$ unless $h=l=\epsilon$. When both heights vanish, use the parity reaching $b$, since the sign is free. When both equal one, $S\ge1$. For the parity ending at $b-1$ also use $I_{b,1}$. Its upper endpoint is $T_H-T_l-1$ and its lower endpoint is $T_H-T_l-b-H$, overlapping the previous coverage through $T_H-T_l-2$.
* Otherwise $l>(b-2)/2\ge r/10-1\ge39$. Already $S\ge(l-1)r/10\ge13l+91$, covering the possible deficit at $b-13$ or $b-12$.

In both cases the argument reaches $M$. This gives the upper bound.

## Finite certificate

For $9\le r<400$, [verify.cpp](verify.cpp) checks the integer interval test for every ordered height pair and sign parity. It tries a subfamily first and expands to all $0\le u\le a$, $0\le d\le b$ if needed. The test only asks that the sorted intervals extend uninterrupted from zero. For $r\le8$ the sufficient interval test can fail, so the certificate uses exact graph search from the origin to radius $r$ and from each sphere point to radius $2r$. The path via the origin guarantees completeness without a coordinate cutoff. See [verify.log](verify.log). Replay in this directory with

```sh
c++ -O3 -std=c++17 verify.cpp -o /tmp/bucharest416 && /tmp/bucharest416
```

The initial height bound alone missed the odd equality case. A useful further check would be a proof of the interval test down to radius 9 without enumeration.

## References and supporting material

Cristian Cobeli, Aaditya Raghavan, Alexandru Zaharescu, *On the central ball in a translation invariant involutive field* (2024), [arXiv:2408.01864](https://arxiv.org/abs/2408.01864).

[Problem statement](../problem.md) · [Earlier material](../paper.pdf)

[verify.cpp](verify.cpp) · [verify.log](verify.log)
