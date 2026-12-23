# GEOMETRY-7 — route "resolution / coverings": Colţoiu, arXiv:0905.2343, Conjecture 2

Status: **PARTIAL.** There is no complete proof and no counterexample. The conjecture is proved at
boundary points that are quotient singularities (Theorem A). It is proved for the "topologically small"
components of D near any good-C*-singularity (Theorem C). The cones over curves are among these
singularities. The whole problem is reduced to one precisely stated residual case (Problem S, §6).

Only standard SCV and surface-singularity theory is used. No literature search was done. Cited standard
results:
- (BS/DG) Behnke–Stein and Docquier–Grauert: in a Stein manifold M, an increasing union of Stein open
  subsets is Stein. The proof uses −log of the boundary distance, made sense of by a holomorphic retraction.
- (GR-fin) Let f : Y → Z be a finite holomorphic map with Z Stein. Then Y is Stein.
- (Nar-fin) Narasimhan: let f : Y → Z be finite and surjective with Y Stein. Then Z is Stein.
- (K.Stein) K. Stein (1956): every unbranched covering space of a Stein space is Stein.
- (AN) Andreotti–Narasimhan: in a Stein space with isolated singularities, a locally Stein open set is
  Stein.
- (CT) Colţoiu–Tibăr: suppose π1(link) is infinite. Then the universal covering of U∖{x} is Stein for a
  small neighbourhood U.
- Mumford: a normal surface germ with simply connected link is smooth.
- Grauert: the intersection matrix of the exceptional curve of a resolution is negative definite.
- Holmann: holomorphic slice theorem for proper holomorphic actions of C* with finite stabilisers.
- Oka's lemma: in a locally pseudoconvex domain, −log of the boundary distance in one direction is psh.

## 0. Setting and the reduction (recorded in notes.md, rechecked)

X is a Stein space with dim X = 2, and D = ∪ D_n with D_n ⊂ D_{n+1} Stein open subsets.

1. Normalise. The normalisation map ν is finite. By (GR-fin) each ν⁻¹(D_n) is Stein, and by (Nar-fin) D is
   Stein iff ν⁻¹(D) is Stein. So we may assume X is normal, and then Sing X is discrete.
2. By (AN) it is enough to show that D is locally Stein at every point of ∂D.
3. At a smooth point p ∈ ∂D, take a ball V around p. The sets D_n ∩ V are Stein: an intersection of two
   Stein open subsets of a Stein space is Stein, by the diagonal embedding. By (BS/DG), D ∩ V is then
   Stein.
4. **Remaining case.** x ∈ ∂D is a normal singular point. Let U be a Stein neighbourhood of x that is
   conic, i.e. U∖{x} deformation retracts onto the link L. Set Γ := π1(U∖{x}) = π1(L). Write
   U* := U∖{x}. Since x ∉ D, we have D ∩ U ⊂ U*.

   D ∩ U is a countable disjoint union of its components, so it is Stein iff each component D_0 is Stein.
   For each component D_0 of D ∩ U, the set D_n ∩ D_0 is a union of components of the Stein space
   D_n ∩ U. Hence D_n ∩ D_0 is Stein, and D_0 = ∪_n (D_n ∩ D_0) increases.

   **Invariant of a component:** H(D_0) := image of π1(D_0) → Γ. This subgroup is defined up to
   conjugation.

## 1. Answer to the "1-convex Docquier–Grauert" question (negative, and why)

Let π : Ũ → U be a resolution with exceptional curve E. Then π restricts to a biholomorphism
Ũ∖E ≅ U*. So the union problem in Ũ for open sets avoiding E is literally the original problem.
Nothing is gained unless the geometry near E is used.

The Behnke–Stein mechanism fails at E, and the failure is quantitative. Model E on the zero section of
its normal bundle N. N is negative (Grauert), so for a hermitian metric h of negative curvature,
i∂∂̄ log|w|_h² = −Θ_h(N) > 0 in the base directions. Thus −log dist(·,E) ≈ −log|w|_h is
plurisuperharmonic, not psh, in those directions. As a result:

