# WAVE2_IMAR-3 — Neguț, *W-algebras associated to surfaces*, Conjecture 1.1

Status of this note: partial progress, not peer reviewed. Source used: local text
`source paper 1710.03217.txt` (arXiv:1710.03217v3). No literature search was made.

## 0. Summary

1. **Gap, made precise (§2).** The source proves Conjecture 1.1 only under its
   Assumption B (plus Assumptions A, S). We prove (Lemma 2.1) that Assumption B forces
   K_S torsion-free, b_1(S) = 0, p_g(S) = 0 and H²(S) algebraic. So the source's proof
   cannot apply to any surface with q > 0 or p_g > 0 (abelian, K3, elliptic, general type)
   or with torsion in K_S (Enriques), in any rank. For rational surfaces other than P²
   the source leaves open one clause of Assumption B: that the classes T_c are locally
   free and generate K_M as a ring.
2. **New special case, conditional (§4).** Rank r = 1 on any smooth projective toric
   surface S, in T-equivariant K-theory and then by forgetting T in ordinary K-theory.
   Theorem 4.1 reduces Conjecture 5.7, and so Conjecture 1.1, to the C*×C*-equivariant
   A² case, chart by chart, by localization. The source uses the same A² input
   ([26], its Remark 5.9) in its own proof. Toric S ≠ P² is not covered by the source,
   which says "we expect that the proof … extends to toric surfaces S, although we will
   not prove this fact".
3. **Independent checks of the A² input (§3, §5).** The checks use exact fixed-point
   formulas derived from the source's definitions of Z_1 and Z•_2.
   * Quadratic e–e and f–f relations: proved for all n (Prop. 3.3).
   * The e–f relation: verified symbolically for n ≤ 2 and |d|, |d'| ≤ 1, and at
     exact rational points for n ≤ 4 and |d|, |d'| ≤ 2.
   * All degree-2 shuffle relations, including the flag generators E_(d1,d2), and all
     degree-3 relations among products E_a E_b E_c: verified on K(Hilb^n), n ≤ 3 and
     n ≤ 2 respectively, at one rational point (q1, q2).
4. **Small corrections and a counterexample (§5).** The displayed identity on p. 6 of the
   source, E(0)∗E(1) − E(1)∗E(0) = (1−q1)(1−q2)E(1,0), is false with the source's own
   (2.3) and (2.6). The right-hand side should be (1−q1)(1−q2)E(0,1), and the geometric
   operators obey the corrected form. The naive candidate for e_(d1,d2), the plain
   derived fibre product Z_1 ×_{M×S} Z_1, fails this relation.

## 1. Exact statements copied from the source

These are copied from the PDF text layer and the formulas are re-typed.

**(1.1)** K_M = ⊕_{c2 ≥ ⌈(r−1)/(2r) c1²⌉} K_0(M_(r,c1,c2)), where M_(r,c1,c2) is the moduli
space of stable sheaves on S of rank r and Chern classes (c1, c2). "Fix c1 ∈ H²(S,Z) and an
ample divisor H ⊂ S such that gcd(r, c1·H) = 1" (Assumption A, (4.1)). Then every
semistable sheaf is stable, M is projective, and a universal sheaf U on M × S exists.

**Conjecture 1.1.** "There exists an 'action' of the double shuffle algebra: (1.6) A ↷ K_M
given explicitly in Subsection 5.4."

**Definition 5.2.** "An 'action' of the double shuffle algebra A from (3.1) on K_M refers to an
abelian group homomorphism Φ : A|_{c↦q^r} → Hom(K_M, K_{M×S}) satisfying the following
properties, for any x, y ∈ Hom(K_M, K_{M×S}) and γ ∈ K:
(1) Φ(1) = proj_1^*;
(2) Φ(γx) = (Id_M × multiplication by φ(γ)) ∘ Φ(x);
(3) Φ(xy) = (Id_M × Δ^*) ∘ (Φ(x) × Id_S) ∘ Φ(y);
(4) Δ_* Φ([x,y]/((1−q1)(1−q2))) coincides with the difference of compositions
(Φ(x)×Id_S)∘Φ(y) − (Id_M × swap^*)∘(Φ(y)×Id_S)∘Φ(x)."
Here K = Z[q1^±1, q2^±1]^Sym, and φ : K → K_S sends q1, q2 to the Chern roots of Ω¹_S
((5.7)). The source adds: "we postulate that Φ(x) is induced by a correspondence in
K_{M×M×S} for any x ∈ A."

