# B-IR-1 and B-IR-2 (Ionescu–Russo, *On dual defective manifolds*, arXiv 1209.2049)

Status of this note: not peer reviewed. Verdicts: **B-IR-1 DISPROVED** (explicit counterexample in dimension 7, plus proofs in the ranges δ ≥ n−4, δ ≥ n/2, n ≤ 6). **B-IR-2 PARTIAL** (proved when k ≥ n−6, so for every n ≤ 8; first open case (n,k) = (9,1)).

Replay (folder `solve/B-IR/`): `python3 -I g2exact.py` (exact rational arithmetic, about 4 min), `python3 -I g2horo.py` (mod-p cross-check, 2 s), `python3 -I coindex_homog.py`, `python3 -I horo_index.py`. Logs: `*.log`.

## 0. Setting and definitions (source §1, §3, §4)

X ⊂ P^N is an irreducible, non-degenerate, smooth complex projective variety of dimension n, with codimension c = N−n ≥ 1, and H is the hyperplane class.

- SX is the secant variety and δ = 2n+1−dim SX is the secant defect. X is **LQEL** (LQELM) if δ > 0 and any two general points x, x' ∈ X lie on a δ-dimensional quadric Q_{x,x'} ⊂ X. Here a quadric is a quadric hypersurface in a linear P^{δ+1}.
- X is **dual defective (DD)** if the dual variety X* is not a hypersurface. The dual defect is k = N−1−dim X*.
- X is **prime Fano of index i** if Pic X = Z⟨H⟩ and −K_X = iH. Its coindex is n+1−i.
- A *linear section* of Z ⊂ P^M is a scheme Y = Z ∩ Λ, with Λ linear of codimension j, such that dim Y = dim Z − j (expected dimension). Here Y is smooth. An *isomorphic projection* is a linear projection from a centre L with L ∩ SX = ∅. For smooth X, SX is the union of the secant and tangent lines, so these are exactly the projections that restrict to an isomorphism on X.

**B-IR-1 (Conj. 4.5).** "Assume X is a LQELM with Pic(X) ≅ Z⟨H⟩. Then X is obtained by linear sections and/or isomorphic projections from a rational homogeneous manifold, in its natural minimal embedding."

**B-IR-2 (Conj. 4.6).** "Any dual defective manifold with cyclic Picard group is a LQELM."

**Results from the source used below** (quoted from the text):

- (S1) Thm 4.1. Let X be LQEL with secant defect δ.
  - (1) X is Fano and rational, with rk Pic ≤ 2.
  - (2) If rk Pic = 2, X is a Segre P^a×P^b, a hyperplane section of one, or Bl_L P^n embedded by the quadrics through the linear space L.
  - (3) If rk Pic = 1, then X ≅ v_2(P^n), or Pic = Z⟨H⟩ and i(X) = (n+δ)/2.
  - (4) If δ ≥ 3, the variety of lines L_x ⊂ P^{n−1} is again LQEL, with S(L_x) = P^{n−1}, dim L_x = (n+δ)/2 − 2 and δ(L_x) = δ−2.
  - (5) X is a complete intersection iff X = Q^n (δ = n).
- (S2) Prop 4.2: δ ≤ c+1 unless X = Q^n.
- (S3) Cor 4.4 (Fu): δ ≤ (n+8)/3 unless X = Q^n.
- (S4) Prop 3.1 (Ein). Let k > 0. For a contact line l ⊂ L(H) with [H] ∈ X* general, N_{l/X} ≅ O^{(n−k)/2} ⊕ O(1)^{(n+k−2)/2}, so n ≡ k (mod 2). For [H] a smooth point of X*, L(H) ≅ P^k is linear (reflexivity, §3).
- (S5) Remark 3.6 (Ein). If k > 0 and X is not a scroll, then k ≤ (n−2)/2. Equality holds only for G(1,4) ⊂ P^9 and S^10 ⊂ P^15.
- (S6) §4. Secant defective rational homogeneous manifolds are LQEL. In particular G(1,m) ⊂ P^{m(m+1)/2−1} (m ≥ 4, δ = 4), S^10 ⊂ P^15 (δ = 6), E6/P1 ⊂ P^26 (δ = 8) and Q^n (δ = n).

