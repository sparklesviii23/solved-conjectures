Not peer reviewed.

# GEOMETRY-39: Conjecture 0.3 of Anghel–Coandă–Manolache (arXiv 1305.3464)

Status of this note: new partial results with full proofs. Not peer reviewed. No literature search was made beyond the local files, so the results have not been checked against later papers.

## 1. Statement (copied from the source, line 213)

> Conjecture 0.3. Let E be a globally generated vector bundle on P^n, n ≥ 2, with 1 ≤ c1 ≤ n − 1, such that H^i(E*) = 0, i = 0, 1. Then one of the following holds:
> (i) E ≃ A ⊕ P(B), where A and B are direct sums of line bundles on P^n, with c1(A) + c1(B) ≤ n − 1, and such that H^0(A*) = 0, H^0(B*) = 0;
> (ii) n ≥ 3 and E ≃ Ω_P(2);
> (iii) n ≥ 4 and E ≃ Ω_P^{n−2}(n − 1).

The text layer prints (iii) as "Ω_{P^{n−2}}(n−1)". The superscript was read as a subscript. The intended bundle is Ω^{n−2}_{P^n}(n−1) ≅ Λ²(T(−1)). It has c1 = n−1, and the source (line 97) gives P(Ω^i(i+1)) ≅ Ω^{n−i−1}(n−i), so (iii) = P(ii).

**Definition of P(E)** (source, line 80). For a g.g. bundle E, P(E) is the dual of the kernel of the evaluation map:
0 → P(E)* → H^0(E)⊗O → E → 0.
P(E) is g.g., with c1(P(E)) = c1 and H^i(P(E)*) = 0 for i = 0, 1. If E is normalized, P(P(E)) ≅ E (Lemma 1.8). In particular P(O(1)) = T(−1).

**Terms and quantifiers.**
- The field is algebraically closed of characteristic 0.
- "Normalized" means H^0(E*) = H^1(E*) = 0.
- C(n,c) is the statement "every normalized g.g. E on P^n with c1 = c is of type (i), (ii) or (iii)".
- The conjecture says: C(n,c) holds for all n ≥ 2 and 1 ≤ c ≤ n−1.

**Known before this note** (README and source): C(n,c) holds for c ≤ 3 (Theorem 0.1) and c = 4 (Theorem 0.2) for all n. It holds for c = 5 by arXiv 2002.07167. So the conjecture holds for n ≤ 6, and the open cases are c ≥ 6 with n ≥ c+1.

## 2. Methods of the source used here

- (0.1): r−1 general sections give 0 → (r−1)O → E → I_Y(c1) → 0. Here Y is locally CM of codimension 2 and degree c2, nonsingular in codimension ≤ 5. Y is reduced and irreducible for n ≥ 4.
- Lemma 1.2 / 1.3: every g.g. E is G ⊕ tO, with 0 → sO → F → G → 0 and F normalized. The bundles F and G are unique, t = h^0(E*) and s = h^1(E*). Also H^i_*(E) ≅ H^i_*(F) for 1 ≤ i ≤ n−2, and H^1(E*(l)) ≅ H^1(F*(l)) for l ≤ −1.
- Lemma 1.8 (P is an involution on normalized bundles; P(E) ≅ P(F)) and Lemma 1.11 (restricting P(E) to a linear subspace).
- Lemmas 1.14 and 1.16–1.19: lifting resolutions from a hyperplane, and extension results. Lemma 1.18: if the normalized F of E_H is A ⊕ P(B), then E ≅ Â ⊕ P(B̂).
- Section 2: small c2 (Props 2.2–2.4) and complete-intersection Y (Lemma 2.1).
- Sections 3–7: classification on P^2 and P^3, then deciding which bundles extend to P^n.

## 3. Results

Theorem A is the main result: the conjecture holds when 2c1 ≤ n. Theorem B rewrites the remaining cases as a cohomology-vanishing statement. Theorem C reduces each c1 to the single dimension n = c1+1.

### Theorem A
(1) **Vanishing window.** Let E be g.g. on P^n (no normalization needed) and let 1 ≤ i ≤ n−2. Then H^i(E(s)) = 0 unless −c1 ≤ s ≤ c1−n−1.

