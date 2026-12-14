# Gordon: moving weighted menus and retrospective L² occupancy

Joint with lane 01. Auxiliary invariant, not a proof of the winner. This extends dec14-gordon-half03.md. The key point is that the complexity of the phase test in §4 can be specified **after** all sign-control thresholds. No assumption on the opponent, and no anticipatory step.

## 1. Weighted version of half03

Use the notation, signs, stopping condition and action rule of half03, but immediately after W moves to x_i and before drawing B's reply, let w_i:G→[0,1] be an adaptively chosen mask supported on the current set of still available destinations. Assume
\[
 \sum_{a\in F\ {\rm after\ W}}w_i(x_i-a)\ge c p
\]
at every B turn up to a stopping time. On each of at most m consecutive stretches (fixed m), assume a common known modulus
\[
 \|w_i-w_j\|_1\le\omega(|i-j|/p)+o(1),\quad \omega(u)\downarrow 0
 \quad (u\to0).
\]
Use normalized L¹ and L² norms. Finite jumps between stretches do not matter, and the division need not be known in advance.

Replace every eligibility count in half03 by the sum of weights w_i(x_i−a) on that set, and sample proportionally to this weight within the chosen menu. A level-zero draw, including a scheduled reset, may additionally restrict its menu, provided the weight remaining is ≥κ₀p for a fixed κ₀>0. The sign-control conclusion of half03 then holds with parameters depending only on c,δ,m,ω,κ₀ and any declared additional common phase-partition complexity as in strong03 §1, **not** on subsequent test complexity. An arbitrary initial active set of size ≤δp/100 can be included as in strong03.

Here is a proof of the modified analytic estimates; all sign accounting is unchanged. Keep R,ε,H,a=δ²/10⁵ as in half03, increasing R if needed; for the retrospective ℓ (≤εp exact-ℓ rounds) put q=κ_{ℓ−1}. Choose θ>0 small so 20Rθ/q<ε. Put τ=θa²/100. Choose η>0 so small that 100Rη/(qτ)<ε. Use the following phase regularity lemma.

## 2. Compact-path regularity

There are common bounded-complexity refining phase partitions P,P′, with P refining the final P_ℓ, for which
\[
 h_i=E[w_i\mid P],\quad
 e_i=E[w_i\mid P']-h_i,\quad u_i=w_i-E[w_i\mid P']
\]
satisfy
\[
 \|e_i\|_1\le\eta,\qquad \|\widehat u_i\|_\infty\le\nu(P)
\]
uniformly. Here ν is an arbitrary prescribed positive function of complexity. To prove this take a coarse time net within each stretch with the property that all weights are within η/4 in L¹ of a net value. Its size is bounded solely by m,ω,η. Starting with P_ℓ, for given P first find a refinement P′ satisfying the Fourier test at all times. Use a finer net of L¹ accuracy ν(P)/8, then the usual Fourier energy increment argument of half03 §4 at tolerance ν(P)/2. The error passing to all i is ≤ν(P)/4 because conditional expectation contracts in L¹. If the sum of projection-energy gains P→P′ on the **coarse** net exceeds η²/4, replace P by P′ and repeat. This happens at most 4 times the coarse net size divided by η². Otherwise the L² jump on every coarse net function is ≤η/2. Two η/4 L¹ errors suffice for all remaining times. The standard bounded complexity recursion depends only on the indicated constants and ν. Also h_i,e_i,u_i have L¹-time modulus at most 2ω within a stretch.

## 3. Diagonal tests and pressure

Build K₀,K₁,Q from P exactly as in half03 §4, and U bounding their peaks, after choosing a P-boundary margin ρ that excludes at most εp values among the distinct y_{i−1} and s_i. Put
\[
 r_{b,i}=K_b*|e_i|,\quad b=0,1.
\]
These nonnegative functions have means ≤η. Their uniform variation within a stretch over a normalized time step v is ≤2Uω(v)+o(1). They are uniformly continuous under small phase shifts on P, because K_b is so in L¹ and |e_i|≤1. All these moduli are bounded after P is fixed.

