# ANALYSIS-15, round 2: Question 3 of Baranov–Chalendar–Fricain–Mashreghi–Timotin (arXiv:0909.0131)

Not peer reviewed. Round 1 is in `answer.md`. This file adds to it and does not replace it.
Notation, definitions and the round-1 results (Theorems 1, 2, 4, 5 and Proposition 3) are as in `answer.md` §0–§5.

**Verdict: still PARTIAL.** Question 3 is not settled for a general inner Θ. The class of Θ with a
proved positive answer is now much larger. Round 1's main open case (zeros on a horocycle) is settled
positively, and on the same spaces Question 2 is proved to fail.

What is new (complete proofs below, apart from cited results of the paper):

* **Theorem A (exact invariance).** Questions 1, 2 and 3, with their constants, are unchanged when Θ is
  replaced by a Frostman shift Θ_a = (Θ − a)/(1 − āΘ), a ∈ D, or by Θ∘m with m a disc automorphism.
  For every φ ∈ L² there is an explicit ψ ∈ L² with A_ψ^{Θ_a} = J A_φ^Θ J*, where J is the Crofoot unitary.
  This conjugation keeps ‖·‖, ρ_r and ρ_d exactly.
* **Theorem B (full proof of the paper's sketched Theorem 6.5, Question 3 part).** There is a universal C₀
  such that ‖A_φ^S‖ ≤ C₀ ρ(A_φ^S) for every φ ∈ L² and every elementary singular S = exp(s(z+ζ)/(z−ζ)), s > 0, ζ ∈ T.
* **Corollary B1 (horocycle zeros: Question 3 yes).** Let Λ be the image, under any conformal map of ℂ₊ onto D,
  of an arithmetic progression {x₀ + kh + iy : k ∈ ℤ} (h, y > 0). Let B_Λ be the Blaschke product with zero set Λ.
  Then ‖A‖ ≤ C₀ ρ(A) for every truncated Toeplitz operator A = A_φ (φ ∈ L²) on K_{B_Λ}. The constant does not
  depend on h, y, x₀ or the conformal map. Λ is interpolating with simple zeros, and B_Λ is one-component.
* **Corollary B2 (same spaces: Question 2 no).** On K_{B_Λ}, Question 2 has a negative answer.
  So Questions 2 and 3 have different answers on the model space of an interpolating Blaschke product with
  simple zeros. Together with round-1 Theorem 5 (geodesic zeros tanh(ns): Question 2 yes), the boundary for
  Question 2 runs through the interpolating Blaschke products. Bounded multiplicity is not the boundary.
* **Corollary B3 (finite, uniform).** For every N, α ∈ D and a ∈ D, the Blaschke product b_a∘b_α^N has N simple
  zeros. On its model space ‖A‖ ≤ C₁ρ(A) with C₁ the universal constant of the paper's Theorem 6.3.
  The best Question-2 constant there is ≥ N^{1/2}.
* **Theorem C (finite Blaschke factors).** If ‖A‖ ≤ C ρ(A) holds for all symbols on K_u, then for every finite
  Blaschke product B there is C(B,u) with ‖A‖ ≤ C(B,u) ρ(A) for all symbols on K_{uB}.

**The resulting yes-class** 𝒬 (Θ with ‖A_φ‖ ≤ C(Θ)ρ(A_φ) for all φ ∈ L²): the smallest class containing
z^N, every elementary singular S, and the chain-sparse interpolating Blaschke products of round-1 Theorem 5,
and closed under Θ ↦ cΘ (|c| = 1), Θ ↦ Θ_a, Θ ↦ Θ∘m and Θ ↦ BΘ (B a finite Blaschke product).
Examples beyond round 1: horocycle sequences; their Frostman shifts after multiplication by finite Blaschke
products, i.e. zero sets {S·B = a}. In the half-plane these are sequences x₀ + kh + iy + o(1) as |k| → ∞, so
they need not be arithmetic. Also horocycle sequences with finitely many points added or repeated (not interpolating).

**GAP (open part of Question 3):** a general inner Θ. Among the cases not covered: Θ with two or more
singular points (e.g. S_{ζ₁}S_{ζ₂}, which is one-component), infinite products Π b_{α_j}^{N_j} with N_j → ∞,
singular continuous factors, general one-component Θ, and non-one-component Θ.
No counterexample was found (§6: numerics show no growth of ‖A‖/ρ(A)).

---

## 1. Theorem A: Frostman shifts and automorphisms

Fix Θ inner and a ∈ D. Put Θ_a = (Θ − a)/(1 − āΘ), which is inner. Define
J f = (1−|a|²)^{1/2} f/(1 − āΘ).

**Lemma A.1.** (i) J is a unitary map of K_Θ onto K_{Θ_a}. It maps K_Θ ∩ H^∞ onto K_{Θ_a} ∩ H^∞.
(ii) J k_λ^Θ = (1−|a|²)^{−1/2}(1 − a\overline{Θ(λ)}) k_λ^{Θ_a}. Hence J h_λ^Θ = c_λ h_λ^{Θ_a} with |c_λ| = 1.
(iii) With C_Θ f = z̄ f̄ Θ (the map ω of the paper), C_{Θ_a} J = J C_Θ. Hence J h̃_λ^Θ = \overline{c_λ} h̃_λ^{Θ_a}.

*Proof.* (ii) Put t = Θ(λ) and x = Θ(z). Then
(1 − ā x)(1 − a t̄) − (x − a)(t̄ − ā) = (1 − |a|²)(1 − t̄x).
So 1 − \overline{Θ_a(λ)}Θ_a(z) = (1−|a|²)(1 − t̄x)/((1 − a t̄)(1 − āx)). Divide by 1 − λ̄z.
(i) By (ii), ⟨J k_λ^Θ, J k_μ^Θ⟩ = (1−a\overline{Θ(λ)})(1−āΘ(μ))(1−|a|²)^{−1} k_λ^{Θ_a}(μ).
By the identity in (ii) at z = μ, this equals k_λ^Θ(μ) = ⟨k_λ^Θ, k_μ^Θ⟩.
Kernels span dense subspaces of both spaces. So the linear map k_λ^Θ ↦ J k_λ^Θ extends to a unitary of K_Θ
onto K_{Θ_a}. It agrees on kernels with the bounded multiplication operator f ↦ (1−|a|²)^{1/2}f/(1−āΘ) on L²,
so they agree on K_Θ. The multiplier and its inverse (1−āΘ)(1−|a|²)^{−1/2} are bounded. So J maps bounded
functions to bounded functions, and so does J^{−1}.
(iii) On T, Θ̄ = 1/Θ, so 1 − aΘ̄ = (Θ − a)/Θ. Then
C_{Θ_a}Jf = (1−|a|²)^{1/2} z̄ f̄ (Θ − a)/((1 − aΘ̄)(1 − āΘ)) = (1−|a|²)^{1/2} z̄ f̄ Θ/(1 − āΘ) = J C_Θ f. ∎

**Theorem A.** Let φ ∈ L² and put ψ = φ |1 − āΘ|²/(1 − |a|²) ∈ L². Then on the domain K_{Θ_a} ∩ H^∞,
A_ψ^{Θ_a} = J A_φ^Θ J^{−1}. Every symbol on K_{Θ_a} arises this way, from φ = ψ(1−|a|²)/|1−āΘ|². Consequently
‖A_ψ^{Θ_a}‖ = ‖A_φ^Θ‖ (both may be ∞), ρ_r(A_ψ^{Θ_a}) = ρ_r(A_φ^Θ) and ρ_d(A_ψ^{Θ_a}) = ρ_d(A_φ^Θ).
For the bounded symbols, ‖ψ‖_∞ ≤ ((1+|a|)/(1−|a|))‖φ‖_∞, and the same holds in the other direction.
So Questions 1, 2 and 3 have the same answers on K_Θ and on K_{Θ_a}. The constants in ‖A‖ ≤ Cρ_r and ‖A‖ ≤ Cρ are identical.

*Proof.* Let f, g ∈ K_Θ ∩ H^∞. Then
⟨A_ψ Jf, Jg⟩ = ∫ψ (Jf)\overline{(Jg)} dm = ∫ φ f ḡ dm = ⟨A_φ f, g⟩.
For any F in the dense domain of K_{Θ_a}, ‖A_ψ F‖ = sup{|⟨A_ψF, G⟩| : G ∈ K_{Θ_a} ∩ H^∞, ‖G‖ ≤ 1}.
By Lemma A.1(i) this equals sup{|⟨A_φ J^{−1}F, g⟩| : g ∈ K_Θ ∩ H^∞, ‖g‖ ≤ 1} = ‖A_φ J^{−1}F‖.
Take F = Jh_λ^Θ = c_λh_λ^{Θ_a}, and then F = Jh̃_λ^Θ. Lemma A.1(ii)–(iii) gives the equalities for ρ_r and ρ_d.
The norm statement follows by taking the supremum over F. ∎

**Automorphisms.** Let m = b_α, b_α(z) = (α − z)/(1 − ᾱz), and Vf = (1−|α|²)^{1/2}(1−ᾱz)^{−1} f∘b_α.
Then V is a unitary involution of L² and of H². We have V(Θg) = (Θ∘b_α)Vg, so V K_Θ = K_{Θ∘b_α}.
Also V M_φ = M_{φ∘b_α}V, and V maps bounded functions to bounded functions.
For the kernels, V k_λ^Θ = \overline{c(λ)} k_{b_α(λ)}^{Θ∘b_α} with c(z) = (1−|α|²)^{1/2}/(1−ᾱz). Indeed,
⟨F, Vk_λ⟩ = (VF)(λ) = c(λ)F(b_α(λ)). A short computation on T gives C_{Θ∘b_α}V = −V C_Θ.
Hence V A_φ^Θ V = A_{φ∘b_α}^{Θ∘b_α}, with the same norm, ρ_r and ρ_d. This is the argument of
Corollary 6.4 of the paper, which uses Θ = z^N only. Every other automorphism is b_α times a rotation, and rotations are trivial.

**Remark A.2 (one-component).** By Lemma A.1(ii), k_λ^{Θ_a} = (1−|a|²)k_λ^Θ/((1−a\overline{Θ(λ)})(1−āΘ)).
So ‖k_λ^{Θ_a}‖_∞/‖k_λ^{Θ_a}‖₂² and ‖k_λ^Θ‖_∞/‖k_λ^Θ‖₂² agree up to factors depending only on |a|.
By Aleksandrov's criterion (quoted in Remark 7.3 of the paper), Θ_a is one-component iff Θ is.

## 2. Theorem B: elementary singular functions (complete proof of the Question-3 part of Theorem 6.5)

**Theorem B.** There is a universal constant C₀ with the following property.
Let S = exp(s(z+ζ)/(z−ζ)) with s > 0 and ζ ∈ T. Then ‖A_φ^S‖ ≤ C₀ρ(A_φ^S) for every φ ∈ L².

The paper states this (with bounded symbols) and sketches a proof. We give the details for the norm bound.
The proof uses only Lemma 3.2, Propositions 4.1–4.2 and Remark 3.5 of the paper; these have complete proofs there.

*Setting.* By a rotation take ζ = 1. The Cayley map u(t) = (t − i)/(t + i) sends S to exp(isw) on ℂ₊.
Remark 3.5 then moves everything to the half-plane: the unitary U f = π^{−1/2}(t+i)^{−1} f∘u, the symbol
ϕ = φ∘u ∈ (t+i)L²(ℝ), the dense domain D = K ∩ (w+i)^{−1}H^∞(ℂ₊), and kernels to kernels, with ρ_r and ρ_d unchanged.
Use f̂(ξ) = (2π)^{−1/2}∫f(x)e^{−ixξ}dx. Then H² = {supp f̂ ⊂ [0,∞)}, Θ := e^{isw} shifts spectra by s, and
K = K_Θ = {f ∈ L² : supp f̂ ⊂ [0,s]}.
By Lemma 3.2 the disc symbol may be taken as φ = φ₊ + \overline{φ₋} with φ_± ∈ K_S. Since U K_S = K, we get
ϕ = (t+i)F₊ + (t−i)\overline{F₋} with F_± ∈ K. Hence the distribution ϕ̂ is supported in [−s, s].

*Step 1 (translations).* Let τ_t f(x) = f(x − t). It is unitary, it preserves H² and ΘH² (Θ(x−t) = e^{−ist}Θ(x)),
it commutes with P_K, and it maps D onto D.
Directly from k_λ(w) = (i/2π)(1 − \overline{Θ(λ)}Θ(w))/(w − λ̄) we get τ_t k_λ = k_{λ+t}, and the norm of k_λ depends on Im λ only.
So τ_t h_λ = h_{λ+t}. With the half-plane conjugation C f = Θf̄ we get τ_t C = e^{−ist}Cτ_t, so τ_t h̃_λ = e^{−ist}h̃_{λ+t}.
Let η be a Schwartz function and Ψ = η∗ϕ. Since ‖ϕ(·−t)/(·+i)‖₂ ≤ (1+|t|)‖ϕ/(·+i)‖₂, we have Ψ ∈ (t+i)L².
For f, g ∈ D, Fubini (justified by the same bound and (x+i)fḡ ∈ L²) gives
⟨A_Ψ f, g⟩ = ∫η(t)⟨A_ϕ τ_{−t}f, τ_{−t}g⟩dt.
With f = h_λ (resp. h̃_λ) this gives |⟨A_Ψh_λ, g⟩| ≤ ‖η‖₁ρ_r(A_ϕ)‖g‖, and the same for h̃_λ. Hence
(B.1) ρ(A_Ψ) ≤ ‖η‖₁ ρ(A_ϕ).

*Step 2 (splitting the spectrum).* Choose χ, Ω ∈ C_c^∞(ℝ) with χ = 1 on [−1/6, 1/6], supp χ ⊂ [−1/3, 1/3],
Ω = 1 on [−2, 2] and supp Ω ⊂ [−3, 3]. Put η̂₁ = cχ, η̂₂ = c(Ω−χ)1_{ξ>0} and η̂₃ = c(Ω−χ)1_{ξ<0},
with c = (2π)^{−1/2}. These are smooth, because Ω − χ vanishes near 0. Dilate by s: η_j^{(s)}(t) = sη_j(st).
This leaves ‖η_j‖₁ unchanged. Put Ψ_j = η_j^{(s)}∗ϕ. Then Ψ̂_j = √(2π)η̂_j(·/s)ϕ̂, and Σ_jη̂_j(·/s) = c on [−2s, 2s] ⊃ supp ϕ̂.
So ϕ = Ψ₁ + Ψ₂ + Ψ₃ with supp Ψ̂₁ ⊂ [−s/3, s/3], supp Ψ̂₂ ⊂ [0, s] and supp Ψ̂₃ ⊂ [−s, 0].
By linearity A_ϕ = ΣA_{Ψ_j} on D, and by (B.1) ρ(A_{Ψ_j}) ≤ ‖η_j‖₁ρ(A_ϕ).

*Step 3 (Ψ₂ is analytic, Ψ₃ is coanalytic).* Put G = Ψ₂/(t+i) ∈ L². Since \widehat{xG} = iĜ', we have Ψ̂₂ = i(Ĝ' + Ĝ).
On (−∞, 0) this gives Ĝ' + Ĝ = 0, so Ĝ = c'e^{−ξ} there, and Ĝ ∈ L² forces c' = 0. Hence G ∈ H² and Ψ₂ ∈ (t+i)H².
Under Remark 3.5 this is a disc symbol in H²(D), since (t+i)Ug = π^{−1/2}g∘u.
Proposition 4.1 (Bonsall's theorem) gives ‖A_{Ψ₂}‖ ≤ C_Bρ_r(A_{Ψ₂}), with C_B universal.
In the same way Ψ₃/(t−i) ∈ \overline{H²}, and Proposition 4.2 gives ‖A_{Ψ₃}‖ ≤ C_Bρ_d(A_{Ψ₃}).

*Step 4 (Ψ₁ is bounded; half-plane form of Theorem 6.1).* Let θ = e^{isw/3}, so θ³ = Θ.
Let f₁ ∈ K_θ ∩ (w+i)^{−1}H^∞ (spectrum in [0, s/3]) and f = θf₁ ∈ D.
Put φ₁ = θ\overline{Ψ₁}. It lies in (t+i)L² and has spectrum in [0, 2s/3]. By the argument of Step 3, φ₁ = (t+i)G₁
with G₁ ∈ H², so φ₁ extends analytically to ℂ₊.
The product φ₁f₁ = G₁·(t+i)f₁ is in H² with spectrum in [0, s]. (φ₁ has compactly supported spectrum, so the
Fourier transform of the product is the convolution of the transforms.) So φ₁f₁ ∈ K, and A_{\overline{Ψ₁}}f = P_K(\overline{Ψ₁}f) = φ₁f₁. Therefore
|φ₁(λ)f₁(λ)| = |⟨φ₁f₁, k_λ⟩| = |⟨A_{\overline{Ψ₁}}f, k_λ⟩| = |⟨A_{Ψ₁}k_λ, f⟩| ≤ ρ_r(A_{Ψ₁})‖k_λ‖‖f₁‖.
The sup of |f₁(λ)| over such f₁ with ‖f₁‖ ≤ 1 is ‖k_λ^θ‖, attained at f₁ = k^θ_λ/‖k^θ_λ‖. Also |Θ| = |θ|³ ≥ |θ|⁴ gives
1 − |Θ|² ≤ 4(1 − |θ|²). Hence |φ₁(λ)| ≤ 2ρ_r(A_{Ψ₁}) on ℂ₊.
So |Ψ₁| = |φ₁| ≤ 2ρ_r(A_{Ψ₁}) a.e. on ℝ, and ‖A_{Ψ₁}‖ ≤ ‖Ψ₁‖_∞.

*Conclusion.* ‖A_ϕ‖ ≤ (2‖η₁‖₁ + C_B‖η₂‖₁ + C_B‖η₃‖₁)ρ(A_ϕ) =: C₀ρ(A_ϕ), and C₀ does not depend on s. ∎

## 3. Corollaries for horocycle zeros

**Lemma H.** In ℂ₊ let x₀ ∈ ℝ, h > 0 and y > 0. Put c = 2π/h, r = e^{−cy} and S(w) = e^{ic(w−x₀)}. Then
(r − S)/(1 − rS) = sin(π(w − x₀ − iy)/h)/sin(π(w − x₀ + iy)/h)
= Π_{k∈ℤ} (w − x₀ − kh − iy)/(w − x₀ − kh + iy).
The product is taken with the ±k factors paired; each pair is 1 + O(k^{−2}) locally uniformly.
So the Frostman shift S_r (up to the constant −1) is exactly the Blaschke product with zero set Λ = {x₀ + kh + iy}.
It has no singular factor.
*Proof.* Put v = w − x₀ and write each sine with exponentials. Multiply the numerator and denominator by
2i·e^{iπv/h}, and use e^{2πiv/h} = S. The ratio becomes
(S e^{πy/h} − e^{−πy/h})/(S e^{−πy/h} − e^{πy/h}) = (S − r)/(rS − 1) = (r − S)/(1 − rS).
The product formula follows from Euler's product for sin. Pair the factors k and −k: the symmetric partial
products converge locally uniformly to the sine ratio. A convergent product of Blaschke factors with the given
zeros is the Blaschke product up to a unimodular constant. ∎
(Checked numerically in `r2/r2_checks.log`, N6. The identity error is ~1e−16; the product truncated at |k| ≤ 2·10⁴ has error O(1/K).)

Λ is uniformly separated: δ(Λ) = Π_{k≠0}|kh|/|kh + 2iy| = πx/sinh(πx) with x = 2y/h (N9 in `r2_thmC.log`).
So Λ is interpolating (Carleson), with simple zeros. S is one-component (its level sets are horodiscs).
By Remark A.2, B_Λ is one-component too.

**Corollary B1.** For every such Λ, and every conformal image of it in D, ‖A_φ‖ ≤ C₀ρ(A_φ) on K_{B_Λ} for all φ ∈ L².
*Proof.* By Lemma H, B_Λ = −S_r. Apply Theorem A (Frostman shift), Theorem B, and the automorphism
invariance and Remark 3.5 (moving between half-plane and disc pictures). ∎

**Corollary B2.** On K_{B_Λ}, Question 2 has a negative answer: some φ ∈ L² has ρ_r(A_φ) < ∞ while A_φ is unbounded.
For such φ, ρ_d(A_φ) = ∞ by B1.
*Proof.* By round-1 Proposition 3 with w = S^{1/(M+1)} (this is Example 5.8 of the paper), there are operators
A_M ∈ T(K_S) with ‖A_M‖ = 1 and ρ_r(A_M) ≤ (M+1)^{−1/2}. Theorem A moves them to K_{S_r} with the same
‖·‖ and ρ_r. If Question 2 held on K_{S_r}, Proposition 5.9 of the paper (open mapping) would give
‖A‖ ≤ Cρ_r(A) on T(K_{S_r}). That is impossible. ∎

So round-1 next test (a), the horocycle, is answered: Question 3 yes, Question 2 no.
In round-1 Theorem 4 terms, the Cauchy-type Gram matrix of a horocycle sequence (|G_nm| ≍ 1/|n−m|) has
[D_x, G] bounded whenever ρ(A_φ) < ∞. Bounding the columns alone (ρ_r) is not enough. This is consistent
with the failure of round-1 condition (CS) there (S = Σ|j|·|G_{0j}| = ∞).

**Corollary B3 (finite, uniform).** Let Θ = b_a∘b_α^N. Its zeros are the N points b_α(|a|^{1/N}e^{i(arg a+2πk)/N}),
which are simple. Then ‖A‖ ≤ C₁ρ(A) on K_Θ, with C₁ the universal constant of Theorem 6.3, independent of N, a and α.
There is also A ∈ T(K_Θ) with ‖A‖ = 1 and ρ_r(A) ≤ N^{−1/2}.
*Proof.* Use Theorem 6.3 / Corollary 6.4 and Theorem A. For the second claim, take round-1 Proposition 3 on
K_{b_α^N} with w = b_α and M = N − 1, and move it by Theorem A. ∎
Numerics N5: zeros r^{1/N}e^{2πik/N}, ψ = z̄^{N−1}|1 − rz^N|²/(1 − r²) (a trigonometric polynomial).
For N = 4, 9, 16, 25 the computed values are ‖A‖ = 1.000000, ρ_r = 0.5000, 0.3333, 0.2500, 0.2000 = N^{−1/2},
and ρ_d = 1.0000. This matches the transfer exactly.

## 4. Theorem C: finite Blaschke factors

**Theorem C.** Let u be inner, and suppose ‖A_φ^u‖ ≤ C_uρ(A_φ^u) for all φ ∈ L².
Let B be a finite Blaschke product and Θ = uB. Then there is C = C(B, u) with ‖A_φ^Θ‖ ≤ Cρ(A_φ^Θ) for all φ ∈ L².

*Proof.* Let A = A_φ^Θ and ρ = ρ^Θ(A) < ∞. Use K_Θ = K_B ⊕ BK_u, with k_λ^Θ = k_λ^B + \overline{B(λ)}Bk_λ^u.
(1) *A on K_B.* K_B is spanned by the vectors ∂^j_{λ̄}k_λ^Θ|_{λ=a_i}, j < mult(a_i), over the zeros a_i of B.
At such points these equal ∂^jk_λ|_{a_i}, because \overline{Θ(λ)} vanishes to order ≥ mult(a_i).
The map λ ↦ ⟨Ak_λ^Θ, g⟩ = ∫φk_λ^Θḡ is antiholomorphic (dominated convergence, g bounded).
Cauchy estimates on small circles where ‖Ak_λ^Θ‖ ≤ ρ‖k_λ^Θ‖ then give ‖Ag‖ ≤ κ_Bρ‖g‖ for g ∈ K_B, with κ_B depending on B and u only.
The same holds for A_{φ̄}, because ρ(A_{φ̄}) = ρ(A_φ).
(2) *The compression is A_φ^u.* For f ∈ K_u ∩ H^∞, P_{BK_u}A(Bf) = BP_u(B̄φBf) = BA_φ^uf (checked numerically: error 5.6e−15).
(3) *ρ_r of A_φ^u.* Schwarz–Pick gives ‖k_λ^u‖² = (1−|u(λ)|²)/(1−|λ|²) ≥ c_u := (1−|u(0)|)/(1+|u(0)|).
For finite B, ‖k_λ^B‖² ≤ c_B < ∞, and ‖k_λ^Θ‖² = ‖k_λ^B‖² + |B(λ)|²‖k_λ^u‖² ≤ c_B + ‖k_λ^u‖².
Where |B(λ)| ≥ 1/2:
‖A_φ^uk_λ^u‖ = ‖P_{BK_u}A(k_λ^Θ − k_λ^B)‖/|B(λ)| ≤ 2(ρ‖k_λ^Θ‖ + κ_Bρc_B^{1/2}).
Dividing by ‖k_λ^u‖ gives ‖A_φ^uh_λ^u‖ ≤ C₂ρ there.
The set Ω = {|B| < 1/2} has compact closure in D. On it, λ ↦ ⟨A_φ^uk_λ^u, g⟩ is antiholomorphic, and ‖k_λ^u‖ is bounded above and below.
The maximum principle on Ω then gives ‖A_φ^uh_λ^u‖ ≤ C₃ρ for all λ ∈ D.
Applying this to φ̄ gives ρ_d(A_φ^u) = ρ_r(A_{φ̄}^u) ≤ C₃ρ(A_{φ̄}) = C₃ρ. So ‖A_φ^u‖ ≤ C_uC₃ρ.
(4) *Assembly.* For f, g ∈ K_Θ ∩ H^∞, write f = f_B + Bf_u and g = g_B + Bg_u. Then f_B ∈ K_B ⊂ H^∞, and f_u ∈ K_u is
bounded because |f_u| = |f − f_B| on T. Now
⟨Af, g⟩ = ⟨Af_B, g⟩ + \overline{⟨A_{φ̄}g_B, Bf_u⟩} + ⟨A_φ^uf_u, g_u⟩.
Each term is at most a constant times ρ‖f‖‖g‖, by (1), by (1) for φ̄, and by (3). ∎

**Remark C.1.** The finiteness of B is used twice: K_B is spanned by finitely many kernel derivatives, and
{|B| < 1/2} is relatively compact. For an infinite second factor v (for example u = S_{ζ₁} and v = S_{ζ₂}),
step (1) needs ‖A k_λ^v‖ ≲ ρ‖k_λ^v‖, and this is circular: it is the coupling between the two pieces.
**GAP.**

## 5. What was tried for the three routes

* **Route 1 (singular factor, Paley–Wiener).** Θ = exp(−(1+z)/(1−z)) cannot give a counterexample: Theorem B
  proves the uniform bound for every elementary singular function. In the Fourier picture K = L²(0, s), and
  A_ϕ is the truncated convolution f ↦ ∫₀^s k(ξ − η)f(η)dη with k = ϕ̂ (a distribution on [−s, s]).
  The two kernel families are the normalised exponentials e^{σξ}, Re σ < 0 (h_λ) and Re σ > 0 (h̃_λ).
  So Theorem B says: *a truncated convolution operator on L²(0,s) is bounded iff it is uniformly bounded on
  normalised exponentials e^{σξ}, σ ∈ ℂ, with a universal constant.*
  The discrete analogue (Toeplitz matrices, Θ = z^N) was tested on symbols in L² \ L^∞ and on oscillating
  symbols (N7, N up to 1024): |k|^{−0.6}, |k|^{−1/2}, i·sgn(k)|k|^{−1/2}, the chirp e^{ik²/7}|k|^{−1/2}, the Hilbert matrix 1/k, and random coefficients.
  ‖T‖ grows (up to 83) but ‖T‖/ρ(T) stays in [1.002, 1.054]. With unbounded symbols the norm is reached near the boundary kernels.
* **Route 2 (horocycle, tangential).** The horocycle is settled (B1, B2). Tangential non-interpolating zero sets
  are covered only through Theorem C (finitely many extra or repeated zeros) and the shifted sets {S·B = a}.
  Two zeros of growing multiplicity, b_{0.8}^N b_{−0.8}^N and b_{0.95}^N b_{−0.95}^N, were searched with the round-1
  alternating search (N8). For N = 2…16 the ratios found were at most 1.53. The baseline z^{2N} (universal by Theorem 6.3) gave at most 1.55.
  There is no sign of growth. This is heuristic: the search is local and ρ is sampled.
* **Route 3 (one-component, general).** Not proved. Every member of 𝒬 found so far is one-component or a
  finite modification of one (Remark A.2). This is consistent with, but no evidence for, a positive answer on all one-component Θ.
  The convolution method needs a one-parameter automorphism group g_t with Θ∘g_t = c_tΘ. Only z^N (rotations)
  and elementary singular functions (parabolic translations) have one. A hyperbolic group would need a
  dilation-invariant singular measure c|x|^{−1}dx, which is not admissible. Discrete invariance (geodesic or
  horocycle sequences) gives only periodic Fourier multipliers, which cannot separate positive and negative spectrum.
  The horocycle was reached instead through the Frostman shift.
  **GAP.**

## 6. Numerical evidence (scripts in `r2/`, logs next to them)

* **N4** (`r2_checks.py`): Theorem A for a random degree-5 Blaschke product and a = 0.55 − 0.3i.
  The checks: J is unitary (error 5e−15) and maps into K_{Θ_a} (residual 8e−14); ‖UAU* − A_ψ‖ = 5e−14;
  |⟨Jh_λ, h_λ^{Θ_a}⟩| = 1 to 12 digits; ‖C_{Θ_a}J − JC_Θ‖ = 2e−14. The values of ‖·‖, ρ_r, ρ_d agree to 10 digits.
  **N4b**: the automorphism V, with errors 1e−14 and 8e−14.
* **N5**: the Question-2 failure moved to simple zeros (Corollary B3), as above.
* **N6**: the identity of Lemma H.
* **N7** (`r2_toeplitz.py`, 101 s): the Toeplitz norm/ρ table.
* **N8** (`r2_twoblock.py`, ~3 min): the two-block ratio search.
* **N9** (`r2_thmC.py`): the compression identity and kernel splitting of Theorem C (errors 6e−15 and 1e−15),
  the Schwarz–Pick lower bound, and the separation constant πx/sinh(πx).

## 7. Replay

```
cd ./r2
PY=python3
$PY -I r2_checks.py   > r2_checks.log    # N4, N4b, N5, N6   (~2 s)
$PY -I r2_thmC.py     > r2_thmC.log      # N9                (~2 s)
$PY -I r2_toeplitz.py > r2_toeplitz.log  # N7                (~2 min)
$PY -I r2_twoblock.py > r2_twoblock.log  # N8                (~3 min)
```
The scripts import `../ttolib.py` from round 1.

## 8. Handoff

* **Goal:** settle Question 3 (ρ(A_φ^Θ) < ∞ ⇒ A_φ^Θ bounded?) of arXiv:0909.0131, or enlarge the yes-class.
* **Assumptions:** the definitions of answer.md §0 (ρ uses λ ∈ D only). Cited from the paper, with proofs there:
  Lemma 3.2, Remark 3.5, Propositions 4.1–4.2 (Bonsall), Proposition 5.9, Example 5.8, Theorem 6.3 and Corollary 6.4.
  Aleksandrov's criterion (quoted in the paper's Remark 7.3) is used only in Remark A.2.
  No literature beyond local files was consulted. No claim is made about later work.