- Take any open Ω ⊂ Ũ∖E with E ⊂ ∂Ω. Then −log d_Ω for a hermitian metric on Ũ is not psh near E.
  Ω = Ũ∖E itself is the extreme case.
- No "boundary distance on Ũ" can feed the Behnke–Stein limit argument near E.

The retraction argument of Docquier–Grauert needs a Stein ambient manifold. A 1-convex Ũ with E ≠ ∅ is
not Stein, and Ũ∖E is not Stein either (Hartogs extension across x).

**What does work:** run Docquier–Grauert on Stein coverings of U*, and descend. This is §§3–5.

## 2. Theorem A — quotient singularities (complete)

**Theorem A.** Let x ∈ ∂D be a quotient singularity, i.e. (X,x) ≅ (C²/G, 0) with G ⊂ GL₂(C) finite.
Equivalently, Γ is finite. Then D is Stein near x.

*Proof.* Take U = B/G, where B is a G-invariant ball. The quotient map q : B → U is finite, proper and
surjective.
1. By (GR-fin), V_n := q⁻¹(D_n ∩ U) is Stein.
2. V := ∪V_n = q⁻¹(D ∩ U) is an increasing union of Stein open subsets of B ⊂ C². By (BS), V is Stein.
3. q|_V : V → D ∩ U is finite and surjective, because V = q⁻¹(q(V)). By (Nar-fin), D ∩ U is Stein.
   Alternatively, D ∩ U = V/G, and invariant functions separate orbits and give convexity. ∎

The same argument works for any isolated singularity that is the image of a smooth germ under a finite map.

**Proposition A′ (answer to (c)).** Suppose (X,x) is a normal surface germ and f : (C²,0) → (X,x) is a
finite surjective holomorphic germ. Then Γ is finite, so (X,x) is a quotient singularity. Hence "image of a
smooth germ under a finite map" is exactly the class of quotient singularities. Most normal surface
singularities are not of this form, for example cones over curves of genus ≥ 1, simple elliptic
singularities and cusps.

*Proof.*
1. Choose a conic U and a smaller conic U′ ⊂ U, so that U′* ⊂ U* is a homotopy equivalence. Let V′ be
   the component of f⁻¹(U′) through 0, chosen small enough to lie in a ball B ⊂ C².
2. f : V′ → U′ is finite, proper and surjective, of some degree d. Let Δ ⊂ U′ be its branch curve.
3. V′∖f⁻¹(Δ ∪ {x}) → U′*∖Δ is a d-sheeted covering, so its π1-image has finite index.
4. π1(U′*∖Δ) → π1(U′*) is onto, because Δ has real codimension 2. Hence im(π1(V′*) → π1(U′*)) has
   finite index.
5. That map factors through B∖{0}, which is simply connected. So its image is trivial, and Γ ≅ π1(U′*) is
   finite.
6. Conversely, the finite cover of U* that corresponds to Γ extends to a normal germ with simply
   connected link. That germ is smooth by Mumford, so (X,x) = (C²,0)/Γ. ∎

## 3. Theorem B — reduction by coverings (any normal surface singularity)

For a subgroup K ≤ Γ, write U*_K → U* for the connected covering that corresponds to K.

**Theorem B.** Let D_0 be a component of D ∩ U and H = H(D_0).
- (i) **Lifting.** D_0 lifts biholomorphically onto an open set D_0′ ⊂ U*_H. Then
  D_0′ = ∪_n (lift of D_n ∩ D_0) is an increasing union of Stein open sets.
- (ii) **Descent.** If U*_H is Stein, then D_0 is Stein.
- (iii) **Monotonicity.** If H ≤ K and U*_K is Stein, then U*_H is Stein.
- (iv) **Finite-index components.** If [Γ : H] < ∞, then U*_H is again the punctured neighbourhood of a
  normal surface germ (X_H, x_H), so it is not Stein. The problem for D_0 is then equivalent to the same
  problem at (X_H, x_H), for a component whose π1 maps onto π1(link of X_H).

