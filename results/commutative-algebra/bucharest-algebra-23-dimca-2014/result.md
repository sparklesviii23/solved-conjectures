# ALGEBRA-23 — Dimca–Popescu, Conjecture 3.14 (arXiv 1403.5921): result for n ≥ 3

**Answer: the conjecture is false for every n ≥ 3.** The quartic surface

  V : f = x³z + y³w + x²y² + z²w² = 0 in P³

has only isolated singularities (two singular points, each of type J₁₀ = Ẽ₈), τ(V) = 20, ct(V) = 3 and st(V) = 4.
The conjecture predicts st(V) ≥ (n+1)(d−2) − ct(V) = 8 − 3 = 5. Adding fourth powers of new variables gives a
counterexample in every P^n, n ≥ 3. Everything below is checked over Q. This is not peer reviewed.

## 1. Statement and definitions (copied from the source, §1 and §3)

- S = K[x₀,…,x_n], K of characteristic 0. f ∈ S_d defines V ⊂ P^n. J_f = (f₀,…,f_n) with f_i = ∂f/∂x_i. M(f) = S/J_f is the Milnor algebra. I = (J_f : m^∞) is the saturation. "Only isolated singularities" means dim S/J_f = 1.
- H_{M(f)}(t) = G/(1−t) and H_{S/I}(t) = F/(1−t), with G, F ∈ Z[t] (§1, before Lemma 1.1).
- τ(V) is the total Tjurina number, which equals G(1) = F(1) (Lemma 3.1).
- st(V) = min{p : dim M(f)_k = τ(V) for all k ≥ p}. This equals deg G (Lemma 3.1(1)).
- ct(V) = max{q : dim M(f)_k = dim M(f_s)_k for all k ≤ q}, where f_s is any smooth hypersurface of degree d. Also ct(V) = mdr(V) + d − 2 (formula (2)).
- T := (n+1)(d−2). Lemma 3.1(2) gives deg F = T − ct(V).
- **Conjecture 3.14.** "For any projective degree d hypersurface V : f = 0 in P^n having only isolated singularities, one has st(V) = deg G ≥ deg F = (n+1)(d−2) − ct(V)."
- Quantifiers: for all n ≥ 2, all d, all such f. The case n = 2 is a published theorem by others (not checked here). The conjecture asks, for each such V, whether deg G ≥ deg F.

Write Hs_k = dim M(f_s)_k. These are the coefficients of (1+t+…+t^{d−2})^{n+1}. Write SI_k = dim(S/I)_k.

## 2. Counterexample in P³ (Theorem 1)

f = x³z + y³w + x²y² + z²w², with n = 3, d = 4 and T = 8.

| k | 0 | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 |
|---|---|---|---|---|---|---|---|---|---|---|---|
| dim M(f)_k | 1 | 4 | 10 | 16 | **20** | 20 | 20 | 20 | 20 | 20 | 20 |
| dim M(f_s)_k | 1 | 4 | 10 | 16 | 19 | 16 | 10 | 4 | 1 | 0 | 0 |
| dim (S/I)_k | 1 | 4 | 10 | 16 | 19 | 20 | 20 | 20 | 20 | 20 | 20 |

These give τ = 20, ct = 3 (first difference at k = 4), st = 4 = deg G, and deg F = 5 = T − ct.
So deg G = 4 < 5 = deg F. In the source's notation G = 1+3t+6t²+6t³+4t⁴ (Singular `hilb(·,2)`) and F = 1+3t+6t²+6t³+3t⁴+t⁵.

**Proof, by hand.**
- *Torus.* The torus weights (−1, 1, 3, −3) on (x, y, z, w) give f weight 0. Hence −x f_x + y f_y + 3z f_z − 3w f_w = 0, a linear syzygy. There is no constant syzygy, because the four partials are linearly independent. So mdr = 1 and ct = 3.
- *Singular points.* Sing V is invariant under this C*. The four weights are distinct, so the fixed points are the four coordinate points.
  - e_x is a smooth point (∂f/∂z = x³), and so is e_y (∂f/∂w = y³).
  - At e_z (z = 1), complete the square in w. The germ becomes w'² + x³ + x²y² − y⁶/4. This is quasi-homogeneous with weights (1/3, 1/6, 1/2). The binary cubic X³ + X²Y − Y³/4 (X = x, Y = y²) has discriminant −11/16 ≠ 0. So the germ is J₁₀ with μ = τ = 2·5·1 = 10.
  - At e_w the germ is the same after x ↔ y.
  - Every orbit closure through a non-fixed singular point would be a curve of singular points ending at e_z or e_w. Both are isolated singular points, so no such curve exists. Hence Sing V = {e_z, e_w} and τ(V) = 20.
