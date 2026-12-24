# Ornea–Verbitsky, *Principles of LCK geometry* (arXiv:2208.07188), Question 47.63

Status: not peer reviewed. Gaps are marked **GAP**. Citations "OV x.y" refer to the book.

## Verdict

| Part | Reading | Answer |
|---|---|---|
| 1 | A: fixed reference form ω₀ = d^cθ of the given metric | **Yes: exists and is unique** (Theorem 1A). It works for every real α. |
| 1 | B: Einstein-type, Ric_ω = −α d^cθ_ω, α < 0 as stated | **No in general** (Theorem 1B(ii)). Here α < 0 is the *transversally Fano* case, so Aubin–Yau does not apply. Non-existence: Tot°(K_X)/Z with X = Bl_p P². Non-uniqueness: Hopf manifold. |
| 1 | B with the sign of α reversed (K = L^α, α > 0) | **Yes: exists and is unique** (Theorem 1B(i), transverse Aubin–Yau). This is the case the authors' heuristic actually covers. |
| 2 | literal sign (α < 0, i.e. K = L^{\|α\|}); ω in preferred gauge, ω = dd^cφ/φ | **Yes, ω is Vaisman** (Theorem 2). |
| 2 | sign of parts 3–4 (Ric = +α d^cθ, α > 0); preferred gauge | **No** at metric level (Remark in §3, φ_ε on diagonal Hopf). Manifold level in this gauge: open. |
| 2 | literal sign; ω any metric in a conformal class that has a potential | **No** (Proposition 2′). For the sign of parts 3–4 also No, even at manifold level (counter.md Prop 2). |
| 3 | M of complex dimension 2, [θ] ≠ 0 | **Yes** (Theorem 3; uses the surface classification and a degree argument on Inoue surfaces). |
| 3 | n ≥ 3 | **Open.** Reformulated in Proposition 3.1; known families give no counterexample. |
| 4 | — | **No** (Theorem 4: non-diagonal Hopf manifolds). The metric version also fails (Example 4.2). |

## 0. Conventions and the sign audit

M is compact of complex dimension n ≥ 2. The LCK condition is dω = θ∧ω, and the Lee class satisfies [θ] ≠ 0.

- **Cover and potential.** Let M̂ be the universal cover and Γ = π₁(M). Write θ = dψ on M̂, and set φ := e^{−ψ} and ω̃ := φ π^*ω. Then ω̃ is Kähler, and γ^*ω̃ = χ(γ)ω̃ with χ: Γ → R_{>0} the homothety character (OV 3.21). We have γ^*φ = χ(γ)φ and θ = −d log φ.
- **Operators.** d^c = IdI^{-1}, and dd^c = −d^c d = 2√−1 ∂∂̄ (OV Rem. 4.14).
- **"LCK with potential", preferred gauge.** This means ω = dd^cφ/φ for a positive automorphic φ of weight 1 with dd^cφ > 0 (OV 12.4). Then ω = dd^c log φ + d log φ ∧ d^c log φ.
- **Vaisman.** A Vaisman metric is normalised by |θ| = 1. Then ω = ω₀ + θ∧θ^c with ω₀ = d^cθ = dd^c log φ ≥ 0 (OV 8.1–8.3). X := θ^♯ is the Lee field, and Σ = ⟨X, IX⟩ is the canonical foliation.
- **Ricci form.** Ric(ω) := −√−1 ∂∂̄ log( ω^n / (i^{n²} Ω∧Ω̄) ) for any local holomorphic volume form Ω. This is the "traditional" expression in OV Def. 41.10 and represents 2πc₁(M). It depends only on the volume form ω^n, so Ric(cω) = Ric(ω). If (41.3) is read literally as half of this, replace −α by −α/2 everywhere; nothing else changes.
- **Weight bundle and (H_a).** By OV Claim 3.28 and Def. 3.30, holomorphic sections of K_M ⊗ L^b are the holomorphic n-forms η on M̂ with γ^*η = χ^b η. Hence

  K_M ≅ L^a ⟺ there is a nowhere-zero holomorphic n-form Ω̃ on M̂ with γ^*Ω̃ = χ(γ)^{−a} Ω̃.

  The weaker condition **(H_a)** only asks that |γ^*Ω̃/Ω̃| = χ^{−a}. It is equivalent to K_M ≅ L^a ⊗ (unitary flat bundle), and it is all that is used below.
