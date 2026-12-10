# Disproof of the fixed-size common-neighbor claim

Write `α(F)` for the independence number of a graph `F` and `Δ(G)` for maximum degree. All graphs below are finite and simple.

**Theorem.** For every fixed positive integer `r` and every real `ε>0`, there is an `n_0` such that, for every integer `n ≥ n_0`, a triangle-free graph `G_n` on `n` vertices satisfies:

1. Every independent set of at most `r` vertices in `G_n` has a common neighbor.
2. `Δ(G_n)<ε n`.

Consequently, no absolute `c>0` forces `Δ(G) ≥ cn` from the four-vertex property in the Erdős–Fajtlowicz question. In the 1985 notation, `f_{I_r}(3,n)=o(n)` for each fixed `r`. No uniform assertion for `r` growing with `n` is intended.

## 1. Choose a triangle-free seed of small independence ratio

In the random graph on `u` vertices with edge probability `p=u^{-3/4}`, the expected number of triangles is `O(u^{3/4})`. By Markov's inequality the triangle count is at most `u/2` with probability tending to one. With `s=⌈ u^{7/8}⌉`, the probability of an independent `s`-set is at most
$$
\binom{u}{s}(1-p)^{\binom{s}{2}}
\le \exp\bigl(s\log u - p s(s-1)/2\bigr)=o(1).
$$
Choose a realization with both properties. Delete one vertex of each remaining triangle until there are none. At most `u/2` vertices are deleted and no new independent sets are created in the induced subgraph. The resulting graph `F` has `m=|V(F)| ≥ u/2` and `α(F)<s`. Thus we can choose `F` with `α(F)/m<ε/2`.

## 2. Embed the seed in a finite extension host

Take `j=max(r,m)` and apply [Carter's Theorem 1.1](https://arxiv.org/html/2611.38718v2#S1) to obtain a finite `j`-existentially complete triangle-free graph `H`. Its extension property says that for disjoint sets `A,B` with `A` independent and `|A|+|B| ≤ j`, there is a vertex outside `A ∪ B` adjacent to every vertex of `A` and none of `B`.

To embed `F` as an induced subgraph, insert its vertices one at a time. For a new vertex, let `A` be the images of its neighbors among the earlier vertices and `B` the images of the other earlier vertices. By triangle-freeness of `F` and the induced-embedding invariant, `A` is independent. The extension property provides the next vertex with exactly the desired adjacencies to the earlier images. Identify `F` with its image and put `h=|V(H) minus V(F)|`.

## 3. Balance the fibers and bound the degree

For `n ≥ h+m`, replace each seed vertex by a nonempty independent fiber, distributing `n-h` vertices across the `m` fibers as evenly as possible. Leave each vertex outside the seed as a singleton. For every edge of `H` join the two corresponding fibers by all possible edges, and add no other edges. This defines `G_n`.

A triangle in `G_n` would project to a triangle in `H`. An independent set of at most `r` vertices projects to an independent subset of `H` of size at most `r`; repeated projections only decrease its size. Apply the extension property with `B=∅`. A common neighbor in `H` lies outside the projected set, and any copy of it in `G_n` is the required common neighbor. This argument does not assert that `G_n` still has the full extension property: twins cannot be separated by mixed adjacency queries.

For any vertex of `H`, its neighbors in `F` form an independent set in `F`. A vertex of `G_n` therefore has at most `α(F)` neighboring seed fibers and at most `h` outside neighbors. Thus
$$
\Delta(G_n)\le \alpha(F)\left\lceil\frac{n-h}{m}\right\rceil+h,\qquad
\frac{\Delta(G_n)}n\le\frac{\alpha(F)}m+\frac{\alpha(F)+h}{n}.
$$
The right-hand side is less than `ε` for every sufficiently large `n`. Also the seed fibers grow without bound, so independent `r`-sets exist for large `n`. This finishes the proof.

## Lean statement alignment

The Lean file uses lists to represent independent sets; duplicates are allowed and impose no extra condition because the graph is loopless. It represents the upper degree bound by an injection of each neighborhood into a finite type of bounded size. It uses the slightly looser maximum fiber size `⌊(n−h)/m⌋+1`, which is enough. Its conclusion for every integer `q>0` gives a degree bound `b` with `qb<n`; choosing `q` so `1/q ≤ ε` gives the displayed theorem. Sections 1 and 2 justify the two Lean inputs in prose.