Except for fewer than 6Rεp indices we have
\[
 h_i(y_{i-1})\ge\theta,\quad
 r_{0,i}(y_{i-1}),r_{1,i}(y_{i-1})\le\tau/3
\]
and both phase-boundary margins. To see this, take a sufficiently fine fixed time mesh after P,P′,K_b. In a window starting at j, a violation of the h_i test requires either h_j<2θ or membership in a very small P-cell: cells of ambient density <ξ, for some ξ with ξ times the number of P-cells <θ. On larger cells choose the time mesh so ω(v)<ξθ/2. For either r test a violation requires membership in a union of finer phase cells contained in {r_{b,j}>τ/6}: bound both its time and fine-cell variation by τ/16 each. These sets are decided by w_j when P,P′ are fixed deterministic choices. The union C of all three exceptional sets in that window has w_i mass ≤4θ+12η/τ in normalized units: the h_j-small cells have w_j mass ≤2θ, the tiny cells ≤θ, and the two r masks have ambient measure ≤12η/τ by Markov. The additional w_i−w_j error is ≤θ.

Thus on each low draw in the window the conditional chance to land in C is ≤(4θ+12η/τ)/q. This remains valid on the high-probability simultaneous martingale event of half03 §3, by applying the bound for all deterministic P,P′, window beginnings, lengths and eligible phase unions. There are polynomially many for fixed complexity. More precisely one may directly subtract the conditional low-hit means for each deterministic union and interval, and use the bound on the realized total means whenever that union has the indicated mass. This avoids any predictive use of the retrospective choices. Transfer to all y_{i−1} by the age telemetry N_{ℓ+1,d} and (2) of half03, exactly as there, taking b_{ℓ+1} small after the fine mesh and all cell complexities. Drop O(R) endpoints per window. Exact-ℓ contributes at most Rεp, and the new low-draw error plus boundary losses fit within 6Rεp. This proves the assertion with constants as chosen.

For any subset of the remaining clean indices and any B_i changing by at most four labels per round, the estimate (6) of half03 now holds with f_I replaced by w_i. Indeed h_i still gives at least θ on the kernel support, and the e_i error for one index is at most
\[
 \sum_{v\in G} K_b(v)|e_i(y_{i-1}+v)|=p\,r_{b,i}(y_{i-1})\le \tau p/3.
\]
Freeze both B_i and u_i in subblocks of normalized length at most λ inside each stretch; choose λ after U so the error U(4λ+2ω(λ))p² is <τp²/3. There are ≤m+2/λ subblocks. Bilinear Fourier testing in each as in half03 costs at most Uν(P)p², so choose ν(P) sufficiently small. Importantly this only depends on **P**, not the complexity of P′. The construction of θ,η before P and the tests of r_{b,i} after P avoid a kernel-peak circularity.

In §§5–6 of half03 all upper bounds Uκ_ℓ use now the weighted eligibility test and all lower bounds just proved use w_i. Nothing else changes. The required order at level ℓ is: b_ℓ and q already known, choose θ,τ,η; take the bounded P,P′ construction and K_b,Q; then the fine time mesh and test-cell complexity; then κ_ℓ and b_{ℓ+1}. This order is independent of the particular mask subject to §1.

## 4. Post-controller phase occupancy with an L² bound

