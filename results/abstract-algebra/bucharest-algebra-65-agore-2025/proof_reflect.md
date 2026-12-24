# ALGEBRA-65 — reflection route (positive direction)

Problem (Agore–Chirvasitu, arXiv 2503.06280, Remark 3.3): is the category HBr of all
(not necessarily cocommutative) Hopf braces over a field k complete?
The paper proves HBr accessible (Thm 3.1) and that complete, cocomplete and locally
presentable are equivalent for HBr (Cor 3.2).

**Status of this file.**

* The reflection route fails, and this is now proved. Theorem 1: the Coalg-limit of
  Hopf braces, with its induced pair of Hopf structures, need not be a Hopf brace. The
  certificate is exact arithmetic and can be replayed.
* Consequences, also proved: HBr is not reflective in 2Halg. The brace axiom cannot be
  rewritten as an equation of natural coalgebra maps. Limits in HBr, if they exist, are
  not computed in Coalg. The forgetful functor HBr → Coalg is a right adjoint only if
  HBr is not complete.
* Reduction, proved by elementary means: HBr is complete ⇔ cocomplete ⇔ has binary
  coproducts ⇔ condition (J) (Theorem 3). Condition (J) says that the brace sub-objects
  of a 2Halg-product of braces are upward directed.
* Open: (J) itself. The main question is **not** settled here. Every test of (J) run
  here passed, but the test examples are degenerate (§6).

Not peer reviewed.

---

## 0. Conventions

**2Halg.** As in the paper, 2Halg is the category of coalgebras (H, Δ, ε) with two Hopf
algebra structures (H, ·, 1, S) and (H, ∘, 1, T). The two structures share the coalgebra
and the unit. Morphisms are linear maps that are morphisms for both Hopf structures.
HBr ⊂ 2Halg is the full subcategory defined by the brace identity

  (B) a∘(bc) = (a₁∘b) S(a₂) (a₃∘c).

**Sub-2Halg.** A *sub-2Halg* of P is a subcoalgebra that contains 1 and is closed under
·, ∘, S and T. A *brace sub* of P is a sub-2Halg that satisfies (B). A *2-Hopf ideal* is
the kernel of a surjective 2Halg map. Equivalently, it is a coideal that is a two-sided
ideal for both · and ∘ and is stable under S and T.

**Defect.** For P in 2Halg put D(a,b,c) := a∘(bc) − (a₁∘b)S(a₂)(a₃∘c).

Facts used throughout, all elementary:

* (F1) **Limits in 2Halg.** The forgetful functor 2Halg → Coalg creates limits (paper,
  Thm 2.2: monadic). Directly: let L = lim U(B_i) in Coalg. The maps
  L⊗L → B_i⊗B_i → B_i form cones. They induce unique coalgebra maps ·, ∘ : L⊗L → L, and
  the Hopf axioms that are equations of coalgebra maps hold by joint monicity. For the
  finite-dimensional case used below, the antipodes are written out explicitly in §2.
  Bialgebra maps between Hopf algebras preserve antipodes. Hence L is the product in
  2Halg.
* (F2) **Joint monicity.** The projections p_i : L → B_i are jointly monic in Coalg. They
  are *not* jointly injective as linear maps.
* (F3) **Images.** Images of 2Halg maps are sub-2Halgs. The identity (B) passes to
  quotients: if π : P ↠ Q is a 2Halg map, then π∘D_P = D_Q∘π^{⊗3}. (B) also passes to
  sub-2Halgs, because they are subspaces. Hence **images and sub-2Halgs of braces are
  braces.**

**Correction to the brief.** "k² ⊓ k² = k⁴" holds in *cocommutative* coalgebras only. In
Coalg, the product of the finite-dimensional coalgebras C and D is (C* ∗ D*)°. This is
the finite dual of the free product of the dual algebras. For C = D = k² it contains
matrix coalgebras M₂(k)*: take two non-commuting rank-one idempotents in M₂(k). The
remark that the projections are not jointly injective remains true.

## 1. Equalizers and coequalizers exist in HBr

