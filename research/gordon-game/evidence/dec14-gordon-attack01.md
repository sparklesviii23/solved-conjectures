# Gordon game: a direct terminal strategy against a diffuse opponent

Research note, 14 December 2026. This starts at the ordinary empty board, not a supplied cooperative prefix. It is a **restricted-opponent** theorem. It does not determine the Isbell winner. Indeed it applies to either designated seat.

## 1. Statement

There are absolute constants c, b > 0 so that for every sufficiently large odd prime p, either designated player, called A, can win the Gordon game in fewer than 0.91p plies with probability at least 1−exp(−bp) against the following opponent B. At each B turn there is a fresh uniformly random legal proposal. After seeing the proposal and the whole past, B may override the proposal by any legal choice, subject only to an **online total budget of c p overrides**. A can use the simple randomized strategy below. A deterministic strategy obtaining the same lower bound also exists. No independence of override decisions is required.

In particular the randomized strategy gives an exponentially small upper bound on the ordinary uniformly random opponent's probability of winning. Against any unrestricted strategy it gives a **dichotomy**, not an outcome: the opponent must either make a systematic deviation from uniform legal play or lose; see §7.

Use signed locations, negatives of ordinary partial sums. At signed location x, let D be the set of unused nonzero costs, Q the negatives of all unvisited signed locations. A legal move chooses

    d in D, q in Q, d−q=x,

spends d, erases q from Q, and changes x to −q. Put r=|D|/p=|Q|/p. A signed translation by −z changes x to x−z and Q to Q+z, not D.

A uses a uniformly random legal move on every own turn until the first A turn with about p/10 plies played (at least floor(p/10), at most floor(p/10)+1). No one can be stuck this early. At that instant translate any still-unused signed target to 0. In these coordinates put

    O = D ∩ Q,       I = Q ∩ (−D),       R = Q ∖ ((−D) ∪ {0}).

The exits from 0 are exactly O. From −q the direct move to 0 is available iff −q is still in D. Thus playing to q in R never lands on 0 and never gives B a direct shot at it. Once O is empty, a direct shot at it is a win: no subsequent deletion can create an exit.

Set δ=10^(−18). Until |O|≤δp, A chooses uniformly among pairs d in O and q in R with d−q=x. This is the **attack**. Every B choice remains an ordinary legal move, subject to the proposal rule only. Test the stopping condition on A turns. If A's specified menu ever fails, continue arbitrarily; such failure is included in the exponentially unlikely event. After that phase use the brief cleanup in §6.

## 2. A mixing estimate for a path with diffuse starts

The needed elementary tracking argument is given in detail because a claim that a typical pair of sets remains independent under adversarially chosen shifts would be false.

At a step the proposed pair is uniform on d∈U, q∈V, d−q=x, where either (U,V)=(D,Q) or (O,R). The modes at a fixed parity in a phase are fixed, with stopping allowed. Work while both marginal sizes and the proposed menu size are ≥λp for an arbitrary fixed λ>0. Use frequencies ξ∈F_p, normalized Fourier coefficients and normalized L². For f=1_U, g=1_V, means u,v and a weight w bounded by 1, put

    E_w(x) = p^(-1) Σ_d f(d) w(d) (g(d−x)−v).

For each fixed board and w, Parseval gives

    ||E_w||_2 ≤ max_{ξ≠0} |ĝ(ξ)|.

Consequently the discrepancy between the proposed expectation of w(d) and its mean on U is at most (|E_w(x)|+|E_1(x)|)/λ, by dividing by the menu size and using |Σfw|/p≤u. The same estimate with U,V reversed and shift negated holds for a weight on q.

