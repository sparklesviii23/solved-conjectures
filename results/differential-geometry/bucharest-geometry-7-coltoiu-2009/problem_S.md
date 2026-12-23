# GEOMETRY-7 — Problem S (Colţoiu, arXiv:0905.2343, Conjecture 2): filling theorem and the residual case

Status: **PARTIAL (sharpened gap).** There is no full proof of Problem S and no counterexample.
New proved results:
- **Theorem F (filling theorem).** It holds at *every* normal surface singularity, with no π₁ hypothesis.
  It settles Problem S, and the general local union problem, unless some exceptional curve E_i of a resolution
  is "two-sidedly saturated": D and V∖D both accumulate at every point of E_i.
- **Theorem G4 (equivalent form).** Steinness of D near x is equivalent to the existence of a bounded-below
  C² function on D whose Levi form dominates a smooth hermitian metric of the resolution. No exhaustion is
  needed.
- **Model.** The punctured simple elliptic singularity is the parabolic ball quotient B²/Γ_∞, with x the cusp.
  The tube-type invariant psh functions (−log δ_s and functions of the level) provably cannot give
  Steinness in the residual case.

No literature search was made. These are pure proofs: there is no code and nothing to replay. Prior files: notes.md,
route_local.md (L1–L5, P1–P3, G1–G3), route_resolution.md (Theorems A–C, Problem S).

Standard results used, in addition to those listed in route_local.md and route_resolution.md:
- [GR-rem] Grauert–Remmert (1956): let G ⊂ Cⁿ be open and A ⊂ G a nowhere dense closed analytic subset. If G∖A is
  pseudoconvex, then G is pseudoconvex.
- [Oka] For a pseudoconvex G ⊂ Cⁿ, −log d_G (Euclidean boundary distance) is psh. In Cⁿ, locally pseudoconvex ⇔ pseudoconvex.
- [Siu] Siu (1976): a Stein closed subspace of a complex space has a Stein open neighbourhood.
- [Gra] Grauert (1958/62): a complex manifold with a continuous exhaustion that is psh, and strictly psh outside a compact set,
  is holomorphically convex. Its Remmert reduction r: Ω → Z is a Stein space, r contracts exactly the maximal compact
  analytic subset S of positive dimension, and r is biholomorphic on Ω∖S. A continuous strictly psh exhaustion gives
  Stein (Narasimhan). Richberg smoothing is used where C² is needed.
- [Sim] Simha (1963): the complement of a curve in a 2-dimensional (normal) Stein space is Stein.
- [regmax] The regularised maximum of two C² strictly psh functions is C² and strictly psh. It equals either function
  where that function exceeds the other by more than 1.

## 0. Setting

V is a small conic Stein neighbourhood of a normal singular point x of a surface, and V∖{x} is smooth.
π: M → V is a resolution with exceptional curve E = π⁻¹(x) = E_1 ∪ … ∪ E_k, which is compact and connected.
Put ρ := π*|z|², where z ∈ C^N are the coordinates of an embedding of V. Then ρ is psh on M, strictly psh on M∖E, and ρ⁻¹(0) = E.
Put M_r := {ρ < r}, and fix a smooth hermitian metric ω_M on M.

D ⊂ V∖{x} ≅ M∖E is open. It is either D∩V, or a component D_0 of D∩V as in Problem S. We use only two inputs:
- (L1) D is locally Stein at every point of M, including the points of E (route_local L1; it uses D = ∪D_n).
- (L2) D contains no punctured neighbourhood of x (route_local L2; it uses D = ∪D_n).
  The proof of L2 applies verbatim to a component D_0 = ∪(D_n∩D_0).

Write Γ̃' := (M∖E)∖D = π⁻¹(Γ∖{x}). Define
  E_D := { p ∈ E : some neighbourhood U of p has U∖E ⊂ D }  (open in E),
  Ω⁺ := D ∪ E_D,
  B := ∂Ω⁺ ∩ E  (compact).
Ω⁺ is open: if p ∈ E_D, then a neighbourhood U of p has U∖E ⊂ D, and U∩E ⊂ E_D, so U ⊂ Ω⁺.
Since E_D ⊂ closure(D), closure(Ω⁺)∩E = closure(D)∩E. Hence

  **p ∈ B ⇔ every neighbourhood of p meets both D and Γ̃'.**   (0.1)

A point p ∈ E∖B is therefore either *full* (p ∈ E_D) or *empty* (a neighbourhood of p does not meet D).

## 1. Theorem F (filling theorem)

