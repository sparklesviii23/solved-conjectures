# GEOMETRY-7 — local route at a singular boundary point

Problem (Colţoiu, arXiv:0905.2343, Conjecture 2 = Union Problem in dim 2). X Stein, dim X = 2,
D = ∪ D_n, D_n ⊂ D_{n+1} Stein open. Is D Stein?

Status of this note: **no full proof and no counterexample.** What is below:
reductions (proved), five local lemmas (proved from first principles plus textbook theorems),
the conjecture proved for **quotient singularities** (so for every boundary point whose link has finite π₁)
and whenever the complement of D contains a curve germ through the singular point,
a list of constraints that any counterexample must satisfy, and the exact remaining gap in three
equivalent forms. No literature search was made. Pure proof: there is no code and nothing to replay.

Textbook results used (all standard):
- [BS] Behnke–Stein: an increasing union of Stein (= pseudoconvex) open subsets of an open set of Cⁿ is Stein.
- [DG] Docquier–Grauert: in a Stein manifold, locally Stein open sets are Stein, and increasing unions of Stein open sets are Stein.
- [AN] Andreotti–Narasimhan: a locally Stein open subset of a Stein space with isolated singularities is Stein.
- [Fin] Finite maps: if π: Y → Z is finite, the preimage of a Stein open set is Stein; if π is also surjective and Y is Stein, then Z is Stein (Grauert–Remmert / Narasimhan). Quotients of Stein spaces by finite groups are Stein (H. Cartan).
- [Hart] Hartogs extension on a normal Stein space of dimension ≥ 2: if K is compact and X∖K is connected, O(X∖K) = O(X)|.
- [Cap] The intersection of two Stein open subsets Ω₁, Ω₂ of a (Hausdorff) complex space Y is Stein: Ω₁∩Ω₂ ≅ Δ_Y ∩ (Ω₁×Ω₂), a closed subspace of a Stein space.
- Complement of a hypersurface in a Stein space is Stein.

## 0. Reductions (proved)

R0 (normalization). Let ν: X' → X be the normalization (finite, surjective). ν⁻¹(D_n) is Stein by [Fin],
the union of these sets is ν⁻¹(D), and by [Fin] D is Stein iff ν⁻¹(D) is Stein. Components of dimension ≤ 1 are trivial
(every open subset of a 1-dimensional Stein space is Stein). So assume X normal, pure dimension 2, Sing X discrete.

R1 (Andreotti–Narasimhan). By [AN] it suffices that D be locally Stein at each point y ∈ ∂D
(a neighbourhood N with D∩N Stein).

R2 (smooth boundary points). If y ∈ ∂D ∩ Reg X, take a coordinate ball B. Each D_n∩B is Stein by [Cap], and
D∩B = ∪(D_n∩B) is Stein by [BS].

R3 (what is left). Let x ∈ ∂D ∩ Sing X. Fix an embedding (X,x) ⊂ (C^N,0) and a small r₀ such that
V = X ∩ {|z| < r₀} is Stein, V∖{x} is smooth, V_r := X∩{|z|<r} is connected for r ≤ r₀, and the link
K_r = X∩{|z|=r} is connected (a normal germ is locally irreducible; use the conic structure).
Put Γ := V∖D (closed in V, x ∈ Γ) and D_V := D∩V = ∪(D_n∩V), with D_n∩V Stein. Since x ∉ D,
D_V ⊂ V∖{x}. **Goal: D_V is Stein** (this is enough for R1).

## 1. Local lemmas (proved)

**L1 (local Steinness in the resolution).** Let τ: Ṽ → V be a resolution, E = τ⁻¹(x) (a compact curve), and
W = τ⁻¹(D_V) ⊂ Ṽ∖E. Then W is locally Stein at every point of Ṽ, including the points of E.
*Proof.* Let p ∈ E and B a coordinate ball at p in which E∩B = {h=0}. B∖E is Stein. τ⁻¹(D_n∩V) ≅ D_n∩V is a Stein open subset of
Ṽ, so W_n∩B = τ⁻¹(D_n∩V) ∩ (B∖E) is Stein by [Cap]. Then W∩B = ∪ W_n∩B is Stein by [BS]. At points outside E use R2. ∎
*Caveat.* L1 does not give Steinness: W₀ = Ṽ∖E is locally Stein in Ṽ but Ṽ∖E ≅ V∖{x} is not Stein ([Hart]).
The Levi problem fails on Ṽ because of E, so L1 alone cannot close the problem.

