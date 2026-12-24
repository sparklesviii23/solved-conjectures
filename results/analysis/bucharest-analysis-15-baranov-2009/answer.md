# ANALYSIS-15: Question 3 of Baranov–Chalendar–Fricain–Mashreghi–Timotin (arXiv:0909.0131)

**Verdict: PARTIAL.** Question 3 is not settled here, neither in the positive nor in the negative.
What is proved (complete proofs below, not peer reviewed):

* **Theorem 1.** For a fixed inner function Θ, Question 3 on K_Θ is *equivalent* to Question 2 restricted
  to real symbols (self-adjoint truncated Toeplitz operators, for which ρ = ρ_r).
* **Theorem 2.** If Question 3 has a positive answer on K_Θ, then there is C = C(Θ) with ‖A‖ ≤ C ρ(A) for
  every bounded truncated Toeplitz operator A on K_Θ. So a negative answer follows from bounded operators
  A_n with ρ(A_n) ≤ 1 and ‖A_n‖ → ∞.
* **Proposition 3 (Question 2, new range of counterexamples).** If Θ is *not* a Blaschke product whose zeros
  have bounded multiplicity, then Question 2 has a negative answer on K_Θ. This extends Example 5.8 (purely
  singular Θ) to every Θ with a nontrivial singular factor and to every Blaschke product with zeros of
  unbounded multiplicity. The operators used all have ρ_d = 1, so the method cannot reach Question 3 (Remark 3.1).
* **Theorem 4 (matrix model).** For an interpolating Blaschke product, boundedness of A_φ is equivalent to
  boundedness of an explicit matrix ((x_n + ȳ_m) G_nm), where G is the Gram matrix of normalised kernels at the zeros.
  The kernel tests at the zeros control its columns (ρ_r) and its rows (ρ_d).
* **Theorem 5 (positive answer for a new class).** If the zero sequence of Θ is interpolating and
  "chain-sparse" (condition (CS) below), then ‖A_φ‖ ≤ C ρ_r(A_φ) for **every** φ ∈ L². So Questions 2 and 3
  have positive answers on such K_Θ. Example: zeros tanh(ns), n ∈ ℤ (any s > 0), and the one-sided
  zeros 1 − qⁿ.

**GAP (the open part of Question 3):** an arbitrary inner Θ. In particular, it remains open for interpolating
Blaschke products whose Gram matrix has only Hilbert-type (power-law) decay, such as zeros on a horocycle,
for Θ with zeros of unbounded multiplicity or with a singular factor (other than the cases of Section 6 of the paper), and in general. These cases are not covered here; no claim is made about the later literature, which was not searched (local files only).

---

## 0. Definitions (copied from the source, arXiv:0909.0131v2)

* H² is the Hardy space of D, m is normalised Lebesgue measure on T, and P₊ is the Riesz projection.
  Θ is a nonconstant inner function, and K_Θ = H² ⊖ ΘH² = H² ∩ Θ\overline{zH²}. P_Θ = P₊ − ΘP₊Θ̄ is the orthogonal projection L² → K_Θ.
* Reproducing kernel (2.1): k_λ^Θ(z) = (1 − \overline{Θ(λ)}Θ(z))/(1 − λ̄z), with ‖k_λ^Θ‖² = (1−|Θ(λ)|²)/(1−|λ|²).
  Normalised kernel (2.2): h_λ^Θ = ((1−|λ|²)/(1−|Θ(λ)|²))^{1/2} k_λ^Θ.
* ω(f)(ζ) = ζ̄ \overline{f(ζ)} Θ(ζ) is antilinear, isometric and involutive, and it maps K_Θ onto K_Θ (Lemma 2.1).
  Difference quotients (2.4): k̃_λ^Θ = ω(k_λ^Θ) = (Θ(z) − Θ(λ))/(z − λ), and h̃_λ^Θ = ω(h_λ^Θ).
* Truncated Toeplitz operator (Section 3): for φ ∈ L², A_φ^Θ f = P_Θ(φf) on the dense domain K_Θ ∩ H^∞.
  "Bounded" means bounded on this domain. T(K_Θ) is the Banach space of bounded truncated Toeplitz operators (Sarason).
  (3.1): ω A_φ ω = A_{φ̄} = (A_φ)^*.
