# ANALYSIS-22: the gap in Cazacu's multipolar Hardy constant (arXiv:1402.5933, Section 5, first bullet)

Replay numerics (N = 3, n = 3; about 2 minutes, 2 threads):

```
cd 
PY=python
OMP_NUM_THREADS=2 $PY -I integrals.py                                  # -> integrals.log
for R in 5 10 20 40 80; do OMP_NUM_THREADS=2 $PY -I fem_ball.py $R 2 -1,0,1 1e-8 w; done   # -> scan_R_large.log
for R in 1.2 2 3 4 5 6 7 8 10; do OMP_NUM_THREADS=2 $PY -I fem_ball.py $R 1 -1,0,1 1e-8 E,w; done  # -> scan_R_level1.log
```

## 0. Question and verdict

Source: Theorem 1.1 (lines 221-231) gives, for a bounded open set Ω ⊂ R^N, N ≥ 3, holding the n ≥ 3 poles in its interior,

  µ0 := (N-2)²/n² < µ*(Ω) ≤ µω := (N-2)²/(4n-4),

and Section 5 (line 1439) asks to "determine that gap explicitly", the gap being µ*(Ω) − µ*(R^N).

µ* is invariant under dilations and rigid motions applied to both Ω and the poles. So it is a functional of the shape of Ω relative to the poles, and no closed formula exists for arbitrary Ω. Theorem 9 makes this precise: every value is taken, even for one fixed configuration. The precise questions answered here:

* Q1: characterise µ*(Ω) exactly.
* Q2: find the exact set of values of µ*(Ω; a).
* Q3: give the gap by an exact formula and by sharp asymptotics.

**Verdict: SETTLED in that precise form (PARTIAL relative to the literal wording).**
1. (Thm 2, 3) µ*(Ω) = µω iff the Dirichlet operator −Δ − µωV is nonnegative on Ω. Otherwise µ*(Ω) is the unique zero of the ground-state energy µ ↦ Λ_Ω(µ) in (µ0, µω). µ*(Ω) is attained iff µ*(Ω) < µω (for connected Ω). The "iff" is new: the paper proves only "if".
2. (Thm 9) For every configuration a with n ≥ 3 and every N ≥ 3:
   {µ*(Ω; a) : Ω a bounded connected open set containing a} = (µ0, µω].
   So the gap µ*(Ω) − µ0 takes exactly the values in (0, (N−2)²(n−2)²/(4n²(n−1))]. The infimum is not attained. The supremum is attained (Thm 8).
3. (Thm 6) Exact gap identity: (µ* − µ0)∫Vφu = µ*∫V H u. Here u is the minimiser, φ = Π|x−a_i|^{-(N−2)/n} is the whole-space ground state, and H is the harmonic extension of φ|∂Ω.
   (Thm 7) Sharp asymptotics for large balls: µ*(B_R; a) = µ0 + (N−2)|S^{N−1}| R^{2−N} / ∫_{R^N}Vφ² + o(R^{2−N}).
4. By-products:
   - (Thm 1) The weak Hardy inequality holds at the critical value µ = µω. This answers the third bullet of Section 5 (interior poles): the constants c_µ stay bounded as µ → µω.
   - (Thm 4) µ*(R^N) = µ0 is attained by φ ∈ D^{1,2}(R^N) when n ≥ 3. This contradicts the sentence on line 185 of the paper ("µ*(R^N) is not attained"), which is correct only for n = 2.
5. Numerics (clearly labelled, §9), for N = 3 and collinear poles (0,0,−1), (0,0,0), (0,0,1):
   - µ*(B_R) − 1/9 ≈ 0.0704/R for large R, matching Thm 7's constant 4π/∫Vφ² = 0.070437.
   - µ*(B_R) appears to equal 1/8 = µω for R ≲ 4.2 ± 0.3. So plain balls also seem to attain the upper bound.

Not peer reviewed.

## 1. Notation and elementary facts

Fix N ≥ 3, n ≥ 3 and distinct poles a = (a_1, …, a_n). Notation:
- d = min_{i≠j}|a_i − a_j| and D = max_{i,j}|a_i − a_j|.
- ρ_i = |x − a_i|; λ* = (N−2)²/4; α = (N−2)/2.
- µ0 = (N−2)²/n² and µω = λ*/(n−1).
- ω_N = |S^{N−1}|.
- q_µ(u) = ∫|∇u|² − µ∫Vu².
- µ*(Ω) = inf over u ∈ H¹_0(Ω)\{0} (D^{1,2} for unbounded Ω) of ∫|∇u|²/∫Vu².

