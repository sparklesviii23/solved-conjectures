# GEOMETRY-20: closing gaps (U) and (O) for Ornea–Verbitsky Conjecture 6.4

Companion to `proof_attempt.md` (Lemma A, Theorem B, Corollary C, Theorem 2D, Proposition P, Theorems D, D′, F).
Numbering below is local to this file. References to "PA §k" point into `proof_attempt.md`.

## Verdict

**Conjecture 6.4 is proved in every dimension.** One published input, **(S_klt)** in §8, is quoted from memory, because the brief allowed no literature search. That input is the klt/log form of Siu's invariance of plurigenera.

* n = 1 is trivial and n = 2 is Theorem 2D (Iitaka). Neither needs (S_klt).
* For n ≥ 3, gap **(U)** is closed unconditionally by Theorem 6 (§6). It gives, locally in t, a **fixed** good ℂ\*-action ρ₀ on a **fixed** ℂ^N. This action preserves continuously varying cones Y_t ≅ M̃_t ∪ {apex} and commutes with the Hopf matrices A_t. It is a weak form of OV Conjecture 6.5, with continuous dependence and a fixed weighted ambient space.
* Gap **(O)** is closed in §7–§8. Section 7 builds a holomorphic, projective, locally trivial orbifold family through the leaf spaces, using the Douady space of a fixed weighted Hopf manifold. Section 8 resolves this family simultaneously and applies (S_klt).
* When the commuting good action can be taken free, plain Siu suffices (PA Theorem D), and the proof needs no input that was not checked.

What a reader must still check is listed in §10. It comes down to the exact statement and reference of (S_klt), plus a list of standard tools.

---

## 0. Setting and standing conventions

* (M, I_t), t ∈ ℝ, is a C^∞ family of complex structures on a fixed compact manifold M, each of which admits a Vaisman metric. Metrics are **not** assumed to vary continuously.
* P_k and κ are as in PA §0. By connectedness of ℝ it suffices to show that κ(M_t) is locally constant. Fix t₀ and assume n = dim_ℂ M ≥ 3.
* Since only κ matters, we may compute it along multiples. **Fact κ-mult:** if m ≥ 1 then κ = limsup_{k} log P_{mk}/log(mk).
  *Proof.* Let s ≠ 0 be a section in H⁰(K^k). Then u ↦ u·s^{m−1} injects H⁰(K^k) into H⁰(K^{mk}), and log(mk)/log k → 1. ∎
  The same holds for orbifold and log plurigenera.

**Lemma 0 (one cover for all nearby t).** M_{t₀} is LCK with proper potential [book 2208.07188, Thm 12.30: an improper potential can be replaced by a proper one without changing I]. So there are:
* a primitive class ϑ ∈ H¹(M, ℤ), with associated ℤ-cover π: M̃ → M and deck generator γ;
* a smooth function φ: M̃ → ℝ_{>0} with γ\*φ = λφ, 0 < λ < 1, and φ strictly I_{t₀}-psh.

Strict psh-ness is an open C²-condition. Because γ\*φ = λφ, it can be checked on the compact fundamental annulus Ā := φ⁻¹[λa, a]. Hence φ is strictly I_t-psh for |t − t₀| < ε₀.

For those t, (M̃, Ĩ_t, φ) is the Kähler ℤ-cover of an LCK structure with proper potential on M_t. Its metric completion C_t = M̃ ∪ {o} is a normal Stein space, and γ extends to a contraction fixing o [book Thm 12.50, n ≥ 3]. Its ring O_fin,t of γ-finite holomorphic functions is finitely generated, and C_t = Spec O_fin,t [OV8 Thm 6.3; PA (F1)]. **The underlying topological cover M̃, the map γ and the function φ are the same for all t near t₀.**

Choose a T-invariant closed 1-form representing ϑ (T is defined in §1; for §2 any representative works). Let Φ: M̃ → ℝ be a primitive of π\*ϑ with Φ∘γ = Φ + 1. Every sublevel band {a ≤ Φ ≤ b} is compact.

## 1. Lemma S: semisimplicity holds on every potential cover

**Lemma S.** Let M be a compact Vaisman manifold with n ≥ 3. Let M̃_ϑ → M be any ℤ-cover that is the Kähler cover of an LCK structure with proper potential, with deck generator γ. Then γ\* is diagonalisable on O_fin(M̃_ϑ ∪ {o}).