* (3.5): ρ_r(T) = sup_{λ∈D} ‖T h_λ^Θ‖₂. Section 4: ρ_d(T) = sup_{λ∈D} ‖T h̃_λ^Θ‖₂ and ρ(T) = max{ρ_r(T), ρ_d(T)}.
  **Only points λ ∈ D occur in ρ.** Boundary kernels are not part of the definition.
  By (3.1), ρ_d(A_φ) = ρ_r(A_{φ̄}) = ρ_r((A_φ)^*).
* **Question 2.** Θ inner, φ ∈ L², ρ_r(A_φ^Θ) < ∞. Is A_φ^Θ bounded?
  **Question 3.** Θ inner, φ ∈ L², ρ(A_φ^Θ) < ∞. Is A_φ^Θ bounded on K_Θ?

**What Section 5 of the paper does, and why it does not decide Question 3.** Question 1 is answered by the
rank-one operators k_ζ^Θ ⊗ k_ζ^Θ, ζ ∈ E(Θ), with k_ζ^Θ ∉ L^p for some p > 2 (Theorem 5.3, Example 5.7, Theorem 5.6).
Question 2 is answered by Example 5.8. For Θ singular, A_{Θ̄^s} k_λ = \overline{Θ(λ)}^s k_λ^{Θ^{1−s}}, so
ρ_r(A_{Θ̄^s})² ≤ 1 − s, while A_{Θ̄^s} is isometric on Θ^s K_{Θ^{1−s}}, so it has norm 1. Proposition 5.9, an
open-mapping argument, then gives unbounded operators with ρ_r < ∞. The paper notes that ρ_d(A_{Θ̄^s}) = 1,
so this does not touch Question 3.
Positive answers for Question 3 in the paper: analytic or coanalytic symbols (Propositions 4.1–4.2);
Θ = z^N and Θ = b_α^N with a universal constant (Theorem 6.3, Corollary 6.4); Θ = exp((z+1)/(z−1))
(Theorem 6.5, sketched). For positive symbols with Θ one-component, the weaker test sup|⟨A h_λ, h_λ⟩| suffices (Theorem 7.1).

---

## 1. Theorem 1 (Question 3 ⇔ Question 2 for real symbols)

**Theorem 1.** Fix Θ. The following are equivalent.
(a) Question 3 has a positive answer on K_Θ: for all φ ∈ L², ρ(A_φ) < ∞ implies that A_φ is bounded.
(b) For all real-valued φ ∈ L², ρ_r(A_φ) < ∞ implies that A_φ is bounded.
Quantitatively: if ‖A_ψ‖ ≤ C ρ_r(A_ψ) for all real ψ, then ‖A_φ‖ ≤ 2C ρ(A_φ) for all φ.

*Proof.* Take φ real. Then A_{φ̄} = A_φ, so ρ_d(A_φ) = ρ_r(A_{φ̄}) = ρ_r(A_φ) and ρ(A_φ) = ρ_r(A_φ). Hence (a) implies (b).
For (b) implies (a), take φ ∈ L² with ρ(A_φ) < ∞. Put φ₁ = Re φ and φ₂ = Im φ, both real and in L².
On the domain K_Θ ∩ H^∞ the map φ ↦ A_φ is linear, so A_{φ₁} = (A_φ + A_{φ̄})/2.
For every λ ∈ D, ‖A_{φ₁} h_λ‖ ≤ (‖A_φ h_λ‖ + ‖A_{φ̄} h_λ‖)/2 ≤ (ρ_r(A_φ) + ρ_d(A_φ))/2 ≤ ρ(A_φ).
The same holds for φ₂, with A_{φ₂} = (A_φ − A_{φ̄})/(2i). By (b), A_{φ₁} and A_{φ₂} are bounded, so
A_φ = A_{φ₁} + iA_{φ₂} is bounded. This also gives the constant: ‖A_φ‖ ≤ ‖A_{φ₁}‖ + ‖A_{φ₂}‖ ≤ 2Cρ(A_φ). ∎

