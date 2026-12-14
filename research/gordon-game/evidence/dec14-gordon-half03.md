# Gordon game: antipodal control throughout the dense-choice phase

Joint argument with lane 01. This is a strategy invariant, not a determination of Isbell’s winner. It strengthens the previous λ<1/3 strategy.

**Theorem.** Given c,δ>0, for all sufficiently large odd primes p, either designated player B can ensure fewer than δp broken sign pairs at every point through the first time B has fewer than cp legal choices. If play ends sooner the assertion is for the whole game. In particular, for each λ<1/2 either player can keep the number of broken pairs o(p) for the first ⌊λp⌋ moves. A broken pair is {d,−d} with just one of its two increments spent.

## 1. Coordinates and actions

Use the negatives of visited destinations, with Y their available complement in F_p. Write D for unused nonzero increments, F=D∩(−D) the fresh signs, and A=D∖F the active tickets (one per broken pair). F and Y only decrease. From current y, spend a step d∈D reaching y−d∈Y, and remove these two from their respective sets. Every label is activated as a ticket at most once, because the opposite increment is then permanently spent. All visited labels are distinct.

Run rounds of an arbitrary player W followed by B, with at most one exceptional opening if B moves first. Let y_{i−1} be the prior B destination (or the starting label), x_i the next W destination, and y_i the B response. Put
\[
 s_i=x_i-y_{i-1},\qquad a_i=x_i-y_i.
\]
Both sequences separately have distinct entries. W spends −s_i and B spends a_i. Write W+ when W uses a fresh pair (activating s_i), and W− otherwise (deactivating −s_i). At W+ a service by B spends an earlier active a_i; using the newly activated s_i would return to y_{i−1} and is impossible. At either sign a fresh response activates −a_i.

**Rule:** After W− always respond fresh, even if a service is available. Thus every complete round changes |A| by zero, except W+ followed by B fresh, which increases |A| by two. A W+ service replaces a_i by s_i; W− with a fresh response replaces −s_i by −a_i. These are called exchanges. The remaining rounds are called openings.

It suffices to treat 0<δ<c/4 and c≤1. Stop after the first complete round at which |A|≥δp/2, or before a B response with fewer than cp legal choices, whichever comes first. Before stopping, B has at least cp/2 legal fresh choices for large p, since all nonfresh legal choices are active tickets. The exceptional opening, if any, may be arbitrary. A final partial round changes |A| by at most one.

## 2. Parameters and online spectral partitions

Take an integer R>10⁶/δ² and set ε=δ²/(10⁶ R). Choose H>2/ε integer. The first round and rounds i≡1 mod R are resets, with a uniformly random legal fresh response. Other responses are selected from levels 1,…,H or level zero. We specify small positive thresholds b_ℓ for motion tracking and κ_ℓ for service, recursively below, with κ₀=c/2 and κ_ℓ≤κ_{ℓ−1}.

Use normalized Fourier coefficients on F_p; in particular each unit mass here is a point indicator and has coefficients of magnitude 1/p. For every level ℓ track
* M_ℓ: the cumulative signed change of the active indicator at exchanges assigned level ≥ℓ;
* N_{ℓ,d} for d=0,…,R−1: the cumulative sum of 1_{y_i}−1_{y_{i−1}} on all rounds of level ≥ℓ at residue i≡d mod R.

Initially these functions vanish. Each has absolute value ≤1, since each ticket is inserted and removed at most once and each y visited at most once. Their Fourier coefficients change by at most 2/p per round. At level ℓ mark every nonzero frequency whose coefficient for any of these functions ever reaches magnitude b_ℓ, retaining all earlier marks. At most O((R+1)b_ℓ^{-3}) such frequencies occur: on a time mesh of step ⌊b_ℓp/8⌋ the coefficient must have reached b_ℓ/2 at some sampled index, then use Parseval at each sample. Bin the phases ξs/p modulo 1 of each marked frequency at that level into dyadic intervals of width ≤b_ℓ/20. The partition P_ℓ uses all marks at levels ≤ℓ with their respective meshes. It refines in time and in ℓ. All complexity bounds through ℓ depend only on the first ℓ thresholds.

On a nonreset W+, choose the largest level k≥1 with at least κ_k p eligible service labels in the current P_k-cell of s_i. If such a level exists, choose uniformly among those services. Otherwise, and always on W−, choose the largest k≥1 with at least κ_k p legal fresh labels in the P_k-cell of s_i, uniformly among those choices. If no such k exists, choose uniformly among all legal fresh choices (level zero). Resets are also level zero. Mark updates are made after each response.