*Proof.*
- (i) This is the lifting criterion. D_n ∩ D_0 ⊂ D_0, so it lifts as well.
- (ii) Apply (BS/DG) inside the Stein manifold U*_H.
- (iii) U*_H is a covering of U*_K. Apply (K.Stein).
- (iv) A finite unbranched cover of U* extends to a finite branched cover X_H → U with X_H normal (for
  example, the normalisation of U in the function field). Lift D_0 by (i); its π1 now maps onto
  π1(U*_H). ∎

**Corollary B1.** Suppose H(D_0) = 1, i.e. D_0 is locally simply connected around x. Then D_0 is Stein:
- If Γ is finite, by Theorem A.
- If Γ is infinite, by (CT) and (ii).

This recovers the survey's remark (lines 196-199) for union domains.

So the union problem at x is equivalent to the conjunction of two statements:
- **(R)** for every component D_0 with [Γ : H] = ∞, U*_H is Stein; it is enough that this holds for the
  H that actually occur;
- **(S)** the surjective case of §6.

## 4. Theorem C — (R) holds for all good C*-singularities

**Definition.** (X,x) is a *good C*-singularity* if it is analytically the germ at the vertex of a normal
surface X₀ with the following data:
- a holomorphic C*-action, with fixed point 0 and λ·y → 0 as λ → 0;
- a continuous psh function ρ ≥ 0 with ρ⁻¹(0) = {0} and ρ(λy) = |λ|^{2m} ρ(y).

Examples:
- Every quasi-homogeneous normal surface singularity: embed X₀ ⊂ C^n with weights w_i and take
  ρ = Σ|x_i^{m/w_i}|², m = lcm w_i.
- Cones = contractions of negative line bundles N → C: take ρ = |w|_h², where log|w|_h² is psh because
  N < 0.
- Quotient singularities: the scalar C*-action commutes with G.
- Brieskorn–Pham singularities, simple elliptic singularities, triangle singularities and ADE
  singularities.

**Theorem C.** Let (X,x) be a good C*-singularity and U = {ρ < ε}. Then U*_K is Stein for every subgroup
K ≤ Γ with [Γ : K] = ∞. The case K = 1 reproves (CT) for this class.

**Corollary C1.** At a good C*-boundary point x, every component D_0 of D ∩ U with [Γ : H(D_0)] = ∞ is
Stein. This holds in particular at cone singularities. If every component has infinite-index image, then
D is Stein near x.

*Proof of Theorem C.* Let Y := X₀∖{0}, which contains U*. Use the R₊ ⊂ C* flow: by homogeneity of ρ,
the inclusion U* ⊂ Y is a homotopy equivalence. So π1(Y) = Γ, and U*_K = {ρ < ε} in Y_K.

Let t ∈ Γ be the class of a free C*-orbit loop θ ↦ e^{iθ}y₀. For any loop β at y₀, the torus
(θ,s) ↦ e^{iθ}β(s) shows that t is central. Since t is central, K⟨t⟩ is a subgroup and

  [Γ : K] = [Γ : K⟨t⟩] · [⟨t⟩ : K ∩ ⟨t⟩].

*Case 1: [Γ : K⟨t⟩] = ∞.* Let Y′ := Y_{K⟨t⟩}.
1. **The action lifts.** The action map C* × Y′ → Y has π1-image ⟨t⟩·K⟨t⟩ = K⟨t⟩. So it lifts to
   C* × Y′ → Y′, which is an action by uniqueness of lifts.
2. **The lifted action is proper.** If y′_n → y′ and λ_n y′_n → z′, then the λ_n stay in a compact set,
   by properness downstairs. So z′ = λy′ for a limit λ.
