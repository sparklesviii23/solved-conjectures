# Gordon game: simultaneous sign control and crossing half the board

Joint result with lane 01. Uses dec14-gordon-half03.md (the dense-choice lemma). This does not determine Isbell's winner.

**Theorem.** There is an absolute γ>0 such that for every ε>0 and all sufficiently large odd primes p, either designated player can simultaneously
1. force at least ⌊(1/2+γ)p⌋ legal moves and
2. keep fewer than εp broken sign pairs throughout that range.

In fact every center z has at least γp legal representations throughout that range, whether or not it is visited. The constants below are deliberately tiny because the point is compatibility of the two strategies, not improving a duration decimal. Another argument already yields .51p moves without sign control.

Retain the notation of half03: T is spent increments including zero, V visited negative positions, D,Y their complements, F=D∩(−D), and |T|=|V|=t. Let
\[
 N_z=|D∩(z−Y)|=p−2t+J_z,\qquad J_z=|T∩(z−V)|.
\]
J_z never decreases. In round i opponent W reaches x_i, then the designated B responds to y_i. An initial exceptional opening by B is harmless.

## 1. Integration with the sign controller

Use three consecutive blocks of the sign controller, restarting its records at each division, with periodic unconditional resets in each block. The first block lasts n₀=⌊p/20⌋ complete rounds. The second lasts n₁=⌊rp/20⌋ rounds where r=10⁻¹⁰. The last covers the remaining claimed horizon. Take
\[
 g=r^5,\qquad \gamma=g/8 .
\]
Each block uses the dense-choice lemma with c=g/4 and stops before any B turn with fewer than cp choices. The first two blocks cannot stop for that reason since t<.11p. The first two blocks additionally use the modifications below.

We detail the robustness of the lemma. On entering a block, an arbitrary set of at most δp/100 active tickets is permitted when using the sign target δ<c/4. Include them as unmarked admissions in §6 of half03. All their labels are distinct and cannot be reinserted. At the stopping threshold δp/2 there were at least (δ/2−δ/100)p/2 openings, enough for the same post-discard δp/8 lower bound. Choose the three targets backwards, each at most ε/2 and c/8 and each earlier at most one two-hundredth the next one. Thus each successful block supplies the required start for the next. The same estimates are conditional on the whole previous history.

One may additionally refine every online level partition by any common bounded-complexity phase partition which only refines in time, with its bounds known at the beginning of the block. This only changes the finite constants through each level. For level zero including resets one may replace the uniform legal fresh draw by a uniform draw from any subset of legal fresh choices containing at least q₀p labels (fixed q₀>0), decided before drawing. Use κ₀≤q₀ in the diffuseness argument. In particular a restricted draw need not preserve the phase cells at level zero. In §§2–3 below the same level-zero menu will be a union of the extra phase cells intersected with legal fresh choices. Nonzero levels stay exactly as in half03, with the additional phase restriction.

## 2. Bounded-frequency tracking with arbitrarily small error

This device, due to lane 01, makes each run of spectrally constrained B responses follow a notional broad legal distribution. The reference is refreshed at every level-zero round, scheduled or not. Up through the first two blocks |F∩(x_i−Y)|≥p−3t≥.6p, since |T∪−T|≤2t before B responds. Let μ_i be the uniform probability mass function of the destinations of all legal fresh choices at the latest level-zero round at or before i, BEFORE restricting its menu. It is held fixed until the next such round. There are fewer than R intervening rounds by scheduled resets, where R is the sign-controller period for this block.

