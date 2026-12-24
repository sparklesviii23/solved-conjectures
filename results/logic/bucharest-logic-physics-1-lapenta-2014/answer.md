# LOGIC_PHYSICS-1 — Conjecture 5.1 of Lapenta–Leuştean (arXiv:1410.5593)

Status of this note: not peer reviewed.md: every claim upheld). All proofs below are complete unless a step is marked **GAP**. Results cited from the literature are marked *(cited)*.

Source used: `source paper 1410.5593.txt` only (local text layer). Line numbers refer to that file.

## 0. Summary

* **FR_n = ISD(n)_u for every n ≥ 1** (Theorem 1). Unconditional and elementary. So the first equality of Conjecture 5.1 is settled.
* Hence Conjecture 5.1 for a given n is equivalent to the single inclusion PWP(n)_u ⊆ ISD(n)_u. This is equivalent to a *local* Pierce–Birkhoff statement PB_loc(n): on every compact subset of ℝ^n, every continuous piecewise polynomial function is a sup–inf of finitely many polynomials (Theorem 3).
* **PB(n) ⇒ Conjecture 5.1(n)** with no extra extension theorem (Theorem 2). The extension from the cube to ℝ^n is composition with the coordinatewise clamp. With Mahé's theorem for n ≤ 2 this re-proves Theorem 5.1(2) of the source without the Fischer–Marshall extension result.
* **Conjecture 5.1(n+1) ⇒ weak PB(n)** (Theorem 4): every F ∈ PWP(n) has some N ≥ 0 with (1+|y|²)^N·F ∈ ISD(n). Removing the multiplier is a **GAP**.
* **Polyhedral case proved for every n** (Theorem 5). Suppose f ∈ PWP(n)_u is polynomial on each member of a finite cover of [0,1]^n by convex polytopes. Then f ∈ ISD(n)_u = FR_n. Corollary 6 gives a checkable sufficient condition: the zero sets of the differences of components lie in finitely many hyperplanes.
* What remains open: PWP(n)_u ⊆ ISD(n)_u for n ≥ 3 when the pieces have curved semialgebraic boundaries. This is exactly PB_loc(n), and it is still open (§6).

Correction to the brief: FR_n is **not** the class of piecewise *linear* functions. FR_n is the free formally real fMV-algebra, whose language has the internal product ·. So x₁·x₂ ∈ FR_n. The McNaughton-type piecewise linear description belongs to the free *Riesz* MV-algebra, which has no internal product (source lines 76–79). In FR_n the term functions are piecewise *polynomial* (source Prop. 3.5).

## 1. Definitions (restated from the source, formulas as there)

Notation: ∨ = pointwise max and ∧ = pointwise min. ρ(g) := (g ∨ 0) ∧ 1 (source line 789).

* **FR_n** (lines 552–567). FR is the class of formally real fMV-algebras, i.e. HSP([0,1]), where [0,1] carries ⊕, *, the real product · and the scalar maps δ_α(x) = αx. The language is L_f = {⊕, ·, *, 0} ∪ {δ_α | α ∈ [0,1]}. FR_n is the free algebra in FR on n generators, and FR_n = { t̃ | t ∈ Term_n }, where t̃ : [0,1]^n → [0,1] is the term function of t. Here x⊕y = min(1, x+y) and x* = 1−x.
* **Piecewise polynomial on the n-cube** (Def. 3.4, lines 569–573). This is a continuous f : [0,1]^n → [0,1] such that there are finitely many polynomials f_1,…,f_k ∈ ℝ[x_1,…,x_n] with f(a) = f_i(a) for every a ∈ [0,1]^n and some i (depending on a). The f_i are the components.
* **PWP(n), ISD(n)** (Def. 5.1, lines 864–875).
  * PWP(n) is the set of continuous f : ℝ^n → ℝ for which there is a finite set of polynomials {p_1,…,p_k} such that every a ∈ ℝ^n has some i with f(a) = p_i(a).
  * ISD(n) is the set of continuous f : ℝ^n → ℝ with f = ⋁_{i=1}^m ⋀_{j=1}^k q_ij for finitely many polynomials q_ij.
