# OV Question 47.63, parts 2–4: counterexamples and a surface theorem

Source: Ornea–Verbitsky, *Principles of LCK geometry*, arXiv:2208.07188 v6, Question 47.63
(papers/2208.07188.txt, l. 34309–34333). Part 1 (existence of Vaisman metrics with
Ric = −αω₀) is treated in proof.md and is not repeated here.

Part 4 (the index text cut after "4.") reads in full: *(M, ω, θ) LCK, L its weight bundle,
L^{−α} = K_M, α > 0, and M is LCK with potential. Will it imply that M is Vaisman?*

## Verdict

| Part | Reading | Answer |
|---|---|---|
| 4 | as stated | **No.** Non-diagonal linear Hopf manifolds (Example 1). |
| 2 | sign as in parts 3–4 (K = L^{−α}, α > 0, i.e. Ric = +α d^cθ), conformal-class reading | **No**, even at manifold level: Example 1 carries such metrics (Prop. 2). |
| 2 | literal sign α < 0 (equivalent to K = L^{+|α|}), conformal-class reading | Metric level: **no** (Prop. 3). Manifold level, dim 2: yes (Remark 3′). In preferred gauge: yes (proof.md Thm 2). |
| 3 | as stated, dim_C M = 2, [θ] ≠ 0 | **Yes** (Theorem 4): M is a Hopf surface. |
| 3 | as stated, dim_C M ≥ 3 | **Open.** Every standard non-potential family fails the hypothesis (§5). |
| 3 | sign-flipped (K = L^{+α}) | **No**: Inoue surface S⁺ (t real), K_M ≅ L (Example 6). |

## 0. Conventions and what "L^{−α} = K_M" means

* LCK: dω = θ∧ω. Kähler cover (M̃, ω̃), π*ω = ψ^{−1}ω̃, γ*ψ = χ(γ)ψ, θ = −d log ψ
  (OV Thm 3.31). The weight bundle is L = E_χ. Here E_ν is the flat bundle whose sections
  are functions f on M̃ with γ*f = ν(γ) f. So log χ(γ) = −∫_γ θ.
* d^cθ = dd^c log ψ on M̃. For Vaisman this is ω₀ ≥ 0, and it is the curvature of L
  (OV Ex. 31.22).
* Ricci form of a volume form: ρ_Ω = −κ dd^c log(Ω/|dz|²), with κ > 0 fixed by the
  convention for dd^c (OV Def. 41.10). Below κ = 1. Any other κ rescales exponents by a
  positive constant, which changes no sign and no answer.
* **Reading (W)** of K_M = L^a (a ∈ ℝ): K_M ≅ E_ν holomorphically for some character ν
  with |ν|² = χ^a. This is the normalisation of OV Ex. 31.24 ("K_M = L^{−dim M}" for a
  Vaisman manifold with Ricci-flat cover, e.g. (ℂⁿ∖0)/⟨λ⟩, where ν = λ^{−n} and
  χ = |λ|²). **Reading (S)** adds the condition ν = χ^{a/2}, i.e. K_M is the
  complexification of the real flat bundle L^{a/2}. (S) implies (W).
* **Factor 2.** The book is inconsistent here. Read literally (Claim 3.28, Def. 3.30:
  sections of L^λ have weight χ^λ), the standard Hopf manifold has K = L^{−n/2}; the hint
  to Ex. 31.24 says K = L^{−n}. This file follows Ex. 31.24: **L^a here is L^{a/2} in the
  literal sense of Def. 3.30**, and a_counter = 2·a_proof, where proof.md uses the literal
  normalisation. No sign and no qualitative answer depends on this.
* Part 1's header writes K_M = L^{⊗α} with α < 0. Parts 3–4 write L^{−α} = K_M with α > 0.
  So the intended exponent is **a < 0**: the Hopf-type sign.

**Lemma A (dictionary).** Let (M, ω, θ) be compact LCK and a ∈ ℝ. Then (i) ⇔ (ii):
(i) K_M = L^a in reading (W);
(ii) there is a volume form Ω on M with ρ_Ω = −a d^cθ.
If moreover a ≠ −n, then (iii) holds: the conformal class contains a metric ω′ = e^g ω,
unique up to homothety, with Ric_{ω′} := ρ_{ω′ⁿ} = −a d^cθ′, where θ′ = θ + dg.