* **Result:** PARTIAL. Theorem A (exact Frostman/automorphism invariance of Questions 1–3).
  Theorem B (complete proof of the uniform bound for elementary singular functions).
  Corollaries B1–B3: on horocycle Blaschke products (interpolating, simple zeros, one-component), Question 3 holds with a universal constant and Question 2 fails.
  Theorem C (closure under finite Blaschke factors). Question 3 for general Θ: **GAP**.
* **Failed attempts:**
  (1) A counterexample in the Paley–Wiener space, which is ruled out by Theorem B.
  (2) Extending the convolution method to Θ without a continuous symmetry group (§5, Route 3).
  (3) Theorem C with an infinite second factor (Remark C.1: circular coupling estimate).
  (4) The numerical search for growth of ‖A‖/ρ(A) on two high-multiplicity blocks (N8), which found ratios ≤ 1.53.
* **Evidence:** `r2/r2_checks.{py,log}`, `r2/r2_thmC.{py,log}`, `r2/r2_toeplitz.{py,log}`, `r2/r2_twoblock.{py,log}`.
* **Replay:** §7.
* **Next test:**
  (a) Θ = S_{ζ₁}S_{ζ₂} (two singular points). Find a localisation bound for the off-diagonal blocks of A on
      K_{S₁} ⊕ S₁K_{S₂} in terms of ρ, for example by a bootstrapping inequality between the two compressions.
      Numerically this can be approached through b_{1−s/N}^N b_{−1+s/N}^N with N → ∞; N8 is the first step, with zeros only at ±0.8 and ±0.95.
  (b) Compositions Θ = b∘S with b a finite Blaschke product of degree ≥ 2, whose zeros are several parallel horocycle progressions.
      The identity k^{b∘u}_λ = k^b_{u(λ)}(u)·k^u_λ (valid for all inner u) gives a tensor model K_{b∘u} ≅ K_b ⊗ K_u when u(0) = 0.
      In it A becomes a block matrix of truncated Toeplitz operators on K_u with symbols φ·(e_i ē_j)∘u.
      The kernel tests are then product vectors, so the question is whether these tests decouple.
  (c) Question 2: characterise it. It fails on every Frostman shift or automorphic image of Θ with a singular
      factor or unbounded multiplicities. It holds on the chain-sparse class. Test sparse unions of Frostman-shifted blocks b_a∘z^{N_j}.


## Corrections after a second check

* Theorem A: the Question 2 and Question 3 constants are preserved exactly; the Question 1 constant
  is preserved only up to the factor (1 + |a|)/(1 − |a|).
* Corollary B3 needs a ≠ 0: for a = 0 the zero has multiplicity N, so the zeros are not simple.
* Theorem C: the constant changes under multiplication by a finite Blaschke product B; it depends on
  B (degree, zero spacing, distance to the circle) and is neither explicit nor uniform in B.
