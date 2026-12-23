# ANALYSIS-1 — Banica–Ignat, "Dispersion for the Schrödinger equation on networks" (arXiv:1103.0429), §5

Replay numerics (illustration only, not used in any proof):

    python -I \
      numerics.py \
      > numerics.log        # about 2 s

No literature search was done (as instructed). Source read: `papers/1103.0429.txt`, §1–3 and §5.

## 0. The question and the answer in short

§5 of the paper asks whether dispersion for `i u_t + Δ_Γ(A,B) u = 0` holds only on trees, or whether
some graphs with cycles (and some infinite edges) have couplings for which it holds. The paper's
introduction says compactly supported eigenfunctions "in general" exist when there is a closed path.

Answer (all proved below except where marked CONJECTURE):

* **Cycles are allowed.** Theorem 3 and Corollary 3.4: on any finite graph, cycles included, whose
  core vertices each carry at least as many leads as internal edge ends, there are self-adjoint
  scale-invariant couplings for which the full estimate
  `‖e^{itΔ}u‖_∞ ≤ C|t|^{-1/2}‖u‖_1` holds for **all** edge lengths, with C independent of the lengths.
  Explicit example: the "ρ-ring" (§6).
* **Kirchhoff with a cycle.** Full dispersion always fails when the cycle's lengths are commensurable
  (Theorem 2(a)). The estimate on the absolutely continuous part holds when all lengths are
  commensurable (Theorem 4). For a cycle carrying leads at exactly two points it fails for every
  irrational length ratio (Theorem 2(c)). So for the ring with two leads, the ac estimate holds
  **if and only if** a/b ∈ ℚ, and the full estimate never holds.
* **General couplings on stars and trees.** The relevant condition is about high energy, not zero
  energy. Each vertex S-matrix `S_v(k)` lies in `ℂ ⊕ FL¹(ℝ)` for every self-adjoint coupling, so a
  zero-energy resonance does no harm to the `t^{-1/2}` bound. A star satisfies the ac estimate for
  every coupling, and the full estimate iff `Λ_v ≥ 0` (Corollary 3.1). A tree satisfies the ac
  estimate for all lengths under a non-decoupling condition (T) on `S_v(∞) = I − 2P_v`
  (Corollary 3.3), which recovers the paper's Theorem 1.1 and the δ case. Without (T) the estimate
  can fail on a tree, even on the line: two δ′ interactions are a counterexample (Theorem 5).

## 1. Setting, conventions, imported facts

Γ has finitely many vertices V, internal edges `E_int` (lengths `ℓ_e ∈ (0,∞)`) and leads
`E_ext ≠ ∅` (`n = |E_ext|`; each lead is a copy of `[0,∞)` attached at one vertex). At a vertex v the
set of edge ends is `𝓔_v`, with `d_v = |𝓔_v|`, internal ends `I_v` and lead ends `L_v`. Every end
uses a coordinate `y ≥ 0` pointing away from v. The boundary data are
`U(v) = (u_e(v))_{e∈𝓔_v}` and `U′(v) = (∂_y u_e(v))` (outgoing derivatives).

Vertex condition (Kostrykin–Schrader): `A_v U(v) + B_v U′(v) = 0`, with `rank(A_v,B_v) = d_v` and
`A_v B_v^* = B_v A_v^*`. Equivalent form (Kuchment): `P_v U(v) = 0` and
`Q_v U′(v) = Λ_v Q_v U(v)`, where `P_v` is an orthogonal projection, `Q_v = I − P_v` and `Λ_v` is
self-adjoint on `ran Q_v`. Let `H = −Δ(A,B)`, so `e^{itΔ} = e^{-itH}`. The quadratic form is
`q[u] = Σ_e ∫|u′|² + Σ_v ⟨Λ_v Q_vU(v),Q_vU(v)⟩` (integrate by parts: on each end,
`∫(−u″)ū = ∫|u′|² + u′(0)ū(0)`). Hence `Λ_v ≥ 0 ∀v ⇒ H ≥ 0`.

* Kirchhoff: `P_v` is the projection onto `𝟙^⊥` and `Λ_v = 0`.
* δ(α_v): the same `P_v`, and `Λ_v = α_v/d_v` on `span 𝟙` (condition: continuity and `Σ u′_e = α_v u(v)`).
* Scale-invariant means `Λ_v = 0`.

**Vertex S-matrix.** Write `u = a_in e^{-iky} + a_out e^{iky}` on each end, so `U′ = ik(a_out − a_in)`.
Then `a_out = S_v(k) a_in` with

    S_v(k) = −(A_v+ikB_v)^{-1}(A_v−ikB_v) = −P_v + Σ_{μ∈σ(Λ_v)} ((k−iμ)/(k+iμ)) Π_μ ,   (1.1)