For each tracked function L at level ℓ, at every time
\[
 \|\widehat L\|_\infty\le 2b_\ell . \tag{1}
\]
Indeed after a first threshold crossing (at most b_ℓ+2/p), each further contributing round changes that coefficient by at most 2π b_ℓ/(20p), since the phases of s_i,a_i agree to that precision, and y_i−y_{i−1}=s_i−a_i. The zero coefficient vanishes. Put all level H+1 functions equal to zero.

For any prescribed finite phase-partition complexity and ζ>0 we can make
\[
 \sum_{C\in Q}\sup_t \left|\sum_{u\in C} L_t(u)\right| \le \zeta p \tag{2}
\]
for every such Q by taking the corresponding b_ℓ sufficiently small. Indeed approximate each phase interval by the Fejér mean of its indicator, taking products for a cell. These [0,1]-valued trigonometric polynomials have bounded sums of absolute coefficients. Away from the interval endpoints by ρ the one-coordinate error is at most 1/(4Jρ²) at Fejér order J, by the elementary sine kernel bound. The exceptional density is at most 4ρ+O(1/p) because the phase is nonzero and p prime. Telescoping the products gives uniformly small L¹ error. Use |L|≤1 for the error and (1) for the polynomials, then sum over the cells. Q may be chosen retrospectively.

## 3. Diffuseness in a retrospective level

Suppose the active threshold was reached. Truncate there and choose ℓ∈{1,…,H} with at most εp rounds at exactly that level. Call levels less than ℓ low, and those above ℓ high. Write q=κ_{ℓ−1}. Each low draw y_i, including resets, is uniform among at least qp labels in the then-available Y. The decision to make such a draw is fixed before drawing. For every deterministic interval I and every bounded-complexity union C of phase cells, the number of low draws there lying in C is at most
\[
 |I|\cdot |C\cap Y_{\rm start(I)}|/(qp)+o(p).
 \tag{3}
\]
This holds simultaneously with probability 1−o(1), including truncated histories: subtract conditional means, use the bounded-increment martingale inequality at deviation p^{2/3}, then a polynomial union bound over the intervals and phase sets. The initial Y is fixed before the interval and all subsequent draws lie there. The bound is simultaneous in the finitely many ℓ and predetermined complexity bounds. The distribution can be conditioned on all earlier history and W's current decisions, so no assumption on W's strategy is needed.

Take fixed β=θ>0 so small that R(θ+2β)/q<ε, and split time into at most 2/β consecutive windows of length ≤βp. Suppose C_I is any bounded-complexity phase union per window containing at most (θ+2β)p+O(1) elements of its initial Y. Then
\[
 \sum_I\#\{i\in I:y_{i-1}\in C_I\}\le 4R\varepsilon p
 \tag{4}
\]
for sufficiently large p and sufficiently small b_{ℓ+1}. To see this, split each window into complete groups of R consecutive rounds starting with a reset, discarding O(R) boundary terms. For any one residue, the high outputs in C_I are at most the inputs in C_I at that residue plus 2ζp, by (2) for N_{ℓ+1,d}. The other outputs come from low draws or the exact-ℓ rounds. Starting with the reset and iterating over the R residues bounds the total by R times the number of low hits and exact-ℓ occurrences plus 2R²ζp per window and O(R) boundary terms. Sum and use (3), the choice of β, and ζ≪βε/R. The large constants in C_I may depend on q and b_ℓ but not b_{ℓ+1}.

## 4. Joint regularity and two tests

For each window take f_I=1_{Y_{\rm end(I)}}. There is a common phase partition P with bounded complexity, refining the final P_ℓ, and decompositions
\[
 f_I=h_I+e_I+u_I,\quad h_I=E(f_I\mid P),\quad
 \|e_I\|_1\le\eta,\quad\|\widehat u_I\|_\infty\le\nu(P),\quad |u_I|\le1 .
\]
Here η>0 is arbitrary, and ν(P)>0 any specified function of the complexity. Indeed begin with P_ℓ. Given P, refine until all projection residuals have Fourier magnitudes ≤ν(P): any larger coefficient permits adding its phase and a fine enough dyadic mesh that the sum of projection energies increases by ≥ν(P)²/4, by approximating its character uniformly within ν(P)/2. Total energy is ≤2/β. If the gain from P is ≤η², stop, taking e_I the difference of the two projections and u_I the final residual. Otherwise restart with the new partition. Both the number of restarts and the complexity are bounded in advance.