The weights needed below are bounded local functions formed from a bounded number of membership tests at ±d+a (or ±q+a), with fixed shifts, multiplied by a character or by 1. Fix the mode of the current step. One preceding deletion from each set changes E_w by O(1/p) **uniformly in x**: only O(1) summands in each affected factor change, and the means change by O(1/p). Thus E_w at the current start can be evaluated on the *preceding* board up to this error. On that board the preceding proposal gave a candidate current location with each atom of its conditional law at most 1/(λp), since q determines the pair. The conditional expectation of the absolute value of the preceding-board E_w there is bounded by

    λ^(−1/2) max_{ξ≠0}|ĝ_prev(ξ)|.

Here g_prev uses the current mode but preceding sets. The actual location may differ if the preceding proposal was overridden; this costs at most 2 per override. At a phase change simply charge a bounded error for the first step. Stopping causes no conditioning issue: generate the preceding proposal whenever its own step is active, estimate on that (predictable) event, and allow one extra term if the next step is outside the phase. One can run the argument conditionally from the initial board of each phase.

For clarity, by the bounded-difference martingale inequality, at each fixed positive tolerance h the following assertions hold outside a probability exp(−Ω_h(p)), simultaneously for polynomially many specified local tests and every prefix of a phase. Cumulative absolute shift errors for those test means are bounded, per test, by

    C_λ (1 + (h+c)p + Σ_n Z_n),                                  (1)

where Z_n is the maximum absolute nonconstant Fourier coefficient over the membership indicators of all types defined in §3 (this controls U,V by a sum of at most 16 indicators plus the 0 exclusion). The random deviations of actual sums of bounded test scores from the sums of the corresponding proposed conditional expectations are at most C(h+c)p, by the same inequality applied to the fresh proposals and charging overrides separately. The latter also works with any predictable bounded multipliers. For (1) apply the inequality to the bounded absolute E_w values at the *proposed* locations, shifted one time index as above. All constants here and below are independent of p once the fixed cutoffs are chosen. Complex tests are split into real and imaginary parts. There is no claim that these estimates hold against a fully unrestricted adversary.

## 3. Tracking all triple intersections, not just densities

At u∈F_p let its four-bit type be

    t(u)=(1_D(u),1_Q(u),1_D(−u),1_Q(−u)).

Write ρ_a for the proportion of type a. Consider every test, 1≤l≤3, of the form

    H = p^(-1) Σ_w χ(w) Π_{j=1}^l 1[t(w+a_j)=b_j],               (2)

where χ is any character and the a_j are distinct; the b_j are prescribed types. The reference value is zero for χ nonconstant and Π_j ρ_{b_j} otherwise. Let L_n be the maximum absolute discrepancy from those reference values just before step n. In particular Z_n≤L_n. For each fixed λ and each desired final tolerance η>0 one can choose h,c and the initial discrepancy sufficiently small, all positive constants, so that L_n≤η throughout a phase of at most p steps under the above stops, outside probability exp(−Ω(p)).

Here is a proof. In the formal independent marginal update replace d by a uniform member of U and q by a uniform member of V. Ignore the exceptional point 0, which is handled just below. Write U*,V* for the corresponding sets of allowed types (before the separate zero exclusion). Each type b changes at one of its present bits: bit 1 is cleared with infinitesimal rate 1_{b∈U*}/u per p steps, bit 3 with 1_{b*∈U*}/u where b* interchanges the two sign pairs. Similarly bits 2,4 use V*,v. More precisely each listed rate is divided by p for a single step. Rates are zero at absent bits. Let J be the resulting 16-state forward matrix on type proportions (inflow minus outflow). Its entries are bounded in terms of λ.

