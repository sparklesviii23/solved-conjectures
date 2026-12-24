# NUMTHEORY-5 — an exact formula for C(r) (Cobeli–Zaharescu)

Status: exact arithmetic formula for C(r) for every r ≥ 1, proved below; not peer reviewed. Round 3 (round3.md) proves GAP 1 and GAP 2 and reduces GAP 3.
It reduces C(r) to one counting function N(D) of gaps in Farey sequences, with Δ²C(r) = N(r+3).
The formula does not give C(r) as a polynomial or quasi-polynomial in r. No such formula fits the data
(Section 6). Whether C(r) is eventually a quasi-polynomial is not proved either way (**GAP 3**).

## 0. Definitions (copied from arXiv:1411.1321, Cobeli–Zaharescu)

* Recurrence (R): p₋₁ = 0, p₀ = 1, p_r(X₁,…,X_r) = X_r p_{r−1}(X₁,…,X_{r−1}) − p_{r−2}(X₁,…,X_{r−2}).
* "We call an r-tuple k = (k₁,…,k_r) of positive integers admissible if there exists an integer Q ≥ 1 and
  integers 1 ≤ q₀, q₁, …, q_{r+1} ≤ Q with: gcd(q_j, q_{j+1}) = 1 (0 ≤ j ≤ r) (1.2a);
  q_j + q_{j+1} > Q (0 ≤ j ≤ r) (1.2b); k_j q_j = q_{j−1} + q_{j+1} (1 ≤ j ≤ r) (1.2c)."
* Norm ‖k‖ = largest component. A_r = set of admissible chains of length r.
* Remark 1.1: "for n positive integer and sufficiently large the difference
  δ_r(n) := #{k ∈ A_r : ‖k‖ ≤ n} − r n becomes constant. We denote this constant … by C(r)."
  Published: C(1..20) = 0, 3, 15, 41, 84, 153, 247, 367, 523, 721, 961, 1251, 1588, 1983, 2437, 2963,
  3548, 4219, 4954, 5761.
* Open problem: "whether there exists a closed formula for C(r) for all r, or at least for r large enough."
* Farey triangle 𝒯 = {(x,y): x + y > 1, 0 < x, y ≤ 1}; tile T_r[k] = {(x,y) ∈ 𝒯 : k_j = ⌊(1+x_{j−2})/x_{j−1}⌋, 1 ≤ j ≤ r},
  where x₋₁ = x, x₀ = y, x_j = k_j x_{j−1} − x_{j−2} (RR). Below, q_j := x_{j−1}, so q₀ = x, q₁ = y.

## 1. Result

For Q ≥ 2 let F_Q be the Farey sequence of order Q on [0,1), read cyclically (0/1 ≡ 1/1). Its denominators form
a periodic sequence. The φ(Q) fractions with denominator exactly Q cut one period into φ(Q) **gaps**. The
length g of a gap is the difference of the positions of two consecutive denominator-Q fractions, so g − 1
fractions lie strictly between them. Let

  N(D) = #{(Q, gap) : Q ≥ 2, the gap has length exactly D}, for D ≥ 3.

**Theorem.** N(D) is finite for every D ≥ 3, and for every r ≥ 1

  C(r) = Σ_{D=3}^{r+1} (r + 2 − D) · N(D) − (r − 1).

Equivalently, C(1) = 0, C(2) = 3, and C(r+2) − 2C(r+1) + C(r) = N(r+3) for r ≥ 1.

**Explicit form (Lemma 12).** Let d be the denominator of the fraction that follows a/Q in F_Q
(1 ≤ d < Q, gcd(d,Q) = 1; d ↔ a is a bijection). Let s = min{s ≥ 1 : gcd(sd − 1, Q) = 1}. Let σ(α) = αd mod Q,
with σ(α) = Q when Q | α. Then the gap that starts at a/Q has length

  g(Q,d) = 1 + #{1 ≤ α < sQ : s·σ(α) > α and gcd(α, ⌈αd/Q⌉ − 1) = 1}.