where `Π_μ` are the spectral projections of `Λ_v`. Consequences:

* `S_v(k)` is unitary for real k.
* `S_v(∞) = I − 2P_v`.
* `S_v(k) − S_v(∞) = Σ_{μ≠0} (−2iμ/(k+iμ)) Π_μ`, and `1/(k+iμ)` is the Fourier transform of an
  `L¹` exponential when μ ≠ 0. **So every entry of `S_v` lies in `ℂ ⊕ FL¹(ℝ)`** and is analytic in
  `|Im k| < min{|μ| : μ ∈ σ(Λ_v)∖0}`.
* The coupling is scale-invariant iff `S_v ≡ I − 2P_v`.

**Bonds.** Each internal edge e gives two directed bonds `b, b̄`, with e identified with `[0,ℓ_e]`
from the origin of b. A solution of `−ψ″ = k²ψ` is `ψ|_e = a_b e^{ikx} + a_{b̄} e^{ik(ℓ_e−x)}`.
Let `T(k) = diag(e^{ikℓ_b})`. Define `Σ(k)_{b′b} = [S_v(k)]_{end(b′),end(b)}` if b ends at v and b′
starts at v (0 otherwise), plus the blocks `Σ_{𝔅L}, Σ_{L𝔅}, Σ_{LL}` that involve lead ends. Then
the vertex conditions read

    a = Σ(k)T(k) a + Σ_{𝔅L}(k) c ,   lead-out = Σ_{L𝔅}(k)T(k) a + Σ_{LL}(k) c ,       (1.2)

where c is the vector of incoming lead amplitudes. Set `D(k) := det(I − Σ(k)T(k))`.

**Unitarity lemma (used repeatedly).** Suppose `(I − Σ(k)T(k))a = 0` for real k with c = 0. Then
the vertex outputs into the leads vanish. Reason: `(S_v)` is unitary, so
`‖ΣTa‖² + ‖Σ_{L𝔅}Ta‖² = ‖Ta‖² = ‖a‖²`, and `‖ΣTa‖ = ‖a‖`. So a kernel vector is the same thing as
a compactly supported solution, which is an eigenfunction if k ≠ 0.

**Imported standard facts (not reproved here; gap G1).**

* (F1) For real `k ∉ 𝒦 := {k ∈ ℝ : D(k)=0}`, the scattering solutions `ψ_j(k,·)`, j = 1..n, exist
  and are unique: `−ψ″ = k²ψ`, the vertex conditions hold, and on lead i,
  `ψ_j = δ_ij e^{-ikx} + S_ij(k)e^{ikx}`. They are given by (1.2) with `c = e_j`. `S_Γ(k)` is unitary.
* (F2) `σ_sc(H) = ∅`. The map `(Fu)_j(k) = ∫ \overline{ψ_j(k,y)} u(y) dy` (u ∈ L¹∩L²) extends to
  a partial isometry from `L²(Γ)` onto `L²((0,∞),ℂⁿ; dk/2π)`, with initial space `ran P_ac`, and
  `F e^{-itH} = e^{-itk²} F`. In short, `P_ac = (2π)^{-1}∫_0^∞ Σ_j |ψ_j⟩⟨ψ_j| dk`.
* (F3) `σ_pp(H)` consists of finitely many negative eigenvalues (eigenfunctions decay exponentially
  on the leads) and of eigenvalues `≥ 0` whose eigenfunctions are compactly supported (an L²
  solution of `−u″ = k²u` on a lead vanishes).

**Definitions.**

* **(D)**: `‖e^{-itH}u‖_∞ ≤ C|t|^{-1/2}‖u‖_1` for all `u ∈ L¹∩L²` and all t ≠ 0.
* **(D_ac)**: the same estimate for `e^{-itH}P_ac u`.

(D_ac) is the right notion once eigenvalues exist, because (D) then fails trivially (Theorem 1).

`AP_W` denotes the almost-periodic functions `Σ_λ c_λ e^{iλk}` with `Σ|c_λ| < ∞`.
`B(ℝ) = {μ̂ : μ a finite measure}` with norm `‖μ‖`. `𝒲 := AP_W ⊕ FL¹(ℝ) ⊂ B(ℝ)`.

## 2. Two general lemmas

**Lemma 1 (Fresnel).** `C_F := sup_{α<β} |∫_α^β e^{-is²} ds| < ∞`; numerically `C_F ≈ 2.379` (N1).
For t > 0, λ ∈ ℝ and R ≥ 0: `|∫_0^R e^{-itk²+iλk} dk| ≤ C_F t^{-1/2}`.

*Proof.* `−tk² + λk = −t(k−λ/2t)² + λ²/4t`. Substitute `s = √t (k−λ/2t)`. The Fresnel integrals
converge, so `x ↦ ∫_0^x e^{-is²}ds` is bounded. ∎