**Standard facts, cited** *(cited)*:

- (F1) Terracini: dim SX = dim⟨T_xX, T_yX⟩ for general (x,y).
- (F2) Fujita's del Pezzo classification. Take n ≥ 3, Pic = Z⟨H⟩, −K = (n−1)H and d = H^n.
  - Then h^0(H) = n+d−1, and d ≤ 5.
  - d = 1, 2: H is not very ample.
  - d = 3, 4: X is a cubic hypersurface, or a complete intersection of two quadrics.
  - d = 5: X is a smooth linear section of G(1,4) ⊂ P^9 (3 ≤ n ≤ 6).
- (F3) Mukai's classification of coindex 3 (with Mella's existence of smooth ladders). Take n ≥ 3, Pic = Z⟨H⟩, −K = (n−2)H and H^n = 2g−2.
  - Then h^0(H) = n+g−1, and g ≤ 10 or g = 12.
  - g ≤ 5: complete intersections, or double covers for which H is not very ample.
  - g = 6: Gushel–Mukai, with n ≤ 6.
  - g = 7, 8, 9, 10: smooth linear sections of S^10 ⊂ P^15, G(1,5) ⊂ P^14, LG(3,6) ⊂ P^13, G2/P2 ⊂ P^13 respectively.
  - g = 12: only n = 3.
- (F4) Zak (Severi varieties). If SX ≠ P^N, then N ≥ 3n/2+2. Equality holds only for v_2(P^2), P^2×P^2, G(1,5) and E6/P1.
- (F5) Kodaira vanishing. Sommese's Lefschetz theorem for zero loci of ample bundles: if Y ⊂ Z is a linear section of expected dimension, then H^2(Z,Z) ≅ H^2(Y,Z) when dim Y ≥ 3. The Barth–Larsen theorem.
- (F6) The compact Hermitian symmetric spaces of rank 2 are Q^n, G(1,m), S^10 and E6/P1. On each, G has exactly three orbits on X×X.
- (F7) For G simply connected and H ⊂ G connected, Pic(G/H) ≅ X(H) (the character group). For G/P_k, −K is the sum of the roots of the unipotent radical. The minimal embedding is P(V(ω_k)), with h^0 = dim V(ω_k) (Borel–Weil).

## 1. Lemmas (all proved here)

**L1 (numerics).** Let X be LQEL with Pic = Z⟨H⟩. Then:
- (a) i = (n+δ)/2, so n ≡ δ (mod 2).
- (b) If δ ≥ 3, then 2^{⌊(δ−1)/2⌋} divides n−δ.
- (c) 2n+1−δ = dim SX ≤ N ≤ h^0(H)−1.

*Proof.* (a) is (S1)(3), since v_2(P^n) has H = 2L.

(b) Let δ ∈ {3,4}. Then dim L_x = (n+δ)/2−2 is an integer by (S1)(4), so 2 | n−δ. Now let δ ≥ 5. Then L_x is LQEL with (n', δ') = ((n+δ)/2−2, δ−2), and n'−δ' = (n−δ)/2. Induct on δ.

(c) X is non-degenerate. ∎

**L2 (projections).** Let π be an isomorphic projection. Then X is LQEL of defect δ iff π(X) is LQEL of defect δ. Consequently, X is "obtained" in the sense of B-IR-1 iff its linearly normal model (X, |H|) is a linear section of a rational homogeneous Z in its minimal embedding. (A linear section of an isomorphic projection is an isomorphic projection of a linear section.)

*Proof.* S(πX) = π(SX), and π is finite on SX, so δ is preserved. Let Q ⊂ X be a quadric with span P^{δ+1}. Then P^{δ+1} ⊂ SX misses the centre, so π(Q) is a quadric.

Conversely, let Q' ⊂ πX be a quadric and Q = π^{-1}(Q') ∩ X ≅ Q'. Since h^0(O_{Q'}(1)) = δ+2, the restriction H^0(O(1)) → H^0(O_Q(1)) has rank ≤ δ+2. So Q spans P^{δ+1} and Q is a quadric.