The book proves this (Thm 16.14) for the cover of a Vaisman metric. Here the cover is arbitrary. This matters because the cover of Lemma 0 is fixed at t₀ and need not be the Vaisman cover of M_t.

*Proof.* Fix a Vaisman metric g on M with Lee field θ♯. The fields θ♯ and Iθ♯ are commuting holomorphic Killing fields. Let T be the closure in Isom(M, g) of the group they generate; T is a compact torus acting holomorphically.

1. **Drift is linear.** Average the representative of ϑ over T. Then for v ∈ Lie T, ι_vϑ is a constant c(v), because d(ι_vϑ) = L_vϑ = 0. The flow of v lifts to a flow Φ^v_s on M̃_ϑ that commutes with γ, and Φ(Φ^v_s x) = Φ(x) + s·c(v).
2. **Bounded drift gives semisimple action.** Let V be a generalised eigenspace of γ\* in O_fin. V is finite-dimensional and invariant under the lifted flows, which commute with γ. If c(v) = 0, the lifted flow preserves the compact bands of Φ. Hence {(Φ^v_s)\*|_V} is a bounded one-parameter group, so L_ṽ|_V is semisimple.
3. **c does not vanish on span(θ♯, Iθ♯).** Suppose it did. Then the lifted holomorphic ℂ-orbits z ↦ exp(zξ̃)x, with ξ = θ♯ − iIθ♯, would stay in a compact band. By Liouville, every holomorphic function on M̃_ϑ would be constant on these orbits. This is impossible, because C_ϑ is Stein and ξ̃ has no zeros.
4. **All of Lie T acts semisimply.** Pick u₀ = αθ♯ + βIθ♯ ≠ 0 with c(u₀) = 0. On holomorphic functions L_{Iθ♯} = iL_{θ♯}, so L_{u₀} = (α + iβ)L_{θ♯}. Hence L_{θ♯} is semisimple. Since Lie T = ker c + span(θ♯, Iθ♯), every L_v|_V is a sum of commuting semisimple operators.
5. **A power of γ lies in the lifted torus.** c is integral on the lattice Λ_T = ker(exp: Lie T → T) and nonzero. Choose v ∈ Λ_T with c(v) = k ≠ 0. The lift of the closed loop exp(sv)x, s ∈ [0,1], ends at γ^k x, so the time-1 lifted flow of v is γ^k.
6. **Conclusion.** Hence γ^{k\*}|_V = exp(L_ṽ) is semisimple. A power of a non-semisimple invertible operator is not semisimple, so γ\*|_V is semisimple. ∎

By Lemma 0 and Lemma S, γ\* is diagonalisable on O_fin,t for every |t − t₀| < ε₀.

## 2. Flat bundles, eigenfunctions and the operators D(t, ν)

For ν ∈ ℂ\* let F_ν → M be the flat line bundle with monodromy ν along γ.

**Gauge.** Locally in ν fix a branch of log ν. A section s of F_ν is a function on M, and it corresponds to the function f = e^{(log ν)Φ}·(s∘π) on M̃. Then:
* f∘γ = νf;
* ∂̄_t f = e^{(log ν)Φ}·π\*D(t, ν)s, where D(t, ν) := ∂̄_t + (log ν)·ϑ^{0,1}_t.

Hence H⁰(M_t, F_ν) = ker D(t, ν) is identified with R_t[ν] := {f ∈ O(M̃, Ĩ_t) : γ\*f = νf}, the ν-eigenspace in O_fin,t. Holomorphic functions on M̃ extend over o by normality.

D(t, ·) is holomorphic, in fact affine in log ν, and continuous in t, as a map between fixed Sobolev spaces. Identify the bundles Λ^{0,q}_t with Λ^{0,q}_{t₀} by the projection, for t near t₀. The same holds for D₁(t, ν) on (0,1)-forms, and D₁D = 0.