So C(r) = Σ_{Q=3}^{8r³} Σ_{1≤d<Q, gcd(d,Q)=1, g(Q,d)≥3} max(0, r + 2 − g(Q,d)) − (r − 1).
This is a finite expression in floors, residues and gcds. The range Q ≤ 8r³ is proved (Lemma 10).
Numerically, every gap g ≥ 3 has Q ≤ 6g − 11, which is sharp. With that bound the range is Q ≤ 6r − 5.
The bound is verified for all Q ≤ 3000 (**GAP 1**; proved in round3.md, Theorem 1).

N(3..40) = 4, 9, 14, 17, 26, 25, 26, 36, 42, 42, 50, 47, 58, 59, 72, 59, 86, 64, 72, 100, 104, 89, 88, 117, 82,
94, 132, 107, 140, 130, 128, 137, 156, 117, 148, 158, 160, 170.

By-products: δ_r(n) is constant for n ≥ n₀(r) (Remark 1.1, now proved). The number of tiles with norm
exactly m is r for every large m.

## 2. Tiles, lattice points, top vertices

**Lemma 1 (tile inequalities).** Fix k. Put q₀ = x, q₁ = y, q_{j+1} = k_j q_j − q_{j−1}; these are linear
forms in (x,y). Then
T_r[k] = {(x,y) ∈ 𝒯 : q_{j+1} ≤ 1 and q_j + q_{j+1} > 1 for 1 ≤ j ≤ r}.
*Proof.* By induction 0 < q_j ≤ 1. Then k_j = ⌊(1+q_{j−1})/q_j⌋ holds iff k_j q_j ≤ 1 + q_{j−1} < (k_j+1) q_j,
that is iff q_{j+1} ≤ 1 and q_j + q_{j+1} > 1. These conditions also give q_{j+1} > 1 − q_j ≥ 0. ∎

**Lemma 2 (admissible ⇔ nonempty tile ⇔ positive area).**
(a) Every nonempty tile contains an open set.
*Proof.* Take z in the tile. Let θ = (−ε, −1) with ε > 0 small. Each non-strict constraint in Lemma 1 that is
tight at z has the form L(P) := αy − βx ≤ 1 for an integer vector P = (α,β) with α ≥ 0. (Indeed P is one of
the P_j of Lemma 3 below. P₀ = (0,−1) gives the constraint x ≤ 1. By the argument of Lemma 3 the P_j with
j ≥ 1 lie in the half-plane L_z > 0 and turn counterclockwise from P₁ = (1,0), so their angles lie in
[0, arg z) ⊂ [0, π/2); hence their first coordinate is a positive integer, α ≥ 1.) Its gradient is
(−β, α), and when α = 0 then P = (0,−1) (the constraint x ≤ 1). So ∇L·θ = −α + βε < 0 for small ε, or
∇L·θ = −ε when α = 0. All tight constraints therefore become strict along θ. The strict constraints stay true
nearby. So z + tθ′ stays in the tile for all θ′ near θ and all small t > 0. ∎
(b) k ∈ A_r ⇔ T_r[k] ≠ ∅.
*Proof.* (⇒) (q₀/Q, q₁/Q) lies in the tile by Lemma 1 and (1.2). (⇐) By (a) the tile contains a square
[u, u+ρ]². For Q large, the prime number theorem gives a prime p ∈ (uQ, (u+ρ)Q). Pick q₁ ∈ (uQ, (u+ρ)Q) with
p ∤ q₁. Then (p/Q, q₁/Q) lies in the tile. The integers Q·q_j then satisfy (1.2): the recursion keeps
gcd = 1, and Lemma 1 gives the bounds. ∎
So C(r) counts the positive-area tiles. This is what r2_count.c enumerates.