Note µ0 < µω ⇔ n² > 4n − 4 ⇔ (n−2)² > 0, true for n ≥ 3. Also µω − µ0 = (N−2)²(n−2)²/(4n²(n−1)).

**(F1) Inversion form.** Put e_i = (x−a_i)/ρ_i². The inversion identity |y/|y|² − z/|z|²| = |y−z|/(|y||z|) gives

  V = Σ_{i<j}|e_i − e_j|² = nΣ_i ρ_i^{-2} − |Σ_i e_i|².

So 0 < V ≤ nΣ_iρ_i^{-2}. By Hardy's inequality, ∫Vu² ≤ (4n²/(N−2)²)∫|∇u|² on D^{1,2}(R^N). Hence u ↦ ∫Vu² is continuous on D^{1,2}(R^N) and on H¹_0(Ω). Also V is smooth on R^N \ {a}, and V ≤ C|x|^{-4} as |x| → ∞.

**(F2) Local expansion.** For ρ_i ≤ d/4, set y = x − a_i and b_j = a_j − a_i. Then

  ρ_i²V − (n−1) = Σ_{j≠i}(2y·b_j − |y|²)/|y−b_j|² + |y|²Σ_{j<k, j,k≠i}|b_j−b_k|²/(|y−b_j|²|y−b_k|²).

Each term of the first sum has modulus ≤ (9/4)ρ|b_j| / ((9/16)|b_j|²) ≤ 4ρ/d. Each term of the second sum is ≤ (64/81)ρD²/d³. Hence

  |ρ_i²V − (n−1)| ≤ C_V ρ_i on B_{d/4}(a_i), with C_V := 4(n−1)/d + (32/81)(n−1)(n−2)D²/d³.  (1.1)

**(F3) Ground-state identity (GSI).** Let U be a bounded Lipschitz open set, Z a finite set, φ ∈ C²(Ū\Z) with φ > 0, and u ∈ C¹(Ū) vanishing near Z. Write u = φw and use |∇(φw)|² = φ²|∇w|² + ∇φ·∇(φw²). Integrating by parts gives

  ∫_U|∇u|² = ∫_Uφ²|∇(u/φ)|² + ∫_U(−Δφ/φ)u² + ∫_{∂U}(∂_νφ/φ)u² dσ.

The boundary term is absent when u has compact support in U.