- *The row dim M(f)_k* comes from exact linear algebra over Q for k ≤ 10. Lemma 1.3 of the source gives deg G ≤ T+1 = 9, so the values for k ≥ 9 are certified by the finite check.

**Independent checks** (folder `special/cex/`):
- (a) `exact_rank.py` computes ranks of span{x^β f_i} over Q, with no Gröbner bases: `exact_P3.log`.
- (b) Singular, char 0: std, Hilbert series, `minAssGTZ` of the saturation (exactly the two points), and local τ = 10 + 10. It also computes SI_k by evaluating forms on the two affine Tjurina algebras, and the result equals HF(S/sat): `verify.log`.
- (c) The same numbers hold mod 32003.
- (d) The variants a·x²y² + b·xyzw (a,b) = (1,0), (0,1), (2,1), (1,1), (1,2), (1,3), (1,−2), and the random-coefficient torus and unipotent examples, all give the same violation: `q4.out`, `q1.sing`.

## 3. Every n ≥ 3 (Theorem 2)

**Proposition (Thom–Sebastiani).** Let g ∈ K[x₀..x_m] have only isolated singularities. Let h ∈ K[u₁..u_k] be of the same degree d with J_h m-primary (for example h = Σu_i^d). Put f = g + h in P^{m+k}. Then f has only isolated singularities and τ(f) = τ(g)(d−1)^k. Moreover st(f) − (T_f − ct(f)) = st(g) − (T_g − ct(g)).

*Proof.*
- M(f) = M(g) ⊗_K M(h) as graded algebras, because the variables are disjoint. So H_{M(f)} = H_{M(g)}·E and G_f = G_g·E, with E = (1+…+t^{d−2})^k. Also Hs_f = Hs_g·E.
- Hence deg G_f = deg G_g + k(d−2), and T_f = T_g + k(d−2).
- H_{M(f)} − Hs_f = (H_{M(g)} − Hs_g)·E. The first factor has nonnegative coefficients and lowest term at degree ct(g)+1 (Lemma A below). E has constant term 1. So ct(f) = ct(g).
- V(J_f) = V(J_g) × {0}. ∎

Applying this to the quartic of §2 gives the family

  f_n = x₀³x₂ + x₁³x₃ + x₀²x₁² + x₂²x₃² + x₄⁴ + … + x_n⁴ in P^n, n ≥ 3.

It has τ = 20·3^{n−3}, ct = 3, st = 2n − 2 and T − ct = 2n − 1, so the conjecture fails by exactly 1. This was checked directly as well:
- P⁴: exact linear algebra (`exact_P4.log`: dims 1,5,15,30,46,56,60,60,…; st = 6, T−ct = 7).
- P⁴ and P⁵: Singular over Q (`q2.out`: τ = 60 and 180).

A P⁴ counterexample that is not of Thom–Sebastiani type is also confirmed over Q. It is invariant under the unipotent group of the derivation x∂_y + y∂_z, with τ = 59, ct = 3, st = 6 and T−ct = 7 (`nilP4_q.out`).

## 4. Partial positive results (proved)

**Lemma A** (a rewriting of source Theorem 1.4). For all k: dim M(f)_k = Hs_k + τ − SI_{T−k}, with SI_j = 0 for j < 0.

*Proof.* Theorem 1.4 gives G = (1−t^{d−1})(1+…+t^{d−2})^n + t^{T+1}F(1/t), because Σd_i − n = T+1. Divide by 1−t and read off the coefficient of t^k. ∎

This identity, and the self-duality N_k = N_{T−k} of N = I/J_f, held in all 3,288 tested cases (`lemma=1 dual=1` in every `.chk`).

**Corollary B** (criterion). Let c = ct(V) and r = deg F = T − c. Then

  st(V) < T − ct(V)  ⟺  SI_j = Hs_j for all 0 ≤ j ≤ c+1.

