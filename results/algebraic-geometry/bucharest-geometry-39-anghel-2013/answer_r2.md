Not peer reviewed.

Not peer reviewed. Round 2 of GEOMETRY-39; round 1 is in answer.md (with its second check corrections) and is not repeated here.

# GEOMETRY-39, round 2: the boundary family C(c+1, c)

## 0. Summary

**Goal of this round.** Settle C(n, n−1) for n ≥ 7, that is: every globally generated (g.g.) bundle E on P^n with c1 = n−1 and H^0(E*) = H^1(E*) = 0 is A ⊕ P(B), Ω(2) or Ω^{n−2}(n−1). Round 1 reduced the whole conjecture to this family.

**Outcome.** The family is **not settled**. No counterexample was found. Four new partial results are proved below. Two of them rely on the Boij–Söderberg decomposition theorem (Eisenbud–Schreyer), a standard theorem that is not on the list of standard results named for this task. It is cited with its exact statement in §2.

The four results, for n ≥ 3 and 1 ≤ c1 ≤ n−1, E normalized and g.g.:

* **Lemma BS (cost inequality).** Let M be a nonzero graded S-module of finite length, S = k[x_0..x_n], with M_t = 0 for all t ≥ −1. Then Σ_t t·(β_{0,t} − β_{1,t}) ≥ (n−1)·β_0(M). If β_0(M) = 1, equality holds only for M ≅ k(2).
* **Theorem D⁺ (first-row case).** Suppose H^i_*(E) = 0 for 2 ≤ i ≤ n−2 and H^0_*(P(E)) is generated in degrees ≤ 0. Then E ≅ A ⊕ P(B), or c1 = n−1 and E ≅ Ω(2).
  - The special case H^i_*(E) = 0 for all 2 ≤ i ≤ n−1 (Theorem D) needs only Step 3 of round 1.
* **Theorem D⁺′ (last-row case, the dual).** Suppose H^i_*(E) = 0 for 1 ≤ i ≤ n−3 and H^0_*(E) is generated in degrees ≤ 0 (for example, E is 0-regular). Then E ≅ A ⊕ P(B), or c1 = n−1 and E ≅ Ω^{n−2}(n−1).
* **Theorem R2 (rank 2).** For n ≥ 4, every normalized g.g. rank-2 bundle on P^n with c1 ≤ n−1 splits.
  - Corollary: C(n, c) holds for every E with rk E = 2 or rk P(E) = 2.

**Counterexample search.** The search covered bundles E = coker(A → B) and E = ker(B → C), where A, B and C are direct sums of Ω^k(k+1). It ran on P^7 (up to 5 summands per side), P^8 (up to 4) and P^9 (up to 3).
- There were 228 numerical candidates with c1 = n−1 and nonzero window cohomology.
- 222 are excluded by rigorous arguments.
- The other 6 fail exact rank tests at random or special points over F_32003. For 5 of these 6 the test is evidence only (§8).

**What is still open (GAP).**
- (G1) E has only row i = 1 in the window, but H^0_*(P(E)) has a minimal generator in positive degree.
- (G2) The dual of (G1).
- (G3) The window cohomology of E meets a row 2 ≤ i ≤ n−3, or meets both rows 1 and n−2.

## 1. Setting and quantifiers

- The field k is algebraically closed of characteristic 0.
- S = k[x_0..x_n] = H^0_*(O_{P^n}) and m = (x_0, …, x_n).
- "Normalized" means H^0(E*) = H^1(E*) = 0.
- H^i_*(F) = ⊕_t H^i(F(t)).
- For a graded module M: β_{i,t}(M) = dim Tor_i^S(k, M)_t, β_i = Σ_t β_{i,t}, and μ(M) = β_0(M) is the number of minimal generators.

C(n, c) is the statement: for all normalized g.g. E on P^n with c1(E) = c, E is of type (i), (ii) or (iii). The target of this round is C(n, n−1) for all n ≥ 7.