* **Pierce–Birkhoff conjecture** (Remark 5.1, lines 876–879): PWP(n) = ISD(n). The source credits the proof for n ≤ 2 to Mahé [19].
* **PWP(n)_u, ISD(n)_u** (Def. 5.2, lines 882–892).
  * PWP(n)_u is the set of continuous f : [0,1]^n → [0,1] for which there are finitely many real polynomials p_1,…,p_k such that each point a has some i with f(a) = p_i(a). The source writes "for any (a_1,…,a_n) ∈ ℝ^n". Since f is defined only on [0,1]^n, this is read as a ∈ [0,1]^n. With that reading, PWP(n)_u is exactly Def. 3.4.
  * ISD(n)_u is the set of continuous f : [0,1]^n → [0,1] with f = ⋁_{i=1}^m ⋀_{j=1}^k ((q_ij ∨ 0) ∧ 1) for finitely many real polynomials q_ij on [0,1]^n.
* **Theorem 5.1 of the source** (lines 893–917):
  * (1) ISD(n)_u ⊆ FR_n ⊆ PWP(n)_u for all n. The first inclusion is Prop. 4.3: ρ(p) is a term function for every polynomial p. The second is Prop. 3.5.
  * (2) Equality holds for n ≤ 2. For n = 2 the proof uses the extension theorem of Fischer–Marshall [10] and then Mahé [19].
* **Conjecture 5.1** (line 923): ISD(n)_u = FR_n = PWP(n)_u for any n ≥ 3.
* **Conclusion of the source** (lines 924–928). The source says PB implies Conjecture 5.1 given additional extension results. It says the converse would need a local-to-global statement: if f ∈ PWP(n) and ρ(f)|_{[0,1]^n} ∈ ISD(n)_u, then f ∈ ISD(n).

What is known and what is conjectured, from the source alone:
* Known: both inclusions ISD(n)_u ⊆ FR_n ⊆ PWP(n)_u, for all n.
* Known: both equalities for n ≤ 2.
* Conjectured: both equalities for n ≥ 3.

This note proves the first equality for all n (Theorem 1).

## 2. The sup–inf class is an f-algebra; FR_n = ISD(n)_u

For X ⊆ ℝ^n, let S_X be the set of functions X → ℝ of the form ⋁_{i≤m} ⋀_{j≤k} q_ij|_X with q_ij ∈ ℝ[x_1,…,x_n] (finite, m, k ≥ 1).

**Lemma 1.** S_X contains the polynomials. It is closed under finite ∨ and ∧, under +, under negation and under multiplication by real scalars.

*Proof.* Polynomials and ∨: immediate. ∧ follows from distributivity of the real lattice: (⋁_i A_i) ∧ (⋁_k B_k) = ⋁_{i,k} (A_i ∧ B_k), and each A_i ∧ B_k is again a finite inf of polynomials. For +, compute pointwise: max_i min_j a_ij + max_k min_l b_kl = max_{i,k} min_{j,l} (a_ij + b_kl). Negation: −⋁_i⋀_j a_ij = ⋀_i ⋁_j (−a_ij), a finite inf of elements of S_X, hence in S_X. Scalars c ≥ 0 commute with ∨ and ∧. For c < 0, use negation. ∎

**Lemma 2 (key identity).** For all real a, b:
max(0,a)·max(0,b) = max(0, min(ab, ab + (a+b)(1+a²+b²))).

*Proof.* Write T = ab + (a+b)(1+a²+b²).
* If a, b ≥ 0: T ≥ ab, so the min is ab ≥ 0. Both sides are ab.
* If exactly one of a, b is negative: ab ≤ 0, so the min is ≤ 0. Both sides are 0.
* If a, b < 0: |a+b| = |a|+|b|. Also ab ≤ (|a|+|b|)²/4 = |a+b|·(|a|+|b|)/4 ≤ |a+b|(1+a²+b²), using |a| ≤ (1+a²)/2. Hence T = ab − |a+b|(1+a²+b²) ≤ 0, and both sides are 0. ∎