*Proof.* (ii)⇒(i): ρ_{Ωψ^{−a}} = ρ_Ω + a·dd^c log ψ = 0 on M̃. So on the universal cover, Ωψ^{−a} = |σ|² for a
holomorphic volume form σ, unique up to a unit constant. Then γ*σ = μ(γ)σ with
|μ|² = χ^{−a}, and K_M ≅ E_{μ^{−1}}. (i)⇒(ii): take σ with γ*σ = ν^{−1}σ and set
Ω = |σ|²ψ^{a}; this is Γ-invariant, since |ν|^{−2}χ^{a} = 1. (iii): write ω^n = e^f Ω. Then
Ric_{e^gω} + a d^cθ′ = −dd^c((n+a)g + f), using d^cθ′ = d^cθ − dd^c g. A function u with
dd^c u = 0 on a compact manifold is constant, so the unique solution is
g = −f/(n+a) + const (checked in counter_check.py C4). ∎

Since LCK-with-potential is a conformal invariant (OV l. 7696), ω′ is LCK with potential
whenever ω is. Part 2 (Ric = α d^cθ) is therefore equivalent to K = L^{−α}. With the sign of
parts 3–4 (α > 0), part 2 is part 4 plus the choice of a conformal gauge.

**Lemma B (sign of the weight bundle).** For any compact LCK (M, ω, θ) with θ ≢ 0,
D_ω(θ) := ∫ d^cθ ∧ ω^{n−1} > 0. If ω is Gauduchon, D_ω is well defined on H¹(M, ℝ).

*Proof.* Locally θ = du, so d^cθ = ε·d(Iθ) with a universal sign ε. Stokes gives
∫ d(Iθ)∧ω^{n−1} = (n−1)∫ Iθ∧θ∧ω^{n−1}, and Iθ∧θ∧ω^{n−1} = ε′c_n|θ|² dvol with a
universal ε′ and c_n > 0. So D_ω(θ) = (universal sign)·c′_n‖θ‖². On the standard Hopf
manifold, d^cθ = ω₀ ≥ 0 and ω₀ ≠ 0, so D > 0 there; the universal sign is therefore +.
Well-definedness: ∫ dd^c u ∧ ω^{n−1} = ∫ u dd^c ω^{n−1} = 0. ∎

**Corollary B′.** Let ω be the Gauduchon metric of the conformal class and suppose
K = L^a (W). Then deg_ω K_M = −C∫ρ_Ω∧ω^{n−1} = C·a·D_ω(θ) with C > 0. So
sign deg_ω K_M = sign a. In particular, for a < 0, H⁰(M, K^m) = 0 for every m ≥ 1, because
a line bundle with a nonzero section has Gauduchon degree ≥ 0. Consequences: kod M = −∞,
and c₁(K_M)_ℝ = 0 because K_M is flat.

**Lemma C (Hopf weight).** Let M = (ℂⁿ∖0)/⟨f⟩ (n ≥ 2), f a holomorphic expanding map
fixing 0, carrying an LCK structure with potential φ (γ*φ = cφ). Then c > 1.

*Proof.* φ > 0 is psh on ℂⁿ∖0. Take p ≠ 0 small and v ⊥ p a unit vector. The disc
{p + tv : |t| ≤ R} avoids 0 and has its boundary in R ≤ |z| ≤ √2·R (for |p| ≤ R). So φ(p) ≤ sup_{R≤|z|≤√2R} φ,
i.e. φ is bounded near 0. If c < 1, then φ(f^{−k}p) = c^{−k}φ(p) → ∞ while f^{−k}p → 0,
a contradiction. If c = 1, φ descends to a strictly psh function on the compact manifold M,
which is impossible. ∎

## 1. Part 4: counterexample

