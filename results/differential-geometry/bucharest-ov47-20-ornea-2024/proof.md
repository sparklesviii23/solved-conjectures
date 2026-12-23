# OV47-20 — subvarieties of Hopf manifolds: normalization and bimeromorphic LCK models

Replay (example check, section 6): `cd solve/OV47-20 && Singular -q check_example.sing` (output in `check_example.log`).

Source: Ornea–Verbitsky, *Principles of Locally Conformally Kähler Geometry*, v6.0, text in
`papers/2208.07188.txt`. Line numbers below refer to that file.

Question 47.20 (lines 33767–33779). Let M be a Hopf manifold and Z ⊂ M a compact complex subvariety.
1. If dim Z = 2, prove that the normalization of Z is a smooth LCK surface.
2. If the normalization of Z is smooth, does it always admit an LCK structure?
3. If dim Z > 2 and the normalization is singular, can Z fail to be bimeromorphic to an LCK manifold? (The authors expect so.)

## Verdict

* **(1) PROVED.** For pure 2-dimensional Z, the normalization is a smooth compact surface. It carries an LCK metric with potential whose Lee form is not exact, so it is strictly LCK and not Kähler (Theorem B).
* **(2) PROVED (answer yes).** If the normalization is smooth and every component has dim ≥ 2, it embeds holomorphically into a linear Hopf manifold and is LCK with potential (Theorem A).
* **(3) PARTIAL, in the authors' expected direction.** Three results:
  * Theorem C1: no Z (dim ≥ 2) is bimeromorphic to a compact Kähler manifold.
  * Theorem C4: if the normalization is singular and some resolution has b₁ = 1, then Z is not bimeromorphic to any compact LCK manifold.
  * Section 6: an explicit family satisfies these hypotheses, for example the 3-fold Z_ex = {xy = z²} ⊂ (C⁴∖0)/⟨λ·Id⟩. So subvarieties of Hopf manifolds that are not bimeromorphic to any LCK manifold exist.
  * Open: Z with singular normalization whose resolutions have b₁ ≥ 2, typically with non-rational transversal singularities (section 7).

Conventions. LCK is as in Definition 3.16 (line 2144): complex dimension > 1, dω = θ∧ω, dθ = 0. "LCK with potential" is as in Definition 12.4 (line 7863). A *Hopf manifold* is as in Definition 17.4 (line 12005): (Cⁿ∖0)/⟨γ⟩ with γ an invertible holomorphic contraction of Cⁿ centred in 0. This includes all linear Hopf manifolds (Cⁿ∖0)/⟨A⟩ with A linear and all |eigenvalues| < 1.

Remark on Kodaira's local definition (Exercise 11.14, lines 7593–7606). There φ is only a contraction germ. The reduction to Definition 17.4 uses the classical fact that such a quotient is (Cⁿ∖0)/⟨γ⟩ for a global γ (Poincaré–Dulac normal form; book §17.4, line 12085). That fact is not re-proved here. All statements below are for Definition 17.4.

Varieties are reduced. Z is compact and, unless stated otherwise, irreducible of dimension d ≥ 1. The normalization of a reducible Z is the disjoint union of the normalizations of its irreducible components (fact N2 below), so the general case follows componentwise.

### Standard facts used without proof

