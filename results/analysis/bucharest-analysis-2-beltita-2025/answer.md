# ANALYSIS-2: Problem 7.1 of Beltiţă–Beltiţă, "Strong C*-rigidity of the Heisenberg groups" (arXiv:2508.08904)

Status: **partial**. Problem 7.1 is not settled for 1-connected groups. This text is not peer reviewed.

Source used: `source paper 2508.08904.txt` only (Lemma 2.1, Remark 2.2, Example 5.7, §7). Standard facts are marked *(cited)*. Lie-algebra computations: `checks.py`, log `checks.log`.

## 0. Problem, reading, quantifiers

**Problem 7.1.** Do there exist nilpotent Lie groups G1, G2 with Ĝ1 ≃ Ĝ2 (homeomorphic unitary duals) such that C\*(G1), C\*(G2) are not Morita equivalent (version M), or not \*-isomorphic (version I)?

Quantifiers: ∃ G1, G2 with ∃ homeomorphism Ĝ1 → Ĝ2, such that there is **no** Morita equivalence (resp. no \*-isomorphism) C\*(G1) ~ C\*(G2). To answer "yes", every possible equivalence must be ruled out, not just ones that match a chosen homeomorphism.

Reading: in the paper's notation, every upper-case Roman letter stands for a 1-connected Lie group (paper, "General notation", lines 136-137). Example 5.7 and Theorem 1.1 are about 1-connected groups. So the intended question is about **1-connected** nilpotent Lie groups. §1 deals with the literal reading, where groups need not be connected.

Summary of results:

| # | Statement | Status |
|---|---|---|
| P1 | Literal reading, finite nilpotent groups: Z/5 and D8 have homeomorphic duals and non-isomorphic C\*-algebras (version I: yes). Version M has no compact counterexample. | proved |
| A | For 1-connected nilpotent groups, Ĝ1 ≃ Ĝ2 implies equal index, dim G1 ≡ dim G2 (mod 2), and K\*(C\*(G1)) ≅ K\*(C\*(G2)). So the parity / Connes–Thom route in the task plan can never work. | proved (with citations) |
| B | Métivier groups: the dual depends only on (dim centre, dim g/z). This gives a 1-parameter family n_a (a ≥ 1) of pairwise non-isomorphic 10-dimensional 2-step groups, all with the same dual X(2,8). This is simpler than Example 5.7. | proved |
| B5 | In X(k,m) the generic part is topologically intrinsic. Every homeomorphism maps characters to characters, so 1-dimensional representations cannot tell these groups apart. | proved |
| C | For n_a and for the Example 5.7 family, the canonical extensions 0 → J → C\*(G) → Q → 0 have the same quotient, the same K-theory six-term sequence and corresponding KK¹-classes along the family. No invariant computed from K-theory or KK of this composition series tells them apart. | proved (with citations) |
| GAP | Whether C\*(n_1) and C\*(n_a), or the C\*(G(s,t)), are Morita equivalent or \*-isomorphic. | open |

## 1. Literal reading (groups not necessarily connected)

**Proposition 1.** Let G1 = Z/5 and G2 = D8 (dihedral group of order 8). Both are nilpotent Lie groups of dimension 0, and Ĝ1 ≃ Ĝ2. But C\*(G1) is not \*-isomorphic to C\*(G2).

*Proof.*
- D8 is a 2-group, so it is nilpotent.
- D8 has 5 conjugacy classes, so it has 5 irreducible representations, of dimensions 1, 1, 1, 1, 2. Z/5 has 5 characters.
- For a finite group, C\*(G) = ⊕_π M_{dim π}(C) *(cited)*. Every primitive ideal of a finite-dimensional C\*-algebra is maximal, so Ĝ is a finite T1 space, hence discrete.
- So both duals are discrete 5-point spaces, and they are homeomorphic.
- C\*(Z/5) = C^5 is commutative. C\*(D8) = C^4 ⊕ M_2(C) is not. ∎

Remark (version M for compact groups). For a compact Lie group, C\*(G) is the c0-direct sum ⊕_{π∈Ĝ} M_{d_π}(C). The bimodule ⊕_π C^{d_π} is a Morita equivalence with c0(Ĝ). So compact Lie groups with homeomorphic (countable discrete) duals always have Morita equivalent C\*-algebras, and version M needs non-compact groups. This matches the paper's Example B (SU(2), SU(3)), which also only gives version I.

