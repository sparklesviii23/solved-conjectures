# ANALYSIS-14 (Union Problem, all dimensions) and GEOMETRY-10 (HSP in dim ≥ 4)

Source: M. Colţoiu, *The Levi problem on Stein spaces with singularities. A survey*, arXiv:0905.2343
(local text `source paper 0905.2343.txt`, line numbers below refer to it). Prior work: `../GEOMETRY-7/`.
One further local file is used, only for GEOMETRY-10 and only as an *unrefereed claim*:
`source paper 2611.10807.txt` (Kusakabe–Ohsawa, Nov 2026), Theorem 1.7 and lines 222-235.

Status: **PARTIAL for both.** Neither problem is solved. New results proved here (not peer reviewed
Theorem L (a Levi-problem patching theorem with isolated quotient singular boundary points, also for closed
subspaces), Theorems U1-U2 (union problem when the singular boundary points are quotient, or finitely
dominated by manifolds; any dimension), Proposition R (exact reduction to a germ-local statement),
Lemma S (no shells, any dimension), Proposition H1 (HSP holds on Stein spaces finitely dominated by Stein
manifolds), Proposition H2 (what Kusakabe–Ohsawa's example still needs). Pure proofs; nothing to replay.

## 0. Exact statements (from the survey)

- **Question 1 (LSP)** (l.69-71): "Let X be a Stein space and D ⊂ X an open subset which is locally Stein.
  Does it follow that D is itself Stein?" (Locally Stein: each x ∈ ∂D has a neighbourhood V with V ∩ D Stein, l.33-34.)
- **Question 2 (Union Problem)** (l.79-81): "Let X be a Stein space and D = ∪_{n∈N} D_n an increasing union
  of Stein open sets. Does it follow that D is itself Stein ?"
- **Conjecture 1** (l.300-301): "The Levi Problem (i.e. the Local Steiness Problem) holds if dim(X) = 3."
- **Conjecture 2** (l.344-345): "The Union Prolem [sic] holds if dim(X) = 2."
- **HSP** (l.233-235): "Let X be a Stein space, dimX ≥ 3, and D ⊂ X an open subset such that the
  intersection D ∩ H is Stein for any hypersurface H ⊂ X. Does it follow that D is Stein ?"
- **Request** (l.251-252): "It would be interesting to construct counterexamples to HSP with dim(X) ≥ 4."

What the survey states about Q2 (it proves none of these; it quotes them):
1. Yes for X = Cⁿ [Behnke–Stein] and for Stein manifolds [Docquier–Grauert, retraction] (l.82-85).
2. Unsolved even for isolated singularities (l.117).
3. dim X = 2: D has the discrete disc property [Colţoiu–Tibăr] (l.121-123); for X normal, D is a domain of
   holomorphy, so a positive answer to the Grauert–Remmert question would give Conjecture 2 (l.336-342).
4. An increasing union of Stein spaces Y is Stein if H¹(Y,O) = 0, or only separated [Markoe, Silva] (l.326-328);
   the Jennane criterion has an analogue for unions (l.207-208); envelopes: an analogue of Theorem 4.1 for
   unions (l.181-182).
5. The dim-3 result "X∖H locally Stein ⇒ Stein" is not known with "union" in place of "locally Stein" (l.200-204).
6. A positive answer for isolated singularities would give the Union Problem on projective manifolds
   (cone over a negative bundle, C*-argument; l.346-357).
7. The survey states **no** equivalence between Q2 and Q1. Its only link is Remark 6.1 (cohomological).
   HSP ⇒ LSP by induction on dimension (l.248-250); HSP fails in dimension 3 (l.236-247); HSP holds on
   Stein manifolds [Lelong for Cⁿ] (l.261-263).

## 1. Cited standard results *(cited)*

- [Cap] If Ω₁, Ω₂ are Stein open subsets of a complex space Y, then Ω₁ ∩ Ω₂ is Stein (it is the closed
  subspace Δ_Y ∩ (Ω₁ × Ω₂) of Ω₁ × Ω₂).
- [GR-fin] If f : Y → Z is a finite holomorphic map and Z is Stein, then Y is Stein.
- [Nar-fin] (Narasimhan) If f : Y → Z is finite and surjective and Y is Stein, then Z is Stein.
- [BS] (Behnke–Stein / Oka) An increasing union of pseudoconvex (= Stein) open subsets of Cⁿ is pseudoconvex.
  For a pseudoconvex open G ⊂ Cⁿ, −log dist(·, Cⁿ∖G) is continuous and psh on G [Oka].
- [DG] (Docquier–Grauert) In a Stein manifold, an increasing union of Stein open subsets is Stein.
- [AN] (Andreotti–Narasimhan, in the form of l.89-91) If X is a Stein space with isolated singularities
  (Sing X discrete), every locally Stein open D ⊂ X is Stein.
- [Nar] (Grauert, Narasimhan) A complex space with a continuous strongly psh exhaustion function is Stein.
  Every Stein space Y has a C^∞ strongly psh exhaustion φ_Y (locally the restriction of a C^∞ strictly psh
  function in a local embedding).
- [Prill] For finite G ⊂ GL_n(C) there is a finite small G′ ⊂ GL_n(C) (no pseudoreflections) with
  Cⁿ/G ≅ Cⁿ/G′. Averaging a hermitian form, we may take G′ ⊂ U(n).
- [CST] (Chevalley–Shephard–Todd) For finite H ⊂ GL_n(C), Cⁿ/H is smooth at the image of 0 iff H is generated
  by pseudoreflections.
- [Hart] Hartogs extension on a normal Stein space V of dimension ≥ 2: for K ⊂ V compact with V∖K connected,
  O(V∖K) = O(V)|_{V∖K}.
- [HSP-mfd] (Lelong; survey l.261-263) HSP holds on Stein manifolds of dimension ≥ 3.

Conventions: q : Cⁿ → Cⁿ/G is the quotient map. "(X,x) is a quotient singularity" means (X,x) ≅ (Cⁿ/G, 0) for a
finite G ⊂ GL_n(C). A hypersurface is a closed analytic subset whose irreducible components all have codimension 1.

## 2. Local lemmas (any dimension)

**Lemma 2 (regular boundary points).** Let X be Stein, D = ∪D_n (D_n ⊂ D_{n+1} Stein open). Then D is locally Stein
at every p ∈ ∂D ∩ Reg X.
*Proof.* Take a coordinate ball B ∋ p in Reg X. B is Stein, so D_n ∩ B is Stein by [Cap]. D ∩ B = ∪(D_n ∩ B) is an
increasing union of pseudoconvex open subsets of a ball in Cⁿ, hence Stein by [BS]. ∎

**Lemma 3 (finitely dominated boundary points).** Let X, D be as in Lemma 2 and x ∈ ∂D. Suppose x has a Stein open
neighbourhood U with a finite surjective holomorphic map f : M → U from a complex manifold M. Then D ∩ U is Stein.
In particular this holds if (X,x) is a quotient singularity (U = q(B), B a G-invariant ball, f = q|_B).
*Proof.* (1) M is Stein by [GR-fin]. (2) D_n ∩ U is Stein by [Cap], so V_n := f⁻¹(D_n ∩ U) is Stein by [GR-fin]
(the restriction of f to a full preimage is finite). (3) V := ∪V_n = f⁻¹(D ∩ U) is an increasing union of Stein
open subsets of the Stein manifold M, so V is Stein by [DG]. (4) f|_V : V → D ∩ U is finite and surjective, so
D ∩ U is Stein by [Nar-fin]. For the quotient case: q(B) is open because q⁻¹(q(B)) = B; it is Stein by [Nar-fin].
No step uses the dimension or isolation of the singularity. ∎

This is GEOMETRY-7 Theorem A / P2 / P3, checked here in every dimension n ≥ 2.

**Lemma S (no shells; any dimension).** Let X, D be as in Lemma 2 and x ∈ ∂D a point where X is normal and
dim_x X ≥ 2. Embed (X,x) ⊂ (C^N,0) and put V_r = X ∩ {|z| < r}, K_r = X ∩ {|z| = r}. For all small r,
K_r ⊄ D. In particular D contains no punctured neighbourhood V_r∖{x}.
*Proof.* This is GEOMETRY-7 route_local.md L2. I rechecked it in dimension n: the facts used are that V_r and the
annuli are connected (normal germs are locally irreducible; conic structure), [Hart] on the normal Stein space
V_{r+δ/2} with hole V̄_{r−δ/2}, the identity theorem and the maximum principle on the irreducible space V_r, and
compactness of O(D_n)-hulls in the Stein space D_n. None of them depends on n. ∎

**Lemma P (principal hypersurface in the complement).** Let x ∈ ∂D be an isolated point of Sing X, U a Stein
neighbourhood of x with U ∩ Sing X = {x}, and f ∈ O(U) with f(x) = 0 and D ∩ U ∩ {f = 0} = ∅. Then D ∩ U is Stein.
*Proof.* U_f = U∖{f=0} is Stein (closed subspace {t f = 1} of U × C) and is a manifold. D ∩ U ⊂ U_f, and the
sets D_n ∩ U are Stein open subsets of U_f, increasing to D ∩ U. Apply [DG]. ∎

## 3. Theorem L (patching at isolated quotient points; relative form)

**Theorem L.** Let Y be a Stein space, D ⊂ Y open, and X ⊂ Y a closed complex subspace (X = Y allowed). Assume
every y ∈ ∂D ∩ X has a neighbourhood N_y in Y with D ∩ N_y Stein, and that every y ∈ ∂D ∩ X ∩ Sing Y is an
isolated point of Sing Y at which Y is a quotient singularity. Then D ∩ X is Stein.

With X = Y: *a locally Stein open set whose singular boundary points are isolated quotient singularities is Stein,
whatever the singularities of Y away from ∂D.*

*Proof.* Write φ = φ_Y for a C^∞ strongly psh exhaustion [Nar]. On Reg Y its Levi form is positive definite.

*Step 1 (charts).* For y ∈ ∂D ∩ X we choose a "chart" p_y : B(0,4) → W_y onto an open W_y ∋ y, p_y(0) = y:
- If y ∈ Reg Y: p_y is a biholomorphism from a ball, W_y ⊂ Reg Y.
- If y ∈ Sing Y: by [Prill], (Y,y) ≅ (Cⁿ/G,0) with G ⊂ U(n) small. For z ≠ 0 the stabiliser G_z is small, so
  by [CST] q(z) is singular if G_z ≠ 1, and then the whole line C*z consists of singular points. As y is isolated
  in Sing Y, G acts freely on Cⁿ∖{0}. Let p_y = (iso) ∘ q on a small ball, rescaled to radius 4. Then
  p_y : B(0,4)∖{0} → W_y∖{y} is an unbranched finite covering and a local biholomorphism, and W_y ∩ Sing Y = {y}.
In both cases W_y is Stein ([Nar-fin]); we take W_y ⊂ N_y relatively compact. Then D ∩ W_y is Stein [Cap], so
D′_y := p_y⁻¹(D ∩ W_y) is Stein [GR-fin], i.e. pseudoconvex in Cⁿ, and G-invariant.

The set ∂D ∩ X ∩ Sing Y is closed and discrete (its points are isolated in Sing Y). Choose one singular chart
centred at each of its points, then finitely many regular charts on each band {k ≤ φ ≤ k+1}, with every W_j inside
{k−1 < φ < k+2}, so that (W_j)_j is locally finite and ∂D ∩ X ⊂ ∪_j p_j(B(0,1)). A chart W_k contains a
singular point only if it is the singular chart centred there, so every overlap W_j ∩ W_k (j ≠ k) lies in Reg Y.

*Step 2 (local boundary functions).* δ_j(z) := dist(z, Cⁿ∖D′_j) is G-invariant (G ⊂ U(n)) and 1-Lipschitz. Put
u_j(p_j(z)) := −log δ_j(z) on D ∩ W_j. Since y_j ∉ D, D ∩ W_j ⊂ W_j∖{y_j}, where p_j is a local biholomorphism; so
u_j is continuous and psh on D ∩ W_j by [BS]/Oka. Also u_j ≥ −log 8.

*Step 3 (comparison).* Let K_jk := p_j(B̄(0,2)) ∩ p_k(B̄(0,2)), a compact subset of W_j ∩ W_k ⊂ Reg Y. There are
C_jk ≥ 1 and r_jk > 0 such that on K_jk ∩ D ∩ {min(δ_j, δ_k) < r_jk}: C_jk⁻¹ δ_j ≤ δ_k ≤ C_jk δ_j.
Proof: around each w₀ ∈ K_jk pick lifts z₀, z₀′ and a biholomorphism F : B(z₀, 2ρ) → B(0,4) with p_k ∘ F = p_j,
C-Lipschitz on B(z₀,2ρ). Finitely many such balls cover lifts of K_jk. If δ_j(w) < ρ/2 for a lift z in one of
the half-size balls, the nearest a ∉ D′_j lies in B(z₀, ρ); p_k(F(a)) = p_j(a) ∉ D, so F(a) ∉ D′_k, and
δ_k(w) ≤ |F(a) − F(z)| ≤ C δ_j(w). Do the same with j, k exchanged and shrink r so that the first inequality puts
δ_k below the second threshold. Hence |u_j − u_k| ≤ log C_jk there. Let L_j := max_k log C_jk; finitely many k
are involved.

*Step 4 (cut-offs).* Fix χ ∈ C^∞(R), 0 ≤ χ ≤ 1, with χ = 0 on (−∞,1] and χ = 1 on [5/4,∞). Put
θ_j(p_j(z)) := (L_j+1) χ(|z|); this is well defined, ≡ 0 on p_j(B(0,1)), and C^∞ on W_j∖{y_j}. On the compact set
p_j(B̄(0,3/2)∖B(0,1)) ⊂ Reg Y, i∂∂̄φ > 0, so i∂∂̄θ_j ≥ −M_j i∂∂̄φ on D ∩ p_j(B(0,3/2)) for some M_j.

*Step 5 (shell lemma).* Let Sh_j := p_j(B̄(0,3/2)∖B(0,5/4)). There is ε_j > 0 such that every w ∈ Sh_j ∩ D ∩ X with
δ_j(w) < ε_j lies in some p_k(B(0,1)) (k ≠ j) with δ_j(w) < r_jk.
Proof: otherwise take w_m with δ_j(w_m) → 0. Lifts accumulate at z* ∉ D′_j (the complement is closed), so
w_m → w* = p_j(z*) ∈ ∂D ∩ X (X is closed). Then w* ∈ p_k(B(0,1)) for some k, an open set, and k ≠ j because lifts
of shell points have |z| ≥ 5/4. This is a contradiction for large m.

*Step 6 (global function).* Let t_j := inf_{W_j} φ. Only finitely many j have t_j ≤ t. Choose smooth convex
increasing λ, A with λ′(t) ≥ 1 + max{M_j : t_j ≤ t}, A ≥ 0, and A(t) ≥ 1 − log min{ε_j : t_j ≤ t}. On
D_j* := D ∩ p_j(B(0,3/2)) put v_j := u_j − θ_j + λ∘φ, and put g := (λ + A)∘φ on Y. Then v_j − φ and g − φ are
psh, since λ′∘φ ≥ 1 + M_j on W_j. Define on D ∩ X

  Φ(w) := max( g(w), max{ v_j(w) : w ∈ D_j* } ).

*Local form.* Fix w₀ ∈ D ∩ X. If w₀ ∈ Sing Y, it lies in no W_j, so Φ = g near w₀. Otherwise let j be a chart with
w₀ ∈ p_j(∂B(0,3/2)), so w₀ ∈ Sh_j. If δ_j(w₀) < ε_j, Step 5 gives k with w₀ ∈ p_k(B(0,1)) and
v_k(w₀) = u_k + λ ≥ u_j − L_j + λ = v_j(w₀) + 1. If δ_j(w₀) ≥ ε_j, then v_j(w₀) ≤ −log ε_j + λ ≤ g(w₀) − 1.
By continuity of these functions on an ambient neighbourhood, v_j is strictly dominated near w₀ by a member that is
defined on a full neighbourhood. Hence, near w₀, Φ is the restriction to X of the maximum of finitely many
continuous functions F on an open subset of the manifold Reg Y, each with F − φ psh. So Φ is continuous and
strongly psh on D ∩ X: locally it is the restriction of a continuous strongly psh function.

*Exhaustion.* Φ ≥ λ∘φ → ∞ at infinity. If w_m ∈ D ∩ X and w_m → w* ∈ ∂D ∩ X, then w* ∈ p_k(B(0,1)) for some k, and
Φ(w_m) ≥ v_k(w_m) ≥ −log δ_k(w_m) + min λ → ∞, since lifts converge to a lift of w* ∉ D. So {Φ ≤ c} is compact.
By [Nar], D ∩ X is Stein. ∎

## 4. Union Problem: results

**Theorem U1 (quotient boundary singularities; any dimension, any Sing X).** Let X be Stein and D = ∪D_n an increasing
union of Stein open sets. If every point of ∂D ∩ Sing X is an isolated point of Sing X at which X is a quotient
singularity, then D is Stein. In particular D is Stein if ∂D ∩ Sing X = ∅.
*Proof.* D is locally Stein at regular boundary points (Lemma 2) and at the quotient points (Lemma 3). Apply
Theorem L with Y = X. ∎

**Theorem U2 (isolated singularities; finitely dominated points).** Let X be Stein with Sing X discrete, and let
D = ∪D_n.
(i) D is Stein ⇔ D is locally Stein at every point of ∂D ∩ Sing X.
(ii) D is Stein if every x ∈ ∂D ∩ Sing X has a Stein neighbourhood that is a finite surjective image of a
complex manifold. This includes all quotient singularities.
(iii) If only the normalisation ν : X̂ → X has discrete singular locus, then D is Stein as soon as (i) or (ii) holds
for ν⁻¹(D) ⊂ X̂ at the points of ∂ν⁻¹(D) ∩ Sing X̂.
*Proof.* (i) ⇒: D ∩ U is Stein for a Stein U [Cap]. ⇐: Lemma 2 at regular points, so D is locally Stein, then [AN].
(ii) Lemma 3, then (i). (iii) ν⁻¹(D_n) is Stein [GR-fin] and increases to ν⁻¹(D). If ν⁻¹(D) is Stein, so is D
[Nar-fin]. ∎

*Remark on (ii) in dim ≥ 3.* GEOMETRY-7 Prop. A′, steps 1-5, works in every dimension n ≥ 2. Take B to be a small ball
around one preimage point, with f(B) ⊂ U and f⁻¹(x) ∩ B̄ = that point. Shrink the conic U″ until f⁻¹(U″) ∩ ∂B = ∅.
Then π₁(U*) has a finite-index image coming from B∖{pt}, which is simply connected. So a normal
isolated singularity that is a finite image of a smooth germ has a finite local fundamental group. In dimension 2
this class is exactly the quotient singularities (Mumford). For n ≥ 3, whether it is larger than the quotient class
is not decided here.

**Proposition R (reduction to a germ statement; answers (c)).** For a germ (X,x) let **LU(X,x)** be: "for every
increasing union D = ∪D_n of Stein open sets of a Stein representative X with x ∈ ∂D, D is Stein near x". LU depends
only on the germ: unions in a Stein neighbourhood U are unions in X, and unions in X restrict to unions in U by [Cap].
Then:
(a) If X is Stein with Sing X discrete: the Union Problem holds on X ⇔ LU(X,x) holds for every x ∈ Sing X.
    So "Union Problem for isolated singularities" (open, l.117, l.346-348) ⇔ "LU at every isolated singular germ".
(b) LU holds at quotient germs (Lemma 3, any dimension), at finitely dominated germs, and under Lemma P.
(c) For general X, with non-isolated singularities on ∂D: [LU at all points of ∂D ∩ Sing X and LSP for D] ⇒ D Stein.
    The second input is no longer available. Kusakabe–Ohsawa (local file 2611.10807, Thm 1.7, unrefereed) claim a
    locally Stein, non-Stein W ⊂ (C* × Z)_reg with dim = 4, and products give dimensions ≥ 4. If this is right, the
    Union Problem in dim ≥ 4 cannot be reduced to local statements through LSP. One needs either a union-specific
    global argument or a proof that such W are not increasing unions of Stein sets. **GAP.**
*Proof.* (a) ⇐ is Theorem U2(i); ⇒ is trivial. (b), (c) were proved above. ∎

**Dimension 2 (import of GEOMETRY-7, for (d)).** There dim X = 2. After normalising, Sing X is discrete, and by
Proposition R(a), Conjecture 2 ⇔ LU at every normal surface singularity. GEOMETRY-7 proves LU or partial LU in
these cases (files `../GEOMETRY-7/route_resolution.md`, `route_local.md`, `problem_S.md`; reviewed there, not
re-reviewed here except Theorem A, rechecked as Lemma 3):
- quotient singularities (finite π₁ of the link) — Theorem A / P2;
- components D₀ of D ∩ U whose π₁-image H in Γ = π₁(link) is trivial — Cor. B1 (uses Colţoiu–Tibăr);
- good C*-singularities (quasi-homogeneous, cones, simple elliptic, ...): components with [Γ : H] = ∞ — Thm C;
- complement containing a curve germ, or {Re h ≥ 0} — P1;
- filling theorem F: D₀ is Stein near x unless some exceptional curve of the minimal resolution is two-sidedly
  saturated (problem_S.md Thm F, Cor. F1); equivalent form G4.
Open in dim 2: Problem S / case (S′), and (R) beyond C*-singularities (GEOMETRY-7 §5-6). **GAP.**

**What is still open for ANALYSIS-14.**
- LU at a non-quotient isolated singularity in dim ≥ 3. For example, cones over projective manifolds other than
  (P^{n−1}, O(−k)): these are exactly the case the survey links to the projective Union Problem (l.348-357), and
  the quotient results here cover only the cyclic-quotient cones. **GAP.**
- Any statement with non-isolated, non-quotient singular points on ∂D, by Proposition R(c). **GAP.**
- Theorem L at non-isolated quotient boundary points (orbifold boundary). The proof needs comparability of the
  orbifold-chart distances along the singular stratum; this was not written out. **GAP.**

## 5. GEOMETRY-10: HSP in dimension ≥ 4

**Proposition H1 (finitely dominated spaces satisfy HSP).** Let X be a pure n-dimensional Stein space, n ≥ 3, and
let f : M → X be a finite surjective holomorphic map from a pure n-dimensional complex manifold M (for example
X = Cⁿ/G or X = M/G, G finite). If D ⊂ X is open and D ∩ H is Stein for every hypersurface H ⊂ X, then D is Stein.
*Proof.* M is Stein [GR-fin]. Let H′ ⊂ M be a hypersurface. f is proper and finite, so f(H′) is closed analytic of
pure dimension n−1 (Remmert), i.e. a hypersurface of X. D ∩ f(H′) is Stein, so f⁻¹(D ∩ f(H′)) is Stein [GR-fin], and
D′ ∩ H′ is a closed subspace of it, with D′ := f⁻¹(D). So D′ ∩ H′ is Stein for all H′, D′ is Stein by [HSP-mfd], and
D = f(D′) is Stein by [Nar-fin]. ∎
Consequence: a counterexample to HSP (in any dimension ≥ 3) must live on a Stein space that is not a finite image
of a Stein manifold. In particular the 3-dimensional counterexample of [C-D1] (l.236-238) lives on a space that is
not a finite image of a Stein manifold. This is a global condition: Proposition H1 says nothing about spaces that are
only locally finitely dominated.

**Dichotomy (from the survey's induction l.248-250).** For Stein spaces of dimension ≤ n, write LSP(n), HSP(n).
[LSP(n−1) ∧ HSP(n)] ⇒ LSP(n): D ∩ H is locally Stein in H (a closed subspace of D ∩ N_y), so it is Stein by
LSP(n−1), and then D is Stein by HSP(n). With Kusakabe–Ohsawa's claimed failure of LSP(4) this gives:
**either Conjecture 1 (LSP(3)) fails, or HSP fails in dimension 4.** This is their remark, l.228-232. Neither
alternative is proved here.

**Proposition H2 (what remains for their example).** Assume Kusakabe–Ohsawa Thm 1.7: Z is a normal Stein threefold
with one singular point z₀, N = C* × Z, and W ⊂ N_reg is locally Stein and not Stein. (Their relatively compact W′
has the same properties.) Then:
(a) W ∩ H is Stein for every hypersurface H ⊂ N with H ∩ ∂W ∩ (C* × {z₀}) = ∅.
(b) W ∩ ({t} × Z) is Stein for every t.
(c) ∂W ∩ (C* × {z₀}) ≠ ∅.
So W is a dim-4 HSP counterexample iff W ∩ H is Stein for the hypersurfaces H through K := ∂W ∩ (C* × {z₀}). For
each such H, either H ∩ Sing N is discrete near K (finitely many bad boundary points of W ∩ H in H, where H may
have arbitrary 3-dimensional singularities), or H ⊃ C* × {z₀} near K. Both subcases need a 3-dimensional Levi
statement (a special case of Conjecture 1) at the points of K. **GAP.**
*Proof.* (a) Theorem L with Y = N, X = H, D = W: every point of ∂W ∩ H lies in N_reg, and W is locally Stein
there. (b) W ∩ ({t} × Z) is locally Stein in Z ≅ {t} × Z, which has an isolated singularity, so [AN] applies.
(c) Theorem L with X = Y = N would otherwise make W Stein. ∎

Nothing in §§2-4 constructs a counterexample with dim X ≥ 4, and none proves one impossible beyond Proposition H1.
GEOMETRY-10 stays **OPEN**, now with the precise conditional statement above.

## 6. Handoff

- **Goal:** Q2 (Union Problem) in all dimensions; HSP in dim ≥ 4.
- **Assumptions:** standard results in §1 *(cited)*. Kusakabe–Ohsawa Thm 1.7 is used only in Prop. R(c) and §5,
  and is labelled unrefereed.
- **Result:** Theorems L, U1, U2, Lemmas 2, 3, S, P, Proposition R, Propositions H1, H2 and the dichotomy, all proved
  above. Not peer reviewed. Q2 and HSP(≥4) remain open.
- **Failed attempts:** (1) A general finite domination in Theorem L: −log of the upstairs distance is not comparable
  to chart distances near the branch locus (δ_M ≍ δ_X^{1/k}), so max-gluing fails. That is why Theorem L uses small
  quotient groups acting freely off 0. (2) Getting the strong Andreotti–Narasimhan form (only ∂D ∩ Sing X discrete)
  from the survey's form by shrinking X: no Stein space with isolated singularities containing D was found.
  (3) GEOMETRY-7's C*-Theorem C does not extend to dim ≥ 3: the orbit space S′ is then an open (n−1)-dimensional
  space that need not be Stein.
- **Evidence:** this file; `../GEOMETRY-7/*.md`; survey `source paper 0905.2343.txt`; `source paper 2611.10807.txt`
  l.199-235 and §6.
- **Replay:** none (pure proofs).
- **Next tests:** (i) LU at the cone over a smooth cubic surface, or over an abelian surface: try a lift to the
  (Stein?) universal cover of U∖{x}, as in GEOMETRY-7 Thm B, in dimension 3. (ii) Prove Theorem L for orbifold
  boundaries; then check whether the singular point of Kusakabe–Ohsawa's Z must be non-quotient. (iii) For Prop. H2,
  test hypersurfaces H = C* × S, with S ⊂ Z a surface through z₀.


## Corrections after a second check

* **Theorem L, Step 4:** the bound is written the wrong way round. Step 6 needs i∂∂̄θ_j ≤ M_j i∂∂̄φ;
  read Step 4 as |i∂∂̄θ_j| ≤ M_j i∂∂̄φ (both bounds hold by compactness of the support of θ_j).
  "Let j be a chart" should read "for each j". The proof of Theorem L does not use
  Andreotti–Narasimhan; it builds the exhaustion directly from φ_Y, −log of the lifted distance on
  the charts and Narasimhan's criterion, so it needs no hypothesis on Y away from ∂D.
* Remark on U2(ii): the nested-neighbourhood argument should be written out.
* Dichotomy (GEOMETRY-10): it is conditional on the cited unrefereed preprint; the condition belongs
  in the bold sentence.
* Proposition H2: "through K" should read "meeting K"; "need a 3-dimensional Levi statement" should
  read "would follow from one".