(2) For n ≥ 3 and 1 ≤ c1 ≤ n/2, Conjecture 0.3 holds. More precisely, every normalized g.g. E is A ⊕ P(B) with c1(A)+c1(B) = c1.

(3) For n ≥ 3 and 2c1 ≤ n, every g.g. bundle of rank r ≤ n−1 (normalized or not) is a direct sum of line bundles.

New range: C(n,c) for every c ≥ 6 and n ≥ 2c. For example (12,6), (14,7), and so on.

### Theorem B (reformulation)
Let n ≥ 3, c1 ≤ n−1, and let E be normalized and g.g. Then:

E ≅ A ⊕ P(B) ⟺ H^i(E(s)) = 0 for all 1 ≤ i ≤ n−2 and all s in the window [−c1, c1−n−1].

There is also a duality H^i(E(s)) ≅ H^{n−1−i}(P(E)(−s−n−1))^∨ for 1 ≤ i ≤ n−2. For n ≥ 4, H^1(E(−c1)) = 0 and H^{n−2}(E(c1−n−1)) = 0.

The exceptions sit in corners of the window (computed by BWB for n = 4..8):
- Ω(2) has nonzero intermediate cohomology only at (i,s) = (1,−2).
- Ω^{n−2}(n−1) has it only at (n−2, 1−n).

### Theorem C (stabilization)
For n ≥ 4 and 1 ≤ c ≤ n−1, C(n,c) implies C(n+1,c).

Corollary. Combine Theorems A and C with the known cases c ≤ 5. Then Conjecture 0.3 is equivalent to the boundary family C(c+1, c) for c ≥ 6 (c1 = n−1 on P^n, n ≥ 7). Each C(c+1,c) alone implies C(n,c) for all n ≥ c+1. The first open case is P^7 with c1 = 6.

## 4. Proofs

Facts cited without proof:
- Kodaira vanishing *(cited)*.
- Serre duality and Serre vanishing *(cited)*.
- Horrocks' criterion: a bundle with H^i_* = 0 for 1 ≤ i ≤ n−1 splits; a bundle whose restriction to a hyperplane splits itself splits (n ≥ 3) *(cited)*.
- Evans–Griffith: a rank-r bundle on P^n with H^i_* = 0 for 1 ≤ i ≤ r−1 splits, in characteristic 0 *(cited)*.
- Bott's formula *(cited)*.
- The source Lemmas 1.2, 1.3, 1.8, 1.11, 1.17, 1.18 *(cited, source)*.

**Step 1 (Griffiths-type vanishing).** Let F be g.g. on P^n with c1(F) = c. Then H^q(F(t)) = 0 for all q ≥ 1 and t ≥ c−n.

Proof:
1. Let π: X = P(F) → P^n be the projective bundle of rank-1 quotients, r = rk F, and ξ = O_X(1). Then ξ is g.g., hence nef.
2. ω_X = ξ^{−r} ⊗ π*(ω ⊗ det F).
3. For l ≥ 1, ξ^{r+1} ⊗ π*O(l) is ample, because it is an ample class plus a nef class: (1/m)(ξ + mπ*O(l)) + (r+1−1/m)ξ.
4. Kodaira vanishing gives 0 = H^q(X, ω_X ⊗ ξ^{r+1} ⊗ π*O(l)) for q > 0.
5. π_* sends ω_X ⊗ ξ^{r+1} ⊗ π*O(l) to F(c−n−1+l), and its higher direct images vanish.
6. So H^q(F(c−n−1+l)) = 0 for q > 0 and l ≥ 1. ∎