Call an index clean when h_I(y_{i−1})≥θ and both y_{i−1} and s_i are at phase distance >ρ from every P-boundary. The union of cells with h_I<θ has at most θp elements of final Y and therefore ≤(θ+2β)p+O(1) of initial Y. By (4) and by distinctness of all s_i and y_{i−1}, fewer than 6Rεp indices are unclean for ρ sufficiently small depending on P.

Construct nonnegative even kernels K₀,K₁ of mean one with nonnegative Fourier coefficients, each supported where all phase distances to 0 in P are <ρ. Use the normalized autocorrelation of the set of shifts within a sufficiently small radius on every phase. Its density μ is bounded below by pigeonholing the phase cube and taking differences within a cell, so the kernel has peak K(0)=∑|\widehat K|=1/μ≤U(P). For K₀ first choose radius ρ/4. Then choose K₁ so narrow that
\[
 K_1(v)>0\quad\Longrightarrow\quad
 \sup_w |K_0(w+v)-K_0(w)|<a/4,\qquad a=\delta^2/10^5 .
 \tag{5}
\]
Indeed the defining set for K₀ changes by density O(mr)+O(m/p) under shifts of phase sizes ≤r on m coordinates, by interval boundary counting. Use the same observation to choose a bounded-complexity Q refining P so finely that K₁ changes by <a under shifts within any Q-cell and K₀ by <a/4. Take U to bound both peaks.

For either kernel K and any subcollection J of clean rounds, let B_i be a set changing by at most four labels per round, and let
\[
 W_K(J,B)=\sum_{i\in J}\sum_{u\in B_i} K(s_i-u)f_I(x_i-u).
\]
Then
\[
 W_K(J,B)\ge
 \theta\sum_{i\in J}\sum_{u\in B_i}K(s_i-u)-\tau p^2,\qquad
 \tau=\theta a^2/100. \tag{6}
\]
Indeed on the support, x_i−u=y_{i−1}+s_i−u is in the same h_I-cell as y_{i−1}, so h_I contributes at least θ. The total e error is at most (2/β)ηp², by fixing v=s_i−u, using distinct y_{i−1} in each window, and summing with mean-one K. For u_I freeze B_i in subblocks of at most λ₀p rounds within each window. This costs at most (4λ₀+o(1))Up². There are ≤4/λ₀ subblocks for λ₀<β. Expand K in characters; at each character the bilinear form in u_I(x_i−u) costs ≤ν(P)p² by Parseval and Cauchy–Schwarz, since the x_i are distinct. Thus the remaining cost is ≤4Uν(P)p²/λ₀. Choose η first, then λ₀ and ν(P) as functions of P's complexity so the three costs sum to <τp². This is compatible with the preceding joint regularity construction. We use only the pre-W fresh set and pre-W active set for B_i.

## 5. Exhausted signs and virtual departures

Write F_i,A_i for the fresh and active sets immediately *before* W's move at i. Define
\[
 g_i=K_0*1_{F_i}
\]
with normalized convolution. These functions are even and decrease pointwise, by symmetry and monotonicity of F_i.

First, except for at most ap clean nonreset low W− rounds, one has g_i(s_i)<a at every such round. Otherwise take for J precisely those rounds with g_i(s_i)≥a, and B_i=F_i in (6). Any term of positive weight counted on the left corresponds to an eligible fresh label in the same P_ℓ-cell as s_i, since P refines every earlier P_ℓ, s_i is away from boundaries, F_i is unchanged by W−, and the final Y of the window is still available when B moves. There are fewer than κ_ℓ p such labels, since level ℓ was not chosen or exceeded. Thus
\[
  \theta ap|J| \le (U\kappa_\ell+\tau)p^2,
\]
giving the claim when Uκ_ℓ<τ. In the bookkeeping below, on such a clean low nonreset W− round with g_i(s_i)<a, call the physical deletion of −s_i a **virtual departure**. Its replacement −a_i is still recorded as an ordinary admission.

Second, fewer than 5ap W+ rounds have g_i(s_i)≤2a. Indeed, for such a list of m indices, every later s_j was in F_i. Hence
\[
 2apm\ \ge\sum_{i<j}K_0(s_i-s_j)\ \ge (m^2-Um)/2 .
\]
The last inequality follows from the nonnegative Fourier coefficients, taking the constant coefficient of the full double sum and removing the diagonal. This implies the assertion for large p.