**Example 1.** A = λ(I + N), λ > 1 real, N a nonzero nilpotent (e.g. n = 2,
A = λ[[1,1],[0,1]]), and H_A = (ℂⁿ∖0)/⟨A⟩.
* H_A is LCK with potential: all linear Hopf manifolds are (OV §15.2.2, l. 7695).
* H_A admits no Vaisman metric: a Hopf manifold is Vaisman iff it is diagonal (OV Thm 16.3,
  Thm 16.14, l. 11189).
* Fix any LCK structure with potential, with weight χ(A) = c. Lemma C gives c > 1. The form
  σ = dz₁∧…∧dzₙ satisfies A*σ = λⁿσ, so K ≅ E_ν with ν = λ^{−n}. Hence |ν|² = c^a with
  **a = −2n log λ / log c < 0**: K_M = L^{−α} with α = 2n log λ/log c > 0. Moreover
  ν = c^{a/2}, so reading (S) holds too (C3).

So the hypothesis of part 4 holds for every LCK-with-potential structure on H_A, yet H_A is
not Vaisman. **Answer to part 4: no.** Reading (W) alone holds on every linear Hopf manifold,
diagonal or not, for every potential structure. The condition "L^{−α} = K_M" therefore
carries no information inside the class of Hopf manifolds.

## 2. Part 2

**Proposition 2 (sign of parts 3–4).** H_A from Example 1 carries LCK metrics with potential
satisfying Ric_ω = α d^cθ with α > 0, and none of them is Vaisman.

*Proof.* Take a potential φ with weight c. Replacing φ by φ^s (s ≥ 1) gives another
potential, since dd^cφ^s = sφ^{s−1}(dd^cφ + (s−1)φ^{−1}dφ∧d^cφ) > 0, with weight c^s.
This divides a by s (C3), so we may assume a ≠ −n. Lemma A(iii) then gives ω′ in the
conformal class with Ric_{ω′} = −a d^cθ′ = α d^cθ′. The metric ω′ is LCK with potential by
conformal invariance, and not Vaisman because H_A carries no Vaisman metric. ∎

Metric-level counterexamples already exist on diagonal Hopf manifolds: the metric
ω_ε = dd^cφ/φ with φ = |z|² + ε Re z₁², checked numerically in check.py and meant to be
Example 5.3 of proof.md (that file does not exist yet). Prop. 2 is stronger: the complex manifold itself is not Vaisman.

**Proposition 3 (literal sign, α < 0).** By Lemma A, Ric = α d^cθ with α < 0 means K = L^{|α|}.
Let M = S¹ × S, where S is the unit circle bundle of an ample line bundle on a curve Σ of
genus ≥ 2. M is a Vaisman elliptic surface, and ω₀ is the pull-back of a Kähler form ω_Σ in
the class of the bundle. Here Ric_ω = ρ_T(ω₀): in leaf-adapted coordinates (w, z), ω^n
equals a constant times det g_T(z)|dz dw|², which is the transversal Ricci form.
* Take ω_Σ hyperbolic. Then Ric_ω = −b ω₀ with b > 0, so K = L^{b}.
* Take instead ω_Σ′ = ω_Σ + dd^c h of non-constant curvature. The new Vaisman metric ω′ has
  the same Lee class, hence the same L and the same b. Lemma A(iii) (b ≠ −n) gives
  ω″ = e^g ω′ with Ric_{ω″} = −b d^cθ″.
* g is non-constant, because ρ_T(ω₀′) ≠ −b ω₀′. So ω″ is not Gauduchon, and therefore not
  Vaisman (the Gauduchon metric of a conformal class is unique up to homothety).
* ω″ is LCK with potential by conformal invariance.

So the answer to part 2 at metric level is **no** for the literal sign as well, in the
conformal-class reading (ω any metric of a conformal class with potential). In the
preferred gauge π*ω = dd^cφ/φ the answer for the literal sign is **yes** (proof.md
Thm 2); ω″ above is never in preferred gauge.