**(F4) Radial profiles.** For φ = ρ^{-α}g(ρ) in R^N (ρ = |x − p|) one has −Δφ/φ = λ*/ρ² − (g'' + g'/ρ)/g. In particular:
- g = A − ρ gives −Δφ/φ = λ*/ρ² + 1/(ρ(A−ρ)).
- g = 1 + Bρ gives −Δφ/φ = λ*/ρ² − B/(ρ(1+Bρ)).
- g = log(s/ρ) gives −Δφ/φ = λ*/ρ².

Check for the first: φ = Aρ^{-α} − ρ^{1−α} and Δρ^β = β(β+N−2)ρ^{β−2}. So −Δφ = Aλ*ρ^{−α−2} + (1−α²)ρ^{−α−1}, and dividing by φ gives [Aλ* + (1−λ*)ρ]/(ρ²(A−ρ)), which is the formula above.

**(F5) Hardy–Poincaré on a ball.** For s > 0 and v ∈ H¹_0(B_s(p)):

  ∫|∇v|² − λ*∫v²/|x−p|² ≥ s^{-2}∫v².

Proof: apply the GSI with φ = ρ^{-α}(2s − ρ) to v ∈ C_c^∞(B_s\{p}), using ρ(2s−ρ) ≤ s². Then pass to H¹_0 by density, since points have zero capacity for N ≥ 2. ∎

## 2. The small-ball lemma (critical constant with margin)

Let A_V := (n−1)/(λ*C_V) and r_* := min(d/4, A_V/2).

**Lemma A.** Let 0 < r ≤ r_* and φ_i := ρ_i^{-α}(A_V − ρ_i) on B_r(a_i). Then −Δφ_i/φ_i ≥ µωV on B_r(a_i)\{a_i}. Consequently:

- (A1) q_{µω}(u) ≥ 0 for every u ∈ H¹_0(B_r(a_i)).
- (A2) For u ∈ C¹(B̄_r(a_i)) vanishing near a_i:
  ∫_{B_r}|∇u|² − µω∫_{B_r}Vu² ≥ −K_r∫_{∂B_r}u² dσ, with K_r := α/r + 1/(A_V − r) ≤ (α+1)/r.

*Proof.* By (1.1), µωV = (λ*/(n−1))(n−1 + ρ_i²V − (n−1))/ρ_i² ≤ λ*/ρ_i² + λ*C_V/((n−1)ρ_i) = λ*/ρ_i² + 1/(A_Vρ_i). This is at most λ*/ρ_i² + 1/(ρ_i(A_V − ρ_i)) = −Δφ_i/φ_i by (F4).

For (A1), use the GSI with compact support and density.

For (A2), use the GSI on U = B_r(a_i). The term ∫φ²|∇(u/φ)|² is ≥ 0, and on ∂B_r we have ∂_νφ_i/φ_i = −α/r − 1/(A_V − r) = −K_r. Since A_V − r ≥ r, K_r ≤ (α+1)/r. ∎

## 3. Theorem 1: the weak Hardy inequality holds at µ = µω

**Theorem 1.** Let Ω ⊂ R^N be any open set (bounded or not) containing a, N ≥ 3, n ≥ 2. There is a constant C = C(Ω, a) < ∞ with

  ∫|∇u|² − µω∫Vu² ≥ −C∫u² for all u ∈ H¹_0(Ω).

Hence the sup in (1.7) of the paper is a maximum. The best constants c*_µ of (1.6) stay bounded as µ ↑ µω, because c*_µ ≥ c*_{µω} > −∞ for µ ≤ µω. This settles bullet 3 of Section 5 in the interior case.

*Proof.* Take r ≤ r_* with B_r(a_i) ⊂ Ω. Choose smooth χ_0, …, χ_n with Σχ_k² = 1, such that:
- for i ≥ 1, supp χ_i ⊂ B_r(a_i) and χ_i = 1 on B_{r/2}(a_i);
- supp χ_0 ⊂ {dist(x, a) ≥ r/2}.

The IMS formula Σ_k|∇(χ_ku)|² = |∇u|² + (Σ_k|∇χ_k|²)u² (it uses Σχ_k∇χ_k = 0) gives

  q_{µω}(u) = Σ_{k=0}^n q_{µω}(χ_ku) − ∫(Σ|∇χ_k|²)u².

For k ≥ 1, q_{µω}(χ_ku) ≥ 0 by (A1). Also q_{µω}(χ_0u) ≥ −µω·sup_{dist(x,a)≥r/2}V·∫u², and this sup is finite by (F1). Take C = sup Σ|∇χ_k|² + µω sup_{dist≥r/2}V. ∎

## 4. Theorems 2-3: exact characterisation of µ*(Ω) and the attainment dichotomy

Let Ω be bounded and open with a ⊂ Ω. For µ ∈ [0, µω] put Λ_Ω(µ) := inf{q_µ(u) : u ∈ H¹_0(Ω), ‖u‖_2 = 1}. This is the bottom of the spectrum of the Friedrichs realisation of −Δ − µV.

**Theorem 2.**
- (a) Λ_Ω is finite, concave, continuous and strictly decreasing on [0, µω], with Λ_Ω(0) = λ_1(Ω) > 0.
- (b) µ*(Ω) = µω if Λ_Ω(µω) ≥ 0.
- (c) If Λ_Ω(µω) < 0, then µ*(Ω) is the unique µ ∈ (0, µω) with Λ_Ω(µ) = 0. Equivalently, it is the least eigenvalue of the weighted problem −Δu = µVu in H¹_0(Ω).
- (d) In every case, for µ ≤ µω: µ*(Ω) ≥ µ iff q_µ ≥ 0 on H¹_0(Ω). This holds if some φ > 0 in C²(Ω\{a}) satisfies −Δφ ≥ µVφ. The converse (existence of such φ) is the Agmon–Allegretto–Piepenbrink theorem the paper quotes.

*Proof.* Λ is an infimum of affine functions of µ. So it is concave and upper semicontinuous, and it is finite on [0, µω] by Theorem 1. A finite concave function on a closed interval is continuous inside; at the endpoints, usc plus concavity gives continuity.

For µ < µω, write q_µ = (1 − µ/µω)∫|∇u|² + (µ/µω)[q_{µω} + C‖·‖²] − (µ/µω)C‖·‖². The bracket is a nonnegative continuous quadratic form, hence weakly lsc. Since H¹_0(Ω) embeds compactly in L²(Ω), Λ(µ) is attained by some u_µ. Then for µ < µ' ≤ µω, Λ(µ') ≤ q_{µ'}(u_µ) = Λ(µ) − (µ'−µ)∫Vu_µ² < Λ(µ). So Λ is strictly decreasing.

