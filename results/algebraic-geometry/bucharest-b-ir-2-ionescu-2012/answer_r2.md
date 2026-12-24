# B-IR-2, round 2: coindex 4 and beyond (Ionescu–Russo, *On dual defective manifolds*, arXiv 1209.2049)

Status: not peer reviewed. This note continues `answer.md` (round 1, with the second check corrections at its end) and
does not replace it. Notation, (S1)–(S6), (F1)–(F7) and Lemmas L1–L5 are those of `answer.md` §0–§1.

**B-IR-2 (source, Conj. 4.6), exact statement:** "Any dual defective manifold with cyclic Picard group is a LQELM."
Setting (source (∗)): X ⊂ P^N = P^{n+c} is an irreducible, non-degenerate, smooth complex projective variety.
LQELM: δ > 0 and any two general points lie on a δ-dimensional quadric Q_{x,x'} ⊂ X (a quadric hypersurface of a
linear P^{δ+1}; reducible quadrics are not excluded by the definition).

**Verdict of round 2: B-IR-2 is still PARTIAL.** New in this round:

1. **Theorem J (reduction to dual defect 1).** For every coindex γ, B-IR-2 for coindex γ holds iff it holds for the
   single pair (n,k) = (2γ+1, 1). In particular B-IR-2 is equivalent to its case k = 1. This rests on a new
   extension lemma (EL): if a general hyperplane section of a smooth X is LQEL with δ ≥ 2, then X is LQEL.
2. **Theorem K (arithmetic).** If B-IR-2 holds, a DD manifold with cyclic Picard group, coindex γ and dual defect k
   satisfies 2^{⌊(k+1)/2⌋} | 2γ−2, i.e. k ≤ 2·v₂(γ−1) + 2. In coindex 4: (n,k) ∈ {(9,1),(10,2)}.
3. **Corollary (coindex 4).** B-IR-2 in coindex 4 is equivalent to B-IR-2 for DD 9-folds of index 6 (k = 1). A DD
   prime Fano manifold with (n,k) = (11,3) or (12,4) cannot be LQEL, and the existence of one would give a
   counterexample to B-IR-2 at (10,2) and at (9,1): its general linear sections of codimension 1 and 2 (or 1, 2, 3).
4. **Theorem H (no counterexample among the natural candidates).** In coindex 4, among smooth linear sections of
   rational homogeneous manifolds (minimal embedding, Picard number 1), smooth horospherical varieties of Picard
   number 1 (Pasquier's list) and their smooth linear sections, and isomorphic projections of all of these, the DD
   ones are exactly G(1,6) (k = 2) and its smooth hyperplane sections IG(2,7) (k = 1). Both are LQEL.
5. **What is left (GAP):** B-IR-2 at (9,1), i.e. for a DD 9-fold X ⊂ P^N of index 6 with Pic = Z⟨H⟩. It splits as
   (i) c ≤ 6: B-IR-2 says such X does not exist (an LQEL would need dim SX = 16 ≤ N); no tool here excludes them,
   and the case c = 2 is a codimension-2 nonexistence question; (ii) c ≥ 7: one must show δ = 3 and the quadric.

Replay (folder `solve/B-IR/`, Python `python3 -I`):
`r2_horo_table.py` (2 s), `r2_hessian.py` (< 1 s), `r2_arith.py` (instant). Logs: `r2_*.log`.

---

## 0. Extra cited facts (in addition to (F1)–(F7), (S1)–(S6) of `answer.md`)

- (F8) *Rank of the second fundamental form.* For [H] ∈ X* general and x ∈ L(H) general, the Hessian (second
  fundamental form II_x(h)) of h at x has rank n − k (k = dual defect). For any (x,[H]) on the conormal variety
  (H ⊃ T_xX), the rank there is ≤ this generic rank (lower semicontinuity of rank on the irreducible conormal variety).
- (F9) *Zak's theorem on tangencies* (used in the source, Lemma 3.3): k ≤ c − 1.
- (F10) *Bertini* (Jouanolou): if V is an irreducible variety and f: V → P^m a morphism with dim f(V)‾ ≥ 2, then
  f^{-1}(L) is irreducible for a general hyperplane L, and (characteristic 0) generically reduced.
- (F11) *Generic fibres.* For a dominant morphism of irreducible varieties V → W, the fibre over a general point is
  equidimensional of dimension dim V − dim W.
- (F12) *Pasquier's list.* A smooth projective horospherical variety of Picard number 1 is homogeneous or one of
  (B_m, ω_{m−1}, ω_m) (m ≥ 3), (B_3, ω_1, ω_3), (C_m, ω_i, ω_{i+1}) (m ≥ 2, 1 ≤ i ≤ m−1), (F_4, ω_2, ω_3),
  (G_2, ω_1, ω_2): the closure of G·[v_ω + v_ω'] in P(V(ω) ⊕ V(ω')). Its dimension is
  #{α > 0 : α involves α_s or α_t} + 1, and h^0(O(t)) = Σ_{a+b=t} dim V(aω + bω').