**Lemma 3 (lattice form).** Let (x,y) ∈ 𝒯 and L(α,β) = αy − βx. Put P₀ = (0,−1), P₁ = (1,0) and
P_{j+1} = κ_j P_j − P_{j−1}, where κ_j is the valence at (x,y). Then q_j = L(P_j), det(P_j, P_{j+1}) = 1,
and the P_j turn counterclockwise. The primitive vectors P with 0 < L(P) ≤ 1 that lie in the closed angular
sector from P₀ to P_n are exactly P₀, …, P_n.
*Proof.* The determinant is preserved by the recursion. All P_j lie in the half-plane L > 0, so the angles
increase monotonically. A lattice point strictly inside the cone spanned by P_j and P_{j+1} has the form
aP_j + bP_{j+1} with a, b ≥ 1, so L > 1. Points on the ray through P_j are multiples of P_j. ∎
Consequently T_r[k] = {0 < L(P_j) ≤ 1 for 0 ≤ j ≤ r+1, and L(P_j + P_{j+1}) > 1 for 0 ≤ j ≤ r}, with
P_j = P_j(k) fixed. Every edge of every tile, including the sides of 𝒯, lies on a line ℓ_P = {L(P) = 1}
with P primitive.

**Lemma 4 (vertices are Farey points).** Suppose a point z of the closure of 𝒯 lies on two distinct lines ℓ_P.
Then z = (A/Q, B/Q) with gcd(A,B) = 1, 0 ≤ A, B ≤ Q and A + B ≥ Q. The primitive P with z ∈ ℓ_P are exactly
the primitive solutions of αB − βA = Q (non-primitive solutions exist, e.g. (2,0) for z = (1/2, 1/2)). We call Q the **level** of z.
*Proof.* z is the solution of a 2×2 integer system, so it is rational. Write z = (A/Q, B/Q) with
gcd(A,B,Q) = 1. A solution of αB − βA = Q forces gcd(A,B) | Q, hence gcd(A,B) = 1. ∎

**Lemma 5 (Farey dictionary; classical).** Let z = (A/Q, B/Q) ∈ 𝒯. Then Q·q_j(z) = Q_j, where Q₀ = A,
Q₁ = B, Q_{j+1} = ⌊(Q+Q_{j−1})/Q_j⌋ Q_j − Q_{j−1}. This is the sequence of consecutive denominators of F_Q
starting at the unique consecutive pair with denominators (A,B). The sequence is periodic, and each coprime
pair with A, B ≤ Q and A + B > Q occurs exactly once per period. Moreover L(P_j)(z) = 1 iff Q_j = Q.
We call such a P_j a Q-point.

**Top vertex.** For a tile τ, top(τ) is the point of the closure of τ with the largest y, and among those
the largest x. It is a vertex of the closed polygon, so Lemma 4 applies to it.

**Lemma 6 (local count).** Let z have level Q ≥ 2. Let c(z) = #{2 ≤ j ≤ r+1 : Q_j = Q}. For a point on the
hypotenuse, use the sequence of strip points of Lemma 3 taken at z. The number of order-r tiles τ with
top(τ) = z is:
* max(c − 1, 0) if z is interior (A, B < Q, A + B > Q);
* c if A = Q (right edge);
* c if B = Q (top edge);
* 0 if A + B = Q (hypotenuse).