Facts from round 1 used below, for E g.g. on P^n with c1 = c (answer.md, §4):
- (W1) Griffiths: H^q(E(t)) = 0 for q ≥ 1 and t ≥ c−n.
- (W2) For 1 ≤ i ≤ n−2: H^i(E(s)) = 0 unless −c ≤ s ≤ c−n−1. If E is normalized and n ≥ 4, also H^1(E(−c)) = 0.
- (W3) Duality for normalized E and 1 ≤ i ≤ n−2: H^i(E(s)) ≅ H^{n−1−i}(P(E)(−s−n−1))^∨.
- Step 3: if H^i_*(F) = 0 for 1 ≤ i ≤ n−2, then F has a minimal resolution 0 → L_1 → L_0 → F → 0 by split bundles.
- Step 4 and the notation of Step 5:
  - L_0(G) = O^p ⊕ A_G ⊕ C_G, and L_1(G) = A′^∨ ⊕ C′^∨ with A′, C′ from L_0(P(G));
  - Q_1 = coker(C′^∨ → A_G) and Q_2 = coker(C_G^∨ → A′) are g.g.;
  - c1(G) = c1(Q_1) + c1(Q_2);
  - c1(Q_1) ≥ n if C′ ≠ 0, and c1(Q_2) ≥ n if C_G ≠ 0.
- Theorem B: a normalized g.g. E with c1 ≤ n−1 and H^i_*(E) = 0 for 1 ≤ i ≤ n−2 is A ⊕ P(B).

## 2. Cited results

* Kodaira vanishing, Serre duality, Bott's formula (h^0(Ω^p(t)) = C(t+n−p, t)·C(t−1, p) for t > p ≥ 1), Horrocks' splitting criterion, Kleiman–Bertini (char 0) *(cited, standard)*.
* Castelnuovo–Mumford regularity *(cited)*. For M of finite length, reg M = max{t : M_t ≠ 0}, so β_{i,t}(M) = 0 for t > reg M + i.
* **Eagon–Northcott height bound** *(cited)*. The ideal of m×m minors of an m×q matrix has height ≤ q−m+1. Hence a finite-length M with μ(M) = m has β_1(M) ≥ m+n, since Fitt_0(M) is m-primary.
* **Boij–Söderberg decomposition** (Eisenbud–Schreyer, J. AMS 2009) *(cited)*. Let M be a graded Cohen–Macaulay S-module of codimension c, for example any finite-length M, with c = n+1. Then β(M) = Σ_ℓ c_ℓ π(D^ℓ), where:
  - the c_ℓ are positive rationals;
  - the D^ℓ = (D_0 < D_1 < … < D_c) form a chain;
  - every D^ℓ satisfies D_min(M)_i ≤ D^ℓ_i ≤ D_max(M)_i, where D_min(M)_i and D_max(M)_i are the least and largest t with β_{i,t}(M) ≠ 0;
  - π(D) is the pure table with β_{i,D_i} = ∏_{k≠i} |D_k − D_i|^{−1} and no other entries.
* Krull–Schmidt for vector bundles on P^n (Atiyah) *(cited)*.

## 3. Lemma BS (cost inequality)

**Lemma BS.** Let M ≠ 0 be a graded S-module of finite length with M_t = 0 for all t ≥ −1. Put cost(M) := Σ_t t·(β_{0,t}(M) − β_{1,t}(M)). Then:
- cost(M) ≥ (n−1)·β_0(M);
- if β_0(M) = 1 and cost(M) = n−1, then M ≅ k(2).

In words: cost(M) is "sum of (−degree) over minimal relations" minus "sum of (−degree) over minimal generators".

*Proof.* cost is linear in β. By Boij–Söderberg, it suffices to bound cost(π(D))/β_0(π(D)) for each D = D^ℓ.