**Lemma 2 (dispersion from amplitude regularity).** Assume that for every j and every edge e there
are `α_{je}, β_{je} ∈ B(ℝ)` with `ψ_j(k,x) = α_{je}(k)e^{ikx} + β_{je}(k)e^{-ikx}` on e for k > 0
(k ∉ 𝒦), and `M := max_e Σ_j (‖α_{je}‖_B + ‖β_{je}‖_B)² < ∞`. Then (D_ac) holds with
`C = C_F M/2π`.

*Proof.* Let `E_R = 1_{[0,R²]}(H)`. By (F2), for `u ∈ L¹∩L²`,
`e^{-itH}E_R P_ac u(x) = ∫ K_R(x,y)u(y)dy`, where

    K_R(x,y) = (2π)^{-1} Σ_j ∫_0^R e^{-itk²} ψ_j(k,x) \overline{ψ_j(k,y)} dk.

Fubini applies because `|ψ_j| ≤ ‖α‖_B + ‖β‖_B` is bounded. Expand the product: every term has the
form `ν̂(k) e^{ikσ}` with `‖ν‖ ≤` (product of the B-norms), because
`\overline{μ̂(k)} = (\bar μ ∘ (−·))^∧(k)` for real k and `B·B ⊂ B`. Fubini on `[0,R] × ν` and
Lemma 1 give `|K_R| ≤ C_F t^{-1/2}(2π)^{-1} Σ_j(…)(…)`, and Cauchy–Schwarz gives
`|K_R| ≤ C_F M t^{-1/2}/2π`. Now `E_R P_ac u → P_ac u` in L², so a subsequence converges a.e. and
the bound passes to the limit. ∎

**Lemma 3 (quasimode obstruction).** If (D_ac) holds with constant C, then for all
`u ∈ D(H)∩L¹` and all λ ∈ ℝ:

    ‖P_ac u‖_2^5 ≤ 8 C² ‖(H−λ)u‖_2 ‖u‖_1^4.                                    (2.1)

The same holds for (D) with `P_ac` replaced by I.

*Proof.* Let `f(t) = ⟨e^{-it(H−λ)}P_ac u, P_ac u⟩`. Then `|f(t)| ≤ C t^{-1/2}‖u‖_1²`. Also
`|f(t) − ‖P_ac u‖²| ≤ t‖(H−λ)u‖‖P_ac u‖`, since `P_ac` commutes with H. Put a = `‖P_ac u‖`,
E = `‖(H−λ)u‖` and `t = a/2E`. Then `a²/2 ≤ C(2E/a)^{1/2}‖u‖_1²`. ∎

So a sequence `u_n` with `‖P_ac u_n‖ ≥ c > 0`, `sup‖u_n‖_1 < ∞` and `‖(H−λ_n)u_n‖ → 0` rules out (D_ac).

## 3. Theorem 1 (eigenvalues)

(a) If `σ_pp(H) ≠ ∅` then (D) fails.
(b) If (D_ac) holds, then (D) ⇔ `σ_pp(H) = ∅`.

*Proof.* Let φ be an eigenfunction. It lies in `L¹∩L^∞` by (F3), and
`‖e^{-itH}φ‖_∞ = ‖φ‖_∞ > 0` while `C|t|^{-1/2}‖φ‖_1 → 0`. For (b): if `σ_pp = ∅` then `P_ac = I`
by (F2). ∎

**Remark (the lasso).** Take a loop of length L at a vertex that also carries one lead, with
Kirchhoff conditions.

* Odd functions `u(s) = −u(L−s)` on the loop, extended by 0 to the lead, form a reducing subspace.
  On it, H is unitarily equivalent (via `u ↦ √2 u|_{[0,L/2]}`) to the Dirichlet Laplacian on
  `[0,L/2]`, so it has pure point spectrum `(2πN/L)²`.
* The even part has no eigenvalue. An eigenfunction would vanish on the lead, so `u(0) = 0`; by
  Kirchhoff and evenness `2u′(0) = 0`, so `u ≡ 0`. Hence `P_pp = P_odd`.
* At `t_0 = L²/2π`, `e^{-it_0 H}P_odd = P_odd`, which is not bounded `L¹ → L^∞`. Together with
  Theorem 4 (so `e^{-it_0H}P_ac` is bounded), `e^{-it_0H}` itself is not bounded `L¹ → L^∞`.

So with infinitely many embedded eigenvalues, the full propagator is not even bounded `L¹ → L^∞` at
those times.

## 4. Theorem 2 (Kirchhoff and δ couplings on graphs with cycles: obstructions)

**(a) Embedded eigenvalues.** Let C be a simple cycle in Γ with edges `e_1,…,e_m` (m = 1 allowed: a
loop) whose lengths are integer multiples of some `ℓ_0`. Take Kirchhoff or δ couplings of any
strengths. Then H has the infinitely many eigenvalues `(2πN/ℓ_0)²`, N ≥ 1, with eigenfunctions
supported on C. So (D) fails.

