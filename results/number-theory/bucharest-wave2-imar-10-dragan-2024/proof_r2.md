# IMAR-10, round 2: a sharp one-sided slice lemma, and where the conjecture can still fail

Status: **still OPEN.** No proof of L_i (or of R_i) for i ≥ 2 and no counterexample.
New in this round, all with complete proofs (not peer reviewed):

- **Theorem 1** (one-sided slice lemma): the source's S-Lemma 2 (bound k + i + 2) holds with k + i + 1.
  For k = 0 this is S-Lemma 3, so Theorem 1 generalises S-Lemma 3 and sharpens S-Lemma 2 by one.
- **Corollary 2**: R_i holds for every "one-sided" vertex. Equivalently the conjectured four-point
  inequality (C_i) holds for every quadruple {x, w, u, v} with x ∈ I(u,v) and d(u,w) ≤ d(u,x).
- **Corollary 3**: geodesic triangles in α_i-metric graphs are (3i+2)-thin (source S-Theorem 1: 3i+3).
- **Proposition 4**: a minimal counterexample to R_i is a balanced two-sided corner
  (a = b = m ≥ 1, d(x,w) = m + i + 2, the slice level cuts the side U'V' of every quasi-median strictly,
  every step from w towards u keeps d(v,·) and moves towards x). It produces an unbalanced pair at excess i+1.
- **Proposition 5**: the weaker inequality d(x,w) ≤ max(a,b) + i + 2 holds whenever max(a,b) ≤ 1.
- **Empirical refinement (U)**: in every graph tested (all connected graphs with n = 8 and n = 9, triangular-grid
  families, 3000 random graphs, T_4 with one added vertex) the excess E = d(x,w) − max(a,b) is at most
  α(G) whenever a ≠ b, and α(G) + 1 is reached only for a = b. Proposition 4 shows that (U) implies R_i
  (hence δ ≤ i + 1/2).
- A beam search by one-vertex extensions from T_4 under the constraint α ≤ 2 (§6) found no graph with 2δ ≥ 4.

None of this gives a better global hyperbolicity bound than Theorem 8 of proof.md: the two-sided case
of R_i is exactly the case these tools do not reach (**GAP**, §5).

Notation as in proof.md: G is a finite connected α_i-metric graph, d its distance, I(u,v) the interval.
For fixed u, v with D = d(u,v) and x ∈ I(u,v) put p = d(u,x), q = d(v,x) (so p + q = D), and for a vertex w

  A = d(u,w), B = d(v,w), a = A − p, b = B − q, m = max(a,b), E = d(x,w) − m.

Note a + b ≥ 0 (triangle inequality A + B ≥ D), so m ≥ 0, and m = g(w) of proof.md §4 with ru = p.
R_i (proof.md §7) is the statement E ≤ i + 1 for all such u, v, x, w. As checked in proof.md, R_i is the
four-point inequality (C_i) restricted to quadruples in which one point lies in the interval of two others:
for x ∈ I(u,v), (C_i) for {x, w; u, v} reads d(x,w) + D ≤ max(p + B, q + A) + i + 1, i.e. E ≤ i + 1.

The α_i-metric property is used only in this form (proof.md §1):

  (α) if s ∼ t, s ∈ I(P, t) and t ∈ I(s, Q), then d(P,Q) ≥ d(P,s) + d(s,Q) − i.

Throughout, "α_i(P, s, t, Q)" means an application of (α) to these four vertices.

## 1. Theorem 1 (one-sided slice lemma)

**Theorem 1.** Let G be α_i-metric, k ≥ 0 an integer, and u, v, x, y vertices with x ∈ I(u,v),
d(u,y) = d(u,x) and d(v,y) ≤ d(v,x) + k. Then d(x,y) ≤ k + i + 1.

Quantifiers: for all i ≥ 0, all α_i-metric G, all k ≥ 0 and all such u, v, x, y.