1. **Degree bounds on D.** Let s_1 := reg M = max{t : M_t ≠ 0} ≤ −2. Then D_i ≤ D_max(M)_i ≤ s_1 + i ≤ i−2. Put x := −D_1 ≥ 1 and y := −D_0 ≥ x+1.
2. **Pure diagram.** Normalize β_0(π(D)) = 1. The Herzog–Kühl formula gives β_1 = ∏_{k=2}^{n+1} (D_k − D_0)/(D_k − D_1). Each factor equals 1 + (y−x)/(D_k + x). Since D_k > D_1, the denominator is positive, and the factor decreases in D_k. With D_k ≤ k−2, the factor is ≥ 1 + δ/(j+x), where j = k−2 ∈ [0, n−1] and δ = y−x ≥ 1.
3. **Bound.** cost(π(D)) = −D_1 β_1 + D_0 ≥ g(δ), where g(δ) := x·Π(δ) − x − δ and Π(δ) := ∏_{j=0}^{n−1} (1 + δ/(j+x)).
   - Π is a polynomial in δ with positive coefficients, so Π′ is increasing on δ ≥ 0.
   - Hence Π′(δ) ≥ Π′(0) = Σ_j 1/(j+x) > 1/x (n ≥ 2), so g′ > 0.
   - At δ = 1 the product telescopes: Π(1) = (n+x)/x, so g(1) = n−1.
   - Therefore cost(π(D)) ≥ n−1. Equality forces δ = 1 and D_k = k−2 for all k ≥ 2.
4. **Summing.** Summing over ℓ gives cost(M) ≥ (n−1)·Σ_ℓ c_ℓ = (n−1)·β_0(M).
5. **Equality for β_0 = 1.** Let M = S/J(d) be cyclic with cost = n−1. Every D^ℓ has D_0 = −d and δ = 1. Since the decomposition has positive coefficients, β_{1,t} ≠ 0 only for t = 1−d, so J is generated by linear forms. M has finite length, so J = m and M = k(d). Then β_{2,2−d} ≠ 0 forces D_2 = 2−d. Since D_2 = 0, this gives d = 2. ∎

*Numerical check.* `r2/bs_cost_check.sing`, log `r2/bs_cost_check.log`. It ran 180 random finite-length modules over F_32003 in 3, 4 and 5 variables, shifted so that the top degree is −2.
- There were no violations.
- All 24 equality cases had length = β_0, that is M ≅ k(2)^m.

## 4. Two lemmas on monads

**Lemma H (Horrocks monad).** Let n ≥ 3 and let E be a bundle with H^i_*(E) = 0 for 2 ≤ i ≤ n−2. Put M := H^1_*(E), m := μ(M), and let M″ := H^1_*(E*). Then E is the cohomology of a monad 0 → A → B → C → 0 of split bundles, where:
- C = ⊕_{j=1}^m O(d_j), and the −d_j are the degrees of a minimal generating set of M;
- A = ⊕_k O(−λ_k), and the −λ_k are the degrees of a minimal generating set of M″;
- B → C is surjective, A → B is a subbundle, and with K := ker(B → C) one has K/A ≅ E;
- M = coker(H^0_*(B) → H^0_*(C)).

*Proof.*
1. **Kill H^1.** Take the universal extension 0 → E → G → C → 0 defined by the minimal generators of M. The connecting map H^0_*(C) → M is onto, so H^1_*(G) = 0. Also H^i_*(G) ≅ H^i_*(E) = 0 for 2 ≤ i ≤ n−2.
2. **Pass to G*.** From 0 → C^∨ → G* → E* → 0 and H^1_*(C^∨) = H^2_*(C^∨) = 0, we get H^1_*(G*) ≅ M″.
3. **Kill H^1 of G*.** Take the universal extension 0 → G* → B′ → ⊕O(λ_k) → 0 defined by the minimal generators of M″. Then:
   - H^1_*(B′) = 0;
   - for 2 ≤ i ≤ n−1, H^i_*(B′) ≅ H^i_*(G*) ≅ H^{n−i}_*(G)^∨ = 0.
