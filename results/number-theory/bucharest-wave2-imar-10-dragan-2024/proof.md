# IMAR-10: hyperbolicity of α_i-metric graphs, conjectured bound δ ≤ (i+1)/2

Status: **OPEN**. No proof and no counterexample. This note gives a reduction, three
proved lemmas, a small proved improvement of the source's general bound for even i,
and a computer search. Not peer reviewed.

Source: F. F. Dragan, G. Ducoffe, *α_i-Metric Graphs: Hyperbolicity*, arXiv:2404.14792v2
(local text `source paper 2404.14792.txt`). Lemma and theorem numbers "S-n" refer to that text.

## 1. Definitions (copied from the source, Section 1)

Graphs are finite, undirected, unweighted, simple and connected; d(u,v) is the
shortest-path distance and I(u,v) = {w : d(u,v) = d(u,w) + d(w,v)}.

> αi-metric property: if v ∈ IG(u, w) and w ∈ IG(v, x) are adjacent, then
> dG(u, x) ≥ dG(u, v) + dG(v, x) − i = dG(u, v) + 1 + dG(w, x) − i;
>
> βi-metric property: if dG(u, v) + dG(w, x) ≤ dG(u, w) + dG(v, x) ≤ dG(u, x) + dG(v, w), then
> dG(u, x) + dG(v, w) − dG(u, w) − dG(v, x) ≤ i.
>
> A graph is called αi-metric if it satisfies the αi-metric property for every four vertices u, v, w, x.
> It is called δ-hyperbolic if it satisfies the β2δ-metric property for every four vertices u, v, w, x. The
> hyperbolicity of G is the smallest half-integer δ such that it is δ-hyperbolic.

So δ is the four-point constant with the "half the difference" normalisation: for a quadruple
with distance sums S1 ≥ S2 ≥ S3 (the three ways of pairing four points), 2δ(G) = max (S1 − S2).
Write α(G) for the least i such that G is α_i-metric. The checkers compute exactly
`alpha` = α(G) and `2delta` = 2δ(G) (both integers).

Slices: S_k(u,v) = {x ∈ I(u,v) : d(u,x) = k}; interval thinness κ(G) = max diameter of a slice.

## 2. Statement

Source, Introduction: "We conjecture the right upper bound to be f(i) = (i+1)/2, that would be
sharp. In Section 4, we prove this conjecture if i ≤ 1."

**Conjecture.** For every i ≥ 0 and every α_i-metric graph G, δ(G) ≤ (i+1)/2, i.e.
for all vertices a, b, u, v:

  d(a,b) + d(u,v) ≤ max{ d(a,u) + d(b,v), d(a,v) + d(b,u) } + i + 1.          (C_i)

Known (source): i = 0 (δ ≤ 1/2, cited there as [47, Cor. 30]); i = 1 (S-Theorem 6);
general bound S-Theorem 2: δ ≤ i + ⌈(i+1)/2⌉ (the text layer drops the brackets; the proof uses
integer disk radius ⌈(i+1)/2⌉ in a Helly graph).

## 3. Sharpness (proved, given the source's Fig. 1 claim)

Let T_k be the triangular (k,k)-grid: vertices (r,c), 0 ≤ r,c ≤ k−1, edges along
(1,0), (0,1), (1,1). Its distance is d = max(|Δr|,|Δc|) if Δr·Δc ≥ 0 and |Δr| + |Δc|
otherwise (paths can be taken monotone inside the box).
For the corners A = (0,0), B = (k−1,k−1), C = (0,k−1), D = (k−1,0):
d(A,B) = k−1, d(C,D) = 2(k−1), and the four other distances are k−1. So
S1 = 3(k−1), S2 = S3 = 2(k−1), and 2δ(T_k) ≥ k−1. The source (Fig. 1) states T_{i+2} is
α_i-metric, so with i = k−2 the value (i+1)/2 is attained if (C_i) holds.
Computed exactly (`search/ad`): α(T_k) = k−2 and 2δ(T_k) = k−1 for k = 3, …, 8.

## 4. Reduction to a slice lemma

Fix u, v with D = d(u,v), integers ru, rv ≥ 0 with ru + rv = D, and put
S = S_{ru}(u,v) = D(u,ru) ∩ D(v,rv). For a vertex p let

  g(p) = max{ d(u,p) − ru , d(v,p) − rv }  (≥ 0, 1-Lipschitz, g = 0 exactly on S).

**Statement L_i.** For all u, v, ru, rv as above and all vertices a, b:
d(a,b) ≤ g(a) + g(b) + i + 1.

**Lemma 1 (L_i ⇐ C_i).** If G satisfies (C_i) then L_i holds.
*Proof.* Put ra = g(a), rb = g(b). Then d(a,u) + d(b,v) ≤ D + ra + rb and
d(a,v) + d(b,u) ≤ D + ra + rb. By (C_i), d(a,b) + D ≤ D + ra + rb + i + 1. ∎