For (2) the proposed first-order change is p^(−1) times the sum of the l coordinate actions of J on the corresponding arrays of test values. To see the error bound, expand the change as the sum of single-bit changes. Each affected term of pH has a bounded test weight on d or q, since w is then determined as ±d−a_j or ±q−a_j. Thus (1) applies. Two sites of (2) can have coincident absolute labels only for boundedly many w (for given shifts), and w+a_j=0 also affects boundedly many w. Their total proposed one-step contribution is O_λ(p^(−2)), by the marginal point-probability bound; this also handles an explicit zero exclusion. Simultaneous effects from the d and q deletions on a summand require ±d−a_i=±q−a_j. For equal signs this forces the current x=d−q to equal ±(a_i−a_j), which occurs only boundedly many times in the whole play because current locations are distinct. On those steps charge O(1/p) each. For opposite signs at most one pair on the current diagonal meets each such equality since p is odd, so the proposed effect is O_λ(p^(−2)). These bounds apply to actual summed updates by bounded martingale deviations (increments of pH are bounded) and the paid overrides.

For the product of the actual proportions used as reference, the first-order change is the sum of the same coordinate actions on the product, since each proportion changes by O(1/p) and the quadratic remainder is O(1/p²). This argument uses the single-site estimate with predictable factors bounded by 1. Subtracting and summing gives simultaneously over all tests, including every prefix,

    L_m ≤ L_start + C_λ(h+c+1/p) + C_λ p^(−1) Σ_{n<m} L_n.

The discrete Gronwall bound (iterate with factor 1+C_λ/p) proves the claim. More quantitatively the rightmost sum can be eliminated at a multiplicative cost exp(C_λ) on the other terms. In particular the cumulative errors in replacing the proposed marginals by independent uniform marginals in any fixed number of further local tests, after normalization by p, can also be made as small as desired.

All this proves factorization only across *distinct shifts*. The four bits at the same site need not remain independent in the attack phase. In particular for x≠0 every proposed menu then has size

    (|U|/p)(|V|/p) p + O(256 η p+1),                             (3)

by (2) with two sites. Similarly three distinct shifts give product counts with error ≤4096ηp+O(1).

## 4. The warm start

Apply this argument from the initial board, where all types except at zero are 1111. Use a fixed coarse λ such as 1/2 for the warm phase by the trivial legal lower bound. For any subset J of the four bits put m_J equal to the proportion with all those bits present. The independent uniform marginals now give

    m_J(n+1)−m_J(n) = −|J| m_J(n)/(pr_n)

up to errors whose cumulative sums over prefixes are arbitrarily small, by §§2–3. This is because each required bit has rate 1/r_n, with the coincident exceptions already paid. The deterministic reference r_n^{|J|} obeys the same relation up to O(1/p²), and starts within O(1/p). The same finite-step Gronwall estimate and inclusion-exclusion give arbitrarily accurate product-Bernoulli type proportions by the end of warmup.

One technical point is that choosing the target translates Q. For this one can run the warm-up estimate simultaneously in **every** translated coordinate system, with Q replaced by Q+z and x by x−z for each z∈F_p. The initial exceptional labels are then among 0, ±z, so all initial errors are still O(1/p). The genuine proposed pairs are just translated via q→q+z. Distinct starts are preserved, not all required to be nonzero during warmup. A union bound over p translations is harmless. In particular, after choosing any unvisited target and translating it to 0, r=.9+O(1/p) and

    o=|O|/p=.81+o_*,  i=|I|/p=.81+o_*,
    |O∩R|/p=.081+o_*,

with all initial discrepancies and the errors denoted o_* as small fixed constants as needed for the next phase.

## 5. Retiring the exits

Operate in A–B rounds, throughout r≥.1 with the threshold tested at A turns. At a pre-attack state write a=|O∩R|/p. In an attack move d∈O, q∈R let J=1[−d∈Q], H=1[q∈O]. Then

    p Δo=−1−H,       p Δi=−J.                                  (4)

Indeed d≠q since x≠0. Also q∉−D, so the only possible I loss is −d. Every B move leaves 0 unvisited because q on A's turn lay in R.