**Proposition 1.**
(a) HBr has equalizers, computed in Coalg.
(b) HBr has coequalizers, computed in 2Halg.

*Proof (a).* Let f, g : B → B′ be brace maps. Let E be the sum of all subcoalgebras of B
contained in ker(f−g); this is the Coalg-equalizer. E·E and E∘E are subcoalgebras
(images of E⊗E under coalgebra maps), and f, g agree on them. Also 1 ∈ E. S(E) is a
subcoalgebra because S is an anti-coalgebra map, and fS = Sf; the same holds for T.
Hence E is a sub-2Halg, and it is a brace by (F3). A brace map h : X → B with fh = gh has
image a subcoalgebra inside ker(f−g), so h factors uniquely through E. ∎

*Proof (b).* W := (f−g)(B) is a coideal:
Δ(f−g)(b) = (f−g)(b₁)⊗f(b₂) + g(b₁)⊗(f−g)(b₂).
W is also S- and T-stable. Let I be the closure of W under the following operations:
sums, x ↦ uxv, x ↦ u∘x∘v, S and T. Each operation sends coideals to coideals. Hence I is
the smallest 2-Hopf ideal containing W. B′/I is a brace by (F3), and it is clearly the
coequalizer. ∎

So in HBr, **completeness ⇔ existence of products**, and
**cocompleteness ⇔ existence of coproducts**.

## 2. Theorem 1 — Coalg-limits of Hopf braces are not braces

**Theorem 1.** Let H₄ be Sweedler's 4-dimensional Hopf algebra,
⟨g, x | g² = 1, x² = 0, xg = −gx⟩, with Δg = g⊗g, Δx = x⊗1 + g⊗x and S(x) = −gx.
Let

* B₁ = (H₄*, ·, ·) be the trivial brace (a∘b = ab);
* B₂ = (H₄*, ·, ·^op) be the op brace (a∘b = ba).

Both are Hopf braces. For B₂ this uses the bijective antipode: the antipode of ·^op is
S⁻¹. Let L = B₁ ⊓ B₂ be their product in Coalg, equivalently in 2Halg by (F1), with the
induced structures. Then **L does not satisfy (B).**

*Dual model.* Put A := B₁* ∗ B₂* = H₄ ∗ H₄, the free product of algebras. Then
L = A°, the finite dual, for the following reason. For every coalgebra C,

Coalg(C, A°) ≅ Alg(A, C*) ≅ Alg(B₁*, C*) × Alg(B₂*, C*) ≅ Coalg(C, B₁) × Coalg(C, B₂).

The last step holds because the B_i are finite-dimensional.

The structure maps are defined on A and transposed to A°:

* Δ_• : A → A⊗A is the algebra map extending Δ_{H₄} on both copies. Its transpose is
  the induced product · of L.
* Δ_∘ : A → A⊗A is the algebra map extending Δ on copy 1 and Δ^cop on copy 2. Its
  transpose is ∘.
* S_A is the anti-algebra map extending S on both copies. Its transpose is the antipode
  of (L, ·).

These maps satisfy the cone conditions with the projections p_i (the transposes of
B_i* → A), so by uniqueness they are the induced structures.

For φ ∈ A, write Δ_•φ = φ₍₁₎⊗φ₍₂₎ and Δ_∘φ = φ¹⊗φ². Unwinding the definitions gives

⟨D(a,b,c), φ⟩ = ⟨a⊗b⊗c, R(φ) − Λ(φ)⟩,

where

* Λ(φ) = φ¹ ⊗ φ²₍₁₎ ⊗ φ²₍₂₎, an algebra map;
* R(φ) = φ₍₁₎¹ S(φ₍₂₎) φ₍₃₎¹ ⊗ φ₍₁₎² ⊗ φ₍₃₎², not an algebra map.

*Computation.* Take y in copy 2 and x in copy 1. Then

R(yx) = y₂x₁S(x₃)S(y₃)y₅x₄ ⊗ y₁x₂ ⊗ y₄x₅ and Λ(yx) = y₃x₁ ⊗ y₁x₂ ⊗ y₂x₃.

