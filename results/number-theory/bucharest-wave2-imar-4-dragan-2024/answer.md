# WAVE2_IMAR-4: does a (λ, µ)-bow metric imply hyperbolicity in graphs?

Status: **conjecture still open**. No counterexample and no full proof. This note gives four new partial results, all proved here.

- **Theorem B** is a quadratic lower bound. It uses finite graphs built by discretising the Euclidean square. They are (λ, µ)-bow with δ ≥ (λ−1)(µ−9)/14 − 2. So any function f in the conjecture must grow at least like λ·µ. The linear bounds in the source (meshed graphs: δ ≤ 2(λ+µ)+1) cannot hold for all graphs.
- **Proposition C** answers idea (1). Discretising the Euclidean plane gives no counterexample: in the model d = ⌈|·|⌉, µ(λ) = Θ(R/λ) at fixed λ.
- **Theorem E** restates the conjecture as a statement about one geodesic and one vertex (bounded "windows").
- **Lemma D** is a structural lemma: a long full-speed run forces near-full speed afterwards.

Exact computations for 29 graphs (grids, cycles, hypercubes, line graphs of bipartite graphs, subdivisions, rook's graphs, lattices, random cubic graphs) and a hill-climbing search found nothing unexpected. In each graph checked, µ at fixed λ grows with δ.

Not peer reviewed.

## 1. Source definitions (copied from the text layer of arXiv:2411.16548v1, `source paper 2411.16548.txt`)

All graphs are "finite, undirected, unweighted, simple and connected" (Section 2).

**Bow metric** (lines 71–75):
> A graph G = (V, E) is said to satisfy (λ, µ)-bow metric if for every four vertices u, v, w, x of G the following holds:
> (λ, µ)-bow metric: if two shortest paths P (u, w) and P (v, x) share a common shortest subpath P (v, w) of length more than λ (that is, they overlap by more than λ), then the distance between u and x is at least dG (u, v) + dG (v, w) + dG (w, x) − µ.

Interval form (lines 193–196), the one used below:
> (λ, µ)-bow metric: if v ∈ I(u, w), w ∈ I(v, x) and d(v, w) > λ, then d(u, x) ≥ d(u, v) + d(v, w) + d(w, x) − µ.

Here I(u,w) = {z : d(u,w) = d(u,z) + d(z,w)}. Quantifiers: ∀u,v,w,x ∈ V. For a graph G and an integer λ ≥ 0, write µ_G(λ) for the least µ such that G is (λ, µ)-bow. Equivalently µ_G(λ) = max_{L>λ} B_G(L). Here B_G(L) is the largest d(u,v)+d(v,w)+d(w,x)−d(u,x) over quadruples with v∈I(u,w), w∈I(v,x) and d(v,w)=L.

**Hyperbolicity** (lines 26–28, 35–36). The condition is:
> for any four points u, v, w, x, the two larger of the distance sums d(u, v)+d(w, x), d(u, w)+d(v, x), d(u, x)+d(v, w) differ by at most 2δ.

δ(G) is the smallest such δ. With this normalisation a δ-hyperbolic graph is (δ, 2δ)-bow (source Prop. 2, quoted from its reference [51]).

**Geodesic-space example** (lines 18–20, 59–61). The source says Euclidean spaces "satisfy (0, 0)-bow metric whereas they have unbounded hyperbolicity". The reason it gives: two segments that overlap a little combine into one segment.

**Conjecture** (lines 20–21, 83–86, 991–993). The conjecture is that in graphs, (λ, µ)-bow metric implies hyperbolicity. With quantifiers:
∃ f : ℕ×ℕ → ℕ such that ∀ (finite connected) graphs G, ∀ λ, µ ≥ 0: G is (λ, µ)-bow ⇒ δ(G) ≤ f(λ, µ).

**Families where the source proves it:**
- αi-metric graphs, which are the (0, i)-bow graphs: δ ≤ 3(i+1)/2 (quoted from [51]).
- Graphs whose metric triangles have side lengths ≤ q (Thm 1).
- k-generalized Helly graphs, k > 0 (Cor 2).
- Meshed graphs: δ ≤ 2(λ+µ)+1 (Thm 4). Hence weakly modular graphs (Cor 6).
- CB-graphs (Thm 5).
- Pseudo-modular and Helly graphs (Cor 8), and modular and median graphs (Cor 9).
- Bipartite (1, µ)-bow graphs: δ ≤ 3(µ+1)/2 + 4 (Cor 10).
- Conditional result (Thm 2): if interval thinness is bounded by f(λ,µ) in all bow graphs, then δ is at most doubly exponential in O(f). This goes through Lemma 1 (the 1-subdivision is (2λ+2, 2µ+2)-bow) and Papasoglu's theorem on Σ(G).
- Remark 1: a counterexample must have unbounded metric-triangle sides and unbounded interval thinness.

**Reduction** (Lemma 9, Thm 6, Cor 11). Bipartite (λ,µ)-bow with λ > 0 gives a (λ−1, µ+2)-bow line graph. G is hyperbolic iff the line graph of its 1-subdivision is. So "if our conjecture … is true for all bipartite graphs or for all line graphs of bipartite graphs, then it is true for all graphs." The case of bipartite graphs with λ ≥ 2 is stated open (line 967).

Side observation (computed, §6). The source says the (δ×δ) grid satisfies "(δ−1, 2δ)-bow metric but neither (δ−1, 2δ−1)-bow metric nor (δ, 2δ)-bow metric" (lines 235–237). The first two parts agree with the exact values. The third does not: the grid with δ×δ squares has B(L) = 0 for every L > δ, so it is (δ, 0)-bow. That part looks like a misprint (or the text layer may be imperfect).

## 2. Lemma E (bow bound from an additive Euclidean embedding)

**Lemma E.** Let G be a graph, η ≥ 0, and φ : V → ℝ^N (any N). Assume for all p, q:
 |φ(p) − φ(q)| ≤ d(p, q) ≤ |φ(p) − φ(q)| + η.
Let D = diam G. Then for every integer λ with λ + 1 > η, every quadruple with v∈I(u,w), w∈I(v,x) and d(v,w) > λ satisfies
 d(u,v)+d(v,w)+d(w,x) − d(u,x) ≤ 4η + η·(d(u,v)+d(w,x))/(λ+1−η) ≤ 4η + 2ηD/(λ+1−η).

*Proof.* Write points for their images. Let a = |uv|, L = |vw|, b = |wx|, and e = (w−v)/L. Note L ≥ d(v,w) − η ≥ λ+1−η > 0.

Step 1: the Euclidean defects are small. Set ε₁ = a + L − |uw|. Then ε₁ ≤ d(u,v) + d(v,w) − (d(u,w) − η) = η, because v ∈ I(u,w). Likewise ε₂ = L + b − |vx| ≤ η.

Step 2: bound the turning angles. Let α be the angle between v−u and e. Then |uw|² = a² + L² + 2aL cos α. Hence
 ε₁ = 2aL(1−cos α)/(a+L+|uw|) ≥ aL(1−cos α)/(a+L),
that is, a(1−cos α) ≤ ε₁(1 + a/L). Likewise, with β the angle between x−w and e, b(1−cos β) ≤ ε₂(1 + b/L).

Step 3: project onto e. This gives |ux| ≥ ⟨x−u, e⟩ = a cos α + L + b cos β.

Step 4: combine. Since d(u,v)+d(v,w) = d(u,w),
 d(u,v)+d(v,w)+d(w,x)−d(u,x) = d(u,w) + d(w,x) − d(u,x)
 ≤ (|uw|+η) + (|wx|+η) − |ux|
 ≤ 2η + a + L + b − (a cos α + L + b cos β)
 ≤ 2η + ε₁(1 + a/L) + ε₂(1 + b/L)
 ≤ 4η + η(a+b)/L.
Finally a ≤ d(u,v) ≤ D, b ≤ d(w,x) ≤ D, and L ≥ λ+1−η. ∎

The proof works in every dimension and does not care whether the two turns go the same way or opposite ways.

## 3. Theorem B (finite graphs: f must be at least of order λµ)

Let R ≥ 1 and s ≥ max(4R, 4) be integers. Let G_{R,s} be the graph with:
- vertex set F = (1/s)ℤ² ∩ [0,R]²;
- edges pq for 0 < |p−q| ≤ 1.

**Theorem B.**
(i) For all p, q ∈ F: |p−q| ≤ d(p,q) < |p−q| + 2. Also diam G_{R,s} < √2R + 2.
(ii) δ(G_{R,s}) ≥ (√2−1)R − 1.
(iii) For every λ ≥ 2, G_{R,s} is (λ, 8 + ⌈4(√2R+2)/(λ−1)⌉)-bow.

*Proof.*

(i) Lower bound: each edge has Euclidean length ≤ 1, so |p−q| ≤ d(p,q).

Upper bound. Let ℓ = |p−q| > 1, t = 1 − √2/s, and k = ⌈ℓ/t⌉. Split the segment [p,q] into k equal pieces with points z_j. Round each interior z_j coordinatewise to the nearest point of F. The rounded point stays in [0,R]² because Rs is an integer, and it moves by at most √2/(2s). So consecutive rounded points are at distance ≤ ℓ/k + √2/s ≤ 1, and d(p,q) ≤ k < ℓ/t + 1.

Now ℓ/t − ℓ = ℓ(√2/s)/(1−√2/s). Here ℓ√2/s ≤ 2R/s ≤ 1/2 and 1/(1−√2/s) ≤ 1/(1−√2/4) < 1.55. So ℓ/t − ℓ < 0.78, and d(p,q) < ℓ + 1.78. The diameter bound follows from ℓ ≤ √2R.

(ii) Take the corners c₁=(0,0), c₂=(R,0), c₃=(R,R), c₄=(0,R). By (i):
- the diagonal sum is d(c₁,c₃)+d(c₂,c₄) ≥ 2√2R;
- each of the other two sums is ≤ 2(R+1).

If the diagonal sum is the largest, then 2δ ≥ 2√2R − 2R − 2. Otherwise 2√2R ≤ 2R+2, so R ≤ 2.42 and the bound (√2−1)R−1 ≤ 0 is trivial.

(iii) Apply Lemma E with φ the inclusion and η < 2 (from (i)), so λ+1−η > λ−1. The bow defect is then < 8 + 4D/(λ−1) with D < √2R+2. ∎

**Corollary B′ (lower bound for any f in the conjecture).** For all integers λ ≥ 2 and µ ≥ 10:
 f(λ, µ) ≥ (λ−1)(µ−9)/14 − 2.
In particular f(t,t) ≥ t²/15 for large t.

*Proof.* Take R = ⌊((µ−9)(λ−1)/4 − 2)/√2⌋. Then ⌈4(√2R+2)/(λ−1)⌉ ≤ µ−9, so G_{R,s} is (λ, µ)-bow by B(iii). Then B(ii) gives δ ≥ (√2−1)R − 1 ≥ 0.0732(λ−1)(µ−9) − 2.13. If R < 1, the right-hand side is negative and there is nothing to prove. ∎

Consequences:
- No bound f(λ,µ) = O(λ+µ) holds for all graphs. So the linear estimates of the source for meshed, weakly modular and CB graphs do not extend. In particular G_{R,s} is not meshed once R is large; otherwise source Thm 4 would give δ = O(√R).
- The bound is consistent with the proven linear results at λ ∈ {0, 1} (αi-metric graphs; bipartite (1,µ)): the factor (λ−1) vanishes there.
- G_{R,s} is not bipartite. The bipartite or line-graph versions (source Lemma 1, Lemma 9) turn it into bipartite and line-graph examples with the same Ω(λµ) behaviour, up to constants.

Numerical checks of Lemma E and Theorem B (exact, `search/sq.log`, `search/rgg.log`):

| graph | n | diam | η measured | exact µ(λ) for λ = 1,2,3 | Lemma E bound for λ = 1,2,3 |
|---|---|---|---|---|---|
| G_{2,8} (s ≥ 4R) | 289 | 3 | 1.060 | 2, 0, – | 11.0, 7.5, – |
| G_{2,4} | 81 | 4 | 1.172 | 4, 0, 0 | 16.0, 9.8, 8.0 |
| G_{3,6} | 361 | 5 | 1.109 | 3, 2, 1 | 16.9, 10.3, 8.3 |
| G_{8,2} (coarse) | 289 | 16 | 5.034 | 17, 17, 17 | –, –, – (λ+1 ≤ η) |
| random unit-disk graph, 260 points in [0,5]², 3 seeds | 260 | 7–8 | 2.10–2.32 | 6–7, 3–4, 3 | –, 46–64, 26–31 |

Coarse grids (s small) behave like polygonal norms, whose flat faces give µ(λ) ≈ 2δ (G_{8,2}: µ(λ)=17 for λ ≤ 7). Only fine grids (s ≥ 4R) have η < 2.

## 4. Proposition C (idea 1: discretising Euclidean space gives Θ(R/λ), no counterexample)

Model: vertex set K = [0,R]² (all points), edges |p−q| ≤ 1. Then d(p,q) = ⌈|p−q|⌉ for p ≠ q:
- ≥ holds because each edge has length ≤ 1;
- ≤ holds by cutting the segment into ⌈|p−q|⌉ equal pieces.

This is the limit s → ∞ of G_{R,s}.

**Proposition C.** For every integer λ ≥ 1 with R ≥ 3(λ+1):
 ⌊(R−λ−1)/2⌋/(λ+1) − 1 ≤ µ(λ) ≤ 4 + 2⌈√2R⌉/λ.
Also δ ≥ (√2−1)R.

*Proof.*

Upper bound: Lemma E with η = 1 and D = ⌈√2R⌉.

δ bound: the corners, as in B(ii).

Lower bound (the cap). Let L = λ+1, a = ⌊(R−L)/2⌋, and choose α with 1−cos α = 1/(2L). Put
- v = (0,0), w = (L,0);
- u = v − a(cos α, sin α);
- x = w + a(cos α, −sin α).

After a translation all four points lie in [0,R]²: the width is ≤ 2a+L ≤ R and the height is a sin α < a.

Betweenness at v: ε₁ = a + L − |uw| = 2aL(1−cos α)/(a+L+|uw|) = a/(a+L+|uw|) < 1. So |uw| ∈ (a+L−1, a+L], hence d(u,w) = a+L = d(u,v)+d(v,w) and v ∈ I(u,w). By symmetry w ∈ I(v,x).

Defect: |ux| = L + 2a cos α = L + 2a − a/L, so d(u,x) < L + 2a − a/L + 1. The defect 2a + L − d(u,x) is therefore > a/L − 1. ∎

Check: `search/cap.py` confirms both betweenness relations and the defect for R up to 10⁴ (`search/cap.log`). Example: R=10⁴, λ=1 gives defect 2499; R=10⁴, λ=9 gives 499.

Answer to idea (1): the (0,0)-bow property of ℝ² does not survive discretisation. Integer rounding leaves slack ≤ 1 at each betweenness. That slack allows turning angles of order 1/√L at an overlap of length L. Over legs of length a, the angles add up to a defect of order a/L. So at fixed λ, µ grows linearly in R, like δ. Rounding is the only obstruction: Lemma E shows the defect is O(ηD/λ) and no worse.

## 5. Lemma D and Theorem E (the conjecture is equivalent to bounded windows)

Fix a geodesic P = (p₀,…,p_n), a vertex z, h(i) = d(z,p_i), and Λ = λ+1. Define:
- an *up-run at i*: i+Λ ≤ n and h(i+Λ) = h(i)+Λ;
- a *down-run ending at j*: j ≥ Λ and h(j−Λ) = h(j)+Λ;
- b = min{i : up-run at i}, or n if there is none;
- a = max{j : down-run ending at j}, or 0 if there is none;
- the window width w(z,P) = max(0, b−a).

**Lemma D (G (λ,µ)-bow).**
(1) If there is an up-run at i, then h(j) ≥ h(i) + (j−i) − µ for all j ≥ i+Λ.
(2) If a down-run ends at j, then h(k) ≥ h(j) + (j−k) − µ for all k ≤ j−Λ.

*Proof.*
(1) Apply bow to (u,v,w,x) = (z, p_i, p_{i+Λ}, p_j). Here v∈I(u,w) by the run, w∈I(v,x) because P is a geodesic, and d(v,w) = Λ > λ.
(2) Apply bow to (p_k, p_{j−Λ}, p_j, z). ∎

**Proposition E1 (G (λ,µ)-bow).** If P and Q are geodesics from s to t, then d(q_m, P) ≤ w(q_m,P)/2 + µ for every m. Hence if all windows in G are ≤ W, then the interval thinness satisfies τ(G) ≤ W + 2µ.

*Proof.* Let z = q_m, so h(0) = m and h(n) = n−m.
- Lemma D(2) with k = 0 gives h(a) ≤ m − a + µ (trivially true when a = 0).
- Lemma D(1) with j = n gives h(b) ≤ b − m + µ (trivially true when b = n).
- Adding: h(a) + h(b) ≤ b − a + 2µ, so min(h(a), h(b)) ≤ max(0, b−a)/2 + µ.

For the thinness bound, let x, y ∈ S_k(s,t), and put them on geodesics P ∋ x = p_k and Q ∋ y = q_k. Pick i with d(q_k, p_i) ≤ ε := W/2 + µ. Then |i−k| ≤ ε, so d(x,y) ≤ 2ε. ∎

**Proposition E2 (any graph).** If G is δ-hyperbolic, then w(z,P) < (8δ+4)(λ+1) for all z and P.

*Proof.*

Step 1: Gromov-product form. The source's 4-point condition gives (x|y)_c ≥ min((x|m)_c, (m|y)_c) − δ.

Step 2: projection bound. Let c minimise h, take i ≥ c, and let g = (z|p_i)_{p_c}. Take m = p_{c+r} with r = ⌊g⌋ ≤ i−c. Then (m|p_i)_{p_c} = r, and (z|m)_{p_c} ≤ r/2 because h(c+r) ≥ h(c). Step 1 gives r/2 ≥ r − δ, so g < 2δ+1. Hence h(i) ≥ h(c) + (i−c) − 4δ − 1.

Step 3: count non-up steps. Between c and i there are therefore at most 4δ+1 steps that are not up-steps. So among 4δ+2 consecutive blocks of Λ steps after c, one block is an up-run, and b < c + (4δ+2)Λ.

Step 4: symmetry gives a > c − (4δ+2)Λ. ∎

**Theorem E.** The conjecture holds iff there is a function W(λ,µ) such that every (λ,µ)-bow graph has all windows ≤ W(λ,µ).
- (⇒) Proposition E2 gives W ≤ (8f+4)(λ+1).
- (⇐) Proposition E1 gives τ ≤ W + 2µ in every bow graph. The source's Theorem 2 (Lemma 1 plus Papasoglu's theorem, as quoted there and not re-proved here) then bounds δ doubly exponentially.

