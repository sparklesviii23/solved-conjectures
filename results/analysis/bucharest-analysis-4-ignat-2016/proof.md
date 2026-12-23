# ANALYSIS-4 — Oleinik-type estimates for the Ignat–Ignat nonlocal Burgers model

Source: L. I. Ignat, T. I. Ignat, *Long-time behavior for a nonlocal convection diffusion
equation*, arXiv:1609.03800v2, local text `papers/1609.03800.txt`. The problem is the remark on
lines 143–147: "One of the central properties in the analysis of Burgers' equation is the
so-called Oleinik's estimate u_x ≤ 1/t. In the nonlocal setting there are few results in this
direction under the assumption that the convection is local (|u|^{q−1}u)_x, q ∈ (1,2], see
[13, 3]. The existence of similar estimates, in local or nonlocal form, for the models where the
convection is nonlocal is, as far the authors know, an open problem." References [13]
(Laurençot, radiating gas) and [3] (Cazacu–Ignat–Pazoto) treat nonlocal diffusion with *local*
convection. Here the convection is nonlocal as well. No literature search was done.

**Status: settled for a stated kernel class, partial in general.**
For the classical form the answer is no (Theorem 2). Three corrected forms hold: one for
one-sided Lipschitz data (Theorem 4), one for general data (Theorem 5) and one for the
mollified solution (Corollary 6). Theorems 4–6 need the sign/structure hypotheses (H1)–(H2).
These hold for the paper's model kernels K = e^{−|x|}/2, G = ±κK′. For sign-changing G the
positive part is open.

---

## 0. Setting, notation, facts used from the paper

Equation (1.3) of the paper, with f(u) = u² and ∫G = 0:

  u_t = K∗u − u + ¼ G∗(u²) + ½ (G∗u) u,  u(0) = φ.                      (E)

**(S)** K ∈ L¹(ℝ), K ≥ 0, K even, ∫K = 1; G ∈ L¹(ℝ) odd; |G| ≤ C_GK K (so ‖G‖₁ ≤ C_GK).
Admissible data: φ ∈ L¹ ∩ L^∞ with m := ‖φ‖_∞ < 1/C_GK.

Facts from the paper (proved there):
* (F1) Theorem 1.1: the solution is global, mass-conserving, ‖u(t)‖_∞ ≤ m, ‖u(t)‖₁ ≤ ‖φ‖₁.
* (F2) Theorem 2.1: comparison. If u₀ ≤ v₀ are admissible, then u(t) ≤ v(t).

Write (E) as a family of scalar ODEs in t, one for each x:

  u_t = −a u + F,  a := 1 − ½ G∗u,  F := K∗u + ¼ G∗(u²).                (E′)

Since |G∗u| ≤ ‖G‖₁ m < 1, we get a(t,x) ∈ [a₀, a₁] with

  a₀ := 1 − ½‖G‖₁ m > ½,  a₁ := 1 + ½‖G‖₁ m < 3/2.

Translation moduli: ω_K(h) := ‖K(·+h) − K‖₁ and ω_G(h) likewise. Both tend to 0 as h → 0.
Then, uniformly in t,

  |a(t,x+h) − a(t,x)| ≤ ω_a(h) := ½ m ω_G(h),
  |F(t,x+h) − F(t,x)| ≤ ω_F(h) := m ω_K(h) + ¼ m² ω_G(h),  ‖F‖_∞ ≤ m + ¼‖G‖₁m².

Put A(t,x) = ∫₀ᵗ a(s,x) ds and Φ(t,x) = e^{−A(t,x)} ∈ [e^{−a₁t}, e^{−a₀t}].

**Lemma 0 (pointwise representative and decomposition).** Fix any representative of φ and set

  ũ(t,x) := Φ(t,x) φ(x) + R(t,x),  R(t,x) := ∫₀ᵗ e^{−(A(t,x)−A(s,x))} F(s,x) ds.

Then ũ(t) = u(t) a.e. for every t. Moreover R(t,·) is continuous and, for all t, x, h,

  |R(t,x+h) − R(t,x)| ≤ ω_F(h)/a₀ + ‖F‖_∞ ω_a(h)/a₀²,
  |Φ(t,x+h) − Φ(t,x)| ≤ t e^{−a₀t} ω_a(h) ≤ ω_a(h)/(e a₀).