Fix β>0 and consider a block of at most βp B draws, with 0<c≤1. Suppose that before the additional filter below the fresh weighted mass is ≥cp, the weights have the modulus in §1, and a block starts with no labels yet counted in its empirical indicator. Choose
\[
 A=100/c.
\]
For any desired complexity bound M and error ε′>0, the additional filter guarantees, for every g taking values in [−1,1] constant on the cells of any phase partition of complexity ≤M,
\[
 {1\over p}\left|\sum_{i\text{ in the block}}g(y_i)\right|
 \le \sqrt{5A}\,\beta\|g\|_2+\varepsilon'\beta. \tag{8}
\]
The same holds for every prefix. The important quantifier order is that M,ε′ may be given after selecting all sign-controller thresholds with fresh lower bound c/2 and the modified modulus below.

For past labels f=∑1_{\{y_i\}} in this block define, with fixed b>0 specified last,
\[
 \Phi=\sum_\xi(|\widehat f(\xi)|-b)_+^2,\quad
 \widehat G(\xi)=(1-b/|\widehat f(\xi)|)_+\widehat f(\xi)
\]
with zero at a vanishing coefficient. Then \|G\|₂²=Φ, and G is real. Multiply the weights by a function of G(y) equal to one up to Aβ, zero at and above 2Aβ, linearly decreasing on the intervening interval. This filter has L¹-time modulus ≤√v/(Aβ) on a normalized time step v, independently of b, because Fourier soft thresholding contracts L² and the y's are distinct. Include this extra term in the prescribed modulus prior to choosing sign-controller thresholds.

There are at most 1/b² active frequencies at any step. As in strong03 §2, the potential increment for adding y_i is at most 2G(y_i)/p+O_b(p⁻²). Thus throughout the block Φ≤4Aβ²+o(1)≤5Aβ² for large p. This induction is valid because the ambient fraction of labels above Aβ is then ≤5/A<c/2 by Chebyshev; at least cp/2 fresh weighted options always remain. Any extra level-zero restriction is allowed provided its required mass remains.

Finally approximate g by a uniformly bounded trigonometric polynomial with L¹ error ≤ε′β/4 and Fourier ℓ¹ norm bounded by a constant L depending only on M,ε′,β. For example use Fejér approximations of interval-cell indicators as in half03 (2). Since both f and G are bounded in L² by one (f is an indicator and soft thresholding contracts), take the L¹ error small enough also to make the L² approximation error ≤ε′β/4 using the uniform bound on the approximants. The coefficients of f−G have magnitude ≤b. Hence
\[
 |\langle f,g\rangle|\le \sqrt{5A}\beta\|g\|_2+bL+\varepsilon'\beta/2 .
\]
Choose b≤ε′β/(2L), giving (8). This choice depends on the desired analytical test, but all limits for the sign strategy were fixed without b.

One application: on L consecutive equal blocks with β=O(1/L), phase functions g_j bounded by 1 with ∑‖g_j‖₂²≤1 have total empirical contribution ≤√(5A L)β+Lε′β by (8). This tends to zero with ε′ and L⁻¹, even when g_j are selected retrospectively by progressively finer analytic decompositions. This is the feature not supplied by the trivial disjointness bound on the y_i.
## 5. Positive variant with a retrospective bound on the forbidden mass

This variant (lane 01) preserves (8) with the same constants and provides a one-sided estimate on each cell. In §§1–3, the modulus may use a nondecreasing clock u_i taking values in a fixed bounded interval, with u_j−u_i≥(j−i)/p for j≥i. Indeed all net arguments work with this parameter: greedily group consecutive times within the required u-distance of their first index, needing boundedly many groups. Large jumps can be crossed between groups. All relevant martingale inequalities hold for every interval, so the mesh can be retrospective.