(`check.py` also tests this numerically.)

**Proposition 3.** S_X is closed under products. So S_X is a unital f-subalgebra of ℝ^X. It is also closed under composition with polynomial maps: if G ∈ S_Y and A : X → Y is polynomial, then G∘A ∈ S_X.

*Proof.* Let u ∈ S_X with u ≥ 0, u = ⋁_i⋀_j u_ij. Then u = u ∨ 0 = ⋁_i ⋀_j (u_ij ∨ 0) by distributivity. Let v ≥ 0 be represented the same way. Multiplication by a nonnegative number is monotone. So for nonnegative families (max_i A_i)(max_k B_k) = max_{i,k} A_iB_k, and similarly for min. Hence uv = ⋁_{i,k} ⋀_{j,l} (u_ij∨0)(v_kl∨0). By Lemma 2, each factor (u_ij∨0)(v_kl∨0) is 0 ∨ (P ∧ P′) with P, P′ polynomials, so it lies in S_X. By Lemma 1, uv ∈ S_X. For general f, g, write f = f⁺ − f⁻ with f⁺ = f∨0 and f⁻ = (−f)∨0, both in S_X. Expand fg into four products of nonnegative elements and apply Lemma 1. Composition: substitute A into every q_ij. ∎

**Lemma 4.** ISD(n)_u = { g ∈ S_{[0,1]^n} : g([0,1]^n) ⊆ [0,1] }.

*Proof.* ⊆: ρ(q) = (q∨0)∧1 lies in S, so a sup–inf of the ρ(q_ij) lies in S (Lemma 1). ⊇: let g = ⋁⋀ q_ij take values in [0,1]. Then g = ρ(g). ρ is a nondecreasing map ℝ → ℝ, so it commutes with max and min. Hence g = ⋁⋀ ρ(q_ij) ∈ ISD(n)_u. ∎

**Theorem 1.** FR_n = ISD(n)_u for every n ≥ 1.

*Proof.* ISD(n)_u ⊆ FR_n is Theorem 5.1(1) of the source. For FR_n ⊆ ISD(n)_u, prove t̃ ∈ S_{[0,1]^n} by induction on terms t:
* x̃_i and 0̃ are polynomials.
* (t*)~ = 1 − t̃.
* (t_1⊕t_2)~ = (t̃_1 + t̃_2) ∧ 1.
* (δ_α t)~ = α t̃.
* (t_1·t_2)~ = t̃_1 t̃_2.

All of these lie in S by Lemma 1 and Proposition 3. Term functions take values in [0,1], so Lemma 4 gives t̃ ∈ ISD(n)_u. ∎

**Consequence.** Conjecture 5.1 for n holds iff PWP(n)_u ⊆ ISD(n)_u. (The inclusion FR_n ⊆ PWP(n)_u is already known.)

## 3. Exact relation with the Pierce–Birkhoff conjecture

Write PB(n) for "PWP(n) = ISD(n)". Write PB_loc(n) for: for every F ∈ PWP(n) and every compact K ⊂ ℝ^n, F|_K ∈ S_K.

**Theorem 2.** PB(n) ⇒ Conjecture 5.1(n). The cube needs no separate extension theorem.