**Closedness.** Interior elliptic estimates for ∂̄_t are uniform in t. Hence if f_j ∈ R_{t_j}[ν_j] with ‖f_j‖_{L²(Ā)} = 1, t_j → t₁ and ν_j → ν_∞ ≠ 0, then a subsequence converges in C^∞_loc(M̃) to a nonzero element of R_{t₁}[ν_∞]. In particular, for a closed disc D̄ ⊂ ℂ\* whose closure contains no eigenvalue at t₁, no t near t₁ has an eigenvalue in D̄.

## 3. Lemma H1: h¹ = h⁰ off a finite set (at t₀)

By PA (F3) and §3 there is a good ℂ\*-action ρ on C_{t₀} commuting with γ. The quotient X = M̃/ρ(ℂ\*) is a projective orbifold with ample orbi-line bundle L, and dim X = n − 1 ≥ 2. Moreover R_j := {weight-j holomorphic functions on M̃} = H⁰(X, O_X(jL)) is finite-dimensional, and R_j = 0 for j < 0.

**Lemma H1.** There is a finite set Σ¹ ⊂ ℂ\* such that h¹(M_{t₀}, F_ν) = h⁰(M_{t₀}, F_ν) for all ν ∉ Σ¹.

*Proof.*
1. **Cartan–Leray.** The Cartan–Leray sequence of the free ℤ-action gives
   0 → H¹(ℤ, H⁰(M̃, O)_ν) → H¹(M, F_ν) → H⁰(ℤ, H¹(M̃, O)_ν) → 0.
   Here (·)_ν denotes the twisted action. The middle-left term is coker(γ\* − ν), and the right term is ker(γ\* − ν | H¹(M̃, O)).
2. **Weight decomposition.** ρ(S¹) commutes with γ and acts on everything, F_ν included. The isotypic projection P_j is an idempotent chain map, so it commutes with cohomology and is exact on the sequence above. H¹(M, F_ν) is a finite-dimensional S¹-module, so it is the direct sum of its weight pieces.
3. **Weight pieces of H¹(M̃, O).** Compute with the ρ-invariant affine Stein cover {z_i ≠ 0}. A weight-j holomorphic function on an affine piece U_I is a holomorphic section of O_X(jL) over U_I/ℂ\*. So P_j H^q(M̃, O) = H^q(X^{an}, O_X(jL)), which by GAGA equals H^q(X, O_X(jL)).
4. **Only finitely many weights contribute.** For j ≫ 0, Serre vanishing kills H¹(X, O(jL)). For j ≪ 0, use Serre duality on the Cohen–Macaulay X: divisorial sheaves on quotient singularities are CM, so H¹(X, O(jL)) ≅ H^{n−2}(X, O(K_X − jL))\*. This vanishes for −j ≫ 0 because n − 2 ≥ 1. Hence H¹(M̃, O) = ⊕_{|j| ≤ J} H¹(X, O(jL)) is finite-dimensional. Set Σ¹ := Spec(γ\*|_{H¹(M̃, O)}), a finite set of nonzero numbers.
5. **Weight-j count.** In weight j the sequence reads
   h¹(M, F_ν)_j = dim coker(γ\* − ν | R_j) + dim ker(γ\* − ν | H¹(X, O(jL))).
   R_j is finite-dimensional, so dim coker = dim ker on R_j.
6. **Summation.** Summing over j gives h¹(M, F_ν) = h⁰(M, F_ν) + dim ker(γ\* − ν | H¹(M̃, O)). ∎

Put ν₁ := min(1, min{|σ| : σ ∈ Σ¹}) > 0. Every ν with 0 < |ν| < ν₁ satisfies Lemma H1. This is the **persistent range**.

## 4. Theorem P: eigenvalues persist with multiplicity in the persistent range

**Theorem P.** Let ν₀ be an eigenvalue of γ\* at t₀ with 0 < |ν₀| < ν₁, and m := dim R_{t₀}[ν₀]. Then there are a disc D ∋ ν₀ and ε > 0 such that for |t − t₀| < ε:
1. γ_t\* has no eigenvalue on ∂D;
2. the space W_D(t) := ⊕_{ν∈D} R_t[ν] has dimension exactly m;
3. t ↦ W_D(t) is continuous, as m-dimensional subspaces of C^k(K), for every compact K ⊂ M̃ and every k.

If ν₀ is **not** an eigenvalue at t₀, then (1) and (2) hold with m = 0, by closedness (§2).

*Proof.*