*Proof.* Take w = z + tθ ∈ 𝒯 with t small and θ = (cos ψ, sin ψ). Lemma 3 at w, restricted to a bounded
angular range, shows the following. The P-sequence of w equals that of z with the set E(ψ) of Q-points
removed, where
E(ψ) = {Q-points P_j : αθ_y − βθ_x > 0} = {j : ψ ∈ (φ_j, φ_j + π)}
and φ_j is the angle of P_j. (On the hypotenuse, P₀ + P₁ = (1,−1) is also removed.)
Points with L(z) ≠ 1 keep their status. Since Q ≥ 2, no two Q-points are adjacent. So after any removal the
first r+2 points still have bounded index, and the window W(ψ) = (first r+2 points) is constant on arcs of ψ.
Here φ_j ∈ (0, θ₀) for j ≥ 2, with θ₀ = arg z < π/2, and the φ_j increase with j. Order the Q-points of index
≥ 2 as j₁ < j₂ < ⋯ and put c = #{i : j_i ≤ r+1}.
For ψ ∈ [π, 2π), E(ψ) = {j_i : φ_{j_i} > ψ − π}. This gives the windows W₀, W₁, …, W_c on the consecutive arcs
[π, π+φ_{j₁}), …, [π+φ_{j_c}, 2π), where W_i keeps j₁, …, j_i and removes all later Q-points. Consecutive W_i
differ because j_{i+1} ≤ r+1. Equal windows mean equal chains, so equal tiles. A tile is convex, so its
directions at z form one arc. Hence top(τ) = z iff the arc of τ lies in the half-open lower semicircle
[π, 2π).
* Interior z: W₀ extends to ψ < π, because E = J for ψ ∈ (θ₀, π]. W_c = W(∅) extends to ψ ≥ 0. The count
  is c − 1.
* Right edge (P₀ is a Q-point): the allowed directions are ψ ∈ [π/2, 3π/2]. W₀ covers [π/2, π + φ_{j₁}),
  and W₁, …, W_c lie in [π, 3π/2]. The count is c.
* Top edge (P₁ is a Q-point): the allowed directions are ψ ∈ [π, 2π]. W₀ has the leftward ray ψ = π,
  which is allowed for a top vertex. W_c contains ψ = 2π (rightward). The count is c.
* Hypotenuse: the allowed directions are ψ ∈ (−π/4, 3π/4). On (7π/4, 2π) we get E = ∅, a single window
  that extends to ψ ≥ 0. The count is 0.
* If c = 0, all windows coincide and the count is 0. ∎

**Lemma 7 (level 1).** The level-1 points are (1,1), (1,0) and (0,1). Exactly two tiles have top vertex
(1,1): (2,…,2) and (2,…,2,1). No tile has top vertex (1,0) or (0,1).
*Proof.* Tiles have positive area, so the closure of a tile is given by its closed inequalities. At (1,1)
these force k₁ = ⋯ = k_{r−1} = 2 and k_r ∈ {1, 2}: the value k_j = 1 gives q_{j+1} = 0 and then q_{j+2} = −1.
Both chains are admissible, with δ > 0 small: the point (x,y) = (1 − (r+½)δ, 1 − (r−½)δ) gives (2,…,2,1),
and the point (1 − (r+3/2)δ, 1 − (r+½)δ) gives (2,…,2). The point (1,1)
maximizes y and then x on the closure of 𝒯. Tiles lie in y > 0, so (1,0) is never a top vertex. Near (0,1)
the chain is (1,2,…,2), so one tile contains a neighbourhood of (0,1) in 𝒯. That tile contains points
(x, 1) with x > 0. ∎

**Lemma 8 (count per level).** For Q ≥ 2 let 𝒩_r(Q) be the number of tiles whose top vertex has level Q.
Then 𝒩_r(Q) = Σ_{gaps g of F_Q} max(0, r + 2 − g).
*Proof.* By Lemma 5, the points of level Q in 𝒯 correspond to the positions i of one period: the germ is
(den(i), den(i+1)). Let c_i = #{Q-positions in [i+2, i+r+1]}. Lemma 6 gives
Σ_i (c_i − 1)⁺ + Σ_{den(i)=Q} [c_i ≥ 1] + Σ_{den(i+1)=Q} [c_i ≥ 1].
The first sum counts pairs (i, consecutive Q-positions s < s′ inside the window), which gives
Σ_gaps (r − g)⁺. For a gap g, the second sum contributes [g ≤ r+1] and the third [g ≤ r].
Then (r − g)⁺ + [g ≤ r+1] + [g ≤ r] = (r + 2 − g)⁺. ∎