At B's turn the proposed uniform marginals give expected decrements 2o/r and 2i/r in the two *counts*, using values just before that move. Replacing these by the round's initial values costs O(1/p). The double-count exception d=−q in the I decrement affects at most one proposed pair for each x, with total normalized effect O_λ(1/p). The local-test bounds show the summed errors after division by p can be made arbitrarily small over all prefixes, also with predictable factors bounded by 20. In particular r falls by 2/p per round and, if t numbers rounds starting at zero, we have for any such prefix

    o_t/r_t = o_0/r_0 − Σ_{j<t} (1+H_j)/(p r_j) + err,
    i_t/r_t = i_0/r_0 − Σ_{j<t} J_j/(p r_j) + err.               (5)

One may replace r_j by r_{j+1} in the sums at O(1/p) total cost. The ratio calculation uses only the B-step approximations, leaving A's choices in (4) exact.

To justify the broad menus without circularity, stop on reaching o≤δ, or r<.1, or i/r>.95, or any discrepancy bound failure or insufficient menu. Use a fixed underlying λ=10^(−22) in the preceding tracking argument. At every pre-stop A turn o>δ and |R|/p≥.005−1/p. At every B turn the full legal menu has both marginal densities ≥.1−1/p. Thus by (3) a sufficiently small constant discrepancy tolerance guarantees all the required menu sizes, including right before a possible first failure. Equations (5) keep i/r≤.91; choose warm errors, tracking discrepancies and the errors in (5) small enough, for example ratio errors below 10^(−8), and the shift discrepancies below 10^(−26). This order is legitimate: first fix δ and λ, then the tolerances, then the maximal initial errors for the attack and the permitted positive override fraction and martingale tolerances, then the warm errors to achieve the initial bounds. There is no bound on the size of p needed for practicality.

The first ⌊.001p⌋ rounds fit before the desired stopping threshold even by the trivial per-move change bound. During these rounds a≥.05 by the warm estimate (one move affects at most four labels in this statistic). Each proposed A attack has conditional probability ≥.03 of H=1 by (3) applied also to U=O, V=O∩R. Thus at least 10^(−5)p of these rounds have H=1 except with exponentially small probability. Since J≤1, (5) then keeps

    (i_t−o_t)/r_t ≥ 5·10^(−6)

after those first rounds. Finally Σ 1/(p r_j) up to the last whole round above r=.1 converges to (log 9)/2>.9. Thus o has to reach the threshold first, still with r≥.1 (one can already stop the calculation at r=.11). At that time

    o≤10^(−18),   i≥5·10^(−7),   |R|/p≥.008,   r≥.1.           (6)

All claims of arbitrarily small errors above involve only fixed constants; the total failure probability is bounded by exp(−Ω(p)).

## 6. Cleanup and the last move

Allow two further blocks of up to ⌊10^(−11)p⌋ A–B rounds each. No continued independence is needed. By (3), its triple version and (6) the following estimates hold at cleanup entry, and they persist, with the stated slack, through both blocks by direct deletion counts:

* For x≠0 the menus D,R and D,Q at difference x have ≥10^(−4)p pairs.
* For u≠0 with −u∉D, and d∈O,
      #{g∈Q : g−u∈D, g+d∈R} ≥ 10^(−5)p.
  Indeed the shifts 0,−u,d are distinct (u≠0, d≠0 and −u∉D).
* For any u≠0,
      #{g∈I : g−u∈D, 2g≠u} ≥ 10^(−9)p.

For the persistence statement, take the raw pair and triple estimates at entry for **all** distinct shifts, not just labels currently in R. Every step alters one D and one Q entry, hence affects at most four candidate g in the triple and at most three in the last test at fixed shifts. The entry lower bounds before losses are respectively about .0008p, .00008p and .00000005p, with smaller fixed errors. The explicit exclusion g=u/2 costs at most one.