*Proof.* By Lemma A, the violation is the condition M_k = τ for all k ≥ r−1. That is the same as SI_{T−k} = Hs_k = Hs_{T−k} for all k ≥ r−1. ∎

**Proposition C** (necessary conditions, d ≥ 3). If st < T − ct, then:
- (i) d − 1 ≤ ct ≤ (T−2)/2, which is equivalent to 1 ≤ mdr ≤ ((n−1)(d−2) − 2)/2;
- (ii) τ ≥ Hs_{ct+1} + T − 2ct − 1.

*Proof.*
- h = ΔSI is the h-vector of the Artinian reduction S/(I,l). By Macaulay it has no internal zeros, so h_j > 0 for 0 ≤ j ≤ r.
- P_j := ΔHs_j is > 0 for j ≤ ⌊T/2⌋, = 0 at j = (T+1)/2, and < 0 above.
- If r ≤ c+1, then the equalities h_j = P_j for j ≤ c+1 contradict these signs. So r ≥ c+2, which gives the upper bound in (i).
- Cones (mdr = 0) have I = J = (f₁..f_n), so SI_{d−1} = Hs_{d−1}+1 ≠ Hs_{d−1}. This gives the lower bound in (i).
- (ii) follows from h_j ≥ 1 on c+2..r. ∎

**Consequences:**
- The conjecture holds whenever ct(V) ≥ (T−1)/2.
- It holds for all cubic surfaces and all cubic threefolds: (i) would need n ≥ 5 when d = 3.
- For quartic surfaces it fails exactly when mdr = 1 and SI starts 1,4,10,16,19. Then τ ∈ {20, 21, 22}, because h = (1,3,6,6,3,h₅) and Macaulay gives h₅ ≤ 3.
- Every quartic counterexample found had τ = 20.

## 5. Special hypersurfaces tested (char 0, `special/b1_q.chk`; identical mod 32003)

The last column is st − (T − ct). It is ≥ 0 in every row, so there is no violation.

| name | n | d | τ | ct | st | T−ct | margin |
|---|---|---|---|---|---|---|---|
| Cayley cubic 4A₁ | 3 | 3 | 4 | 3 | 3 | 1 | 2 |
| cubic 3A₂ (xyz=w³) | 3 | 3 | 6 | 2 | 2 | 2 | 0 |
| cubic E₆ | 3 | 3 | 6 | 2 | 2 | 2 | 0 |
| cubic wx²+xz²+y³−yz² | 3 | 3 | 4 | 3 | 3 | 1 | 2 |
| Kummer 16A₁ (μ²=2; μ²=4) | 3 | 4 | 16 | 5 | 5 | 3 | 2 |
| x⁴+y⁴+z⁴+w⁴−4xyzw, 16A₁ | 3 | 4 | 16 | 5 | 5 | 3 | 2 |
| Chmutov T₃ sum, 3A₁ | 3 | 3 | 3 | 3 | 4 | 1 | 3 |
| Chmutov T₄ sum, 12A₁ / 8A₁ | 3 | 4 | 12 / 8 | 5 | 7 | 3 | 4 |
| Chmutov T₅ sum, 24A₁ | 3 | 5 | 24 | 8 | 10 | 4 | 6 |
| Chmutov T₆ sum, 54A₁ / 36A₁ | 3 | 6 | 54 / 36 | 10 / 11 | 13 | 6 / 5 | 7 / 8 |
| Barth sextic 65A₁ (over Q(√5)) | 3 | 6 | 65 | 10 | 11 | 6 | 5 |
| x^{d−1}w+y^d+z^d, d=3..6 | 3 | 3–6 | 4,18,48,100 | d−1 | 4,7,10,13 | 2,5,8,11 | 2 |
| Brieskorn-type germs (234, 235, 233, 225, 244, 345, 236, 245) | 3 | 4–6 | 4–24 | 4–11 | 8–16 | 2–6 | 4–11 |
| D-type germs | 3 | 4, 5 | 4, 5 | 6, 10 | 8, 12 | 2 | 6, 10 |
| Thom–Sebastiani x^d+y^d+h(z,w) (12 cases) | 3 | 3–6 | 4–100 | 2–8 | 4–16 | 2–11 | 2–8 |
| cones x⁴+y⁴+z⁴, quintic cone | 3 | 4, 5 | 27, 64 | 2, 3 | 6, 9 | 6, 9 | 0 |
| Segre cubic 10A₁ | 4 | 3 | 10 | 3 | 2 | 2 | 0 |
| Burkhardt quartic 45A₁ | 4 | 4 | 45 | 6 | 6 | 4 | 2 |
| x⁴+y⁴+z⁴+w³u; x³u+y⁴+z⁴+w⁴ | 4 | 4 | 54 | 3 | 9 | 7 | 2 |
| Chmutov cubic fourfold | 5 | 3 | 10 | 4 | 6 | 2 | 4 |
| Cayley + u³ + v³ | 5 | 3 | 16 | 3 | 5 | 3 | 2 |