3. **The quotient is open.** Stabilisers are finite and divide the stabilisers downstairs. By the slice
   theorem, S′ := Y′/C* is a Riemann surface. It is non-compact: the lifted link L′ = {ρ = 1} ⊂ Y′
   covers L with infinite degree, so L′ is non-compact, and L′ → S′ = L′/S¹ is proper.
4. **A nowhere-zero equivariant function.** Let N be the lcm of the stabiliser orders. Then
   Y′/μ_N → S′ is a holomorphic principal C*-bundle. It is trivial because H¹(S′, O*) = 0 on an open
   Riemann surface. This gives W : Y′ → C* with W(λy) = λ^N W(y).
5. **Y′ is Stein.** Φ := (quotient, W) : Y′ → S′ × C* is holomorphic and has finite fibres
   {λy : λ^N = w/W(y)}. It is proper: in a slice chart C* ×_{μ_k} Δ, W = λ^N g(z) with g ≠ 0, so |λ| is
   pinched on compacts. S′ × C* is Stein, so Y′ is Stein by (GR-fin).
6. **The sublevel set is Stein.** ρ is psh on Y′, so {ρ < ε} ⊂ Y′ is Stein: use the exhaustion
   ψ − log(ε − ρ), where ψ is an exhaustion of Y′.
7. U*_K covers this set, so U*_K is Stein by (K.Stein).

*Case 2: [Γ : K⟨t⟩] < ∞ and K ∩ ⟨t⟩ = 1.* This case is **impossible**.
1. Here t has infinite order, and Γ′ := K⟨t⟩ ≅ K × Z has finite index.
2. Projection to the factor ⟨t⟩ gives a homomorphism Γ′ → Z with t ↦ 1. Hence t is non-torsion in
   H₁(Y_{Γ′}; Z).
3. But Y_{Γ′} = X″∖{x″} for the normal germ X″ obtained by extending the finite cover. The C*-action
   lifts to it.
4. λ ↦ λy″ extends to a holomorphic disc Δ → X″ through x″. It lifts to the resolution Ũ″, because a
   meromorphic map from a smooth curve is holomorphic. So t = 0 in H₁(Ũ″).
5. **Lemma H.** For any normal surface germ, H₁(L; Q) → H₁(Ũ; Q) is injective. Proof: in the sequence
   H₂(Ũ) → H₂(Ũ, L) ≅ H²(Ũ) → H₁(L) → H₁(Ũ), the first map is the intersection form on ⊕Z[E_i]. That
   form is negative definite, hence a rational isomorphism, so the next map is zero rationally.
6. By Lemma H, t is torsion in H₁(L″). This contradicts step 2. ∎

**Cones and the survey's C*-mechanism.** For a cone over a curve C of genus g ≥ 1, Γ is the central
extension 1 → ⟨t⟩ → Γ → π1(C) → 1 with Euler number ≠ 0. For g = 0 the singularity is a cyclic quotient,
covered by Theorem A.
- Infinite-index components are Stein by Corollary C1.
- The survey's mechanism (union problem at a cone ⇒ union problem on the projective base) gives nothing in
  dimension 2. The base is a compact curve. A proper open subset of it is Stein, and an increasing open
  cover of a compact curve stabilises. So no counterexample can come from C*-invariant sets.
- The general, non-invariant D_n with infinite-index π1-image are handled by Theorem C. The remaining
  ones fall under (S).

## 5. Status of (R) beyond C*-singularities

Known:
- (R) holds for K = 1 in general, by (CT).
- (R) holds for every infinite-index K at good C*-singularities, by Theorem C.
- (R) holds for K ≤ K₀ whenever U*_{K₀} is Stein, by (K.Stein).

Open in this file: (R) for non-quasi-homogeneous singularities with infinite Γ, and infinite-index K ≠ 1.
Examples are cusp singularities (Sol links) and general graph-manifold links. The natural tool would be the
JSJ/plumbing decomposition: Theorem C's Case 1/Case 2 argument applied to each Seifert piece, with the
pieces patched as in (CT). This was not carried out.