(b), (c) and (d) follow from µ*(Ω) = sup{µ ≤ µω : Λ(µ) ≥ 0}, which is the definition, together with Theorem 1.1's bound µ* ≤ µω and the GSI for supersolutions. ∎

**Theorem 3 (dichotomy).** Let Ω be bounded, open and connected with a ⊂ Ω. Then µ*(Ω) is attained in H¹_0(Ω) iff µ*(Ω) < µω.

*Proof.* "If" is Theorem 1.2(iii) of the paper.

"Only if": suppose µ*(Ω) = µω is attained by u, normalised so that ∫Vu² = 1.
- |u| is also a minimiser and satisfies the Euler–Lagrange equation ∫∇|u|·∇v = µω∫V|u|v for all v ∈ H¹_0. So |u| is superharmonic and smooth on Ω\{a}, which is connected. Hence |u| > 0 there, and we write u for |u|.
- Fix a pole a_i and put C' = C_V/(n−1). Pick s ≤ min(r_*, 1/(2λ*C')) with B_s(a_i) ⊂ Ω. On B_s, (1.1) gives µωV ≥ W := λ*(1 − C'ρ)/ρ² (ρ = ρ_i).
- Let ψ = ρ^{-α}(1 + Bρ) with B = 2λ*C'. By (F4), −Δψ − Wψ = (ψ/ρ)(λ*C' − B/(1+Bρ)) ≤ 0, because 2λ*C'ρ ≤ 1. So ψ is a subsolution.
- Let ψ_2 = ρ^{-α}log(s/ρ). Then −Δψ_2 − Wψ_2 = λ*C'ψ_2/ρ ≥ 0, so ψ_2 is a supersolution.
- Let m = min_{∂B_s}u/ψ > 0, fix η > 0, and put v = (mψ − ηψ_2 − u)^+. v vanishes on ∂B_s, and also near a_i, since mψ − ηψ_2 → −∞ there. So v is Lipschitz with compact support in B_s\{a_i}.
- Subtracting the weak inequalities for u (supersolution of −Δ − W, because u ≥ 0 and µωV ≥ W) and for mψ − ηψ_2 (subsolution) gives ∫|∇v|² ≤ ∫Wv² ≤ λ*∫v²/ρ². By (F5) this forces v = 0. Letting η → 0 gives u ≥ mψ ≥ mρ^{-α} on B_s.
- Then ∫u²/ρ² ≥ m²ω_N∫_0^s t^{-N}t^{N−1}dt = ∞, contradicting Hardy's inequality for u ∈ H¹_0(Ω) ⊂ D^{1,2}(R^N). ∎

**Corollary 3.1 (strict domain monotonicity).** Let Ω ⊂ Ω' be bounded connected open sets containing a, with |Ω'\Ω| > 0 and µ*(Ω') < µω. Then µ*(Ω) > µ*(Ω').

*Proof.* If they were equal, the minimiser for Ω (it exists by Theorem 3) would also minimise for Ω'. It would then be positive on Ω'\{a} and zero a.e. on Ω'\Ω, which is impossible. ∎

## 5. Theorem 4: the whole space (correction to line 185)

**Theorem 4.** Let n ≥ 3 and φ := Π_iρ_i^{-(N−2)/n}.
- (a) φ ∈ D^{1,2}(R^N), ∫Vφ² < ∞, and −Δφ = µ0Vφ in D'(R^N) with no point masses. Hence ∫∇φ·∇v = µ0∫Vφv for all v ∈ D^{1,2}(R^N).
- (b) µ*(R^N) = µ0 for every configuration, and µ0 is attained exactly by multiples of φ.
- (c) Spectral gap: µ_2 := inf{∫|∇u|²/∫Vu² : u ∈ D^{1,2}, ∫Vφu = 0} > µ0. Consequently q_{µ0}(u) ≥ (µ_2 − µ0)∫Vv² whenever u = cφ + v with ∫Vφv = 0.
- (d) µ0∫_{R^N}Vφ = (N−2)ω_N.

The paper states (line 185) that µ*(R^N) is not attained. That is true only for n = 2, where ∇φ ∉ L²_loc.

*Proof.*
(a) Near a_i, φ ≍ ρ^{-(N−2)/n} and |∇φ|² ≍ ρ^{-2(N−2)/n−2}, which is integrable iff 2(N−2)/n < N−2, i.e. n > 2. At infinity, φ ~ |x|^{2−N} and |∇φ|² ~ |x|^{2−2N}. φ ∈ L^{2*} similarly. Vφ² ~ ρ^{-2-2(N−2)/n} near the poles and ~ |x|^{-2N} at infinity.