These differ because in A the letters y and x do not commute. (For xy the two sides
agree: S(x₃)x₄ cancels.)

*Witness.* Let ρ : A → M₂(k) be the algebra map defined as follows:

* copy 1: g ↦ diag(1,−1), x ↦ E₂₁ (the standard 2-dimensional H₄-module);
* copy 2: the same module conjugated by P = [[1,1],[1,2]].

The matrix coefficients ρ_ij are elements of A° = L. Take φ = x₂x₁, meaning x of copy 2
times x of copy 1. With 0-based indices,

**⟨D(ρ₀₀, ρ₀₀, ρ₀₁), φ⟩ = −32 ≠ 0.**

Hence D ≠ 0 in L. The script also checks the following:

* R = Λ on all words of length ≤ 2 inside a single copy. This is the brace identity of
  B₁ and B₂ themselves, and it tests the implementation.
* R − Λ is nonzero on exactly the mixed words y·x with y ∈ {x, gx} of copy 2 and
  x ∈ {x, gx} of copy 1.

Replay: `python3 reflect_check.py`. It is pure Python, uses exact integers and runs in
under 1 s. ∎

**Corollary 1.**
(i) HBr is not closed under products in 2Halg. Hence HBr is **not reflective** in
2Halg: a reflective full replete subcategory is closed under all limits that exist in
the ambient category. The same holds in any full subcategory 𝒦 ⊂ 2Halg that contains
HBr and is closed under products.

(ii) **No equational reformulation via coalgebra maps.** Let F : 2Halg → Coalg be any
functor, and let α, β : F ⇒ U be natural transformations into the underlying-coalgebra
functor. Then {H : α_H = β_H} is closed under limits in 2Halg, because
p_i α_L = α_{B_i}F(p_i) = β_{B_i}F(p_i) = p_i β_L and the p_i are jointly monic.
Hence HBr is not cut out of 2Halg by any family of such equations, whatever the domain
functors F. This covers Galois-type maps H⊗H → H whose target coalgebra is U(H). It
also covers any target functor G that sends limit cones to jointly monic families; G
need not preserve limits.

(iii) If the product B₁ × B₂ exists in HBr, the comparison map to L is not an
isomorphism. So limits in HBr are not created, and not preserved, by HBr → Coalg or by
HBr → 2Halg. In particular: **if HBr is complete, then HBr → Coalg has no left adjoint**,
so there are no free Hopf braces on coalgebras. Conversely, if HBr → Coalg were a right
adjoint, B₁ × B₂ could not exist and HBr would be incomplete.

(iv) The suggested "smallest brace-coideal" quotient does not exist in general. Every
quotient of L that is a brace is a quotient by a 2-Hopf ideal I ⊇ span D(L,L,L). The
intersection of all such I need not be a coideal, and coideals have no smallest element
above a given subspace. Theorem 1 shows the failure is real: if that smallest quotient
existed for products, it would provide a reflection.

**Where the route breaks.** Step (1) of the route is correct: the antipode axiom survives
limits because Hopf is reflective in Bialg. Step (2) is impossible. Theorem 1 shows that
no reflection of HBr exists inside 2Halg, and no reformulation as in (ii) exists. The
obstruction is exactly the one flagged in the brief: R is not a coalgebra map. The
obstruction is real because the Coalg-product of non-cocommutative coalgebras is
(B₁* ∗ B₂*)°, where the letters from the two factors do not commute.

## 3. What limits in HBr would have to be

**Proposition 2.** Let (B_i) be a set of braces and L their 2Halg-product. The product
exists in HBr if and only if L has a largest brace sub. In that case the product is the
largest brace sub E_max, with the maps p_i|E_max. Equivalently, the product exists if
and only if the brace subs of L are upward directed.

*Proof.*

(⇐) The union of a directed family of brace subs is a sub-2Halg, and it is a brace,
because each triple lies in one member. Let X be a brace with brace maps f_i : X → B_i.
The induced 2Halg map X → L has a brace image (F3), so it lands in E_max. It is unique
because E_max ⊂ L is injective.

