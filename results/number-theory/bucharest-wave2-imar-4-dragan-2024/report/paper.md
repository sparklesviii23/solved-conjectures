# A quantitative bow-to-hyperbolicity bound for graphs

**Pomirleanu Vlad-Andrei**

[Research files](https://github.com/sparklesviii23/solved-conjectures/tree/main/results/number-theory/bucharest-wave2-imar-4-dragan-2024/report) · Proposed proof

## Abstract

Let $m=\lfloor\lambda\rfloor+1/2$. For a finite connected unweighted graph satisfying the $(\lambda,\mu)$-bow property, the proposed argument gives $\delta<4096m(m\mu+1)+1/2$ for the four-point hyperbolicity constant. The proof propagates approximate membership in a geodesic along short segments. The resulting estimate depends only on the two bow parameters.

## Introduction

### The problem

The bow condition limits the detour made by joining overlapping shortest paths. The proposed proof converts that local restriction into an explicit bound on four-point hyperbolicity. The bound depends only on the two bow parameters and is independent of the size of the graph.

### Method

The bow hypothesis bounds the loss incurred when two shortest paths overlap. Applying it over a long path in one step would lose control of the constants. The argument works on short segments and propagates the estimate before comparing the four distances.

## Statement of the bound

The conjecture in [Dragan et al., pp. 2 and 17–18](https://arxiv.org/pdf/2411.16548) holds. Use the paper's §2 hypotheses of a finite connected simple undirected unweighted graph, and its vertex metric. For any \(\lambda,\mu\ge0\), put \(m=\lfloor\lambda\rfloor+1\). If the graph satisfies the \((\lambda,\mu)\)-bow property, then its four-point hyperbolicity satisfies
\[
                        \boxed{\delta<4096 m(m\mu+1)+1/2 .}
\]
The constant is deliberately generous. In particular there is no restriction on bipartiteness, lengths of metric triangles, or cardinalities of separators.

Write \(uv=d(u,v)\). The bow property means that if some shortest \(u,w\) path and some shortest \(v,x\) path overlap in the same direction along a shortest \(v,w\) path of at least \(m\) edges, then
\(ux\ge uv+vw+wx-\mu\).

## 1. Propagating approximate membership in a geodesic

Fix vertices \(b,v\) and define
\[
                  E(x)=bv+vx-bx\ge0 .
\]
For any vertices \(x,y\), the claim is
\[
       vx\ \ge\ m\big(E(x)+2xy+1\big)
           \quad\Longrightarrow\quad E(y)\le E(x)+\mu .           \tag{1}
\]
Follow a shortest path from \(v\) to \(x\). All but at most \(E(x)\) edges increase the distance to \(b\) by one. Indeed the sum of the deficits from a unit increase telescopes to \(vx-(bx-bv)=E(x)\). All deficits are nonnegative **integers**. In the same way, at most
\(vx+xy-vy\le 2xy\) edges fail to decrease the distance to \(y\) by one. Thus at most \(B=E(x)+2xy\) edges fail one or both tests. If the remaining edges contain no run of \(m\) consecutive edges, the length is at most \(B+(B+1)(m-1)=m(B+1)-1\), contradicting the hypothesis.

Let \(p,q\) be the ends in path order of a good run of length \(m\). Then \(bq=bp+pq\), \(py=pq+qy\), so bow gives
\[
                       by\ge bp+py-\mu.
\]
Also \(bp\ge bx-px=bv+vp-E(x)\). Using \(vp+py\ge vy\) proves (1). The integer step argument is the precise point which does not hold for arbitrary geodesic spaces.

## 2. A short connecting walk outside a ball

Write \((a|c)_b=(ba+bc-ac)/2\). Define the integer \(L\) to be the maximum of \(pq\) over all triples \(a,b,c\), all integer radii \(0\le r\le (a|c)_b\), and all choices of points \(p,q\) respectively on shortest paths from \(b\) to \(a,c\) with \(bp=bq=r\). Allow coincident vertices and arbitrary choices of shortest paths. The maximum exists by finiteness. Assume \(L>0\) and fix a maximizing configuration, put \(R=(a|c)_b\), and retain the two chosen paths. In particular \(r\ge L/2\).

There is a walk from \(p\) to \(q\) of length at most \(12L\), every vertex \(x\) of which satisfies \(bx\ge r\). This uses only the definition of the maximum.

* If \(R\ge r+L\), move outward along both chosen paths to radius \(r+L\). The two new points have distance at most \(L\) by its definition. A shortest connector therefore never enters \(bx<r\). The two outward portions and the connector give length at most \(3L\).
* If \(R<r+L\), fix a shortest path from \(a\) to \(c\). On the first path move outward from \(p\) by \(2L\) or until reaching \(a\), whichever happens first. Call the new point \(p'\) and \(r_a=bp'\). If it is \(a\), put \(u=a\). Otherwise \(r_a=r+2L>R\) and the distance \(ap'=ba-r_a\) is at most \((b|c)_a=ba-R\). Hence on the \(a,c\) path there is \(u\) at that same distance from \(a\), and \(p'u\le L\) by definition of \(L\) based at \(a\). This applies also to the trivial connector at \(a\). Every nontrivial connector starts at radius \(r+2L\), so remains outside \(bx<r\). Perform the identical construction from \(q\) toward \(c\), giving \(q'\), \(r_c=bq'\), and \(w\) on the \(a,c\) path with \(cw=bc-r_c\). Both \(r_a,r_c\) are at least \(R\), since even when an endpoint is reached its distance to \(b\) is at least \(R\). Thus \(u,w\) occur in this order on the \(a,c\) path, and the intervening length is
  \[
               ac-(ba-r_a)-(bc-r_c)=r_a+r_c-2R\le4L.
  \]
  Every point \(x\) on the \(a,c\) path has \(bx\ge R\), by adding \(ba\le bx+xa\) and \(bc\le bx+xc\). The assembled walk in fact has length
  \[
         (r_a-r)+(r_c-r)+p'u+q'w+(r_a+r_c-2R)
                           \le 10L .                              \tag{2}
  \]

## 3. The bound

Suppose \(L\ge4096m(m\mu+1)\). Put
\[
           T=\lfloor L/4\rfloor,\qquad h=\lfloor L/(32m)\rfloor .
\]
Choose \(v\) at radius \(r-T\) on the segment from \(b\) to \(p\). Then \(E(p)=0\), and for all points on the walk in §2,
\[
                           vx\ge bx-bv\ge T .
\]
Partition that walk into consecutive pieces of length at most \(h\) by taking full pieces first. There are at most \(768m\) pieces since \(h\ge L/(64m)\) and the walk has length at most \(12L\). For any successive piece endpoints \(x,y\), whenever \(E(x)\le768m\mu\) one has
\[
 \begin{aligned}
           m(E(x)+2xy+1)
             &\le 768m^2\mu+L/16+m\\
             &\le L/4-1\le T\le vx .
 \end{aligned}
\]
The second inequality follows from \(3L/16\ge768m^2\mu+768m\). Thus (1) applies at every hop, by induction, and gives \(E(q)\le768m\mu\). But \(vq\ge pq-pv=L-T\), so
\[
                   E(q)=vq-T\ge L-2T\ge L/2>768m\mu .
\]
This contradiction proves \(L<4096m(m\mu+1)\).

Finally for arbitrary \(a,b,c,d\) take the three points at radius
\(k=\lfloor\min\{(a|d)_b,(d|c)_b\}\rfloor\) on shortest paths from \(b\) to \(a,d,c\). Each of the two consecutive distances is at most \(L\), so
\(ac\le ba+bc-2k+2L\). Thus
\[
             (a|c)_b\ge\min\{(a|d)_b,(d|c)_b\}-L-\tfrac12
\]
since the products are half-integers. Expanding this inequality is precisely the four-point bound \(\delta\le L+1/2\), as claimed.

## Verification and limitations

The proof can be replayed by checking the two telescoping counts in (1), the three applications of the definition of \(L\) in the two walk cases, and the hop count. The slack in (1) is additive, not a factor multiplying the preceding slack. Requiring simultaneous progress along an entire long segment would fail; the run of \(m\) good edges is sufficient. The proof gives a function of the two parameters, which is the main conjecture. It does not assert an optimal dependence on \(\lambda\). The source's finite-graph assumption is used to choose a maximum \(L\). The same proof applies to a possibly infinite graph when this supremum is finite, but no such assumption is needed for the graphs of the question.

## References and supporting material

Feodor F. Dragan, Guillaume Ducoffe, Michel Habib, Laurent Viennot, *Bow Metrics and Hyperbolicity* (2024), [arXiv:2411.16548](https://arxiv.org/abs/2411.16548).

[Problem statement](../problem.md) · [Earlier material](../answer.md)