*Proof.*
1. Let c(t) = min(1, max(0,t)) and r(x) = (c(x_1),…,c(x_n)). Then r : ℝ^n → [0,1]^n is a continuous retraction.
2. ℝ^n is the union of the 3^n closed regions R_s = {x : x_i ≤ 0, or 0 ≤ x_i ≤ 1, or x_i ≥ 1 according to s_i}. On each R_s, r is an affine map L_s.
3. Let f ∈ PWP(n)_u with components p_1,…,p_k. Then F := f∘r is continuous, and at each point it equals one of the finitely many polynomials p_i∘L_s. So F ∈ PWP(n).
4. By PB(n), F = ⋁⋀ q_ij on ℝ^n. Restrict to the cube: f ∈ S_{[0,1]^n} with values in [0,1]. Lemma 4 gives f ∈ ISD(n)_u. ∎

This replaces the use of [10] in the source's proof of Theorem 5.1(2). With Mahé's theorem *(cited: PB(n) holds for n ≤ 2; Mahé, Rocky Mountain J. Math. 14 (1984), as cited in the source)*, Conjecture 5.1 holds for n ≤ 2.

**Theorem 3.** Conjecture 5.1(n) ⇔ PB_loc(n). Moreover, Conjecture 5.1(n+1) ⇒ Conjecture 5.1(n).

*Proof.*
* (⇐) Let f ∈ PWP(n)_u. Then F = f∘r ∈ PWP(n), as in the proof of Theorem 2. Apply PB_loc to K = [0,1]^n and then Lemma 4.
* (⇒) Let F ∈ PWP(n) and K compact. Choose a box B = ∏[α_i, β_i] ⊇ K and the affine bijection A : [0,1]^n → B. Let m = min_B F and M = max_B F; if M = m, the claim is trivial. Then g = (F∘A − m)/(M − m) ∈ PWP(n)_u, because affine substitution preserves polynomials. So g ∈ ISD(n)_u ⊆ S_{[0,1]^n}. Hence F|_B = m + (M−m)·g∘A^{-1} ∈ S_B (Lemma 1, Proposition 3). Restrict to K.
* Monotonicity in n: let f ∈ PWP(n)_u. Then f∘π ∈ PWP(n+1)_u, where π forgets the last coordinate. If f∘π = ⋁⋀ ρ(q_ij) on [0,1]^{n+1}, set x_{n+1} = 0. ∎

**Theorem 4 (local ⇒ global up to a positive multiplier).** Assume Conjecture 5.1(n+1). Then every F ∈ PWP(n) has an integer N ≥ 0 and polynomials h_ij with (1+|y|²)^N F(y) = ⋁_i ⋀_j h_ij(y) on ℝ^n.

*Proof.*
1. Let the components of F have degree ≤ d, and fix D > d. Then |F(y)| ≤ C(1+|y|)^d.
2. Define Ĝ on ℝ^{n+1} ∋ (z_0, z): Ĝ = z_0^D F(z/z_0) if z_0 > 0, and Ĝ = 0 if z_0 ≤ 0.
3. Ĝ is continuous. For z_0 > 0, |Ĝ| ≤ C z_0^{D−d}(z_0+|z|)^d, which tends to 0 as z_0 → 0⁺, locally uniformly in z.
4. At each point, Ĝ equals 0 or one of the homogenisations p_i^h(z_0,z) = z_0^D p_i(z/z_0). These are polynomials because D ≥ deg p_i. So Ĝ ∈ PWP(n+1).
5. Let w = 1+|y|² and Φ(y) = (1/w, y/w). Φ maps ℝ^n into the compact sphere S = {z_0 = z_0² + |z|²} (checked in `check.py`). Also Ĝ(Φ(y)) = w^{−D} F(y).
6. By Theorem 3 for n+1, Ĝ|_S = ⋁⋀ Q_ij on S. Hence F = w^D ⋁⋀ Q_ij∘Φ.
7. Let M ≥ max(D, deg Q_ij). The factor w^M > 0 commutes with ∨ and ∧. So w^{M−D}F = ⋁⋀ w^M Q_ij(Φ(y)). Each w^M Q_ij(Φ(y)) is a polynomial, since a monomial z_0^a z^β of degree ≤ M pulls back to y^β w^{M−a−|β|}. Take N = M − D. ∎