**Theorem F.** Let D ⊂ V∖{x} satisfy (L1) and (L2). Suppose that for some resolution, B contains no irreducible
component of E. That is, every E_i contains a full or an empty point. Then D∩V_r is Stein for small r.
So D is locally Stein at x.

The proof uses four lemmas.

**Lemma 1 (the filling is locally Stein).** Ω⁺ is locally Stein at every point of M.
*Proof.* Take p ∈ ∂Ω⁺∖E and a ball B_p that misses E. Then Ω⁺∩B_p = D∩B_p, which is Stein by (L1).
Take p ∈ ∂Ω⁺∩E and a coordinate ball B_p ⊂ C². Put G := Ω⁺∩B_p and A := E∩G = E_D∩B_p. A is a closed analytic
curve in G; it is a smooth curve, or a node at a crossing of two components. G∖A = D∩B_p is Stein by (L1).
By [GR-rem], G is pseudoconvex. ∎

**Lemma 2 (a strictly psh function near ∂Ω⁺).** Assume the hypothesis of Theorem F. Fix r < r₀ and put Ω := Ω⁺∩M_r,
which is relatively compact in M. Then there are an open G ⊃ ∂Ω and a C^∞ strictly psh function χ on G.
*Proof.*
1. Choose, for each i, a point p_i ∈ E_i∖B, and put P := {p_i}. Then E∖P is closed in M∖P. It is a 1-dimensional
   space with no compact irreducible component, so it is Stein. By [Siu] it has a Stein neighbourhood S ⊂ M∖P.
   Let s be a smooth strictly psh function on S. B is a compact subset of E∖P ⊂ S.
2. Choose open sets N'' ⋐ N' ⋐ S containing B, and put C := sup_{N'}|s| < ∞.
3. *Claim:* there is δ > 0 such that ∂Ω∩{ρ < δ} ⊂ N''. Otherwise there are y_k ∈ ∂Ω∖N'' with ρ(y_k) → 0. A limit point y lies
   in ∂Ω∩E. Near E we have M_r ⊃ {ρ<r}, so ∂Ω∩E = ∂Ω⁺∩E = B ⊂ N''. This is a contradiction.
4. Fix K with Kδ/3 > 2C+2, and put c := Kδ/3 + C + 1. On N', define u := regmax(s, Kρ − c).
   - On N'∩{ρ ≤ δ/3} we have Kρ−c < s−1, so u = s.
   - On N'∩{ρ ≥ 2δ/3} we have Kρ−c > s+1, so u = Kρ−c.
   Hence u is strictly psh: where u involves Kρ−c we have ρ ≥ δ/3 > 0.