- **Factor 2.** This file uses the literal normalisation of OV Claim 3.28 / Def. 3.30. With it the standard Hopf manifold has K = L^{−n/2}. The hint to OV Ex. 31.24 says K_M = L^{−dim M}, which is off by a factor of 2. counter.md follows Ex. 31.24, so a_counter = 2·a_proof. No sign and no qualitative answer depends on this.

**Hopf normalisation.** Take M = (C^n∖0)/⟨λ·Id⟩ and φ = |z|^{2p}. Then a = −n/(2p) (check2 C2). Every Vaisman metric there has Ric = (n/2)ω₀ > 0 when p = 1.

**Sign audit.** Lemma 1 gives Ric(ω) = −α d^cθ + exact for every LCK metric with K = L^α. So the equation "Ric = −αω₀" in part 1 is the natural, consistent normalisation. However:

- For α < 0 the transverse first Chern class is **positive**: [Ric^T]_B = −α[ω₀]_B (Corollary 3). The model is the Hopf manifold, whose leaf space is P^{n−1}. This is not "c₁(M) negative": c₁(M)_R = 0 always holds under K = L^α. Aubin–Yau needs α > 0.
- Part 2 writes Ric = α d^cθ with α < 0. By Lemma 1′ this is the case K = L^{−α} = L^{|α|}, which is the Aubin–Yau case.
- Parts 3 and 4 write L^{−α} = K with α > 0. This is the Fano case again (Hopf type).

## 1. General lemmas

**Lemma 1 (Ricci identity).** Let (M,ω,θ) be LCK and assume (H_a). Then

  u := log( i^{n²} Ω̃∧Ω̄̃ / π^*ω^n ) − 2aψ

descends to M, and

  Ric(ω) = −a d^cθ + ½ dd^c u.

In particular Ric(ω) = −a d^cθ ⟺ u is constant. Under a conformal change ω′ = e^h ω we get θ′ = θ + dh and u′ = u − (n+2a)h + const. Without any hypothesis, Ric(ω) = Ric(ω̃) + (n/2) d^cθ (check2 C1).

*Proof.* The first term of u has weight −2a. Since γ^*ψ = ψ − log χ, the function u is Γ-invariant. Next,

  Ric(ω) = √−1 ∂∂̄ log(Ω̃∧Ω̄̃/ω^n) = ½ dd^c u + a dd^cψ,

and dd^cψ = −d^c dψ = −d^cθ. For the conformal change, ω′^n = e^{nh}ω^n and ψ′ = ψ + h. The last identity follows by applying the same computation to ω̃. ∎

**Lemma 1′ (converse).** Suppose Ric(ω) = −s d^cθ + ½ dd^c v for some s ∈ R and v ∈ C^∞(M). Then (H_s) holds.

*Proof.* Put h(Ω) := e^{−2sψ − v} Ω∧Ω̄/ω^n. This is a Hermitian metric on K_{M̂}. Its curvature is −∂∂̄ log h = 0 by hypothesis, so it is a flat unitary metric. On the simply connected M̂ there is a parallel, hence holomorphic, section Ω̃ with h(Ω̃) ≡ 1. Since γ^* h = χ^{2s} h, we get |γ^*Ω̃/Ω̃| = χ^{−s}. ∎

**Lemma 2 (normalised Vaisman metrics with a fixed Lee class).** Let (M,ω,θ) be compact Vaisman with ω₀ = d^cθ.

(a) Let ω′ be any normalised Vaisman metric with [θ′] = [θ]. Then θ′^♯ = X, Σ′ = Σ, and θ′ = θ + dg with g basic. Moreover ω₀′ = ω₀ − dd^c g and ω′ = ω₀′ + θ′∧θ′^c.

(b) Conversely, let g be a basic function with ω_T := ω₀ + dd^c g > 0 transversally. Put θ_g := θ − dg and φ_g := e^g φ. Then

  ω_g := ω_T + θ_g∧θ_g^c = dd^cφ_g/φ_g

is a normalised Vaisman metric with Lee form θ_g and Lee field X.

So normalised Vaisman metrics in the Lee class [θ] correspond bijectively to basic transverse Kähler potentials modulo constants.