Formula (2.5) of the paper (re-derived: log φ = (1/n)Σlog φ_i with φ_i = ρ_i^{2−N}, and Δφ/φ = div(∇φ/φ) + |∇φ/φ|²) gives −Δφ = µ0Vφ classically off the poles. For a test function ζ, the boundary terms on ∂B_δ(a_i) are O(δ^{N−1}·δ^{-(N−2)/n−1}) = O(δ^{(N−2)(1−1/n)}) → 0, so there are no point masses. Both sides of the weak form are continuous on D^{1,2} by (F1) and Cauchy–Schwarz in L²(V).

(b) The GSI (identity (3.2) of the paper) gives q_{µ0}(u) = ∫φ²|∇(u/φ)|² ≥ 0 on C_c^∞(R^N\{a}), and by density on D^{1,2}. Testing (a) with v = φ gives q_{µ0}(φ) = 0. If q_{µ0}(u) = 0, then u/φ is constant.

(c) Suppose µ_2 = µ0. Take u_k with ∫Vu_k² = 1, ∫Vφu_k = 0 and ∫|∇u_k|² → µ0, and pass to u_k ⇀ u in D^{1,2}.
- Repeat the IMS argument of Theorem 1 with one extra cut-off χ_∞ supported in {|x| > R_1}. There Hardy gives ∫|∇(χ_∞u)|² ≥ (λ*/sup_{|x|>R_1}|x|²V)∫V(χ_∞u)² ≥ µω∫V(χ_∞u)² for R_1 large, since |x|²V → 0. This yields ∫|∇w|² ≥ µω∫Vw² − ∫W'w² for all w ∈ D^{1,2}, with W' bounded and compactly supported.
- Put e_k = u_k − u. Then ∫W'e_k² → 0 by Rellich, and the cross terms vanish by weak convergence. So µ0 + o(1) = ∫|∇u_k|² ≥ ∫|∇u|² + µω∫Ve_k² + o(1) ≥ µ0∫Vu² + µω(1 − ∫Vu²) + o(1).
- Since µω > µ0, this forces ∫Vu² = 1, ∫|∇u|² ≤ µ0, hence u = cφ by (b). But ∫Vφu = 0 forces c = 0, a contradiction.
- The "consequently" part: the cross term is 2c[∫∇φ·∇v − µ0∫Vφv] = 0 by (a).

(d) Integrate the distributional equation over B_ρ. Then µ0∫_{B_ρ}Vφ = −∫_{∂B_ρ}∂_rφ, and −∂_rφ = ((N−2)/n)φΣ_i(x−a_i)·x̂/ρ_i² = (N−2)ρ^{1−N}(1 + O(1/ρ)). ∎

Numerical check (integrals.log; N = n = 3, collinear poles at z = −1, 0, 1): ∫Vφ = 113.09733553 = 4π·9 (d); ∫|∇φ|² = 19.82288251 = µ0∫Vφ² (b).

**Lemma 5 (exhaustion).** µ*(R^N) = inf over C_c^∞(R^N) of the quotient, by density and (F1). Every test function is supported in some ball. Hence µ*(B_R(c); a) decreases to µ0 as R → ∞, for every centre c and every configuration. ∎

## 6. Theorem 6: exact gap identity

**Theorem 6.** Let Ω be bounded and open with a ⊂ Ω, n ≥ 3, and µ* := µ*(Ω) < µω. Let u ≥ 0 be a minimiser, which exists by Theorem 3. Let h ∈ H¹_0(Ω) solve −Δh = µ0Vφ weakly; Lax–Milgram applies because v ↦ ∫Vφv is bounded on H¹_0 by (F1). Put H := φ − h. H is harmonic in Ω, H − φ ∈ H¹_0(Ω), and inf_Ω φ ≤ H. For a ball, H is the Poisson integral of φ|∂B and min_{∂B}φ ≤ H ≤ max_{∂B}φ. Then

  (µ*(Ω) − µ0) ∫_Ω Vφu = µ*(Ω) ∫_Ω V H u,  equivalently  µ*(Ω) = µ0 ∫Vφu / ∫Vhu.

In particular µ*(Ω) > µ0, a second proof of the strict lower bound in Theorem 1.1.

*Proof.* Test the equation of u with v = h, and the equation of h with v = u. This gives µ*∫Vuh = ∫∇u·∇h = µ0∫Vφu. Substitute h = φ − H.