While O≠∅, A uses d∈O with q∈R whenever possible, breaking ties arbitrarily, otherwise any d∈D with q∈R. If the first attack in a round does not retire the last exit, take any d∈O still present and u=q, the just-used A destination in Q coordinates. Note that u is no longer in Q, but **u≠0 and −u∉D still hold**, which were the only hypotheses used for the displayed distinct-shift tests. At least 10^(−5)p possible B proposals have g∈Q, g−u∈D, g+d∈R. If played, they either retire d or leave it playable by A with q′=g+d∈R: the new current is −g, g+d≠g, and deletion from D cannot spoil the safety test. Thus every successful proposal not overridden retires an exit either on that B move or on the next A move. For different successful rounds the charged pairs (B move, next A move) are disjoint. The conditional probability at each opportunity is ≥10^(−5) since each menu has at most p choices. If this phase lasts the full block, the number of successful proposals is ≥10^(−17)p except with probability exp(−Ω(p)), by the same bounded-difference estimate (one can pad stopped trials by successes). This exceeds the initial exit count plus c p and the possible final one-step boundary loss for c sufficiently small. Thus A reaches a turn with O empty.

At that point A uses a direct shot to 0 if available. Otherwise A picks any d∈D with q=u∈R. Of B's proposed replies at least 10^(−9)p have g∈I, g−u∈D, 2g≠u. After one such reply the new current is −g, and −g∈D still holds since B spent g−u≠−g. A now takes the target 0. It has no exits as O was already empty. B could not take it because the A move was safe. With the same padded-trial estimate the second block supplies at least 10^(−21)p successful proposals if the game did not already end, outside probability exp(−Ω(p)). Take c<10^(−22) as well as the earlier constraints. The spare plies and rounding losses fit within 0.91p. This proves the asserted terminal result.

## 7. Quantifiers and limitations

The result includes explicit randomized moves for A; the estimates were uniform over every online B override policy, even one allowed to see the current proposed reply before overriding it. A pure A strategy attaining the same bound follows by backward induction on this finite perfect-information game with chance nodes: at A nodes choose a maximizing successor instead of mixing. This argument supposes A sees which overrides B made. If these are not announced, the randomized conclusion still holds unchanged; a pure strategy from the ordinary observed history alone is supplied below.

For the latter, or for a deterministic obstruction to an unrestricted opponent, replace A's own proposal estimates by online bounded discrepancy. At an A move, form all current bounded test increments on that proposal used in §§2–5: the increments of pH, the required single-site test scores with predictable factors, the H indicators, and the absolute preceding-board E_w values evaluated at the proposed next location for each possible next-mode test. The latter are exactly the terms used to control the next shift; the initial shift of each phase is paid separately. Include signs and real and imaginary parts. There are polynomially many tests, indexed by fixed shifts, types, characters, modes and (in the warmup) translations. A chooses a pair minimizing the sum of the exponential accounts
    exp(θ times cumulative centered score − C θ² times elapsed steps),
for fixed small θ and suitable absolute C. Here scores are centered at the uniform conditional proposal mean on the current menu, and accounts of stopped or unneeded tests can be left unchanged. The sum cannot increase, since the uniform conditional expectation does not increase by the elementary bounded-moment-generating-function bound. The resulting deterministic upper bounds on all cumulative deviations are O(log p/θ + θp); θ may be chosen after all tolerances, independent of p. Reinitialize for the next phase. The cleanup A moves never required randomness. This supplies the same probability bound without observing overrides.

Consequently if B is unrestricted and wins (or merely avoids the specified A victory through the horizon) against this deterministic version, then in some phase some **fixed indexed test of B's moves** must have a cumulative departure of at least a positive constant times p from its uniform legal conditional expectation by some prefix. The two cleanup success tests are indexed by fixed history-dependent rules (such as taking the least d still present), not by a demand that a fixed individual u repeat. Otherwise the same proof, including those tests, is deterministic. This is a necessary condition, not a contradiction: a fully adversarial strategy may well do that. The result is not a proof that either seat has a winning strategy in the unrestricted Gordon game.