**GAP (local-to-global).** Two implications are not proved here:
* PB_loc(n) ⇒ PB(n).
* Removal of the multiplier (1+|y|²)^N in Theorem 4.

These are the "results of the following type" that the source asks for at lines 926–928.

## 4. The polyhedral case: proved for all n

**Lemma 5 (structure of PWP(n)_u).** Let f ∈ PWP(n)_u with pairwise distinct components p_1,…,p_k. Let D = ⋃_{i<j} Z(p_i − p_j) ∩ [0,1]^n. Then f = p_{i(U)} on the closure of each connected component U of [0,1]^n \ D. There are finitely many such U *(cited: a semialgebraic set has finitely many connected components)*, and their closures cover the cube. In particular, f is semialgebraic and is a polynomial on each of finitely many closed semialgebraic pieces.

*Proof.*
1. At x ∉ D the values p_j(x) are pairwise distinct, so f(x) = p_i(x) for exactly one i.
2. Let δ = min_{j≠i} |p_j(x) − p_i(x)|. By continuity, near x we have |f − p_i| < δ/3 and |p_j − p_i| > 2δ/3 for j ≠ i. So f = p_i near x.
3. The index is therefore locally constant on [0,1]^n \ D, hence constant on each component U. By continuity f = p_{i(U)} on the closure of U.
4. D is a finite union of proper algebraic hypersurfaces, so it is nowhere dense. Hence the closures cover the cube. ∎

So general members of PWP(n)_u have curved (semialgebraic) interfaces. The polyhedral case is the case where the pieces can be taken to be convex polytopes.

**Theorem 5.** Let f : [0,1]^n → [0,1] be continuous. Let P_1,…,P_m be convex polytopes with ⋃P_i = [0,1]^n, and p_i polynomials with f|_{P_i} = p_i|_{P_i}. Then f ∈ ISD(n)_u = FR_n, for every n.

*Proof.*

*Step 1 (triangulate).*
1. Discard the P_i of dimension < n. The union of the remaining P_i is closed and contains the dense set [0,1]^n \ ⋃_{dim P_i < n} P_i, so it is still the whole cube.
2. Let 𝓗 be the finite set of affine hulls of the facets of the remaining P_i, together with the 2n facet hyperplanes of the cube. The closed cells of the arrangement 𝓗 inside the cube, with their faces, form a polytopal complex.
3. Each n-cell C lies in some P_i. Its interior U is connected and misses every ∂P_i, so U ⊆ int P_i or U ∩ P_i = ∅ for each i. U is covered by the P_i, so U ⊆ int P_i for some i, and then C ⊆ P_i.
4. Triangulate this complex *(cited, standard: every polytopal complex has a simplicial subdivision, e.g. barycentric subdivision of its face poset)*. This gives a finite geometric simplicial complex Δ with |Δ| = [0,1]^n. On each simplex, f is the restriction of a polynomial.

*Step 2 (Billera-type generation; full proof).*
* For each vertex v of Δ, let X_v be the Courant function: affine on each simplex, X_v(v) = 1, and X_v(w) = 0 at the other vertices w.
* X_v is continuous, takes values in [0,1], is piecewise linear, and vanishes on every simplex that does not contain v.
* On a simplex τ, the restrictions X_v|_τ for v ∈ V(τ) are the barycentric coordinates of τ.