**L2 (no shells; Hartogs).** For every r ∈ (0, r₀), Γ ∩ K_r ≠ ∅. In particular x is not an isolated point of Γ.
*Proof.* If Γ∩K_r = ∅, the compact link K_r has a neighbourhood shell S = {r−δ < |z| < r+δ} ∩ X ⊂ D, so the compact
S' = {r−δ/2 ≤ |z| ≤ r+δ/2}∩X lies in some D_n. Let f ∈ O(D_n). By [Hart] on the Stein normal space V_{r+δ/2}, with compact
hole V̄_{r−δ/2}, f|_{shell} extends to F ∈ O(V_{r+δ/2}). Let C be the connected component of D_n ∩ V_r that contains the
connected annulus {r−δ/2<|z|<r}. On C, f = F (identity theorem), so |f(w)| ≤ max_{V̄_r}|F| = max_{K_r}|f| for w ∈ C
(maximum principle on the irreducible space V_r). So C ⊂ the O(D_n)-hull of K_r, which is compact in D_n (D_n is Stein).
Hence the closure of C in V_r lies in D_n. C is closed in D_n∩V_r, so C is closed in V_r. C is also open, and V_r is connected,
so C = V_r ∋ x. This contradicts x ∉ D. ∎
Consequence: the "obvious" counterexample D = V∖{x} (or any D containing a punctured neighbourhood of x)
**cannot be an increasing union of Stein open sets**, in any normal 2-dimensional V (including cones over elliptic
curves or over P¹ with O(−k)).

**L3 (two Stein pieces).** For every f ∈ O(V) with f(x)=0, D_f := D_V∖{f=0} is Stein.
*Proof.* V∖{f=0} is a Stein manifold (x ∈ {f=0} and Sing V = {x}). The sets D_n∩V∖{f=0} are Stein (hypersurface complement and
[Cap]), and they increase to D_f. Apply [DG]. ∎
Choose f, g ∈ m_x with {f=g=0} = {x} (shrink V). Since x ∉ D: **D_V = D_f ∪ D_g, with D_f, D_g and D_{fg} = D_f∩D_g Stein.**
This is the precise output of the parent's idea (i) and (ii). A finite map p: V → C² branched along Δ gives D_V∖p⁻¹(Δ) Stein
(here −log of the fibre boundary distance is psh). But every such statement loses exactly the curve through x. The
example V∖{x} = V_f ∪ V_g shows that "union of two Stein sets with Stein intersection" is not enough.

**L4 (cohomological form).** {D_f, D_g} is a Leray cover of D_V, so H^q(D_V,O) = 0 for q ≥ 2 and
  H¹(D_V, O) = O(D_{fg}) / (O(D_f) + O(D_g)).
D_V is an increasing union of Stein spaces. By the result quoted in the survey ([Mar], [Sil], lines 326–328), D_V is Stein iff
H¹(D_V,O) is separated, that is, iff **O(D_f)+O(D_g) is closed in O(D_{fg})**. It is Stein, in particular, if every h ∈ O(D_{fg})
splits as h = a + b with a ∈ O(D_f), b ∈ O(D_g) (a "Laurent decomposition"). For V∖{x} this sum is a closed subspace with
infinite codimension, which is the expected behaviour that L2 excludes.