(⇒) Let Π be the HBr-product. Every brace sub E ⊂ L is a cone (E, p_i|E) of brace maps.
So the inclusion E ↪ L factors as E → Π → L, by uniqueness in L. Hence E is contained in
im(Π → L), which is a brace sub. Directedness: brace subs E₁ and E₂ both lie in the
largest one. ∎

For general limits the same holds with L the 2Halg-limit, using equalizers from
Proposition 1.

## 4. Theorem 3 — reduction of the whole problem

Condition (J): *for every set of braces (B_i), the brace subs of the 2Halg-product
⊓B_i are upward directed.*

**Theorem 3.** The following are equivalent:
(a) HBr is complete;
(b) HBr is cocomplete;
(c) HBr has binary coproducts;
(d) condition (J) holds.

This proof does not use accessibility. It gives an elementary proof of Cor 3.2(a⇔b) of
the paper.

*Proof.*

(a ⇔ d) Proposition 2 and Proposition 1(a).

(b ⇒ c) Trivial.

(c ⇒ d) Let E₁, E₂ be brace subs of L = ⊓B_i. Form the coproduct E₁ ⊔ E₂ in HBr. The
maps p_i|E₁ and p_i|E₂ induce brace maps E₁ ⊔ E₂ → B_i, hence a 2Halg map
u : E₁ ⊔ E₂ → L. Composed with the coproduct injections, u gives coalgebra maps
E_j → L with the same projections as the inclusions E_j ↪ L. By joint monicity (F2) they
are the inclusions. So u(E₁ ⊔ E₂) ⊇ E₁ ∪ E₂, and it is a brace sub by (F3).

(d ⇒ b) Coequalizers exist by Proposition 1(b). For coproducts, let Q = ⊔B_j in 2Halg;
it exists by paper Thm 2.2, since 2Halg is locally presentable. Q is generated as a
2Halg by the images ι_j(B_j): the sub-2Halg they generate is a cone, and its universal
map retracts Q onto it. Let 𝓘 be the *set* of 2-Hopf ideals I of Q with Q/I a brace. Let
u : Q → P := ⊓_{I∈𝓘} Q/I be the induced map, with the product taken in 2Halg. Each
u(ι_j B_j) is a brace sub of P (F3). By (d), the union of all brace subs of P is the
largest brace sub, and it contains every u(ι_j B_j). Hence C := u(Q) is a brace, since it
is generated by those images.

Universality: let f_j : B_j → X be brace maps, and let f : Q → X be the induced 2Halg map.
Then ker f ∈ 𝓘, and the component of u at ker f is Q → Q/ker f. So ker u ⊂ ker f, and f
factors through C. The factorisation is unique because C is generated by the images of
the B_j. ∎

So **the whole problem is condition (J)**. Already the binary, two-factor case decides
everything: (c) needs only binary coproducts. In the proof of (c ⇒ d), (J) for two given
brace subs follows from the existence of one binary coproduct in HBr.

## 5. A partial positive tool (the ∘-closed good part)

For a 2Halg P, let G(P) be the sum of all subcoalgebras C ⊂ P with D(C, P, P) = 0. Since D
is linear in its first argument, G(P) is the largest such subcoalgebra.

**Lemma 4.**
(a) For a ∈ G(P) and all b ∈ P: a∘S(b) = a₁ S(a₂∘b) a₃.
(b) G(P) contains 1 and is closed under ∘.

*Proof (a).* Apply (B) to (a, b₁, S(b₂)):
(a₁∘b₁)S(a₂)(a₃∘S(b₂)) = ε(b)a.
The candidate Y(a,b) = a₁S(a₂∘b)a₃ satisfies the same equation, because ∘ is a
coalgebra map. The equation determines the unknown W(a,b): left-multiplying by
a₁S(a₂∘b₁) recovers it, since a₁S(a₂∘b₁)(a₃∘b₂)S(a₄)W(a₅,b₃) = W(a,b).