Inside a window, |h(i+Λ) − h(i)| ≤ λ for every block, so z sees P "at an angle". In the Euclidean model of §4 the windows have width of order λµ, which matches Corollary B′. Any proof of the conjecture must therefore show that windows grow at least like λµ but stay bounded.

## 6. Exact computations (`search/bow.c`, all quadruples; `search/families.log`)

δ is exact over all 4-tuples and τ is the exact interval thinness. µ(λ) is exact. "grid a b" means a×b vertices. "linegrid", "linecube" and "rook" are line graphs of bipartite graphs (rook a a = L(K_{a,a})). "subgrid" is the 1-subdivision, and "linesubgrid" is the line graph of the 1-subdivision (the object in source Thm 6).

| graph | n | diam | δ | τ | µ(0) | µ(1) | µ(2) | µ(3) | µ(4) | least λ with µ(λ)=0 |
|---|---|---|---|---|---|---|---|---|---|---|
| grid 3 3 | 9 | 4 | 2 | 4 | 4 | 4 | 0 | 0 | 0 | 2 |
| grid 5 5 | 25 | 8 | 4 | 8 | 8 | 8 | 8 | 8 | 0 | 4 |
| grid 7 7 | 49 | 12 | 6 | 12 | 12 | 12 | 12 | 12 | 12 | 6 |
| grid 9 9 | 81 | 16 | 8 | 16 | 16 | 16 | 16 | 16 | 16 | 8 |
| grid 2 12 | 24 | 12 | 1 | 2 | 22 | 2 | 2 | 2 | 2 | 11 |
| cycle 11 | 11 | 5 | 2 | 0 | 7 | 5 | 3 | 1 | 0 | 4 |
| cycle 12 | 12 | 6 | 3 | 6 | 10 | 8 | 6 | 4 | 2 | 5 |
| cycle 21 | 21 | 10 | 4.5 | 0 | 17 | 15 | 13 | 11 | 9 | 9 |
| cycle 22 | 22 | 11 | 5 | 10 | 20 | 18 | 16 | 14 | 12 | 10 |
| cube 4 | 16 | 4 | 2 | 4 | 6 | 4 | 2 | 0 | 0 | 3 |
| cube 6 | 64 | 6 | 3 | 6 | 10 | 8 | 6 | 4 | 2 | 5 |
| cube 7 | 128 | 7 | 3 | 6 | 12 | 10 | 8 | 6 | 4 | 6 |
| linegrid 4 4 | 24 | 5 | 2 | 3 | 5 | 4 | 1 | 0 | 0 | 3 |
| linegrid 6 6 | 60 | 9 | 4 | 7 | 10 | 10 | 9 | 8 | 1 | 5 |
| linegrid 8 8 | 112 | 13 | 6 | 11 | 14 | 14 | 14 | 14 | 13 | 7 |
| subgrid 4 4 | 40 | 12 | 6 | 12 | 14 | 12 | 12 | 12 | 12 | 7 |
| subgrid 6 6 | 96 | 20 | 10 | 20 | 22 | 20 | 20 | 20 | 20 | 11 |
| linesubgrid 4 4 | 48 | 11 | 5 | 7 | 14 | 11 | 11 | 10 | 10 | 7 |
| linesubgrid 5 5 | 80 | 15 | 7 | 11 | 18 | 16 | 16 | 15 | 15 | 9 |
| rook 3 3 | 9 | 2 | 1 | 2 | 2 | 0 | 0 | 0 | 0 | 1 |
| rook 5 5 | 25 | 2 | 1 | 2 | 2 | 0 | 0 | 0 | 0 | 1 |
| linecube 4 | 32 | 4 | 2 | 4 | 6 | 4 | 2 | 0 | 0 | 3 |
| hex 8 10 | 80 | 16 | 4 | 8 | 28 | 8 | 8 | 8 | 6 | 14 |
| tri 8 8 | 64 | 14 | 3.5 | 7 | 6 | 5 | 4 | 3 | 2 | 6 |
| king 8 8 | 64 | 7 | 3 | 6 | 12 | 10 | 8 | 6 | 4 | 6 |
| torus 8 8 | 64 | 8 | 4 | 8 | 14 | 12 | 10 | 8 | 6 | 7 |
| random cubic n=60 | 60 | 7 | 3 | 6 | 12 | 10 | 8 | 6 | 4 | 6 |
| random cubic n=120 | 120 | 8 | 4 | 8 | 14 | 12 | 10 | 8 | 6 | 7 |
| random cubic n=200 | 200 | 10 | 4.5 | 9 | 18 | 15 | 12 | 10 | 8 | 9 |