4. **B is split.** By Horrocks, B′ splits. Put B = B′^∨ and A = ⊕O(−λ_k). Then 0 → A → B → G → 0, and K = ker(B → G → C) satisfies K/A ≅ E.
5. **The module M.** H^1_*(K) ≅ H^1_*(E) because H^1_*(A) = H^2_*(A) = 0. Since H^1_*(B) = 0, H^1_*(K) = coker(H^0_*(B) → H^0_*(C)). ∎

**Lemma N (normal form of B → C).** In Lemma H, assume moreover M_t = 0 for t ≥ −1, which holds by (W1) when E is g.g. with c1 ≤ n−1. Let N ⊂ F := H^0_*(C) be the image of H^0_*(B). Then:
- after an automorphism of B, B = B_N ⊕ B_0, where B_0 → C is zero;
- B_N = ⊕_{i=1}^{β_1(M)} O(a_i) with all a_i ≥ 1;
- the columns of B_N map to a minimal generating set of N;
- c1(B_N) − c1(C) = cost(M), and K = ker(B_N → C) ⊕ B_0.

*Proof.*
1. **Minimal generators of N have degree ≤ −1.** The generators of F map to minimal generators of M, so N ⊂ mF. M_t = 0 for t ≥ −1 gives N_t = F_t in those degrees. All d_j ≥ 2, so for t ≥ 0, F_t = S_1F_{t−1} = S_1N_{t−1}. Hence N has no minimal generator in degrees ≥ 0.
2. **Choose B_N.** By graded Nakayama, the images of some basis vectors e_i of H^0_*(B), i ∈ I_N, form a minimal generating set of N. These have degrees −a_i ≤ −1. N is a first syzygy module of M for a minimal cover, so |I_N| = β_1(M).
3. **Choose B_0.** For i ∉ I_N, write φ(e_i) = Σ_{j∈I_N} f_{ij}φ(e_j) with homogeneous f_{ij} of degree deg e_i − deg e_j. Replace e_i by e_i − Σ f_{ij}e_j. This is a unipotent automorphism of B, and the new e_i map to 0.
4. **cost(M).** The degrees of the minimal relations are the −a_i, and those of the minimal generators are the −d_j. ∎

## 5. Theorems D⁺, D, D⁺′

**Theorem D⁺.** Let n ≥ 3, and let E be normalized and g.g. on P^n with c1 = c ≤ n−1. Assume:
- H^i_*(E) = 0 for 2 ≤ i ≤ n−2;
- H^0_*(P(E)) has no minimal generator in positive degree.

Then E ≅ A ⊕ P(B) with A, B split, or c = n−1 and E ≅ Ω(2).

*Proof.*
1. **The case M = 0.** If M := H^1_*(E) = 0, Theorem B applies.
2. **Setup for M ≠ 0.** Let m = μ(M) ≥ 1. Use the extension 0 → E → G → C → 0 from Lemma H.
   - G is g.g.: E and C are g.g., and H^1(E) = 0 makes H^0(G) → H^0(C) onto.
   - G is normalized: H^0(C^∨) = H^1(C^∨) = 0, so H^0(G*) ↪ H^0(E*) = 0 and H^1(G*) ↪ H^1(E*) = 0.
   - H^i_*(G) = 0 for 1 ≤ i ≤ n−2.
   - So round-1 Steps 3–5 apply to G, with B = L_0(G) = O^p ⊕ A_G ⊕ C_G and L_1(G) = A′^∨ ⊕ C′^∨.