Consequently, at a future W+ index j with g_j(s_j)>2a a virtual departure label v=−s_i, i<j, cannot lie in any Q-cell containing u with K₁(s_j−u)>0. Indeed g_j(v)≤g_i(v)=g_i(s_i)<a, whereas shifting v to u and u to s_j changes g_j by <a/4 at each step, by (5) and the choice of Q.

## 6. Accounting and contradiction

Each high exchange is included in M_{ℓ+1}. Record all other physical admissions as B, including the initial exceptional B ticket if present, and all other physical departures except virtual ones as D′. Denote the cumulative virtual departures by E. At every time t the physical active indicator is
\[
 A_t=B_t-D'_t+M_{\ell+1}(t)-E_t .
\]
Here the subscript t denotes time after round t, with pre-W sets denoted instead by A_i in the preceding sections; when testing at j always use the time just before j.

Mark the positive admissions s_i of every W+ opening and every low W+ service. A low W+ service records one departure but also one marked admission. All other recorded departures cost at most
\[
 (1/R+\varepsilon+6R\varepsilon+a)p+O(1)
\]
in total, from resets, exact level ℓ, unclean rounds and the §5 exceptions. Since the threshold was reached and each opening adds two tickets, there are ≥δp/4−1 openings. Thus after matching all possible recorded departures to marked or unmarked admissions no later than each departure, at least δp/4−1 minus the displayed error marked admissions remain.

Use the following particular matching. In each Q-cell match D′-departures greedily to any unpaired recorded admission in that cell up to and including the current round. The number of unpaired departures up to any time is at most the maximum positive prefix excess of D′ over B in this cell, which is at most sup_t |M_{ℓ+1}(t)(C)| by the displayed identity. Hence in each cell the final surviving earlier admissions at time t are at most
\[
 A_t(C)+E_t(C)+2\sup_u|M_{\ell+1}(u)(C)|. \tag{7}
\]
Discard from the surviving marked admissions the unclean ones, resets, and those with g_i(s_i)≤2a. By the bounds above there remain N≥δp/8 indices J for large p. Each is a W+ with fewer than κ_ℓ p legal service tickets in its level-ℓ cell: either no service was selected or its level was below ℓ.

For a fixed j in J compare its earlier marked survivors to A immediately before j. In any cell whose labels contribute positive K₁ weight, there were no previous virtual departures by §5. Thus by (7) and (2), all earlier survivors with positive weight inject cellwise into those physical tickets except at most 2ζp. K₁ changes by at most a within a cell. It follows by the same positive-definite double-sum estimate as above that
\[
 \sum_{j\in J}\sum_{u\in A_j} K_1(s_j-u)
 \ge (N^2-UN)/2-(a+2U\zeta)p^2 .
\]
On the other hand every positive term in W_{K₁}(J,A) corresponds to a service eligible at that time in the current P_ℓ-cell, as earlier tickets remain active through W+. Consequently (6) gives
\[
 \theta\left((N^2-UN)/2-(a+2U\zeta)p^2\right)
 \le (U\kappa_\ell+\tau)p^2 .
\]
For ζ<a/(2U) and Uκ_ℓ<τ this contradicts N≥δp/8 and the choices of a and τ.

## 7. Order of constants

Take R,ε,H and b₁ first. At level ℓ the constants through b_ℓ and κ_{ℓ−1} have been chosen. They bound the size and mesh of every possible P_ℓ and fix q. Choose β,θ,η, the regularity tolerance function and the resulting uniform complexity bounds for P,Q,U exactly as above. Now choose κ_ℓ small enough for the two tests, and b_{ℓ+1} small enough for all applications of (2), including the accuracy in (4). At ℓ=H the zero functions need no parameter. The finitely many bounds in (3) can then be made simultaneous. All choices use only c,δ, not any future data.

The contradiction rules out reaching the active threshold on this event. Thus for each opposing strategy the randomized response has positive success probability. In the finite perfect-information game with the stated stopping condition, backward induction gives a deterministic strategy: otherwise the opponent could force failure against every response, including the randomized rule. Finally if t labels have been visited including the initial 0, the elementary legal-choice bound is p−2t, giving c>0 throughout any fixed λ<1/2 for large p. The claimed sublinear formulation follows by taking successively smaller fixed δ.