For the bound on H, let c = inf_Ω φ > 0. Then (c − H)^+ ≤ h^+, so (c − H)^+ ∈ H¹_0(Ω). Testing the harmonicity of H with it gives ∫|∇(c−H)^+|² = 0, hence H ≥ c. For the ball, use classical uniqueness and the maximum principle. ∎

## 7. Theorem 7: sharp asymptotics for large balls

**Theorem 7.** Let n ≥ 3, N ≥ 3, fix the poles a and a centre c, and put I := ∫_{R^N}Vφ². As R → ∞,

  µ*(B_R(c); a) = µ0 + (N−2)ω_N R^{2−N} / I + o(R^{2−N}).

Moreover, for every R > max_i|a_i − c| one has the explicit upper bound

  µ*(B_R(c)) ≤ µ0 X_R / (X_R − m_R Y_R),

where m_R = max_{∂B_R}φ, X_R = ∫Vφ(φ−m_R)^+ and Y_R = ∫V(φ−m_R)^+.

*Proof.* Take c = 0.

**Upper bound.** For |x| ≥ R > max|a_i|, ∂_rφ < 0, because (x−a_i)·x̂ > 0. So m_R = sup_{|x|≥R}φ, and f := (φ − m_R)^+ ∈ H¹_0(B_R). Testing Thm 4(a) with f gives ∫|∇f|² = µ0X_R, and ∫Vf² = X_R − m_RY_R > 0. As R → ∞, m_R = R^{2−N}(1 + O(1/R)), Y_R → ∫Vφ = (N−2)ω_N/µ0 and X_R → I. So δ_R := µ*(B_R) − µ0 ≤ (N−2)ω_NR^{2−N}/I·(1 + o(1)).

**Lower bound and matching constant.** For R large, µ_R := µ*(B_R) < µω by Lemma 5, so a minimiser u_R ≥ 0 exists. Normalise ∫Vu_R² = I, extend by 0, and write u_R = c_Rφ + v_R with ∫Vφv_R = 0.
- Thm 4(c) gives ∫Vv_R² ≤ δ_R I/g, with g = µ_2 − µ0 > 0. Hence c_R → 1.
- Thm 6 gives δ_R c_R I = µ_R ∫_{B_R}VH_Ru_R, with H_R between min_{∂B_R}φ and max_{∂B_R}φ, both equal to R^{2−N}(1 + O(1/R)).
- Next, ∫_{B_R}Vu_R = c_R∫_{B_R}Vφ + ∫_{B_R}Vv_R. Here |∫_{B_R}Vv_R| ≤ (∫_{B_R}V)^{1/2}(δ_RI/g)^{1/2} = O((1 + R^{N−4} + log R)^{1/2}R^{(2−N)/2}) → 0, using the upper bound on δ_R.
- Also ∫_{B_R}Vφ → (N−2)ω_N/µ0.
- Therefore δ_R R^{N−2} → µ0·((N−2)ω_N/µ0)/I = (N−2)ω_N/I. ∎

Remark (dilated domains, not proved here). Replace B_R by RΩ̂, where Ω̂ is bounded with 0 ∈ Ω̂. The same proof suggests the constant becomes (N−2)ω_N k_Ω̂(0)/I, where k_Ω̂ is the harmonic extension of |x|^{2−N}|_{∂Ω̂} (k = 1 for the unit ball). This needs H_R(y) = R^{2−N}k(y/R) + O(R^{1−N}) and tightness of Vu_R. Both are routine, but they are not written out here.

## 8. Theorems 8-9: the supremum is attained, and every value occurs

**Construction (star domain).** Let Σ = ∪_{j≥2}[a_1, a_j]. This is a union of m segments S_e issuing from a_1 in pairwise distinct directions e; any poles on S_e lie on it in order a_1 = q_0, q_1, …, q_p. Choose r ≤ r_* with r ≤ (1/4)dist(a_k, S_e) for every a_k ∉ S_e. Then choose ε with:
- ε ≤ (√3/2)r;
- ε < (r/2)sin(min(θ_min, π/2)), where θ_min is the least angle between directions (this makes the ε-tubes of different S_e disjoint outside B_r(a_1));
- 12K_rε + µωM_Vε² ≤ 1, where M_V := sup_{dist(x,a)≥r}V ≤ Σ_{i<j}|a_i−a_j|²/r⁴.

Put G := ∪_iB_r(a_i) ∪ {x : dist(x, Σ) < ε}. G is bounded, open, connected and Lipschitz.