3. **The hypothesis means C′ = 0.** By Step 4, the summands O(f) of L_1(G)^∨ correspond to the minimal generators of H^1_*(G*) ≅ H^1_*(E*), in degree −f. From 0 → E* → H^0(P(E))⊗O → P(E) → 0 one gets H^1_*(E*) ≅ H^0_*(P(E))/S·H^0(P(E)). So the minimal generators of H^1_*(E*) are the minimal generators of H^0_*(P(E)) in degrees ≠ 0. The hypothesis therefore says that L_1(G)^∨ has no negative summands, that is C′ = 0. Hence Q_1 = A_G.
4. **B_N lies in A_G.** Apply Lemma N to B → C. The summands of B_N have degrees ≥ 1, so as a multiset of degrees they are among the summands of A_G = B_{≥1}. This sub-bundle is invariant under automorphisms of B. So c1(A_G) ≥ c1(B_N).
5. **Count.** c = c1(G) − c1(C) = c1(A_G) + c1(Q_2) − c1(C) ≥ cost(M) + c1(Q_2). Q_2 is g.g., so c1(Q_2) ≥ 0. Lemma BS gives c ≥ (n−1)m.
6. **Equality.** Since c ≤ n−1, we get m = 1, c = n−1, cost(M) = n−1, c1(Q_2) = 0 and c1(A_G) = c1(B_N).
   - By Lemma BS, M ≅ k(2).
   - c1(Q_2) = 0 forces C_G = 0 (else c1(Q_2) ≥ n). Then Q_2 = A′ is split with positive degrees and c1 = 0, so A′ = 0.
   - Hence L_1(G) = 0 and G = O^p ⊕ A_G. Normalization gives p = 0.
   - c1(A_G) = c1(B_N) with B_N ⊂ A_G gives A_G = B_N, the minimal relations of k(2), that is (n+1)O(1).
7. **Conclusion.** E = ker((n+1)O(1) → O(2)), with the n+1 linear forms forming a basis of S_1. This is the twisted Euler sequence, so E ≅ Ω(2). ∎

**Theorem D (special case).** Let n ≥ 3, and let E be normalized and g.g. with c1 ≤ n−1 and H^i_*(E) = 0 for 2 ≤ i ≤ n−1. Then E is split, or c1 = n−1 and E ≅ Ω(2).

*Proof.* The hypothesis gives H^{n−1}_*(E) ≅ H^1_*(E*)^∨ = 0, so H^0_*(P(E)) is generated in degree 0. Apply D⁺.
- A direct proof: Step 3 on E* gives 0 → E → L_0^∨ → L_1^∨ → 0. Lemma N and Lemma BS then give c1(E) = cost(M) + c1(B_0) ≥ (n−1)·μ(M).
- P(B)-summands with B ≠ 0 cannot occur here, because H^{n−1}_*(P(O(b))) ≠ 0. ∎

**Theorem D⁺′.** Let n ≥ 3, and let E be normalized and g.g. with c1 ≤ n−1. Assume:
- H^i_*(E) = 0 for 1 ≤ i ≤ n−3;
- H^0_*(E) has no minimal generator in positive degree (true if E is 0-regular).

Then E ≅ A ⊕ P(B), or c1 = n−1 and E ≅ Ω^{n−2}(n−1).

*Proof.* Let F = P(E). It is normalized and g.g. with the same c1.
- By (W3), H^i_*(F) = 0 for 2 ≤ i ≤ n−2.
- By Lemma 1.8, P(F) ≅ E, so the second hypothesis of D⁺ holds for F.
- D⁺ gives F ≅ A ⊕ P(B) or F ≅ Ω(2). Hence E ≅ P(F) ≅ P(A) ⊕ B or Ω^{n−2}(n−1) (source line 97). ∎

## 6. Theorem R2 (rank 2)

**Theorem R2.** Let n ≥ 4, and let E be a normalized g.g. rank-2 bundle on P^n with c = c1(E) ≤ n−1. Then E ≅ O(a) ⊕ O(b) with a, b ≥ 1.