The identity ρ_d(A_φ) = ρ_r(A_{φ̄}) uses (3.1) on the domain: ω maps K_Θ ∩ H^∞ onto itself, and A_φ ω h_λ = ω A_{φ̄} h_λ.

## 2. Theorem 2 (Question 3 implies a uniform estimate)

**Theorem 2.** If (a) of Theorem 1 holds for Θ, then there is C(Θ) < ∞ with ‖A‖ ≤ C ρ(A) for all A ∈ T(K_Θ).

*Proof.* This adapts the proof of Proposition 5.9 of the paper to ρ.
First, ρ is a norm on T(K_Θ). If ρ(A) = 0, then A h_λ = 0 for all λ. The kernels span a dense subspace and A is bounded, so A = 0.
Second, ρ ≤ ‖·‖. Third, (T(K_Θ), ρ) is complete. Let (A_{φ_n}) be ρ-Cauchy. Since ρ_r ≤ ρ, it is ρ_r-Cauchy.
Fix μ with Θ(μ) ≠ 0 and normalise φ_n = φ_{n,+} + \overline{φ_{n,−}} with φ_{n,±} ∈ K_Θ and φ_{n,−}(μ) = 0.
Then (3.9) (Proposition 3.3 of the paper) shows that φ_{n,±} are Cauchy in L². Let φ be the L²-limit.
For f ∈ K_Θ ∩ H^∞ we have ‖A_{φ_n} f − A_φ f‖ ≤ ‖φ_n − φ‖₂ ‖f‖_∞ → 0.
Hence ‖A_φ h_λ‖ = lim_n ‖A_{φ_n} h_λ‖ ≤ sup_n ρ(A_{φ_n}), and the same holds for h̃_λ. So ρ(A_φ) < ∞, and A_φ ∈ T(K_Θ) by (a).
The same pointwise limit gives ρ(A_{φ_n} − A_φ) ≤ sup_{m≥n} ρ(A_{φ_n} − A_{φ_m}) → 0.
(T(K_Θ), ‖·‖) is a Banach space (Sarason, [29, Thm 4.2], quoted in Section 3 of the paper).
The identity map (T, ‖·‖) → (T, ρ) is a continuous bijection between Banach spaces. By the open mapping theorem its inverse is bounded. ∎

So a negative answer to Question 3 on K_Θ follows from bounded A_n ∈ T(K_Θ) with ρ(A_n) ≤ 1 and ‖A_n‖ → ∞.
**GAP (converse):** we do not know whether the uniform estimate on T(K_Θ) implies (a) for unbounded operators.
No ρ-controlled approximation of a general A_φ by bounded truncated Toeplitz operators is available.
In Theorem 5 below the estimate is proved directly for all φ ∈ L², so this gap does not arise there.

## 3. Proposition 3 (Question 2 fails off the class "Blaschke, bounded multiplicity")

**Lemma 3.0.** Let Θ = uw with u, w inner. Then for λ ∈ D,
A_{ū}^Θ k_λ^Θ = \overline{u(λ)} k_λ^w and A_u^Θ k_λ^Θ = u k_λ^w. Hence
‖A_{ū} h_λ‖² = |u(λ)|²(1−|w(λ)|²)/(1−|Θ(λ)|²) and ‖A_u h_λ‖² = (1−|w(λ)|²)/(1−|Θ(λ)|²).

*Proof.* Start from K_{uw} = K_w ⊕ wK_u = K_u ⊕ uK_w.
For f ∈ H², write wf = wP_u f + uw g with g ∈ H². This gives P_Θ(wf) = wP_u f, and in the same way P_Θ(uf) = uP_w f.
Next, ūk_λ = ūk_λ^u + \overline{u(λ)}k_λ. Here ūk_λ^u ∈ \overline{zH²}, because k_λ^u ∈ K_u = H² ∩ u\overline{zH²}.
Therefore P_Θ(ūk_λ) = \overline{u(λ)}k_λ^Θ.
Since ūΘ = w on T, we have ūk_λ^Θ = ūk_λ − \overline{Θ(λ)}wk_λ. Hence
A_{ū}k_λ^Θ = \overline{u(λ)}k_λ^Θ − \overline{Θ(λ)}wk_λ^u = \overline{u(λ)}(k_λ^Θ − \overline{w(λ)}wk_λ^u) = \overline{u(λ)}k_λ^w.
The last step uses k_λ^Θ = k_λ^w + \overline{w(λ)}wk_λ^u.
For the second formula, A_u k_λ^Θ = P_Θ(uk_λ) − \overline{Θ(λ)}P_Θ(Θu k_λ) = uk_λ^w − 0.
The norms follow from ‖k_λ^v‖² = (1−|v(λ)|²)/(1−|λ|²). ∎