*Proof.* (a) By OV Prop. 32.1 (Tsukada), θ′^♯ = cX. Then

  1 = |θ′|² = θ′(cX) = c(1 + Xg).

So Xg is constant, and Xg = 0 because g attains a maximum; hence c = 1. Next, θ′(IX) = 0 = θ(IX) gives (IX)g = 0, so g is basic. The remaining formulas follow from d^c d = −dd^c and OV 8.3.

(b) d^c g, dd^c g and θ_g restricted to Σ are basic, because X and IX are holomorphic and kill g. We have θ_g(X) = 1 and θ_g(IX) = 0.

- *Positivity.* ω_T is positive on T/Σ and vanishes on Σ. The form θ_g∧θ_g^c is semipositive with kernel H′ = ker θ_g^{1,0}, and H′ ∩ Σ = 0. Hence ω_g > 0.
- *LCK.* ω_g = dd^cφ_g/φ_g with φ_g automorphic of weight 1, so ω_g is LCK with Lee form −d log φ_g = θ_g.
- *X is Killing.* Lie_X θ_g = d(θ_g(X)) = 0 and Lie_X I = 0, so Lie_X ω_g = 0. As X is also holomorphic, X is Killing.
- *X is the Lee field.* The algebraic identity g_g(X,·) = θ_g(X) θ_g^c(I·) − θ_g^c(X) θ_g(I·) = θ_g holds exactly as it does for (ω,θ). So θ_g^♯ = X.
- *Vaisman.* A closed 1-form whose dual is Killing is parallel: ∇θ_g is both symmetric and skew. So ∇θ_g = 0, and |θ_g|² = θ_g(X) = 1. ∎

**Lemma 3 (Ricci form of a Vaisman metric).** For a normalised Vaisman metric,

  ω^n = n ω₀^{n−1} ∧ θ ∧ θ^c  and  Ric(ω) = Ric^T(ω₀).

Here Ric^T(ω₀) is the transverse Ricci form; it is basic.

*Proof.* The field X^{1,0} = ½(X − √−1 IX) is holomorphic and nonvanishing. So there are local holomorphic coordinates (w, z₁, …, z_{n−1}) with X^{1,0} = ∂_w. Since ω₀ is basic, ω₀ = √−1 Σ h_{jk̄}(z) dz_j∧dz̄_k. In ω₀^{n−1}∧θ∧θ^c only the coefficient (θ∧θ^c)(∂_w, ∂_w̄) survives. That coefficient is a constant, because θ(X) = 1, θ(IX) = 0 and θ^c(IX) = ∓1. Hence ω^n = C · det h(z) · Lebesgue, and

  Ric(ω) = −√−1 ∂∂̄ log det h =: Ric^T(ω₀). ∎

The old check.py, test "Lemma2", confirms this numerically on a Hopf surface with φ = e^f |z|².

**Corollary 3.** Let (M,ω,θ) be Vaisman and assume (H_a). Then u is basic and [Ric^T(ω₀)]_B = −a [ω₀]_B.

*Proof.* Ric and ω₀ are basic, so dd^c u is basic. Hence dd^c(Xu) = Lie_X dd^c u = 0, so Xu is constant, and Xu = 0 by the maximum argument. The same holds for IX. ∎

**Lemma 4 (Vaisman criterion).** Let ω = dd^cφ/φ be LCK with potential. Suppose there is a real holomorphic vector field V on M̂, descending to M, with Vφ = aφ and (IV)φ = bφ for constants (a,b) ≠ (0,0). Then ω is Vaisman, and θ^♯ is a constant multiple of a real linear combination of V and IV.

*Proof.* Put r := (2/(a²+b²))(aV + bIV). Then rφ = 2φ and (Ir)φ = 0. By Cartan, i_r dd^cφ = Lie_r d^cφ − d((d^cφ)(r)) = 2d^cφ, because (d^cφ)(r) = ±(Ir)φ = 0. Hence g̃(r,·) = 2dφ, where the sign is forced by g̃(r,r) > 0. Then g(r,·) = 2 d log φ = −2θ, so θ^♯ = −r/2. Finally Lie_r ω = −2ω + φ^{−1} Lie_r ω̃ = −2ω + 2ω = 0, so θ^♯ is holomorphic Killing. As in Lemma 2(b), ∇θ = 0. ∎

