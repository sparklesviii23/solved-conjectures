# B-MOT-1 … B-MOT-5: partition numbers near perfect powers

Source: M. Merca, K. Ono, W.-L. Tsai, *Do perfect powers repel partition numbers?*, arXiv:2501.03754v2
(local text: `source paper 2501.03754.txt`). Work folder: this directory. Status of this note: **not peer
reviewed**. Every step that is not proved is marked **GAP**.

## 0. Exact definitions and statements (from the source)

* p(n) is the partition function, n ≥ 0, with p(0) = p(1) = 1.
* Equation (1): Δ_k(n) := min{ |p(n) − m^k| : m ∈ Z } ("the distance between p(n) and its nearest kth
  power"). The minimum runs over **all integers m**, so 0^k = 0 and 1^k = 1 count.
* Equation (2): M_k(d) := max{ n : Δ_k(n) ≤ d }, "the last n for which p(n) is within d of a kth power". It is
  a **maximum of n**, not a count. It is defined only when the set is finite. Below, M_k(d) := sup (possibly ∞).
* Equation (4): L(d) := max{ n : p(n) − 1 ≤ d }. The paper notes that L(d) = n for exactly p₁(n+1) = p(n+1) − p(n)
  consecutive values of d.

The five statements (k > 1 throughout):

| ID | Source label | Statement |
|---|---|---|
| B-MOT-1 | Conjecture 1 | For each d ≥ 0, only finitely many n have Δ_k(n) ≤ d. |
| B-MOT-2 | Conjecture 2 | (1) M_k(0) = 1. (2) For every ε > 0, M_k(d) = o(d^ε). |
| B-MOT-3 | Conjecture 3 | For each d ≥ 0 there is L_d with M_k(d) = L_d for all sufficiently large k. |
| B-MOT-4 | Conjecture 4 | For each d ≥ 0 there is N_d with M_k(d) = L(d) for all k ≥ N_d (they believe N_d = O(log d); Table 4 lists conjectured minimal N_d for d ≤ 270343). |
| B-MOT-5 | Problem | For each k, conjecture an asymptotic formula for M_k(d). |

What the paper proves: only Theorem 1 (from Bennett–Siksek on x² + ℓ^a = y^k): for n in an explicit set S,
p(n) is not a kth power for k ≥ 3, and the square case of Sun's conjecture implies all cases for n ∈ S.
What it computes: Tables 1–4 (d ≤ 10^70, Mathematica). Nothing is proved about Conjectures 1–4.

## 1. Results at a glance

| Statement | Result here |
|---|---|
| 1 | **Open.** Proved: equivalent to Δ_k(n) → ∞; the prime exponents imply all exponents (Thm D). Holds almost surely in a random model (Thm M1). No standard conjecture is known to imply it (§4; **GAP**). |
| 2(1) | **Equivalent to Sun's conjecture** (Thm F). Checked: p(n) is not a perfect power for 2 ≤ n ≤ 10^6. **GAP** for all n. |
| 2(2) | **Open.** Proved: equivalent to log Δ_k(n)/log n → ∞; the prime exponents imply all exponents. Proved unconditional lower bound M_k(d) ≥ (1 − o(1))·C_k(log d)², so polylogarithmic growth is the right type (Thm 5.1). Holds almost surely in the model. |
| 3 and 4 | **Proved equivalent to each other** and to the finiteness of an explicit set K(d) (Thm C). Proved: the limit in Conjecture 3 must be L(d), and the least N_d is 1 + max K(d). Proved unconditionally: N_d ≥ ⌊log₂(d+1)⌋ + 2 for d ≥ 1 (Thm E), so N_d = O(log d) would be optimal. Conditional explicit N_d (Cor D1, Cor D2). Truncated statement proved for n ≤ 10^5 and all d < 10^60 (Thm G): Table 4 confirmed and extended. Finiteness of K(d) is open (**GAP**). |
| 5 | **Conjecture: M_k(d) ~ C_k (log d)², C_k = 3k²/(2π²(k−1)²).** The lower-bound half is a theorem (Thm 5.1). The full formula is equivalent to Δ_k(n) = p(n)^{1−1/k+o(1)} (Thm 5.2). Refined form with Gumbel fluctuations (Conj 5′). Tested on exact data for n ≤ 10^6 and d up to 10^1000. |

## 2. Notation and elementary facts

c := π√(2/3), α := 1 − 1/k. Z_k(d) := {n ≥ 0 : Δ_k(n) ≤ d}, so M_k(d) = sup Z_k(d).

K(d) := { k ≥ 2 : there are n ≥ 0 and m ≥ 2 with p(n) > d + 1 and |p(n) − m^k| ≤ d },  Q(d) := K(d) ∩ {primes}.

**(F1)** For n ≥ 0, p(n+1) = p(n) + p₁(n+1) ≤ 2p(n). Here p₁ counts partitions with no part 1. Remove a part 1 to
see that partitions of n+1 with a part 1 correspond to partitions of n. Lower the unique smallest part by 1 to
inject partitions of n+1 with no part 1 into partitions of n. The result is still a partition, since the
smallest part is ≥ 2, and the lowered part is strictly the smallest, so the map can be inverted. Also p(n) < p(n+1) for n ≥ 1.

**(F2)** p(n) < e^{c√n} for n ≥ 1. Proof: for t > 0, p(n)e^{−nt} < Π_j(1−e^{−jt})^{−1}, and the log of the
product is Σ_r r^{−1}(e^{rt}−1)^{−1} < Σ_r 1/(r²t) = π²/(6t). Take t = π/√(6n).

**(F3)** (Hardy–Ramanujan, quoted in the source) log p(n) = c√n − log(4√3 n) + o(1). Hence for Y → ∞,
max{n : p(n) ≤ Y} = (log Y)²/c² · (1 + O(log log Y / log Y)). In particular L(d) ~ (log d)²/c².

**Lemma 1 (nearest power).** Let x ≥ 1 be an integer, k ≥ 2 and r = ⌊x^{1/k}⌋ ≥ 1. Then
Δ_k(x) = min(x − r^k, (r+1)^k − x) ≤ x − 1, and Δ_k(x) ≤ ((r+1)^k − r^k)/2 ≤ (k/2)(x^{1/k} + 1)^{k−1}.
*Proof.* For m ≥ 0, m^k increases, so the nearest nonnegative base is r or r+1. For m ≤ −1, either m^k = |m|^k
(k even) or m^k ≤ −1, which gives distance ≥ x + 1 (k odd). The last bound is min ≤ mean plus the mean value theorem. ∎

**Lemma 2 (two kinds of near miss).** If Δ_k(n) ≤ d, then p(n) ≤ d + 1, or |p(n) − m^k| ≤ d for some m ≥ 2.
Conversely, every n with p(n) ≤ d + 1 (that is, n ≤ L(d)) lies in Z_k(d), because Δ_k(n) ≤ p(n) − 1.
*Proof.* By Lemma 1 the nearest base is r or r + 1 ≥ 1. If it is 1, then Δ_k(n) = p(n) − 1. ∎

## 3. Statements 3 and 4 (B-MOT-3, B-MOT-4)

**Theorem A (each n leaves eventually).** If n > L(d) and Δ_k(n) ≤ d, then 2^k ≤ p(n) + d. So each n > L(d)
lies in Z_k(d) for at most finitely many k.
*Proof.* By Lemma 2, |p(n) − m^k| ≤ d with m ≥ 2, so 2^k ≤ m^k ≤ p(n) + d. ∎

**Theorem B (structure).** Let k ≥ 2 and d ≥ 0. If k ∉ K(d), then Z_k(d) = {0, 1, …, L(d)}, so M_k(d) = L(d).
If k ∈ K(d), then M_k(d) > L(d) (possibly ∞). This needs no hypothesis, and in particular not Conjecture 1.
*Proof.* Lemma 2 and the definition of K(d). In the second case the witness n has p(n) > d + 1, so n > L(d). ∎

**Theorem C (Conjecture 3 ⟺ Conjecture 4).** For each fixed d ≥ 0 the following are equivalent:
(i) Conjecture 3 for d; (ii) Conjecture 4 for d; (iii) K(d) is finite.
If they hold, then the constant in (i) is L_d = L(d), and the least admissible N_d is 1 + max(K(d) ∪ {1}).
*Proof.* (iii)⟹(ii) follows from Theorem B with N_d = 1 + max K(d). (ii)⟹(i) is trivial. For (i)⟹(iii), suppose
M_k(d) = L_d for all k ≥ k₀. Then L_d ∈ Z_k(d) for infinitely many k, so L_d ≤ L(d) by Theorem A, and
L_d ≥ L(d) by Lemma 2. Hence M_k(d) = L(d) for all k ≥ k₀, and Theorem B gives k ∉ K(d) for k ≥ k₀.
The formula for the least N_d is Theorem B read in both directions. ∎

So the "curious sequence" L(d) of the source is forced. If the values M_k(d) stabilize at all, they stabilize
at L(d). Conjecture 4 for d also gives Conjecture 1 for (k, d) at every k ≥ N_d, but not at small k.

**Theorem D (divisibility).** If j | k and j ≥ 2, then every kth power is a jth power. Hence Δ_j(n) ≤ Δ_k(n)
for all n, Z_k(d) ⊆ Z_j(d), M_k(d) ≤ M_j(d), and k ∈ K(d) ⟹ j ∈ K(d) (base m^{k/j} ≥ 2).
(Table 2 agrees: M_4 ≤ M_2, M_6 ≤ M_3, M_8 ≤ M_4, M_100 ≤ M_50.) Consequences:
* Conjecture 1 and Conjecture 2(2) for every prime exponent imply them for every exponent k ≥ 2.
* K(d) = ∅ ⟺ Q(d) = ∅. Every element of K(d) has all its prime factors in Q(d).

**Corollary D1 (conditional, explicit N_d).** Suppose Q(d) is finite and Conjecture 1 holds for (q, d) for each
q ∈ Q(d). Then Conjectures 3 and 4 hold for d, with
  N_d ≤ 1 + max_{q ∈ Q(d)} ⌊log₂(p(M_q(d)) + d)⌋   (and N_d = 2 if Q(d) = ∅).
*Proof.* Take k ∈ K(d) with witness (n, m) and a prime q | k. Then q ∈ Q(d) and n ∈ Z_q(d), so n ≤ M_q(d).
Hence 2^k ≤ m^k ≤ p(n) + d ≤ p(M_q(d)) + d. ∎

**Corollary D2 (conditional, N_d = O(log d)).** Assume hypothesis U(C): M_q(d) ≤ C(log d)² for every prime q
and every d ≥ 2. Then, for every d ≥ 2, Q(d) is finite because q ∈ Q(d) needs 2^q ≤ p(M_q(d)) + d. Conjectures 3 and 4 then hold for that d
with N_d ≤ 2 + max(1, c√C)·log₂ d (by F2). This gives the source's belief N_d = O(log d) under U(C).

**Theorem E (unconditional lower bound for N_d).** For d ≥ 1, the exponent k₀ = ⌊log₂(d+1)⌋ + 1 lies in K(d).
So M_{k₀}(d) > L(d), and any N_d in Conjecture 4 satisfies N_d ≥ ⌊log₂(d+1)⌋ + 2.
*Proof.* 2^{k₀−1} ≤ d+1 < 2^{k₀}. Let n be least with p(n) > d+1. By (F1), p(n) ≤ 2p(n−1) ≤ 2d+2. Then
2^{k₀} − d ≤ d + 2 ≤ p(n) ≤ 2d + 2 ≤ 2^{k₀} + d, so |p(n) − 2^{k₀}| ≤ d with p(n) > d + 1. ∎
With Corollary D2, N_d = Θ(log d) would hold under U(C).

**Theorem F (d = 0).** K(0) is the set of k for which some p(n) with n ≥ 2 is a perfect kth power. Hence:
Conjecture 4 for d = 0 with N_0 = 2 ⟺ K(0) = ∅ ⟺ Sun's conjecture ⟺ Conjecture 2(1) for all k.
Conjecture 3 for d = 0 ⟺ only finitely many exponents k admit a perfect kth power among the p(n).
**GAP:** both are open. Checked: K(0) ∩ {n ≤ 10^6} = ∅ (§5).

**Theorem G (truncated Conjecture 4, by computation).** Let N = 10^5 and M_k(d; N) := max{n ≤ N : Δ_k(n) ≤ d}.
For every integer d with 0 ≤ d < 10^60, there is an explicit N_d^{(N)} such that the following holds:
M_k(d; N) = L(d) for all k ≥ N_d^{(N)}, and N_d^{(N)} is the least such number.
*Proof.* Exact computation of U_k := {d : ∃ n ≤ N, p(n) > d + 1, Δ_k(n) ≤ d} for all 2 ≤ k ≤ 1152
(`pdelta.c`, union mode). For k > 1152, 2^k > p(10^5) + 10^60, so Theorem A applies. Then
N_d^{(N)} = 1 + max{k : d ∈ U_k}. ∎
Values (`data/nd_table.txt`). On [0, 10^60) the function is a nondecreasing step function with 120 pieces. The first pieces:

| d | 0 | 1 | 2–6 | 7–21 | 22–89 | 90–156 | 157–1500 | 1501–1582 | 1583–2274 | 2275–2534 |
|---|---|---|---|---|---|---|---|---|---|---|
| N_d^{(N)} | 2 | 5 | 6 | 8 | 11 | 12 | 14 | 15 | 16 | 17 |

| d | 2535–72928 | 72929–84593 | 84594–106335 | 106336–270343 | 270344–708529 | 708530–986797 | 986798–2813493 | 2813494–5075327 | 5075328–9597372 | 9597373–56111303 |
|---|---|---|---|---|---|---|---|---|---|---|
| N_d^{(N)} | 20 | 21 | 22 | 23 | 24 | 26 | 28 | 29 | 30 | 31 |

These agree exactly with every entry of the source's Table 4. They are also unconditional **lower bounds** for
the least N_d of Conjecture 4, because K(d) contains K(d) restricted to n ≤ N. At d = 10^j the values are
N = 5, 8, 12, 14, 20, 22, 28, 31, 33, 39, 39 (j = 0..10), 74 (j = 20), 110 (j = 30), 141 (j = 40), 174 (j = 50) and 209 (j = 59).

**Refined Conjecture 4′ (model-based).** N_d = (1 + o(1)) log₂ d. More precisely, typical values are
log₂ d + log₂ log₂ d + O(1). Heuristic: the expected number of exponent-k witnesses is
E_k(d) = Σ_{m≥2} (2d+1)/g(m^k), where g(y) is the gap between consecutive partition numbers near y.
This gives E_k(d) ≈ (2d+1)·2k log 2/(c² 2^k), and P(N_d ≤ K) ≈ exp(−Σ_{k≥K} E_k(d)).
The model median, computed with exact gaps, is within 8 of N_d^{(N)} for every d = 10^j with j ≤ 59, and within 4 for 58 of these 60 values
(`data/nd_table.txt`). The ratio N_d^{(N)}/log₂ d is 1.41 at d = 10^3 and 1.07 at d = 10^59.
Theorem M2 below proves the upper half in the random model.

**GAP (Statements 3, 4).** Finiteness of K(d) for any single d ≥ 0, including d = 0, is not proved here. By
Corollary D1 it would follow from finiteness of Q(d) together with Conjecture 1 for the primes in Q(d).

## 4. Statement 1 (B-MOT-1)

**Proposition 1.1.** For fixed k, Conjecture 1 for all d ⟺ Δ_k(n) → ∞ as n → ∞. (Immediate.)
**Proposition 1.2.** Conjecture 1 for every prime k implies it for every k ≥ 2 (Theorem D).

**Conditional results.** None from standard conjectures. The natural candidate is abc applied to
p(n) = m^k + e with 0 < |e| ≤ d. It gives p(n) ≪_ε (m·|e|·rad p(n))^{1+ε}, that is, rad p(n) ≫ p(n)^{1−1/k−ε}/d.
Integers near kth powers with large radical are typical (m^k + 1, for example), so this rules nothing out. Any
proof needs arithmetic input specific to p(n). The only such input in the source is Bennett–Siksek (Theorem 1),
and it covers e = 0 on the set S only. **GAP.**
The implications A_k ⟹ Conjecture 2(2) ⟹ Conjecture 1 (§5–6) are conditional proofs, but from stronger statements of the same kind.

**Theorem M1(i) (random model).** Let ξ_n (n ≥ 1) be independent and uniform on the integers in [p(n), 2p(n)).
Almost surely, for every k ≥ 2 and d ≥ 0, only finitely many n have min_m |ξ_n − m^k| ≤ d. (Proof in §7.)

**Evidence.** Exact data for n ≤ 10^6 (§8). The counts #{n ≤ 10^6 : Δ_k(n) ≤ 10^j} match the model expectation
Σ_n min(1, (2d+1)/(k p(n)^α)) closely. For example, k = 2, d = 10^500 gives 818050 against 818123.7, and
k = 10, d = 10^900 gives 816250 against 816234.7.

## 5. Statement 2 (B-MOT-2)

**(1) Theorem F:** M_k(0) = 1 for all k ⟺ Sun's conjecture. (n = 0, 1 give p = 1 = 1^k, so M_k(0) ≥ 1 always.)
**Computation:** for 2 ≤ n ≤ 10^6, p(n) is not a perfect q-th power for any prime q ≤ 3679 (exact `mpz_root`).
Larger q cannot occur, because 2^q > p(10^6) ≈ 1.47·10^1107. By Theorem D this covers all k.
So M_k(0; 10^6) = 1 for every k. **GAP** for n > 10^6.

**(2) Proposition 2.1.** For fixed k: Conjecture 2(2) ⟺ for every A > 0, Δ_k(n) ≥ n^A for all large n.
*Proof.* (⟹) n ≤ M_k(Δ_k(n)) ≤ Δ_k(n)^ε for large n. (⟸) Δ_k(n) ≤ d with n ≥ n_A forces n ≤ d^{1/A}. ∎
Conjecture 2(2) for primes implies it for all k (Theorem D).

**Theorem 5.1 (unconditional lower bound).** For k ≥ 2 and d ≥ 1, every n with
p(n) ≤ ((2d/k)^{1/(k−1)} − 1)^k satisfies Δ_k(n) ≤ d (Lemma 1). Together with Lemma 2 this gives
M_k(d) ≥ max( L(d), max{n : p(n) ≤ ((2d/k)^{1/(k−1)} − 1)^k} ).
Hence, by (F3), liminf_{d→∞} M_k(d)/(log d)² ≥ C_k := 3k²/(2π²(k−1)²).
So the conjectured o(d^ε) cannot be improved beyond (log d)². This also proves the source's remark that M_k(d)
grows faster than any constant multiple of log d.

**Theorem M1(ii) (random model).** Almost surely, √M^ξ_k(d)/log d → 1/(αc) for every k. In particular
M^ξ_k(d) = O((log d)²) = o(d^ε). **GAP:** the real statement is open.

## 6. Statement 5 (B-MOT-5): the conjectured asymptotic formula

**Conjecture 5.** For each fixed k ≥ 2, as d → ∞,

  M_k(d) ~ C_k (log d)²,  C_k = 3k² / (2π²(k−1)²) = ( k√6 / (2π(k−1)) )².

C_2 = 6/π² = 0.6079, C_3 = 0.3420, C_4 = 0.2702, C_5 = 0.2375, C_10 = 0.1876, C_100 = 0.1551, C_∞ = 3/(2π²) = 0.1520.
C_∞ also equals lim L(d)/(log d)², which fits Conjecture 4.

**Theorem 5.1** proves the lower-bound half for every k.

**Theorem 5.2 (equivalent form).** For fixed k, Conjecture 5 ⟺ (A_k): log Δ_k(n) / log p(n) → 1 − 1/k,
that is, Δ_k(n) = p(n)^{1−1/k+o(1)}. Equivalently, log Δ_k(n)/√n → αc. The limsup ≤ holds unconditionally by Lemma 1.
*Proof.* (⟸) Given ε, for n ≥ n₀ we have Δ_k(n) ≥ p(n)^{α−ε}. So Δ_k(n) ≤ d with n ≥ n₀ forces
log p(n) ≤ log d/(α−ε), and then √n ≤ (log d/(α−ε) + O(log n))/c by (F3). This gives the upper half; Theorem 5.1 gives the lower half.
(⟹) Finiteness of every M_k(d) gives Δ_k(n) → ∞. Then for large n,
n ≤ M_k(Δ_k(n)) ≤ (1+ε)C_k (log Δ_k(n))², so log Δ_k(n) ≥ αc√n/√(1+ε) = (α − o(1))·log p(n). ∎
So A_k ⟹ Conjecture 2(2) for k ⟹ Conjecture 1 for k.

**Heuristic derivation (random-integer model).** Near x the kth powers have gap ≈ k x^{α}. A "random" p(n)
therefore lies within d of one with probability P_n ≈ min(1, (2d+1)/(k p(n)^α)). The events are treated as
independent, so P(M_k(d) < N) ≈ exp(−T(N)) with T(N) = Σ_{n≥N} P_n. By (F3) and
log p(n+1) − log p(n) ≈ c/(2√n),
  T(N) ≈ (2d+1)·2√N/((k−1)c) · p(N)^{−α}.
Solving T = t and expanding gives the refined form below. The leading term is (log d)²/(αc)² = C_k (log d)².

**Conjecture 5′ (refined, model-based).** With α = 1 − 1/k and
C′_k = 2 log 2 − log((k−1)c) + α log(4√3) − ((3k−2)/k) log(αc),

  αc·√M_k(d) = log d + ((3k−2)/k)·log log d + C′_k + G_{k,d} + o(1).

Here G_{k,d} is O(1) for typical d, distributed like a standard Gumbel variable (mean 0.577, sd 1.283).
Equivalently, W := T_{k,d}(M_k(d) + 1) is ≈ Exp(1). A Borel–Cantelli heuristic (not proved here) gives limsup G/log log d = 1 almost surely in the model, so
the log log d term would be only typical, not pathwise. The leading term is pathwise.

**Evidence.** Exact data for n ≤ 10^6 and d = 10^j, j ≤ 1000. A pair (k, j) is used only where the model
probability of a hit beyond n = 10^6 is below 10^{−6}.
Excerpt from `data/mk_table.txt`: exact M_k(10^j) / model median / leading term C_k (log d)².

| j | k = 2 | k = 3 | k = 5 | k = 10 | k = 100 |
|---|---|---|---|---|---|
| 70 | 18237 / 18148 / 15794 | 10252 / 10280 / 8884 | 7056 / 7166 / 6169 | 5740 / 5658 / 4875 | 4502 / 4582 / 4029 |
| 200 | 136677 / 136659 / 128927 | 76876 / 77174 / 72521 | 53494 / 53728 / 50362 | 42399 / 42477 / 39792 | 34833 / 34876 / 32886 |
| 400 | 533314 / 532603 / 515707 | 300784 / 300332 / 290085 | 209200 / 208909 / 201448 | 165480 / 165162 / 159169 | 136950 / 136082 / 131544 |
| 500 | 826962 / 827503 / 805792 | 465230 / 466454 / 453258 | 324229 / 324389 / 314762 | 256423 / 256449 / 248701 | 211761 / 211438 / 205538 |
| 800 | – | – | 821062 / 822218 / 805792 | 651556 / 649944 / 636675 | 537102 / 536391 / 526178 |
| 1000 | – | – | – | – | 836086 / 835381 / 822153 |

Summary over all tested j (`data/mk_model_test.txt`; model values in brackets):

| k | #j | mean W [1] | P(W>1) [0.368] | P(W<log 2) [0.5] | mean G [0.577] | sd G [1.283] | fitted slope of √M vs log d + ((3k−2)/k)log log d [1/(αc)] | M/(C_k log²d) at largest j |
|---|---|---|---|---|---|---|---|---|
| 2 | 542 | 1.106 | 0.402 | 0.463 | 0.553 | 1.266 | 0.7795 [0.7797] | 1.023 |
| 3 | 727 | 0.931 | 0.345 | 0.513 | 0.741 | 1.347 | 0.5847 [0.5848] | 1.020 |
| 5 | 875 | 1.009 | 0.379 | 0.491 | 0.647 | 1.292 | 0.4872 [0.4873] | 1.018 |
| 10 | 986 | 0.986 | 0.361 | 0.513 | 0.687 | 1.348 | 0.4332 [0.4332] | 1.017 |
| 50 | 998 | 1.033 | 0.371 | 0.512 | 0.663 | 1.294 | 0.3977 [0.3978] | 1.017 |
| 100 | 998 | 1.256 | 0.391 | 0.491 | 0.606 | 1.477 | 0.3938 [0.3938] | 1.017 |

(k = 4, 6, 7, 8, 9, 12, 15, 20 and 30 behave the same way; see the file.) Consecutive j share data, so these are
not independent samples. The ratio M/(C_k log² d) falls to 1.02 as the log log d correction shrinks.

Direct test of A_k (`data/tblk.txt`): t*(k, i) = max over n ∈ [2^i, 2^{i+1}) of α log p(n) − log Δ_k(n).
For n in [2^19, 10^6] it is 10–17 for every tested k, so t*/log p(n*) ≤ 0.0085, and it shrinks with n.
The model predicts t* ≈ i log 2 − log(k/2) + Gumbel. The residual has mean 0.0–1.0 and sd 0.7–2.3 over blocks i = 8..19.

Comparison with the source: its least-squares fits mix powers of log d. Its Figure 2 suggests growth faster than
log d, "perhaps quadratic or cubic" in log d. Conjecture 5 says exactly quadratic, with the constant C_k.

## 7. Model theorems (proofs)

Model: ξ_n (n ≥ 1) independent, ξ_n uniform on the integers of [X, 2X) with X = p(n). Δ^ξ, M^ξ and K^ξ are
defined as for p(n). Facts for ξ uniform on [X, 2X) with X ≥ 1:
(U) P(Δ_k(ξ) ≤ d) ≤ 3(2d+1)X^{−α}. For d ≥ X this is trivial. For d < X, only bases 0 ≤ m ≤ (3X)^{1/k} matter.
There are at most 3X^{1/k} of them, each covers at most 2d+1 values, and there are X values in all.
(L) For X ≥ X₀(k): P(Δ_k(ξ) ≤ d) ≥ min(1, c_k(2d+1)X^{−α}). If d ≥ k2^{k−1}(2X)^α, every y in [X, 2X) is
within d of a kth power (Lemma 1), so the probability is 1. Otherwise set d′ = min(d, ⌊X^α/2⌋), which is
≥ d/(k2^{k+1}) − 1. The windows [m^k − d′, m^k + d′] around the ≫_k X^{1/k} powers in [1.1X, 1.9X] are disjoint,
because the gaps there are ≥ kX^α > 2d′.
(S) By (F3), #{n : p(n) ∈ [Y, 2Y)} = O(log Y), so Σ_{p(n)≥Y} p(n)^{−β} = O(Y^{−β} log Y) for β ≥ 1/2.

**M1(i).** Σ_n P(Δ_k(ξ_n) ≤ d) ≤ 3(2d+1) Σ_n p(n)^{−α} < ∞. Apply Borel–Cantelli, then intersect over the countably many (k, d). ∎

**M1(ii).** Upper bound: fix A > 1/(αc) and let d_i = 2^i, N_i = ⌈(A log d_i)²⌉. Then
P(M^ξ(d_i) ≥ N_i) ≤ 3(2d_i+1)Σ_{n≥N_i} p(n)^{−α} ≪ d_i^{1−αcA}(log d_i)³, which is summable over i.
M^ξ is nondecreasing in d, so a.s. M^ξ(d) ≤ (A log 2d)² for all large d.
Lower bound: fix 0 < B < 1/(αc) and η > 0 with αcB√(1+η) < 1 − δ. Every n ∈ [(B log d_i)², (1+η)(B log d_i)²]
has p(n)^α ≤ d_i^{1−δ}, so by (L) its hit probability is ≥ min(1, c d_i^δ). That is 1 for large i. So
P(no hit in the window) ≤ exp(−η(B log d_i)²), which is summable. With monotonicity, a.s.
M^ξ(d) ≥ (B log(d/2))² for large d. Let A ↓ 1/(αc) and B ↑ 1/(αc). ∎

**M2 (model version of Conjectures 3/4).** a.s., for every d, K^ξ(d) is finite, and N^ξ_d ≤ (1+ε)log₂ d for all large d.
*Proof.* A witness at exponent k needs m^k ≥ 2^k and X ≥ (m^k − d)/2. For 2^k ≥ 4d + 4 this means X ≥ 2^{k−2}.
By (U) restricted to bases ≥ 2, and (S) with β = 1 − 1/k:
P(k ∈ K^ξ(d)) ≤ 3(2d+1)Σ_{p(n)≥2^{k−2}} p(n)^{−α} ≪ d·k·2^{−k}. The sum over k is finite, so Borel–Cantelli applies.
Over k ≥ (1+ε)log₂ d the sum is ≪ d^{−ε} log d, which is summable over d = 2^i. For d between consecutive powers
of 2, witnesses at k with 2^k ≥ 4d + 4 stay witnesses for the next power of 2. ∎

These theorems show the conjectures are what a random sequence of the same size would do. They are not evidence that p(n) behaves randomly.

## 8. Computations and replay

All in this folder. Compiler: Apple clang with GMP (`/opt/homebrew`). Python:
`python3 -I` (numpy, mpmath).

| Script | Purpose | Log / output |
|---|---|---|
| `pdelta.c` | exact p(n) by Euler's pentagonal recurrence; Δ_k(n) by `mpz_rootrem`; M_k(10^j), M_k(d ≤ 100), counts, block maxima, perfect-power check, sets U_k | `logs/run_n1e6.log` (177 s, 381 MB), `logs/run_union_n1e5.log` (22 s, 65 MB), `data/mk.txt`, `data/checks.txt`, `data/powers.txt` |
| `verify_rademacher.py` | independent check of p(10^5) (and p(10^6)) from Rademacher's series: last 20 digits and log₁₀ | `logs/rademacher_1e5.log`, `logs/rademacher_1e6.log` |
| `check_tables.py` | the source's Tables 1–3 against our data | all of Table 1, 135/135 entries of Table 2, 63/63 of Table 3 match |
| `analyze_mk.py`, `make_table.py` | model test for Conjecture 5 | `data/mk_model_test.txt`, `data/mk_table.txt` |
| `analyze_nd.py` | N_d^{(N)} from U_k, model median | `data/nd_table.txt` (all 14 ranges of Table 4 match) |
| `analyze_tblk.py` | best near-miss per dyadic block (test of A_k) | `data/tblk.txt` |

Integrity checks (`data/checks.txt`): Ramanujan's congruences mod 5, 7 and 11 hold for every n ≤ 10^6;
p(n) is strictly increasing for n ≥ 1; p(1000) is correct; log₁₀ p(10^6) = 1107.1678.
The Rademacher series independently reproduces p(10^5) mod 10^20 = 80158600569421098519 (Lehmer tail bound 0.07,
distance to the nearest integer 3·10^{−6}). It also reproduces p(10^6) mod 10^20 = 15630003467104673818 (K = 1200 terms,
tail bound 0.04, distance 1.4·10^{−6}, 8 min). Both agree with the recurrence.

Replay (about 4 minutes in total, one job at a time):
```
cd .
cc -O2 -I/opt/homebrew/include -o pdelta pdelta.c -L/opt/homebrew/lib -lgmp -lm
S=/tmp/bmot; mkdir -p $S/n1e6 $S/u1e5; PY="python3 -I"
./pdelta 1000000 $S/n1e6 10 0 1000          # M_k data, Sun check to 10^6
./pdelta 100000  $S/u1e5 2 1152 1 62        # U_k for all k <= 1152 (n <= 10^5)
$PY check_tables.py $S/n1e6/mk.txt
$PY analyze_mk.py $S/n1e6 data/mk_model_test.txt && $PY make_table.py data/mk_model_test.txt data/mk_table.txt
$PY analyze_tblk.py $S/n1e6/mk.txt $S/n1e6/logp.txt data/tblk.txt
$PY analyze_nd.py $S/u1e5/union.txt $S/u1e5/logp.txt data/nd_table.txt 60
$PY verify_rademacher.py 100000 400       # and: verify_rademacher.py 1000000 1200 (8 min)
```

## 9. Handoff

* **Goal.** Settle or advance Conjectures 1–4 and the Problem of arXiv:2501.03754.
* **Assumptions.** The definitions as in §0 (m ∈ Z, n ≥ 0, M_k(d) a maximum). Hardy–Ramanujan (F3) is the only
  outside theorem used. The model theorems assume the stated random model, nothing about p(n).
* **Result.** Proved: Conjecture 3 ⟺ Conjecture 4 ⟺ K(d) finite, with L_d = L(d) forced and least
  N_d = 1 + max K(d) (Thm C). Reduction to prime exponents (Thm D). Conditional explicit N_d (Cor D1, D2).
  N_d ≥ ⌊log₂(d+1)⌋ + 2 (Thm E). Truncated Conjecture 4 for n ≤ 10^5 and d < 10^60, which confirms Table 4 (Thm G).
  Conjecture 2(1) ⟺ Sun (Thm F). Unconditional lower bound M_k(d) ≥ (1−o(1))C_k log²d (Thm 5.1). Conjecture 5,
  M_k(d) ~ 3k²(log d)²/(2π²(k−1)²), is equivalent to Δ_k(n) = p(n)^{1−1/k+o(1)} (Thm 5.2), with refined
  Gumbel form 5′ and strong numerical agreement up to d = 10^1000. Model theorems M1, M2.
* **Still open (GAP).** Conjectures 1, 2(1), 2(2) and finiteness of K(d) for every d (even d = 0); Conjecture 5's upper half.
* **Failed attempts.** abc: it constrains only rad p(n), and near-power integers with large radical are typical,
  so no implication. Congruence obstructions: none visible, since p(n) shows no residue avoidance, and for 2d + 1 ≥ Q
  every residue mod Q is within d of 0. The first version of the U_k output was 8 MB at N = 2·10^4, k ≤ 100;
  capping printed components at left end < 10^62 fixed it.
* **Evidence path.** `data/`, `logs/`, this file.
* **Replay command.** §8.
* **Next test.** (1) Extend Theorem G to n ≤ 10^6 for k ≤ 3680; this needs about 4·10^9 root extractions, so split
  it into jobs over k. (2) Test Conjecture 4′ at d up to 10^300 by the same union computation with a larger cap.
  (3) Look for arithmetic structure in p(n) − m^k that could prove Δ_2(n) → ∞ along any explicit residue class
  (Bennett–Siksek-type input gives e = 0 only).


## Remarks after a second check

* R1: hypothesis (L) needs the constant c_k small enough.
* R2: the lower bound in M1(ii) is deterministic; the exponential bound stated there is vacuous.
* R3: the last step of M2 should be run with ε/2.
* R4: the truncated form of Conjecture 4 holds for every truncation N by Theorem A; the content is
  the computed values of N_d, which are lower bounds for the true N_d.
* R5: the abc remark records a failed approach, not a theorem that abc does not imply the statements.
* R6: that N_d is nondecreasing in d is an observed fact, not proved.