**Lemma 2 (C_i ⇐ L_i).** If L_i holds in G then δ(G) ≤ (i+1)/2.
*Proof.* This is the proof of S-Theorem 6 with "2" replaced by "i+1". By S-Lemma 8 and
S-Lemma 9 it suffices that the interval thinness of the injective hull H = H(G) is ≤ i+1, and by
S-Lemma 10 only slices S_k(u,v,H) with u, v ∈ V matter. Let x, y be in such a slice,
ru = k, rv = D − k.
(a) x, y ∈ V: L_i with g(x) = g(y) = 0.
(b) x ∈ V, y ∉ V: for w ∈ V, d(u,w) ≤ ru + d_H(y,w) and d(v,w) ≤ rv + d_H(y,w), so
g(w) ≤ d_H(y,w); L_i gives d(x,w) ≤ d_H(y,w) + i + 1; S-Lemma 11 gives d_H(x,y) ≤ i+1.
(c) x, y ∉ V: S-Lemma 10 gives x', y' ∈ V with d(x',y') = d(x',x) + d_H(x,y) + d(y,y');
g(x') ≤ d(x',x), g(y') ≤ d(y',y); L_i gives d_H(x,y) ≤ i+1. ∎

So the conjecture is equivalent to L_i. For a, b ∈ S (g = 0) L_i is S-Lemma 3
(thinness ≤ i+1). Consequence:

**Corollary 3 (Helly case).** If G is Helly and α_i-metric then δ(G) ≤ (i+1)/2.
*Proof.* H(G) = G, κ(G) ≤ i+1 by S-Lemma 3, and S-Lemma 9. ∎

## 5. Proved lemmas toward L_i