For any fixed b>0 the following extra choice guarantees deterministically, in every prefix of this block,
\[
 Z=\sum_i(1_{\{y_i\}}−\mu_i),\qquad \|\widehat Z\|_\infty\le b. \tag{1}
\]
Use normalized Fourier transforms. Each coordinate of Z is bounded in absolute value by 2 by distinctness and μ_i≤2/p. We may assume b<1. Set a=b/3, ψ=b²/100. For Z just before a draw consider
\[
 \Phi(Z)=\sum_\xi (|\widehat Z(\xi)|-a)_+^2,\quad
 G(y)=\sum_\xi(1-a/|\widehat Z(\xi)|)_+\,\widehat Z(\xi)e^{2\pi i\xi y/p}
\]
with zero terms at vanishing coefficients. G is real. At most 4/a² modes are active by Parseval, and |G|≤4/a. The radial soft-threshold map is 1-Lipschitz, and the gradient of the corresponding scalar summand of Φ is twice this map. Thus in one step G changes uniformly by O_a(1/p), and
\[
 \Delta\Phi\le 2(G(y_i)-\langle G,\mu_i\rangle)/p+O_a(p^{-2}).
\]
Here the pairing denotes expectation under a probability mass function. Indeed each coefficient changes by at most 2/p and only the union of the active modes before and after can contribute a nonzero remainder.

Mark all nonzero frequencies ever reaching a in this block; their number is O(a⁻³) by the mesh argument of half03 §2. Refine all positive-level partitions by these phases on a fine enough fixed dyadic mesh that, for any G from these modes, its variation for matching phases is ≤ψ/R. Since y_i−y_{i−1}=s_i−a_i, this controls the variation along every nonzero-level step. At level zero choose uniformly from legal fresh destinations lying in extra cells wholly contained in
\[
 \{y:G(y)\le\langle G,\mu_i\rangle+2\psi\}.
\]
The mesh ensures this includes all fresh choices with G at most its mean plus ψ. These comprise at least ψ/(8/a+ψ) of the broad menu by averaging, hence q₀>0 is fixed. (For an unrestricted setup round the same rule is applied.) Through a run the gradient at its start changes in value along its destinations by at most another ψ, and the gradient function changes by O_{a,R}(1/p). As the reference law is unchanged, the linear term uses G(y_i)−⟨G,μ_i⟩≤3ψ+o(1). Therefore Φ≤6ψ+o(1), proving (1). The required marks and mesh are determined online with bounds using b,R, independent of the subsequent rank thresholds.

## 3. Early dichotomy

Put T₀=T at the end of block one; |T₀|/p=.1+O(1/p). Write f=1_{T₀}, f_z(y)=f(z−y). For block two let R₂ be its predetermined reset period. Choose ξ₀>0 so small that
\[
 4\xi_0^2 R_2/r^2 < r/1000.
\]
Use (1) during block one with b≤10⁻⁵ ξ₀. These parameters are valid in this order: R₂ depends only on its sign target.

If the energy ∑_{|\hat f|≤ξ₀}|\hat f|² is less than r, then J_z≥10⁻⁴p for every z already. Indeed take just the first ⌊p/100⌋ complete rounds, where the broad menus have size ≥.93p. Every μ_i gives mass at least .02 to f_z. The actual normalized hit count differs from the reference sum divided by p by at most
\[
 b\sum_{|\hat f|>\xi_0}|\hat f|+\|Z\|_2\sqrt r\le b/\xi_0+2\sqrt r
\]
by (1), Parseval and Cauchy–Schwarz. This applies even though T₀ was selected later. Every hit contributes a distinct representation to J_z.

Otherwise set \(B_d(T₀)=|\{t∈T₀:t+d∉T₀\}|\). Except at most \(4\xi_0^2p/r^2\) shifts d, one has \(B_d(T₀)≥rp/2\). Indeed the autocorrelation of f equals a sum of |\hat f|² times characters. The higher modes contribute at most |T₀|/p−r, while the ≤ξ₀ part has squared L² norm ∑|\hat f|⁴≤ξ₀². Apply Chebyshev.

Assume for contradiction that J_z<gp at the end of block two for some z. At each level-zero round of that block with d=x_i−z outside these exceptional shifts, each t′∈T₀ counted by B_d gives a legal fresh option y=z−t′, a=t′+d, except for losses:
* at most J_z labels y already visited;
* at most 2n₁+O(1) steps a spent since the freeze;
* at most |A| labels unavailable because −a is spent although a is unused.

The last number is at most gp by the successful sign bound (or before first threshold violation). Thus μ_i assigns probability ≥r/4 to f_z. Distinct x_i and the R₂ bound on repeated uses of each reference distribution imply at most rp/1000 rounds with a bad reference. Consequently
\[
 \sum_{i\text{ in block two}}\langle f_z,\mu_i\rangle \ge .01 r^2p. \tag{2}
\]
It remains to pass (2) to the actual outcomes. We do not assume arbitrary functions f_z are spectrally simple. The sign menus can be extremely small, and a bound losing a factor 1/κ in the census of previously visited f_z labels would not give this theorem.

