# ALGEBRA-65 — completeness of the category HBr of Hopf braces: disproved

Source: Agore–Chirvasitu, *On the category of Hopf braces* (arXiv 2503.06280), Remark 3.3:
completeness of HBr is open; HBr is accessible (Thm 3.1(1)); for HBr, complete ⇔ cocomplete ⇔
locally presentable (Cor. 3.2(2)).

**Result.** Let k be a field with char k ≠ 2 and H4 Sweedler's 4-dimensional Hopf algebra.
The trivial Hopf brace T = (H4, ·, ·) and the op Hopf brace O = (H4, ·, ·^op) have **no product in
HBr**. Hence HBr is not complete (it also lacks pullbacks, since k is terminal). By Cor. 3.2(2) of the
paper, HBr is not cocomplete and not locally presentable. HBr does have equalizers (Sec. 2).
The statement of [3, Theorem 3.1] quoted in Remark 3.3 ("HBr is complete") is therefore false.

Status: proof complete, elementary (Sec. 4); two independent exact computations agree with it
(Sec. 5). Not peer reviewed.

---

## 1. Conventions

A Hopf brace is a coalgebra (H, Δ, ε) with two Hopf algebra structures (H, ·, 1, S) and (H, ∘, 1, T)
such that, for all a, b, c ∈ H,

  D(a,b,c) := a∘(bc) − (a₁∘b) S(a₂) (a₃∘c) = 0.

Morphisms (HBr) are linear maps that are Hopf algebra maps for both structures. 2Halg is the category
of such data without the brace identity.

H4 = k⟨g, x | g² = 1, x² = 0, xg = −gx⟩, Δg = g⊗g, Δx = x⊗1 + g⊗x, S(g) = g, S(x) = −gx.

* T = (H4, ·, ∘ = ·) is a Hopf brace: RHS = a₁ b S(a₂) a₃ c = abc.
* O = (H4, ·, a∘b = ba) is a Hopf brace: RHS = b a₁ S(a₂) c a₃ = bca = (bc)∘a; (H4, ·^op) is Hopf with
  antipode S⁻¹.
* q : H4 → H4, g ↦ g, x ↦ 0, gx ↦ 0 (projection onto kZ₂ = k{1, g}) is a Hopf algebra map, and it is
  a brace map T → O: q(a∘_T b) = q(a)q(b) = q(b)q(a) = q(a)∘_O q(b), because the image is commutative.
* ε1 : B → B', b ↦ ε(b)1 is a brace map between any two braces.

## 2. Equalizers exist (computed in Coalg)

Let f, g : B → B' be brace maps. Let E be the largest subcoalgebra of B contained in ker(f − g)
(the sum of all subcoalgebras contained in a subspace is a subcoalgebra contained in it).

* E·E is the image of the coalgebra E⊗E under the coalgebra map m, so it is a subcoalgebra; on it
  f = g, because f(xy) = f(x)f(y) = g(x)g(y) = g(xy). Hence E·E ⊆ E. The same for ∘.
* k1 is a subcoalgebra on which f = g, so 1 ∈ E.
* S(E) is a subcoalgebra (S is an anti-coalgebra map) and fS = S'f = S'g = gS on E, so S(E) ⊆ E.
  The same for T.
* E ⊆ B is a subspace and Δ_E = Δ_B|_E, so the brace identity holds on E.
* A brace map h : D → B with fh = gh has h(D) a subcoalgebra inside ker(f − g), hence h(D) ⊆ E;
  the factorization is unique because E → B is injective.

So E is the equalizer in HBr. Completeness of HBr is therefore equivalent to the existence of all small
products. The one-point object k is terminal (ε is the only coalgebra map to k), so binary products are
pullbacks over k.

## 3. The obstruction in words

The 2Halg product L = B1 ⊓ B2 is the Coalg product with the induced structures; its projections are
jointly monic in Coalg but not jointly injective as linear maps. If a product Q = B1 × B2 exists in
HBr, the canonical map θ : Q → L has a brace image θ(Q), and θ(Q) contains the image of every brace
D → L. So any two brace sub-objects of L must lie in a common brace sub-object. Here two brace
sub-objects of L = T ⊓ O are used:

* E_tens ⊇ I1(T) ∪ I2(O), with I1 = (id, ε1) : T → L and I2 = (ε1, id) : O → L;
* Γ = image of (id, q) : T → L.