**Lemma 9 (gaps of length 2).** For Q ≥ 2 there are exactly 1 + [Q odd] gaps of length 2: the gap across
0/1, and, when Q is odd, the gap across 1/2.
*Proof.* A gap of length 2 has a single middle fraction c/d whose two neighbours have denominator Q. Then
d | 2Q and gcd(d,Q) = 1, so d ∈ {1, 2}. Conversely, the neighbours of 0/1 are (Q−1)/Q and 1/Q, and for odd Q
the neighbours of 1/2 are ((Q∓1)/2)/Q. ∎

**Lemma 10 (finiteness).** A gap of length g ≥ 3 at level Q forces Q ≤ 8(g−1)³.
*Proof.* Let the gap be I = (a/Q, a′/Q). It is not the gap across 0/1, which has length 2. Let u/v be the
fraction of least denominator in I. Its Farey parents u₁/v₁ < u/v < u₂/v₂ (v₁ + v₂ = v) lie outside I.
Then a/Q = (x_a u₁ + y_a u)/(x_a v₁ + y_a v) with coprime x_a, y_a ≥ 1, and m := x_a = uQ − av. Similarly
m′ = a′v − uQ on the right, and m + m′ = (a′ − a)v ≥ v. The case v = 2 with Q odd gives g = 2. If v = 2
and Q is even, then a/Q < 1/2 < a′/Q with a, a′ coprime to Q, so a and a′ are odd and a′ − a ≥ 2; hence
m + m′ = 2(a′ − a) ≥ 4 and max(m, m′) ≥ 2 = max(2, v/2). If v ≥ 3, then m + m′ ≥ v ≥ 3 gives
max(m, m′) ≥ max(2, v/2). So in every remaining case one side, say the left, has m ≥ max(2, v/2).
Each coprime (x,y) with x, y ≥ 1, x·y_a < m·y and xv₁ + yv ≤ Q gives a distinct fraction of F_Q in
(a/Q, u/v). Two families of such points:
* x = 1: there are at least ⌊(Q/v)(1 − 1/m)⌋ ≥ Q/(2v) − 1 of them.
* y = 1: there are ⌈m/y_a⌉ − 1 ≥ v²/(2Q) − 1 of them, using y_a < Q/v.
So g − 1 ≥ 1 + max(Q/(2v), v²/(2Q)) − 1 ≥ (Q/8)^{1/3}. ∎
(Data: the sharp bound is Q ≤ 6g − 11, attained at d = 3 for all g ≤ 400 (r2_gaps_2500.log). Not proved:
**GAP 1**.)

**Lemma 11 (large levels).** Let Q > Q₁ := max(8r³, 4r+2). Then every gap other than those of Lemma 9 has
length ≥ r+2 (Lemma 10). So 𝒩_r(Q) = r(1 + [Q odd]), and the tiles are explicit.
* Near 0/1, the denominators are …, Q−2, Q−1, Q, 1, Q, Q−1, Q−2, …; the fractions 1/q are consecutive for
  q ≥ (Q+2)/2. This gives r − 1 tiles with peak 2Q−1, namely the chains 2^a,1,2Q−1,1,2^b
  and the boundary chain (2^{r−2}, 1, 2Q−1), whose final 1 falls outside the window; and one tile (2Q,1,2,…,2).
* Near 1/2 (Q odd), the denominators are …, Q−4, Q−2, Q, 2, Q, Q−2, …; they are consecutive while
  Q > 4i + 2. This gives r − 1 tiles with peak Q−1 (including the boundary
  chain (2^{r−2}, 1, Q−1)) and one tile (Q,1,2,…,2).