**Lemma 5 (degree of L).** Let g be the Gauduchon metric in the conformal class of an LCK metric. Then deg_g L > 0. Consequently, under (H_a),

  a = deg_g K_M / deg_g L,

and sign(a) = sign(deg_g K_M).

*Proof.* Put the Hermitian metric |f|² := |f|²/φ_g² on L, where f is an automorphic function. Its Chern curvature satisfies √−1 Θ = dd^c log φ_g = d^cθ_g. Then

  2π deg_g L = ∫ d^cθ_g ∧ ω_g^{n−1} = ∫ d(I^{−1}θ_g) ∧ ω_g^{n−1} = (n−1) ∫ I^{−1}θ_g ∧ θ_g ∧ ω_g^{n−1}.

The last integrand is κ_n |θ_g|² ω_g^n with a universal constant κ_n. On the Hopf manifold the integral is positive (it equals ∫ ω₀∧ω^{n−1} > 0), so κ_n > 0. A unitary flat bundle has degree 0, hence deg K = a deg L. ∎

## 2. Part 1

**Theorem 1A (reading A).** Let (M,ω,θ) be compact Vaisman, normalised, with ω₀ := d^cθ, and assume (H_α) for some α ∈ R (in particular α < 0). Then there is exactly one normalised Vaisman metric ω′ with [θ′] = [θ] and Ric(ω′) = −α ω₀. Without the normalisation, ω′ is unique up to a constant factor. Moreover, (H_α) is also necessary.

*Proof.* By Lemma 2, ω′ = ω_g for a basic g. By Lemma 3 and Lemma 1,

  Ric(ω_g) = Ric^T(ω₀) − ½ dd^c log( ω_T^{n−1}/ω₀^{n−1} ) = −αω₀ + ½ dd^c( u − log(ω_T^{n−1}/ω₀^{n−1}) ).

A function on compact M with dd^c v = 0 is constant. So the equation is equivalent to

  (ω₀ + dd^c g)^{n−1} = e^{u+c} ω₀^{n−1}.

The constant c is fixed by ∫ ω_T^{n−1}∧θ∧θ^c = ∫ ω₀^{n−1}∧θ∧θ^c. This holds because ω_T^{n−1} − ω₀^{n−1} = dβ with β basic, and β∧ω₀ has basic degree 2n−1 > 2n−2, so it vanishes.

The transverse Calabi–Yau theorem (El Kacimi; OV Lemma 32.3) gives a basic solution g, unique up to a constant. Equivalently, this is OV Thm. 32.2 with V = e^{u+c} ω^n; note ω_g^n = n ω_T^{n−1}∧θ∧θ^c because the dg-terms die against basic top forms.

For necessity: Ric(ω′) = −αω₀ = −α d^cθ′ − α dd^c g, and Lemma 1′ applies. ∎

**Theorem 1B (reading B).** Assume (H_α) and consider the equation Ric(ω′) = −α d^cθ′ for a normalised Vaisman metric ω′ in the Lee class [θ]. By Lemma 3 and Corollary 3 it is equivalent to the transverse Kähler–Einstein equation Ric^T(ω₀′) = −α ω₀′. By Lemma 1 it is also equivalent to the Monge–Ampère equation

  (ω₀ + dd^c g)^{n−1} = e^{2αg + u + c} ω₀^{n−1}.

(i) **Case α > 0** (K = L^α with positive exponent; transverse c₁ < 0). There is exactly one solution.

*Proof.* The canonical foliation Σ is Riemannian (its transverse metric ω₀(·, I·) is basic) and transversally Kähler. Its leaves are totally geodesic, being orbits of the commuting unit Killing fields X and IX with constant inner products. So Σ is taut, hence homologically orientable (Masa). The transverse Aubin–Yau theorem (El Kacimi) gives a basic g after rescaling ω₀ by 2α. Lemma 2(b) turns g into a Vaisman metric.

Uniqueness: let g₁ and g₂ be solutions. At a maximum of g₁ − g₂ we have dd^c(g₁ − g₂) ≤ 0 transversally, so e^{2α(g₁−g₂)} ≤ 1 there. Hence g₁ ≤ g₂, and by symmetry g₁ = g₂. Lemma 2(a) then gives uniqueness of ω′. ∎