Claim: f ∈ ℝ[X_v : v a vertex]. Proof by induction on k = 0,…,n. Suppose f′ is continuous, a polynomial on each simplex, and zero on the (k−1)-skeleton (no condition when k = 0).
1. Let τ be a k-simplex with vertices v_0,…,v_k. Parametrise aff τ by (λ_1,…,λ_k) ↦ v_0 + Σλ_i(v_i−v_0). Then f′|_τ becomes a polynomial g(λ).
2. g vanishes on the facet {λ_i = 0} of τ. This facet is a relatively open piece of a hyperplane, so g vanishes on the whole hyperplane and λ_i divides g. Likewise λ_0 = 1 − Σλ_i divides g.
3. These linear factors are pairwise non-associate, so g = λ_0⋯λ_k·h(λ_1,…,λ_k), since ℝ[λ] is a UFD. For k = 0, set g = f′(v_0) and take the product to be X_{v_0}.
4. Put Φ_τ = (∏_{v∈V(τ)} X_v)·h(X_{v_1},…,X_{v_k}). Then Φ_τ = f′ on τ.
5. Φ_τ ≡ 0 on every simplex ρ that does not contain τ, because some X_v with v ∈ V(τ) vanishes on ρ. In particular Φ_τ vanishes on every other simplex of dimension ≤ k.
6. So f″ = f′ − Σ_{dim τ = k} Φ_τ is continuous, a polynomial on each simplex, and zero on the k-skeleton.

After k = n the remainder is 0. Hence f = Σ_τ Φ_τ is a real polynomial in the X_v.

*Step 3 (the generators are in ISD).* Each X_v is a continuous piecewise linear function [0,1]^n → [0,1] with finitely many affine pieces. It uses real coefficients. By the McNaughton-type theorem for Riesz MV-algebras *(cited: Di Nola–Leuştean [9], as stated in the source at lines 76–79)*, X_v is the term function of a Riesz MV-term. Riesz MV-terms are fMV-terms without ·, with the same interpretation in [0,1]. So X_v ∈ FR_n = ISD(n)_u ⊆ S_{[0,1]^n} (Theorem 1). An alternative reference for X_v ∈ S is the max–min representation theorem for piecewise linear functions on convex domains *(cited: Ovchinnikov 2002)*.

*Step 4.* By Proposition 3, f ∈ S_{[0,1]^n}. f takes values in [0,1], so Lemma 4 gives f ∈ ISD(n)_u. Theorem 1 gives f ∈ FR_n. ∎

The construction is explicit given max–min formulas for the X_v. In that case f = ⋁⋀ of explicit polynomials, obtained by expanding with Lemma 1 and Lemma 2.

**Corollary 6.** Let f ∈ PWP(n)_u have components p_i. Suppose that for all i ≠ j with p_i ≠ p_j, Z(p_i−p_j) ∩ [0,1]^n lies in a finite union 𝓗 of hyperplanes. Then f ∈ ISD(n)_u = FR_n. One example: every difference p_i − p_j is a product of affine factors and of factors with no zero in the cube.

*Proof.*
1. Each nonempty set [0,1]^n ∩ (open chamber of 𝓗) is convex and avoids the set D of Lemma 5. So it lies in one component U, and f is a single polynomial on its closure, which is a convex polytope.
2. These closures cover the cube, since the complement of ⋃𝓗 is dense.
3. Apply Theorem 5. ∎

**Where the classical hyperplane argument needs care (n ≥ 3, or many cells).** For two adjacent cells with a common facet in ℓ = 0, p_i − p_j = ℓ^k q. With only two pieces separated by a full hyperplane, this gives f = p_j + q·(ℓ∨0)^k ∈ S directly (Proposition 3). With many cells, the hyperplane ℓ = 0 runs on through other cells, so the correction term q·(ℓ∨0)^k changes f there too. Repairs must be localised to stars of faces. Step 2 does this: the products ∏_{v∈τ} X_v are supported on the star of τ, and the divisibility λ_0⋯λ_k | g is the multi-facet version of "ℓ^k divides p_i − p_j". For curved interfaces, no such localising generators are available. If h is an irreducible factor of p_i − p_j, then (h∨0) is not supported near the interface: Z(h) may cross other pieces or have extra components. This is exactly where PB_loc(n), n ≥ 3, is hard.

## 5. Failed or abandoned attempts