**Proposition 3.** Suppose that for every M ∈ ℕ there is a nonconstant inner w with w^{M+1} | Θ.
Then for every M there is a bounded truncated Toeplitz operator A with ‖A‖ = 1 and ρ_r(A) ≤ (M+1)^{−1/2}.
Consequently Question 2 has a negative answer on K_Θ: some φ ∈ L² has ρ_r(A_φ) < ∞ with A_φ unbounded.
The hypothesis holds exactly when Θ is not a Blaschke product whose zeros have bounded multiplicity:
* if Θ has a singular factor S_σ ≠ 1, take w = S_{σ/(M+1)};
* if Θ has a zero α of multiplicity ≥ M+1, take w = b_α.

The converse is direct: if Θ is a Blaschke product with multiplicities ≤ K, then w^{K+1} ∤ Θ for every nonconstant inner w.

*Proof.* Write Θ = w^{M+1}v and u = w^M v, so Θ = uw. Put a = |u(λ)|² and b = |w(λ)|² < 1, so a ≤ b^M.
By Lemma 3.0, ‖A_{ū}h_λ‖² = a(1−b)/(1−ab). This is increasing in a, so it is at most
b^M(1−b)/(1−b^{M+1}) = b^M/(1+b+⋯+b^M) ≤ 1/(M+1).
For g ∈ K_w ∩ H^∞ we have ug ∈ uK_w ⊂ K_Θ and A_{ū}(ug) = P_Θ g = g. Hence ‖A_{ū}‖ ≥ 1, and also ‖A_{ū}‖ ≤ ‖u‖_∞ = 1.
Suppose Question 2 were positive. Then Proposition 5.9 of the paper would give ‖A‖ ≤ C ρ_r(A) on T(K_Θ).
Taking M + 1 > C² contradicts this. ∎

**Remark 3.1 (why this cannot answer Question 3).** For every factorisation Θ = uw,
ρ_d(A_{ū}) = ρ_r(A_u) = sup_λ ((1−|w(λ)|²)/(1−|Θ(λ)|²))^{1/2} = 1, because inf_D |w| = 0.
So ρ(A_{ū}) = ‖A_{ū}‖ = 1.
For the operators of Proposition 3 (u = w^M v, so |u| ≤ |w|^M) the real-symbol versions A_u + A_{ū} have ρ_r ≥ sup_λ (1−|u(λ)|)‖k_λ^w‖/‖k_λ^Θ‖ = 1 (let |w(λ)| → 0). This is the "end-piece" mechanism of Example 5.8: uK_w is almost orthogonal to every h_λ.
That mechanism only gives operators that are small on one family of test vectors.

## 4. Theorem 4 (matrix model for interpolating Blaschke products)