(ii) **Case α < 0** (the question as stated). Existence fails in general, and uniqueness fails even when solutions exist.

- **Non-existence.** Let X = Bl_p P², which is Fano with non-reductive Aut, so it has no Kähler–Einstein metric (Matsushima). Let h be a metric on K_X with dd^c log h > 0, put φ = |v|²_h, and let M_X := Tot°(K_X)/⟨v ↦ λv⟩ with 0 < λ < 1.
  - M_X is Vaisman by Lemma 4, applied with V the real Euler field: Vφ = 2φ and (IV)φ = 0.
  - The tautological form Ω̃ = dτ satisfies γ^*Ω̃ = λΩ̃ while χ = λ². So (H_{−1/2}) holds (check2 C4), and Ric = ½ω₀ + exact.
  - b₁(M_X) = 1, so every Lee class is a positive multiple of [θ]. The canonical leaves are the elliptic fibres, so basic functions are functions on X.
  - The equation becomes Ric(ω_X′) = ½ ω_X′ on X in the class 4πc₁(X). After rescaling, the same holds in every Lee class. So no Vaisman metric on M_X solves reading B.
- **Non-uniqueness.** On the Hopf manifold (C^n∖0)/⟨2⟩, take ω_A = dd^c|Az|²/|Az|² for A ∈ GL(n,C). These all have the Lee class [θ], they all solve Ric = (n/2) d^cθ_A, and they are pairwise distinct for A ∉ C^*·U(n).

So the expected "unique existence" holds in reading A for every α (Theorem 1A). In reading B it holds exactly in the opposite-sign case α > 0 (Theorem 1B(i)), which is the case where Aubin–Yau applies.

## 3. Part 2

**Lemma U (uniqueness).** Fix s > 0. Let ω_i = dd^cφ_i/φ_i, for i = 1, 2, be LCK metrics with potential and the same Lee class, both satisfying Ric(ω_i) = −s d^cθ_i. Then ω₁ = ω₂.

*Proof.* Write φ₂ = e^f φ₁ with f ∈ C^∞(M) and put L := log(ω₂^n/ω₁^n). Then −½ dd^c L = −s d^c(θ₂ − θ₁) = −s dd^c f (since θ₂ − θ₁ = −df and d^c d = −dd^c), so L = 2sf + C. Replacing φ₂ by a constant multiple, which leaves ω₂ unchanged, we may take C = 0.

Next,

  ω₂ = ω₁ + dd^c f + (terms containing df).

At a maximum of f this gives ω₂ ≤ ω₁, so f(max) ≤ 0. Symmetrically f(min) ≥ 0. Hence f ≡ 0. ∎

**Theorem 2.** Let (M,ω,θ) be compact LCK with potential in the preferred gauge ω = dd^cφ/φ, and suppose Ric(ω) = α d^cθ with α < 0. Then ω is Vaisman.

*Proof.*

1. *Automorphisms are isometries.* Let G := Aut₀(M). For g ∈ G, its lift ĝ to M̂ along an isotopy from the identity commutes with Γ. So ĝ^*φ is automorphic of weight 1, and g^*ω = dd^c(ĝ^*φ)/ĝ^*φ satisfies the same equation with the same Lee class. By Lemma U, g^*ω = ω. Hence G ⊂ Isom(M,ω). A compact connected complex Lie group is a complex torus, so G = T = 𝔞/Λ.
2. *The pairing ℓ.* Every V ∈ 𝔞 preserves θ, so θ(V) is a constant. Define ℓ_c(V) := η(V), where η is a T-invariant representative of c ∈ H¹(M,R); this is well defined. For λ ∈ Λ, ℓ_c(λ) = ⟨c, [orbit loop of λ]⟩. Put W := span_R{orbit classes} ⊂ H₁(M,R), a rational subspace. Then ℓ_c ≡ 0 ⟺ c ∈ W^⊥.
3. *ℓ_{[θ]} ≢ 0.* Suppose instead that [θ] ∈ W^⊥. Since W^⊥ is rational, it contains rational classes c′ arbitrarily close to [θ]. The proof of OV Thm. 12.30 shows that every closed θ′ C^∞-close to θ is the Lee form of an LCK metric with potential, namely d_{θ′}d^c_{θ′}φ₀. Rational Lee classes give proper potentials (OV §12.3). Then OV Thm. 15.17 gives r ∈ 𝔞 and an LCK metric ω″ with potential, such that r is ω″-Killing and lifts to a non-isometric homothety; [θ″] = c′ because the Lee class is unchanged by that construction. (This is shown in the *proof* of OV Thm. 15.13, l. 10642; it is not part of its statement.) Hence θ″(r) ≠ 0. Next, θ″(r) = ℓ_{c′}(r). Indeed r is holomorphic and ω″-Killing, so Lie_r θ″ = 0 and θ″(r) is constant. Write θ″ = η + df with η the T-invariant representative of c′. Then rf = θ″(r) − η(r) is constant, and it vanishes at a maximum of f, so rf ≡ 0 and θ″(r) = η(r) = ℓ_{c′}(r). Finally ℓ_{c′}(r) = 0 because c′ ∈ W^⊥. This is a contradiction.
4. *Conclusion.* Pick V ∈ 𝔞 with θ(V) ≠ 0. Then Vφ = −θ(V)φ and (IV)φ = −θ(IV)φ. Lemma 4 gives that ω is Vaisman. ∎