These follow from Lemma 6: W_ℓ removes the right-hand Q of the pair, which changes the middle valence from
2Q to 2Q−1, or from Q to Q−1. For r ≤ 3, levels 10–13 were listed and match (r2_topvertex.py).

## 3. Proof of the Theorem

Let S(r) = Σ_{Q≥2} Σ_{gaps g≥3} (r + 2 − g)⁺ = Σ_{D=3}^{r+1} (r + 2 − D) N(D). This is finite by Lemma 10.
Every tile has exactly one top vertex. By Lemmas 7–9 there are 2 tiles at level 1, and for each Q ≥ 2,
𝒩_r(Q) = r(1 + [Q odd]) + (the gap-≥3 part of S at level Q).
Take n even, at least the norm of every tile of level ≤ Q₁, and with n ≥ 2Q₁ + 2. Only finitely many tiles
have level ≤ Q₁. Tiles of level > n/2 from 0/1, or of level > n+1 from 1/2, have norm > n (Lemma 11).
Let E₀ = #{odd Q ∈ [3, Q₁]}. Then

#{‖k‖ ≤ n} = 2 + S + r(Q₁ − 1) + rE₀ + r(n/2 − Q₁) + (r−1)(n/2 − E₀) + (n/2 − E₀ − 1) = rn + S − r + 1.

The same total holds for odd n. Hence δ_r(n) = S(r) − (r − 1) for all large n. ∎

**Lemma 12 (explicit gap).** Normalize so that a/Q ↦ P₀ and its successor c/d ↦ P₁, that is z = (1, d/Q).
The strip {0 < L ≤ 1} contains one lattice point per column α ≥ 1, namely (α, ⌈αd/Q⌉ − 1). The next
Q-point is (sQ, sd − 1) with s minimal such that (sQ, sd−1) is primitive. A strip point has smaller slope
iff s·σ(α) > α. The gap length is 1 plus the number of primitive such points. Checked against direct
enumeration for all 4385 pairs with Q ≤ 120 (r2_alpha.log). ∎

## 4. Verification

| check | result | file |
|---|---|---|
| tile enumeration (exact rationals, C), r = 1..100 | C(1..20) equal the published values | r2_count.log |
| Theorem vs enumeration, r = 1..98 | all equal | r2_formula.log |
| Lemma 8 (tiles per top-vertex level), r ≤ 6, levels ≤ 16 | 0 mismatches | r2_topvertex.log |
| Lemma 12 vs direct F_Q | 0 / 4385 mismatches | r2_alpha.log |
| rigorous certification, r ≤ 10 (gaps ≤ 11 over all Q ≤ 8000 ≥ 8·10³) | N(3..11) as in Section 1; C(1..10) = 0, 3, 15, 41, 84, 153, 247, 367, 523, 721 (published) | r2_gaps_8000.log |

Status of the numbers: r2_count stops at norm 4r+17, and r2_gaps stops at Q ≤ 2500. These two independent
computations agree for r ≤ 98. They are rigorous given the observed cut-offs (GAP 1). Without those
cut-offs, rigorous values hold for r ≤ 10, via Lemma 10 and the Q ≤ 8000 run.

C(21..40) = 6668, 7679, 8779, 9967, 11272, 12659, 14140, 15753, 17473, 19333, 21323, 23441, 25696, 28107,
30635, 33311, 36145, 39139, 42303, 45613; C(100) = 703171; C(399) = 44224451.
All values for r ≤ 399 are in r2_C_values.txt; values for r > 98 depend on GAP 1.

## 5. Asymptotics (heuristic, **GAP 2**; proved in round3.md, Theorem 2: c = π⁴M/54 = 0.69348763)