Hence, with ρ(h) := m ω_a(h)/(e a₀) + ω_F(h)/a₀ + ‖F‖_∞ ω_a(h)/a₀² (it depends only on
m, K and G, and ρ(0+) = 0):

  | ũ(t,x+h) − ũ(t,x) − Φ(t,x+h)(φ(x+h) − φ(x)) | ≤ ρ(h)  for all t ≥ 0, x, h.   (D)

*Proof.* The coefficients a and F are fixed functions built from u. They lie in C([0,T]; C_b)
because u ∈ C([0,T]; L^∞) and the convolutions have L¹ kernels. ũ satisfies
ũ(t) = φ + ∫₀ᵗ(−aũ + F) ds pointwise, and ũ ∈ C([0,T]; L^∞). The mild solution u satisfies the
same linear Volterra equation in L^∞. The difference z obeys ‖z(t)‖_∞ ≤ a₁∫₀ᵗ‖z‖_∞, so z = 0
by Gronwall. The moduli follow from |e^{−α} − e^{−β}| ≤ e^{−min(α,β)}|α − β| and
A(t,x) − A(s,x) ≥ a₀(t − s). For (D), split
Φφ(x+h) − Φφ(x) = Φ(x+h)(φ(x+h) − φ(x)) + φ(x)(Φ(x+h) − Φ(x)). ∎

From here on u denotes ũ.

---

## 1. Negative results: the classical Oleinik estimate fails

**Theorem 1 (exact jump transport).** Assume (S) and let φ be admissible. Suppose φ has
essential one-sided limits φ(x₀±) at x₀, with jump J = φ(x₀+) − φ(x₀−). Then for every t ≥ 0,
u(t,·) has one-sided limits at x₀ and

  [u](t,x₀) = J · exp( −∫₀ᵗ (1 − ½ (G∗u)(s,x₀)) ds ),

so |J| e^{−a₁t} ≤ |[u](t,x₀)| ≤ |J| e^{−a₀t}, and the jump keeps its sign. Equivalently, the
jump obeys the exact linear ODE d/dt [u] = −[u] + ½ (G∗u)(t,x₀) [u].

*Proof.* In Lemma 0, R(t,·) and Φ(t,·) are continuous, so u(t,x₀±) = Φ(t,x₀)φ(x₀±) + R(t,x₀). ∎

(The jump of ½(G∗u)u is ½(G∗u)(x₀)[u], because G∗u is continuous. The terms K∗u and G∗(u²)
have no jump. Only the local terms −u and ½(G∗u)u act on the jump.)

**Theorem 2 (no Oleinik estimate in the classical or modulus form).** Assume (S).

(a) Let φ be admissible with an upward essential jump J > 0 at x₀. Then for every t ≥ 0,

  liminf_{h↓0} ess sup_x [u(t,x+h) − u(t,x)] ≥ J e^{−A(t,x₀)} ≥ J e^{−a₁t} > 0.

So for no t₀ ≥ 0, no function F: [t₀,∞) → [0,∞) and no modulus ω with ω(0+) = 0 can the
inequality u(t,x+h) − u(t,x) ≤ ω(h)F(t) hold for a.e. x, all small h > 0 and all t ≥ t₀. In
particular ∂ₓu(t) ≤ F(t) fails in D′(ℝ) at every time. A downward jump J < 0 gives the mirror
statement for lower bounds u(t,x+h) − u(t,x) ≥ −ω(h)F(t). So the estimate fails whichever
sign of B = ∫G(z)z dz fixes the orientation of Oleinik's inequality.

(b) (Uniform failure, even for smooth data.) Fix J ∈ (0,m) and x₀. Let φ_ε ∈ C_c^∞, 0 ≤ φ_ε ≤ m,
rise by J on [x₀, x₀+ε], with ‖φ_ε‖₁ ≤ C independent of ε. Then for every t > 0,

  sup_x ∂ₓu_ε(t,x) ≥ (J e^{−a₁t} − ρ(ε))/ε → ∞ as ε → 0.

So no estimate sup_x u_x(t) ≤ F(t, ‖φ‖₁, ‖φ‖_∞) holds, the analogue of u_x ≤ 1/(Bt). Any
correct estimate for smooth data must depend on the initial one-sided Lipschitz constant M₀.
By (b), at least a time of order log(M₀)/a₁ must pass before sup u_x(t) drops below a fixed
level.