Let Θ be a Blaschke product with simple zeros Λ = (a_n) forming an interpolating sequence.
Let h_n = h_{a_n} = (1−|a_n|²)^{1/2}k_{a_n}; these lie in K_Θ ∩ H^∞, since Θ(a_n) = 0.
Let G_nm = ⟨h_m, h_n⟩ = (1−|a_n|²)^{1/2}(1−|a_m|²)^{1/2}/(1 − a_n ā_m).
We use two standard facts (Carleson, Shapiro–Shields; see Nikolski's *Treatise* [26]):
* G is bounded and boundedly invertible on ℓ². This gives Bessel's inequality Σ_n|⟨F,h_n⟩|² ≤ ‖G‖‖F‖² for F ∈ K_Θ,
  and the bounds ‖G^{−1}‖^{−1}‖α‖² ≤ ‖Σα_m h_m‖² ≤ ‖G‖‖α‖².
* span{h_n} is dense in K_Θ. Indeed, if f ∈ K_Θ is orthogonal to every h_n, then f vanishes on Λ, so f ∈ ΘH², so f = 0.

By Lemma 3.2 of the paper, A_φ = A_{φ₊+\overline{φ₋}} with φ_± ∈ K_Θ.
Put x_n = φ₊(a_n), y_n = φ₋(a_n), z_n = x_n + ȳ_n and M_nm = (x_n + ȳ_m)G_nm.

**Theorem 4.**
(i) ⟨A_φ h_m, h_n⟩ = M_nm for all n, m.
(ii) A_φ is bounded if and only if M is bounded on ℓ². Moreover ‖G‖^{−1}‖M‖ ≤ ‖A_φ‖ ≤ ‖G^{−1}‖‖M‖.
(iii) Σ_n|M_nk|² ≤ ‖G‖ρ_r(A_φ)² (columns) and Σ_n|M_kn|² ≤ ‖G‖ρ_d(A_φ)² (rows). In particular |z_k| ≤ ‖G‖^{1/2}ρ_r(A_φ).
(iv) M = E + G D_z, where E_nm = (x_n − x_m)G_nm. So, for A_φ with ρ_r(A_φ) < ∞, boundedness of A_φ is
equivalent to boundedness of the commutator E = [D_x, G].

*Proof.* (i) φ₊h_m ∈ H² because h_m is bounded. So ⟨P_Θ(φ₊h_m), h_n⟩ = ⟨φ₊h_m, h_n⟩ = (1−|a_n|²)^{1/2}(φ₊h_m)(a_n) = x_nG_nm.
Similarly ∫\overline{φ₋}h_m\overline{h_n}dm = \overline{⟨φ₋h_n, h_m⟩} = \overline{y_mG_mn} = ȳ_mG_nm.
(ii) Let α, β be finite sequences, f = Σα_m h_m and g = Σβ_n h_n. Then ⟨A_φ f, g⟩ = β^*Mα.
If A_φ is bounded, |β^*Mα| ≤ ‖A_φ‖‖f‖‖g‖ ≤ ‖A_φ‖‖G‖‖α‖‖β‖.
Conversely, if M is bounded, then |⟨A_φ f, g⟩| ≤ ‖M‖‖α‖‖β‖ ≤ ‖M‖‖G^{−1}‖‖f‖‖g‖ for f, g ∈ span{h_n}.
To pass to arbitrary f ∈ K_Θ ∩ H^∞, take f_N ∈ span{h_n} with f_N → f in K_Θ.
For g ∈ span{h_n} we get ⟨A_φ f_N, g⟩ = ∫φf_N ḡ = ⟨f_N, P_Θ(φ̄g)⟩ → ⟨f, P_Θ(φ̄g)⟩ = ∫φfḡ = ⟨A_φ f, g⟩.
Since span{h_n} is dense, ‖A_φ f‖ ≤ ‖M‖‖G^{−1}‖‖f‖.
(iii) Bessel's inequality applied to F = A_φ h_k gives the column bound.
For rows, ⟨A_{φ̄}h_k, h_n⟩ = \overline{⟨A_φ h_n, h_k⟩} = \overline{M_kn}, and ‖A_{φ̄}h_k‖ ≤ ρ_r(A_{φ̄}) = ρ_d(A_φ).
(iv) x_n + ȳ_m = (x_n − x_m) + z_m. Finally, ‖GD_z‖ ≤ ‖G‖^{3/2}ρ_r by (iii). ∎

So Question 3 for interpolating Θ is a question about commutators [D_x, G] with the "Cauchy" Gram matrix G.
The column tests alone give sup_k Σ_n|x_n−x_k|²|G_nk|² ≲ ρ_r², a Garsia-type mean-oscillation bound at the scale of each zero.

## 5. Theorem 5 (chain-sparse zero sets: positive answer to Questions 2 and 3)

Let β(a,b) = |a−b|/|1−āb| (pseudo-hyperbolic distance); recall 1 − β(a_n,a_m)² = |G_nm|².
Fix r ∈ (0,1). Let Γ_r be the graph on Λ with an edge {a_n, a_m} whenever β(a_n,a_m) ≤ r.
Let N(n,m) ∈ {0,1,2,…,∞} be its graph distance.

**(CS)** Γ_r is connected for some r < 1, and S := sup_k Σ_n N(n,k)|G_nk| < ∞.

**Theorem 5.** Let Θ be an interpolating Blaschke product whose zero sequence satisfies (CS). Then for every φ ∈ L²,
‖A_φ‖ ≤ ‖G^{−1}‖(L·S + ‖G‖^{3/2}) ρ_r(A_φ), where L = ‖G‖^{1/2}((1−r²)^{−1/2} + 1).
In particular, ρ_r(A_φ) < ∞ already implies that A_φ is bounded. So Question 2, and hence Question 3, has a positive answer on K_Θ.

*Proof.* Let ρ_r = ρ_r(A_φ) < ∞.
If β(a_n,a_k) ≤ r, then |G_nk| ≥ (1−r²)^{1/2}. By Theorem 4(iii), |x_n + ȳ_k||G_nk| ≤ ‖G‖^{1/2}ρ_r and |z_k| ≤ ‖G‖^{1/2}ρ_r.
So |x_n − x_k| ≤ |x_n + ȳ_k| + |z_k| ≤ Lρ_r.
Summing along a shortest path in Γ_r gives |x_n − x_k| ≤ Lρ_r N(n,k) for all n, k.
Hence |E_nk| ≤ Lρ_r N(n,k)|G_nk|. Since N and |G| are symmetric, Schur's test gives ‖E‖ ≤ Lρ_r S.
Theorem 4(iv) gives ‖M‖ ≤ Lρ_r S + ‖G‖^{3/2}ρ_r, and Theorem 4(ii) gives the result. ∎

**Example 5.1.** Take a_n = tanh(ns), n ∈ ℤ, s > 0.
Then β(a_n,a_m) = tanh(|n−m|s) and G_nm = sech((n−m)s), a positive Toeplitz matrix with exponential decay.
Separation is Π_{j≠0} tanh(|j|s) > 0, so the sequence is interpolating.
Take r = tanh s. Then N(n,m) = |n−m| and S = Σ_{j∈ℤ}|j| sech(js) < ∞.
So ‖A_φ‖ ≤ C(s)ρ_r(A_φ) for all φ ∈ L².
The same argument covers the one-sided sequence a_n = 1 − qⁿ, n ≥ 1 (0 < q < 1). It also covers any separated
sequence on a geodesic whose consecutive gaps are bounded above and below, and (sketch only, not written out) sparse trees
whose number of vertices at graph distance N grows like B^N with B < e^{c/2}, where c is a lower bound for the hyperbolic length per tree step.
We have not checked whether these Θ are one-component. No claim is made either way.

**Contrast with Proposition 3.** The Blaschke products of Theorem 5 have simple zeros, consistent with Proposition 3.
For Θ with a singular factor, or with zeros of unbounded multiplicity, Question 2 fails.
For chain-sparse interpolating Θ, Question 2 holds. Question 3 is open in both remaining regimes.

---

## 6. Numerical evidence (finite Blaschke products, not proofs)

All computations use the closed-form matrices of Theorem 4 (`ttoexact.py`), or Takenaka–Malmquist bases with
quadrature on T when zeros repeat (`ttolib.py`). Log files are in this folder.

* **N1** (`checks.py`): formula (i) of Theorem 4 was checked by quadrature. Maximum error 6.2e−15.
* **N3** (`checks.py`): Proposition 3 with Θ = b_α^{N₁} b_β^{N₂} and u = Θ/(b_α b_β). Results:
  (N₁,N₂) = (4,6): ρ_r = 0.4755 ≤ 0.5; (8,8): ρ_r = 0.3536 = 8^{−1/2} (equality case); (12,10): ρ_r = 0.3098 ≤ 0.3162.
  In all three cases ‖A‖ = 1 and ρ_d = 1, as predicted by Remark 3.1.
* **N2** (`checks.py`): finite sections a_n = tanh(0.8n), |n| ≤ K. The search found ratios
  sup‖A‖/ρ_r of 1.838 (K=3), 1.667 (K=6) and 1.677 (K=10), against the proven bounds 609, 864 and 952.
  The ratio stays bounded, as Theorem 5 requires.
* **Q3 ratio search** (`t4.py`, `t5.py`): an alternating convex search for max ‖A‖/ρ(A) over the (2n−1)-dimensional
  space of truncated Toeplitz operators on K_B, for several finite Blaschke products B:
  radial 1−2^{−k} (n = 6, 10, 16): 1.365, 1.384, 1.403 (`t4.log`). From `t5.log`: dyadic tree, 3 levels (n=14): 1.406;
  horocycle (n=12): 1.350; diameter tanh(0.6k) (n=14): 1.277; random (n=16): 1.292; two clusters (n=12): 1.292;
  zeros tending tangentially to 1 (n=14): 1.440. The largest value found was 1.44.
  These numbers are heuristic in both directions. ρ is sampled on a finite grid, which can overstate a ratio.
  The search is local, which can understate the supremum. They show no sign of a family on which
  ‖A‖/ρ(A) grows, which a counterexample built from finite blocks would need.

## 7. Replay

```
cd .
python3 -I checks.py   # N1, N3, N2  (~3 min)
python3 -I t5.py       # Q3 ratio search, several configurations (slow)
python3 -I t4.py       # radial geometric zeros (slow for n >= 16)
```

## 8. Handoff

* **Goal:** answer Question 3 (ρ(A_φ^Θ) < ∞ ⇒ A_φ^Θ bounded?) of arXiv:0909.0131.
* **Assumptions:** the definitions of §0, exactly as in the paper (ρ uses λ ∈ D only).
  We cite Lemma 3.2, Proposition 3.3 (3.9), Proposition 5.9 and (3.1) of the paper, plus standard facts on
  interpolating sequences (Riesz basis of normalised kernels).
* **Result:** PARTIAL, made of Theorems 1, 2, 4 and 5 and Proposition 3 above.
  Question 3 is reduced to self-adjoint operators. Question 2 fails for every Θ outside the class of Blaschke
  products with bounded multiplicity. Questions 2 and 3 hold for chain-sparse interpolating Blaschke products.
  Question 3 is open in general (**GAP**).
* **Failed attempts:**
  (1) Combining Example-5.8 end pieces so that ρ_r and ρ_d are both small. This is impossible for A_{ū}
  (Remark 3.1). Pointwise, max(a(1−b), b(1−a))/(1−ab) ≥ 1/2 near |Θ| → 1.
  (2) Coherent coupling between far-apart zero clusters (rank-one blocks of G). Kernels at the top of a
  cluster's Carleson box see the coherent vector, so the ratio stays O(1).
  (3) Random-sign blocks have norm O(1) once rows and columns are bounded.
  (4) An early quadrature run reported ratio 1.97 for radial zeros. That was an artefact of an angular grid
  too coarse near the radius; it was removed, and with an adapted grid the ratio is 1.38.
* **Evidence:** `checks.py`/`checks.log`, `t4.py`/`t4.log`, `t5.py`/`t5.log`, `ttolib.py`, `ttoexact.py`.
* **Replay:** see §7.
* **Next test:**
  (a) Horocycle zeros a_n = Cayley(nh + i), where G is Cauchy/Hilbert-type. Here Theorem 5 fails (S = ∞), and
  [D_x, G] bounded should be a discrete BMO condition. Prove that the kernel tests at all heights give a
  Garsia norm at all scales (Coifman–Rochberg–Weiss direction), or find x where they do not.
  (b) Θ = Π_j b_{α_j}^{N_j} with N_j → ∞ and α_j separated. Here Question 2 fails (Proposition 3).
  Test whether the blockwise uniform RKT of Corollary 6.4 survives the coupling, which would answer Question 3 positively there.
  (c) Positive symbols on non-one-component Θ (Nazarov–Volberg setting). For self-adjoint A, Theorem 1 says that
  only ρ_r matters, so a positive unbounded A_φ with sup_λ‖A_φ h_λ‖ < ∞ would answer Question 3 negatively.