**(a) Lyapunov–Schmidt reduction.** Work at (t₀, ν₀) with D₀ := D(t₀, ν₀) and fixed Hermitian metrics. Set:
* H⁰ := ker D₀, of dimension m;
* H¹ := the harmonic (0,1)-forms representing H¹(M_{t₀}, F_{ν₀}). By Lemma H1 this also has dimension m.

Use the Hodge decomposition Ω^{0,1} = im D₀ ⊕ H¹ ⊕ im D₁₀\*, with Π₀ the projection onto im D₀. For (t, ν) near (t₀, ν₀):
* define u(t, ν): H⁰ → (H⁰)^⊥ by u := −(Π₀D(t, ν)|_{(H⁰)^⊥})⁻¹ Π₀D(t, ν)|_{H⁰};
* define Φ_t(ν) := Π_{H¹} D(t, ν)(1 + u): H⁰ → H¹, an m×m matrix that is holomorphic in ν and continuous in t.

Write w := D(t, ν)(1 + u)h = Φh + Nh, where Nh ∈ im D₁₀\*. Integrability (D₁D = 0) and the elliptic estimate on im D₁₀\* (Kuranishi's argument) give
‖N(t, ν)h‖ ≤ Cδ·‖Φ_t(ν)h‖, with δ → 0 as (t, ν) → (t₀, ν₀).
Hence ker D(t, ν) = (1 + u)(ker Φ_t(ν)).

**(b) The central fibre.** Φ_{t₀}(ν₀) = 0, and dΦ_{t₀}/dν(ν₀) = ν₀⁻¹K with K := Π_{H¹}(ϑ^{0,1} ∧ ·)|_{H⁰}.

K is injective. Suppose ϑ^{0,1}s₀ = D₀s₁ with s₀ ≠ 0. Put f₀ = e^{(log ν₀)Φ}s₀ and f₁ = e^{(log ν₀)Φ}s₁. Then
G := f₁ − ΦF, with F := f₀, is holomorphic and satisfies (γ\* − ν₀)G = −ν₀F ≠ 0 and (γ\* − ν₀)²G = 0.
This contradicts semisimplicity at t₀ (Lemma S). So K is invertible, and det Φ_{t₀} has a zero of order exactly m at ν₀ and no other zero in a small disc D.

**(c) Counting at nearby t.** By Rouché, det Φ_t has exactly m zeros in D, with multiplicity, for t near t₀. It has none on ∂D, which gives (1).

Smith form over O_{ν₁} gives ord_{ν₁} det Φ = Σ(partial multiplicities) ≥ dim ker Φ(ν₁). Hence Σ_{ν∈D} dim R_t[ν] ≤ m.

**(d) The Keldysh contour projector.** For a ∈ ℂ^m ≅ H¹ set
F_t(ν) := e^{(log ν)Φ}(1 + u(t, ν))Φ_t(ν)⁻¹a and 𝒫_t(a) := (1/2πi)∮_{∂D} F_t(ν) dν.
* **Holomorphy.** ∂̄F_t(ν) = e^{(log ν)Φ}(a + NΦ⁻¹a). The operator NΦ⁻¹ is bounded by (a), so it is holomorphic across the poles. Hence ∮∂̄F_t = 0 and 𝒫_t(a) is holomorphic on M̃.
* **Image lies in W_D(t).** Laurent-expand at a pole ν₁ of Φ⁻¹ in D. The relation γ\*F_t(ν) = νF_t(ν) gives (γ\* − ν₁)F₋₁ = F₋₂, and so on, so the residue F₋₁ is a generalised eigenfunction. By Lemma S at t it is an eigenfunction. Thus 𝒫_t: ℂ^m → W_D(t).
* **Injectivity.** 𝒫_t is continuous in t, because Φ_t⁻¹ is uniformly bounded on ∂D. At t₀ it equals e^{(log ν₀)Φ}ν₀K⁻¹, which is injective. Hence 𝒫_t is injective for t near t₀.
* **Conclusion.** With (c), 𝒫_t is an isomorphism onto W_D(t), which gives (2) and (3). ∎

## 5. Theorem E: continuous linear Hopf embeddings by persistent eigenfunctions

At t₀ put I := ⊕_{0<|ν|<ν₁} R_{t₀}[ν] and S := ℂ ⊕ I.

**Algebraic facts.**
* I is an ideal of R := O_fin,t₀, since |νν′| ≤ |ν| for ν′ in the spectrum. It is 𝔪-primary, since γ is a contraction.
* R is a finite S-module, because R/I is finite-dimensional. By Artin–Tate, S is finitely generated.
* For any g ∈ I and x ∉ V(g), R_g = S_g. Hence Spec R → Spec S is finite and is an isomorphism off the apex, and the apex is the only preimage of 0.

Choose finitely many eigenvalues c₁, …, c_r (all with |c_i| < ν₁) such that ⊕_i R_{t₀}[c_i] generates S. Let m_i := dim R_{t₀}[c_i].

Apply Theorem P to the c_i, with pairwise disjoint discs D_i. Choose continuous bases g_{i,1}(t), …, g_{i,m_i}(t) of W_i(t) := W_{D_i}(t), with g_{i,k}(t₀) eigenfunctions. Set N := Σ_i m_i and
Ψ_t := (g_{i,k}(t))_{i,k}: M̃ → ℂ^N.

Then Ψ_t∘γ = A_t∘Ψ_t, where A_t is block-diagonal, continuous in t, semisimple (Lemma S), and has spectrum in ∪D_i ⊂ {|ν| < 1}.

**Theorem E.** For t near t₀, Ψ_t is an injective immersion M̃ → ℂ^N∖0 with closed image. It extends to a finite map C_t → ℂ^N that sends o ↦ 0. It induces an embedding M_t ↪ (ℂ^N∖0)/⟨A_t⟩. The closure Y_t := Ψ_t(M̃) ∪ {0} is an irreducible n-dimensional affine variety, and Y_t∖0 = Ψ_t(M̃) is smooth.

*Proof.* At t₀ the statement is the algebra above. For t near t₀:
1. **Uniform shell bounds.** By continuity, r₁ ≤ |Ψ_t| ≤ r₂ on Ā, and Ψ_t is an immersion near Ā. Choose ρ̄ with spec-rad(A_{t₀}) < ρ̄ < 1. Then ‖A_t^{±k}‖ is bounded by Cρ̄^{±k} uniformly near t₀.
2. **Bounded translates.** If Ψ_t(x) = Ψ_t(γ^k y) with x, y ∈ Ā, then |k| ≤ K₀.
3. **Injectivity by contradiction.** Take a sequence of counterexamples t_j → t₀. A subsequence converges to a coincidence Ψ_{t₀}(x) = Ψ_{t₀}(y′), which forces x = y′. This contradicts uniform local injectivity of C¹-close immersions.
4. **Properness and algebraicity.** Properness follows from the shell bounds and equivariance. The coordinates of Ψ_t are regular functions on C_t. So the image of C_t is closed, analytic and constructible, hence equal to the irreducible variety Y_t. ∎

## 6. Theorem U: a fixed good ℂ\*-action (closes gap (U))

**The fixed grading.** Let Γ₀ ⊂ ℂ\* be the group generated by c₁, …, c_r. Grade ℂ[z] = ℂ[z_{i,k}] by Γ₀ with deg z_{i,k} = c_i, and let Q_c be the degree-c part.

Q_c is finite-dimensional. Each |c_i| < 1, so a monomial of degree c has total degree at most log|c|/log max|c_i|.

Choose a homomorphism w₀: Γ₀ → ℤ with w₀(c_i) > 0 for all i. It exists because ℓ(c) := −log|c| is a positive homomorphism Γ₀ → ℝ and rational homomorphisms are dense in Hom(Γ₀, ℝ). Let ρ₀(z) act on block i by the scalar z^{w₀(c_i)}. Then:
* ρ₀ commutes with every block-diagonal A_t;
* **every element of Q_c is w₀-homogeneous of degree w₀(c)**;
* w₀ is fixed: it does not depend on t.

**Theorem U.** There is ε > 0 such that ρ₀(ℂ\*)·Y_t = Y_t for all |t − t₀| < ε. Consequently ρ_t := Ψ_t⁻¹∘ρ₀∘Ψ_t is a good holomorphic ℂ\*-action on (M̃, Ĩ_t). It commutes with γ, and it depends continuously on t.

*Proof.*
1. **Graded kernel at t₀.** Let ev_t: ℂ[z] → O_fin,t be given by z_{i,k} ↦ g_{i,k}(t), so that I_t := ker ev_t is the ideal of Y_t. At t₀, ev is Γ₀-graded and ev_{t₀}(Q_c) = S[c] = R_{t₀}[c]; the second equality holds because |c| < ν₁. So I_{t₀} is Γ₀-graded. Let 𝒞_\* be the finite set of degrees of a generating set of I_{t₀}.
2. **Persistence on the relevant clusters.** Apply Theorem P, or closedness when R_{t₀}[c] = 0, to every c ∈ 𝒞_\*, with discs D(c) small and disjoint. Shrink them so that every product of eigenvalues from ∪D_i corresponding to a monomial in Q_c lies in D(c); this is a finite condition. Then for t near t₀:
   ev_t(Q_c) ⊆ W_{D(c)}(t), which has dimension dim R_{t₀}[c] = rank ev_{t₀}|_{Q_c}.
   Rank is lower semicontinuous: ev_t is continuous into C⁰(Ā), and restriction to Ā is injective on holomorphic functions. Hence rank ev_t|_{Q_c} is constant, and K_c(t) := I_t ∩ Q_c is a continuous family of subspaces of constant dimension with K_c(t) → K_c(t₀).
3. **Dimension bound (Chevalley).** Let L_t := (K_c(t))_{c∈𝒞_\*}, a point of the product of Grassmannians G = ∏ Gr(Q_c). Consider the incidence variety 𝒱 = {(L, z) : P(z) = 0 for all P ∈ L} ⊂ G × ℂ^N. Local fibre dimension is upper semicontinuous on 𝒱 [EGA IV 13.1.3], and dim₀ V(L_{t₀}) = dim₀ Y_{t₀} = n. Hence dim₀ V(L_t) ≤ n for t near t₀.
4. **Components pass through 0.** V(L_t) is A_t-invariant: L_t is A_t-stable, since A_t is block-diagonal. A_t contracts, so some power of A_t fixes each irreducible component and drives it to 0. Every component therefore passes through 0, and dim V(L_t) ≤ n.
5. **Y_t is a component.** L_t ⊆ I_t, so Y_t ⊆ V(L_t). Y_t is irreducible of dimension n, so it is an irreducible component of V(L_t).
6. **Invariance.** V(L_t) is cut out by w₀-homogeneous polynomials, so it is ρ₀-invariant. The connected group ρ₀(ℂ\*) preserves each irreducible component, so ρ₀(Y_t) = Y_t.
7. **Properties of ρ_t.** Positive weights make ρ₀ contract ℂ^N to 0, so ρ_t is good. It commutes with γ because ρ₀ commutes with A_t. Continuity in t follows from that of Ψ_t. ∎

*Remarks.*
* No uniform degree bound and no Hilbert-function constancy were needed; this is where the earlier attempts stalled. The trick is to keep only the part of I_t that lies in the **t₀-graded** pieces Q_c. That part is automatically w₀-homogeneous, and Chevalley shows it still cuts Y_t out as a component.
* Accidental eigenvalue relations at t, which made 𝒢_t jump densely in the Hopf example, never enter.

## 7. The holomorphic orbifold family (set-up for gap (O))

Fix |q| < 1. Set:
* H_q := (ℂ^N∖0)/⟨ρ₀(q)⟩, a fixed compact weighted Hopf manifold;
* E := ℂ\*/q^ℤ, an elliptic curve acting holomorphically on H_q through ρ₀;
* ℙ(w) := H_q/E, a fixed weighted projective space with weights w₀(c_i), each repeated m_i times.

For |t − t₀| < ε:
* M′_t := (Y_t∖0)/⟨ρ₀(q)⟩ ⊂ H_q is an E-invariant compact complex submanifold. Through Ψ_t, M′_t ≅ M̃_t/⟨ρ_t(q)⟩.
* X_t := M′_t/E ⊂ ℙ(w) is a quasi-smooth projective orbifold.
* By PA Theorem B (with ρ = ρ_t) and Fact κ-mult, κ(M_t) = κ(M′_t) = κ^{orb}(X_t).

Ψ_t → Ψ_{t₀} in C¹ on compacts. So M′_t is a C¹-small normal graph over M′_{t₀}, and t ↦ [M′_t] is a continuous path in the Douady space 𝒟 of H_q. It lies in the fixed locus 𝒟^E, which is a closed analytic subspace because E acts holomorphically on 𝒟.

**Chain of discs.** Every point of a small connected representative of the germ ((𝒟^E)_red, [M′_{t₀}]) can be joined to [M′_{t₀}] by a finite chain of holomorphic discs. The proof is the Noether-normalisation argument of PA §1.

Over each disc Δ the pulled-back universal family 𝒵_Δ ⊂ H_q × Δ is flat with smooth fibres, hence smooth over Δ. It is E-invariant, and E acts fibrewise with finite stabilisers, since all weights are positive.

**Local triviality.** E is compact, so the action is proper. A holomorphic slice S at z, invariant under the finite stabiliser G_z and submersive over Δ, exists after linearising G_z. A G_z-equivariant submersion is locally a product. Hence the stack [𝒵_Δ/E] is locally [S₀/G_z] × Δ, a **locally trivial** smooth proper orbifold family. Its coarse space 𝒳_Δ ⊂ ℙ(w) × Δ is **projective over Δ**, and its branch divisor 𝒟_Δ (standard coefficients 1 − 1/m) is locally a product.

**Plurigenera along the discs.** For every fibre Z_b:
* the generator v of E is a nowhere-vanishing holomorphic field, so K_{Z_b} ≅ π\*K^{orb}_{X_b};
* by Lemma A, E acts trivially on H⁰(Z_b, K^k).

Hence P_k(Z_b) = h⁰(X_b, O(⌊k(K_{X_b} + Δ_b)⌋)) =: P^{orb}_k(X_b) for every b on every disc.

## 8. Gap (O): invariance of orbifold Kodaira dimension along the discs

**(S_klt) — the published input, quoted from memory.** Let f: 𝒴 → Δ be a smooth projective morphism onto a disc. Let B be an effective ℚ-divisor whose support is snc relative to Δ, with coefficients in [0, 1). Then h⁰(Y_s, m(K_{Y_s} + B_s)) is independent of s for every m with mB integral.

Attribution: this is Siu's invariance of plurigenera in its twisted form (Y.-T. Siu, *Extension of twisted pluricanonical sections with plurisubharmonic weight and invariance of semipositively twisted plurigenera…*, 2002). Simplified proofs and the klt/log formulation are due to M. Păun, *J. Differential Geom.* 76 (2007), and B. Berndtsson–M. Păun (2012); Hacon–McKernan and Hacon–McKernan–Xu also use it. **The exact theorem number and hypotheses must be checked;** see §10.

**Proposition O.** Along each disc Δ of §7, κ^{orb}(X_s) is constant.

*Proof.*
1. **Simultaneous resolution.** 𝒳_Δ is locally (V/G) × Δ, compatibly with 𝒟_Δ. Take a log resolution π: 𝒴 → 𝒳_Δ of (𝒳_Δ, 𝒟_Δ) that is functorial with respect to smooth morphisms (Bierstone–Milman, Włodarczyk, Kollár's *Lectures on Resolution* Thm 3.36 and its analytic version; Temkin for analytic spaces). On each local model it equals (resolution of V/G) × Δ. Hence, after shrinking Δ, 𝒴 → Δ is smooth and projective, and the exceptional divisor plus the strict transform is snc relative to Δ.
2. **The klt pair on the resolution.** The fibre pair (X_s, Δ_s) is klt, being a finite quotient of a smooth germ with its branch divisor. Write K_𝒴 + B = π\*(K_𝒳 + 𝒟_Δ) + E with B, E ≥ 0 without common components, coef B < 1 and E exceptional. The coefficients are locally constant in s because of the local product structure.
3. **Comparison of plurigenera.** For m divisible by the global index, m(K_X + Δ) is Cartier and mB, mE are integral. Then H⁰(X_s, m(K + Δ)) ≅ H⁰(Y_s, m(K + B)), because E is exceptional and effective.
4. **Conclusion.** (S_klt) makes these numbers constant in s, and Fact κ-mult turns this into constancy of κ^{orb}. ∎

## 9. Main theorem and assembly

**Theorem.** Let (M_t)_{t∈ℝ} be a smooth family of compact Vaisman manifolds. Then κ(M_t) is constant.
* For n ≤ 2 no input beyond Iitaka is needed (Theorem 2D).
* For n ≥ 3 the proof uses (S_klt). When a free commuting good action exists, plain Siu suffices instead (PA Theorem D).

*Proof for n ≥ 3.* Fix t₀ and let ε be as in Theorem U. For |t − t₀| < ε:
1. κ(M_t) = κ^{orb}(X_t), by §7.
2. [M′_t] is joined to [M′_{t₀}] by a chain of holomorphic discs in 𝒟^E (§7).
3. κ^{orb} is constant along each disc (Proposition O), and P_k(Z_b) = P^{orb}_k(X_b) at every point of the chain (§7).
4. Hence κ(M_t) = κ^{orb}(X_t) = κ^{orb}(X_{t₀}) = κ(M_{t₀}).

So κ is locally constant on the connected line ℝ, hence constant. ∎

Byproduct (weak OV Conjecture 6.5): locally in t, the leaf spaces X_t all live in one weighted projective space ℙ(w) for one fixed ℂ\*-action. They vary continuously and are joined by holomorphic projective orbifold families.

## 10. What a checker must verify

1. **(S_klt)**: the exact statement and reference for the log-smooth klt form of Siu's theorem. This is the only non-elementary input not proved here, and it was quoted without a literature check.
   If only the twisted form "mK + L with I(h|_{X₀}) = O" is available, a short reduction to m(K + B) is needed. A standard route iterates with L = (m − 1)(K + B) + B, which carries the metric of minimal singularities. This is the usual Păun step and is not reproduced here.
2. **Standard tools used.** Each was used as stated in the text:
   * OV structure theory for LCK manifolds with potential, n ≥ 3 (completion, algebraic cone, γ-finite = regular; book Thm 12.30, 12.50; OV8 Thm 6.3);
   * Cartan–Leray for free ℤ-actions;
   * GAGA, Serre vanishing and Serre duality on projective orbifolds (CM-ness of divisorial sheaves on quotient singularities);
   * Kuranishi-type Lyapunov–Schmidt with elliptic estimates;
   * Rouché/Hurwitz for det;
   * Smith normal form for holomorphic matrix germs;
   * Artin–Tate;
   * EGA IV 13.1.3;
   * Douady spaces of compact submanifolds (topology near a submanifold point given by C¹ normal graphs);
   * holomorphic slices for compact group actions with finite stabilisers;
   * functorial resolution of analytic spaces commuting with smooth morphisms.
3. **Points where an error is most likely.**
   * The exactness of P_j in Lemma H1 on non-Hausdorff-free Fréchet cohomology. Only algebraic idempotent chain maps are used, so this should be safe.
   * The estimate ‖N h‖ ≤ Cδ‖Φh‖, uniform on a small disc.
   * Removability of NΦ⁻¹ at the poles.

## 11. Failed or superseded attempts (this round)

* **Degree bounds through Hilbert-function constancy and multigraded Hilbert schemes.** Abandoned. Persistence gives equality cluster by cluster only on t-neighbourhoods that shrink with the cluster. The Q_c/Chevalley argument of §6 makes uniformity unnecessary.
* **Choosing ρ_t inside 𝒢_t, or as a function of γ_t-eigenvalues.** Impossible in general. In the Hopf example at t = p/q, a single γ-eigenspace contains monomials of different ρ-weights.
* **Killing the orbifold structure by covers.** Covers of M cannot do it, because Brieskorn-type links have π₁(M) = ℤ. Quotienting by E[m] makes E act freely, but only at the cost of singular Z′. So (S_klt), not plain Siu, is needed in the non-free case.
* **Getting persistence from trace or Fredholm-determinant continuity.** False in general. The traces of γ\* jump when h⁰(X, L) jumps, as in a family of polarised X_t. This is why Lemma H1's restriction to the persistent range is essential.

## Evidence / replay

Pure proof; there is no computation. Replay: read this file §§0–9 together with PA §§2–7 (Lemma A, Theorem B, Theorem 2D, Proposition P, Theorem D).