*Proof.*
1. **The zero locus Y.**
   - A general section has smooth zero locus Y of codimension 2, by Kleiman–Bertini.
   - Y ≠ ∅: otherwise E is an extension of O(c) by O, which splits, and then H^0(E*) ≠ 0.
   - Koszul gives 0 → O → E → I_Y(c) → 0, and ω_Y = O_Y(−e) with e = n+1−c ≥ 2.
2. **Vanishing on Y.** Kodaira gives H^i(O_Y(t)) = 0 for i > 0 and t ≥ 1−e. Serre duality gives H^i(O_Y(t)) = 0 for i < n−2 and t ≤ −1. Since 1−e ≤ −1, H^i(O_Y(t)) = 0 for 0 < i < n−2 and all t.
3. **Vanishing on E.** Hence H^i_*(E) ≅ H^{i−1}_*(O_Y)(c) = 0 for 2 ≤ i ≤ n−2.
4. **The modules.** Let M = H^1_*(E) and suppose m = μ(M) ≥ 1.
   - By (W1), M_t = 0 for t ≥ c−n, and c−n ≤ −1.
   - By normalization, H^1(E(−c)) = H^1(E*) = 0. So every generator degree −d_j satisfies 2 ≤ d_j ≤ c−1.
   - Since E* ≅ E(−c), M″ = H^1_*(E*) = M(−c), with generators in degrees c−d_j.
5. **The monad.** In Lemma H this gives:
   - A = ⊕_j O(c−d_j), of rank m;
   - rk B = 2 + 2m;
   - c1(B) = c1(E) + c1(A) + c1(C) = c + (mc − Σd_j) + Σd_j = (m+1)c.
6. **Normalization.** From 0 → E* → K* → A* → 0 and H^0(E*) = 0 we get H^0(K*) ↪ H^0(A*) = ⊕H^0(O(d_j − c)) = 0. With K = ker(B_N → C) ⊕ B_0 (Lemma N), H^0(B_0^*) = 0, so every summand of B_0 has positive degree and c1(B_0) ≥ 0.
7. **c1 count.** (m+1)c = c1(B) = cost(M) + Σd_j + c1(B_0) ≥ (n−1)m + 2m = (n+1)m, by Lemma BS.
8. **Rank count.** 2m+2 = rk B ≥ β_1(M) ≥ m+n, by Eagon–Northcott. So m ≥ n−2.
9. **Contradiction.** c ≥ (n+1)m/(m+1) ≥ (n+1)(n−2)/(n−1) = n − 2/(n−1) > n−1 for n ≥ 4. This contradicts c ≤ n−1.
10. **Conclusion.** So M = 0. Then H^{n−1}_*(E) ≅ H^1_*(E*)^∨ = M(−c)^∨ = 0 as well, and E splits by Horrocks. ∎

**Corollary R2′.** Let n ≥ 4 and c ≤ n−1, and let E be normalized and g.g. with c1 = c. If rk E = 2 or rk P(E) = h^0(E) − rk E = 2, then E is of type (i). For the second case: P(E) splits by R2, so E ≅ P(P(E)) is P of a split bundle.

*Remark.* Novelty of R2 is unchecked; a result of this kind for g.g. rank-2 bundles may exist in the literature (only local files were consulted). The Kodaira step uses rank 2 essentially: for rank r ≥ 3, the degeneracy locus of r−1 sections is singular in codimension 6, and the zero locus of one section is not linked to E by a short Koszul sequence.

## 7. Status of C(n, n−1), n ≥ 7

**Proved.** C(n, n−1) holds for every E that satisfies at least one of:
- (a) the hypotheses of D⁺;
- (b) the hypotheses of D⁺′;
- (c) rk E = 2;
- (d) rk P(E) = 2.

