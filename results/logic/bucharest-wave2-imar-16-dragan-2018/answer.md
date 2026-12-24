# WAVE2_IMAR-16: approximate diameter certificates of size n^{1/k}

Status of this note: not peer reviewed. All proofs below are written out in full;
the remaining open parts are marked **GAP**.

Source: F. Dragan, G. Ducoffe, M. Habib, L. Viennot, *Certificates in P and
Subquadratic-Time Computation of Radius, Diameter, and all Eccentricities in Graphs*,
arXiv:1803.04660v6 (local text `source paper 1803.04660.txt`).

## 1. Definitions (restated from the source, in its notation)

* Graphs are connected, unweighted, undirected; n = |V|, m = |E|; d is the shortest-path
  distance; e(x) = max_w d(x,w); D = diam(G) = max_x e(x); B[x,r] = {v : d(x,v) <= r}.
* Upper bound from a set U (Section 3, display after (1)):
  e^U(u) = min_{x in U} ( d(u,x) + e(x) ).
* c-approximate diameter certificate (Section 11, p. 26; also the introduction, p. 8):
  a set X of vertices with e^X(v) <= c * diam(G) for every vertex v. Equivalently: every
  vertex v is at distance at most c*D - e(x) from some x in X. (The text layer prints the
  quantifier as "for all u in V, e^X(v)"; the intended variable is v.)
* Size of a certificate = |X|, the number of vertices (BFS sources). It does not count
  pairs or witnesses.
* A 1-approximate certificate is a diameter certificate; any single vertex is a
  2-approximate certificate. Proposition 7: a c-approximate certificate X yields a
  c-approximation of D in O(m|X|) time.
* Any distance-(c-1)D dominating set is a c-approximate certificate (since e(x) <= D).

Known results in the source:
* Theorem 14: every graph with even diameter has a 3/2-approximate diameter certificate of
  size O(sqrt(n) log n) (hitting set of the sqrt(n)-nearest sets, then a ball argument).
* Theorem 15: every graph has a 3/2-approximate certificate of size O(sqrt(m) log n)
  (degree reduction with weight-0 cycles).
* Remark after Question 1: by a lower bound of their reference [29] (with NSETH),
  certificates of size n^{1/k - eps} cannot exist in general.

The open question appears in two forms (the text layer drops the tilde; "e O(" is the
garbled rendering of Õ):

* **(Q-n)**, introduction p. 8: does every graph whose diameter is divisible by k have a
  (2 - 1/k)-approximate diameter certificate of size Õ(n^{1/k}), for k > 2?
* **(Q-m)**, Question 1, Section 11 p. 28: for integral k > 0, does every graph have a
  (2 - 1/k)-approximate diameter certificate of size Õ(m^{1/k})?

Quantifiers: k is fixed; "Õ" hides factors polylogarithmic in n (or m) and a constant
depending on k; the statement must hold for every graph in the class, for all n.

## 2. Results

Write r = floor(k/3) and s = k - 3r (so s ∈ {0,1,2}).

* **Theorem 1 (Q-n is false for every k >= 3).** For every k >= 3 and every p >= 3 there is a
  graph H_{k,p} with n = p^{k-r} vertices, diameter exactly k, in which every
  (2 - 1/k)-approximate diameter certificate has at least ceil(p/(k-r)) >= n^{1/(k-r)}/(k-r)
  vertices. Since 1/(k-r) > 1/k, this is larger than n^{1/k} times any polylog factor.
  For k = 3: graph G_3(p) with n = p^2, D = 3, minimum certificate >= sqrt(n)/2.
* **Theorem 2 (Q-m is false for every k >= 6).** The same graphs have
  m < (r+s) p^{k-r+1}/2 edges, so every (2 - 1/k)-approximate certificate has at least
  (2m/(r+s))^{1/(k-r+1)}/(k-r) vertices. For k >= 6 we have r >= 2, so the exponent
  1/(k-r+1) exceeds 1/k: no Õ(m^{1/k}) bound holds.
* **Theorem 3 (unconditional tightness of Q-m for k = 3,4,5).** For k ∈ {3,4,5} (r = 1)
  the same graphs need at least (2m/(k-2))^{1/k}/(k-1) vertices. So if Q-m is true for
  these k, the exponent 1/k cannot be lowered, with no complexity assumption.
* **Proposition 4 (upper bound O(sqrt(n) log n) for all k >= 3).** Every graph with
  D >= 3 has a ((D + ceil(D/2))/D)-approximate certificate of size at most
  ceil(sqrt(n)) + ceil(sqrt(n)(1 + ln n)); this ratio is <= 5/3 <= 2 - 1/k for k >= 3.
  With Theorem 1 (k = 3): the worst case of Q-n for k = 3 is Θ̃(sqrt(n)).