*Proof.* Set `k = 2πN/ℓ_0`; then `kℓ_{e_j} = π n_j` with every `n_j` even. Put `u = c_j sin(kx)` on
`e_j` (x from the j-th vertex of C), and u = 0 elsewhere. All vertex values are 0, so continuity
holds and the δ terms vanish. At the vertex between `e_j` and `e_{j+1}`, Kirchhoff requires
`−c_j k(−1)^{n_j} + c_{j+1}k = 0`, i.e. `c_{j+1} = c_j`. This closes around C. ∎

**(b) Core quasimodes.** Let K be the compact core: Γ with the leads deleted, keeping the same
δ(α_v) conditions (Kirchhoff: α = 0) on the remaining ends. Let `V_L` be the set of vertices
carrying leads and `H_K` the self-adjoint operator on `L²(K)`. For `μ ∈ σ(H_K)` let

    𝔈_μ = ker(H_K−μ) ⊖ {φ ∈ ker(H_K−μ) : φ|_{V_L} = 0},
    ε(μ) = min{ max_{v∈V_L}|φ(v)| : φ ∈ 𝔈_μ, ‖φ‖_{L²(K)} = 1 }   (+∞ if 𝔈_μ = 0).

**If `liminf_{μ→∞} μ^{1/3} ε(μ) = 0`, then (D_ac) fails, and so does (D).**

*Proof.*

1. Choose `μ_n → ∞` and unit vectors `φ_n ∈ 𝔈_{μ_n}` such that `ε_n := max_{V_L}|φ_n(v)|`
   satisfies `μ_n^{1/3}ε_n → 0`. Then `ε_n > 0`: a φ in `𝔈_μ` vanishing on `V_L` is orthogonal to
   itself. Let `k_n = √μ_n` and `R_n = 1/ε_n`. Fix `χ ∈ C_c^∞([0,2))` with χ = 1 on [0,1].
2. Define `u_n = φ_n` on K and `u_n(y) = φ_n(v)cos(k_n y)χ(y/R_n)` on each lead at v.
   * Continuity holds at v.
   * The lead derivative at y = 0 is 0, and `φ_n` already satisfies
     `Σ_{int} φ′ = α_v φ_n(v)`. So `u_n ∈ D(H)`.
3. Bounds:
   * `(H−μ_n)u_n` vanishes on K. On a lead it equals `φ_n(v)[2k sin(ky)χ′/R − cos(ky)χ″/R²]`.
     Hence `‖(H−μ_n)u_n‖ ≤ n C_χ(k_nε_n^{3/2} + ε_n³) → 0`, because `k_nε_n^{3/2} = (μ_n^{1/3}ε_n)^{3/2}`.
   * `‖u_n‖_1 ≤ |K|^{1/2} + 2n` and `‖u_n‖_2 ≥ 1`.
4. P_pp part. By (F3), an eigenfunction for an eigenvalue ≥ 0 is compactly supported and vanishes
   on the leads. Its restriction to K is an `H_K`-eigenfunction vanishing on `V_L`, so it is
   orthogonal to `φ_n`: for a different eigenvalue by orthogonality of eigenspaces, for the same
   one by the definition of `𝔈`. For the finitely many negative eigenvalues `λ_m`,
   `|⟨u_n,ψ_m⟩| ≤ ‖(H−μ_n)u_n‖/|λ_m−μ_n| → 0`. Hence `‖P_ac u_n‖ ≥ 1 − o(1)`.
5. Lemma 3 with `λ = μ_n` gives a contradiction. ∎

**(c) Corollary: cycles with leads at two points.** Let K be a single cycle of length L. Leads (any
number) are attached only at two points `p_1, p_2`, which split the cycle into arcs a and
b = L − a. Take Kirchhoff couplings.

* (i) If `a/b ∉ ℚ`: H has no eigenvalues, so `P_ac = I`, and **(D_ac) = (D) fails**.
* (ii) If `a/b ∈ ℚ`: (D) fails (part (a)) but **(D_ac) holds** (Theorem 4).

*Proof of (i).*

1. `H_K` is the Laplacian on `ℝ/Lℤ` (Kirchhoff at a degree-2 vertex is invisible). Its eigenspace
   for `μ_N = (2πN/L)²` is spanned by `sin(2πNs/L)` and `cos(2πNs/L)`, with `p_1` at s = 0 and
   `p_2` at s = a.