*Proof.* (a) Let δ > 0. Pick η with φ > φ(x₀+) − δ a.e. on (x₀, x₀+η) and φ < φ(x₀−) + δ a.e. on
(x₀−η, x₀). For h < η and a.e. x ∈ (x₀ − h, x₀), both x and x+h are good points, so
φ(x+h) − φ(x) ≥ J − 2δ. By (D),
u(t,x+h) − u(t,x) ≥ Φ(t,x+h)(J − 2δ) − ρ(h) on a set of positive measure. Now let h → 0,
δ → 0, and use the continuity of Φ(t,·). (b) Apply (D) with h = ε at x = x₀. Then
u_ε(t,x₀+ε) − u_ε(t,x₀) ≥ e^{−a₁t}J − ρ(ε). u_ε(t) is C¹ (Lemma 3 below), so the mean-value
theorem gives the claim. ρ depends only on m, K and G. ∎

**Mechanism.** The operator on the right side of (E) is bounded on L^∞. So (E) is an ODE in
L^∞: singularities are neither created nor smoothed. A jump is transported by d[u]/dt = −a[u]
and decays only at an exponential rate between a₀ and a₁. In local Burgers, an upward jump
becomes a rarefaction fan at once. That is where u_x ≤ 1/t comes from, and the nonlocal flux
has no such effect.

---

## 2. Positive results

### 2.1 Regular part (general kernels in BV)

**Theorem 3 (two-sided decomposition).** Assume (S) and also K, G ∈ BV(ℝ). Then
ω_K(h) ≤ |DK|(ℝ)h and ω_G(h) ≤ |DG|(ℝ)h, so ρ(h) ≤ Λh with

  Λ := m²|DG|/(2e a₀) + (m|DK| + ¼m²|DG|)/a₀ + (m + ¼‖G‖₁m²) m|DG|/(2a₀²).

For all admissible φ, all t ≥ 0, h > 0 and a.e. x:

  u(t,x+h) − u(t,x) ≤ e^{−a₀t}(φ(x+h) − φ(x))₊ + Λh,
  u(t,x+h) − u(t,x) ≥ −e^{−a₀t}(φ(x+h) − φ(x))₋ − Λh.

By Theorem 1 the factor e^{−a₀t} cannot be improved past e^{−a₁t}. Λ is uniform in t but does
not decay. Replacing m by sup_{s ≥ t/2}‖u(s)‖_∞ in the integrals gives decay at the L^∞ decay
rate. With K ∈ L^∞, Duhamel and (1.6) give a (1+t)^{−1/4} rate, which is far from 1/t. The 1/t
rate comes from §2.2.

### 2.2 The nonlocal Riccati mechanism

**Hypotheses.**
* (H1) G ≥ 0 a.e. on (0,∞). This is the Burgers orientation: B = ∫G(z)z dz > 0. The limit
  equation (1.9) is U_t + B U U_x = A U_xx, whose Oleinik bound is U_x ≤ 1/(Bt).
* (H2) H(x) := ∫_{|x|}^∞ G(s) ds satisfies 0 ≤ H ≤ C_HK K on ℝ.

Then H is even, absolutely continuous, decreasing on (0,∞), H′ = −G, ∫H = 2∫₀^∞ sG(s) ds = B, and
B ≤ C_HK. For u ∈ W^{1,1} ∩ W^{1,∞}, integration by parts gives

  G∗u = −H′∗u = −H∗u_x.                                                    (IBP)

Constants (m = ‖φ‖_∞ < 1/C_GK):

  γ := (1 − C_GK m)/C_HK > 0,  g := ‖G‖₁ m,  μ := γ − g/B.

**Model case.** K = e^{−|x|}/2 and G = −κK′ = (κ/2) sgn(x) e^{−|x|}. Then
C_GK = C_HK = B = ‖G‖₁ = κ and H = κK, so γ = (1−κm)/κ and μ = (1−2κm)/κ. μ > 0 is exactly
the paper's condition m < 1/(2C_GK) from Theorems 1.2–1.3. The paper's example G = +K′ has the
opposite orientation, with B = −1. It is covered by the reflection x ↦ −x, which maps (E) with
G to (E) with −G and turns every upper bound on u_x into a lower bound
u_x ≥ −(…)/(|B|t). The same applies to any G = −κK′ with K even, decreasing on (0,∞) and
|K′| ≤ cK. Then C_GK = κc, H = κK and C_HK = B = κ.