- (F13) Source Cor. 3.5: if X is DD and not a scroll, k ≤ (n+2)/3, with equality iff X = S^10 ⊂ P^15.

## 1. Lemmas

**Lemma P (projections).** Let π be an isomorphic projection of X (centre disjoint from SX). Then X is DD with
defect k iff π(X) is DD with defect k. Together with L2, B-IR-2 may be checked on linearly normal models.

*Proof.* Project from one point p ∉ SX at a time. Hyperplanes of P^{N−1} are the hyperplanes of P^N through p, and
π maps T_xX isomorphically onto T_{π(x)}πX. So (πX)* = X* ∩ p^⊥. If X* ⊂ p^⊥, then p lies on every tangent
hyperplane, and by reflexivity X would be a cone with vertex p, which is impossible (X is smooth and p ∉ X). So
dim (πX)* = dim X* − 1 and def(πX) = (N−1) − 1 − (dim X* − 1) = k. For the converse, X is an isomorphic
projection of its linearly normal model. ∎

**Lemma S (general hyperplane sections).** Let X be DD with defect k ≥ 1, H a general hyperplane, Y = X ∩ H ⊂ H.
Then Y is smooth, irreducible and non-degenerate in H, and def(Y) = k − 1. If Pic X = Z⟨H⟩ with index i and
n ≥ 4, then Pic Y = Z⟨H_Y⟩, i(Y) = i − 1, and the coindex is unchanged.

*Proof.* Smoothness and irreducibility: Bertini. Non-degeneracy: if a linear form l vanishes on Y, then l|_X is a
section of O_X(1) vanishing on the divisor Y = (h), so l|_X = λh|_X, hence l = λh (X non-degenerate), so l|_H = 0.