**Subsection 5.4 (the prescribed action).** The operators are given by correspondences.
* Z_1 = P_{M×S}(U) is the dg scheme of Def. 4.12, supported on {F ⊃_x F'}, and L = F_x/F'_x.
* e_d = (p_+ × p_S)_*(L^d · p_-^*) : K_M → K_{M'×S}   (5.1)
* f_d = det U / ((−1)^r q^{r−1}) · (p_- × p_S)_*(L^{d−r} · p_+^*)   (5.2)
* Z•_k = Z•_2 ×_{Z_1} … ×_{Z_1} Z•_2 is supported on {F_0 ⊂_x … ⊂_x F_k}, with
  L_i = F_i/F_{i−1}.
* e_{d•} = (p_+ × p_S)_*(L_1^{d1} ⋯ L_k^{dk} p_-^*) and
  f_{d•} = (det U)^{⊗k}/((−1)^{kr} q^{k(r−1)}) (p_- × p_S)_*(L_1^{d1−r} ⋯ L_k^{dk−r} p_+^*)
  ((5.18), (5.19)).
* Φ(E_{d•}) = e_{d•} and Φ(F_{d•}) = f_{d•} ((5.20), (5.21)).
* e_{−k,n} = q^{gcd(k,n)−1} e_{(d1,…,dk)} and e_{k,n} = q^{gcd(k,n)−1} f_{(d1,…,dk)}, with
  d_i = ⌈ni/k⌉ − ⌈n(i−1)/k⌉ + δ_{ik} − δ_{i1} ((5.22), (5.23)).
* e_{0,±k} is multiplication by a coefficient of ∧•(U^{±1}/(z^{±1} q^{−δ±}))^{±1} ((5.24)).

**Conjecture 5.7.** "For any lattice points (n,k) and (n',k'), we have
[e_{n,k}, e_{n',k'}] = Δ_*( Σ_{v convex path} φ(p^{n,n1,…,nt,n'}_{k,k1,…,kt,k'}(q1,q2)) · e_{n1,k1} ⋯ e_{nt,kt}|_Δ )
(5.26)." Here p^{…}_{…} are the structure constants of A in (5.25)/(3.11).
**Proposition 5.8.** "Conjectures 1.1 and 5.7 are equivalent."

**Assumption S (4.27):** ω_S ≅ O_S, or c1(ω_S)·H < 0.

**Assumption B (5.32)–(5.34).** "The Kunneth decomposition K_{S×S} ≅ K_S ⊠ K_S holds, and the
class of the diagonal splits up as [O_Δ] = Σ_c l_c ⊠ l^c ∈ K_S ⊠ K_S … [U] = Σ_c [T_c] ⊠ l_c …
Finally, we assume that {T_c} … are actually locally free sheaves on M whose exterior
powers generate K_{M(r,c1,c2)} as a ring, for any c2 ∈ Z."

**What the source proves.**
* Prop. 5.8: Conjecture 1.1 ⟺ Conjecture 5.7.
* §5.13: Conjectures 1.1 and 5.7 "subject to Assumption B", in three cases: Case 1
  (n, n' > 0), Case 2 (n' = 0) and Case 3 (n' < 0, via (5.67)). Every case identifies the
  S-independent coefficients through "the case when S = A² and K-theory is C*×C*
  equivariant, when [26] implies that they coincide with the structure constants in the
  algebra A".
* Assumption B holds for S = P² ([24, Ex. 3.12]). "More generally, all statements of
  Assumption B hold for rational surfaces … except maybe the fact that T_c thus obtained
  are locally free."
* Theorem 1.2 (assuming Conj. 1.1): w_{n,k} = 0 for k > r, for any S under Assumption A
  (Section 6).
* The n = −n' = 1 relation [e(z), f(w)] = δ(z/w) Δ_*((h⁺(z) − h⁻(w))/(1−q^{−1})) "was proved
  in [24] even in the absence of Assumption B" (p. 53).
* The source states: "the full statement of Conjecture 1.1 would follow if one knew that
  the algebra A is contained inside the K-theoretic Hall algebra …, but this fact is open."

## 2. The gap

The full conjecture is open for every (S, r, c1) satisfying A and S for which Assumption B
is not established. Lemma 2.1 shows that this includes all surfaces with q > 0 or p_g > 0
and all surfaces with torsion in K_S.

**Lemma 2.1 (proved).** Let S be a smooth projective surface over C. Suppose the exterior
product map K_S ⊗ K_S → K_{S×S} is an isomorphism and [O_Δ] = Σ_{c=1}^N l_c ⊠ l^c. Then:
(a) K_S is torsion-free and finitely generated;
(b) b_1(S) = 0, so q = 0;
(c) H²(S, Q) consists of algebraic classes; in particular p_g = 0.

*Proof.*
(a) For x ∈ K_S the projection formula gives pr_{2*}(pr_1^* x ⊗ [O_Δ]) = x. Substitute the
decomposition. By flat base change and the Künneth formula for χ,
pr_{2*}(pr_1^*(x l_c) ⊗ pr_2^* l^c) = χ(S, x l_c) l^c. Hence x = Σ_c χ(S, x·l_c) l^c. So
l^1, …, l^N generate K_S, and x ↦ (χ(x l_c))_c is injective into Z^N.
(b), (c) Apply ch : K_{S×S} → H^{ev}(S×S, Q). This is a ring homomorphism with
ch(a ⊠ b) = ch a ⊠ ch b. By Grothendieck–Riemann–Roch,
ch(Δ_* O_S) = Δ_*(td(T_S)^{−1}), and its degree-4 part is the class [Δ]. So
[Δ] = Σ_c (ch l_c ⊠ ch l^c)_{(4)}. Every ch l_c lies in H⁰ ⊕ H²_alg ⊕ H⁴, which is even
degree and of Hodge type (p,p). The Künneth component of [Δ] in H¹ ⊗ H³ is, up to sign,
the Poincaré dual of id_{H¹}. It is nonzero if b_1 > 0, but the right-hand side has no odd
components, so b_1 = 0. The H² ⊗ H² component of [Δ] is, under the Poincaré pairing,
id_{H²}. The right-hand side shows that id_{H²} has image in the span of the
(ch l^c)_{(2)}, which are algebraic. So H²(S, Q) = H²_alg ⊂ H^{1,1}, and p_g = 0. ∎

**Corollary 2.2.**
* Assumption B fails for abelian, bielliptic, K3, properly elliptic and general-type
  surfaces with p_g > 0 or q > 0.
* It fails for Enriques surfaces. There ω_S is 2-torsion and nontrivial. Then
  x = [ω_S] − 1 ≠ 0, because det x = ω_S. Also x² = −2x and x³ = 0 (F³K_S = 0), so 4x = 0.
  This contradicts (a).
* In these cases the source proves neither Conjecture 1.1 nor 5.7. Only Theorem 1.2
  (conditional), the k = 1 relations from [24] and Prop. 5.8 are available.

**Remaining gaps inside the source's own proof** (recorded, not resolved here):
* (G1) The identification of the S-independent constants uses the A² result [26], which
  is not reproved in the source.
* (G2) Case 3 requires 1 − q^a to be invertible (5.68). This is justified by a
  universality argument with framed sheaves of large rank r on P² ("there will be no
  relations between the tautological bundles"), which is only sketched.
* (G3) For rational S ≠ P² the "T_c locally free and generating" clause is not proved.

## 3. The local model: S = A², r = 1, T = C*×C* (exact fixed-point formulas)

Conventions (fixed in `hilb_a2.py`):
* The coordinate functions x, y have characters t1, t2, so Ω¹ at the origin has weights
  q1 = t1 and q2 = t2, and q = q1 q2.
* M = ⊔_n Hilb^n(C²), with fixed points the partitions λ. Q_λ = Σ_{□∈λ} χ_□, where
  χ_(i,j) = t1^j t2^i.
* U_λ = I_λ|^L_0 = 1 − (1−t1)(1−t2) Q_λ.
* T_λ = Q_λ + Q̄_λ/q − (1−t1^{−1})(1−t2^{−1}) Q_λ Q̄_λ.
* Λ(V) := Π_w (1 − w^{−1})^{mult}, which is Λ_{−1} of the dual.

**Lemma 3.1 (virtual tangent spaces; derived from the source's definitions).**
(i) Def. 4.12 gives Z_1 ⊂ P_{M×S}(V) as the zero locus of W^∨ ⊗ O(1), with O(1) = L. So
T^vir Z_1 = T_F M + T_x S + L · U^∨_{(F,x)} − 1.
(ii) Prop. 4.14 gives Z_1 ⊂ P_{M'×S}(W'^∨ ω) cut out by O(−1) → V' ω^{−1}, with O(−1) = L.
So T^vir Z_1 = T_{F'}M' + T_x S − U'_{(F',x)} ω^{−1} L^{−1} − 1.
(iii) By (4.26), π_+ : Z•_2 → Z_1 is the projectivization of W'^∨ω − V'^∨ω + L^{−1}ω. So at
a flag F_2 ⊃ F_1 ⊃ F_0 with L_2 = F_2/F_1 and L_1 = F_1/F_0,
T^vir Z•_2 = T^vir Z_1(F_1 ⊃ F_0) − U_{F_1} ω^{−1} L_2^{−1} − 1 + L_1 L_2^{−1} ω^{−1}.

*Status.* (i) and (ii) follow from the stated zero-locus descriptions, using the relative
Euler sequence T_{P(V)/B} = V^∨ ⊗ O(1) − 1 for P(V) = Proj Sym V. In (iii) the sign and
duality conventions of (4.26) had to be read off a garbled text layer. **GAP (minor):** the
reading is confirmed only by the check below, not by a derivation from (4.19).

*Check C1 (`verify.py`, n ≤ 6).*
* (i) and (ii) agree at every fixed point.
* They give honest T-modules of dimension 2n+2 with no zero weight, as Z_1 = Hilb^{n,n+1}
  is smooth.
* (iii) gives honest modules of dimension 2n+3 with no zero weight at all fixed flags.
  Of the six candidate correction characters tested, only L_1 L_2^{−1} ω^{−1} does this.
  This is consistent with the smoothness of Z•_2 (source Prop. 4.21).

**Corollary 3.2 (fixed-point matrices).** In the basis [O_λ] of K_M and [O_μ] ⊠ 1 of
K_{M×A²} ≅ K_M ⊗ R(T), Thomason localization on the smooth Z_1 and Z•_2 gives:
* e_d[O_λ] = Σ_{μ = λ+□} χ_□^d / Λ(χ_□ Ū_λ − 1) [O_μ];
* f_d[O_μ] = −Σ_{λ = μ−□} χ_□^{d−1} Λ(T_μ)/(Λ(T_λ) Λ(χ_□ Ū_λ − 1)) [O_λ]
  (r = 1, det U = O);
* e_(d1,d2)[O_λ] = Σ_{λ ⊂_α μ ⊂_β ν} β^{d1} α^{d2} / Λ(T^vir Z•_2 − T_λ − T_0 S) [O_ν].
The trivial weight in χŪ_λ − 1 cancels; this was checked in code.

**Proposition 3.3 (proved for all n).** Let c(z1, z2) = (z1 − q1 z2)(z1 − q2 z2)(z2 − q z1) s(z1, z2)
with s a symmetric Laurent polynomial, and write c = Σ c_ij z1^i z2^j. Then
Σ c_ij e_i ∘ e_j = 0 on K_M. The analogous statement holds for f with z1 ↔ z2.

*Proof.* Put A(λ, χ) = 1/Λ(χŪ_λ − 1). The coefficient of [O_ν] in Σ c_ij e_i e_j [O_λ] is the
sum over orders of adding the two boxes of ν/λ:
Σ_{(α,β)} c(β, α) A(λ, α) A(λ+α, β), where α is added first.
Since U_{λ+α} = U_λ − (1−t1)(1−t2)α, we get A(λ+α, β) = A(λ, β) g(β/α) with
g(x) = (1 − 1/x)(1 − q/x)/((1 − q1/x)(1 − q2/x)).
* If only one order is possible, β = q1α or β = q2α, and then c(β, α) = 0.
* Otherwise both orders occur and β/α ∉ {q1, q2, q1^{−1}, q2^{−1}}. Put x = β/α. Then
  c(β,α) g(x) = α³ s (1 − qx)(x − 1)(x − q) = −c(α,β) g(1/x), so the two terms cancel.
The f-case is the same computation with the transposed matrices. ∎

This is the full set of degree-2 relations among the E_(d) in S ⊗ F, by the computation
c(z1,z2)/c(z2,z1) = −ζ(z2/z1)/ζ(z1/z2). Relations of this kind are also stated in [24] for
every S (source p. 41).

## 4. Rank one on smooth projective toric surfaces

**Theorem L (cited input; not reproved).** Take S = A² with C*×C* acting, and
M = ⊔_n Hilb^n(C²), the rank-1 framed sheaves on P². With e_{n,k} defined by (5.18)–(5.24),
relation (5.26) holds in localized equivariant K-theory, where Δ_* is multiplication by
(1−q1)(1−q2) and p are the structure constants of A. Source, Remark 5.9: "we showed in [26]
that Conjecture 1.1 holds and the generators E_{n,k} correspond to the operators e_{n,k}". The
source's own proof under Assumption B uses this same input (Case 1, line 3469; Case 3,
line 3583).

**Theorem 4.1 (proved modulo Theorem L and the standard facts S1–S3 below).** Let S be a
smooth projective toric surface with torus T and fixed points p_1, …, p_m. Take r = 1, any
c1 = c1(L) with L T-linearized, M(1,c1,n) ≅ S^{[n]}, and U = L ⊠ I_Z.
Then the T-equivariant form of Conjecture 5.7 holds. After forgetting T, Conjecture 5.7
holds, and so (Prop. 5.8) Conjecture 1.1 holds for (S, r = 1, c1).

Standard facts used:
* (S1) For a smooth projective T-variety X with finitely many fixed points, K_T(X) is a free
  R(T)-module (Białynicki-Birula decomposition). Its restriction to K_T(X^T) is injective
  after ⊗ Frac R(T) (Thomason localization), and pushforward is computed by the
  fixed-point formula.
* (S2) For the derived zero locus Z of a T-equivariant section of a bundle E on a smooth Y,
  with isolated T-fixed points of the support and T^vir = T Y − E having no zero weight
  there, the pushforward of O_Z^vir localizes with weights Λ(T^vir_z)^{−1}. This is
  K-theoretic virtual localization. It is needed only for Z•_k with k ≥ 3; Z_1 and Z•_2
  are smooth schemes under Assumption S (source Props. 4.20–4.21).
* (S3) Factorization of nested Hilbert schemes. If a fixed flag of subschemes has the same
  parts Z^(j) at the points p_j, j ≠ i, and differs only at p_i, then
  T_{Z} S^{[n]} = ⊕_j T_{Z^(j)} U_j^{[n_j]}, where U_j ≅ A² is the toric chart at p_j. This
  follows from O_Z = ⊕_j O_{Z^(j)} and T = Hom(I_Z, O_Z).

*Proof.*
(1) Assumptions A and S hold. A holds because r = 1. For S, −K_S is the nonzero effective
toric boundary, so K_S·H < 0 for H ample.

(2) Localization. All of S^{[n]} × S^j have finitely many fixed points, so by (S1) every
relation in (5.26) and Def. 5.2 can be checked after restriction to fixed points. The fixed
points of M × S are pairs ((λ^1, …, λ^m), p_i).

(3) Locality of the correspondences. Consider a fixed point of Z•_k over an output point
(F_0, p_i). It is a flag F_0 ⊂_{p_i} … ⊂_{p_i} F_k, so all F_a have the same partitions at
p_j for j ≠ i. By Lemma 3.1 and additivity T^vir(A ×^h_C B) = T^vir A + T^vir B − T C,
T^vir Z•_k = T_{F_k} M + (a character built from U_{F_a}|^L_{p_i}, L_a, T_{p_i}S, ω_{p_i}).
Each U_{F_a}|^L_{p_i} depends only on the p_i-partitions, because ideal sheaves of points
are trivial near p_j ≠ p_i in the derived restriction. By (S3), T_{F_k}M and T_{F_0}M
differ only in the chart-i summand. Hence the fixed-point weight
Λ(T_{(F_0,p_i)}(M × S))/Λ(T^vir) depends only on the chart-i data. It equals the weight of
the A² model of §3 with (q1, q2) replaced by the weights (q1^(i), q2^(i)) of Ω¹_{S,p_i}.
The same holds for the line bundles L_a and for det U = L, whose character at p_i is a
constant ℓ_i. So in the localized fixed-point basis,
e_{n,k} = ⊕_i (e^{(i)}_{n,k} ⊗ Id_{j≠i}), with values in the p_i-component of K(M×S)_loc.
Here e^{(i)} is the A² operator twisted by the line bundle L (see step 5).
e_{0,±k} is multiplication by a function of U|_{p_i}, so it is local in the same way.

(4) Comparison of the two sides of (5.26) at a fixed point (p_a, p_b) of S × S.
* If a ≠ b, the right side vanishes, because Δ_*(·) restricts to 0 off the diagonal. The
  left side is e^{(a)}_{n,k} e^{(b)}_{n',k'} − e^{(b)}_{n',k'} e^{(a)}_{n,k}. These operators
  act on different tensor factors, so the commutator is 0.
* If a = b = i, then Δ_*(γ)|_{(p_i,p_i)} = γ|_{p_i}(1 − q1^(i))(1 − q2^(i)). Every composite
  (e_{n1,k1} ⋯ e_{nt,kt})|_Δ restricts to the product of the chart-i operators, and
  φ(p(q1,q2)) restricts to p(q1^(i), q2^(i)). So the identity at (p_i, p_i) is exactly
  Theorem L for chart i.

(5) Twist by L. The correspondences for U ⊗ L are the same spaces. The new Hecke line is
L ⊗ p_S^*L, the bundles (V, W) become (V⊗L, W⊗L), det(U⊗L) = det U ⊗ L, and
∧•(U L/z) is a rescaled ∧•(U/z). So each e_{a,b} becomes e_{a,b} multiplied on the S-factor
by [L]^b, where b is the second index: Σd_i for the e and f families and ±k for e_{0,±k}.
Relation (5.25) is homogeneous in the second index (Σ k_i = k + k'). By the projection
formula Δ_*(γ)(L^b ⊠ L^{b'}) = Δ_*(γ L^{b+b'}), the twisted family satisfies (5.26) iff the
untwisted family does. At p_i this is a rescaling by ℓ_i^b, which is an automorphism of the
relations of the A² model.

(6) Forgetting T commutes with pullback, proper pushforward, products, Δ_* and φ, which
takes equivariant Chern roots to ordinary ones. So the equivariant relation implies the
non-equivariant one. Prop. 5.8 then gives Conjecture 1.1. ∎

**What is proved unconditionally for these S.**
* All relations involving only the k = 1 generators e_d, f_d, h^±: quadratic relations
  (Prop. 3.3 with step (4)), the e–f relation (already in [24] for every S, re-checked in
  C2), and h–e relations (direct, since h(z)|_μ / h(z)|_λ = ∧•((1−q1)(1−q2)(1−q^{−1})χ/z)
  for μ = λ + □).
* **GAP:** the cubic (Serre-type) relations for all n, and the identification
  e_{d•} = Φ(E_{d•}) for k ≥ 2, are taken from Theorem L. They are checked independently
  only in low degree (§5).

## 5. Finite verifications (`verify.py`, log `verify.log`; exact arithmetic)

The results are listed in the log. "Numeric" means exact rational arithmetic at the stated
rational values of (q1, q2), not floating point. An identity verified at one or two points
of (q1, q2) is a check, not a proof.

* **C1** Tangent spaces: see Lemma 3.1.
* **C2** [e_d, f_{d'}] = (1−q1)(1−q2)(h⁺_{d+d'} − h⁻_{−d−d'})/(1 − q^{−1}), where h^± are the
  coefficients of ∧•(U(q^{−1}−1)/z) expanded at z = ∞ and z = 0. This is the source's p. 53
  formula with Δ_* = (1−q1)(1−q2). Verified symbolically in (q1, q2) for n ≤ 2 and
  |d|, |d'| ≤ 1, and at two rational points for n ≤ 4 and |d|, |d'| ≤ 2.
* **C3** Kernel method. Take a family of shuffle elements: E_(d1,d2) from (2.6), E_i ∗ E_j,
  and E_a ∗ E_b ∗ E_c. Compute every linear relation among them by evaluating the
  symmetrized rational functions at random rational points (exact nullspace). Then apply
  each relation to the geometric operators e_(d1,d2), e_i ∘ e_j and e_a ∘ e_b ∘ e_c on
  K(Hilb^n). The ordering convention Φ(E_i ∗ E_j) = e_i ∘ e_j (apply e_j first) is fixed by
  Def. 5.2(3). Ranges and dimensions are in the log.
* **C4** The displayed identity on p. 6. Symbolically,
  E(0)∗E(1) − E(1)∗E(0) = (1−q1)(1−q2)E_(0,1), not (1−q1)(1−q2)E_(1,0), under (2.3), (2.4)
  and (2.6). The geometric operators satisfy [e_0, e_1] = (1−q1)(1−q2) e_(0,1) for n ≤ 2
  (symbolic), and violate the printed version already on the vacuum.
* **C5** Counterexample to a natural candidate. Define e_(d1,d2) by the plain derived fibre
  product Z_1 ×_{M×S} Z_1, which has virtual dimension 2n+2 and lacks the term
  L_1 L_2^{−1} ω^{−1}. This operator fails [e_0, e_1] = (1−q1)(1−q2) e_(0,1) at n = 0, 1, 2.
  So the extra derived structure of Z•_2 in Def. 4.17 is necessary.

Log (`verify.log`, verbatim):

```
== C1 tangent spaces (n<=6) ==
T_lam honest of dim 2n: True
T Z_1: both descriptions (4.9)/(4.11) agree, honest, dim 2n+2: True
T^vir Z._2 honest of dim 2n+3 at all 218 fixed flags: True
== C2 [e_d, f_d'] = (1-q1)(1-q2)(h+_{d+d'} - h-_{-d-d'})/(1-1/q) ==
numeric (2 points), n<=4, |d|,|d'|<=2: True
SYMBOLIC q1,q2, n<=2, |d|,|d'|<=1: True
== C3 shuffle relations, kernel method ==
deg 2, e-side (E_(d1,d2), E_i*E_j), d in [-1,2]: 32 generators, rank 17 (sampled at 60 points), kernel dim 15, relations failing on K(Hilb^n), n<=3: 0
   rank(products only) = 15  rank(all) = 17
deg 2, f-side (F_i*F_j), d in [-1,2]: 16 generators, rank 15 (sampled at 40 points), kernel dim 1, relations failing on K(Hilb^n), n<=3: 0
deg 3, e-side (E_a*E_b*E_c), a,b,c in [-1,1]: 27 generators, rank 24 (sampled at 60 points), kernel dim 3, relations failing on K(Hilb^n), n<=2: 0
deg 3, e-side (E_a*E_b*E_c), a,b,c in [-1,2]: 64 generators, rank 48 (sampled at 120 points), kernel dim 16, relations failing on K(Hilb^n), n<=2: 0
== C4 the displayed identity on p.6 of the source ==
E(0)*E(1)-E(1)*E(0) - (1-q1)(1-q2)E_(0,1) == 0 : True
E(0)*E(1)-E(1)*E(0) - (1-q1)(1-q2)E_(1,0) == 0 : False
SYMBOLIC n=0: [e0,e1]-D e_(0,1) == 0: True;  [e0,e1]-D e_(1,0) == 0: False; coefficient <(2)|.|vac> of the latter = -q1*(q1 - 1)**2*(q2 - 1)/(q1 - q2)
SYMBOLIC n=1: [e0,e1]-D e_(0,1) == 0: True;  [e0,e1]-D e_(1,0) == 0: False
SYMBOLIC n=2: [e0,e1]-D e_(0,1) == 0: True;  [e0,e1]-D e_(1,0) == 0: False
== C5 naive candidate: e_(d1,d2) from the plain derived fibre product Z_1 x_{M x S} Z_1 (no L_1 L_2^-1 w^-1 term) ==
n=0: max |[e0,e1] - D e^naive_(0,1)| = 100/609
n=1: max |[e0,e1] - D e^naive_(0,1)| = 62500/286839
n=2: max |[e0,e1] - D e^naive_(0,1)| = 7812500/24361533
elapsed 9.7s
```

The kernel dimensions in C3 show that the tested relations are not vacuous:
* degree 2, e-side: 1 quadratic relation among products, plus 14 relations tying the
  flag generators E_(d1,d2) to products;
* degree 3: 3 and 16 relations. The 3 relations in the box [−1,1]³ cannot be multiples
  of the single quadratic relation, whose exponent span is 4.

The six-candidate test for the Z•_2 correction term is in `explore3.py`
(n ≤ 4, 68 flags): only L_1 L_2^{−1} ω^{−1} passes, 68/68.

## 6. Handoff

* **Goal:** Conjecture 1.1 (equivalently 5.7) of arXiv:1710.03217: an "action" of the double
  shuffle algebra A on K_M via the correspondences Z_1 and Z•_k.
* **Assumptions:**
  * Theorem 4.1 assumes Theorem L (A², rank 1, cited from the source's [26]) and the
    standard facts S1–S3.
  * Lemma 3.1(iii) relies on a reading of (4.26) confirmed only numerically.
* **Results:**
  * Lemma 2.1 and Cor. 2.2 (proved): Assumption B excludes q > 0, p_g > 0 and torsion in K_S.
  * Theorem 4.1 (conditional): r = 1 on all smooth projective toric surfaces.
  * Prop. 3.3 (proved, all n): quadratic relations.
  * Checks C1–C5 (finite).
  * Correction to the p. 6 identity of the source.
* **Failed attempts:**
  * Several conventions for the Z•_2 correction term. Only L_1 L_2^{−1} ω^{−1} gives
    honest tangent spaces.
  * The printed identity with E_(1,0) fails.
  * A self-contained all-degree proof of the cubic relations and of e_{d•} = Φ(E_{d•}) for
    k ≥ 2 was not reached: **GAP**.
  * Surfaces without fixed points (K3, abelian, Enriques) are untouched: **GAP**.
* **Evidence:** `solve/WAVE2_IMAR-3/hilb_a2.py`, `verify.py`, `verify.log`; exploratory
  scripts `explore*.py`.
* **Replay:** `cd solve/WAVE2_IMAR-3 && python3 -I verify.py > verify.log`
  (about 10 s).
* **Next tests:**
  1. Prove the cubic relation for all n by the same path-pairing argument used in
     Prop. 3.3, over the 6 orders of three boxes.
  2. Derive T^vir Z•_k for k = 3 and test e_(d1,d2,d3) against E_(d1,d2,d3).
  3. Check Theorem 4.1 directly on Hilb^n(P¹×P¹), n ≤ 2, by global localization.
  4. For K3 or abelian S, test whether the k = 2 relations (5.26) hold on K_M in the
     smallest case M = S^{[1]} = S, using the explicit Z•_2.


## Corrections after a second check

* Gap statement: for rational surfaces the source leaves open only the local freeness of the T_c,
  not generation of K_M (source lines 164-167).
* Theorem 4.1: levels k ≥ 3 use the derived correspondences Z•_k; zero weights at fixed points were
  not checked there. Needed fix: an equivariant étale factorisation plus virtual localisation (GAP
  until written). Step 6 uses surjectivity of K_T(X) → K(X), true for these cellular X. The A² input
  ("Theorem L") is a faithful reading of the source's Remark 5.9 and §5.13; the source's own
  reference for it was not checked.
* Proposition 3.3: Lemma 3.1(iii) follows directly from Definition 4.17 and (4.21) of the source, so
  its "minor gap" is closed.
* The p. 6 identity: a misprint in the final index only; the source's middle expression is correct
  and equals (1 − q1)(1 − q2)E(0,1).