*Proof.* Induction on p = d(u,x), simultaneously for all k. If p = 0 then x = u = y. Let p ≥ 1 and assume
the statement for all configurations with d(u,x) < p (and all k). Suppose d(x,y) ≥ k + i + 2; we derive a
contradiction. Write q = d(v,x). Choose x' ∈ N(x) ∩ I(x,u) and y' ∈ N(y) ∩ I(y,u) (y ≠ u as d(u,y) = p ≥ 1).
Then x' ∈ I(u,v) with d(u,x') = p − 1 and d(v,x') = q + 1; also d(u,y') = p − 1 and
d(v,y') ≤ d(v,y) + 1 ≤ q + k + 1 = d(v,x') + k. By the induction hypothesis (same k),

  d(x',y') ≤ k + i + 1.                                                         (1)

*Case 1: d(x,y') = d(x',y') + 1.* Then x' ∈ I(x,y') and x ∈ I(v,x'), so α_i(v, x, x', y') gives
d(v,y') ≥ q + d(x,y') − i = q + 1 + d(x',y') − i. With d(v,y') ≤ q + k + 1 this gives d(x',y') ≤ k + i, so
d(x,y) ≤ d(x,y') + 1 = d(x',y') + 2 ≤ k + i + 2. Hence all these are equalities: d(x,y) = k + i + 2,
d(x,y') = k + i + 1 (so y' ∈ I(x,y)), d(x',y') = k + i and d(v,y') = q + k + 1. Then d(v,y) ≥ q + k, so
d(v,y) = q + k = d(v,y') − 1, i.e. y ∈ I(y',v). Now α_i(x, y', y, v) gives
q = d(x,v) ≥ d(x,y') + d(y',v) − i = (k + i + 1) + (q + k + 1) − i = q + 2k + 2, a contradiction.

*Case 2: d(x,y') ≤ d(x',y').* Then d(x,y) ≤ 1 + d(x,y') ≤ 1 + d(x',y') ≤ k + i + 2 by (1). Hence
d(x,y) = k + i + 2 and d(x,y') = d(x',y') = k + i + 1, so y' ∈ I(x,y).
If d(v,y') = d(v,y) + 1, then y ∈ I(y',v) and α_i(x, y', y, v) gives
q ≥ d(x,y') + d(y',v) − i = (k + i + 1) + d(v,y) + 1 − i ≥ q + k + 2, because d(v,y) ≥ D − d(u,y) = q.
A contradiction. Otherwise d(v,y') ≤ d(v,y) ≤ q + k = d(v,x') + (k − 1). If k = 0 this says
d(v,y') ≤ q, and with d(u,y') = p − 1 we get D ≤ p + q − 1, impossible. If k ≥ 1 the induction hypothesis
with k − 1 gives d(x',y') ≤ k + i, contradicting d(x',y') = k + i + 1. ∎

For comparison: the source's S-Lemma 2 (= Lemma 1 of arXiv:2305.02545, local copy
`source paper 2305.02545.txt`, lines 246–273) has the bound k + i + 2. The proof above follows that proof;
the extra unit is gained in Case 1 by the second application α_i(x, y', y, v). For k = 0 the hypothesis
forces y ∈ I(u,v), and Theorem 1 is S-Lemma 3 (interval thinness ≤ i + 1), which is sharp on the
triangular grids T_{i+2}.

## 2. Consequences of Theorem 1

**Corollary 2 (R_i for one-sided vertices).** In an α_i-metric graph, if x ∈ I(u,v) and w satisfies
d(u,w) ≤ d(u,x) (that is, a ≤ 0), then d(x,w) ≤ b + i + 1 = m + i + 1. The same holds with u and v
exchanged. Equivalently, (C_i) holds for every quadruple {x, w; u, v} with x ∈ I(u,v) and
min(d(u,w) − d(u,x), d(v,w) − d(v,x)) ≤ 0.

*Proof.* Walk along a shortest (w,v)-path. The function d(u,·) changes by at most 1 per step, is ≤ p at w
and equals D ≥ p at v, so some vertex y on the path has d(u,y) = p. Put t = d(w,y). Then
d(v,y) = B − t = q + (b − t), and b − t ≥ 0 because d(v,y) ≥ D − d(u,y) = q. Theorem 1 with k = b − t
gives d(x,y) ≤ b − t + i + 1, hence d(x,w) ≤ t + d(x,y) ≤ b + i + 1. Since a ≤ 0 ≤ b, m = b. ∎

**Corollary 3 (thin triangles).** All geodesic triangles of an α_i-metric graph are (3i+2)-thin.

*Proof.* The source's proof of S-Theorem 1 (`source paper 2404.14792.txt`, lines 405–419) applies S-Lemma 2
once, with slack k = i, to get d(z*, x') ≤ 2i + 2, and then adds i + 1 from S-Lemma 3. Theorem 1 with k = i
gives d(z*, x') ≤ 2i + 1 instead, so the bound becomes (2i + 1) + (i + 1) = 3i + 2. The rest of that proof
(the reduction [10, Lemma 3.2] to slices at level ⌊(x|z)_y⌋ and the choice of z*) is unchanged. ∎

This does not improve the hyperbolicity bound: τ-thin triangles give δ ≤ τ only.

## 3. Proposition 4: the shape of a minimal counterexample to R_i

Call (u, v, x, w) with x ∈ I(u,v) a *counterexample* if E ≥ i + 2. By Corollary 2 every counterexample has
a ≥ 1 and b ≥ 1 ("two-sided"). Order counterexamples lexicographically by (m, μ, d) where μ = min(p,q) and
d = d(x,w). We use Lemma 4 of proof.md: if the four-point excess of {w, x; u, v} is ≥ i + 1, every neighbour
w₁ of w with d(x,w₁) = d − 1 has d(u,w₁) ≤ A and d(v,w₁) ≤ B. (That excess equals E here.)

**Proposition 4.** Let (u, v, x, w) be a minimal counterexample, with p ≤ q after exchanging u and v.
Then:
1. d = m + i + 2, i.e. E = i + 2 exactly;
2. a = b = m ≥ 1;
3. every w' ∈ N(w) ∩ I(w,u) satisfies d(v,w') = B and d(x,w') = d − 1; so (u, v, x, w') has a(w') = m − 1,
   b(w') = m and excess E(w') = i + 1;
4. no vertex of I(w,v) lies in D(u,p) and no vertex of I(w,u) lies in D(v,q); hence for every
   quasi-median U'V'W' of (u, v, w) (source, §2): d(u,U') < p < d(u,V'), and W' = w;
5. every u₁ ∈ N(u) ∩ I(u,x) has d(u₁,w) ∈ {A, A+1}, and d(u₁,w) = A + 1 forces p ≤ i + 1.

*Proof.* (1) Let w₁ be a neighbour of w on a shortest (w,x)-path. By Lemma 4 of proof.md, m(w₁) ≤ m.
If m(w₁) ≤ m − 1 then E(w₁) = d − 1 − m(w₁) ≥ E ≥ i + 2, a counterexample with smaller m. So m(w₁) = m and
E(w₁) = E − 1; if E ≥ i + 3 then (u,v,x,w₁) is a counterexample with the same m, μ and smaller d. So E = i + 2.

(2), (3). p ≥ 1 (if p = 0 then x = u and d = A = a ≤ m) and A ≥ 1 (a ≥ 1). Take x' ∈ N(x) ∩ I(x,u) and
w' ∈ N(w) ∩ I(w,u). The configuration (u, v, x', w') has x' ∈ I(u,v) at levels (p − 1, q + 1),
a' = d(u,w') − (p − 1) = a and b' = d(v,w') − (q + 1) ≤ b, so m' ≤ m and min(p − 1, q + 1) = p − 1 < μ.
By minimality it is not a counterexample: d(x',w') ≤ m' + i + 1 ≤ m + i + 1.
If d(x,w') = d(x',w') + 1, α_i(v, x, x', w') gives q + b + 1 ≥ d(v,w') ≥ q + 1 + d(x',w') − i, so
d(x',w') ≤ b + i and d ≤ d(x',w') + 2 ≤ m + i + 2 = d. Then b = m, d(v,w') = B + 1, d(x,w') = d − 1, so
w' ∈ I(x,w) and w ∈ I(w',v), and α_i(x, w', w, v) gives q ≥ (m + i + 1) + (B + 1) − i = B + m + 2 ≥ q + 2
(as B ≥ D − A = q − a ≥ q − m). Contradiction. Hence d(x,w') ≤ d(x',w') ≤ m + i + 1, and d ≤ d(x,w') + 1
forces d(x,w') = d(x',w') = m + i + 1 = d − 1. If d(v,w') = B + 1, α_i(x, w', w, v) gives the same
contradiction; so d(v,w') ≤ B, b' ≤ b − 1, and m + i + 1 = d(x',w') ≤ max(a, b') + i + 1 forces a = m.
Finally (u, v, x, w') has a(w') = m − 1, b(w') = d(v,w') − q ≤ b and d(x,w') = m + i + 1. If b ≤ m − 1 or
d(v,w') ≤ B − 1 then m(w') ≤ m − 1 and E(w') ≥ i + 2, a counterexample with smaller m. So b = m, d(v,w') = B.

(4) If y ∈ I(w,v) and d(u,y) ≤ p, Corollary 2 for (u, v, x, y) gives d(x,y) ≤ d(v,y) − q + i + 1, hence
d ≤ d(w,y) + d(v,y) − q + i + 1 = b + i + 1 = m + i + 1, a contradiction. Symmetrically for I(w,u).
For a quasi-median, U' ∈ I(u,w) ∩ I(u,v) gives d(v,U') ≥ q + 1, so d(u,U') ≤ p − 1; V' ∈ I(v,w) ∩ I(u,v)
gives d(u,V') ≥ p + 1. If W' ≠ w, the neighbour of w on a shortest (w,W')-path lies in I(w,u) ∩ I(w,v),
so it is a w' as in (3) with d(v,w') = B − 1, contradicting (3).

(5) If d(u₁,w) = A − 1, then (u₁, v, x, w) has the same a, b, d and smaller μ. If d(u₁,w) = A + 1 then
u₁ ∈ I(x,u) and u ∈ I(u₁,w), and α_i(x, u₁, u, w) gives m + i + 2 = d ≥ (p − 1) + (A + 1) − i = 2p + m − i. ∎

**Consequence.** Item (3) turns a counterexample into an *unbalanced* configuration (a(w') ≠ b(w')) with
excess exactly i + 1. Hence:

  (U) "E ≤ i whenever a ≠ b"  implies  R_i  (and so δ ≤ i + 1/2 by proof.md §7 and S-Lemma 1).

For m = 1 the pair (x, w') of (3) has a(w') = 0, b(w') = 1 and E(w') = i + 1, which is exactly the bound of
Theorem 1 with k = 1. So R_i would already follow for all m = 1 configurations from the strict form
"d(x,y) ≤ k + i for k ≥ 1" of Theorem 1, which all computed examples satisfy (§6), but which is not proved.

## 4. Proposition 5 (a weaker inequality for small m)

**Proposition 5.** In an α_i-metric graph, if x ∈ I(u,v) and max(a,b) ≤ 1, then d(x,w) ≤ max(a,b) + i + 2.

*Proof.* Repeat §3 with "counterexample" meaning E ≥ i + 3, same order (m, μ, d). Every step of the
proof of Proposition 4 (1)–(3) goes through with i + 1 replaced by i + 2 (in the Case "d(x,w') =
d(x',w') + 1" one now gets d ≤ m + i + 2 < d directly). So a minimal counterexample has a = b = m ≥ 1 and a
vertex w' with a(w') = m − 1, b(w') = m, d(x,w') = m + i + 2. If m = 1, a(w') = 0 and Corollary 2 gives
d(x,w') ≤ 1 + i + 1, a contradiction. So a minimal counterexample has m ≥ 2; as m is the first key, every
configuration with m ≤ 1 satisfies the inequality. ∎

(For m = 0 the inequality is S-Lemma 3, with i + 1.)

## 5. The gap

**GAP (unchanged in substance).** L_i for i ≥ 2, and already R_i, in the two-sided case a, b ≥ 1.
After Proposition 4 the open case is a balanced corner: w with (u|v)_w = m ≥ 1, no common first step towards
u and v, the slice level strictly inside the side U'V' of the quasi-median metric triangle, and
d(x,w) = m + i + 2. Metric triangles of α_i-metric graphs have unbounded side length for i ≥ 2
(source S-Lemma 7), so the i = 1 route (metric triangles of side ≤ 2 and the forbidden W6++) is not available.

Failed attempts this round (each checked to the point where it breaks):
- Joint induction on (p, k) for the two-sided statement: the move of x and w one step towards u keeps a and
  does not increase b, so it kills every v-dominant counterexample (b > a) and every u-dominant one (a > b) by
  minimality, but in the balanced case it returns a tight unbalanced configuration, not a contradiction.
  The symmetric move towards v needs q-minimality, and no single potential decreases under both moves
  (both keep D; μ = min(p,q) works only for the shorter side).
- Descent from a balanced corner (proof.md Lemma 6): two steps lower m by one only when 2m ≥ i + 2, and lose
  one unit of the bound each time.
- Reducing two-sided to one-sided by walking from w towards u for a steps: d(v,·) can rise; the bound becomes
  m + min(a,b) + i + 1 (if max(a,b) ≥ i), which is not uniform.
- S-Lemma 1 relaxations (moving the slack to the u- or v-disk) combined with Theorem 1 reproduce
  m + 2i + 1 (proof.md Lemma 7) and nothing better.
- Choosing other end points u* ∈ I(u,x): a(u*) is non-decreasing along I(u,x), so this never makes w one-sided.

So the global bound stays δ ≤ (3i+1)/2 (proof.md Theorem 8). Corollary 2 covers half of the configurations
needed for δ ≤ i + 1/2; the other half is the two-sided case.

## 6. Computations (no counterexample)

All programs are in `r2/`; logs next to them. α and 2δ are exact. Python:
`python3 -I`.

| program | what | range | result |
|---|---|---|---|
| `rprof.c` | profile φ(r) = max E over configurations with m = r | triangular grids, hexagons, (r,c)-grids (`../search/gen.py tri`, 90 graphs); 3000 random graphs (`rnd.py 7 3000`) | φ(r) ≤ α + 1 for all r; for (k,k)-grids φ(0) = α + 1 and φ(r) ≤ α for r ≥ 1 (`rprof_tri.log`, `rprof_rnd.log`) |
| `rside.c`, `rside2.c` | max E split into slice (a=b=0), one-sided, Theorem 1 type (a=0<b), two-sided, balanced (a=b), unbalanced (a≠b) | the 90 grid graphs, 3000 random (`rnd.py 11 3000`), G_p (p ≤ 30), the source's G_8, T_4 plus one vertex on a clique (`ears.py`, 67 graphs); 2205 connected graphs in all | one-sided ≤ α, Theorem 1 type ≤ α, unbalanced ≤ α (never α + 1); balanced reaches α + 1 (`rside.log`, `rside2.log`) |
| `exu.c` | exhaustive: Corollary 2, R_i, and (U), all connected graphs | n = 8 (580 950 labelled graphs) and n = 9 (43 746 645, with repeats; labelling scheme of `../search/ex9.c`) | 0 violations of Corollary 2, of R_i and of (U). (U) is sharp: unbalanced E = α occurs (n = 9: 98 468 graphs with α = 0, 341 889 with α = 1, 4 368 with α ≥ 2). `exu_n8.log` (13 s), `exu_n9.log` (3 min) |
| `ext.c` | beam search: add one vertex whose neighbourhood lies in some closed neighbourhood N[c]; keep α ≤ 2 and 2δ ≥ α + 1; report 2δ ≥ α + 2 | from T_4 (α = 2, 2δ = 3), beam 200, 20 levels (n = 16 → 36), 7.1·10⁷ extensions tested | 0 graphs with α ≤ 2 and 2δ ≥ 4; best 2δ = 3 at every level. Caveat: the candidate list was capped at 4·10⁵ per level, so the beam was drawn from the first 4·10⁵ survivors. Run time 27 min 50 s (over the 25 min target). `ext_T4_I2_s1.log` |
| `corner.c`, `corner_batch.sh` | annealing on n vertices with the corner frame of Proposition 4 fixed (u=0, v=1, x=2, w=3; d(u,x)=p, d(v,x)=q, d(u,w) ≤ p+m, d(v,w) ≤ q+m, d(x,w) ≥ m+I+X); cost = 1000·(frame defect) + Σ(α-defect − I)⁺; X = 1 is a control (attainable), X = 2 a counterexample | I = 2; (n,p,q,m) = (18,3,3,1), (22,3,3,1), (22,4,4,2), (26,4,4,2); 3·10⁶ moves; control 1 seed, real 2 seeds each | no counterexample: no real run ever satisfied the frame. **Weak evidence**: the control found a tight example only at n = 18 (cost 0); at n = 22 and 26 the control also failed (best costs 1000, 8, 3000). `corner_batch.log`; an aborted first batch with a soft frame weight is in `corner_batch_softFW100_aborted.log` |

## 7. Replay

```
cd ./r2 && ./replay_r2.sh
```

About 25 s; output in `r2/replay_r2.log` (grid profiles, the side split on 2205 graphs, exhaustive n = 8,
one corner control). The long runs (`./exu 9`, 3 min; `./ext 2 200 20 1 < T4.txt`, 28 min;
`./corner_batch.sh`, 13 min) are listed at its end and were run separately; their logs are in `r2/`.

## 8. Handoff

- **Goal.** δ(G) ≤ (i+1)/2 for α_i-metric G (Dragan–Ducoffe, arXiv:2404.14792), via L_i; or a counterexample.
- **Assumptions.** Definitions of proof.md §1; δ is the four-point constant, 2δ = max(S1 − S2); α(G) the
  least i with the α_i-metric property. Finite connected graphs.
- **Result.** Open. New and proved: Theorem 1 (sharp one-sided slice lemma), Corollary 2 (R_i and (C_i) for
  one-sided quadruples), Corollary 3 ((3i+2)-thin triangles), Proposition 4 (minimal counterexample to R_i is
  a balanced corner; (U) ⇒ R_i), Proposition 5 (d ≤ m + i + 2 for m ≤ 1). Global bound unchanged:
  δ ≤ (3i+1)/2.
- **Failed attempts.** §5 list; the beam search (7.1·10⁷ extensions from T_4), the exhaustive n = 8, 9 checks
  and the corner annealing found no counterexample; the corner annealing is weak (its control fails for n ≥ 22).
- **Evidence.** `r2/*.c`, `r2/*.log`, `r2/ears.py`, `r2/T4.txt`, `r2/corner_batch.sh`.
- **Replay.** `r2/replay_r2.sh` (see §7).
- **Next test.** (1) Prove the strict one-sided form of Theorem 1 for k ≥ 1 (d(x,y) ≤ k + i); by
  Proposition 4 (3) this settles R_i for every configuration with m ≤ 1. (2) Prove (U) for unbalanced
  two-sided configurations; it implies R_i and δ ≤ i + 1/2. (3) A counterexample to the conjecture through
  R_i must contain a balanced corner as in Proposition 4. `corner.c` searches around such a corner but its
  control run fails for n ≥ 22; a better local search (moves that add a vertex on a clique, as in `ext.c`,
  with the frame fixed) is the next computational test. (4) An exhaustive n = 10 check needs a canonical
  generator (no nauty on this machine).