* (N1) Every reduced complex space X has a normalization ν: X^ν → X. It is finite, bimeromorphic and unique up to unique isomorphism. It is local: ν^{-1}(U) → U is the normalization of an open U.
* (N2) The normalization of X = ∪Xᵢ (irreducible components) is ⊔ Xᵢ^ν. A connected normal space is irreducible.
* (N3) Automorphisms of X lift uniquely to X^ν. More generally, a holomorphic map from a normal space to X that is dominant onto each component lifts uniquely to X^ν.
* (N4) A free, properly discontinuous group Γ acting on X lifts to X^ν, and (X/Γ)^ν = X^ν/Γ. This follows from N1 and N3, since X → X/Γ is a local biholomorphism.
* (N5) For an affine algebraic variety V, the analytification of the algebraic normalization is the analytic normalization. A normal variety has normal analytification. An irreducible algebraic variety is analytically irreducible (GAGA, SGA1 XII).
* (N6) A proper bimeromorphic holomorphic map onto a normal space has connected fibres (Zariski's main theorem). A finite bimeromorphic map onto a normal space is an isomorphism.
* (N7) Compact analytic subsets of a Stein space are finite. Two normal Stein spaces with isomorphic C-algebras of holomorphic functions are biholomorphic, by a map inducing the given isomorphism (Grauert–Remmert, *Theory of Stein spaces*, Ch. V).
* (N8) Resolution of singularities of complex spaces, and elimination of indeterminacy of a meromorphic map from a compact manifold by finitely many blow-ups with smooth centres (Hironaka). Blow-ups of compact Kähler manifolds along smooth centres are Kähler (book Example 1.23, line 990).
* (N9) The Riemann extension theorem on normal spaces: a continuous function that is holomorphic off a nowhere-dense analytic subset is holomorphic. Hartogs: functions extend across analytic subsets of codimension ≥ 2 of a normal space.

## 1. Reduction to linear Hopf manifolds

**Lemma 1.1.** Let H = (Cⁿ∖0)/⟨γ⟩ be a Hopf manifold (Def. 17.4). Then there is a holomorphic closed embedding j: H ↪ H_lin into a linear Hopf manifold.

*Proof.* By Lemma 14.17 (line 10105), ⟨γ⟩ acts properly discontinuously on Cⁿ∖0. Theorem 17.2 (line 11861) applies to the Stein variety V = Cⁿ with x = 0. It gives a holomorphic embedding into a linear Hopf manifold. The source is compact, so the image is a closed complex submanifold. ∎

Z ↦ j(Z) preserves the normalization and the bimeromorphic class. Hence **from now on H = (C^N∖0)/⟨A⟩ with A ∈ GL_N(C) a linear contraction**, π: C^N∖0 → H is the quotient map, and Z ⊂ H is compact, irreducible, of dim d ≥ 1.

## 2. The normal cone model of Z^ν

**Lemma 2.1 (algebraic lift).** Let Z̃ = π^{-1}(Z). Then V := Z̃ ∪ {0} is the closure of Z̃ in C^N, and it is an affine algebraic subvariety, invariant under A.

*Proof.* Z̃ is closed in C^N∖0, and A^m z → 0 for z ∈ Z̃, so the closure is Z̃ ∪ {0}. Algebraicity is Theorem 14.10 (line 9783). A-invariance is clear. ∎

**Lemma 2.2 (positive-weight torus).** Let B ∈ GL_N(C) be a linear contraction and X ⊂ C^N an algebraic subvariety with B(X) = X. Then there are linear coordinates z₁..z_N and positive integers w₁..w_N with the following properties. ρ(t) := diag(t^{w₁},…,t^{w_N}) (t ∈ C*) commutes with B, and ρ(t)(X) = X for all t.

*Proof.*
1. Let B = SU be the Jordan–Chevalley decomposition and take coordinates with S = diag(α₁..α_N), where 0 < |αᵢ| < 1. Let L = {χ ∈ Z^N : ∏ αᵢ^{χᵢ} = 1}.
2. L_R^⊥ = {v ∈ R^N : ⟨χ,v⟩ = 0 ∀χ ∈ L} is cut out by integer equations, so its rational points are dense in it. The vector r = (−log|αᵢ|)ᵢ lies in L_R^⊥ and has all rᵢ > 0. A rational point of L_R^⊥ close to r, multiplied by a common denominator, gives w ∈ Z^N_{>0} ∩ L^⊥.
3. If αᵢ = αⱼ then eᵢ − eⱼ ∈ L, so wᵢ = wⱼ. Hence ρ(t) acts by a scalar on each eigenspace of S. So ρ(t) is a polynomial in S and commutes with S, U and B.
4. Let P_{≤k} be the polynomials of degree ≤ k and I = I(X). Since B(X) ⊂ X, B* preserves I_{≤k} := I ∩ P_{≤k}.
5. On P_{≤k}, B* = S*U*. Here S* is diagonal on monomials: z^m∘S = α^m z^m. U* = exp(D) with D f(z) = df_z(Nz), N = log U nilpotent. D preserves degree and is nilpotent on linear forms, so D is nilpotent on P_{≤k} and U* is unipotent. S* and U* commute.
6. By uniqueness of the Jordan–Chevalley decomposition, S* is a polynomial in B*|_{P≤k}. So S* preserves I_{≤k}, and I_{≤k} is the direct sum of its intersections with the S*-eigenspaces.
7. The S*-eigenspace for β is spanned by the monomials z^m with α^m = β. For two such monomials m − m' ∈ L, so ⟨w,m⟩ = ⟨w,m'⟩. Since ρ(t)* z^m = t^{⟨w,m⟩} z^m, ρ(t)* is a scalar on each eigenspace.
8. Hence ρ(t)* preserves every I_{≤k}, so it preserves I and ρ(t)X ⊂ X. Applying this to t^{-1} gives equality. ∎

**Proposition 2.3 (structure).** In the setting of Lemma 2.1 there are:
* an integer p ≥ 1;
* an irreducible component V₁ of V with A^p V₁ = V₁, together with B := A^p and the torus ρ of Lemma 2.2 for (B, V₁);
* the normalization ν: W₁ → V₁, with W₁ = Spec R̄ an affine normal variety, where R̄ is a finitely generated positively graded domain and R̄₀ = C;

such that:

(a) ν^{-1}(0) = {x} is a single point, the ideal R̄₊.

(b) ρ lifts to an algebraic C*-action ρ̂ on W₁ whose only fixed point is x. B lifts to an algebraic automorphism T of W₁ with ν∘T = B∘ν, T∘ρ̂(t) = ρ̂(t)∘T, and T* preserving every graded piece R̄_n.

(c) Y := W₁∖{x} is connected. ⟨T⟩ acts on Y freely and properly discontinuously, and T^m y → x for all y ∈ W₁.

(d) Z^ν ≅ Y/⟨T⟩.

*Proof.*

*Components.* V has finitely many irreducible components V₁..V_r. None of them is {0}, because 0 lies in the closure of Z̃. A permutes them; let p ≥ 1 be minimal with A^pV₁ = V₁.

*Grading.* Since ρ(C*) preserves V₁ (Lemma 2.2), I(V₁) is homogeneous for the w-grading. To see this, expand f∘ρ(t) = Σ tⁿfₙ for f ∈ I and use a Vandermonde argument. So R := C[V₁] is a graded domain, and R₀ = C because every wᵢ > 0.

*Lifting ρ.* C*×W₁ is normal and the action map C*×W₁ → V₁ is dominant. By N3 it lifts to C*×W₁ → W₁, and uniqueness gives the action axioms. So ρ̂ is an algebraic C*-action, R̄ is graded, and R ⊂ R̄ is a graded inclusion.

*Positivity of R̄.* Let f ∈ R̄_n be homogeneous. Taking homogeneous parts of an integral equation gives fᵏ + a₁fᵏ⁻¹ + … + a_k = 0 with a_j ∈ R_{jn}.
* For n < 0 all a_j = 0, so f = 0.
* For n = 0 the a_j are constants, so f is algebraic over C, and f ∈ C.

So R̄ = C ⊕ R̄₊.

*(a).* Let 𝔫 be any maximal ideal of R̄ over R₊. For f ∈ R̄_n with n > 0 the same equation has a_j ∈ R₊ ⊂ 𝔫, so fᵏ ∈ 𝔫 and f ∈ 𝔫. Hence 𝔫 = R̄₊. By N5 the analytic statement follows.

*(b).* B* is a graded automorphism of R, because B commutes with ρ. It extends uniquely to R̄ (N3) and commutes with ρ̂ by uniqueness, so T* preserves the grading. If ρ̂(t)y = y for all t, then ν(y) is fixed by ρ, so ν(y) = 0 and y = x.

*(c).* W₁ is irreducible and normal and dim ≥ 1, so W₁ minus a point is connected.
* For y ∈ W₁, ν(T^m y) = B^m ν(y) → 0. Since ν is proper and ν^{-1}(0) = {x}, T^m y → x.
* Freeness: T^k y = y with y ≠ x gives B^kν(y) = ν(y) ≠ 0, which forces k = 0, because ⟨B⟩ acts freely on C^N∖0.
* Proper discontinuity: Lemma 14.17 applies to the contraction T of W₁ to x.

*(d).*
1. By N2 and N5, V^ν = ⊔ᵢ Wᵢ. By N1, the normalization of Z̃ = V∖0 is Z̃^ν = ⊔ᵢ (Wᵢ∖νᵢ^{-1}(0)), and each piece is connected.
2. A lifts to Â on Z̃^ν. Â acts freely and properly discontinuously, because ν is finite and equivariant. By N4, Z^ν = Z̃^ν/⟨Â⟩.
3. Z is irreducible, so Z^ν is connected. Each fibre of Z̃^ν → Z^ν is a single ⟨Â⟩-orbit, so ⟨Â⟩ acts transitively on the components of Z̃^ν.
4. Hence r = p, and Z^ν = (W₁∖x)/Stab(W₁) = Y/⟨Â^p⟩ = Y/⟨T⟩. ∎

**Lemma 2.4 (equivariant embedding).** Let E ⊂ R̄₊ be the span of all (T*)^k gᵢ, where g₁..g_s are homogeneous algebra generators of positive degree.
* E is finite-dimensional and T*-invariant.
* Φ: W₁ → E^∨, Φ(y)(f) = f(y), is a closed embedding with Φ^{-1}(0) = {x}.
* Φ∘T = A'∘Φ, where A' := (T*|_E)^∨ is a linear contraction.
* M := dim E ≥ dim W₁ = d.
* Φ̄: Z^ν = Y/⟨T⟩ → H' := (E^∨∖0)/⟨A'⟩ is a closed holomorphic embedding of complex spaces.

*Proof.*
1. E lies in ⊕_{n ≤ max deg gᵢ} R̄_n, which is finite-dimensional because R̄₀ = C. Sym E → R̄ is onto, so Φ is a closed immersion of affine varieties, hence an analytic closed embedding.
2. Φ(x) = 0, because E ⊂ R̄₊, and Φ is injective.
3. Equivariance: Φ(Ty)(f) = (T*f)(y).
4. Let T*f = βf with f ≠ 0 and pick y with f(y) ≠ 0. Then βᵐ f(y) = f(Tᵐy) → f(x) = 0, so |β| < 1. A' is invertible because T* is.
5. Φ̄ is well defined and holomorphic, and it is locally the closed embedding Φ.
6. Φ̄ is injective: Φ(y) = A'ᵏΦ(y') implies Φ(y) = Φ(Tᵏy'), so y = Tᵏy'.
7. A proper injective local closed embedding is a closed embedding (Z^ν is compact). ∎

**Lemma 2.5 (the Lee data).** Assume d ≥ 2, so M ≥ 2.
* By Corollary 15.5 (line 10474), H' is LCK with potential: there is ψ: E^∨∖0 → R_{>0} with dd^cψ Kähler and A'*ψ = cψ.
* c ≠ 1. Otherwise ψ would be a psh function on the compact connected H', hence constant, and dd^cψ = 0.
* Put ψ_Y := ψ∘Φ on Y. Then T*ψ_Y = cψ_Y.
* The cover Y → Z^ν is the pullback of E^∨∖0 → H' along Φ̄, and it is connected. Hence the classifying homomorphism ε: π₁(Z^ν) → Z is onto.

## 3. Part (2): smooth normalization ⇒ LCK with potential

**Theorem A.** Let H be any Hopf manifold and Z ⊂ H an irreducible compact subvariety of dim ≥ 2 with smooth normalization. Then:
* Z^ν admits a holomorphic embedding into a linear Hopf manifold;
* Z^ν is LCK with potential, with Kähler Z-cover Y and automorphic potential ψ_Y;
* its Lee form is not exact, so Z^ν is not Kähler (Vaisman's theorem 4.28, line 2667).

The same holds componentwise for reducible Z all of whose components have dim ≥ 2.

*Proof.*
1. Reduce to linear H (Lemma 1.1). Z^ν = Y/⟨T⟩ is smooth, so Y is a complex manifold.
2. Φ|_Y is a closed embedding (Lemma 2.4), so Ω_Y := Φ*dd^cψ = dd^c ψ_Y is Kähler on Y, with T*ψ_Y = cψ_Y.
3. ω := ψ_Y^{-1}Ω_Y is T-invariant and descends to Z^ν. It satisfies dω = θ∧ω with θ = −d log ψ_Y, which is T-invariant and closed. So Z^ν is LCK with potential.
4. Alternatively, Corollary 17.3 (lines 11988–11999) applies directly to (W₁, T, x).
5. Lee form not exact: suppose θ = du on Z^ν. Lift u to ũ on Y. Then d(log ψ_Y + ũ) = 0, so ψ_Y = C e^{−ũ} would be T-invariant, contradicting c ≠ 1. ∎

## 4. Part (1): dim Z = 2

**Theorem B.** Let H be a Hopf manifold and Z ⊂ H a compact subvariety of pure dimension 2. Then Z^ν is a smooth compact complex surface carrying a strictly LCK metric with potential. In particular it is not Kähler.

*Proof.* Work componentwise and reduce to linear H.
1. W₁ is a normal affine surface. By Serre's criterion (R1), Sing(W₁) has dimension ≤ 0, and it is Zariski closed, so it is finite.
2. Sing(W₁) is invariant under the algebraic automorphisms ρ̂(t). For s ∈ Sing(W₁), t ↦ ρ̂(t)s is a continuous map from the connected C* into a finite set, so s is ρ̂-fixed, and s = x by Prop. 2.3(b).
3. Hence Y = W₁∖x is smooth, and Z^ν = Y/⟨T⟩ is smooth.
4. Theorem A gives the LCK metric. ∎

Remark. The C*-action is essential in step 2. Without it, a normal surface may have isolated singular points anywhere.

## 5. Part (3)

From now on Z is irreducible, d ≥ 3 (by Theorem B a singular normalization needs d ≥ 3), and H is linear. Notation is as in §2.

**Lemma 5.1 (π₁ is a bimeromorphic invariant of compact manifolds).** If f: X̂ → X is a proper modification of connected complex manifolds, then f_*: π₁(X̂) → π₁(X) is an isomorphism. Hence bimeromorphic compact complex manifolds have isomorphic π₁ (use N8 to dominate both by a common manifold) and equal b₁.

*Proof.*
1. Since X is normal, f is an isomorphism over X∖C for a closed analytic C of codimension ≥ 2.
2. π₁(X∖C) → π₁(X) is an isomorphism (real codimension ≥ 4), and π₁(X̂∖f^{-1}C) → π₁(X̂) is onto.
3. The composite π₁(X∖C) ≅ π₁(X̂∖f^{-1}C) ↠ π₁(X̂) → π₁(X) is the isomorphism of step 2. So the surjection is injective, and f_* is an isomorphism. ∎

**Lemma 5.2.**
(i) Let P → N be proper and surjective with connected fibres, N connected. Then P is connected.
(ii) If p: P → N is proper, surjective, with connected fibres and N normal, then p_*O_P = O_N.
(iii) In the setting of (ii), let q: P → Q be holomorphic, with Q locally embeddable, and constant on every fibre of p. Then q = φ∘p for a unique holomorphic φ: N → Q.

*Proof.*
(i) Images of open-closed pieces are closed, disjoint, and cover N.
(ii) A holomorphic function on p^{-1}(V) is constant on the compact connected fibres. It descends to a continuous function on V (p is closed and onto), which is holomorphic off the analytic set where p is not an isomorphism. By N9 it is holomorphic.
(iii) φ is continuous because N carries the quotient topology. Near n ∈ N choose local embedding coordinates near φ(n). Their pullbacks under q descend by (ii). ∎

**Theorem C1 (no Kähler model).** Let Z ⊂ H have dim ≥ 2, with no smoothness assumption. Then no compact Kähler manifold is bimeromorphic to Z. That is, Z is not in Fujiki class C.

*Proof.*
1. Suppose X is Kähler and bimeromorphic to Z^ν. By N8 there is a composition of blow-ups with smooth centres X̂ → X, with X̂ Kähler, and a holomorphic bimeromorphic f̂: X̂ → Z^ν.
2. Let g := Φ̄∘f̂: X̂ → H' (Lemma 2.4). Pull back the LCK structure of H': ω̂ = g*ω_{H'}, θ̂ = g*θ_{H'}. Then ω̂ is a closed-Lee-form (1,1)-form, positive wherever dg is injective. That set is the complement of a proper analytic subset, since g is an immersion over the smooth part of Z^ν. So (ω̂, θ̂) is WLCK (Definition 37.31, line 29411).
3. By Proposition 37.34 (line 29428, [APV]), θ̂ is exact.
4. On the other hand, the pullback to X̂ of the Z-cover E^∨∖0 → H' is X̂ ×_{Z^ν} Y. It is connected by Lemma 5.2(i), since f̂ has connected fibres (N6) and Y is connected. Hence g*: H¹(H',R) → H¹(X̂,R) is injective. Since [θ_{H'}] ≠ 0 (c ≠ 1), this contradicts step 3. ∎

**Theorem C2 (no LCK resolution).** Assume Z^ν is singular. Let X be a compact complex manifold with a holomorphic bimeromorphic map f: X → Z^ν and b₁(X) = 1. Then X admits no LCK metric.

*Proof.*
1. *Lee class.* f*: H¹(Z^ν,R) → H¹(X,R) sends the class of ε·(−log c) to a nonzero class, by the connectedness argument of C1. This class spans H¹(X,R), since b₁ = 1. Concretely, θ_f denotes the T-invariant form −d log(ψ_Y∘f̃), descended to X; here X̃ := X ×_{Z^ν} Y with deck generator T̃ and f̃: X̃ → Y.
2. Let (ω_X, θ_X) be an LCK metric. Write θ_X = a θ_f + du. If a = 0, X is globally conformally Kähler, hence Kähler, which contradicts C1. So a ≠ 0.
3. *Kähler cover.* On X̃ put Ψ := −a log(ψ_Y∘f̃) + ũ. Then θ_X lifts to dΨ, so Ω := e^{−Ψ}ω_X is Kähler on X̃ and T̃*Ω = κΩ with κ = c^a ≠ 1.
4. *Singular stratum.* Sing(W₁) is Zariski closed with finitely many components. Each is ρ̂-invariant: a connected group permutes finitely many closed sets, and the sets {t: ρ̂(t)C₁ ⊂ Cⱼ} are closed, disjoint and cover C*. A component other than {x} has dim ≥ 1, since a point component would be ρ̂-fixed. Since Sing(Y) ≠ ∅, pick such a component C and put Σ := C∖{x}. Σ is irreducible, dim Σ ≥ 1, and T^mΣ = Σ for some m ≥ 1, since T permutes the components.
5. *Positive-dimensional fibres.* For every s ∈ Σ, f̃^{-1}(s) has positive dimension. Otherwise f̃ would be finite and bimeromorphic near s onto the normal Y, hence a local isomorphism (N6), and Y would be smooth at s.
6. *A dominating component.* The components of f̃^{-1}(Σ) that dominate Σ all meet the compact set f̃^{-1}(Ū) for any nonempty relatively compact open U ⊂ Σ. So there are finitely many of them, and a power T̃^{m'} preserves each of them (and T^{m'}Σ = Σ). If all had finite generic fibres, the generic fibre f̃^{-1}(s) would be finite, contradicting step 5. Pick a dominating irreducible E with generic fibre dimension k ≥ 1, and let g = f̃|_E.
7. *Volume.* For generic s, set V_E(s) := ∫ Ω^k over the k-dimensional part of g^{-1}(s). This is > 0, since Ω is Kähler on X̃. Change of variables under T̃^{m'} gives V_E(T^{m'}s) = κ^{m'k}V_E(s).
8. *Constancy.* Let ε_E: Ê → E be a resolution (N8) and ĝ = g∘ε_E. The critical values of ĝ over Reg Σ form a proper analytic subset: its image is analytic by Remmert and has measure zero by Sard. Over the connected complement Σ°, ĝ is a proper submersion, hence locally trivial (Ehresmann). So ∫_{ĝ^{-1}(s)} ε_E*Ω^k is constant on Σ°, because Ω is closed.
9. On a dense open Σ°° ⊂ Σ°, ε_E is generically an isomorphism on fibres. There the ĝ-integral equals V_E(s), so V_E is constant on Σ°°.
10. Σ°° ∩ T^{-m'}Σ°° is a nonempty intersection of dense open sets. For s in it, V_E(s) = V_E(T^{m'}s) = κ^{m'k}V_E(s). So V_E(s) = 0, which contradicts step 7. ∎

This is the volume mechanism of Proposition 37.1 (lines 28883–28926), applied over the singular stratum. It generalises Theorem 37.24 / Corollary 37.25 (lines 29341–29347): a blow-up of an LCK manifold along a non-IGCK centre is not LCK. Here Σ/T is never IGCK, since its Lee class is m·(generator) ≠ 0.

**Theorem C3 (every model dominates Z^ν).** Let X be a compact complex manifold bimeromorphic to Z with b₁(X) = 1. Then the bimeromorphic map X ⇢ Z^ν is holomorphic.

*Proof.*
1. Let X̂ be a resolution of the graph (N8), with b: X̂ → X and f̂: X̂ → Z^ν. By Lemma 5.1, b₁(X̂) = 1, so H¹(X̂;Z) ≅ Z, and π₁(X̂) has a unique epimorphism onto Z up to sign.
2. Two connected Z-covers of X̂ arise: X̂ ×_{Z^ν} Y (connected by Lemma 5.2(i) and N6), and X̂ ×_X X̃ for the Z-cover X̃ of X defined by the epimorphism π₁(X) → Z. They correspond to the same kernel, so they are equal; call the cover X̂^♯ and its deck generator τ.
3. This gives a proper map b^♯: X̂^♯ → X̃ with connected fibres (N6, X̃ smooth) and a proper map f̂^♯: X̂^♯ → Y. They intertwine τ with γ^{±1} and with T.
4. For x̃ ∈ X̃, f̂^♯((b^♯)^{-1}(x̃)) is a compact connected analytic subset of Y ⊂ W₁. W₁ is Stein, so by N7 this set is a point.
5. By Lemma 5.2(iii), with target Y ⊂ C^M, f̂^♯ = φ̃∘b^♯ for a holomorphic φ̃: X̃ → Y. φ̃ is equivariant, so it descends to a holomorphic bimeromorphic φ: X → Z^ν. ∎

**Theorem C4 (main result for (3)).** Let Z ⊂ H, with H any Hopf manifold, be irreducible with singular normalization. Assume some (equivalently, by Lemma 5.1, every) compact complex manifold bimeromorphic to Z has b₁ = 1. Then Z is not bimeromorphic to any compact LCK manifold. In particular it is not bimeromorphic to any LCK manifold with potential, any Vaisman manifold, or any Kähler manifold.

*Proof.* If X were a compact LCK manifold bimeromorphic to Z, then b₁(X) = 1. C3 gives a holomorphic bimeromorphic X → Z^ν, and C2 forbids an LCK metric on X. ∎

## 6. Examples satisfying C4: elliptic bundles over singular surfaces

Let P ⊂ P^n be a projectively normal surface with at least one singular point, whose minimal resolution r: P̃ → P has b₁(P̃) = 0. Let A = λ·Id on C^{n+1}, with 0 < |λ| < 1, and let Z_P := (Ĉ(P)∖0)/⟨λ⟩ ⊂ H = (C^{n+1}∖0)/⟨λ⟩, where Ĉ(P) is the affine cone.

* *Z_P is normal and singular.* Projective normality makes Ĉ(P) normal, so Z_P = Z_P^ν. Ĉ(P)∖0 is the C*-bundle O_P(−1)^× over P, so Sing(Z_P) is the union of the elliptic fibres over Sing(P).
* *A resolution with b₁ = 1.* Z' := P̃ ×_P Z_P = (r*O(−1))^×/⟨λ⟩ is a principal E-bundle, E = C*/λ^Z, over the smooth surface P̃, and Z' → Z_P is a resolution.
  * In the homotopy sequence π₂(P̃) → π₁(E) = Z⟨α,β⟩ → π₁(Z') → π₁(P̃) → 1, the boundary is x ↦ ⟨c₁(r*O(−1)),x⟩α. Here α is the circle class, and the image is dZα with d ≥ 1, since r*h has positive degree on non-contracted curves.
  * The fibre class is central. The exact sequence H₁(E) → H₁(Z') → H₁(P̃) → 0 gives b₁(Z') ≤ 1 + b₁(P̃) = 1.
  * b₁(Z') ≥ 1 because the Hopf Lee class pulls back nonzero (proof of C1). So b₁(Z') = 1.
* Hence, by C4, **Z_P is not bimeromorphic to any compact LCK manifold.**

Concrete instance. P = the quadric cone {xy = z²} ⊂ P³, with P̃ = F₂ simply connected, gives Z_ex = {xy = z²} ⊂ (C⁴∖0)/⟨λ⟩. It is a 3-fold, normal, singular exactly along the elliptic curve {x=y=z=0}/⟨λ⟩.
* Singular check (`check_example.sing`, log `check_example.log`): isNormal = 1, dim W = 3, the radical of the singular-locus ideal is (x,y,z), and dim Sing = 1.
* Here π₁(Z') = Z exactly, since the boundary image is Zα (C₀·f = 1 on F₂).
* Sanity check against the book: Z' = Bl_S Z_ex. Theorem 37.24 already forbids LCK on this particular blow-up, because S is not IGCK. C4 extends this to all bimeromorphic models.

The suggested route of LCK resolutions via C*-equivariant blow-ups along orbit-type centres projecting to the leaf space is ruled out by C2 whenever b₁ = 1. Every such centre lies over Σ/T, and Σ/T carries a nonzero Lee class.

## 7. Gaps and open part of (3)

* Hypothesis b₁ = 1 is used in two places. In C2 it makes the Lee class of X a multiple of f*θ_f. In C3 it identifies the Kähler Z-cover of X with the pullback of Y.
* For Z^ν with b₁(resolution) ≥ 2 the question stays open. Typical case: transversal singularities along Σ that are not rational, e.g. P a cone over a plane cubic, where P̃ is ruled over an elliptic curve, b₁(P̃) = 2, and the bound only gives b₁(Z') ≤ 3, so hypothesis b₁ = 1 is not available. Then the exceptional fibres over Sing can carry Lee-nontrivial loops, the volume argument of C2 breaks, and LCK resolutions might exist. This is the natural next test case.
* Kodaira's local definition of Hopf manifolds is covered only via the cited Poincaré–Dulac globalisation (§0).
* External standard theorems are used as stated in N1–N9 and in Lemma 5.1's references: Hironaka resolution and elimination of indeterminacy, ZMT, Stein function-algebra theorem, GAGA for normalization, Ehresmann, Sard, Remmert. Book results used: Thm 14.10, Lemma 14.17, Thm 17.2, Cor. 17.3, Cor. 15.5, Prop. 37.34, Thm 4.28. No literature search was done.

## Corrections still to be made
1. Lemma 5.2(ii)/(iii): add the hypothesis that p is bimeromorphic (true at every use).
2. §6 general P: replace the π₂ argument by the Gysin argument (Z′ ≅ S(L) × S¹, Euler class −r*h, (r*h)² = deg P > 0, so b1(Z′) = b1(P̃) + 1).
Cosmetic: r*h·f = 1 (not C₀·f); in the Thm 37.24 check name the exceptional divisor; mark the Σ/T Lee-class remark as informal.