Choose b>0 and 0<σ≤1 after all controller parameters, as small as needed. For each past indicator f maximize over real functions w
\[
 \Phi(f)=\sup_w\{\langle f,w\rangle-\Psi(w)\},\qquad
 \Psi(w)=\tfrac12\|w_+\|_2^2+\tfrac{\sigma}{2}\|w_-\|_2^2+b\|\widehat w\|_1,
\]
where w_+, w_- are nonnegative parts. The maximizer exists and is unique by σ-strong convexity and coercivity. Set
\[
 G=w_+-\sigma w_-,\qquad W=w_+=G_+.
\]
The subgradient rule in Fourier coordinates gives
\[
 \|\widehat{f-G}\|_\infty\le b,
 \quad|\widehat{f-G}(\xi)|=b\quad\text{if }\widehat w(\xi)\ne0.
\]
Indeed conjugate modes of a real function vary in pairs with the same two-dimensional Euclidean norm gradient, and the zero mode is real. Optimizing along scalar multiples of w yields
\[
 2\Phi(f)=\|w_+\|_2^2+\sigma\|w_-\|_2^2\le\|f\|_2^2\le1.
\]
The first inequality follows by dropping the penalty and using f≥0 in the supremum. Thus \|G\|₂≤1, \|G_-\|₂≤√σ and w has at most 4/b² nonzero Fourier modes.

Use the same cutoff as §4, now on W. For one increment δ_y=1_{\{y\}}, let w′ be the new maximizer and v=w′−w. By strong convexity, since f∈∂Ψ(w),
\[
 \Phi(f+\delta_y)-\Phi(f)-w(y)/p
 \le v(y)/p-\tfrac{\sigma}{2}\|v\|_2^2
 \le {4\over \sigma b^2p^2}.
\]
Here |v(y)|≤√8‖v‖₂/b by the union of the two Fourier supports. Consequently the sum of the positive increments is at most 2Aβ²+o(1), giving 2Φ≤5Aβ² and the same fresh-mass bound as before. As Φ starts at zero and is nonnegative its total variation is at most 4Aβ²+o(1).

At times s<t write f_s,f_t for the corresponding past indicators. Convexity gives
\[
 \tfrac12\|G_t-G_s\|_2^2
 \le \Phi(f_s)-\Phi(f_t)+\langle f_t-f_s,w_t\rangle
 \le |\Phi(f_t)-\Phi(f_s)|+\sqrt{5A}\,\beta\sqrt{(t-s)/p}.
\]
Indeed the middle term equals Ψ(w_t)−Ψ(w_s)−⟨f_s,w_t−w_s⟩. The penalty has a nonnegative contribution, and for ψ(z)=(z_+²+σz_-²)/2 the scalar inequality ψ(y)−ψ(x)−ψ′(x)(y−x)≥(ψ′(y)−ψ′(x))²/2 follows by integrating its nondecreasing 1-Lipschitz derivative. The upper bound uses f_t−f_s≥0. Thus with clock u_i=i/p+total variation of Φ through i the cutoff has L¹ modulus
\[
 \omega(v)=(A\beta)^{-1}\sqrt{2v+2\sqrt{5A}\,\beta\sqrt v},
\]
independent of b and σ. The same verification of (8) holds since ‖G‖₂≤√(5A)β and f−G is Fourier-small.

Write L_i(y)=1 minus the cutoff multiplier (not including earlier masks). For any requested complexity M and ζ>0, choose b,σ small enough to ensure that on every phase partition P of complexity ≤M one has
\[
 {1\over p}\sum_{C\in P}\sup_i
 \left(A\beta\sum_{y\in C} L_i(y)-\sum_{y\in C}f_{\rm final}(y)\right)_+
 \le\zeta. \tag{9}
\]
Indeed Aβ L_i≤W_i=G_i+(G_i)_-, the last term having L¹ norm ≤√σ uniformly. On each cell the mass discrepancy between G_i and f_i is arbitrarily small uniformly in time by the same Fejér approximation as in §4, since both have L² norm ≤1 and the Fourier discrepancy is ≤b. Also f_i≤f_final. Take both errors small compared with ζ divided by the bounded number of cells. In particular the sum of the cellwise maximum lost masses, in normalized units, is at most 1/A+ζ/(Aβ) within this block. This estimate concerns the integral over each cell before the supremum, not the integral of the pointwise supremum.