The defect D(Γ(x), I1(g), I2(x)) is nonzero. Sec. 4 proves this without building L at all, working
directly in a hypothetical product Q.

## 4. Theorem and proof

**Theorem.** Let char k ≠ 2. There is no Hopf brace Q with brace maps p1 : Q → T, p2 : Q → O such that
the three pairs

  (id, ε1) : T → (T, O),  (ε1, id) : O → (T, O),  (id, q) : T → (T, O)

factor through (p1, p2). In particular T and O have no product in HBr.

*Proof.* Suppose Q exists, with brace maps h1 : T → Q, h2 : O → Q, h3 : T → Q such that

  p1h1 = id, p2h1 = ε1;  p1h2 = ε1, p2h2 = id;  p1h3 = id, p2h3 = q.

Put
  a := h3(x), γ := h3(g), β := h1(g), ξ := h2(x), δ := h2(g).
Because the h_i are coalgebra maps and ·-Hopf maps:

  Δa = a⊗1 + γ⊗a,  Δξ = ξ⊗1 + δ⊗ξ,  γ, β, δ grouplike,  S(a) = h3(−gx) = −γa,  S(γ) = γ.

Define the linear map

  Ω := (p2 ⊗ p1) ∘ Δ_Q : Q → O ⊗ T.

Δ_Q is multiplicative for · and for ∘ (both are bialgebra structures on the coalgebra Q), and p1, p2
are multiplicative for both. So Ω is multiplicative for · = ·⊗· and for ∘ = ∘_O ⊗ ∘_T = (op)⊗(·) on
O ⊗ T. From the projections:

  Ω(a) = p2(a)⊗p1(1) + p2(γ)⊗p1(a) = q(x)⊗1 + g⊗x = g⊗x,
  Ω(ξ) = p2(ξ)⊗1 + p2(δ)⊗p1(ξ) = x⊗1 + g⊗0 = x⊗1,
  Ω(β) = 1⊗g,  Ω(γ) = g⊗g,  Ω(γ∘β) = (g∘_O 1)⊗(g∘_T g) = g⊗1,
  Ω(S a) = −Ω(γ)Ω(a) = −1⊗gx.

With Δ²a = a⊗1⊗1 + γ⊗a⊗1 + γ⊗γ⊗a,

  D(a, β, ξ) = a∘(βξ) − (a∘β)ξ − (γ∘β)S(a)ξ − (γ∘β)γ(a∘ξ).

Apply Ω term by term (xg = −gx):

  Ω(a∘(βξ))       = (g⊗x)∘(x⊗g)           = (xg)⊗(xg)  = gx⊗gx,
  Ω((a∘β)ξ)       = (g⊗xg)(x⊗1)           = gx⊗xg      = −gx⊗gx,
  Ω((γ∘β)S(a)ξ)   = (g⊗1)(−1⊗gx)(x⊗1)     =              −gx⊗gx,
  Ω((γ∘β)γ(a∘ξ))  = (1⊗g)((xg)⊗x)         = xg⊗gx      = −gx⊗gx.

Hence Ω(D(a, β, ξ)) = 4·gx⊗gx ≠ 0, because char k ≠ 2. So D(a, β, ξ) ≠ 0 and Q is not a brace,
a contradiction. If T × O existed in HBr, it would be such a Q (h_i induced by the universal
property). ∎

**Corollaries.**
1. HBr has no product T × O, so it is not complete. Since k is terminal, the pullback of T → k ← O
   does not exist either.
2. By Cor. 3.2(2) of the paper (which uses accessibility, Thm 3.1(1)), HBr is not cocomplete and not
   locally presentable.
3. In terms of L = T ⊓ O (the 2Halg product): the brace sub-objects Γ and E_tens are not contained in
   a common brace sub-object. Already the elements Γ(x) ∈ Γ and I1(g), I2(x) ∈ E_tens give a nonzero
   defect. This is the failure of the directedness condition (J) of proof_reflect.md.

Remarks.
* The proof only uses the Hopf structure of Q and the values of p1, p2 on the six elements; it does
  not need the Coalg product to exist or to be described.
* The argument should adapt to other Hopf algebras H with a grouplike g, a (g,1)-skew primitive x and
  a Hopf map q onto a commutative Hopf subalgebra that contains g and kills x. Only H4 has been
  checked.

## 5. Computational certificates (exact)