*Proof (b).* D(1,b,c) = 0. For a, a′ ∈ G(P), expand ℓ_{a∘a′} = ℓ_a ℓ_{a′}, where
ℓ_a(b) := a∘b. Apply (B) for a′, then (B) twice for a, then (a). The result is
ℓ_{a∘a′}(bc) = ((a∘a′)₁∘b) S((a∘a′)₂) ((a∘a′)₃∘c).
G(P)∘G(P) is a subcoalgebra. ∎

*Use.* Let a ∈ L be in the image of a trivial-brace factor, a = ι₁(u). Then a∘b = ab for
all b ∈ L: both sides are coalgebra maps B₁⊗L → L with equal projections. Likewise a∘b =
ba on an op-brace factor. In both cases D(a, L, L) = 0. By Lemma 4, every element
∘-generated by such images lies in G(L).

Theorem 1 shows that G(L) ≠ L. The question is whether every brace sub lies in G(L). A
positive answer would not by itself give (J), because closure of G(L) under · is not
known.

## 6. Tests of (J) (all negative) and why they are weak

* `join_check.py` (2-dim slot representations, 16 s) and `join_check4.py` (4-dim, 6 min)
  test L = B ⊓ B with B = B₁⊗B₂ (trivial ⊗ op on H₄*). They use two brace subs:
  - E_⊗, the image of B⊗B under (id⊗ε, ε⊗id). Its dual is A → B*⊗B*, where the two
    copies commute.
  - E_diag, the image of the diagonal (id, id). Its dual is A → B*, which identifies the
    copies.

  The defect D(a,b,c) was evaluated for a, b, c drawn from E_⊗ ∪ E_diag on all words of
  length 2. Result: **no defect**. As a control, the slot assignments of a single kind
  give zero, as they must.
* `slot_check.py` (8 s), in the setting of Theorem 1: D(a,b,c) vanishes whenever a ∈ E_⊗,
  for arbitrary b, c ∈ L. It is nonzero for generic a even when b, c ∈ E_⊗. So the
  defect is controlled by the first slot, in line with §5.

These tests are weak, for two reasons.

* They use only triples drawn from E_⊗ ∪ E_diag, not from the ·-products of these
  elements inside the generated sub-2Halg.
* The examples are degenerate. Every generator used is of trivial or op type, that is,
  a∘b = ab or a∘b = ba for all b ∈ L. By §5 these generators, and everything they
  ∘-generate, satisfy D(a, L, L) = 0, so the tested triples could never show a defect.

A real test of (J) needs a non-cocommutative Hopf brace whose ∘ is not built from · and
·^op, and it must include ·-products of the two brace subs.

## 7. Handoff

* **Goal:** completeness of HBr (Remark 3.3).
* **Quantifiers:** HBr is complete iff for every set of braces (B_i), every pair of brace
  sub-2Halgs E₁, E₂ of ⊓_{2Halg} B_i lies in a common brace sub-2Halg (Theorem 3). The
  binary case suffices for coproducts.
* **Result:**
  - Proved: Theorem 1, with its certificate, and Corollary 1. The reflection,
    Coalg-equation and Galois reformulation routes are impossible.
  - Proved: Propositions 1–2, Theorem 3 and Lemma 4.
* **Failed attempt:** reflection of HBr in 2Halg (or in any product-closed category of
  "pre-braces"). It fails at Theorem 1.
* **Proof gap:** condition (J) is unproved and unrefuted.
* **Evidence and replay:** in `solve/ALGEBRA-65/`:
  - `python3 reflect_check.py` (Theorem 1 witness, under 1 s);
  - `python3 join_check.py 2`;
  - `python3 join_check4.py 2`;
  - `python3 slot_check.py`.

  All are pure Python, with exact integers and no dependencies.
* **Next test:** take a non-cocommutative Hopf brace B whose ∘ is not of trivial or op
  type, for example a bicrossed-product or matched-pair brace. Then either:
  - exhibit two brace cones X, Y → B, B, for example the diagonal and the image of B⊗B,
    whose generated sub-2Halg of B ⊓ B has a nonzero defect. This refutes (J) and shows
    that HBr is not complete; or
  - prove that every brace sub of L lies in G(L) and that G(L) ∩ (brace-generated part)
    is ·-closed. This would prove (J).