**GAP (G1).** E has nonzero window cohomology only in row i = 1, and H^0_*(P(E)) has a minimal generator in positive degree (C′ ≠ 0).
- Then Q_1 is non-split with c1(Q_1) ≥ n.
- The identity c = c1(Q_1) + c1(Q_2) − Σd_j holds, and cost(M) ≥ (n−1)m.
- What is missing: a bound c1(Q_1) − Σd_j ≥ cost(M). Equivalently, writing A_G = B_N ⊕ B_0′, the bound c1(B_0′) ≥ c1(C′^∨).
- C′^∨ embeds in K_A = ker(B_N → C) ⊕ B_0′, but no inequality was proved.

**GAP (G2).** The dual of (G1), under P.

**GAP (G3).** H^i(E(s)) ≠ 0 for some 2 ≤ i ≤ n−3, or rows 1 and n−2 are both nonzero.
- For such E, Lemma H does not apply.
- No method of this round controls the middle rows of the window [−(n−1), −2] × [1, n−2].

## 8. Counterexample search (Beilinson-type bundles)

**Shapes.** The search used E = coker(A → B) and E = ker(B → C), where A, B, C are direct sums of Ω^k(k+1), 0 ≤ k ≤ n−1.
- Maps are contractions by Λ^{a−b}W, with the source index strictly above the target index (minimal shapes, disjoint index sets).
- Cokernels are g.g. Both shapes are normalized automatically:
  - (Ω^k(k+1))^* = Ω^{n−k}(n−k) is acyclic;
  - Ω^k(k+1) has H^1 = 0 for k ≤ n−1;
  - for kernels, C contains no O(1).
- By Bott, an injective (resp. surjective) map gives nonzero window groups at:
  - (b, −b−1) for B ∋ Ω^b with 1 ≤ b ≤ n−2;
  - (a−1, −a−1) for A ∋ Ω^a with 2 ≤ a ≤ n−1, in the cokernel case;
  - (c+1, −c−1) for C ∋ Ω^c with 1 ≤ c ≤ n−3, in the kernel case.
- So any such bundle with c1 = n−1, other than Ω(2) and Ω^{n−2}(n−1), is a counterexample if it exists.

**Numerical filters.** c1 = n−1, rank ≥ 1, Hall-type rank conditions, nonzero predicted window, and a connected bipartite component graph. The connectivity filter is needed: a disconnected shape splits off a g.g. summand with c1 = 0, which is trivial, and that contradicts normalization.

**Rigorous exclusions.**
- (R-a) A predicted group violates (W2) or the corners of Theorem B.
- (R-b) H^1(E(t)) ≠ 0 is forced for some t ≥ −1, which contradicts (W1); or h^0(E) ≤ rk E, which contradicts "normalized g.g." (here h^0(E) is computed exactly by Bott).
- (R-c) A rank-1 bundle with nonzero window.
- (R-d) A forced isomorphism. For example, a surjection B_{>t} → C_{≥t} between bundles of equal rank would be an isomorphism of non-isomorphic sums of distinct indecomposables, which Krull–Schmidt forbids.

**Tests at points.** The remaining shapes were tested with random maps over F_32003. The test checks fibre injectivity/surjectivity and global generation at 3 random points and at the special points [ξ] of the degree-1 components.

| space, max summands | candidates | rigorous | random-point failure | survivors |
|---|---|---|---|---|
| P^7, 5 | 73 | 70 | 3 (1 also proved by hand, below) | 0 |
| P^8, 4 | 131 | 128 | 3 | 0 |
| P^9, 3 | 24 | 24 | 0 | 0 |

**Proved by hand.** The P^7 shape ker(Ω^3(4) ⊕ T(−1) → Ω^2(3)) fails at the point [ξ]. There the Ω^3 → Ω^2 contraction vanishes, and Λ^6U (dim 7) cannot map onto Λ^2U (dim 21).

**Evidence only.** The other 5 point-test failures are evidence, not proof. A failure modulo p for random data suggests, but does not prove, that every map of that shape fails in characteristic 0.

