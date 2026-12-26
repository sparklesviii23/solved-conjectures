# Coherence of opposite intervals in the $\alpha_i$ hyperbolicity problem

**Pomirleanu Vlad-Andrei**

[Research files](https://github.com/sparklesviii23/solved-conjectures/tree/main/results/number-theory/bucharest-wave2-imar-10-dragan-2024/report) · Partial result

## Abstract

A connected $\alpha_i$-metric graph is conjectured to satisfy the four-point bound $\delta\leq(i+1)/2$. For bipartite graphs the argument gives $2\delta\leq2\lfloor i/2\rfloor$. In the general case every violating quadrilateral must have a flat edge on each side. The compatibility of opposite intervals reduces the remaining question to a balanced configuration.

## Introduction

### The problem

A local constraint on shortest paths is conjectured to control how far the whole graph is from a tree in the four-point sense. The proposed bound holds in a stronger form for bipartite graphs. Any counterexample in the general case must satisfy a specific pattern on all four sides.

### Method

An extremal quadrilateral tests the four-point inequality using only its corners. The interval argument adds information from vertices on the sides. In the bipartite case adjacent vertices cannot be equally distant from a fixed corner, which removes the flat-edge configuration.

## Scope and progress

[Dragan and Ducoffe, introduction, p. 3](https://arxiv.org/pdf/2404.14792) conjecture that every connected unweighted \(\alpha_i\)-metric graph has four-point hyperbolicity \(\delta\le(i+1)/2\). Write \(ab=d(a,b)\) and \(I(a,b)=\{x:ax+xb=ab\}\). The hypothesis says that for adjacent \(v,w\), if \(uv+1=uw\) and \(xw+1=xv\), then \(uv+1+wx-ux\le i\). The hyperbolicity convention is that \(2\delta\) is the maximum of the largest minus second-largest of the three matching sums.

The result below proves the conjecture with the stronger bound \(2\delta\le 2\lfloor i/2\rfloor\) on all bipartite graphs. It gives a necessary flat-edge condition on every side of any violating quadrilateral, valid for arbitrary graphs, and reduces the general problem to a specific balanced configuration. It does not yet exclude that configuration.

## Opposite intervals

Write
\[
 D=ac+bd,\quad P=ab+cd,\quad Q=ad+bc,\qquad
                   E=D-\max(P,Q).
\]
Suppose \(E>i\). For any \(x\in I(a,b)\), \(y,y'\in I(c,d)\) one has
\[
                         xy+xy'-yy'\ge D-P                       \tag{1a}
\]
provided \(y,y'\) occur in this order on one geodesic from \(c\) to \(d\). Indeed \(xy\ge ac-ax-cy,\ xy'\ge bd-bx-dy'\), and \(cy+yy'+y'd=cd\). Thus along any fixed \(c,d\) geodesic the profile of distances from two adjacent vertices of \(I(a,b)\) changes everywhere with one weak sign. Otherwise the two vertices \(y,y'\) with changes of opposite signs would give an \(\alpha_i\) violation, since the overlapping-edge defect equals the sum in (1a). The order along the geodesic is immaterial by symmetry. In particular for the pair \(c,d\), along any geodesic \(a=x_0,\dots,x_s=b\) the function
\[
                           x_j c-x_j d
\]
changes by at most one per step. A nonzero change requires **exactly one** of the two distances to remain constant. Its net decrease over the path is \(D-Q\). Consequently every such path has at least \(D-Q\) distinct edges flat with respect to one of \(c,d\). In fact this conclusion only needed \(D-P>i\) for the sign condition. The corresponding statements for the other three sides follow by symmetry.

A useful quantitative test follows. For an ordered side \(ab\) and opposing pair \(c,d\), let \(t(ab;c,d)\) be the minimum over geodesics from \(a\) to \(b\) of the number of edges on which exactly one of the distances to \(c,d\) remains constant. For every quadruple
\[
 E\le \max\{i,\min(t(ab;c,d),t(cd;a,b),t(ad;b,c),t(bc;a,d))\}.
\]
In particular a counterexample needs all four side lengths at least \(i+2\), and every side geodesic must have at least \(i+2\) of these flat edges. This gives \(2\delta\le i\) on bipartite graphs because distance parity changes along every edge. The matching sums have common parity there, so \(2\delta\le2\lfloor i/2\rfloor\). For general graphs the same reasoning proves the conjecture whenever each quadruple with \(E>i\) admits one side geodesic with at most \(i+1\) such flat edges.

The restriction to one common opposite geodesic in (1a) is important. Its proof does not order two vertices lying on unrelated branches of an interval.

## Minimal counterexamples

Assume a quadruple with \(E\ge i+2\) exists and minimize \(D\) among such quadruples. Write \(K=D-i-2\). The argument proves that \(P=Q=K\). The argument also describes the allowable first steps in every side geodesic.

For any neighbor \(a'\) of \(a\) toward \(c\), distances to \(b,d\) do not increase. For example an increase toward \(b\) would give the overlapping-edge defect \(ac+ab-bc\ge D-Q>i\), using \(bd\le ab+ad\). Likewise for any step toward \(b\) the distance to \(c\) cannot increase, by the same defect. These observations apply at every corner. If \(P,Q<K\) then moving \(a\) toward \(c\) reduces \(D\) by one without increasing \(P,Q\), contradicting minimality. Thus \(\max(P,Q)=K\).

Suppose \(P=K>Q\). Every step \(a\to a'\) toward \(b\) must preserve \(ac\). If it decreased that distance, it would also be a diagonal step, so \(ad\) would not increase and both matching sums would be at most \(K-1\) at smaller \(D\). With \(ac\) preserved, the new sums are \(P'=K-1,\ Q'\le K\). The argument stills have a counterexample with minimal \(D\), so the last paragraph forces \(Q'=K\). Hence \(Q=K-1\) and \(a'd=ad+1\). In the new quadruple the larger matching uses \(bc\), so exactly the same argument applied at \(c\) toward \(b\) restores \(P''=K,\ Q''=K-1\), keeping both diagonals unchanged. Repeating moves \(a,c\) successively toward \(b\) indefinitely, contradicting nonnegative distances. Thus no unbalanced counterexample at minimal \(D\) is possible.

For \(P=Q=K\) every first step \(a\to a'\) toward \(b\) has exactly one of two types:
\[
  \begin{array}{c|cc}
     &a'c-ac&a'd-ad\\\hline
      1&0&+1\\
      2&-1&0
   \end{array}                                                     \tag{2}
\]
Indeed if \(ac\) is preserved and \(ad\) does not increase, this would be a minimal counterexample with unequal sums or both below \(K\). If \(ac\) decreases, \(ad\) cannot increase by the diagonal observation, and a decrease would give a smaller \(D\).

Choose, in addition, a minimum of \(ab+cb\) with the role of \(b\) fixed among the minimal-\(D\) configurations. Then at least one of the two incoming sides \(a\to b\) or \(c\to b\) has **only** steps of type 2 at its first end. Suppose both admit type 1, with choices \(a',c'\). At \((a',b,c,d)\) the excess is \(i+1\), so the same overlapping-edge observation still applies. If \(cc'\) were now a diagonal step toward \(a'\), the distance to \(d\) could not increase, contrary to its prescribed type 1. Nor can it increase the distance to \(a'\), being a step toward \(b\). Thus \(a'c'=ac\). Replacing both ends now gives \(P''=Q''=K\), \(D''=D\), but \(a'b+c'b=ab+cb-2\), a contradiction.

## Remaining obstruction and verification

A step of type 2 along one of the sides replaces the two matched sums by \(K-1,K\) and the larger diagonal sum by \(D-1\). The excess is exactly \(i+1\), so minimality of a counterexample with excess at least \(i+2\) no longer applies. This is the precise point at which the two-step motion argument fails. A further problem is to rule out unbalanced configurations of excess \(i+1\) and matching-sum difference one. The bipartite result already rules these out. The earlier attempts at one-sided slices do not handle all such configurations.

A diagnostic finite computation is available in profiles.py. Run "python3 -B profiles.py" in this directory. It enforces necessary terminal distances and first steps toward each terminal only, discarding impossible profiles in a finite search box. Surviving profiles are not graphs. For example the four equal sides 4 and diagonals 6,6 with \(i=2\) survive this local relaxation, illustrating why tests with only the four terminals are insufficient. No computational assumption enters the proof. The proposed sharpness examples are the triangular grids in the source, Fig. 1. This note does not prove the conjecture for all graphs.

## References and supporting material

Feodor F. Dragan, Guillaume Ducoffe, *alpha_i-Metric Graphs: Hyperbolicity* (2024), [arXiv:2404.14792](https://arxiv.org/abs/2404.14792).

[Problem statement](../problem.md) · [Earlier material](../proof.md)

[profiles.py](profiles.py)