Patterns (observed, not proved for all sizes):
- k×k grid: B(L) = 2δ for L ≤ δ and 0 for L > δ.
- Even cycles: B(L) = n − 2L. Odd cycles: B(L) = n − 2 − 2L.
- Hypercube Q_d: B(L) = 2(d−L).

Every family with growing δ has µ(λ) growing at fixed λ. Rook's graphs have diameter 2 and say nothing about the conjecture.

**Hill-climbing search** (`search/hcbow.c`, `search/hc_sweep.log`). It maximises δ over connected graphs with ≤ 36 vertices under an exact (λ,µ)-bow constraint, with 2 seeds and 10⁵ steps per run. Best δ found:

| (λ,µ) | general | bipartite |
|---|---|---|
| (1,2) | 1.5 | 1 |
| (2,2) | 2 | 2 |
| (2,4) | 2.5 | 2 |
| (3,3) | 2.5 | 3 |
| (3,6) | 3.5 | 3 |
| (4,4) | 3.5 | 4 |

Nothing exceeds (λ+µ)/2, so there is no sign of a small counterexample. At this size the Euclidean mechanism of Theorem B (which needs R ≫ λ²) is not visible.

## 7. Gaps

- **GAP (main).** The conjecture itself: neither δ ≤ f(λ,µ) nor a counterexample. By Theorem E, this is the same as bounding the window w(z,P) by a function of (λ,µ) alone. Idea (3), a thin-triangle argument, gave only Lemma D and E1. The missing step is ruling out long windows in which z sees the geodesic "at an angle" with runs ≤ λ.
- **GAP.** Whether f(λ,µ) = O(λµ) is the true order. Theorem B shows Ω(λµ). Normed or Euclidean examples cannot beat λµ, by Lemma E.
- **GAP (minor).** A matching lower bound µ(λ) ≳ R/λ for the finite G_{R,s}. It is proved only in the continuum model (Prop. C). Exact computation is out of reach for R ≥ 4 when s ≥ 4R.
- Not re-proved here: the source's Theorem 2 and Papasoglu's theorem, used in Theorem E (⇐).