2. No nonzero element vanishes at both points when a/L is irrational, so `𝔈_{μ_N} = ker`.
3. Take `φ = √(2/L) sin(2πNs/L)`. Then `ε(μ_N) ≤ √(2/L)|sin(2πNa/L)| ≤ √(2/L)·2π‖Na/L‖`.
   Dirichlet's theorem gives `‖Na/L‖ < 1/N` for infinitely many N, so
   `μ_N^{1/3}ε(μ_N) = O(N^{-1/3}) → 0`.
4. There are no eigenvalues: H ≥ 0; an eigenfunction for an eigenvalue ≥ 0 vanishes at `p_1` and
   `p_2` and restricts to the circle. ∎

So **for the two-point ring, (D_ac) ⇔ a/b ∈ ℚ, and (D) never holds.** The δ case works the same way
at irrational ratios. Use the same cycle-sine. At `p_2` give the lead tails the derivative
`α φ(p_2)`, which is of size O(ε); the tail is `(εcos ky + (αε/k)sin ky)χ`. The residual estimate is
unchanged.

**(d) Corollary: cycles with leads at m points.** Let K be a cycle and let leads attach at m ≥ 2
points with positions `s_j`. Then (D_ac) fails for a **dense G_δ set of lengths**. Reason: the set
`{x : liminf_N N^{2/3} max_j ‖N x_j‖ = 0, x_1 ∉ ℚ}` is a countable intersection of open dense sets,
since it contains all rational x. On it, `φ = sin(2πNs/L)` gives `μ^{1/3}ε → 0`. For a.e. length
vector with m ≥ 3 this simple construction does **not** apply (Borel–Cantelli:
`Σ_N N^{-2(m−1)/3} < ∞` already for m = 3).

## 5. Theorem 3 (general self-adjoint couplings: a high-energy criterion, any topology)

**Hypothesis (H∞):** `inf_{k∈ℝ} |det(I − Σ(∞)T(k))| > 0`, where `Σ(∞)` is built from
`S_v(∞) = I − 2P_v`.

**Theorem 3.** Assume (H∞). Then:

* (i) `σ_pp(H)` is finite with finite multiplicities.
* (ii) Every amplitude `a_b(k)`, `e^{ikℓ_b}a_b(k)` and `S_ij(k)` is the restriction of a function in
  `𝒲` that is real-analytic on ℝ.
* (iii) (D_ac) holds.
* (iv) (D) ⇔ `σ_pp = ∅`.

*Proof.*

1. **Algebra.** `𝒲` is a Banach algebra, `FL¹` is an ideal, and `π: a + ĝ ↦ a` is a homomorphism
   (`AP_W ∩ FL¹ = 0`).
2. **Inverse of the AP part.** If `a ∈ AP_W` has finitely many frequencies and `inf_ℝ|a| > 0`, then
   `a^{-1} ∈ AP_W`. Write the frequencies over a ℤ-basis `ω_1..ω_r`, so `a(k) = P(e^{ikω})` with P a
   Laurent polynomial on `T^r`. The line is dense in `T^r`, so `|P| ≥ c` on `T^r`. Then `1/P` is
   real-analytic on `T^r`, its Fourier coefficients are summable, and restricting to the line keeps
   the sum finite.
3. **Determinant.** By (1.1), the entries of `Σ(k) − Σ(∞)` lie in `FL¹` and `T ∈ AP_W`. Hence
   `D ∈ 𝒲` and `π(D) = D_∞(k) := det(I − Σ(∞)T(k))`.
4. **Real zeros.** By Riemann–Lebesgue, `|D| ≥ c/2` for `|k| ≥ K_0`. D is real-analytic on ℝ (the
   poles of `S_v` are at `−iμ ∉ ℝ`), so its real zeros 𝒦 are finite.
5. **(i).** The unitarity lemma shows that embedded eigenvalues `k² > 0` require `k ∈ 𝒦`, so there
   are finitely many. Negative eigenvalues are finitely many and all multiplicities are finite
   (standard).
6. **No real poles (Lemma 4).** The amplitudes are `N/D` with N, D analytic in a strip, so they
   are meromorphic. Suppose one has a pole of order p ≥ 1 at a real `k_*`.
   * `S_Γ` is unitary on `ℝ∖𝒦`, so it is bounded and regular at `k_*`. Hence
     `Φ := lim (k−k_*)^p ψ_j(k)` vanishes on the leads, is nonzero, and satisfies the vertex
     conditions and `−Φ″ = k_*²Φ`: it is a compactly supported eigenfunction (the case `k_* = 0`
     is allowed).
   * Green's identity on the compact support, with the Lagrangian property of `{(U,U′)}` for the
     k-independent `(A,B)`, gives `(k²−k_*²)∫ψ_j(k)\bar Φ = 0` for real k ≠ `k_*`. So the
     meromorphic function `f(k) = ∫ψ_j(k)\barΦ` is ≡ 0.
   * But `(k−k_*)^p f(k) → ‖Φ‖² ≠ 0`, a contradiction.
   So the amplitudes are real-analytic on ℝ.