## 4. Strong approximation chosen after freezing T₀

Fix e=r⁵. Apply the Fourier partition argument of half03 §4 to f:
\[
 f=h+v+u,\qquad h=E(f\mid P),\quad
 \|v\|_1\le e,\quad \|\widehat u\|_\infty\le\nu(P).
\]
The tolerance function ν may be chosen arbitrarily small as a function of P's complexity. In particular the following choices for block two are made for each candidate complexity *before* ν is specified.

The [0,1]-valued function h has a trigonometric polynomial approximation of L¹ error ≤e and bounded Fourier ℓ¹ norm L depending only on e and P, by the Fejér argument in half03. Reflections and translations preserve these bounds, so using tracking (1) with bL≤e gives for every z
\[
 \left|\sum_i (h_z(y_i)-\langle h_z,\mu_i\rangle)\right|\le3ep,\qquad h_z(y)=h(z-y).
 \tag{3}
\]
Use this b to determine the extra partition complexity, q₀ and then all sign-controller constants for the second block. Write κ>0 for the smallest resulting sampling fraction, so every actual menu has at least κp options. Complexity bounds below may depend on these constants. The argument of §5 will specify how small ν(P) must be. The energy-increment construction gives a finite worst-case complexity. All statements conditioned on the history through block one are uniform; there is no use of a future T or V to choose the controller.

For the reference menus a simple one-sided bound suffices. At most rp/8 elements with f_z=1 lie where h_z<r/8 by the definition of conditional average. Each of the good broad menus in §3 has at least rp/4 elements with f_z=1, hence at least rp/8 with h_z≥r/8. Therefore ∑_i⟨h_z,μ_i⟩≥.0005 r³p. In view of (3), it suffices to prove that the actual sum of h_z−f_z is at most .0001r³p.

## 5. Transfer through the moving masks

All sums in this section run over block two. Fix a label z and set l=h_z−f_z. Split the block into windows of length ≤βp, for β>0 sufficiently small relative to eκ. At the start of each window I let Y_I be the available set. For future uniformity, regard deterministic windows regardless of the actual Y_I.

### Weighted phase approximation

There is a single bounded phase partition Q such that, defining
\[
 w_I(C)=\frac{\sum_{y\in Y_I\cap C} l(y)}{|Y_I\cap C|}
\]
on each Q-cell C (zero for an empty denominator), the residuals \(r_I=1_{Y_I}(l-w_I)\) have \(\|\widehat{r_I}\|_\infty\le \omega\) for any prescribed ω>0. This uses weighted energy: the projection is under measure \(1_{Y_I}/p\) on the points. If a coefficient exceeds ω, approximate its character uniformly within ω/4 by adding a phase mesh. Orthogonality of the projection residual and |l−w_I|≤2 imply an energy gain ≥ω²/4 for that window, with no losses in others. Total energy is ≤2/β, proving the bounded complexity independently of f. In particular Q may depend on z and the realized future record. Below ω is chosen after menu and window parameters, before ν.

### Uniform sample error

Each actual menu on round i is precisely the set of y with
\[
 y\in Y^{(i)}\cap L_i,\qquad x_i-y\in B^{(i)}\cap C_i,
\]
where Y^{(i)} is the then-available set, B^{(i)} is the fresh or eligible active pool, C_i is a cell of a level partition or the full group, and L_i is a union of extra cells for a restricted reset, otherwise the full group. Eligible active here excludes the just-created W ticket; it is simply the pre-W active set on W+ service turns. B^{(i)} for a fresh response can be taken just after W. For each of the two pool types its unmasked version varies by at most four labels per round. There are boundedly many mask pairs (C_i,L_i), as the marks only increase a bounded number of times. Let M be a bound for mask pairs times the two pool choices.

We show
\[
  \sum_i (l(y_i)-w_I(y_i))\le 3ep \tag{4}
\]
with probability 1−o(1) simultaneously on the successful sign event. Here and below this means the probability of any failure together with sign success is o(1).