**From here on, all groups are 1-connected and nilpotent.**

## 2. Theorem A: the dual fixes the index, the dimension parity and K\*(C\*(G))

For ξ ∈ g\*, let g_ξ = {X : ξ([X, ·]) = 0}. The index is ind g = min_ξ dim g_ξ = dim g − 2d, where 2d is the maximal orbit dimension.

*(cited: Kirillov, Brown)* For 1-connected nilpotent G, the Kirillov map g\*/G → Ĝ is a homeomorphism.

*(cited: Pukánszky; Corwin–Greenleaf, Representations of nilpotent Lie groups, §3.1)* There are:
- a G-invariant Zariski-open set U ⊂ g\*, made of orbits of dimension 2d, so U is open and dense;
- a linear subspace V_T ⊂ g\* with dim V_T = ind g;
- a set Σ ⊂ V_T that is Zariski-open in V_T and meets each orbit in U exactly once,

such that U/G → Σ is a homeomorphism.

*(cited: Connes' Thom isomorphism)* For 1-connected solvable G, K_i(C\*(G)) ≅ K_{i+dim G}(C).

**Theorem A.** If Ĝ1 ≃ Ĝ2, then ind g1 = ind g2 and dim G1 ≡ dim G2 (mod 2). Hence K_i(C\*(G1)) ≅ K_i(C\*(G2)) for i = 0, 1.

*Proof.*
1. Let Ω_j ⊂ Ĝ_j be the image of U_j/G_j. The quotient map g\* → g\*/G is open, so Ω_j is open. It is dense because U_j is dense. It is homeomorphic to Σ_j, a non-empty open subset of R^{ind g_j}.
2. Let h: Ĝ1 → Ĝ2 be a homeomorphism. Then h(Ω1) is open and non-empty, and Ω2 is dense, so W := h(Ω1) ∩ Ω2 is non-empty and open.
3. W is open in Ω2 ≅ Σ2, so it is homeomorphic to an open subset of R^{ind g2}.
4. h^{-1}(W) is open in Ω1, so W is also homeomorphic to an open subset of R^{ind g1}.
5. By invariance of domain, ind g1 = ind g2.
6. dim g_j = ind g_j + 2d_j, so the two dimensions have the same parity.
7. Connes' Thom isomorphism then gives the K-theory statement. ∎

Consequence. The task plan's idea, "find a pair of different dimension parity with homeomorphic duals", is impossible. K\*(C\*(G)) never distinguishes groups with homeomorphic duals. Any Morita obstruction must come from finer structure: ideals, subquotients, boundary maps.

## 3. Theorem B: Métivier groups and the space X(k,m)

**Definition.** A 2-step nilpotent Lie algebra g = V ⊕ z, with [x+u, y+u'] = β(x,y) for an antisymmetric bilinear β: V × V → z, is a *Métivier algebra* if B_λ := λ∘β is non-degenerate on V for every λ ∈ z\* \ {0}. Put k = dim z and m = dim V (m is even). Then [g,g] = z and the centre is z: if span β(V,V) ≠ z, some λ ≠ 0 kills it, and then B_λ = 0.

Examples:
- k = 1: the Heisenberg algebras.
- n_a (a > 0): V = W1 ⊕ W2 with W_j = C^2, z = C = R^2, β = Ω_c ⊕ φ_a∘Ω_c, where Ω_c(z,w) = z1 w2 − z2 w1 and φ_a = diag(1, a) on R^2. `checks.py` verifies Jacobi and computes Pf(B_λ) = (λ1² + λ2²)(λ1² + a²λ2²). This is ≠ 0 for λ ≠ 0, so n_a is Métivier, with k = 2 and m = 8.

**Lemma B1 (orbits).** Write ξ = (μ, λ) ∈ V\* × z\*.
- If λ ≠ 0, the coadjoint orbit of ξ is V\* × {λ}.
- If λ = 0, the orbit is the single point {ξ}.

*Proof.* Ad\*(exp x)(μ, λ) = (μ − B_λ(x, ·), λ). For λ ≠ 0, x ↦ B_λ(x, ·) is onto V\* because B_λ is non-degenerate. For λ = 0 the action is trivial. The centre acts trivially throughout. ∎

So, as a set, g\*/G = Ω ⊔ C with Ω ≅ z\* \ {0} = R^k \ {0} and C ≅ V\* = R^m. The points of C are exactly the characters, since [g,g] = z.

**Theorem B2 (topology).** A set F = A ⊔ B (A ⊂ Ω, B ⊂ C) is closed in g\*/G if and only if all three hold:
- (i) A is closed in R^k \ {0};
- (ii) B is closed in R^m;
- (iii) if 0 lies in the Euclidean closure of A, then B = C.

Call this space X(k,m). For k = 1 it is Lemma 2.1 of the paper with Y = R^m.

*Proof.* F is closed if and only if its preimage q^{-1}(F) = (A × V\*) ∪ (B × {0}) is closed in V\* × z\*. The closure of A × V\* is cl(A) × V\*. So q^{-1}(F) is closed if and only if:
- cl(A) \ {0} = A,
- B is closed,
- 0 ∈ cl(A) forces V\* × {0} ⊂ q^{-1}(F), i.e. B = C. ∎

**Corollary B3.** All Métivier groups with the same (k,m) have homeomorphic unitary duals (use Brown's homeomorphism *(cited)*). In particular:
- Ĝ_a ≃ X(2,8) for every a > 0, where G_a is the group of n_a;
- every Lie algebra in the paper's Example 5.7 family has dual Lemma-2.1-type over N̂. `checks.py` confirms that Pf of B_ξ on g(s,t)/z equals r³ with r = ξ(Z). So the generic orbits are flat hyperplanes, as the paper states.

**Proposition B4.** For 1 ≤ a < b, n_a is not isomorphic to n_b. So {G_a : a ≥ 1} is an uncountable family of pairwise non-isomorphic 10-dimensional nilpotent Lie groups with homeomorphic duals. n_1 is the complex Heisenberg algebra h_2(C), viewed as a real algebra.

*Proof.*
1. An isomorphism Φ: n_a → n_b maps z = [g,g] onto z. It induces ψ ∈ GL(z) and L ∈ GL(V) with β_b(Lx, Ly) = ψβ_a(x,y).
2. Then B^a_{ψᵀλ} = Lᵀ B^b_λ L, so Pf_a(ψᵀλ) = det(L)·Pf_b(λ).
3. Pf_a = Q1·Q2^a, with Q1 = λᵀλ and Q2^a = λᵀ diag(1, a²) λ. Both are irreducible definite binary quadratics in R[λ1, λ2], which is a UFD.
4. So ψ carries the pair {[Q1], [Q2^a]} of quadratic forms up to scalars onto {[Q1], [Q2^b]}. On Gram matrices S1, S2 this acts as S ↦ ψSψᵀ.
5. Under this action, S1^{-1}S2 changes by similarity, by a positive scalar, and by inversion if the pair is swapped.
6. So ρ = (largest eigenvalue)/(smallest eigenvalue) of S1^{-1}S2, normalised to be ≥ 1, is an invariant. ρ(n_a) = a² (checked in `checks.py`). ∎

**Lemma B5 (intrinsic structure of X(k,m)).** Assume m ≥ 1. Then Ω is exactly the set of points that have a Hausdorff open neighbourhood. Hence any homeomorphism X(k,m) → X(k',m') maps Ω onto Ω' and C onto C', and forces k = k' and m = m'.

*Proof.*
- By B2, the subspace topologies on Ω and on C are the Euclidean ones. Ω is open, so its points have the Hausdorff neighbourhood Ω.
- Let p ∈ C and W ∋ p be open. The complement X \ W is closed and does not contain C. By (iii), 0 is not in the closure of Ω \ W, so W contains a punctured ball {0 < |λ| < ε}.
- Take q ∈ W ∩ C with q ≠ p; this set is open in R^m, so q exists. Take λ_n → 0 in R^k.
- Every open neighbourhood of p or of q contains a punctured ball, so (λ_n) converges to both p and q inside W. So W is not Hausdorff.
- Finally, invariance of domain applied to R^k \ {0} and to R^m gives k = k' and m = m'. ∎

Consequence. For Métivier groups, every homeomorphism of duals maps characters to characters. Every stable isomorphism of the C\*-algebras therefore preserves the canonical ideal J_G of Ω (via the Rieffel correspondence *(cited)*). So version I cannot be settled by counting 1-dimensional representations inside this class.

## 4. Theorem C: the K-theory and KK data of the canonical extensions coincide

Tools:
- *(cited: Green decomposition; Packer–Raeburn)* For a Métivier group, C\*(G) ≅ C0(z\*) ⋊_σ V, a twisted crossed product with trivial action and cocycle σ_λ(x,y) = exp(iλ(β(x,y))/2). Twisted crossed products by the amenable group V are exact under restriction to open and closed subsets Y ⊂ z\*.
- *(cited: Packer–Raeburn stabilisation and Connes' Thom isomorphism)* K\*(C0(Y) ⋊_σ V) ≅ K^{\*+m}(Y), naturally with respect to restriction to closed subsets Y' ⊂ Y. The same holds for twisted crossed products by a 1-connected nilpotent N.

**C1 (canonical extension).** The canonical extension of a Métivier group is

E_G: 0 → J_G = C0(z\* \ {0}) ⋊_σ V → C\*(G) → C\*(V) = C0(R^m) → 0.

The quotient is literally the same algebra for all Métivier groups on the same V. Its K-theory is forced:
- k even: K0 = Z, K1 = Z for J; K0 = Z, K1 = 0 for C\*(G); K0 = Z, K1 = 0 for the quotient. The boundary map δ: K0(C0(R^m)) → K1(J) is an isomorphism.
- k odd: δ is injective with torsion-free cokernel.

J_G is essential (because of B2(iii)).

**C2 (families).** Let β_p, p ∈ P = [1, b], be a continuous family of Métivier brackets on fixed V and z (for example n_a, a ∈ [1, b]). Put 𝒜 = C0(P × z\*) ⋊_σ V, with 𝒥 the part over P × (z\* \ {0}). Evaluation at p gives a morphism of extensions E_P → E_{G_p}, where E_P: 0 → 𝒥 → 𝒜 → C(P) ⊗ C0(V\*) → 0.

By Thom naturality and contractibility of P, evaluation is an isomorphism on all three K-groups. So for p, p' ∈ P there is an isomorphism of six-term sequences K(E_p) ≅ K(E_{p'}) that is the identity on K\*(C0(V\*)).

C\*-algebras of type I groups are separable, nuclear and in the bootstrap class *(cited)*. So the evaluations 𝒥 → J_p are KK-equivalences (UCT, *(cited)*), and the KK¹-classes [E_p] are all images of the single class [E_P].

**C3 (flat extensions over a fixed N; Example 5.7).** `checks.py` presents every g(s,t) on the fixed free 2-step algebra n:
- brackets [Y6,Y5] = Y3, [Y6,Y4] = Y2, [Y5,Y4] = Y1;
- cocycle ω_{s,t} = t e¹∧e⁶ + (s+t) e²∧e⁵ + s e³∧e⁴;
- Jacobi holds, and Pf = r³·s·t·(s+t).

Then C\*(G(s,t)) ≅ C0(R) ⋊_{σ_{s,t}} N *(cited)*, and the canonical extension is

0 → C0(R^×) ⋊ N (= J+ ⊕ J−) → C\*(G(s,t)) → C\*(N) → 0.

- B± := C0(±[0,∞)) ⋊ N has K\* ≅ K^{\*+6}([0,∞)) = 0. So each component δ±: K0(C\*(N)) = Z → K1(J±) = Z is an isomorphism.
- The UCT gives KK¹(C\*(N), C0(R^×)) ≅ Hom(K0(C\*N), K1) = Z², and the class of the extension is (δ+, δ−) ∈ {±1}².
- By C2 (with N in place of V), this class is constant on each connected component of {st(s+t) ≠ 0}. Each branch of the paper's arc s² + st + t² = 1, 0 < t ≤ 1/√3, lies in one component.

Conclusion of §4. For both families (n_a and Example 5.7), C\*(G) is an essential extension of the *same* quotient by isomorphic ideals with trivial Dixmier–Douady class. The spectra satisfy H³(R^k \ {0}) = 0 for k = 1, 2, so once J is known to be continuous-trace it is C0(Ω) ⊗ K. For Example 5.7 this follows from dilations (g(s,t) is graded with Z in degree 3). For n_a it follows from a continuous lift S¹ → GL(V) of λ ↦ B_λ (π₁(GL) → π₁(GL/Sp) is onto); this step is a sketch, **GAP 0** (minor). The six-term sequences and the KK¹-classes agree. Every invariant listed in the task plan coincides: Prim, K-theory of the canonical ideal, the quotient and the whole algebra, boundary maps, and Dixmier–Douady classes.

## 5. GAP and why it is hard

**GAP 1 (main).** Decide whether C\*(G_1) and C\*(G_a) (a > 1), or the C\*(G(s,t)), are Morita equivalent or \*-isomorphic.

By §4, an isomorphism would follow from a classification theorem for essential extensions of C0(R^m) (resp. C\*(N)) by C0(Ω) ⊗ K with given KK¹-class. Kasparov–Voiculescu absorption needs *full* extensions, and these are not full:
- For λ ≠ 0, π_λ(C\*(G)) = K, and elements of C\*(G) have fibres → 0 as |λ| → ∞.
- So a multiplier m ∈ M(J) that vanishes for |λ| < 1 and equals 1 for |λ| > 2 satisfies [m]·τ(Q) = 0 in the corona, with [m] ≠ 0.
- So the ideal generated by τ(Q) is proper.

The obvious geometric isomorphisms, fibrewise f ↦ |det T_λ| f∘T_λ with T_λ ∈ GL(V), extend continuously to λ = 0 only if β_a and β_b are linearly equivalent, i.e. only if n_a ≅ n_b. So any isomorphism must be non-geometric.

**GAP 2.** A "yes" answer to version I needs a pair whose dual homeomorphism mixes characters with infinite-dimensional representations. Lemma B5 excludes this for Métivier groups. The same argument (Lemma 2.1 type spaces, applied recursively) appears to exclude it for all iterated flat central extensions starting from abelian groups (sketch only, not written up). No other source of homeomorphic duals is known here.

**Failed attempts.**
- (a) Parity / Connes–Thom: impossible by Theorem A.
- (b) The Bott coefficient of δ(1) ∈ K¹(S^{k−1} × R) for odd k:
  - for k = 3 it is killed by C0-automorphisms twisting by line bundles (H²(S²) ≠ 0);
  - for k ≥ 5 a Todd-class heuristic says it is 0 in all cases (not written up).
- (c) Dixmier–Douady: H³ vanishes for the strata used. For k = 4, a continuous lift S³ → GL(V) exists because π₃(O/U) = π₄(O) = 0, so DD = 0 there too (sketch, not written up).
- (d) Commutator decay rates as λ → 0 do not survive, because a homeomorphism may reparametrise |λ| arbitrarily.

## 6. Handoff

- **Goal:** answer Problem 7.1 (versions M and I) for nilpotent Lie groups.
- **Assumptions:** 1-connected groups (the paper's convention). Cited facts: Brown–Kirillov homeomorphism, Pukánszky cross-section, Connes–Thom, Packer–Raeburn twisted crossed products with natural Thom isomorphism, Rieffel correspondence, UCT and bootstrap class for type I algebras.
- **Result:**
  - Literal reading, version I: yes (Z/5 vs D8).
  - Theorem A: homeomorphic duals force equal index, equal dimension parity and equal K\*(C\*(G)).
  - Theorem B: Métivier groups give a simple uncountable family n_a of 10-dimensional groups with dual X(2,8).
  - Lemma B5: the strata are intrinsic.
  - Theorem C: all K-theory, KK and Dixmier–Douady invariants of the canonical extensions agree, both for n_a and for Example 5.7.
  - Problem 7.1 for 1-connected groups remains **open**.
- **Failed attempts:** §5 (a)–(d).
- **Evidence:** `checks.py`, `checks.log` in this folder (Jacobi identities, Pfaffians, invariant ρ).
- **Replay:** `python3 -I checks.py`
- **Next test:**
  - Look for an isomorphism-type classification of non-full essential extensions 0 → C0(Ω) ⊗ K → E → C0(R^m) → 0 in which the Busby map "lives at the 0-end". One route is to reduce to extensions over the closed unit ball with boundary sphere, where Pimsner–Popa–Voiculescu-type classification might apply.
  - If such a classification holds, C\*(G_a) are all \*-isomorphic and the answer for this family is "no".
  - Otherwise, look for an invariant sensitive to ρ, for example the asymptotic behaviour of the operator fields in the Ludwig–Regeiba "norm-controlled dual limit" description.