**Proposition 2′ (non-gauge reading: No).** Let X be canonically polarised, for example a curve of genus ≥ 2. Let M := Tot°(K_X^{−1})/⟨λ⟩, which is Vaisman with (H_{1/2}) (check2 C4). Choose a basic g with ω₀ + dd^c g not Kähler–Einstein, and set ω′ := e^h ω_g with h = u_g/(n+1).

- By Lemma 1, Ric(ω′) = −½ d^cθ′. This is the part-2 equation with α = −½.
- The conformal class of ω′ has an LCK potential, since it contains the Vaisman metric ω_g.
- ω′ is not Vaisman. A Vaisman metric is Gauduchon, and the Gauduchon metric in a conformal class is unique up to a constant. So ω′ Vaisman would force h, and hence u_g, to be constant. Then ω₀ + dd^c g would be Kähler–Einstein, contrary to the choice of g.

**Remark (sign reversed).** Lemma U fails for s < 0, and so does Theorem 2. The function φ_ε = |z|² + ε Re z₁² on (C^n∖0)/⟨2⟩ gives an LCK metric with potential in the preferred gauge. It satisfies Ric = (n/2) d^cθ, because dd^cφ_ε is flat, and it is not Vaisman because |θ| is not constant (check.py Ex5.3, check2 C5).

## 4. Part 3 (K = L^{−α}, α > 0, i.e. (H_a) with a < 0)

**Proposition 3.1.**

(a) c₁(M)_R = 0.

(b) a < 0 ⟺ deg_g K_M < 0 for the Gauduchon metric g of the LCK conformal class (Lemma 5).

(c) M has an LCK metric with potential with Lee class [θ] ⟺ there is a volume form μ on M with

  w^{−1} Ric(μ) + θ_μ∧θ_μ^c > 0,

where w = −a and θ_μ := −(1/2w) d log(Ω̃∧Ω̄̃/μ).

*Proof of (c).* Put φ_μ := (Ω̃∧Ω̄̃/μ)^{1/2w}. It has weight 1 and dd^c log φ_μ = w^{−1} Ric(μ). Conversely, take μ := Ω̃∧Ω̄̃/φ^{2w}. ∎

**Theorem 3 (n = 2: Yes).** A compact LCK surface with [θ] ≠ 0 and (H_a), a < 0, is a Hopf surface. Hence it is LCK with potential.