First bound the sum of absolute conditional mean discrepancies for the realized menus, evaluating the indicated function against their uniform distributions, without yet treating w_I as predictable. In each numerator replace Y^{(i)} and the active or fresh pool by their start-of-window versions. This costs ≤20βp+O(1) per numerator. The resulting terms are
\[
 \sum_{a\in B_I\cap C_i} (r_I 1_{L_i})(x_i-a).
\]
For every possible L_i, the Fourier coefficients of \(r_I1_{L_i}\) are ≤ω′ in magnitude for any fixed ω′>0 by taking ω sufficiently small: approximate 1_{L_i} in L¹ by a bounded Fourier ℓ¹ polynomial, as in §4, and use |r_I|≤2. For each mask pair, pool choice and window, sum the absolute values over i. Inserting the signs of these sums gives a bilinear form bounded by ω′p² by Parseval, since the x_i are distinct. As all menu sizes are ≥κp, the total absolute mean discrepancy is ≤
\[
 \left(20\beta/\kappa+2M\omega'/(\beta\kappa)+o(1)\right)p.
\]
Choose β, then ω′, then ω, so this is <ep. M depends only on the online menu strategy, not on β or ω.

Now pass from the uniform menu evaluations to actual samples. For each window, for every z, and every fixed bounded-complexity phase step function w with values in [−1,1] quantized on a sufficiently fine fixed mesh, the sum of actual l−w minus its uniform menu evaluations is o(p) with probability 1−o(1), by bounded martingale differences and a polynomial union bound. Here f,h are already fixed before block two; the candidate phase step functions are deterministic, and there are only polynomially many since complexity is bounded. This argument may stop at any premature failure, and is applied simultaneously on the finitely many windows. Approximating the retrospectively chosen w_I by this finite class at sup error ≤e/2 proves (4).

### The cost of earlier hits is entropic, not inverse-menu-size

Let V_* be the visited set at the end of block two and define for each common cell
\[
 a_C=\left|\sum_{y\in C}l(y)\right|+|\{y\in V_*\cap C:f_z(y)=1\}|.
\]
We have ∑_C a_C≤(2e+g)p. Indeed the second sum is <gp by the contradiction assumption. The first is ≤2ep by the L¹ bound on v and the uniform Fourier bound on u, taking ν(P) sufficiently small after the just-specified Q complexity and using Fejér approximation of its cell indicators. This last requirement determines the tolerance function in §4. It uses only a bound on the possible complexity of Q, not its actual realization.

On Y_I∩C the positive part of w_I is at most min(1,a_C/|Y_I∩C|), because removing visited labels can increase the sum of h_z−f_z by no more than the number of removed f_z hits. The actual y_i are distinct and the Y_I are nested, so when charging a sampled point in C the denominator is at least the number of current and future sampled points of that cell. Its total charge is at most
\[
 \sum_{j=1}^{|C|}\min(1,a_C/j)
 \le A_C(1+\log(|C|/A_C)),\qquad A_C=\min(a_C,|C|),
\]
using the integral of the decreasing function from zero with the natural zero convention. By concavity and ∑|C|=p the sum of these charges is at most
\[
 p(2e+g)(1+\log(1/(2e+g))).
\]
Together with (4), this is <.0001r³p for r=10⁻¹⁰, g=e=r⁵. This contradicts (3) and §4 since the actual sum of f_z is at most gp. The proof is simultaneous over all z.

## 6. Conclusion

With positive probability against every adaptive W, sign control succeeds and J_z≥gp for all z at the end of block two. For the rest of the desired range we have
\[
 N_z=p−2t+J_z\ge (g−2\gamma)p-O(1)>cp
\]
for all z. The third block therefore cannot stop early, and the sign bound holds throughout. In particular play is possible through the stated length and all centers have ≥γp legal representations (before block two ends this follows already from p−2t). Finite-game backward induction supplies the claimed deterministic strategy.

All thresholds in the early blocks and the growth of the complexity functions depend only on the target ε and fixed constants. An actual large-p threshold is not claimed. This theorem leaves the winner open.