C(r)/r³ = 0.7032 at r = 100, 0.6985 at 200 and 0.6962 at 399. Extrapolating gives ≈ 0.694.
Heuristic: the gap after a/Q is about 3tQ/π², where t is the distance from a to the next unit mod Q. This
gives C(r) ~ c r³ with c = (π⁴/54)·M, where M is the mean of Q⁻¹ Σ_{consecutive units} (gap)⁻² = Σ_t u_t/t².
Numerically M = 0.38444 and c = 0.6935 (r2_unitgap.log, Q ≤ 10⁵). This is close to log 2 = 0.69315 but
stably different. Neither the asymptotic nor a closed value of c is proved.

## 6. Is there a polynomial-type closed formula?

* C is not a cubic polynomial on r ≥ 1: Δ⁴C(1) = 84 − 164 + 90 − 12 + 0 = −2 (published values).
* No quasi-polynomial of degree ≤ 3 with period P ≤ 19 matches C on r = 1..98. None with P ≤ 49 matches on
  r = 150..398. See r2_quasi.log; this check is conditional on the values above.
* N(D) = Δ²C(D−3) has a least-squares slope of 4.16. Its residual from that line grows: rms 17, 35, 44 and
  51 on D in [3,100), [100,200), [200,300) and [300,400]. This fits arithmetic fluctuations (prime-rich levels
  Q ≈ π²D/3t), not a quasi-linear law.
* **GAP 3:** a proof that C(r) is not eventually a quasi-polynomial is missing (round3.md, Theorem 3, reduces
  it to the irrationality of κ = π⁴M/9). It would follow from showing
  that c is irrational, or that N(D) − N(D−P) is not eventually periodic for any P.

## 7. Replay

```
cd state/jobs/bucharest-unsolved/solve/NUMTHEORY-5
cc -O2 -o r2_count r2_count.c && ./r2_count 1 40          # tiles; ~2 s up to r=40 (r=1..100: 26 min)
cc -O2 -o r2_gaps r2_gaps.c && ./r2_gaps 2500 400 > r2_gaps_2500.log   # N(D), D<=400, ~10 s
PY="python3 -I"
$PY r2_formula.py r2_gaps_2500.log r2_count.log            # Theorem vs tiles
$PY r2_topvertex.py 6 48                                    # Lemma 8
$PY r2_alpha.py 120                                         # Lemma 12
$PY r2_quasi.py r2_C_values.txt 1 98 19                     # Section 6
./r2_gaps 8000 12 > r2_gaps_8000.log                        # rigorous r<=10
cc -O2 -o r2_unitgap r2_unitgap.c -lm && ./r2_unitgap 100000 # Section 5
```

## 8. Handoff

* **Goal:** a closed formula for C(r) (open problem in arXiv:1411.1321).
* **Assumptions:** the definitions in Section 0; standard Farey facts (Lemma 5); the prime number theorem
  (Lemma 2b only).
* **Result:** proved for all r: C(r) = Σ_{D=3}^{r+1} (r+2−D) N(D) − (r−1), with N(D) the number of
  Farey-level gaps of length D, a finite count (Q ≤ 8(D−1)³). Lemma 12 gives an explicit floor/gcd formula,
  so C(r) is a finite arithmetic sum. Constancy of δ_r(n) is proved as a by-product. No quasi-polynomial fits
  the data; c ≈ 0.6935 heuristically.
* **Failed attempts:** regressions of Δ²C on single arithmetic functions (φ, σ, τ at shifted arguments) all
  failed, with residuals up to 40. Rigorous proofs of the linear gap bound and of an asymptotic were not
  reached. The guess c = log 2 is refuted numerically.
* **Evidence:** r2_*.c, r2_*.py and r2_*.log in this folder; formula.md.
* **Replay:** Section 7.
* **Next test:** (1) prove Q ≤ 6g − 11 (GAP 1), which would make C(r) rigorous up to r ≈ 400 with Q ≤ 6r;
  (2) prove N(D) ~ κD with κ = (π⁴/9)M (GAP 2); (3) decide eventual quasi-polynomiality (GAP 3).

Not peer reviewed.