For the last claim: π(Z) ∩ Λ = π(Z ∩ π^{-1}Λ), and π^{-1}Λ is linear. ∎

**L3 (smooth linear sections of rank-2 symmetric spaces).** Let X ∈ {Q^n, G(1,m), S^10, E6/P1} and Y = X ∩ Λ, codim Λ = j, with Y smooth of dimension n−j ≥ 1 and δ(X)−j ≥ 1. Then Y ⊂ Λ is non-degenerate and LQEL, and δ(Y) ≥ δ−j. If n−j ≥ 3, then δ(Y) = δ−j. No generality of Λ is assumed.

*Proof.*

*Non-degeneracy.* The j linear forms are a regular sequence on X (X is Cohen–Macaulay). By Kodaira, H^p(X,O(t)) = 0 for 0 < p < n and all t. The Koszul complex then gives h^0(I_{Y/Λ}(1)) = 0, and h^0(O_Y(1)) = h^0(O_X(1))−j.

*Pairs.* By (F6) there are three orbits on X×X: the diagonal, a middle orbit and the generic orbit.
- X is covered by lines. A pair (x,x') with x ≠ x' on a line of X is not generic: otherwise, for general x, every x' would lie on a line through x, and X ⊂ T_xX. So such pairs form the middle orbit.
- The condition x' ∈ T_xX is G-invariant and holds for pairs on a line, so it holds on the whole middle orbit.
- It fails on the generic orbit, since otherwise X ⊂ T_xX.

So "x' ∉ T_xX" means the pair is generic.

For generic (x,x'), the entry quadric Q = Q_{x,x'} exists (homogeneity). Q is smooth at x and x', since x' ∉ T_xQ ⊂ T_xX. By (F1) and homogeneity, T_xX ∩ T_{x'}X = T_xQ ∩ T_{x'}Q, both of dimension δ−1.

Suppose no pair of Y were generic in X. Then for y ∈ Y we would get Y ⊂ T_yX ∩ Λ = T_yY (Y is smooth of expected dimension). So Y = Λ would be linear, contradicting c ≥ 1. Hence a dense open set of pairs (y,y') ∈ Y×Y is generic in X.

Put Λ_Q = ⟨Q⟩ ∩ Λ (dim ≥ δ+1−j) and Q' = Q ∩ Λ_Q ⊂ Y. Q' is a quadric hypersurface of Λ_Q (or Q itself), and it is smooth at y and y', because Λ_Q ⊂ T_yQ would put y' in T_yX. Then

T_yY ∩ T_{y'}Y = T_yQ ∩ T_{y'}Q ∩ Λ = T_yQ' ∩ T_{y'}Q',

of dimension dim Q' − 1. By (F1) on Y, δ(Y) = dim Q' ≥ δ−j ≥ 1. So Y is LQEL.

If n−j ≥ 3, then Pic Y = Z⟨H⟩ (F5), i_Y = i_X − j (adjunction) and n_Y = n−j. L1(a) then forces δ(Y) = δ−j. ∎

**L4.** A smooth complete intersection of hypersurfaces of degrees d_1,…,d_c ≥ 2 is not DD.

*Proof.* Suppose it were DD, with k ≥ 1. A general contact locus L(H) ≅ P^k (S4) contains a line l. Since H ⊃ T_xX for all x ∈ l, the linear form h lies in the kernel of V ⊗ O_l → P_X|_l (sequence (1.3)). So h gives a nowhere-zero section of N*_X(1)|_l = ⊕ O_l(1−d_j), which has no sections. ∎

**L5 (DD numerics).** Let X be DD with cyclic Picard group. Then:
- Pic = Z⟨H⟩.
- i = (n+k+2)/2.
- 1 ≤ k ≤ (n−2)/2 and n ≡ k (mod 2).
- The coindex is (n−k)/2.
- If X is also LQEL, then δ = k+2.

*Proof.* Contact lines exist, so H·l = 1 and H is primitive. The conormal variety dominates X and X*, so a general point lies on a contact line with [H] general. Then −K·l = 2 + (n+k−2)/2 by (S4).

X is not a scroll: Pic rank 1 forces the base to be a point, so X would be P^n and degenerate. Hence (S5) applies. The last claim follows from L1(a). ∎

## 2. B-IR-1

**Theorem A (B-IR-1 holds for δ ≥ n−4, i.e. coindex ≤ 3).** Let X be LQEL with Pic = Z⟨H⟩ and δ ≥ n−4. Then X is an isomorphic projection of one of:
- Q^n;
- a linear section of G(1,4) (3 ≤ n ≤ 6);
- a linear section of S^10 (5 ≤ n ≤ 10);
- a linear section of G(1,5) (5 ≤ n ≤ 8);
- a linear section of LG(3,6) (n = 5, 6);
- G2/P2 (n = 5).

*Proof.* By L1(a), δ ∈ {n, n−2, n−4}.

*δ = n.* Then Q_{x,x'} = X, so X = Q^n.

*δ = n−2.* Then i = n−1, so n ≥ 3. By L1(c) and (F2), n+3 ≤ N ≤ n+d−2, so d ≥ 5. So d = 5, and X (in its linearly normal model) is a linear section of G(1,4).

*δ = n−4.* Then i = n−2 and n ≥ 5. By L1(c) and (F3), n+5 ≤ N ≤ n+g−2, so g ≥ 7, and g ≠ 12 since n ≥ 5. So the linearly normal model is a linear section of S^10, G(1,5), LG(3,6) or G2/P2. All four are rational homogeneous in their minimal embeddings.

L2 finishes the proof. ∎

**Theorem B (B-IR-1 holds for δ ≥ n/2).** Let X be non-quadric. By (S3), δ ≤ (n+8)/3.
- If δ > n/2, then n < 16 and n−δ < 8, so n−δ ∈ {2,4,6}. The case n−δ = 6 needs n ≥ 13, and (S3) gives n ≤ 13. So n = 13, δ = 7, but 8 ∤ 6 (L1(b)). Hence δ ≥ n−4: Theorem A.
- If δ = n/2, then n ≡ 0 (mod 4) and n ≤ 16. The cases n ≤ 8 are in Theorem A. The case n = 12 (δ = 6) fails L1(b), since 4 ∤ 6. Remaining: n = 16, δ = 8.
  - Pass to the linearly normal model (L2) and project isomorphically from a general centre to P^{26} (dim SX = 25). The image has SX' ≠ P^{26} and N' = 3n/2+2. By (F4), X' = E6/P1.
  - Since h^0(O_{E6}(1)) = 27, the linearly normal model is X' itself. ∎

**Corollary.** B-IR-1 holds for all n ≤ 6, and for n = 7 with δ ≥ 3.

*Proof.* For n ≤ 6, δ ≥ 1 and parity give δ ≥ n−4. For n = 7, δ = 5 fails L1(b), δ = 7 is the quadric, and δ = 3 = n−4. ∎

**Theorem C (counterexample to B-IR-1: n = 7, δ = 1).** Let G = G2 and B a Borel subgroup. Let v_1 and v_2 be highest weight vectors of V7 = V(ω1) and V14 = V(ω2) = g2. Let W = V7 ⊕ V14 (dim 21), p0 = [v_1+v_2] and X = closure of G·p0 ⊂ P^20 (Pasquier's smooth horospherical G2-variety). Then:
- X is a smooth LQEL manifold of dimension 7, with δ = 1 and Pic X = Z⟨H⟩, so i = 4.
- X is not obtained by linear sections and/or isomorphic projections from any rational homogeneous manifold in its minimal embedding.

*Proof.*

*(1) Orbits and dimension.* B preserves the line P(Cv_1 ⊕ Cv_2). So G ×_B P^1 → P(W) is proper, and its image is closed and equal to X. Hence X = G·[v_1] ⊔ G·p0 ⊔ G·[v_2]. Points [sv_1+tv_2] with st ≠ 0 lie in T·p0.

If g·p0 = p0, then gv_1 ∝ v_1 and gv_2 ∝ v_2 with the same scalar. So Stab_G(p0) = Ĥ := {b ∈ B : ω1(b) = ω2(b)} = T'⋉U, which is connected because ω1−ω2 is primitive. Hence dim X = 14−7 = 7; the script confirms the tangent rank 8.

G·[v_1] = G2/P1 is the 5-dimensional quadric Q^5 ⊂ P(V7), and G·[v_2] = G2/P2 is 5-dimensional.

*(2) Smoothness.* Let I_2 be the annihilator of the g2-module generated by p0⊗p0 in S^2W (computed exactly, dim 168). Then I_2 is the space of quadrics vanishing on G·p0, hence on X (63 quadrics). The Jacobian of I_2 has rank 13 = codim at p0, at [v_1] and at [v_2] (exact). So X is smooth at one point of each orbit, hence everywhere.

*(3) Picard group.* X minus the open orbit has codimension 2, so Pic X = Pic(G/Ĥ) = X(Ĥ) = X(T') ≅ Z (F7). Q^5 ⊂ X contains lines, so H is primitive and Pic = Z⟨H⟩.

*(4) h^0(O_X(1)) = 21, so X ⊂ P^20 is linearly normal.*
- B^-·p0 is open: its stabiliser is T', because U^- ∩ P1 ∩ P2 = 1.
- So a B^- eigensection of O_X(1) is determined by its value at p0. Hence H^0 is multiplicity-free.
- The eigencharacter χ must equal −ω1 on T'. So χ = −((1−m)ω1 + mω2), and the highest weight (1−m)ω1 + mω2 is dominant only for m ∈ {0,1} (w0 = −1 for G2).
- Hence h^0 ≤ 7+14, and h^0 ≥ 21 by non-degeneracy.

*(5) δ = 1.* G×C* acts on X (C* scales V7). The stabiliser algebra of p0 in g2⊕C has dimension 8. For the exact point q = exp(N)·(2v_1+v_2) (N an integer combination of negative root vectors), the orbit of this stabiliser through q has dimension 7. So (p0,q) lies in the open G×C*-orbit of X×X and is a general pair.

The exact Terracini rank there is dim⟨T̂_{p0}, T̂_q⟩ = 15 (affine). So dim SX = 14 and δ = 15−14 = 1 (F1).

*(6) Conic-connectedness.* The affine tangents T̂_{p0} ∩ T̂_q are spanned by one vector m0, with:
- B_F(p0,m0) = B_F(m0,q) = 0 for all F ∈ I_2;
- F(m0) proportional to B_F(p0,q), with a single constant λ² = −2B_F(p0,q)/F(m0) ≠ 0;
- p0, m0, q independent.

So the smooth plane conic s²p0 + st·λm0 + t²q (λ ∈ C) lies in V(I_2). V(I_2) is smooth of dimension 7 at p0, so X is its only component through p0, and the conic lies in X.

Translating by G×C*, any two general points of X lie on a smooth conic. With δ = 1, X is LQEL.

*(7) Not obtained.* Suppose X is obtained. By L2 and (4), X ≅ Y = Z ∩ Λ (expected dimension, codim j) with O(1) matching, where Z is rational homogeneous in its minimal embedding.
- (F5) gives Pic Z = Z, so Z = G'/P_k with P_k a maximal parabolic.
- Adjunction gives i_Z = 4+j and dim Z = 7+j, so coindex(Z) = 4.
- `coindex_homog.py` (roots; all exceptional types, classical types of rank ≤ 11) and the closed formulas coindex(G(k,m)) = (k−1)(m−k−1), coindex(OG(k,2m+1)) = (k−1)(2m−3k/2)+1 (k < m), coindex(Sp_{2m}/P_k) = (k−1)(2m−3k/2) (k < m), coindex(OG(k,2m)) = 2m(k−1)−(3k²−k)/2+2 (k ≤ m−2), and coindex(spinor, Lagrangian) ∈ {(m−1)(m−2)/2, (m−2)(m−3)/2, m(m−1)/2} show that coindex 4 occurs only for G(3,6), G(2,7) and OG(2,7)=B3/P2.
- Koszul + Kodaira (as in L3) give h^0(O_Z(1)) − dim Z = h^0(O_X(1)) − 7 = 14. The three candidates give 20−9 = 11, 21−10 = 11 and 21−7 = 14. So Z = OG(2,7), j = 0 and X ≅ OG(2,7).
- On a homogeneous Z, T_Z is globally generated, so N_{l/Z} = ⊕O(a_i) with a_i ≥ 0 and Σa_i = i−2. Then H^1(N(−1)) = 0, so the lines through *any* point form a smooth family of dimension h^0(N(−1)) = i−2 = 2.
- In X, the lines of Q^5 through [v_1] form a 3-dimensional family (a Q^3). Contradiction. ∎

**Checks.**
- The Weyl-dimension Hilbert function Σ_{a+b=t} dim V(aω1+bω2) (1, 21, 168, 825, …) has Serre symmetry for i = 4. This independently matches (S1)(3) and the 168 quadric-module dimension.
- The mod-p run (`g2horo.py`, random points) reproduces dim SX = 14, the 63 quadrics and the conic.
- X is not DD: L5 would give (7+k+2)/2 = 4, i.e. k = −1. So Theorem C says nothing about B-IR-2.

**Still open for B-IR-1 (coindex ≥ 4, δ ≥ 2).** The first open cases are (n,δ) = (8,2) and (9,3), both of coindex 4; examples are G(1,6) ∩ P^18 and G(1,6) ∩ P^19. **GAP:** there is no classification of prime Fano manifolds of coindex 4.

For (9,3), (S1)(4) makes L_x ⊂ P^8 a 4-dimensional LQEL with δ = 1. Parity (L1(a)) excludes Pic = Z⟨H⟩. So by (S1)(2),(3), L_x is (a projection of) v_2(P^4), a hyperplane section of P^a×P^b with a+b = 5, or a blown-up P^4. The expected value for G(1,6)∩H is (P^1×P^4)∩H. **GAP:** going from L_x back to X needs a VMRT recognition theorem for linear sections.

The first open case with δ = (n−1)/2 is (15,7). There L_x is LQEL (9,5) with Pic = Z (Barth–Larsen), so L_x ≅ S^10 ∩ P^14 by Theorem A. The expected answer is X ≅ E6/P1 ∩ H, but the extension step is a **GAP**.

Another horospherical candidate is (B3, ω2, ω3): n = 9, i = 5, so an LQEL would have δ = 1 (`horo_index.py`). Its LQEL property is untested. The variety (B3, ω1, ω3) has n = 9, i = 7, δ = 5 and h^0 = 15. Theorem A forces it, if LQEL, to be S^10 ∩ H. This is consistent, and nothing here was checked further.

## 3. B-IR-2

**Theorem D (B-IR-2 holds for k ≥ n−6, i.e. coindex (n−k)/2 ≤ 3).** Let X ⊂ P^N be DD with cyclic Picard group and k ≥ n−6. Then X is LQEL with δ = k+2. Explicitly, X is an isomorphic projection of one of:
- a smooth linear section of G(1,4): (n,k) ∈ {(6,2),(5,1)};
- a smooth linear section of S^10: n ∈ {7,…,10};
- a smooth linear section of G(1,5): n ∈ {7,8}.

In particular B-IR-2 holds for every n ≤ 8. For n ≤ 4 the statement is vacuous: L5 gives n ≥ 2k+2 ≥ 4 with n ≡ k (mod 2), so n ≥ 5.

*Proof.* By L5, the coindex is (n−k)/2 ≥ 2, with equality only if k = n−4 ≤ (n−2)/2.

*Coindex 2.* Here n ∈ {5,6}. By (F2), d ∈ {3,4,5} because H is very ample. L4 excludes d = 3 and d = 4. So X is a linear section of G(1,4) with δ(G(1,4)) − j = 4−(6−n) ≥ 3, and L3 + L2 give LQEL.

*Coindex 3.* Here k = n−6 ≥ 1 and k ≤ (n−2)/2, so 7 ≤ n ≤ 10. By (F3) with n ≥ 7:
- g ≤ 5 gives complete intersections (excluded by L4) or double covers (H is not very ample);
- g = 6, 9, 10, 12 need n ≤ 6;
- so g ∈ {7,8}, and X is a linear section of S^10 (δ−j = 6−(10−n) ≥ 3) or of G(1,5) (δ−j = 4−(8−n) ≥ 3).

L3 + L2 give LQEL, and L5 gives δ = k+2.

For n ≤ 8, every admissible (n,k) has (n−k)/2 ≤ 3: these are (5,1), (6,2), (7,1), (8,2). ∎

**First open case: (n,k) = (9,1)** (i = 6, coindex 4). An example is G(1,6) ∩ H, which is LQEL with δ = 3. Next come (10,2) (example G(1,6)), (11,1) and (11,3).

What is missing, as a **GAP**: either a classification of DD prime Fano manifolds of coindex 4, or a proof of the source's two sub-statements for these X:
- (1) conic-connectedness;
- (2) k ≥ n−c−1.

The source then concludes LQEL via [IR, Prop. 3.2], which is not restated here.

The available tools fail at (9,1):
- Zak gives only c ≥ 2;
- Prop 3.2 of the source needs k ≥ n−2c+2, i.e. c ≥ 5;
- even with that, P^{k−1} = P^0 gives no structure on C_x ⊂ P^8.

## 4. Handoff

- **Goal:** settle B-IR-1 and B-IR-2 in the widest range.
- **Assumptions:**
  - Complex numbers.
  - X is smooth, irreducible and non-degenerate with c ≥ 1.
  - "Linear section" means a section of expected dimension. Excess-dimension sections are not covered; this is flagged as an interpretation and is the one place where the disproof could be contested.
  - Cited results are (F1)–(F7) and (S1)–(S6).
- **Result:**
  - B-IR-1 is false. Counterexample: Pasquier's G2-horospherical 7-fold (Theorem C). It is true for coindex ≤ 3, for δ ≥ n/2 and for n ≤ 6.
  - B-IR-2 is proved for coindex ≤ 3 (all n ≤ 8). First open case: (9,1).
- **Failed attempts:**
  - Sweeping by translates of the root-SL2 conic C0 = closure of exp(τf_{−θ})·p0 gives only a 6-dimensional union. The conic used is instead found from T̂_{p0} ∩ T̂_q.
  - A first exact run paired symmetric tensors incorrectly (factor 2 off-diagonal). This was fixed before the final log.
- No literature search was done (local files only), so Theorem C may already be known.
- **Evidence:** `solve/B-IR/g2exact.py` + `g2exact.log` (exact certificate), `g2horo.py` + `g2horo.log` (mod p), `coindex_homog.py` + `.log`, `horo_index.py` + `.log`.
- **Replay:** `cd solve/B-IR && python3 -I g2exact.py`
- **Next tests:**
  - Check whether (B3,ω2,ω3) (n = 9, δ = 1) and other quasi-homogeneous Fano manifolds of coindex 4 are LQEL, with the same scripts adapted to B3.
  - Find out whether a restated B-IR-1 (adding horospherical / two-orbit varieties, or requiring δ ≥ 3) survives at (8,2) and (9,3).
  - For B-IR-2, test DD 9-folds of index 6.


## Corrections after a second check

* **Reading of the conjecture.** Theorem C disproves B-IR-1 when "linear section" means a linear
  section of the expected dimension (which preserves the coindex). If sections of excess dimension
  were allowed, the "not obtained from a homogeneous manifold" step would not apply. The second check
  re-derived the list of homogeneous manifolds with cyclic Picard group and coindex 4 (all
  exceptional types, classical rank ≤ 20): only G(3,6), G(2,7), OG(2,7), and h⁰(O(1)) − dim
  leaves only OG(2,7) with no codimension, which the line count excludes.
* **Theorem B (δ ≥ n/2):** the case n = 16 with h⁰ = 26 is missed in the text. It is closed by
  Barth–Larsen, Theorem A and the Mok / Hong–Hwang recognition theorem (second check report).
* The geometry of X (dim X = 7, dim SX = 14, 63 quadrics, smoothness on all three orbits, conics
  through random pairs, families of lines) was rebuilt independently in a different G2 model.