**Step 2 (window, Theorem A(1)).** Let N = h^0(E). Dualize the defining sequence to get 0 → E* → N·O → P(E) → 0.
1. For 1 ≤ q ≤ n−2, the twists H^q(O(t)) and H^{q+1}(O(t)) vanish, so H^q(P(E)(t)) ≅ H^{q+1}(E*(t)).
2. Serre duality gives H^{q+1}(E*(t)) ≅ H^{n−1−q}(E(−t−n−1))^∨.
3. Apply Step 1 to P(E), which is g.g. with c1 = c1(E). This gives H^i(E(s)) = 0 for 1 ≤ i ≤ n−2 and s ≤ −c1−1.
4. Step 1 applied to E gives H^i(E(s)) = 0 for s ≥ c1−n.
5. Steps 1–4 prove (1), and the duality in Theorem B. If 2c1 ≤ n the window is empty: H^i_*(E) = 0 = H^i_*(P(E)) for 1 ≤ i ≤ n−2. ∎

A(3) follows at once from Evans–Griffith, since r−1 ≤ n−2.

**Step 3 (resolution of length 1).** Let n ≥ 3 and H^i_*(E) = 0 for 1 ≤ i ≤ n−2.
1. Let L_0 → E be the sheafified minimal generators of M = H^0_*(E), and K the kernel.
2. H^1_*(K) = coker(H^0_*(L_0) → M) = 0.
3. H^i_*(K) ≅ H^{i−1}_*(E) = 0 for 2 ≤ i ≤ n−1.
4. So K = L_1 splits by Horrocks.
5. The resulting 0 → L_1 → L_0 → E → 0 is the sheafified minimal free resolution of M, so the matrix entries lie in the maximal ideal m.

**Step 4 (duality of resolutions).** Assume E is normalized and Step 3 applies. Then

L_1(E)^∨ ≅ L_0(P(E))^{≠0},

where ^{≠0} deletes the O-summands.

Proof:
1. Dualizing gives H^1_*(E*) = coker(H^0_*(L_0^∨) → H^0_*(L_1^∨)). The entries lie in m.
2. So H^1_*(E*) has one minimal generator in degree −f for each summand O(f) of L_1^∨.
3. The sequence 0 → E* → H^0(E)^*⊗O → P(E) → 0, with H^0(E)^* = H^0(P(E)), gives H^1_*(E*) ≅ M'/S·M'_0, where M' = H^0_*(P(E)).
4. The minimal generators of M'/S·M'_0 are those of M' in degrees ≠ 0.
5. Steps 1–4 match the summands of L_1^∨ with those of L_0(P(E)) other than O. ∎

**Step 5 (Theorem B "⇐", hence A(2)).** By Step 2, P(E) also satisfies Step 3, and Lemma 1.8 gives P(P(E)) ≅ E.