*Remark 3′.* For the literal sign at manifold level in dim 2, the answer is yes. A potential
excludes compact curves in M̃, so M has no rational curves and is minimal. In the class VII
branch, flatness of K gives b₂ = 0 (c₁² = −b₂). The kod ≥ 0 branch is covered by the
Kodaira and elliptic items below. The remaining surfaces are handled as follows:
* Hopf surfaces have a < 0 (Lemma C and §1), so they are excluded.
* Inoue surfaces have no potential (OV l. 18162; also proved in Example 6).
* Kodaira surfaces have K torsion, so a = 0, which is impossible.
* What is left are non-Kähler properly elliptic surfaces, which admit Vaisman metrics
  (Belgun).

The literal equation is also satisfied by non-potential metrics: the Tricerri metrics on S⁰
and S⁺ give Ric = −1·d^cθ and Ric = −2·d^cθ respectively (Example 6, C1–C2).

## 3. Part 3 in complex dimension 2

**Theorem 4.** Let (M, ω, θ) be a compact LCK surface with [θ] ≠ 0 (not globally
conformally Kähler) and K_M = L^{−α}, α > 0, in reading (W). Then M is a Hopf surface. Hence M admits an LCK metric with potential.

*Proof.*
1. The hypothesis [θ] ≠ 0 is needed: if [θ] = 0, L is trivial and the hypothesis only
   says that K is unitary flat, which K3 surfaces and tori satisfy without any potential.
   With [θ] ≠ 0, Vaisman's theorem shows M is non-Kähler, so b₁ is odd. Corollary B′ gives kod = −∞. So M is of class VII.
2. A (−1)-curve E would give K·E = −1, but K is flat. So M is minimal.
3. For minimal class VII, Noether's formula with χ(𝒪) = 0 gives c₁² = −b₂. Since
   c₁(K)_ℝ = 0, b₂ = 0. This step does not use the GSS conjecture.
4. Class VII₀ with b₂ = 0 means Hopf or Inoue (Bogomolov; Li–Yau–Zheng; Teleman).
5. Inoue surfaces are excluded. On S⁰, Ω_I = v^{−1}|dw∧dz|² is invariant; on S^±,
   Ω_I = v^{−2}|dw∧dz|² is invariant (v = Im w). In both cases −ρ_{Ω_I} = s·dd^c(−log v)
   with s ∈ {1, 2}: a closed, semipositive, nonzero (1,1)-form. Hence deg_ω K > 0 for every
   Gauduchon ω, which contradicts Corollary B′.
6. Hopf surfaces have an LCK potential.
   * OV states this for every Hopf manifold (l. 9491). Independent arguments:
   * Linear ones: OV §15.2.2.
   * The resonant normal form f_t(z, w) = (λ^m z + t w^m, λw): conjugation by (z, w) ↦ (εz, w)
     shows M_t ≅ M_{εt}. As t → 0 the family tends to a diagonal (Vaisman) surface. Stability
     of potentials under small deformations (OV Thm 12.20) gives a potential for small t,
     hence for all t.
   * Secondary ones (C²∖0)/Γ: Γ contains an infinite cyclic subgroup ⟨f⟩ of finite index,
     with f a contraction (Kodaira). Its normal core Z′ = ⟨f^k⟩ is normal, infinite cyclic
     and of finite index. For γ ∈ Γ, γ extends to a biholomorphism of ℂ² fixing 0 (Hartogs),
     so γf^kγ^{−1} ∈ Z′ is again a contraction; the only contracting generator choice is
     f^k itself (f^{−k} expands). So Z′ is central. Extend χ to Γ by
     χ_Γ = (χ∘transfer)^{1/[Γ:Z′]}, and set Φ(x) = Σ_{γ∈Z′\Γ} χ_Γ(γ)^{−1}φ(γx). Then Φ is
     well defined, strictly psh and Γ-automorphic with character χ_Γ. ∎

*Gap.* The theorem is about M. Whether the given ω is itself LCK with potential is not
decided. That would need every LCK structure on a Hopf surface with the sign a < 0 to have
vanishing twisted Bott–Chern class.

## 4. Inoue surfaces: explicit weights; sign-flipped part 3