**L5 (local maximum property at x).** No strictly psh function u on V (restriction of a smooth strictly psh function of
C^N) has a strict local maximum of u|_Γ at x.
*Proof.* (a) First, in the manifold V∖{x}: a C² strictly psh w cannot have a strict local maximum on Γ' := Γ∖{x} at y ∈ Γ',
because D is locally Stein at y. Take a chart at y and G = D∩B(y,ρ) Stein. Use the Levi polynomial P(h) = Σ∂_j w h_j + ½Σ∂_j∂_k w h_j h_k,
so that w(y+h) = w(y) + 2Re P(h) + L_w(h) + o(|h|²) with L_w ≥ 2c|h|². The curves A_t = {P = t}, t ∈ (0,t₀], cut by B̄(y,r'),
lie in {w > w(y)} ⊂ G. Their boundaries lie in the compact set {|h| = r', w ≥ w(y)+cr'²/2} ⊂ G. By the maximum principle they
lie in the O(G)-hull of that compact set. Points of A_t tend to y as t → 0, so y would lie in G, which is false.
(If P ≡ 0, then B(y,r')∖{y} ⊂ G and G is not Stein.)
(b) Now suppose u(y) < u(x) for y ∈ Γ∩B̄_r∖{x}, and let η > 0 with u ≤ u(x)−η on Γ∩K_r. Put w = u + ε log(|z|/r). It is strictly psh
on V∖{x} and equals −∞ at x. By L2 there are points y ∈ Γ∖{x} with u(y) > u(x)−η/2. For ε small, w(y) > max_{Γ∩K_r} w. So
max_{Γ∩B̄_r} w is attained at an interior point y* ≠ x. Perturb by −ε'|z−y*|² and apply (a) to get a contradiction. ∎
At a smooth point x this property is equivalent to pseudoconvexity of D at x, which re-proves the C² case. At a singular x the
converse implication is not available: it is a singular Levi problem (see G2 below).

## 2. Cases proved

**P1 (Stein-complement subset).** If there is a closed S ⊂ Γ with x ∈ S and V∖S Stein, then D_V is Stein. In particular this holds if
**Γ contains a germ of an analytic curve at x** (S = a curve), or a set {Re h ≥ 0} with h(x) = 0.
*Proof.* V∖S ⊂ V∖{x} is a Stein manifold containing all D_n∩V. Apply [DG]. ∎ (The converse is trivial: take S = Γ.)
Example: for V the cone over a curve C and any closed K ≠ ∅ in C, D = V∖cone(K) is locally Stein off x and is Stein, by P1
(a ruling lies in Γ). K = ∅ gives V∖{x}, which L2 excludes.

**P2 (quotient singularities; finite π₁ of the link).** If (V,x) ≅ (C²,0)/G with G finite, then D_V is Stein.
*Proof.* By Prill we may take G ⊂ U(2) small, so that it acts freely on C²∖{0}. Then q: B → V (B a G-invariant ball) is finite, and q⁻¹(D_n)
is Stein by [Fin]. q⁻¹(D_V) = ∪ q⁻¹(D_n) ⊂ B is Stein by [BS]. Then D_V = q⁻¹(D_V)/G is Stein by Cartan's theorem. ∎
By Mumford's theorem, finite π₁(K) means exactly the quotient singularities. So the conjecture holds whenever all singular
boundary points are quotient singularities (for example ADE, cyclic quotients), and in particular when X has only rational double points.

**P3 (finite images).** If (V',x') → (V,x) is finite and surjective and the local statement holds at x', it holds at x
(by the same [Fin] argument as in P2).

## 3. Counterexample analysis

- The suggested candidate "union = X∖{0} near the vertex of a cone" is **impossible**, by L2, for every normal 2-dimensional singularity.
- The survey's divisor construction (lines 348–357: U = M∖A, A a limit of divisors A_n) is empty in dim 2: there M is a curve,
  and every proper open subset of a compact Riemann surface is Stein.
- C*-invariant (conical) candidates D = V∖cone(K) all contain a ruling, so they are Stein by P1.
- Any counterexample needs a singular boundary point x such that all of the following hold:
  (a) x is not a quotient singularity, so π₁(link) is infinite (P2);
  (b) Γ = V∖D meets every small link (L2), but contains no curve germ at x, and no closed S ∋ x with V∖S Stein (P1);
  (c) Γ satisfies the local maximum property at x (L5), and τ⁻¹(Γ) = E ∪ Γ̃' is pseudoconcave in Ṽ (L1);
  (d) O(D_f)+O(D_g) is not closed in O(D_{fg}) (L4).
  Moreover, by Colţoiu–Tibăr (quoted in the survey) the universal cover Y of V∖{x} is Stein. The pullback D̂ ⊂ Y is locally Stein,
  so D̂ is Stein by [DG]. A counterexample must therefore fail to descend Steinness along an infinite Galois covering.
  Γ must be a "wild" pseudoconcave set at x, for instance a non-analytic Hausdorff limit of curves, of unbounded area, that do not pass through x.
  No such example was found, and none of the natural algebraic or C*-equivariant constructions qualifies.

## 4. Exact remaining gap (three equivalent forms, all for x non-quotient)

G1 (cohomological). For D_V as in R3, with f, g as in L3: is O(D_f) + O(D_g) closed in O(D_{fg})?

G2 (removable singular point). Let (V,x) be a normal surface germ and Γ ∋ x closed. Assume that x is not isolated in Γ, that V∖Γ
is locally Stein at every point ≠ x, and (extra hypothesis available here) that τ⁻¹(V∖Γ) is locally Stein in Ṽ and that V∖Γ is an
increasing union of Stein sets. Is V∖Γ Stein near x?
For x smooth the answer is yes ([BS], or L5 together with −log d). The only missing tool at a singular x is a boundary distance
whose −log is psh. The patching with the Colţoiu–Mihalache function φ₀ (−∞ exactly on E) fails by a constant. A patched
−log d_W satisfies i∂∂̄ ≥ −Cω, while φ₀ ≈ 2m log d_E. An exhaustion needs 2mC/c < 1, where i∂∂̄φ₀ ≥ cω. This must fail in the
example W = Ṽ∖E, so any proof has to use the global information of L2 or L4, not only local estimates.

G3 (descent; convex type). Y → V∖{x} is the Stein universal cover (Colţoiu–Tibăr) and D̂ ⊂ Y is Stein. Is D = D̂/π₁ Stein?
For the simple elliptic cone, Y = {Re s + c(Im u)² < 0} ⊂ C² is convex, and π₁ acts by unipotent affine maps that preserve the direction ∂_s.
So −log δ_s, the boundary distance along ∂_s, is a π₁-invariant psh function on D̂ and descends to D. It is not an exhaustion
along boundary pieces made of rulings; there an extra subharmonic weight on the base curve is needed, but it cannot exist globally
on a compact curve. This is the most concrete sub-case to attack next.

## 5. Next tests
1. Settle the simple elliptic case (G3): combine −log δ_s with weights supported near Γ̃'∩E (non-empty by L2).
2. Test G1 on explicit D for the cubic cone {x³+y³+z³=0}, with f = x, g = y, using Laurent expansions along the C*-fibres.
3. Check whether L5 together with the pseudoconcavity of E ∪ Γ̃' in Ṽ (L1) forces Γ̃'∩E to meet every component of E.
   If so, attempt the patching with φ₀ on neighbourhoods of the components that Γ̃' meets.