The classical nodal surfaces satisfy the conjecture with room to spare. The failures come from C*- or unipotent-invariant quartics with mdr = 1.

Searches are in `special/search_summary.log`. Screening was mod 32003. Representatives of each violating family (torus P³, unipotent P³, unipotent P⁴, Thom–Sebastiani P⁴ and P⁵) were re-checked over Q.
- Torus and unipotent families (`gen_sym.py`, `gen_tor.py`, `gen_qh.py`): about 3,240 hypersurfaces with isolated singularities in P³ (d = 3–7), P⁴ (d = 3–5) and P⁵ (d = 3).
- 148 violations: 125 in P³ (all d = 4, τ = 20) and 23 in P⁴ (d = 4, τ = 59 or 60).
- No violation for d ≥ 5 in P³, or in P⁵ with d = 3.
- Observation (mod p only): equality st = T − ct often occurs with N ≠ 0 (for example a d = 5 unipotent case with N₆ = 1). So "equality ⇔ J_f saturated" does not carry over from n = 2.

## 6. What remains open (GAPS)

- **GAP 1.** Is there a counterexample in P³ of every degree d ≥ 5? The window of Proposition C, 1 ≤ mdr ≤ d−3, is nonempty, but none was found. The Thom–Sebastiani step only raises n, never d.
- **GAP 2.** Cubics in P^n for n ≥ 5. Proposition C allows violations there, and none was found for n = 5.
- **GAP 3.** Lemma A relies on source Theorem 1.4 (proved in the source; I did not re-derive it here). It is cross-checked in every computed case. The counterexample itself does not depend on Lemma A: it uses only M(f) and τ.
- The n = 2 theorem by others was not checked here. Proposition C alone does not reprove it, because the du Plessis–Wall bound does not exclude (ii). So the extra rank-2 bundle structure is used for n = 2, and this structure is missing for n ≥ 3.

## 7. Replay

`zsh special/replay.sh` takes about 30 s. It writes `special/replay.log`, `special/cex/verify.log`, `special/cex/exact_P3.log` and `special/cex/exact_P4.log`.

## Handoff

- **Goal:** prove or disprove Conjecture 3.14 of arXiv 1403.5921 for n ≥ 3.
- **Assumptions:** char 0. The definitions are exactly those of §1 above. The source's Lemma 1.3 (deg G ≤ T+1) is used to make the finite check complete.
- **Result:** disproved for every n ≥ 3 by the family f_n of §3. The base case is f = x³z + y³w + x²y² + z²w² (two J₁₀ points, τ = 20, ct = 3, st = 4 < 5). Proved partial results: Corollary B and Proposition C. The conjecture holds for cubic surfaces and cubic threefolds, and whenever ct ≥ (T−1)/2.
- **Failed attempts:**
  - 1492 random cases (earlier run) and the classical nodal and high-Milnor list (§5) gave no violation.
  - Full-support torus families for d ≥ 5 and quasi-homogeneous targeted weights (`gen_qh.py`) gave only equality.
- **Evidence:** `special/cex/` (verify.log, exact_P3.log, exact_P4.log, q2.out, q4.out, nilP4_q.out) and `special/*.chk`.
- **Replay command:** `zsh special/replay.sh`.
- **Next test:**
  - P³ quintics with mdr = 2 and τ ≥ 45 (GAP 1). These are the boundary case c = T/2 − 1 of Proposition C.
  - Cubic fourfolds (n = 5) with a linear vector field and τ ≥ Hs₃ + 1 = 21 (GAP 2).


## Correction after a second check

* Proposition C(i): the proof omits the case T odd, r = c − 1. In that case the contradiction comes at
  j = (T + 3)/2; the statement of Proposition C(i) is unchanged.