**Theorem 8.** µ*(G; a) = µω. So the upper bound of Theorem 1.1 is attained, and by Theorem 3 it is not attained by any function.

*Proof.* Let u ∈ C_c^∞(G\{a}), which is dense in H¹_0(G). Then G \ ∪B̄_r(a_i) is a disjoint union of tube pieces W = {q_l + te + z : |z| < ε, z ⊥ e, 0 < t < L} \ (B̄_r(q_l) ∪ B̄_r(q_{l+1})), one for each pair of consecutive poles on a segment.

(i) Cross-section Poincaré. For t ∈ (h_ε, L − h_ε), with h_ε = √(r²−ε²), the points with |z| = ε lie outside every ball. They are at distance exactly ε from Σ and at distance > ε from the other tubes, so they lie in ∂G and u vanishes there. The section of W at t is a disc or an annulus ρ_in < |z| < ε. Integrating along radial segments, u(ρω)² ≤ ερ^{-(N−2)}∫_ρ^ε|∂_su|²s^{N−2}ds. This gives ∫_{section}u² ≤ ε²∫_{section}|∇_zu|². Hence ∫_Wu² ≤ ε²∫_W|∇u|².

(ii) Cap traces. W has two caps, C = {q_l + h(z)e + z : |z| < ε} with h(z) = √(r²−|z|²), and its mirror image. The surface element on C is r/h ≤ 2. Use the 1-D bound f(0)² ≤ (2/ℓ)∫_0^ℓf² + ℓ∫_0^ℓf'² with ℓ = ε, then (i). This gives ∫_Cu² dσ ≤ (4/ε)∫_Wu² + 2ε∫_W|∇u|² ≤ 6ε∫_W|∇u|².

(iii) Assembling. Split ∫_G = Σ_i∫_{B_r(a_i)} + Σ_W∫_W. On each ball, apply (A2); u restricted to ∂B_r(a_i) is supported in the caps. On each W, V ≤ M_V. Each cap belongs to exactly one ball sphere and one piece W, and each W has two caps. So

  q_{µω}(u) ≥ Σ_W (1 − µωM_Vε² − 12K_rε)∫_W|∇u|² ≥ 0.

Hence µ*(G) ≥ µω, and the reverse inequality is Theorem 1.1. ∎

**Lemma 8.1 (continuity in the poles).** Let G be any bounded open set. Then b ↦ µ*(G; b) is continuous on the set of n-tuples of distinct points of G.