7. **(ii).** Write `D = D_∞(1+ĝ_1)` with `ĝ_1 = D_∞^{-1}(D−D_∞) ∈ FL¹`. Choose `K ≥ K_0` with
   `|ĝ_1| < 1/2` on `|k| ≥ K`, and `χ_K ∈ C_c^∞` equal to 1 on `[−K,K]`. Then
   `F = 1 + (1−χ_K)ĝ_1 ∈ ℂ⊕FL¹` satisfies `|F| ≥ 1/2`, so `F^{-1} ∈ ℂ⊕FL¹` by Wiener's lemma.
   For an amplitude α = N/D:
   * `(1−χ_{K+1})α = (1−χ_{K+1}) N D_∞^{-1} F^{-1} ∈ 𝒲`;
   * `χ_{K+1}α ∈ C_c^∞ ⊂ FL¹`.
8. **(iii).** Lemma 2, applied with `ψ_j|_e = a_b e^{ikx} + (e^{ikℓ_e}a_{b̄})e^{-ikx}` and with
   `δ_ij` and `S_ij` on the leads.
9. **(iv).** Theorem 1(b). ∎

**Torus form.** Let `(N∞)`: `det(I − Σ(∞)𝔇(θ)) ≠ 0` for all `θ ∈ T^{E_int}`, where
`𝔇(θ) = diag(e^{iθ_{e(b)}})`. Then (N∞) ⇒ (H∞) for **all** lengths. When the lengths are
rationally independent, (N∞) ⇔ (H∞) (Kronecker). By the unitarity lemma, (N∞) says that the
scale-invariant graph `Γ_∞` (couplings `P_vU = 0`, `Q_vU′ = 0`) has no compactly supported
eigenfunction at positive energy for **any** choice of edge lengths.

**Corollary 3.1 (star graphs, every coupling).** With `E_int = ∅` we have D ≡ 1. So **(D_ac) holds
for every self-adjoint coupling.** Moreover (D) ⇔ `Λ_v ≥ 0`.

*Proof.* An eigenfunction is `c e^{-κx}` on the leads, which forces `c ∈ ran Q` and `Λc = −κc`.
Embedded and zero eigenvalues are impossible. ∎