* *Local-to-global via a rational compactification inside ℝ^n.* A rational homeomorphism of ℝ^n onto a bounded set with rational inverse would give PB_loc(n) ⇒ PB(n). For n = 1 such maps are Möbius maps and cannot have bounded image. Theorem 4 goes up one dimension, to a sphere in ℝ^{n+1}, instead. That costs the multiplier (1+|y|²)^N, because the degrees of the Q_ij are not controlled by D.
* *Bounding deg Q_ij by D on the sphere* through the relation z_0 = z_0² + |z|². This relation only trades degree 1 for degree 2 and cannot lower degrees in general. Abandoned.
* *A homogeneous representation on the cone over a compact section,* using a piecewise linear norm ν to homogenise the Q_ij. This yields ν(1,y)^{E−D}F ∈ ISD(n), again with a multiplier, now ν ≥ 1. It does not remove the multiplier.
* *A direct max–min formula (Ovchinnikov type) with polynomial pieces.* The piecewise linear proof uses that affine pieces are comparable along segments. This fails for polynomial pieces, so Step 2 replaces it with ring generation.

## 6. What remains

* Conjecture 5.1(n) for n ≥ 3 ⇔ PWP(n)_u ⊆ ISD(n)_u ⇔ PB_loc(n). This is open for general semialgebraic interfaces. **GAP**
* Known implications: PB(n) ⇒ Conj 5.1(n) ⇒ Conj 5.1(n−1), and Conj 5.1(n+1) ⇒ weak PB(n) with the multiplier (1+|y|²)^N.
* Missing: local ⇒ global (the source's lines 926–928), and removal of the multiplier. **GAP**
* Proved for all n:
  * FR_n = ISD(n)_u.
  * Polyhedral pieces (Theorem 5).
  * Hyperplane-contained difference zero sets (Corollary 6).
* Literature note from the README, not checked here: Lai–Lim (arXiv:2507.07976) prove PB for splines on ℝ^n. That would give Theorem 5 through Theorem 2's mechanism. The proof above is independent of it.

## Handoff

* **Goal:** settle as much of Conjecture 5.1 (ISD(n)_u = FR_n = PWP(n)_u, n ≥ 3) as possible.
* **Assumptions:**
  * Definitions as in the source. The "∀a ∈ ℝ^n" in Def. 5.2 is read as a ∈ [0,1]^n.
  * Cited results:
    * Mahé's theorem (PB for n ≤ 2).
    * The Di Nola–Leuştean piecewise linear normal form for Riesz MV-algebras, or Ovchinnikov's max–min theorem.
    * Existence of triangulations of polytopal complexes.
    * Finiteness of the connected components of semialgebraic sets.
* **Result:**
  * FR_n = ISD(n)_u for all n (Theorem 1).
  * Conjecture 5.1(n) ⇔ PB_loc(n) (Theorem 3).
  * PB(n) ⇒ Conjecture 5.1(n) via the clamp retraction (Theorem 2).
  * Conjecture 5.1(n+1) ⇒ PB(n) up to a (1+|y|²)^N multiplier (Theorem 4).
  * Polyhedral case proved for all n (Theorem 5, Corollary 6).
  * The full conjecture for n ≥ 3 stays open: it is PB_loc(n).
* **Failed attempts:** see §5.
* **Evidence:** this file and `check.py` (numerical check of Lemma 2, a divisibility example for Step 2, and the sphere identity of Theorem 4).
* **Replay:** `python3 -I check.py`. Expected output: `identity failures: 0`, `remainder: 0`, `sphere relation: 0`.
* **Next test:**
  1. Try to remove the multiplier in Theorem 4. Example question: does w^N F ∈ ISD(n) with w = 1+|y|² force F ∈ ISD(n) when F ∈ PWP(n)?
  2. Try PB_loc(3) for one curved interface, e.g. f = p on {h ≥ 0} and f = p + h^k q on {h ≤ 0} with h irreducible and Z(h) ∩ cube smooth and connected. Is f = p + (−1)^k q·((−h)∨0)^k? This holds iff the sign of h separates the pieces on the whole cube. Find the first case where it does not.