*Dual.* Let M ⊂ H be a hyperplane of H. The hyperplanes of P^N containing M form a line through [H] in P^{N*}.
- If M ⊃ T_yY = T_yX ∩ H for some y ∈ Y, then H' := ⟨M, T_yX⟩ is a hyperplane (dimension count
  (N−2) + n − (n−1) = N−1), H' ≠ H and H' ⊃ T_yX. So [H'] ∈ X*, on the line of M.
- Conversely, if [H'] ∈ X* lies on that line, H' ≠ H, then L(H') has dimension ≥ k ≥ 1 (the fibres of the conormal
  map onto X* all have dimension ≥ k), so it meets H at some y; then M = H ∩ H' ⊃ T_yX ∩ H = T_yY.

So Y* is the closure of the image of X* under the projection from [H] ∉ X*. That projection is finite on X*, so
dim Y* = dim X* = N − 1 − k and def(Y) = (N − 1) − 1 − (N − 1 − k) = k − 1.

The Picard statement is (F5) (dim Y ≥ 3); the index follows from adjunction. ∎

**Lemma EL (extension of the LQEL property).** Let X ⊂ P^N be smooth, irreducible, non-degenerate and not linear.
Suppose the general hyperplane section Y = X ∩ H is LQEL with δ_Y ≥ 2. Then X is LQEL with δ_X = δ_Y + 1.

No Picard or DD hypothesis is needed.

*Proof.*

(a) *Secant bound.* SY ⊂ SX ∩ H and SX ⊄ H, so 2(n−1)+1−δ_Y ≤ 2n+1−δ_X − 1, that is δ_X ≤ δ_Y + 1.

(b) *Quadrics through every pair.* Let I = {(x, x', H) : x ≠ x' ∈ X, H ⊃ ⟨x,x'⟩}. It is a P^{N−2}-bundle over
X × X minus the diagonal, hence irreducible. Let I_Q ⊂ I be the set of triples for which some δ_Y-dimensional quadric
Q (a quadric hypersurface V(q) of some linear P^{δ_Y+1} ⊂ H, q ≠ 0) satisfies Q ⊂ X and x, x' ∈ Q.
- The parameter space of such Q is a projective bundle over a Grassmannian, and the conditions are closed. So I_Q is
  the image of a closed set under a proper map, hence closed.
- For H in a dense open set of P^{N*}, Y_H is LQEL, so I_Q contains a dense subset of the irreducible fibre
  (Y_H × Y_H) minus the diagonal, hence the whole fibre.
- These fibres cover a dense subset of I, so I_Q = I.

Thus for every pair x ≠ x' and *every* H ⊃ ℓ := ⟨x,x'⟩ there is a δ_Y-dimensional quadric Q_H ⊂ X ∩ H through x, x'.

(c) *Entry loci.* For p ∉ X put Σ_p = {y ∈ X : ⟨p,y⟩ meets X in a scheme of length ≥ 2}. This is a closed set.
Fix x, x' general, ℓ ⊄ X (X is not linear), and p ∈ ℓ general, so p is a general point of SX.
- Σ_p is the first projection of the fibre over p of the closure of {(y, y', q) : q ∈ ⟨y,y'⟩}. That projection is
  finite (⟨p,y⟩ ⊄ X). For smooth X the diagonal part of this closure consists of the tangent lines.
- By (F11), every component of Σ_p has dimension ≤ δ_X. Let Σ_1, …, Σ_r be its components.
- Each Q_H lies in Σ_p: p ∈ ℓ ⊂ ⟨Q_H⟩ and p ∉ Q_H, so every line through p in ⟨Q_H⟩ meets Q_H in length 2.

Let Q_1(H) be the irreducible component of (Q_H)_red through x, of dimension δ_Y. It lies in some Σ_j. The hyperplanes
H ⊃ ℓ form an irreducible P^{N−2}. They are covered by the finitely many sets D_j = {H : Q_1(H) ⊂ Σ_j}, so one D_j is
Zariski dense (otherwise a finite union of proper closed subsets would cover P^{N−2}). Put Σ' = Σ_j.
- If Σ' ⊂ H for all H in the dense set D_j, then Σ' ⊂ ∩_{H ⊃ ℓ} H = ℓ, so Σ' ⊂ ℓ ∩ X, which is finite. That is
  impossible because Σ' ⊃ Q_1(H) has dimension δ_Y ≥ 1. So Σ' ⊄ H for H in a dense subset of D_j.
- For such H, δ_Y = dim Q_1(H) ≤ dim(Σ' ∩ H) = dim Σ' − 1 ≤ δ_X − 1. With (a), δ_X = δ_Y + 1 = dim Σ'.

(d) *Σ' is a quadric or a plane.* Project Σ' from ℓ, φ: Σ' minus ℓ → P^{N−2}. A fibre is Σ' ∩ (plane ⊃ ℓ). If it
were 2-dimensional, the plane would lie in X and so would ℓ. So dim φ(Σ') ≥ dim Σ' − 1 = δ_Y ≥ 2.
- By (F10), for H in a dense open set (which meets the dense set above), Σ' ∩ H is irreducible and generically
  reduced off the finite set Σ' ∩ ℓ. Every component of Σ' ∩ H has dimension δ_Y ≥ 2, so the finite set adds nothing.
- Hence Σ' ∩ H = Q_1(H) and deg Σ' = deg Q_1(H) ∈ {1, 2}.
- Write Q_H = V(q) in P^{δ_Y+1}. If q = l², then (Q_H)_red is a plane containing x, x', so ℓ ⊂ X: excluded. So
  either q is irreducible (deg Q_1 = 2, Q_1 = Q_H ∋ x'), or q = l_1 l_2 with distinct planes Q_1 ∋ x and Q_2 ∋ x',
  x' ∉ Q_1 (else ℓ ⊂ X).

(e) *Case deg Σ' = 2.* Σ' is an irreducible variety of degree 2 and dimension δ_X, so it is a quadric hypersurface
in its span P^{δ_X+1}. It contains x and x' (x' ∈ Q_1(H) ⊂ Σ').

(f) *Case deg Σ' = 1.* Σ' ≅ P^{δ_X} ∋ x. Apply (c)–(d) to the pair (Q_1(H), Q_2(H)): the sets
D_{jj'} = {H : Q_1(H) ⊂ Σ_j, Q_2(H) ⊂ Σ_{j'}} cover the hyperplanes through ℓ, so one is dense. This gives Σ' (linear,
∋ x) and Σ'' (linear, ∋ x', dim δ_X) with Σ' ∩ H = Q_1(H) and Σ'' ∩ H = Q_2(H) for H in a dense set. Also Σ' ≠ Σ'',
since Q_1 ≠ Q_2.
- Put W = Σ' ∩ Σ'', a linear space. Then W ∩ H = Q_1(H) ∩ Q_2(H), of dimension δ_Y − 1 ≥ 1.
- If W ⊂ H for a dense set of H ⊃ ℓ, then W ⊂ ℓ ∩ X is finite, a contradiction. So dim W = δ_Y = δ_X − 1.
- So Σ' and Σ'' are two δ_X-planes meeting in a hyperplane of each. Their union is a (reducible) quadric hypersurface
  of the P^{δ_X+1} they span, contained in X and through x, x'.

In both cases two general points of X lie on a δ_X-dimensional quadric in X, and δ_X = δ_Y + 1 > 0. ∎

*Checks.* Q^n, G(1,4) and S^10 (δ = n, 4, 6) and their hyperplane sections (δ − 1, by L3) fit EL.

## 2. Reduction to dual defect 1

**Theorem J.** Fix γ ≥ 2. Suppose every DD manifold with cyclic Picard group, coindex γ and dual defect k − 1 ≥ 1 is
LQEL. Then every DD manifold with cyclic Picard group, coindex γ and dual defect k is LQEL. Consequently:
- B-IR-2 holds for all DD manifolds of coindex γ iff it holds for those with (n,k) = (2γ+1, 1);
- B-IR-2 holds in general iff it holds for all DD manifolds with dual defect 1.

*Proof.* Let X be DD with Pic = Z⟨H⟩ (L5), coindex γ and defect k ≥ 2. Then n = k + 2γ ≥ 6.
- By Lemma S, a general hyperplane section Y is DD of defect k − 1, with Pic Y = Z⟨H_Y⟩ and coindex γ.
- By hypothesis Y is LQEL, and by L5 δ_Y = (k−1) + 2 = k + 1 ≥ 3.
- Lemma EL makes X LQEL (with δ = k + 2, as L5 requires).

Induct on k. ∎

**Theorem K (arithmetic consequences).** Let X be DD with cyclic Picard group, coindex γ = (n−k)/2 and defect k.
- (1) 1 ≤ k ≤ γ, except S^10 (γ = 3, k = 4). Proof: by (F13), k ≤ (k + 2γ + 2)/3, i.e. k ≤ γ + 1, with equality only
  for S^10.
- (2) If X is LQEL, then 2^{⌊(k+1)/2⌋} divides 2γ − 2. Proof: δ = k + 2 (L5), n − δ = 2γ − 2, and L1(b). The proof of
  L1(b) uses only (S1)(4), so it holds for every LQEL manifold. Equivalently, k ≤ 2·v₂(γ−1) + 2.
- (3) If B-IR-2 holds at (2γ+1, 1), then no DD manifold with cyclic Picard group has coindex γ and a defect k violating
  (2). If such an X exists, then its general linear sections of codimension 1, …, k−1 (Lemma S) are DD with cyclic
  Picard group and are **not** LQEL. Otherwise, going back up with EL would make X LQEL, contradicting (2).

Table (`r2_arith.py`, log `r2_arith.log`): the (n,k) allowed by (1) and forbidden for LQEL by (2).
- γ = 2, 3: none forbidden. This is consistent with Theorem D of `answer.md`.
- γ = 4: (11,3), (12,4) forbidden.
- γ = 5: none forbidden.
- γ = 6: k ≥ 3.
- γ = 7: k ≥ 5.
- γ = 8: k ≥ 3.

All known DD manifolds with cyclic Picard group satisfy (2). These are G(1,2m) and its hyperplane section (k = 2, 1),
and S^10 and its sections (k = 4, …, 1).

**Corollary (coindex 4).** DD manifolds with cyclic Picard group and coindex 4 have
(n,k) ∈ {(9,1), (10,2), (11,3), (12,4)}, with index 6, 7, 8, 9 respectively. Note that (13,5) is excluded by (F13).
- B-IR-2 for all of them is equivalent to B-IR-2 at (9,1).
- If B-IR-2 holds at (9,1), there is no DD manifold with cyclic Picard group with (n,k) = (11,3) or (12,4).
- Unconditionally, any such manifold yields non-LQEL DD manifolds with cyclic Picard group at (10,2) and (9,1).

## 3. The natural candidates in coindex 4 (Theorem H)

**Theorem H.** Let X be a smooth DD manifold with cyclic Picard group and coindex 4, which is an isomorphic projection
of one of the following:
- (a) a smooth linear section (expected dimension) of a rational homogeneous manifold Z = G/P with Pic Z = Z, in its
  minimal embedding;
- (b) a smooth projective horospherical variety of Picard number 1 in the embedding P(V(ω) ⊕ V(ω')) of (F12);
- (c) a smooth linear section of one of the varieties in (b).

Then X is an isomorphic projection of G(1,6) ⊂ P^20 (k = 2, δ = 4) or of G(1,6) ∩ H = IG(2,7) ⊂ P^19
(k = 1, δ = 3). In particular X is LQEL, and B-IR-2 has no counterexample of these types in coindex 4.

*Proof.* By Lemma P and L2 we may drop the projection. Let Z be the ambient variety (homogeneous or horospherical),
with dim n_Z, index i_Z, and κ_Z := 2i_Z − n_Z − 2. Let Y = Z ∩ Λ, codim j, smooth of dimension ≥ 3.
- Then Pic Y = Z⟨H⟩ (F5; H is primitive since Z contains lines), i_Y = i_Z − j, n_Y = n_Z − j, and the coindex is
  unchanged.
- If Y is DD, L5 gives def(Y) = 2i_Y − n_Y − 2 = κ_Z − j. So a DD section needs j ≤ κ_Z − 1.
- Coindex-4 DD manifolds have n ≥ 9 (Corollary), so sections of dimension ≤ 2 do not occur.

*(a) Homogeneous.* The homogeneous Z with Pic = Z and coindex 4 are G(3,6), G(2,7) (≅ G(5,7)) and OG(2,7) = B3/P2.
This is `answer.md` Theorem C(7), re-derived by the second check. `r2_horo_table.py` gives:
- G(3,6): n = 9, i = 6, κ = 1, so only j = 0. **Exact certificate** (`r2_hessian.py`): at v = e_0∧e_1∧e_2 and an
  integer h ⊥ gl_6·v, the Hessian has rank 9 = n (three choices of h). By (F8) the generic rank is 9, so k = 0 and
  G(3,6) is not DD. This matches the classical fact that its dual is the quartic hypersurface.
- G(2,7): n = 10, i = 7, κ = 2, so j ∈ {0, 1}.
  - j = 0: G(1,6) is DD with k = 2. Classically, its dual is the variety of skew forms of rank ≤ 4 on C^7, of
    dimension 18 in Λ²C^{7*}, so projective dimension 17 and k = 20 − 1 − 17 = 2. The exact Hessian rank is 8 = n − 2
    (`r2_hessian.py`). G(1,6) is LQEL with δ = 4 (S6).
  - j = 1: Y = G(2,7) ∩ H_ω is smooth iff [H_ω] ∉ G(2,7)*, iff rank ω = 6. GL_7 is transitive on such ω, so all
    smooth hyperplane sections are projectively equivalent to a general one: IG(2,7), DD with k = 1 (Lemma S). The
    exact Hessian rank is 8 = n_Y − 1 at a point of the open orbit (`r2_hessian.py`). Y is LQEL with δ = 3 (L3).
- OG(2,7): n = 7, i = 4, κ = −1: no DD section.

*(b), (c) Horospherical.* `r2_horo_table.py` lists (n, i, coindex, κ) for (F12) with B_3–B_6, C_2–C_5, F_4, G_2.
- The coindex-4 entries are (C3, ω1, ω2) (n = 9, i = 6, κ = 1, h^0 = 20) and (G2, ω1, ω2) (n = 7, i = 4, κ = −1;
  this is the B-IR-1 counterexample of `answer.md`, not DD).
- The C-family. (C_m, ω_i, ω_{i+1}) is the odd symplectic Grassmannian IG(i+1, 2m+1). Its dimension is
  (i+1)(2m−i) − i(i+1)/2 and its index is 2m+1−i (cited closed formulas; they agree with every C-row of the table).
  So the coindex is γ(i) = (i+1)(2m−i) − i(i+1)/2 − 2m + i.
  - γ(1) = 2m − 2, which is 4 only for m = 3.
  - γ is a concave quadratic in i, so on 2 ≤ i ≤ m−1 it is at least min(γ(2), γ(m−1)) = min(4m−7, (m²+m−2)/2) ≥ 5.
- The B-row (B_m, ω_{m−1}, ω_m) has coindex 5, 9, 14, 20 for m = 3, …, 6. **GAP (minor):** for m ≥ 7 the coindex is
  not computed here (the table suggests index m+2 and coindex m(m+1)/2 − 1).
- (B3, ω1, ω3) has coindex 3 and (F4, ω2, ω3) has coindex 18.
- (C3, ω1, ω2) is the odd symplectic Grassmannian IG(2,7) = G(2,7) ∩ H_ω: same dimension, index and h^0 = 20 = 21 − 1.
  So j = 0 only, and it is the case already treated.
- (G2, ω1, ω2): no DD section, since κ < 0.

So the only DD ones are G(1,6) and IG(2,7), both LQEL. ∎

*Remark.* The index test κ ≤ 0 ⇒ not DD is exact: it uses only Pic = Z⟨H⟩ and L5. The Hessian ranks are exact
rational computations at one rational point of the conormal variety. A rank r there certifies k ≤ n − r (F8); the
equality k = n − r for G(2,7) and IG(2,7) comes from the classical dual of G(2,7) and Lemma S.

## 4. What remains at (9,1)

Let X^9 ⊂ P^N be DD with Pic = Z⟨H⟩, k = 1, i = 6. Known facts:
- contact loci are lines;
- C_x = L_x ⊂ P^8 is smooth, irreducible and 4-dimensional (dim L_x = i − 2 = 4 ≥ (n−1)/2, so connected and hence
  irreducible);
- N_{l/X} = O^4 ⊕ O(1)^4 on a general contact line (S4);
- N_X(−1)|_l = ⊕ O(d_j) with Σ d_j = n − 1 − a(l) = 4 for every line l through a general point.

LQEL with δ = 3 needs dim SX = 16 ≤ N, i.e. c ≥ 7. This is the source's sub-statement (2), k ≥ n − c − 1.

- **GAP (i), c ≤ 6.** B-IR-2 asserts that no such X exists with 2 ≤ c ≤ 6 (c ≥ 2 by (F9)). Nothing here excludes them.
  - For c = 2, X is subcanonical (Barth–Larsen gives Pic = Z), so X is the zero locus of a section of a rank-2 bundle E
    on P^11 with c_1(E) = 6 (Serre). E is non-split, because X is not a complete intersection (L4). On a contact line,
    E|_l = O(1) ⊕ O(5). No contradiction was found.
  - For c ∈ {5, 6}, source Prop. 3.2 applies (k ≥ n − 2c + 2): every line of C_x is a contact line,
    N_X(−1)|_l = O^{c−4} ⊕ O(1)^4 for general l, and dim⟨∪_{y∈l} T_yX⟩ = 13. Again no contradiction.
- **GAP (ii), c ≥ 7.** Show δ = 3 and that the entry loci are quadrics. Possible routes: conic-connectedness plus
  [IR, Prop. 3.2] (not restated in the source, so not used here); or a VMRT recognition argument showing
  C_x ≅ (P^1 × P^4) ∩ H ⊂ P^8.

## 5. Handoff

- **Goal:** extend B-IR-2 (prime Fano DD manifolds are LQEL) past coindex 3, starting at coindex 4.
- **Assumptions:**
  - Complex numbers.
  - The setting (∗) of the source.
  - "Linear section" means of expected dimension.
  - Cited facts: (F1)–(F13), (S1)–(S6), and L1–L5 from `answer.md` (second check-upheld).
- **Result:**
  - Lemma EL (LQEL lifts from general hyperplane sections, δ_Y ≥ 2) and Lemma S (general hyperplane sections of DD
    manifolds) give Theorem J: B-IR-2 ⟺ B-IR-2 for dual defect 1, coindex by coindex.
  - Theorem K: B-IR-2 forces k ≤ 2·v₂(γ−1) + 2. In coindex 4, B-IR-2 ⟺ B-IR-2 at (9,1), and it predicts that no DD
    manifold with cyclic Picard group has (n,k) = (11,3) or (12,4).
  - Theorem H: no counterexample among homogeneous or horospherical candidates and their linear sections in coindex 4.
    The only DD ones are G(1,6) and IG(2,7), both LQEL.
  - Open: (9,1).
- **Failed attempts:**
  - (12,4) via source Prop. 3.2 / Thm 3.4. C_x ⊂ P^11 is a 7-fold with Pic = Z, covered by P^3's, inside rank-8
    quadric cones with vertex P^3. Theorem 3.4 needs dim C_x > 2·codim, but 7 ≤ 8, so no contradiction.
  - Chern-class constraints from N_{L/X} ≅ N^∨_{L/X}(1) on the contact P^k give only c_3 = 3c_2 − 14 (rank 8 on
    P^4), with no contradiction.
  - Constant-rank analysis of the linear system II_x: kernels are totally isotropic for the whole system, and the
    images B_i e_a span isotropic subspaces. No bound came out of it.
  - Codimension 2 at (9,1): splitting O(1) ⊕ O(5) on contact lines is consistent.
- **Evidence:**
  - `solve/B-IR/r2_horo_table.py` + `.log`: indices and coindices of Pasquier's varieties and the coindex-4
    homogeneous ones.
  - `r2_hessian.py` + `.log`: exact Hessian ranks, a certificate that G(3,6) is not DD, and the bounds k ≤ 2 and
    k ≤ 1 for G(2,7) and IG(2,7).
  - `r2_arith.py` + `.log`: the arithmetic table.
- **Replay:** `cd solve/B-IR && python3 -I r2_hessian.py`
  (likewise `r2_horo_table.py`, `r2_arith.py`).
- **Next tests:**
  - (9,1) with c = 5, 6 using Prop. 3.2: try to show that C_x ⊂ P^8 is a hyperplane section of a Segre P^1 × P^4.
  - Look for a DD 9-fold of index 6 among two-orbit or other quasi-homogeneous varieties (for example from Pasquier's
    two-orbit list) using `r2_hessian.py` adapted. A non-LQEL one would disprove B-IR-2.
  - Have the extension lemma EL independently checked: it is the key new step.
  - No literature search was done, so EL and Theorem J may already be known.


## Corrections after a second check

* Lemma EL, repair E1: the quadric is first known to lie in X only as a set; use a second
  intersection point and closedness of the entry-locus set to conclude.
* Lemma EL, repair E2: in the reducible case the second component Q_2(H) is defined only where the
  quadric splits; take the covering sets inside that locus. (δ_Y ≥ 2 is used exactly for the
  Bertini irreducibility step.)
* Theorem K(3) and the coindex-4 corollary: the argument shows only that non-LQEL sections are
  Zariski-dense, not that general sections are non-LQEL; the statements are weakened accordingly.
* Theorem H: the B-row horospherical varieties with m ≥ 7 have coindex 27, 35, ... (second check's
  extension), so they do not occur in coindex 4.