All scripts are in this folder. Python: `python3`.

| script | what it checks | output |
|---|---|---|
| `c_hand_check.py` | the four Ω-terms of Sec. 4 in O⊗T | Ω(D) = 4 (gx⊗gx) |
| `c_certificate.py` | T, O are Hopf braces; q is a brace map; D(Γ(x), I1(g), I2(x)) paired with φ = (e^{gx})₂(e^{gx})₁ ∈ A = H4* ∗ H4*, by two independent routes | route 1 (comodule construction): −4 for R − Λ; route 2 (direct Sweedler expansion): +4 for Λ − R; uniform slots (all from Γ, or all from E_tens): zero |
| `c_join_graph.py 300` | random join tests in T ⊓ O and O ⊓ T with slots from Γ, E_tens and their ·/∘ products | many mixed defects; 0 defects with all slots from one brace sub-object |
| `c_sanity_h4.py` | engine reproduces the known failure of the brace identity on generic comodules of T ⊓ O | defect on φ = x₂x₁ |

Model used by the computations: for finite-dimensional B1, B2 the Coalg product is A°,
A = B1* ∗ B2* (free product). A finite-dimensional comodule of L is a space with one B1-coaction and
one B2-coaction. For comodules V1, V2, V3 with M = V1∘(V2·V3), W = (V1∘V2)·V1^∨·(V1∘V3), the defect on
all their matrix coefficients vanishes iff P ρ_W(φ) J = ρ_M(φ) for all φ ∈ A
(J(q,s,u) = Σ_i e_(i,s,i,q,u), P(p,r,t) = Σ_j (p,r,j,j,t)); see `c_engine.py`. The search runs a Krylov
span modulo 1000003; each reported defect is then recomputed exactly over ℤ.

Replay:
```
cd .
PY=python3
$PY c_hand_check.py
$PY c_certificate.py
$PY c_join_graph.py 300
```

## 6. Failed and negative attempts (recorded for completeness)

1. **Self-products B ⊓ B with E_diag and E_tens.** For B = T(H4)⊗O(H4) (tests in join_check.py, join_check4.py) and for the
   8-dimensional exact-factorization brace B8 = k⟨h⟩·H4, (ak)∘y = a y k (`c_b8.py`,
   `c_join_b8.py`), no defect was found, including generic comodules of B8 ⊓ B8 (`c_sanity_b8.py`).
   Reason: these braces are "uniform". Their generators satisfy u∘y = u·y, u∘y = y·u, or
   u∘y = u·σ(y) with σ a 2Halg automorphism of the product, so the defect vanishes against everything.
2. **Small classifications.** Every brace on H4 obtained by transporting along a coalgebra automorphism
   is T or O (`c_braces_h4.py`). On the 8-dimensional coalgebra C8 (H4⊗kZ₂ and its twisted form, which
   turn out isomorphic), transports give finitely many braces up to rescaling (`c_search8.py`); the
   non-trivial ones are of exact-factorization type, and joins showed no defect (`c_family8.py`). On
   k^{S₃}, transports give only trivial braces (`c_kS3.py`).
3. **Useful lemmas found on the way.**
   * If u lies in a cocommutative subcoalgebra C of a 2Halg-limit P of braces, then D(u, P, P) = 0.
     Proof: on C⊗P⊗P both (u,y,z) ↦ u∘(yz) and (u,y,z) ↦ (u₁∘y)S(u₂)(u₃∘z) are coalgebra maps. The
     second needs C cocommutative to reorder u₁…u₆. Both have the same projections, hence they are
     equal. So any obstruction needs a non-cocommutative first slot.
   * More generally, for subcoalgebras C, Y, Z ⊆ P, D(C, Y, Z) = 0 iff
     G(c,y,z) = (c₁∘y)S(c₂)(c₃∘z) is a coalgebra map C⊗Y⊗Z → P.
4. **The decisive change:** use a brace map between *different* braces (q : T → O). The graph Γ is
   T-type in copy 1 and pushes the skew primitive x to 0 in copy 2. This mixes the two brace types
   in a way that E_tens does not, and the defect appears already on generators.

## 7. Next tests

* Decide which colimit fails (e.g. whether T ∐ O exists in HBr) using the equivalence in Cor. 3.2(2)
  or Theorem 3 of proof_reflect.md.
* Describe the product in HBr when it exists (for example, for cocommutative or "uniform" braces).