*Proof.* M is not Kähler (Vaisman's theorem). It is minimal, since c₁(K)_R = 0 while K·E = −1 for an exceptional curve E. Go through the minimal non-Kähler surfaces:

- *Class VII with b₂ > 0.* Excluded, since c₁² = −b₂ ≠ 0.
- *Kodaira surfaces.* K is torsion, which forces χ^{ma} = 1 and so a = 0. Excluded.
- *Properly elliptic surfaces.* A pluricanonical section with zeros gives deg_g K > 0, so a > 0 by Lemma 5. Excluded.
- *Class VII with b₂ = 0.* These are Hopf or Inoue surfaces (Bogomolov; Li–Yau–Zheng; Teleman). Inoue surfaces are excluded for every LCK structure by a degree argument (counter.md Thm 4, step 5). With y = Im w, the volume form y^{−1}|dw∧dz|² (S⁰), resp. y^{−2}|dw∧dz|² (S^±), is invariant. Its Ricci form is minus a positive multiple of dd^c(−log y), a closed, semipositive, nonzero (1,1)-form. So deg_g K > 0 for every Gauduchon metric g, and a > 0 by Lemma 5. For Tricerri's metric on S⁰ and the metric i dw∧dw̄/y² + i η∧η̄, η = dz − (Im z/y) dw, on S⁺ with t real, the values are a = ½ and a = 1 (check2 C3). (An alternative route uses the statement that the Lee cone of an Inoue surface is a point. The book gives it only in the preamble of Q. 47.101, attributed to Apostolov–Dloussky, so it is not used here.) Excluded.

What remains are Hopf surfaces, which are all LCK with potential (OV l. 9491; see also counter.md Thm 4, step 6). ∎ **GAP**: the proof relies on the cited classification and on the fact that all Hopf surfaces carry LCK potentials.

**n ≥ 3: open (GAP).** The known LCK manifolds without potential give no counterexample:

- Oeljeklaus–Toma manifolds have a = ½ > 0, by the same computation as for S⁰.
- Blow-ups and toric Kato manifolds have non-flat K, so they fail the hypothesis.

## 5. Part 4: No

**Theorem 4.** Let A = λ(I + N) ∈ GL(n,C), n ≥ 2, with λ ∈ (0,1) real and N ≠ 0 nilpotent. So spec A = {λ} and A has a non-trivial Jordan block. Then H_A = (C^n∖0)/⟨A⟩ is LCK with potential (OV, Hopf manifolds) and is not of Vaisman type (OV: a linear Hopf manifold is Vaisman iff A is diagonalisable). Its canonical bundle satisfies K = L^{−α} exactly, with

  α = log(det A)/log χ(A) > 0.

Indeed A^*(dz₁∧…∧dz_n) = (det A) dz with det A = λⁿ real and positive. For every LCK structure with potential, χ(A) ∈ (0,1) by counter.md Lemma C (stated there for the expanding generator A^{−1}, which has weight χ(A)^{−1} > 1). So α = n log λ / log χ(A) > 0 (check2 C2: for λ = ½ and χ = ⅓, a = −1.26). For a general non-diagonalisable contraction only the weak condition (H_a), with |det A| in place of det A, holds. ∎

**Example 4.2 (metric version).** On the diagonal Hopf manifold, φ_ε (Remark in §3) gives a non-Vaisman LCK metric with potential, with K = L^{−n/2}, even with the extra condition Ric = (n/2) d^cθ.

## 6. Gaps and dependencies

- **Theorem 1A** cites El Kacimi's transverse Calabi–Yau theorem (OV Lemma 32.3 / Thm. 32.2).
- **Theorem 1B(i)** cites the transverse Aubin–Yau theorem (El Kacimi) and Masa's theorem that taut foliations are homologically orientable.
- **Theorem 1B(ii)** cites Matsushima's theorem.
- **Lemma 2(a)** cites OV Prop. 32.1.
- **Theorem 2** cites OV Thm. 12.30 (and its proof), the proof (not the statement) of Thm. 15.13 for the unchanged Lee class, Thm. 15.17, and "rational Lee class ⟹ proper potential" (OV §12.3).
- **Theorem 3** cites the surface classification and OV's statement that Hopf surfaces carry LCK potentials; the Inoue case is proved by the degree argument.
- **Theorem 4** cites the OV results on Hopf manifolds, and uses counter.md Lemma C for χ(A) ∈ (0,1).
- **Part 3 for n ≥ 3 is not settled.**

## 7. Replay

```
cd state/jobs/bucharest-unsolved/solve/OV47-63
python3 -I check2.py   # C1-C5, "ALL PASS" (check2.log)
python3 -I check.py                                                                  # Lemma 3 on Hopf, Ex5.3 (check.log)
```

**Next test:** search for a 3-fold LCK manifold without potential that has flat K and negative Gauduchon degree of K. Candidates: products of a curve with a Hopf manifold, if such products are LCK (Istrati, OV Thm. 37.14).