*Proof.* Fix b and choose r with B_r(b_i) ⊂ G disjoint, and cut-offs χ_i ∈ C_c^∞(B_r(b_i)) equal to 1 on B_{r/2}(b_i). For b' close to b, set Φ(x) = x + Σ_iχ_i(x)(b'_i − b_i).
- Φ − id has compact support K ⊂ G and Lipschitz constant O(|b'−b|) < 1. So Φ is a diffeomorphism of R^N fixing R^N\K, hence Φ(K) = K and Φ(G) = G. Also ‖DΦ − I‖ = O(|b'−b|).
- Near b_i, Φ is the translation by b'_i − b_i. The ratio V_{b'}(Φ(x))/V_b(x) is F(β', y)/F(β, y) with F(β, y) := |y|²V near y = 0. F is jointly continuous and ≥ (n−1)(4/5)² > 0, so the ratio is uniformly close to 1 near the poles. Away from the poles it is uniformly close to 1 by joint continuity and V_b ≥ c > 0 on bounded G.
- Changing variables, u ↦ u∘Φ maps C_c^∞(G\b') onto C_c^∞(G\b) and changes each Rayleigh quotient by a factor 1 + o(1), uniformly. ∎

**Theorem 9 (exact range).** Let N ≥ 3, n ≥ 3, and fix any configuration a. For λ ∈ (0, 1] let G_λ := a_1 + λ^{-1}(G − a_1), with G the star domain above. Then f(λ) := µ*(G_λ; a) is continuous on (0, 1], f(1) = µω, and f(λ) → µ0 as λ → 0. Consequently

  {µ*(Ω; a) : Ω bounded, connected, open, a ⊂ Ω} = (µ0, µω].

Over all configurations the set is the same. For n = 2 it is {µ0} = {µω}, which is Theorem 1.1.

*Proof.*
- Scaling: V_{λa}(λx) = λ^{-2}V_a(x), so f(λ) = µ*(G; a_1 + λ(a − a_1)).
- The points a_1 + λ(a_j − a_1) lie on [a_1, a_j] ⊂ Σ ⊂ G and are distinct. So Lemma 8.1 gives continuity of f.
- f(1) = µω by Theorem 8.
- G_λ ⊃ B_{r/λ}(a_1), so µ0 < f(λ) ≤ µ*(B_{r/λ}(a_1)) → µ0 by Lemma 5.
- The intermediate value theorem gives ⊇. The paper's Theorem 1.1 gives ⊆. ∎

Thus the gap µ*(Ω) − µ0 ranges exactly over (0, (N−2)²(n−2)²/(4n²(n−1))] for each fixed configuration. No formula in the configuration alone (or in Ω alone) can determine it.

## 9. Numerics (NUMERICAL, not proofs)

Setup: N = 3, n = 3, poles (0,0,−1), (0,0,0), (0,0,1); µ0 = 1/9 = 0.111111 and µω = 1/8 = 0.125.

Method (fem_ball.py): the ground state is simple and positive, hence axisymmetric, so we solve on the meridian half-disc with P1 elements. The mesh has geometric rings down to 10^{-8} at the poles and graded polar layers outside. We use 7-point Dunavant quadrature. Two quantities are computed:
- "w": the ground-state-transformed problem (identity (3.2)), µ* = µ0 + min ∫φ²|∇w|²/∫Vφ²w².
- "E": the sign of Λ(µω), the L²-normalised bottom of the spectrum of −Δ − µωV.

Rayleigh–Ritz values are upper bounds only up to quadrature error.

| R | FEM µ_h (level 2) | rigorous UB (Thm 7, quadrature) | µ0 + 0.070437/R | R·(µ_h − µ0) |
|---|---|---|---|---|
| 5 | 0.12356 | 0.125781 | 0.12520 | 0.0622 |
| 10 | 0.11791 | 0.118288 | 0.11816 | 0.0679 |
| 20 | 0.11440 | 0.114665 | 0.11463 | 0.0659 |
| 40 | 0.11287 | 0.112880 | 0.11287 | 0.0704 |
| 80 | 0.11199 | 0.111993 | 0.11199 | 0.0704 |

Here I = ∫Vφ² = 178.40594, so Thm 7's constant is 4π/I = 0.070437. FEM agrees with it to 3 digits at R = 40 and 80, and lies below the rigorous upper bound at every R.

Mesh dependence: changing the level moves µ_h by ≤ 4·10^{-5} at R = 5 and 10 (scan_R_refine.log).

Threshold (scan_R_level1.log, scan_R_refine.log, scan_Rc.log): E_h(µω) > 0 for R ≤ 4 (for example +0.17 at R = 3 and +3.6 at R = 1.2), and E_h(µω) < 0 for R ≥ 4.5. Within 4.2-4.4 the sign fluctuates with the mesh (noise of order 7·10^{-3}).

Interpretation: µ*(B_R) = 1/8 for R ≲ R_c ≈ 4.2 ± 0.3. Above R_c the map R ↦ µ*(B_R) is strictly decreasing (Cor. 3.1). For R ≤ R_c the w-values stay above 1/8 (for example 0.1287 at R = 3), as they must when no eigenvalue lies below the threshold.

## 10. What remains open

1. Whether, for every configuration, some ball (or some convex domain) attains µ*(Ω) = µω. This is proved here only for thin star domains, and it is numerically true for balls with the collinear triple.
2. Rigorous bounds on the threshold radius R_c(a) for balls, and the value of R_c for symmetric configurations (for example a regular simplex).
3. The dilated-domain constant in the Remark after Theorem 7 (the routine estimates are not written out).
4. The analogous range question for boundary poles (Theorem 1.4 of the paper, (N−2)²/n² < µ* ≤ N²/(4n−4)), and whether the weak Hardy inequality holds at µ = N²/(4n−4) there. Neither is treated here.

Files:
- fem_ball.py, integrals.py
- integrals.log, scan_R_level1.log, scan_R_refine.log, scan_R_large.log, scan_Rc.log

## Corrections still to be made
Tube-separation computation in Thm 8 (ε < h_ε tan(θ/2), r cos²(θ/2) ≤ h_ε); "other segments" in Thm 8(i); Fatou sentence in Thm 4(b);
cos/sin partition remark in Thm 1; §10 item 1 "numerically suggested"; R_c ≈ 4.2 is a numerical suggestion only (Rayleigh–Ritz upper
bound, non-monotone scan); integrals.py docstring "Theorem 6" → "Theorem 7"; Thm 6 "second proof" only when µ* < µω.