**Lemma 3 (C¹ regularity).** Let Y = {f ∈ BUC ∩ L¹ : f′ ∈ BUC ∩ L¹}. If φ ∈ Y is admissible,
then u ∈ C¹([0,∞); Y) and v := u_x ∈ C¹([0,∞); C₀(ℝ)).

*Proof.* The right side N(u) of (E) maps Y to Y and is locally Lipschitz. Convolution with L¹
kernels commutes with ∂ₓ and preserves BUC ∩ L¹, and Y is closed under products. Picard
iteration gives a local C¹ solution in Y, and it equals the L¹ ∩ L^∞ solution. v solves the
linear equation (V) below with coefficients bounded by (F1), so ‖v(t)‖_{L¹∩L^∞} ≤ e^{Ct}.
Hence the solution cannot blow up in Y. Finally, BUC ∩ L¹ ⊂ C₀. ∎

**Lemma 4 (derivative equation, exact).** Under (S), for φ ∈ Y admissible:

  v_t(x) = ∫ P(t,x,y)(v(y) − v(x)) dy + (G∗u)(x) v(x),
  P(t,x,y) := K(x−y) + ½ G(x−y)(u(t,x) + u(t,y)) ≥ (1 − C_GK m) K(x−y) ≥ 0.         (V)

Under (H1)–(H2), (G∗u)v = −(H∗v)v and P ≥ γH(x−y).

*Proof.* Differentiate (E):
v_t = K∗v − v + ½G∗(uv) + ½u(G∗v) + ½(G∗u)v. The first three convolution terms equal
∫P(x,y)v(y)dy. Next, ∫P(x,y)dy = 1 + ½(G∗u)(x), since ∫G = 0. Rearranging gives (V).
Positivity uses |u| ≤ m and |G| ≤ C_GK K. Then P ≥ (1−C_GK m)K ≥ (1−C_GK m)H/C_HK = γH.
The identity (G∗u)v = −(H∗v)v is (IBP). ∎

(V) is the nonlocal form of v_t + B(u v_x + v²) = A v_xx. The reaction −(H∗v)v is a nonlocal
Riccati term. It equals −Bv² when v is constant on the scale of H, and it is bounded below
when v is concentrated, because H∗v = −G∗u is bounded by g.

**Theorem 4 (nonlocal Oleinik estimate, one-sided Lipschitz data).** Assume (S), (H1) and (H2).
Let φ ∈ L¹ ∩ L^∞ with m = ‖φ‖_∞ < 1/C_GK and φ(x+h) − φ(x) ≤ M₀h for a.e. x and all h > 0,
with M₀ ≥ 0. Downward jumps are allowed.

(i) If M₀ ≤ γ, then for all t ≥ 0, h > 0 and a.e. x:

  u(t,x+h) − u(t,x) ≤ h · M₀/(1 + B M₀ t) < h/(Bt).

This is exactly Oleinik's estimate for u_t + B u u_x = A u_xx, with the same constant.

(ii) If μ > 0, then for every M₀: u(t,x+h) − u(t,x) ≤ h ψ(t), where ψ solves
ψ′ = −Bψ min(ψ, μ), ψ(0) = M₀. Explicitly, with T* := log⁺(M₀/μ)/(Bμ):

  ψ(t) = M₀ e^{−Bμt} for t ≤ T*,  ψ(t) = μ/(1 + Bμ(t − T*)) ≤ 1/(B(t − T*)) for t ≥ T*.

In particular limsup_{t→∞} t · ess sup_{x,h} (u(t,x+h) − u(t,x))/h ≤ 1/B.

The waiting time T* grows like log M₀. By Theorem 2(b), a growth of order log M₀ is
necessary, so (ii) is optimal in form. The exponential rate Bμ satisfies Bμ ≤ a₀, consistent
with Theorem 1. In the model case Bμ = 1 − 2κm < 1 − κm/2 = a₀.

*Proof.*
Step 1 (smooth data). Let φ ∈ Y and M(t) := max_x v(t,x). Since ∫v = 0 and v ∈ C₀, M(t) > 0
unless u ≡ 0, and the maximum is attained. Let x* be a maximiser and set
I := (H∗v)(t,x*). Since v ≤ M and H ≥ 0, I ≤ BM. By (IBP), I = −(G∗u)(x*) ≥ −‖G‖₁‖u‖_∞ ≥ −g.
In (V), v(y) − M ≤ 0 and P ≥ γH, so ∫P(v(y) − M)dy ≤ γ(I − BM). Hence

  v_t(t,x*) ≤ −γBM + I(γ − M) ≤ Ψ(M) := max_{I ∈ [−g, BM]} [−γBM + I(γ − M)],

  Ψ(M) = −BM²               if M ≤ γ  (take I = BM),
  Ψ(M) = −γBM + g(M − γ)    if M ≥ γ  (take I = −g).