Notation:
- L_0(E) = O^p ⊕ A ⊕ C, with A = ⊕O(b), b ≥ 1, and C = ⊕O(−c), c ≥ 1.
- L_0(P(E)) = O^{p'} ⊕ A' ⊕ C', with the same sign conventions.
- By Step 4, L_1(E) = A'^∨ ⊕ C'^∨ and L_1(P(E)) = A^∨ ⊕ C^∨.

Proof:
1. **Degrees.** Minimality means a component O(c') → O(x) is nonzero only if x ≥ c'+1 ≥ 2. So C'^∨ maps into A. This map is fibrewise injective, because φ: L_1 → L_0 is fibrewise injective and its other components are 0.
2. **The quotient Q_1.** Let Q_1 = coker(C'^∨ → A). Then Q_1 and Q_1(−1) are g.g., as quotients of ⊕O(b) and ⊕O(b−1).
3. **Q_1 has the window vanishing.** H^i_*(Q_1) = 0 for 1 ≤ i ≤ n−2, from 0 → C'^∨ → A → Q_1 → 0.
4. **Q_1 does not split if C' ≠ 0.** A splitting would give a left inverse of C'^∨ → A. Its diagonal entries would have negative degree, so they would be 0, which is impossible.
5. **Rank and c1 of Q_1.** By Evans–Griffith, rk Q_1 ≥ n. So c1(Q_1) = c1(Q_1(−1)) + rk Q_1 ≥ n.
6. **Q_2.** In the same way, Q_2 = coker(C^∨ → A') is g.g., so c1(Q_2) ≥ 0. If C ≠ 0, then c1(Q_2) ≥ n.
7. **c1 count.** From the resolution, c1(E) = (Σb − Σc') + (Σb' − Σc) = c1(Q_1) + c1(Q_2).
8. **So C = C' = 0.** Since c1 ≤ n−1, Steps 5–7 force C = C' = 0.
9. **Splitting E.** Now 0 → E* → O^p ⊕ A^∨ → A' → 0, and H^0 gives k^p ≅ H^0(A').
   - So O^p → A' is the evaluation map ev_{A'}.
   - Each map O(−b) → A' factors through ev, because H^0(A')⊗S_b → H^0(A'(b)) is onto.
   - An automorphism of O^p ⊕ A^∨ removes the A^∨-component.
   - So E* ≅ P(A')* ⊕ A^∨, that is, E ≅ A ⊕ P(A').
10. **"⇒".** For E = A ⊕ P(B), H^i_* = 0 for 1 ≤ i ≤ n−2, using 0 → B^∨ → H^0(B)^*⊗O → P(B) → 0.
11. **The two vanishings for n ≥ 4.** H^1(E(−c1)) = H^1(I_Y) = 0, since Y is connected for n ≥ 4. The other vanishing follows by duality, applied to the Y of P(E). ∎

**Step 6 (Theorem C).** Let E be normalized and g.g. on P^{n+1} with c1 = c ≤ n−1, and let H ≅ P^n be a hyperplane. By Lemma 1.2, E_H ≅ G ⊕ tO, with 0 → sO → F → G → 0. Here F is normalized and c1(F) = c. By C(n,c), F has one of the three forms below.

- **(a) F = A ⊕ P(B).** Lemma 1.18 gives E ≅ Â ⊕ P(B̂).

- **(b) F = Ω_H(2), so c = n−1.**
  1. **t = 0.** By Lemma 1.3, H^1(E_H*(l)) ≅ H^1(T_H(l−2)) for l ≤ −1, and these groups vanish by Bott (n ≥ 3). Then Lemma 1.17(a) gives t = 0.
  2. **s = 0.** H^{n−2}_*(Ω_H) = 0 by Bott (n ≥ 4). Then Lemma 1.17(b) on P^{n+1} gives s = 0.
  3. **So E_H ≅ Ω_{P^n}(2).**
  4. **H^2_*(E) = 0.** We have H^2_*(E_H) = 0, and H^1(E_H(l)) ≠ 0 only at l = −2. The restriction sequences, together with Serre vanishing on both sides, give H^2_*(E) = 0.
  5. **Lifting the Euler class.** By step 4, H^1(E(−2)) maps onto H^1(Ω_H) = k. Lift the Euler class to an extension 0 → E → F' → O(2) → 0.
  6. **F' splits.** F'_H ≅ (n+1)O_H(1), so F' ≅ (n+1)O(1).
  7. **Contradiction.** The map F' → O(2) is given by n+1 linear forms on P^{n+1}. These have a common zero, so the map is not surjective.

- **(c) F = Ω^{n−2}_H(n−1).**
  1. By Lemma 1.11, P(E)|_H has the same shape, with s', t'.
  2. By Lemma 1.8(b), P(E_H) ≅ P(F) = Ω_H(2).
  3. By uniqueness in Lemma 1.2, the normalized bundle attached to P(E)|_H is Ω_H(2).
  4. P(E) is normalized and g.g. with c1 = n−1, so case (b) applied to P(E) gives a contradiction. ∎

## 5. Counterexample search (no counterexample found)

| bundle on P^n | c1 | normalized? | conclusion |
|---|---|---|---|
| O(a), 1 ≤ a ≤ n−1 | a | yes | (i) |
| P(O(a)) (T(−1) for a = 1) | a | yes (Lemma 1.8) | (i) |
| Ω^p(p+1), 1 ≤ p ≤ n−1 | C(n−1,p) | yes | c1 ≤ n−1 only for p = 1 (ii), p = n−2 (iii), p = n−1 (T(−1)) |
| Ω^p(p+k), p ≥ 1, k ≥ 2 | ≥ n | n/a | out of range |
| S_λ(T(−1))⊗O(t), n = 3..10, λ_1 ≤ 4, 0 ≤ t ≤ 10 (BWB; 21956 g.g. bundles) | computed | computed | 67 normalized in range, all O(a), T(−1), Ω(2) or Λ²T(−1); window of A(1) never violated |
| Null-correlation N(1), n odd | n−1 | no, h^1(N(−1)) ≠ 0 | normalized model Ω(2) (ii) |
| Steiner coker(O(−1)^k → O^{n+k}) (incl. Schwarzenberger) | k | no, h^1(E*) = n(k−1) | P(E) = kO(1), model kT(−1) (i) |
| K = ker((n+2)O(1) → 2O(2)), general | n−2 | yes | not g.g.: H^1(K(−1)) has dim ≥ n, but A(1) forces 0 |
| Tango and Trautmann–Vetter bundles | n−1 | no | the source says they are quotients of (ii)/(iii); **GAP**: not recomputed here |

## 6. Open steps (GAPs)
- **GAP 1 (main):** the boundary cases C(c+1,c) for c ≥ 6. By Theorems B and C, the whole conjecture reduces to these cases. Equivalently: for normalized g.g. E on P^n with c1 = n−1 that is not Ω(2) or Ω^{n−2}(n−1), show H^i(E(s)) = 0 for 1 ≤ i ≤ n−2 and −(n−1) ≤ s ≤ −2.
- **GAP 2:** the range n/2 < c1 ≤ n−2 is reduced to GAP 1 by Theorem C, but it is not proved independently.
- Literature novelty is unchecked (only local files were used).

## 7. Handoff
- **Goal:** prove Conjecture 0.3 in a new range, or find a counterexample.
- **Assumptions:** characteristic 0; the source lemmas 1.2, 1.3, 1.8, 1.11, 1.17, 1.18 as stated; the standard results cited in §4.
- **Result:**
  - Theorem A: the conjecture holds whenever 2c1 ≤ n. Also, g.g. bundles of rank < n with 2c1 ≤ n split.
  - Theorem B: the conjecture is equivalent to vanishing of intermediate cohomology in the window.
  - Theorem C: C(n,c) ⇒ C(n+1,c) for n ≥ 4.
  - Together with known cases, the conjecture reduces to c1 = n−1 on P^n for n ≥ 7.
- **Failed attempts:**
  - Regularity: P(E) is 0-regular only if H^0(E(−2)) = 0. This fails for A ∋ O(b), b ≥ 2, so the structure argument of Step 5 was used instead.
  - Rank-2 boundary via Fano index: Y has index n+1−c1 = 2, which is too weak to classify.
  - Barth–Lefschetz for H^j(O_Y): Y is singular in codimension 6 for n ≥ 6, so it does not apply directly.
- **Evidence:** `bwb_search.py`, `bwb_out.txt` in this folder.
- **Replay:** `python3 bwb_search.py 10 4 10` (about 15 s). It prints "vanishing-window violations: 0" and "not in (i)-(iii): 0".
- **Next tests:**
  1. On the boundary c1 = n−1, try to kill H^i(E(s)) for 2 ≤ i ≤ n−3 using (0.1). This would need H^{i−1}(O_Y(c1+s)) = 0, for example a Barth-type theorem for the degeneracy locus Y, or a reduction to rank 2 via reflexive sheaves.
  2. Try a k-ampleness (Sommese) refinement of Step 1 to narrow the window.
  3. Check the novelty of Theorem A against arXiv 2002.07167 and later work.


## Corrections after a second check

* Theorem A(1), Step 1.3: the bundle to which the vanishing theorem is applied is ample
  (ξ ⊗ π*O(1) is ample and ξ^r is nef), so Step 1 is Griffiths vanishing; the sentence with "1/m"
  is to be read in this way.
* Step 5.4 (entries of the left inverse) and Step 5.11 (the case r ≥ 2 with Y empty): wording fixes
  as in the second check report.
* Reduction: the cited classifications for c1 ≤ 5 describe indecomposable bundles; the passage to
  direct sums (each summand satisfies the hypotheses with smaller c1) is part of the reduction.