**Lemma 4 (first step).** Let G be α_i-metric and a, b, u, v vertices with
E := d(a,b) + d(u,v) − max{d(a,u) + d(b,v), d(a,v) + d(b,u)} ≥ i + 1.
Then every neighbour a' of a with d(a',b) = d(a,b) − 1 satisfies d(u,a') ≤ d(u,a) and
d(v,a') ≤ d(v,a).
*Proof.* If d(u,a') = d(u,a) + 1 then a ∈ I(u,a') and a' ∈ I(a,b), so by α_i,
d(u,b) ≥ d(u,a) + d(a,b) − i. Hence d(a,v) + d(b,u) ≥ d(a,v) + d(a,u) + d(a,b) − i
≥ d(u,v) + d(a,b) − i, so E ≤ i. The case of v is symmetric. ∎

The same argument shows: a step from a towards u (or v) never moves away from b.

**Lemma 5 (walk stays in the slice).** With S, g as in §4: if x ∈ S, q is a vertex and
d(x,q) ≥ g(q) + i + 1, then every neighbour x' of x with d(x',q) = d(x,q) − 1 lies in S.
*Proof.* If d(u,x') = ru + 1, α_i on u, x, x', q gives d(u,q) ≥ ru + d(x,q) − i, so
d(x,q) ≤ g(q) + i. Same for v. Since d(u,x') + d(v,x') ≥ D, x' ∈ S. ∎

**Lemma 6 (descent of g).** Let G be α_i-metric and g(q) = r with 2r ≥ i + 2. Then some q*
with g(q*) = r − 1 has d(q,q*) ≤ 2, and d(q,q*) = 1 unless d(u,q) − ru = d(v,q) − rv = r.
*Proof.* One-sided case, say d(u,q) = ru + r and d(v,q) ≤ rv + r − 1. Take q' adjacent to q
with d(u,q') = d(u,q) − 1. If d(v,q') ≤ rv + r − 1 then g(q') = r − 1. Otherwise
d(v,q') = rv + r = d(v,q) + 1, so q ∈ I(v,q') and q' ∈ I(q,u); α_i gives
D ≥ d(v,q) + d(q,u) − i = D + 2r − 1 − i, i.e. 2r ≤ i + 1, a contradiction.
Two-sided case, d(u,q) = ru + r and d(v,q) = rv + r. Take q' as before. If d(v,q') = d(v,q) + 1,
α_i gives D ≥ D + 2r − i, a contradiction. If d(v,q') = d(v,q) − 1 then g(q') = r − 1.
If d(v,q') = d(v,q), then g(q') = r and q' is in the one-sided case (v tight, u slack 1),
which gives q* adjacent to q'. ∎

The two-step descent loses 1 against the target L_i. This is where an induction on g(q) for (R_i)
below breaks down.

## 6. A proved general bound: δ ≤ (3i+1)/2

**Lemma 7.** In an α_i-metric graph, with the notation of §4, for all vertices a, b:
d(a,b) ≤ g(a) + g(b) + ε(a) + ε(b) + i + 1, where ε(p) = 0 if g(p) = 0 and ε(p) = i otherwise.
*Proof.* If g(a) = 0 put x_a = a ∈ S. Otherwise the disks D(u,ru), D(v,rv), D(a,g(a)) pairwise
intersect, and S-Lemma 1 gives x_a with d(u,x_a) ≤ ru, d(v,x_a) ≤ rv (so x_a ∈ S) and
d(a,x_a) ≤ g(a) + i. Same for b. By S-Lemma 3, d(x_a,x_b) ≤ i + 1. ∎

**Theorem 8.** Every α_i-metric graph is (3i+1)/2-hyperbolic.
*Proof.* Follow the proof of Lemma 2 with Lemma 7 in place of L_i. Case (a): d ≤ i+1.
Case (b): g(w) ≤ d_H(y,w) and g(x) = 0 give d(x,w) ≤ d_H(y,w) + 2i + 1, so d_H(x,y) ≤ 2i+1.
Case (c): d(x',y') ≤ d(x',x) + d(y',y) + 3i + 1, so d_H(x,y) ≤ 3i+1. Hence κ(H(G)) ≤ 3i+1, and
δ(G) = δ(H(G)) ≤ (3i+1)/2 by S-Lemmas 8 and 9. ∎

For odd i this equals the source's bound i + ⌈(i+1)/2⌉. For even i it is smaller by 1/2. At i = 0 it
gives δ ≤ 1/2, the known value. It is still about 3 times the conjectured (i+1)/2.

## 7. The gap

**GAP.** L_i for i ≥ 2, i.e. d(a,b) ≤ g(a) + g(b) + i + 1. Lemma 7 loses i at each of a and b
(S-Lemma 1) and the proof of S-Theorem 6 recovers this for i = 1 only through the forbidden
W6++ characterisation (S-Theorem 5), which has no known analogue for i ≥ 2.
Intermediate steps, each implied by the conjecture and each still open for i ≥ 2:

- (R_i) for x ∈ S and any q: d(x,q) ≤ g(q) + i + 1. With S-Lemma 1 this would give
  δ ≤ i + 1/2. Lemma 5 gives only d(x,q) ≤ g(q) + 2i + 1.
- A sharper projection bound d(q,S) ≤ g(q) + c with c < i. This fails for c = ⌈i/2⌉:
  random α_2-metric graphs with d(q,S) − g(q) = 2 were found (`search/lam`, `rnd.py` seed 1).

## 8. Computer search (no counterexample)

All counts are exact computations of α(G) and 2δ(G).

| search | graphs | result |
|---|---|---|
| earlier `ah.c` | all connected labelled graphs n ≤ 7, cycles, grids, ~170k random | 2δ ≤ α+1 |
| triangular grids T_k, triangles, hexagons, (r,c)-grids (`gen.py tri`) | 90 | 2δ ≤ α+1; equality on T_k and some (r,r) grids |
| Z² with all steps of length² ≤ 1, 2, 5, 10 (`lat.py`), L ≤ 14 | 24 | 2δ ≤ α+1 |
| 3D and 4D Kuhn grids, Cartesian products of triangular grids (`fam3.py`; its FCC boxes are disconnected and skipped) | 28 | 2δ ≤ α+1 |
| annealing on 2δ − α − 1, n = 12, 18, 24 (`hc`) | 18 runs × 10⁵ moves | best 2δ − α − 1 = 0 |
| constrained walk α ≤ I, maximise 2δ, n ≤ 40 (`hc2`, `hc3`) | I=1: 3 runs, I=2: 5 runs (two from the source's G_8), I=3: 2, I=4: 1; 10⁵–7·10⁵ moves each | best 2δ = I+1 for each I; never above |
| exhaustive, all connected graphs n = 8 and n = 9 (`ex9`; degree-sorted labellings; coverage argument at the top of ex9.c) | 5.8·10⁵ and 4.4·10⁷ labelled graphs | 0 counterexamples; every graph with 2δ = 4 has α ≥ 3 |
| the source's α_2 graphs G_p, p ≤ 30 (`gp.py`) | 30 | α = 2, 2δ = 2 |
| random graphs n = 8..22 (`rnd.py`, `lam`) | 3000 | max_{x∈S} d(x,q) − g(q) ≤ α + 1 |

Note on the continuum heuristic: a polygonal norm with many sides has small α-defect at large
scale, which would suggest counterexamples. On lattice graphs this fails: rounding of integer
distances lets a geodesic turn at a vertex direction for free (e.g. Z² with steps of length² ≤ 5:
witness u = (4,9), v = (0,1), w = (2,0), x = (6,8), defect 8 for L = 10). α then grows like the
side length, as fast as 2δ.