A zero-energy resonance (for example Kirchhoff's constant function) plays no role in the
`t^{-1/2}` estimate. The behaviour at k = 0 matters only for the weighted `t^{-3/2}` decay, which is
not the question here.

**Corollary 3.3 (trees).** Let the core be a tree. Assume condition **(T)**: for every vertex v and
every internal end e at v, the unit vector `e ∉ ran P_v` and `e ∉ ker P_v` (no internal end is
asymptotically decoupled). Then:

* (N∞) holds, so (D_ac) holds for all lengths;
* H has no eigenvalue ≥ 0;
* (D) ⇔ H ≥ 0, which holds for instance when all `Λ_v ≥ 0`.

*Proof.* Peel off leaves of the core. At a core leaf, the boundary data are supported on its single
internal end e: `U = u_e e` and `U′ = u′_e e`.
* `P_vU = 0` and `e ∉ ker P` give `u_e = 0`.
* Then `QU′ = ΛQU = 0`, and `Qe ≠ 0` (because `e ∉ ran P`) gives `u′_e = 0`.
* ODE uniqueness gives `u ≡ 0` on e. Iterate. The same argument works at finite k, which excludes
  eigenvalues ≥ 0. ∎

Examples satisfying (T), with every core vertex of degree ≥ 2 (every core leaf carries a lead):
Kirchhoff, δ(α) for any α (for negative α only (D_ac) holds), and δ′_s (`P = 𝟙𝟙^T/d`). This
recovers the paper's Theorem 1.1 (Kirchhoff trees) without the strip estimate of its
Proposition 3.2.

**Corollary 3.4 (cycles allowed).** Suppose `‖S_{v,II}(∞)‖ < 1` at every core vertex, where II is
the internal-internal block. Then `‖Σ(∞)𝔇(θ)‖ ≤ ρ := max_v‖S_{v,II}(∞)‖ < 1`, so (N∞) holds and
(D_ac) holds for every topology and all lengths.

* `‖S_{v,II}(∞)‖ < 1 ⇔ ran P_v ∩ ℂ^{I_v} = 0 = ker P_v ∩ ℂ^{I_v}`. Indeed `S_II = I − 2P_II`, and
  `P_II x ∈ {0, x}` iff `x ∈ ker P` or `x ∈ ran P`. This forces `|I_v| ≤ rank P_v ≤ |L_v|`, and
  generic projections with `|I_v| ≤ |L_v|` satisfy it.
* For scale-invariant couplings H ≥ 0 and there are no eigenvalues. A zero mode would be piecewise
  constant, giving a kernel vector at θ = 0. So **(D) holds**.
* **Walk expansion:** `(I−Σ𝔇(θ))^{-1} = Σ_n (Σ𝔇(θ))^n`. Each entry of `(Σ𝔇)^n` has at most
  `binom(n+|E|−1, |E|−1)` Fourier modes and sup norm ≤ ρⁿ. So its `A(T^E)` norm is at most
  `binom(n+|E|−1,|E|−1)^{1/2}ρⁿ`, which is summable.
* Restricting to the line `θ = kℓ` does not increase the Wiener norm, so **the dispersion constant
  does not depend on the edge lengths**. This is the "walks" representation the paper suggests,
  now convergent.

**Kirchhoff-type couplings always fail Corollary 3.4 on a cycle.** For permutation-invariant
couplings, `S_{v,II}(∞)` has eigenvalue ±1 as soon as `|I_v| ≥ 2`. Kirchhoff with a cycle always
has θ = 0 in the zero set of (N∞) (Theorem 2(a) with even `n_j`).

## 6. The ρ-ring (an explicit graph with a cycle where full dispersion holds)

Take two vertices `v_1, v_2`, joined by arcs of lengths a and b, each vertex carrying 2 leads. In
the end order (arc 1, arc 2, lead, lead) at each vertex use

    S_v = [[ρσ_x, τI],[τI, −ρσ_x]],  σ_x = [[0,1],[1,0]],  0 < ρ < 1,  τ = √(1−ρ²),
    i.e.  A_v = P := (I − S_v)/2,   B_v = I − P.

Checks:

* `S_v` is real symmetric with `S_v² = I`, so P is a projection, `AB^* = 0` and `rank(A,B) = 4`
  (N4 confirms numerically).
* The coupling is irreducible: a wave arriving along arc 1 goes into arc 2 with amplitude ρ, so it
  genuinely circulates and interferes around the cycle.
* `‖S_II‖ = ρ`.

By Corollary 3.4, **for all a, b > 0, (D) holds** with a constant depending only on ρ.

Numerics (N4, ρ = 1/√2, a = 1, b = √2):
* `‖S^*S − I‖ ≤ 2·10⁻¹⁵`;
* `min_{k∈[0,50]} |det(I−U(k))| = 0.25`;
* Wiener norms on T² of the S-matrix entries ≤ 1.414.

## 7. Theorem 4 (scale-invariant couplings, commensurable lengths ⇒ (D_ac))

Assume every `S_v` is scale-invariant and every `ℓ_e ∈ ℓ_0ℕ`. Then (D_ac) holds, and (D) ⇔ there
are no eigenvalues. In particular **Kirchhoff on any graph whose lengths are all commensurable
satisfies (D_ac)**, while (D) fails as soon as there is a cycle.

*Proof.*

1. With `z = e^{ikℓ_0}`, all amplitudes are rational functions `R(z)` with denominator
   `det(I − Σ diag(z^{n_e}))`. This denominator equals 1 at z = 0, so it is not identically 0.
2. Lemma 4 (step 6 of Theorem 3, which uses only that `(A,B)` does not depend on k) rules out
   poles at real k, i.e. on `|z| = 1`.
3. So R is analytic on an annulus around `|z| = 1`. Its Laurent coefficients decay geometrically,
   hence `α(k) = Σ c_N e^{iNkℓ_0}` with `Σ|c_N| < ∞`.
4. Apply Lemma 2. ∎

Theorem 2(c) shows that commensurability cannot be dropped: an arbitrarily small irrational
perturbation of the lengths destroys (D_ac). The embedded eigenvalues turn into resonances of
vanishing width (N2/N6).

## 8. Theorem 5 (a tree, indeed the line, where (D_ac) fails: double δ′)

On ℝ put δ′ interactions of strength β ≠ 0 at 0 and at ℓ > 0: `u′` is continuous and
`u(p+) − u(p−) = βu′(p)`. Then **(D_ac) fails, and so does (D).**

Here (T) fails, since `S_v(∞) = I` (asymptotic Neumann decoupling), and
`det(I − Σ(∞)T) = 1 − e^{2ikℓ}`.

*Proof.*

1. **Cavity mode.** Let `u_n` be the L²-normalised real eigenfunctions of the Robin problem
   `−u″ = k²u` on (0,ℓ), with `u(0) = βu′(0)` and `u(ℓ) = −βu′(ℓ)`, and eigenvalues `k_n² → ∞`.
   Then `|u_n′(0)|, |u_n′(ℓ)| ≤ C/|β|`.
2. **Lead tails.** Add `w = (u_n′(0)/k)sin(kx)χ(|x|/R)` on x < 0, and the analogous tail on x > ℓ.
   These give exactly the δ′ conditions: the derivative matches and the jump equals
   `u(0) = βu′(0)`.
3. **Bounds with R = k_n.**
   * `‖(H−k_n²)u‖ = O(k_n^{-1/2})`.
   * `‖u‖_1 ≤ ℓ^{1/2} + 4C/|β|` and `‖u‖_2 ≥ 1`.
4. **P_pp part.** There are no eigenvalues ≥ 0: a compactly supported eigenfunction has
   `u(0±) = u′(0±) = 0`. There are finitely many negative ones, so `‖P_pp u_n‖ → 0` as in
   Theorem 2(b).
5. Lemma 3 gives the contradiction. ∎

Numerics (N5): the resonance widths are `−2Im(k²) ≈ 4/(β²kℓ) → 0`, which is high-energy trapping.
A single δ′ is a star graph, so (D_ac) holds for it (Corollary 3.1).

## 9. Conjectures (numerics, labelled; not proved)

Let `Γ_m` be a Kirchhoff cycle with one lead at each of m points. The Fermi golden rule gives the
resonance width
`Γ ≈ 2k Σ_{v∈V_L}|φ(v)|² = 2k(m − |Σ_j e^{2iks_j}|)/L` at `k = 2πN/L`. N6 matches the exact widths
to 3–4 digits.

* m = 2: the minimal widths tend to 0 for golden and random ratios (≈7·10⁻⁴ at k ≈ 3100, golden).
  This is consistent with Theorem 2(c).
* m = 3, random lengths: the minimal width fluctuates (0.19 at k ≈ 700, then 1–100).
* m = 4: the minimal widths grow (≈ 10² to 10³).

Heuristic: by Khintchine, a.e. lengths give `min Γ ~ k^{1−2/(m−1)}` up to logarithms. That tends to
0 slowly for m = 3 and to ∞ for m ≥ 4.

* **CONJECTURE A.** For Kirchhoff `Γ_m` with m ≥ 4 and a.e. lengths, (D) holds. If true, Kirchhoff
  graphs with cycles can disperse.
* **CONJECTURE A′.** For m = 3 and a.e. lengths, (D) fails.
* **CONJECTURE B (resonance-width criterion).** For scale-invariant couplings, (D_ac) ⇔
  `liminf` of the resonance widths `−2Im(k_r²)` over non-real resonances is > 0. Theorem 2(b)
  proves the "⇒" direction only under the stronger smallness `ε = o(k^{-2/3})`, which corresponds
  to widths `o(k^{-1/3})`.

## 10. Gaps and limits

* G1: (F1)–(F3) are standard spectral and scattering facts for finite quantum graphs with leads.
  They are imported, not reproved; the normalisation `1/2π` affects only the constant.
* G2: Wiener's lemma (for `ℂ⊕L¹(ℝ)` and on finite tori) is standard.
* G3: There is no converse to Theorem 3/(H∞). Between the obstruction (Theorem 2(b),
  `ε = o(μ^{-1/3})`) and the sufficient conditions (Theorems 3 and 4) lie open cases: Kirchhoff
  cycles with m ≥ 3 lead points at a.e. lengths (Conjectures A, A′), and non-scale-invariant
  couplings with commensurable lengths.
* G4: Theorem 4 covers scale-invariant couplings only. For δ couplings with commensurable lengths,
  (D_ac) is open: (H∞) fails, and Robin corrections of size 1/k may create resonances of vanishing
  width.
* G5: No literature check was made. Parts (for example Corollary 3.1 on stars) may overlap later
  published work.

## Handoff

* **Goal:** settle §5 of 1103.0429.
* **Result:** the question is answered (cycles are allowed: Corollary 3.4 and §6; Theorem 4 for
  ac Kirchhoff), plus a sharp dichotomy for the two-point Kirchhoff ring, a star criterion for all
  couplings, a tree criterion (T), and a tree counterexample (double δ′).
* **Failed attempt:** the first quasimode used two different wave numbers on the two arcs. It has
  `O(1)` energy error for badly approximable ratios, so it decides only non-badly-approximable
  ratios. It is superseded by the single cycle-sine with small vertex values (Theorem 2(b)).
* **Evidence:** `numerics.py`, `numerics.log` in this folder.
* **Next tests:**
  * a direct time-domain computation of `sup|K_t|·t^{1/2}` for `Γ_4` at random lengths
    (Conjecture A);
  * a proof of Conjecture B's "⇐" direction via resonance expansion.

## Corrections still to be made
F-1: threshold k = 0 argument for the ρ-ring (zero mode constant on arcs ⇒ τc = 0). F-2: lead-tail residual kε^{3/2} + ε^{5/2}.
F-3: cutoff χ_K with supp ⊂ (−K−½, K+½), values in [0,1]. F-4: Theorem 2(d) dense G_δ wording (Baire). Mention ρ = 0 splits the ring
into two lines, and state the non-splitting criterion for ρ > 0.