**Example 6.** Notation: v = Im w, y = Im z.
* **S⁰.** g₀(w, z) = (αw, βz) with α > 1 and α|β|² = 1, plus translations. Tricerri form:
  ω̃ = i dw∧dw̄/v³ + i dz∧dz̄, ψ = 1/v, χ(g₀) = α^{−1}. K_M = E_ν with ν(g₀) = (αβ)^{−1},
  |ν|² = α^{−1} = χ. So **K = L^{+1}** in reading (W). Reading (S) fails, since β ∉ ℝ.
* **S⁺, t ∈ ℝ** (c_i real, as in Inoue's construction). g₀(w, z) = (αw, z + t) and
  g_i(w, z) = (w + a_i, z + b_i w + c_i).
  * F = (1 + y²)/v has Hessian determinant 4/v⁴ > 0, so it is strictly psh.
  * g₀*F = F/α, and g_i*F − F = 2b_i y + b_i²v is pluriharmonic (C1).
  * So ω̃ = dd^cF is Kähler with χ(g₀) = α^{−1}. The LCK metric is ω = v·dd^cF, and
    ω² ∝ v^{−2}|dw∧dz|².
  * K_M = E_ν with ν(g₀) = α^{−1} = χ(g₀) and ν(g_i) = 1. So **K_M ≅ L_ℂ exactly**: reading
    (S) with exponent +2 in (W).
* **No potential.** Let Λ be the normal subgroup with Γ/Λ = ℤ; χ|_Λ = 1 because b₁ = 1.
  A potential φ would be Λ-invariant on H×ℂ. Average it over Λ\G, where G is the real
  Malcev hull of Λ: a 3-torus for S⁰, the Heisenberg group for S⁺. The average Φ is
  G-invariant and strictly psh, since dd^cΦ is an average of positive forms. But G-orbits are
  the hypersurfaces v = const. So Φ = Φ(v) and dd^cΦ has rank ≤ 1. Contradiction.
  (This agrees with OV l. 18162.)

So S⁺ (t ∈ ℝ) is LCK, K_M ≅ L, and M is not LCK with potential. **The sign-flipped part 3
is false.** On every Inoue surface and every OT manifold, the Gauduchon degree of K is
positive, whichever LCK metric is used (Step 5 above). So the hypothesis of part 3 with the
intended sign never holds there.

## 5. Part 3, dim ≥ 3: why the standard non-potential examples fail; open

Under the hypothesis (a < 0): K_M is flat, deg K < 0 for the Gauduchon metric, kod = −∞.
The known non-potential families all fail it:
* **OT manifolds of type (s, 1).** σ = dw₁…dw_s dz. Ω = |σ|²∏y_i^{−1} is invariant, and
  −ρ_Ω = Σ dd^c(−log y_i) ≥ 0 is nonzero. So deg K > 0 for every Gauduchon metric, and no
  LCK structure satisfies a < 0. The OT metric itself has K = L^{+1} in reading (W).
* **Blow-ups of LCK manifolds; Kato manifolds.** Both contain a line ℓ in an exceptional
  divisor with K·ℓ ≠ 0, which is impossible for flat K.
* **Vaisman / Hopf type.** These are LCK with potential. Under a < 0 the leaf space is
  orbifold-Fano, so b₁ = 1.

No counterexample was found, and no proof exists beyond dim 2. **Status: open.** The natural
next test is a non-Kähler compact M of dim ≥ 3 with flat K of negative Gauduchon degree that
is not a deformation of a Vaisman manifold (e.g. LCK solvmanifolds that are not of Inoue/OT
type).

## 6. Explicit gaps

* The intended normalisation of "L^{−α} = K_M" is not stated in the source. Reading (W) is
  inferred from OV Ex. 31.24. Every answer above holds under (W) and, where stated, (S).
* Part 2's literal sign contradicts parts 1, 3, 4. Both signs are treated.
* Theorem 4 relies on cited results by name: Kodaira classification; Bogomolov–LYZ–Teleman;
  OV §15.2.2 and Thm 12.20; Vaisman's theorem. The secondary-Hopf averaging step is proved
  here.
* Inoue S⁺: the constants c_i are taken real (Inoue's construction for t real). The
  pluriharmonicity check C1 needs Im c_i = 0.

## Replay

`python3 -I counter_check.py`
(log: counter_check.log). It runs 15 symbolic checks; all pass.