**An early false positive.** ker(Ω(2) ⊕ 3Ω^3(4) → 4Ω^2(3)) passed random-point tests. It is Ω(2) ⊕ (c1 = 0 part), which is excluded by the connectivity filter.

Script and log: `r2/omega_search.py`, `r2/omega_search.log`.

## 9. Failed attempts

- **Pure Koszul-strand counting.** For the reduced row-1 case, the Beilinson monad of E(−1) is ⊕ M_{−1−k} ⊗ Ω^k(k), and restriction to linear spaces gives Euler-type identities. These alone do not bound c1: the identities hold with alternating signs, and the 2-step and 3-step numerical solutions had to be killed by hand. Lemma BS replaced this route.
- **Dimension counting in degree −1.** For E = ker(⊕O(a_i) → ⊕O(d_j)), counting dimensions in degree −1 is too weak. It admits, for example, ((n+2)/2)·O(2) → O(3) numerically. Ideal structure (Lemma BS) is needed.
- **Extending R2 to rank 3.** Using the zero locus of one section of a rank-3 bundle gives only a self-duality H^i_* ≅ H^{n−i}_*^∨ for 3 ≤ i ≤ n−3, not vanishing.
- **Bounding C′ in (G1).** Q_1 → C is onto with kernel E_1 and H^1_*(E_1) = M, but E_1 is not known to be g.g., so no positivity of c1(B_0′) − c1(C′^∨) was obtained.

## 10. Handoff

- **Goal:** settle C(n, n−1) for n ≥ 7, or find a counterexample.
- **Assumptions:**
  - characteristic 0;
  - round-1 results (answer.md, upheld by a separate check (not included));
  - source Lemma 1.8;
  - the cited standard results of §2, in particular Boij–Söderberg (Eisenbud–Schreyer), Eagon–Northcott and Krull–Schmidt.
- **Result:**
  - Lemma BS;
  - Theorems D⁺, D, D⁺′ (the one-row cases, under a generation-degree condition);
  - Theorem R2 (rank 2 splits for c1 ≤ n−1, n ≥ 4) and Corollary R2′;
  - the Beilinson-shape search found no counterexample.
  - C(n, n−1) is not settled: GAPs (G1), (G2), (G3) in §7.
- **Failed attempts:** see §9.
- **Evidence:** `r2/bs_cost_check.sing` and `r2/bs_cost_check.log`; `r2/omega_search.py` and `r2/omega_search.log`.
- **Replay:** `sh r2/replay_r2.sh`, a few seconds. It prints "violations: 0" and three summary lines with no 'SURVIVES' key.
- **Next tests:**
  1. (G1): prove c1(B_0′) ≥ c1(C′^∨), using that C′^∨ ⊂ ker(A_G → C) and that P(G) is g.g.; or search for a monad C′^∨ → A_G → C with c1 = n−1, starting from n = 7.
  2. (G3): look for a cost inequality for the full Beilinson monad, using the Boij–Söderberg cone of all modules for the depth-≥3 module H^0_*(E*).
  3. Extend the Beilinson-shape search to monads with three terms, to more summands, and to exact (char 0) degeneracy-locus checks for the heuristic failures.
  4. Have Lemma BS and Theorem R2.


## Corrections after a second check

* **F1 (Theorem D⁺):** the middle term of the monad equals L_0(G) because the extension is built from
  minimal generators, so the resolution used is minimal.
* **F2 (search, connectivity filter):** the stated reason for dropping disconnected shapes ("splits
  off a c1 = 0 summand") is false for 55 shapes on P^7 and 4 on P^9, which have only positive-c1
  components. All of them are still excluded: 52 by the window bound of one component and 7 by the
  known classification for c1 = 5; the exact replacement sentence is in the second check report.
* Theorem R2 uses no classification, so no exceptional bundle can slip through; the Horrocks–Mumford
  bundle is not globally generated at c1 = 5, and any globally generated twist has c1 ≥ 7.