## 8. Replay

`./replay.sh` (about 3 s) rebuilds the C tools and regenerates `search/families.log`, `sq.log`, `cap.log` and `rgg.log`. `./replay.sh --hc` also reruns the 4.5-minute hill-climbing sweep (`hc_sweep.log`, `hc_best/`).

Tools:
- `search/bow.c`: exact B(L), µ(λ), δ and τ from an edge list.
- `search/sqbow.c`: G_{R,s} with its measured η and the Lemma E bound.
- `search/gen.py`: graph families.
- `search/cap.py`: Prop. C cap check.
- `search/rgg.py`: random unit-disk graphs.
- `search/table.py`: builds the table in §6.

Python: `python3 -I`.

## 9. Handoff

- **Goal:** prove the conjecture (∃f, bow(λ,µ) ⇒ δ ≤ f(λ,µ) for finite graphs), or give graphs with fixed (λ,µ) and δ → ∞.
- **Assumptions:** the source's definitions as copied in §1. Graphs are finite and connected. The source's Theorem 2 and Papasoglu's theorem are used as quoted.
- **Result:** the conjecture is still open. Proved here:
  - Lemma E: an additive Euclidean embedding gives a bow bound.
  - Theorem B / Cor B′: f(λ,µ) ≥ (λ−1)(µ−9)/14 − 2, so no linear f exists.
  - Prop C: discretised ℝ² has µ(λ) = Θ(R/λ), so it is not a counterexample.
  - Lemma D and Theorem E: the conjecture is equivalent to bounded windows.
- **Failed attempts:**
  - Discretising ℝ² (fine and coarse grids, unit-disk graphs): µ grows at fixed λ.
  - Grids, hypercubes, cycles, line graphs of bipartite graphs, subdivisions, random cubic graphs, and hill climbing up to 36 vertices: in every case µ(λ) grows with δ.
  - Bigon row analysis (Lemma D, E1): no contradiction found inside long windows.
- **Evidence:** `search/*.log`, `search/hc_best/`, proofs in §§2–5.
- **Replay command:** `cd . && ./replay.sh`
- **Next test:**
  - Look for a bipartite family with long windows: z sees a geodesic with zigzag runs ≤ λ over a stretch longer than λµ.
  - Or prove that such windows force a bow violation of size of order (window)/λ. That would give f = O(λ·µ·const) through E1 and Papasoglu.
  - A concrete first case: bipartite graphs with λ = 2, where windows are exactly the zigzag (±1 runs ≤ 2) stretches.