5. Put G := (N'∩{ρ<δ}) ∪ {ρ > 2δ/3}. Set χ := u on the first set and χ := Kρ−c on the second. The two definitions agree on
   the overlap. G ⊃ ∂Ω: by step 3, points of ∂Ω with ρ ≤ 2δ/3 lie in N''. This includes B, and the outer boundary {ρ = r}. ∎

**Lemma 3 (Heftung; a manifold version of the Andreotti–Narasimhan step).** Let M be a complex manifold with a hermitian
metric ω, and let Ω ⋐ M be open and locally Stein at each point of ∂Ω. Suppose χ ∈ C²(Ω∩U) is bounded below, where U is a
neighbourhood of ∂Ω, and i∂∂̄χ ≥ c·ω with c > 0. (In particular χ may be a C² strictly psh function on a neighbourhood of ∂Ω.)
Then Ω has a continuous psh exhaustion φ that is strictly psh outside a compact set. If χ is defined on all of Ω,
φ+χ is a continuous strictly psh exhaustion, and Ω is Stein.
*Proof.*
1. Cover ∂Ω by finitely many charts φ_j: U_j → B(0,3) ⊂ C², with ∂Ω ⊂ ∪_j φ_j⁻¹(B(0,1)).
2. Ω_j := φ_j(Ω∩U_j) ∩ B(0,2) is locally pseudoconvex in C², hence pseudoconvex [Oka]. So u_j := −log d_{Ω_j}
   (Euclidean distance) is psh on Ω_j.
3. Let d be the ω-distance to ∂Ω. For y ∈ Ω∩φ_j⁻¹(B̄(0,3/2)) with d(y) < η (η small), the nearest boundary points lie in
   φ_j(∂Ω), and C₁⁻¹ d ≤ e^{−u_j} ≤ C₁ d. So |u_j − u_k| ≤ L wherever both are defined.
4. Choose θ_j ∈ C^∞(M), θ_j ≥ 0, with θ_j = 0 on φ_j⁻¹(B(0,1)) and θ_j ≥ L+1 on φ_j⁻¹(B(0,3/2)∖B(0,5/4)).
   Then |i∂∂̄θ_j| ≤ C₂ω.
5. Put v_j := u_j + Kχ − θ_j on Ω∩φ_j⁻¹(B(0,3/2))∩{d<η}, with Kc > C₂ + 1. Then i∂∂̄v_j ≥ ω.
6. Let v be the maximum of the v_j that are defined at a point. Near the edge of the domain of v_j, the point lies in some
   φ_k⁻¹(B(0,1)), where v_k = u_k + Kχ ≥ u_j − L + Kχ > v_j. So v is locally a maximum of finitely many strictly psh
   functions; it is continuous, strictly psh, and tends to +∞ at ∂Ω (u_j → ∞ and χ is bounded below).
7. v ≤ C₀ on the compact set {η/2 ≤ d ≤ 3η/4}. Put φ := max(v, C₀+1), and φ := C₀+1 where v is undefined.
   Then φ is continuous, psh, and an exhaustion, because Ω ⋐ M. It equals v, which is strictly psh, outside the compact
   set {φ ≤ C₀+1}. If χ is defined on all of Ω, then φ+χ ≥ φ + inf χ is a strictly psh exhaustion. ∎

**Lemma 4 (removing the compact curves).** Let Ω = Ω⁺∩M_r be as in Lemma 2. Then D∩M_r = Ω∖E is Stein.
*Proof.*
1. Lemmas 1, 2 and 3 apply: Ω∩M_r is locally Stein at {ρ=r}, since it is an intersection of two Stein sets in a ball.
   By [Gra], Ω is holomorphically convex. Its Remmert reduction r: Ω → Z is Stein and contracts S, the union of
   the components E_j ⊂ E_D. Every compact curve of M lies in E.
2. *S = ∅.* Ω is Stein, and Ω∖E is the complement of the hypersurface E∩Ω, so it is Stein.
3. *S ≠ ∅.* S ≠ E by (L2): E_D = E would give a punctured neighbourhood of x in D. Let S₁ be a connected component of S.
   Since E is connected, some E_k ⊄ S meets S₁ at a point p ∈ E_D.
4. Let N be the union of the sets E_k∩Ω⁺ with E_k ⊄ E_D. N is closed analytic in Ω, and p ∈ N. So r(S) ⊂ r(N), and r(N)
   is a closed curve in Z (Remmert's proper mapping theorem).
5. Then D∩M_r = Ω∖(S∪N) ≅ Z∖r(N) is Stein by [Sim]; Z is normal, since r has connected fibres and Ω is smooth. ∎

*Proof of Theorem F.* Combine Lemmas 1–4. D∩V_r ≅ D∩M_r. ∎

**Remarks.**
- Theorem F uses neither π₁ nor non-quotient hypotheses. It also does not need D to be a union of Steins, beyond (L1) and (L2).
- It recovers the conical examples of route_local P1: for a cone and D = V∖cone(K) with K ≠ C closed, we get
  E_D = C∖K and B = ∂K, which is never the whole curve.
- It does not cover D = {Re f > 0}. There π*f = w^m·unit near E, so D and its complement are interleaved sectors at every
  point of E, and B = E. That case is covered by P1. The two theorems are complementary.

## 2. Consequences for Problem S

**Corollary F1 (the residual case).** Let D_0 be as in Problem S. Then D_0 is Stein near x, unless
 (S′) for every resolution, some exceptional component E_i is two-sidedly saturated: every point of E_i is a limit of D_0
 and of π⁻¹(Γ∖{x}).
Condition (S′) for a component of the minimal resolution persists for its strict transform in any further blow-up, since B is
closed and only finitely many points change. So (S′) is intrinsic: some component of the minimal resolution must be saturated.
If no component of the minimal resolution is saturated, apply Theorem F to it.

- **Simple elliptic** (E a smooth elliptic curve). D_0 is Stein unless D_0 and Γ̃' both accumulate at every point of E.
  If D_0 contains π(U∖E) for one open U meeting E, or misses one such set, then D_0 is Stein.
- **Cusp singularities** (E a cycle of rational curves). D_0 is Stein unless some E_i in the cycle is saturated.
- **In general**, Conjecture 2 ⇔ (R) for the infinite-index components that occur (route_resolution §5) ∧ Steinness in case (S′).

**Theorem G4 (equivalent form of the local problem).** Let D ⊂ V∖{x} satisfy (L1). For small r, the following are equivalent:
 (i) D∩V_r is Stein;
 (ii) there is χ ∈ C²(D∩M_r), bounded below, with i∂∂̄χ ≥ ω_M on D∩M_r.
*Proof.*
- (ii) ⇒ (i): Lemma 3 with χ defined on all of Ω = D∩M_r. Ω contains no compact curve.
- (i) ⇒ (ii): Take a smooth strictly psh exhaustion φ. On each compact set {φ ≤ t}, i∂∂̄φ ≥ m(t)ω_M with m(t) > 0.
  Choose a convex increasing g with g'(t) ≥ 1/m(t). Then χ = g∘φ works. ∎

G4 removes every exhaustion requirement. What remains is a uniform strict plurisubharmonicity measured in the resolution
metric. This is stronger than the ambient metric near x: ω_M does not degenerate along E, while π*ω_{C^N} does.
Theorem F constructs such a χ whenever B contains no E_i.

Why D = V∖{x} fails (ii), as a calibration: a psh χ on V∖{x} extends across x, since V is normal. So χ∘π is bounded and psh on M,
and χ∘π − c|·|² extends psh across E in local charts. Hence χ|_{E_i} is strictly subharmonic on a compact curve. This is impossible.
In case (S′), any χ for (ii) must use the saturated structure of Γ̃' along E_i. There is no strictly psh function on any
neighbourhood of E_i.

## 3. The simple elliptic model: a ball cusp

M is a neighbourhood {|w|_h < ε} of the zero section of a negative line bundle N on C = C/Λ. On the universal cover, with
|w|_h² = |w|²e^{a|u|²} and s = log w + (a/2)u² (up to constants), the universal cover of V∖{x} is
  Y = {(s,u) : Re s + c(Im u)² < 0},  c = a.
Since c(Im u)² = (c/2)|u|² − (c/2)Re u², the substitution σ = s − (c/2)u² gives
  Y ≅ {Re σ + (c/2)|u|² < 0},
which is the Siegel domain, biholomorphic to B². The deck group Γ is a lattice in the Heisenberg group of Aut(B²) that fixes
the boundary point ξ_∞ (Re σ → −∞). The level sets of Re σ + (c/2)|u|² are the horospheres at ξ_∞. So

  **V∖{x} ≅ B²/Γ_∞ with x the cusp:** horoball quotients are the punctured neighbourhoods, and horosphere quotients
  (Heisenberg nilmanifolds) are the links.

The rulings of the cone are the images of the vertical complex geodesics {u = u₀}. Every other affine complex line has compact
closure in B²∪(∂B²∖{ξ_∞}), so its image stays away from x.

**Lemma E1 (Hartogs radius along the rulings).** For a Γ-invariant W ⊂ Y, let τ(u) := inf{Re s : (s,u) ∉ W} ∈ [−∞, 0].
Then θ := −τ − c(Im u)² ≥ 0 is Λ-periodic, and E_D = {θ < ∞} under the identification E = C.
*Proof.*
- Γ maps the slice over u to the slice over u+λ by s ↦ s + 2icβu + const, where β = Im λ. This gives the periodicity.
- If θ(u₀) < ∞: the left half-plane {Re s < τ(u₀)} lies in the slice. W' := int ∩_{a≥0, b∈R} (W + (a+ib, 0)) is pseudoconvex,
  as the interior of an intersection of translates of W. It is a Hartogs tube {Re s < τ'(u)}, so −τ' is subharmonic, hence usc.
  So τ' ≥ τ(u₀)−1 near u₀, and a punctured neighbourhood of (u₀, 0) lies in D.
- The converse is immediate. ∎
*Status of Lemma E1: proof sketch.* The identification τ' = τ at the relevant points, and the tube characterisation with −∞
values allowed, are not written out. Theorem F does not depend on Lemma E1; E1 only translates (S′) into the model.

In case (S′) we have θ ≡ ∞: every ruling meets Γ arbitrarily close to x, and D reaches x over every base point.

**Proposition E2 (why the tube functions fail).** The Γ-invariant psh functions used before are:
- −log δ_s (s-directional boundary distance; ∂_s is Γ-invariant, since the deck maps have unipotent linear part fixing e_s);
- functions g(r) of the level r = Re s + c(Im u)²;
- on W', functions f(τ(u) − Re s) with f convex decreasing.
None of them, nor any max or sum of them, satisfies G4(ii) in case (S′). For g(r), the Levi form is g'(c/2)|du|² + g''|∂r|².
Domination of |du|² forces g' ≥ const > 0, so g → −∞ at the cusp. f(·) is bounded above as the argument tends to +∞, which is
the direction of the cusp. −log δ_s is not strict in the base direction. Along full ruling discs δ_s grows like −r, so −log δ_s → −∞.
So route_local's suggestion (a), −log δ_s + K·(−log(−ρ)), fails. The Levi form of −log(−r) in the base direction is
(c/2)|du|²/(−r), which decays like 1/log(1/|w|) toward x. This is the "fails by a constant/log" phenomenon, now explained:
uniform base-direction strictness cannot come from the cusp geometry. It must come from Γ̃'.

## 4. What a counterexample must look like (refines route_local §3)

A non-Stein D_0 in Problem S must satisfy all of the following:
1. Some exceptional component E_i is two-sidedly saturated (Corollary F1).
2. Γ contains no curve germ at x and no closed S ∋ x with V∖S Stein (P1). By Shiffman's theorem (H¹({x}) = 0), every curve
   that is closed in V∖{x} and accumulates at x has analytic closure through x. So Γ∖{x} cannot be a union of finitely many
   closed curves accumulating at x; it must be a non-analytic pseudoconcave set.
3. closure(Γ̃') = Γ̃' ∪ A is pseudoconcave in M (Lemma 1), and it contains E_i.
4. D_0 has the discrete disc property and is a domain of holomorphy (Colţoiu–Tibăr, as quoted in the survey). So the O(D_n)-hulls of
   a fixed compact set must escape to x without being carried by analytic discs. This is a Wermer-type hull phenomenon.
5. D_0 is not a sublevel set {φ < 0} of a psh function φ on V. Such a set is Stein by Fornæss–Narasimhan. Since psh functions on V∖{x}
   extend to V, the same holds for any psh function on V∖{x}.
6. H¹(D_0, O) = lim¹ O(D_n) is non-Hausdorff (L4).
7. In the elliptic model: W ⊂ B² is Γ_∞-invariant, and both W and its complement reach the cusp ξ_∞ over every base point (θ ≡ ∞, W
   dense at the cusp). W carries no Γ_∞-invariant psh function with Levi form ≥ c(|du|² + e^{2Re s}|ds|²) that is bounded below (G4).

No such W was found. The natural candidates are Levi-flat sets foliated by complex geodesics or by level curves {f = c}. Each of them
either contains a ruling or a curve through x (so P1 applies), or leaves a full or empty point on E (so Theorem F applies).

## 5. Sharpened gap

**Problem S′.** Let (V,x) be a normal surface germ with resolution M and exceptional curve E. Let D ⊂ V∖{x} be an increasing union of
Stein open sets, locally Stein in M at every point. Suppose that for some component E_i, both D and M∖(D∪E) accumulate at every
point of E_i. Is D Stein near x? Equivalently (G4): does D∩M_r carry a bounded-below C² function with i∂∂̄χ ≥ ω_M?

Problem S, and with (R) Conjecture 2, is now equivalent to Problem S′. Problem S′ has genuine Stein instances (D = {Re f > 0}, handled
by P1), so it cannot be ruled out by a contradiction argument. The only remaining case is the saturated one.

## 6. Quantifiers, evidence, next test

- **Proved.**
  - For every normal surface germ (V,x), every resolution M, and every open D ⊂ V∖{x} with (L1) and (L2): if every E_i contains a
    full or an empty point, then D∩V_r is Stein for all small r (Theorem F).
  - For every D with (L1): D∩V_r is Stein iff G4(ii) holds.
- **Open.** Problem S′: the saturated case.
- **Certificate.** Lemmas 1–4 and G4 are written in full above. They reduce to [GR-rem], [Oka], [Siu], [Gra], [Sim], [regmax], and
  route_local L1–L2. There is no numerical component and no replay command.
- **Next tests.**
  1. Calibrate G4 on D = {Re f > 0} at the cubic cone x³+y³+z³ = 0: write an explicit χ with Levi form ≥ ω_M on the sectors.
     The likely shape is −log Re f + (base weight supported where the sectors open). Then try to transplant it to a saturated
     non-analytic Γ.
  2. In the ball-cusp model, test Γ_∞-invariant Levi-flat F whose leaves are complex geodesics with boundary circles accumulating at
     ξ_∞ from every horospherical direction. Decide whether such F can be closed with W = B²∖F pseudoconvex and not covered by P1.
  3. Try to prove that saturation forces a "sector structure": closure(Γ̃') ⊃ E_i, pseudoconcave, together with the local
     maximum property (L5) for log ρ + ψ(u). Show that this forces a pluriharmonic or holomorphic separating function, as in P1.