* **Proposition 5 (chain lemma, D = k).** If D >= 2, G has a distance-(D-1) dominating set
  (hence a (2 - 1/D)-approximate certificate) of size at most
  2 + (1 + ln n) * n^{1/(floor(log2 D) + 1)}. In particular for D = 4: O(n^{1/3} log n),
  which matches Theorem 1 for k = 4. So among graphs of diameter exactly 4 the worst case
  is Θ̃(n^{1/3}).
* **Proposition 6 (Q-m holds for D = 3 and D = 4).** Graphs with D = 3 have a
  5/3-approximate certificate of size O(m^{1/3} log n); graphs with D = 4 have a
  7/4-approximate certificate of size O(m^{1/4} log n).

**GAP (open).** Q-m for k ∈ {3,4,5} in general: k = 3 with D = 3t, t >= 2; k = 4 with
D = 4t, t >= 2; k = 5 with any D = 5t. The exact exponent of Q-n for k >= 5 (we have
n^{1/(k-r)} below and n^{1/(floor(log2 k)+1)} above for D = k, sqrt(n) above for general
D), and for k = 4 when D >= 8. Whether Q-n holds when D/k → ∞ (all our examples have D = k).

## 3. Proof of Theorems 1-3

### 3.1 The graph G_3(p)

Let p >= 3. Vertices: ordered pairs (i,j) with i,j ∈ [p]; write ℓ_i = (i,i), L = {ℓ_i}.
Edges: (i,j) ~ (i,j') for j ≠ j' (each row {(i,j) : j ∈ [p]} is a clique of size p), and
(i,j) ~ (j,i) for i ≠ j (one edge between rows i and j). So n = p^2 and
m = p*C(p,2) + C(p,2) = (p+1)p(p-1)/2 < p^3/2. Degrees: deg(i,j) = p for i ≠ j and
deg ℓ_i = p - 1.

**Lemma 1.** (a) diam G_3(p) = 3 and every vertex has eccentricity 3.
(b) For x = (i,j), i ≠ j: d(x, ℓ_i) = 1, d(x, ℓ_j) = 2, d(x, ℓ_a) = 3 for a ∉ {i,j}.
For x = ℓ_i: d(x, ℓ_a) = 3 for a ≠ i. Hence C(x) := {a : d(x, ℓ_a) <= 2} has |C(x)| <= 2.

*Proof.* Upper bound: for (i,j) and (a,b) with i ≠ a the walk
(i,j) - (i,a) - (a,i) - (a,b) has length <= 3 (steps may be void); if i = a they are
adjacent or equal. So diam <= 3. The neighbours of a vertex (i,j) are row i and, if
i ≠ j, the vertex (j,i). Take a ∉ {i,j} (or a ≠ i when x = ℓ_i). Row a is N[ℓ_a]. The
vertex x is not in row a, and its only neighbour outside row i lies in row j ≠ a, so x
has no neighbour in row a. Hence d(x, ℓ_a) >= 3, so it equals 3. Since p >= 3 such an a
exists for every x, so every eccentricity is 3. Finally d((i,j), ℓ_i) = 1 (same row) and
(i,j) - (j,i) - ℓ_j has length 2, while (i,j) is not adjacent to ℓ_j (different rows and
ℓ_j has no edge leaving row j). ∎

### 3.2 The product family

Let K_p be the complete graph; there d(z,z') = 0 iff z = z', and every eccentricity is 1.
Let H_{k,p} = G_3(p)^{□r} □ K_p^{□s} (Cartesian product, r = floor(k/3) >= 1, s = k - 3r).
In a Cartesian product, distances add coordinatewise, so eccentricities add too:
every vertex of H has eccentricity 3r + s = k, and diam H = k. Also
n = p^{2r+s} = p^{k-r}, and every degree is at most rp + s(p-1) < (r+s)p, so
m < (r+s) p^{k-r+1}/2.

Target set: L* = L^r × V(K_p)^s, with |L*| = p^{r+s}.

**Lemma 2.** For every vertex x of H, at most (2r+s) p^{r+s-1} targets λ ∈ L* satisfy
d(x, λ) <= k - 1.

*Proof.* d(x,λ) = Σ_c d_c(x_c, λ_c), each term is at most the factor diameter D_c
(3 or 1), and Σ D_c = k. So d(x,λ) <= k-1 iff some coordinate c has
d_c(x_c, λ_c) <= D_c - 1, that is λ_c ∈ C(x_c) (at most 2 choices, Lemma 1) for a G_3
coordinate, or λ_c = x_c (1 choice) for a K_p coordinate. Fix the coordinate c; the other
r+s-1 coordinates of λ are free. Summing over c gives at most (2r + s) p^{r+s-1}. ∎

**Proof of Theorem 1.** In H every eccentricity equals D = k. A set U is a
(2 - 1/k)-approximate certificate iff for each v there is x ∈ U with
d(v,x) <= (2 - 1/k)k - e(x) = k - 1. Applying this to the targets v ∈ L* and Lemma 2:
|U| (2r+s) p^{r+s-1} >= p^{r+s}, so |U| >= p/(2r+s) = p/(k-r), and p = n^{1/(k-r)}.
The diameter k is divisible by k. For fixed k, n^{1/(k-r)} / (n^{1/k} (log n)^C) → ∞ for
every constant C, so no bound Õ(n^{1/k}) holds. ∎

**Proof of Theorems 2 and 3.** From m < (r+s)p^{k-r+1}/2 we get
p > (2m/(r+s))^{1/(k-r+1)}, so |U| > (2m/(r+s))^{1/(k-r+1)}/(k-r). If k >= 6 then r >= 2 and
k-r+1 <= k-1, so the bound beats m^{1/k} (log m)^C for every C (Theorem 2). If
k ∈ {3,4,5} then r = 1, r+s = k-2 and k-r+1 = k, which is Theorem 3. ∎

Example values (from `verify_family.log`): k = 6, p = 5: n = 625, m = 3000, every
11/6-approximate certificate has >= 2 vertices (the counting bound grows like p/4 while
m^{1/6} grows like p^{5/6}). The separation is asymptotic; small instances only check the
lemmas.

## 4. Proof of the upper bounds

**Hitting lemma.** Let F be a family of at most n subsets of a universe W, each of size
>= a. Then some T ⊆ W with |T| <= ceil((|W|/a)(1 + ln n)) meets every member of F.
*Proof.* Draw N = ceil((|W|/a)(1 + ln n)) independent uniform points of W. A fixed member is
missed with probability <= (1 - a/|W|)^N <= e^{-Na/|W|} <= e^{-1}/n; a union bound over the
<= n members gives failure probability < 1. ∎

**Proof of Proposition 4.** Let ρ = ceil(D/2) and q = ceil(sqrt(n)). For each v let N_q(v)
be q vertices closest to v (ties broken by index). By the hitting lemma choose S with
|S| <= ceil(sqrt(n)(1 + ln n)) meeting every N_q(v).
Case 1: d(v,S) <= ρ for all v. Then e^S(v) <= ρ + D for all v.
Case 2: some w has d(w,S) > ρ. A point x ∈ S ∩ N_q(w) has d(w,x) > ρ, so every z with
d(w,z) <= ρ lies in N_q(w): B[w,ρ] ⊆ N_q(w). Put U = N_q(w) (q vertices). If
d(w,v) <= ρ then e^U(v) <= ρ + D. Otherwise let y be the vertex at distance ρ from w on a
shortest w-v path; y ∈ U and d(y,v) = d(w,v) - ρ <= D - ρ <= ρ, so e^U(v) <= ρ + D.
In both cases the ratio is (D + ceil(D/2))/D <= 3/2 + 1/(2D) <= 5/3 for D >= 3. If k >= 3
divides D then D >= 3 and 5/3 <= 2 - 1/k. ∎

**Proof of Proposition 5.** Let b_i = min_v |B[v,i]| (nondecreasing in i).
Three kinds of distance-(D-1) dominating sets:
1. N[y] for y of minimum degree (size b_1). If d(y,v) <= D-1, y covers v; otherwise
   d(y,v) = D and the second vertex u of a shortest y-v path has d(u,v) = D-1.
2. For j with 1 <= j <= D: pick w minimising |B[w, 2j-1]|, and by the hitting lemma a set T
   meeting every B[u, j-1] with u at distance exactly j from w; all these balls lie in
   B[w, 2j-1], so |T| <= ceil((b_{2j-1}/b_{j-1})(1 + ln n)). Then {w} ∪ T works: a vertex v
   with d(w,v) = D has a vertex u_j at distance j from w on a shortest path, some
   x ∈ T ∩ B[u_j, j-1], and d(x,v) <= (D - j) + (j - 1) = D - 1.
3. A set meeting every B[v, D-1] (size <= ceil((n/b_{D-1})(1 + ln n))).
Let A = floor(log2 D) - 1 and use j = 2^a for a = 1..A (then 2j - 1 = 2^{a+1} - 1 <= D - 1).
The quantities b_1, b_3/b_1, b_7/b_3, ..., b_{2^{A+1}-1}/b_{2^A-1}, n/b_{D-1} are A+2
positive numbers whose product is n * b_{2^{A+1}-1}/b_{D-1} <= n, so the smallest is
<= n^{1/(A+2)} = n^{1/(floor(log2 D)+1)}. Taking the corresponding construction gives the
bound. A distance-(D-1) dominating set X satisfies d(v,x) + e(x) <= (D-1) + D = (2 - 1/D)D. ∎

**Proof of Proposition 6.** Let δ be the minimum degree; 2m >= nδ.
D = 3: if δ + 1 <= m^{1/3}, use N[y] (construction 1). Otherwise δ >= m^{1/3} - 1 >=
m^{1/3}/2 (for m >= 8), and construction 3 has size <= ceil((n/(δ+1))(1 + ln n)) with
n/(δ+1) <= 2m/δ^2 <= 8 m^{1/3}.
D = 4: if δ + 1 <= m^{1/4}, use N[y]. Otherwise δ >= m^{1/4}/2 (for m >= 16), and the better of
constructions 2 (j = 2) and 3 has size <= 1 + ceil(sqrt(n/b_1)(1 + ln n)) since
min(b_3/b_1, n/b_3) <= sqrt(n/b_1); and n/b_1 <= 2m/δ^2 <= 8 sqrt(m), so
sqrt(n/b_1) <= 2 sqrt(2) m^{1/4}. In both cases the dominating set is a
(2 - 1/D)-approximate certificate. ∎

Why the same argument stops at D = 5: constructions 1-3 give min(δ, sqrt(n/δ)) up to logs,
and this is <= m^{1/5} only if δ <= m^{1/5} or δ >= sqrt(2) m^{3/10}. The range in between
is the **GAP** for k = 5, D = 5. For D = 3t, 4t with t >= 2 the level argument needs
x within j - t of u_j, and no bound in terms of m was found (**GAP**).

## 5. Experiments (weak evidence only)

* `verify_family.py` → `verify_family.log`: for (r,s) ∈ {(1,0),(1,1),(1,2),(2,0),(2,1)} and
  small p: diameter = k, all eccentricities = k, Lemma 2 holds, and for n <= 64 the exact
  minimum certificate equals the counting bound (G_3(p): ceil(p/2) for p = 3,4,5,6,8).
  All checks pass.
* `experiments.py` → `experiments.log`, Part A: exact minimum 5/3- and 7/4-approximate
  certificates (branch and bound) for 57 small graphs: G(n,p) (n = 16,24,32), grids up to
  6x6, random trees, cycles with 0-8 chords (n <= 36). All minima are 1 or 2 (largest
  size/n^{1/3} = 0.76, a bare cycle). Typical graphs are easy because a central vertex
  with small eccentricity covers everything; hard instances must be nearly self-centered,
  like G_3(p).
* Part B: the certificates of Propositions 5/6 (D = 3: N[y]; D = 4: three constructions
  with greedy hitting sets) on 22 random graphs with n = 100..400 and D ∈ {3,4} are all
  valid certificates (checked against the definition).

## 6. Handoff

* Goal: decide whether every graph with k | diam has a (2 - 1/k)-approximate diameter
  certificate of size Õ(n^{1/k}) (k > 2), and the m-form Question 1.
* Assumptions: connected unweighted undirected graphs; definition of Section 11; size =
  number of vertices; Õ hides polylog factors and constants depending on k.
* Result: the n-form is false for every k >= 3 (Theorem 1, explicit graphs, D = k,
  lower bound n^{1/(k - floor(k/3))}/(k - floor(k/3))). The m-form (Question 1) is false for
  every k >= 6 (Theorem 2). For k ∈ {3,4,5} the m-form is open, but our graphs show that
  m^{1/k} would be tight unconditionally (Theorem 3), and it is true for D = 3 and D = 4
  (Proposition 6). Upper bound O(sqrt(n) log n) for all k >= 3 (Proposition 4).
* Failed attempts: (1) turning the k-level hitting-set hierarchy into a certificate:
  the certificate may only contain BFS sources, so the "explore a small ball" step of
  the time algorithms has no counterpart; the blob graph G_3(p) is exactly where this
  fails. (2) Subdividing edges of G_3(p) to reach D = 3t breaks self-centredness
  (midpoints become far from everything); products with cycles destroy the coverage
  bound. (3) Sparse versions of G_3(p) (stars instead of cliques) create vertices of
  small eccentricity, which give one-vertex certificates.
* Evidence: `verify_family.log`, `experiments.log` in this folder; proofs in Sections 3-4.
* Replay:
  `cd solve/WAVE2_IMAR-16 && python3 -I verify_family.py && python3 -I experiments.py`
  (about 2 s in total).
* Next test: Question 1 for k = 5 at D = 5 — look for a graph with minimum degree near
  m^{1/4} whose distance-4 domination number exceeds m^{1/5} polylog, or extend the chain
  lemma; and Question 1 for k = 3 at D = 6 in sparse graphs (m = O(n)), where a
  counterexample needs distance-4 domination number >> n^{1/3}.


## Correction after a second check

* GAP paragraph: Question 1 has no divisibility condition, so for k = 3, 4, 5 it is also open at
  diameters not divisible by k (for example D = 4 with k = 3), not only at D = 3t, 4t, 5t.