Ψ is continuous at M = γ and locally Lipschitz.
Step 2 (Hamilton's trick). v ∈ C¹([0,∞); C₀). So M is Lipschitz, and
D⁺M(t) ≤ max{v_t(t,x*) : x* ∈ argmax v(t)}: maximisers of v(t+s) stay in a compact set and
accumulate on argmax v(t). Hence D⁺M ≤ Ψ(M).
Step 3 (comparison). If M₀ ≤ γ, then y(t) = M₀/(1 + BM₀t) ≤ γ solves y′ = Ψ(y). If μ > 0,
then Ψ(M) ≤ −BM min(M, μ): for M ≥ γ, −γBM + gM − gγ ≤ −(γB − g)M = −BμM, and for M ≤ γ,
−BM² ≤ −BM min(M, μ). The scalar comparison lemma gives M ≤ y, resp. M ≤ ψ. That lemma covers
a continuous M with D⁺M ≤ f(M), f locally Lipschitz; one perturbs to y_ε′ = f(y_ε) + ε and
argues at the first crossing.
Step 4 (general data). Let φ_ε = ρ_ε∗φ. Then φ_ε ∈ Y, ‖φ_ε‖_∞ ≤ m, and φ_ε′ ≤ M₀, because
φ_ε(x+h) − φ_ε(x) = ρ_ε∗(τ_hφ − φ) ≤ M₀h. Given the L^∞ bound m, (E) is Lipschitz in L¹ (or
use Lemma 5 below), so u_ε(t) → u(t) in L¹ and a.e. along a subsequence. The bound
u_ε(t,x+h) − u_ε(t,x) ≤ hψ(t) passes to the limit. γ and μ depend only on m. ∎

### 2.3 General data: Oleinik up to an exponentially small memory term

**Lemma 5 (L¹ contraction).** Under (S), for admissible φ, φ̃:
∫(u(t) − ũ(t))₊ ≤ ∫(φ − φ̃)₊, hence ‖u(t) − ũ(t)‖₁ ≤ ‖φ − φ̃‖₁.

*Proof.* This is the Crandall–Tartar argument. max(φ, φ̃) is admissible. By (F2), its
solution S_t max(φ, φ̃) lies above both S_tφ and S_tφ̃. By mass conservation,
∫(S_tφ − S_tφ̃)₊ = ∫(max(S_tφ, S_tφ̃) − S_tφ̃) ≤ ∫(S_t max(φ,φ̃) − S_tφ̃) = ∫(max(φ,φ̃) − φ̃). ∎

**Theorem 5 (nonlocal Oleinik estimate for all admissible data).** Assume (S), (H1), (H2),
K ∈ L^∞ and μ > 0. Let φ be admissible. Let ρ be a standard mollifier with c_ρ := ‖ρ′‖₁, and
put ω₁(ε) := ‖φ − ρ_ε∗φ‖₁. This tends to 0 as ε → 0, and ω₁(ε) ≤ ε TV(φ) when φ ∈ BV. Put
C_∞ := ‖K‖_∞(1 + C_GK m). Then for all ε ∈ (0,1], t > 0, h > 0 and a.e. x:

  u(t,x+h) − u(t,x) ≤ h ψ(t; M₀ = m c_ρ/ε) + 4m e^{−a₀t} + 2C_∞ ω₁(ε)/a₀.

Take ε = e^{−δBμt} with δ ∈ (0,1). For t > T_δ := log⁺(m c_ρ/μ)/((1−δ)Bμ) this gives

  u(t,x+h) − u(t,x) ≤ h / (B[(1−δ)t − c₁]) + 4m e^{−a₀t} + (2C_∞/a₀) ω₁(e^{−δBμt}),

with c₁ = log⁺(m c_ρ/μ)/(Bμ). For BV data the last term is ≤ C TV(φ) e^{−δBμt}. So the
estimate has the form

  sup_x [u(t,x+h) − u(t,x)] ≤ (1+o(1)) h/((1−δ)Bt) + C e^{−ct}  as t → ∞.

By Theorem 2(a), the additive term C e^{−ct} is necessary. The left side is ≥ Je^{−a₁t} as
h → 0 whenever φ has an upward jump J. So Theorem 5 is optimal in form.

*Proof.* Let u_ε be the solution with data φ_ε = ρ_ε∗φ, so |φ_ε′| ≤ m c_ρ/ε. Theorem 4(ii)
bounds u_ε(t,x+h) − u_ε(t,x) by hψ(t; mc_ρ/ε). The difference w = u − u_ε solves (2.15) of the
paper:
w_t = −a w + Q, Q := K∗w + ¼G∗((u+u_ε)w) + ½u_ε(G∗w), with the same a = 1 − ½G∗u.
Then ‖Q(s)‖_∞ ≤ (‖K‖_∞ + ‖G‖_∞ m)‖w(s)‖₁ ≤ C_∞‖φ − φ_ε‖₁, by |G| ≤ C_GK K and Lemma 5.
Duhamel per x, as in Lemma 0, gives |w(t,x) − Φ(t,x)w(0,x)| ≤ C_∞ω₁(ε)/a₀, and
|Φ w(0)| ≤ 2m e^{−a₀t}. Add the two differences. The choice of ε is direct:
ψ(t; M) ≤ 1/(B(t − T*)) with T* = (δBμt + log⁺(mc_ρ/μ))/(Bμ) = δt + c₁. ∎

**Corollary 6 (mollified Oleinik).** Under the hypotheses of Theorem 5, for every η > 0 and
t > T_δ:

  ∂ₓ(ρ_η∗u)(t,x) ≤ 1/(B[(1−δ)t − c₁]) + (c_ρ/η)(2m e^{−a₀t} + C_∞ ω₁(e^{−δBμt})/a₀).

*Proof.* Write ρ_η′∗u = ρ_η∗∂ₓu_ε + ρ_η′∗w, then use Theorem 4 for u_ε and the L^∞ bound on w
from the proof of Theorem 5. ∎

So the answer to "∂ₓu_ε ≤ C/t + C_ε e^{−ct}" is yes, with C = (1+o(1))/B, under
(H1), (H2), K ∈ L^∞ and μ > 0.

---

## 3. Answer to the open problem

| form of estimate | status | where |
|---|---|---|
| u_x ≤ C/t (pointwise or in D′), constant depending only on ‖φ‖₁, ‖φ‖_∞ | **false**, even for C_c^∞ data | Thm 2(b) |
| u(t,x+h) − u(t,x) ≤ ω(h)F(t), ω(0+) = 0, for data with jumps | **false** at every t | Thm 2(a) |
| one-sided Lipschitz data, Lip⁺φ ≤ γ: u_x ≤ M₀/(1+BM₀t) ≤ 1/(Bt) | **true**, sharp Burgers constant | Thm 4(i) |
| one-sided Lipschitz data, any M₀: u_x ≤ 1/(B(t − T*)), T* ~ log M₀ / (Bμ) | **true** (needs μ > 0); log M₀ delay necessary | Thm 4(ii), 2(b) |
| all admissible data: u(x+h) − u(x) ≤ (1+o(1))h/((1−δ)Bt) + Ce^{−ct} | **true**; the e^{−ct} term is necessary | Thm 5, 2(a) |
| mollified: ∂ₓ(ρ_η∗u) ≤ (1+o(1))/((1−δ)Bt) + C_η e^{−ct} | **true** | Cor 6 |
| two-sided: \|Δ_h u − Φ Δ_hφ\| ≤ Λh (K, G ∈ BV) | **true**, no orientation needed, no 1/t decay | Thm 3 |

Quantifiers. Theorems 4–6 hold for all t > 0 (resp. t > T_δ), all h > 0 and a.e. x, for every
admissible φ meeting the stated one-sided bound. Theorem 2 needs only one datum with one jump.

## 4. Gaps and open sub-questions

1. **Sign-changing G.** (H1)–(H2) are used to write G∗u = −H∗u_x with H ≥ 0 dominated by K.
   For odd G that changes sign on (0,∞), H changes sign and the maximum-point argument fails.
   Open.
2. **μ ≤ 0.** For m with γ > 0 ≥ μ, Theorem 4(i) still holds for M₀ ≤ γ. For larger M₀ the
   exponential phase is not proved. μ > 0 is the paper's own condition m < 1/(2C_GK) in the
   model case. In general it reads (1 − C_GK m)/C_HK > ‖G‖₁m/B.
3. **Optimality of 1/B.** The constant matches local Burgers. Its asymptotic sharpness here is
   not proved; it would need derivative-level convergence to the Burgers profile, which
   Theorem 1.3 does not give.
4. **δ in Theorem 5.** The constant is 1/((1−δ)B) for any δ ∈ (0,1). The exponentially small
   term then has rate min(a₀, δBμ). Whether δ = 0 works with some e^{−ct} term is not settled.
5. **Facts imported from the paper.** (F1) and (F2) are used as proved there (Thm 1.1,
   Thm 2.1). Theorem 2.1 requires strict ‖·‖_∞ < 1/C_GK, which holds for admissible data.
6. Hamilton's trick and the comparison lemma are standard. They are stated, not reproved line
   by line.

## 5. Numerical evidence

See `oleinik_numerics.py` (replay command below) and `results.json`, `run.log`. Model:
K = e^{−|x|}/2, G = −κK′, periodic box [−200, 200), N = 2¹⁶ (dx ≈ 0.0061), FFT Riemann-sum
convolutions, RK4. These are checks, not certificates.

* **Identity (V) and (IBP)** (`identity_check.py`, smooth datum, κ = 1). The residual of
  v_t − [∫P(v(y)−v(x))dy − (H∗v)v] is 4.8e−6 against max|v_t| = 0.44. The residual of
  G∗u + H∗v is 8.8e−6. Both are at discretisation level.
* **Theorem 1, exact jump formula** (`jump_check.py`, `jump_check.log`, κ = 1, m = 0.4,
  J = 0.4 at x₀ = 0). One-sided linear extrapolation is used at x₀. The measured jump matches
  J·exp(−∫(1 − ½G∗u)) to a relative error of 1.8e−5 to 4.4e−4 for t ∈ [1, 13], over a jump
  range from 0.14 down to 6.5e−7. It stays inside [Je^{−1.2t}, Je^{−0.8t}] up to t = 20.
  The disagreement grows after t ≈ 15, when the jump drops below about 1e−7, the size of the
  extrapolation error. The first-pass T1 in `oleinik_numerics.py` prints FAIL because it uses
  the raw node difference. That difference includes the O(dx · Lip R) ≈ 1e−4 smooth increment,
  so it measures this artifact and not the jump. `jump_check.py` is the check of record.
* **Theorem 5 regime** (same run). t · sup_x(u(t,x+1) − u(t,x)) ≈ 0.25 to 0.26 for
  t ∈ [3, 20]. t · sup_x(u(t,x+¼) − u(t,x)) ≈ 0.064 for t ≥ 8. Both are consistent with
  h·O(1/t) plus an exponentially small jump term, below the constant 1/B = 1.
* **Theorem 4(i)** (`oleinik_numerics.py`, Gaussian data). With κ = 1, m = 0.4 we have
  M₀ = 0.343 ≤ γ = 0.6; with κ = 2, m = 0.2 we have M₀ = 0.086 ≤ γ = 0.3. In both runs
  sup u_x(t) ≤ M₀/(1+BM₀t) at every sampled time up to t = 60, with no violations.
  t · sup u_x ≈ 0.08, well below 1/B (small mass, diffusive regime).
* **Theorem 4(ii)** (steep smoothstep ramps, κ = 1, m = 0.4, μ = 0.2). The ramp widths are
  0.1 and 0.02, giving M₀ = 6.0 and 27.6. The bound ψ is never violated up to t = 60.
  M drops quickly at first: the true exponential rate is about a ≈ 1, while the proved rate
  Bμ = 0.2 is conservative. t · sup u_x(60) ≈ 0.48 < 1/B = 1.

Replay:

    cd 
    python identity_check.py
    python jump_check.py
    python oleinik_numerics.py   # ~10 min

## Corrections still to be made
F1: in Lemma 0 use a representative of φ with |φ| <= m everywhere. F2: the waiting-time necessity remark needs ρ(ε) = O(ε) (BV kernels).
F3: Theorem 4(ii) for M0 < μ the displayed ψ is only an upper bound (true solution M0/(1+BM0 t)). F4: the "+Ce^{-ct}" form of Theorem 5
and Corollary 6 holds for BV data; for general data the last term is o(1) at a φ-dependent rate. Write out Hamilton's trick lines.