## 6. The residual gap (precise)

**Problem S (surjective local union problem).** Data:
- (X,x) is a normal surface germ with Γ = π1(link) infinite, and U is a conic Stein neighbourhood;
- D_0 ⊂ U* is connected, with x ∈ ∂D_0, and D_0 = ∪_n D_{0,n} is an increasing union of Stein open sets;
- π1(D_0) → Γ is surjective.

Question: is D_0 Stein near x?

By Theorem B(iv), every finite-index component reduces to Problem S on a finite cover. With (R),
Problem S is exactly what remains of Conjecture 2.

**Equivalent form.** Let p : Ũ* → U* be the universal covering, which is Stein by (CT). Then
W := p⁻¹(D_0) is connected and Γ-invariant. W is Stein by (BS/DG) applied in Ũ*. And D_0 = W/Γ. So
Problem S asks: when is the quotient by a free, properly discontinuous Γ-action of a Γ-invariant Stein
union domain Stein? This is the "topologically large" case of the 2-dimensional Grauert–Remmert problem
(survey lines 194-199). The survey notes that there D is already known to be a domain of holomorphy with
the disc property.

Problem S contains genuine cases: D = U∖F for closed sets F ∋ x. The Stein example U∖(curve), by Simha's
theorem, has surjective π1.

Attempts that do not close S:
- (a) **Coverings.** D_0 lifts only to U*_K with K ⊇ H = Γ, i.e. to U* itself, which is not Stein.
- (b) **Finite branched base change.** Replacing (X,x) by a finite branched cover preserves Steinness in
  both directions, by (GR-fin) and (Nar-fin). It does not change the finite-index property for sets like
  U∖F.
- (c) **Orbit distance.** For a good C*-singularity with generating field V, Oka's lemma applied to the
  Stein set Φ⁻¹(D_n) ⊂ Y × C, where Φ(y,ζ) = e^ζ·y, shows that −log δ_{V,D_n} is psh on D_n. Here δ is
  the boundary distance along C*-orbits. Letting n → ∞ gives the decreasing limit −log δ_{V,D}, which is
  psh on D. But δ is bounded only by (1/2m) log(ε/ρ), so this function is not an exhaustion at the vertex
  x. The missing ingredient is a psh function on D_0 that tends to +∞ at x.
- (d) **1-convex −log d (§1).** It fails at E because of the plurisuperharmonicity of −log dist(·,E).

**Next test.** Take the simplest infinite-Γ cone: C an elliptic curve, deg N = −1 (simple elliptic Ẽ₈),
and D_0 = U∖F with F a closed real 3-dimensional Levi-flat set through x that is foliated by curves from
two different pencils. Test whether D_0 can be an increasing union of Stein sets without being Stein, by
computing the hull of a shell {a < ρ < b} ∩ D_0 inside D_n.

## 7. Quantifiers (summary)

- **Proved.** For every Stein surface X, every increasing union D of Stein open sets, and every
  x ∈ ∂D ∩ Sing(X^ν):
  - if x is a quotient singularity, then D is locally Stein at x;
  - if x is a good C*-singularity, then every component of D ∩ {ρ < ε} whose π1-image has infinite index
    is Stein;
  - for every normal x with infinite Γ, every component with trivial π1-image is Stein.
- **Proved.** Conjecture 2 ⇔ [(R) for the infinite-index components that occur] ∧ [Problem S]. (R) holds
  at all good C*-singularities.
- **Open.** Problem S, and (R) at non-C* singularities with K ≠ 1.
- **Certificate.** All proofs are written out above. Each one reduces to the cited standard theorems
  (BS/DG, GR-fin, Nar-fin, K.Stein, AN, CT, Mumford, Grauert negativity, Holmann slices). There is no
  numerical component and nothing to replay.
