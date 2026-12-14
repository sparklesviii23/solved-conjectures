# Gordon game: against a chooser of two full proposals from the opening

Research note. This is a terminal strategy against a restricted opponent, **not** a solution of unrestricted Isbell. Dependencies: twolp01.md for the one-round lemma; kpost01.md §§4–7 for the protected terminal attack (with its §3 replaced here). Nothing from the earlier finite-neighborhood regularity proof is needed.

## 1. Result and parameters

Use the ordinary move rule in F_p: with current point v, choose a remaining nonzero increment d in D with x=v+d in the set Q of unvisited vertices. Delete d and x from their respective sets and move to x. Initially v=0 and D=Q=F_p minus 0. A player unable to move loses.

Fix any positive integer K. There exist fixed r,c,a>0 such that for all sufficiently large odd primes p, one designated player A, **in either seat**, can win within (1−r/2)p plies with probability at least 1−exp(−ap) under the following restrictions on the other player B:

* Up to the first turn of A with at least floor((1−r)p) plies played, on every turn B can inspect two fresh independent uniform legal moves and select either, by any adaptive strategy. B can inspect full numerical identities, use arbitrary calculations, and retain all private past information.
* From then on B can similarly select among K fresh independent uniform legal moves.
* Optionally B may override at most floor(cp) of these selections by any legal moves, even after seeing the proposals; in this variant declarations of overrides are public.

The post-warm argument permits the more general upper-cap then lower-subset-mass laws in kpost01.md. In particular for K=2 this is one and the same two-choice opponent from start to finish, with no local-neighborhood or score-monotonicity assumption. The number two matters in the static proof; allowing K in the last Θ(p) plies does not show K>2 in the warm phase.

Fix K, then choose r sufficiently small relative to K and absolute constants as in §6. Throughout, as a function of p, all tolerances are fixed positive constants. For the warm phase set

    u=r/2,     g=r^12000 .

We refer to |D|/p=|Q|/p as w, always ≥u during warm play. We will obtain arbitrarily small Fourier and cubic uniformity errors, and simultaneously lower bounds r^10000 for the densities of all compatible ≤8-bit affine patterns. In particular this works at accuracy much finer than these pattern lower bounds. First fix the desired cubic error ε>0, then a very small Fourier parameter τ>0 (small enough for twolp01 with u and fixed C₀=200/u), then still smaller cumulative error and override tolerances. Finally take p sufficiently large. The probability estimates have the stated exponential form, with all implicit constants allowed to depend on these fixed parameters.

## 2. The warm energy and the round policy

Apart from a possible single starting move of A and one final B move, use rounds B then A. For current D,Q write f=1_D−w and h=1_Q−w. Normalized averages E and normalized Fourier coefficients are used on F_p. For a real bounded array f let

    U(f)=E_{z,s₁,s₂,s₃} ∏_{ω∈{0,1}³} f(z+ω·s)
        =E_s ∑_ξ | Fourier(f(·)f(·+s))(ξ) |⁴ .

The second formula follows by expanding the two-dimensional faces by orthogonality. In particular U is nonnegative. Define

    Φ₀=∑_{l∈{f,h}}∑_{ξ≠0} (|l̂(ξ)|−τ)_+²,
    λ=8τ²/ε,             Φ=Φ₀+(λ/4)(U(f)+U(h)).                 (1)

The notation with f,h counts the two stocks separately even when equal. Stop the warm estimates at the first pre-round board with Φ≥τ² or any legal row M_v=Q∩(D+v) of density below g. Initially, even after an arbitrary first A move, Φ=o(1) and all rows have density 1−O(1/p). Before stopping every nonzero Fourier modulus for either indicator is ≤2τ, and U(f)+U(h)≤ε/2.

Use the inverse Fourier transform of the thresholded coefficients (|f̂|−τ)_+ sgn(f̂) at nonzero frequencies, and add λ(G_f−E G_f), where G_f(z) is the average cube product with the basepoint z fixed and its own factor omitted. Call the resulting real array F₀. Similarly obtain H₀ from h. Divide both arrays by

    L=2λ+∑_{l∈{f,h}}∑_{ξ≠0} (|l̂(ξ)|−τ)_+

to obtain F,H bounded by 1 in modulus. Then L≥2λ, and L=O(1) before stopping by Cauchy–Schwarz, since O(τ^−2) frequencies cross threshold by Parseval. The marginal mean m in twolp01 is

    E_D F+E_Q H = [Φ₀+τ(L−2λ)+λ(U(f)+U(h))]/(wL).              (2)

In particular for Φ≥τ²/8 this is ≥τ, choosing τ sufficiently small compared with ε. Indeed Φ≥τ²/8 dominates 2τλ. A round spending d,a in D and x,b in Q has

    ΔΦ=−(2L/p)[F(d)+H(x)+F(a)+H(b)] + O_{τ,ε}(p^−2).           (3)

For the Fourier part, the derivative of (|z|−τ)_+² is twice the soft threshold vector, which is Lipschitz, and only O(τ^−2) coordinates can be active at one end or the other. For U, each of the eight vertices contributes the same derivative by reflecting cube coordinates. Centering subtracts E G_f. Terms involving at least two changes cost O(p^−2) since any two distinct cube corners are pairwise independent, a change of the centered indicator has L¹ norm O(1/p), and all factors are bounded. The arrays F,H and L change by O_{τ,ε}(1/p) in uniform norm in a round: for the cube derivative every non-basepoint argument is uniform even conditional on the basepoint. These assertions also hold at the first stopped board by a single-step perturbation.

Call a point v regular on the pre-round board if |M_v|≥w²p/2. The start v of each round will be regular. Fix any B strategy for now. Given public history before its samples, let ν be its conditional law for x when the selected proposal is used, **before** possible override. When overriding, assign either proposal as nominal if necessary. This law is a two-sample selector law, since fresh samples are independent of prior records. After B moves to x the response A is drawn using the following table indexed by actual x, ignoring the override flag for the current round.

On regular x, if Φ≥τ²/8, use a maximizer in twolp01 §1 for ν and scores F,H, satisfying both marginal caps (100/w)/p averaged over the nominal x on regular rows, and the conditional atom cap p^(−1/2) at each such x. At smaller energy use the feasible policy of its §2. On irregular x, or if the drawn b=x+a has pre-round |M_b|<3w²p/4, replace the response by a uniform legal pair with |M_b|≥3w²p/4. The same rule is used on every x including overrides. All legal-pair tests exclude B's newly spent increment and vertex.

The set of b failing the stricter row test has size O_u(τ²)p by the Fourier assumption and Parseval, and each row has ≥gp options before exclusions. Thus the replacement is available and has conditional atom cap 3/(gp) for large p. Under the nominal law its total probability is O_u(τ²), by the B row cap 4/(w²p) and the regular responder marginals. Consequently, for sufficiently small τ depending on u,g:

1. Under nominal B, each A marginal has atoms ≤110/(wp) (the replacement adds at most O_u(τ²)/(gp)). The expected score differs from the nominal static score, in which irregular x have zero responder contribution, by O_u(τ²).
2. Conditional on each actual x the A response has atoms ≤2/√p.
3. Even after both moves, the actual b is regular for the next round since row sizes change by at most four. This applies to override rounds as well.

The table depends on the opponent's conditional law for this analysis, not on the unseen second proposal. The uniform strategy conclusion follows in §6.

## 3. One-round lag and the energy stop

Write 𝓗_i for public history just before B in round i, o_i for its public override indicator, q_i=E[o_i | 𝓗_i]. Up to any stopping time of our estimates, except with probability exp(−Ω(p)),

    ∑ q_i ≤ cp+ηp+O(1)                                        (4)

for any fixed η>0 by bounded-difference martingale concentration (Azuma), since ∑ o_i≤cp. The same concentration applies to any fixed finite or polynomial-sized family of bounded one-step errors, simultaneously on prefixes and hence intervals by taking differences. Actual and nominal conditional expectations of a bounded quantity of the current moves differ by at most twice its uniform bound times q_i. Indeed, sample B's proposal, possible override and a response random seed together; whenever no override occurs the nominal and actual actions coincide.

For the estimates that condition one round earlier, formally run the policy for one further round on the first stopped board (if reached before warm end); there all row-size lower bounds have only O(1/p) deterioration and the Fourier upper bound is 2τ+O(1/p). The cap construction of §2 still applies. No such round is required in actual play. After that extend tested variables by zero. This device avoids conditioning on whether an earlier random step triggered the stop.

Let W_i denote p times the energy increment in round i, uniformly bounded by a fixed constant by (3), and let G_i be its conditional expectation for the nominal selections at that board. If round i−1 is not stopped and Φ_{i−1}≥τ²/5, the next energy is ≥τ²/8, and

    E[G_i | 𝓗_{i−1}] ≤ O(q_{i−1}) .                            (5)

To see this, the nominal law of the preceding response endpoint v_i has atoms ≤C₀/p given 𝓗_{i−1}. Condition first on the nominal preceding actions. For each v_i the board at i differs by two further deletions in each stock from that at i−1; the normalized scores change by O_{τ,ε}(1/p), and v_i is regular. Use the robust version of twolp01 (3) from the preceding board and scores, with m≥τ by (2). The conditional nominal score at i is bounded below by the static value for its actual board minus O_u(τ²), irrespective of any choices of the conditional B law. Thus its average over preceding nominal actions is ≥τ/3−O_u(τ²). Here one can take the worst allowed board perturbation accompanying each v_i; the argument does not require conditioning B's hidden records on counterfactual histories. Replacing L_i by L_{i−1} costs O_{τ,ε}(1/p), and L_{i−1}≥2λ. Equation (3) gives a nonpositive average for large p. Replacing preceding nominal actions by actual actions costs O(q_{i−1}) for a bounded static-value upper bound on G_i, proving (5).

More explicitly, put J_i equal to the indicator of the preceding condition in (5), with J₁=0. On all intervals sum

    J_i(W_i−E[W_i | 𝓗_i]),      J_i(G_i−E[G_i | 𝓗_{i−1}]).

Each is a bounded martingale difference at the indicated step, the second because J_i is 𝓗_{i−1}-measurable. Consequently by (4),(5) and E[W_i | 𝓗_i]≤G_i+O(q_i), throughout the stopped process ∑ J_i W_i over any interval is at most O((η+c)p)+O(1), with exponentially high probability. Until the first stop this prevents Φ from rising to τ²: consider the interval after it last crossed τ²/5 from below, allowing two boundary steps O(1/p), and take η,c small enough compared with τ² and the fixed constants. If the row stop occurs first, the estimate holds until that stop as well.

## 4. Survival and creation of mixed witnesses

Here an affine bit is a prescription that D or Q, evaluated at t↦αt+β with α≠0, has a specified value in {0,1}. A compatible list does not demand opposite values for the same map on the same stock; remove literal repeats. Delete from consideration the O(1) arguments t where two different maps on the same stock happen to coincide. This will also be done for lists obtained by changing some prescribed zeros to ones. All counts are thus determined by at most eight maps; the total number of lists is polynomial in p. Let n_i be the count divided by p of arguments realizing one such list at the start of round i. One full round changes the count by O(1) before division by p.

We detail the estimate for B hitting a tested label, as a crude bound 4/(w²p) throughout warm play would give survival too weak for the terminal proof. For any one of the maps for the list or a specified precursor list, let J⊆D or J⊆Q be the currently realized labels at a prescribed positive bit. Its normalized density is precisely the corresponding list density n, since the map is injective. In the D case put

    E_i(J)=|E_d 1_J(d) 1_Q(d+v_i) − w n| ;

in the Q case exchange roles and reverse the shift. Simultaneously for all these tests and prefixes until stopping,

    ∑ E_i(J) ≤ O_{u,C₀}(τ)p + O((η+c)p)+O(1),                  (6)

with exponentially high probability. Indeed freeze the board and label set one round before. A round changes membership of only O(1) arguments t, so this substitutes O(1/p) pointwise error. For the frozen sets the L² norm in uniform v of the centered convolution is at most 2τ by Parseval and the other stock's Fourier bound. The preceding nominal law of v_i has the stated atom cap, so the corresponding mean absolute error is at most 2√C₀ τ. Charge actual preceding overrides by O(q_{i−1}) as before. The martingale difference for this nonnegative bounded test from its expectation given 𝓗_{i−1}, stopped with the predictable preceding flag and the formal extra round, proves (6). The first round costs only O(1). Hitting nearby time-dependent subsets thus needs no union bound over arbitrary subsets.

For each positive bit of the current list the expected witness death count caused by nominal B is at most

    2 (w n_i+E_i(J))/(w²/2) ≤ 4 n_i/w + 4 E_i(J)/u².

A nominal A deletion costs in expectation ≤110 n_i/w per bit by the unconditional marginals. All these bounds refer to the pre-round witnesses, so double charging is harmless. Actual conditional costs have additional O(q_i). All list counts therefore have the lower recurrence

    n_{i+1} ≥ (1−1000/(w_i p)) n_i + gain_i/p + error_i/p,      (7)

where we can take gain_i=0, and cumulative sums of error_i on all intervals are bounded below by −[O_{u,C₀}(τ)+O_u(η+c)+o(1)]p simultaneously. Here and below martingale differences for actual one-round changes are absorbed by the same union bound. This formulation also permits a nonzero gain as follows.

If a list has a prescribed zero, choose one and replace it by a one to get its precursor of density n_i^+. Every B deletion hitting that precursor label realizes the required new zero, apart from collateral deletions. Its nominal probability is at least

    (w n_i^+ − E_i(J))_+² ≥ (w n_i^+)² − 2 E_i(J),

because two independent samples hitting the set force such a choice, and the row density is at most 1. This is a gain of one new witness on success, since the map is injective. A different positive bit in the same stock cannot be damaged by that deletion by our exclusions. For a simultaneous B deletion in the other stock, the difference of its Q map and its D map must equal v_i at that argument. If the affine difference is nonconstant at most one argument can cause this, costing O_u(1/p) conditionally in the nominal law. If constant, the whole round may be discarded, but this happens at most once per pair of maps because starting vertices are distinct. Any A deletion spoiling the newly born argument has conditional probability O(1/√p) by the conditional response cap at each x. Actual overrides again cost O(q_i). The new argument was not among the witnesses counted at the start, so one may use

    gain_i=(w_i n_i^+)²

in (7), with the same type of cumulative lower error. Nonnegative gains may also be omitted on all or part of a time interval.

The recurrence is up to the first stopping board inclusive as an output, with the same simultaneous error bound. Iterating it costs at most twice the indicated error tolerance by summation by parts since the products of subsequent factors increase to 1. The product of survival factors over all rounds is at least (r/2)^2000 for large p, by log(1−x)≥−2x for small x and ∑1/(w_i p)≤log(2/r) (w decreases by 2/p per round). On the first half of play use a fixed absolute lower product, independent of r. In particular every all-present pattern starts with density 1−O(1/p) and remains well above g for sufficiently small r and the chosen successive errors. This excludes a row-size stop, since every row is such a pattern with the maps D(t),Q(t+v).

Induct now by number of zeros during the first eight intervals of floor(.025p) **rounds** each. All w_i≥.49 there. All-present patterns have a fixed positive lower bound at all these times. If patterns with j−1 zeros have a fixed positive lower bound β through interval j, each pattern with j zeros gains at least (.49β)² per round there in (7). Even including subsequent survival through half time and errors, it therefore acquires a fixed smaller positive lower bound through that remaining time. For rigor choose each successive bound at most half of .024(.49β)² times the first-half lower survival product, and then make common tolerances small enough for all eight finite steps. These bounds are independent of r; τ may be taken small afterwards. From half time through warm end apply the full survival product again. Since r was chosen sufficiently small compared with the absolute first-half bounds, this gives density ≥2r^10000 for every pattern at the end of full rounds. A possible last B move costs O(1/p) per count and similarly negligible Fourier and U changes. On the simultaneous good event the entire warm phase succeeds with each density ≥r^10000, U(f)+U(h)≤ε, and nonconstant Fourier moduli ≤3τ. This proves the warm assertions with exponentially small failure probability.

## 5. Choosing the target and replacing the exceptional-row bound

At the first A turn after the threshold, write D,Q for the warm stocks, of density w=r+O(1/p). For f=1_D−w and B=1_Q we have

    E_z ∑_ξ | Fourier(f(t)B(t+z))(ξ) |⁴
      = E_s E_z | E_t f(t)f(t+s) B(t+z)B(t+s+z) |²
      ≤ E_s max_ξ | Fourier(f(·)f(·+s))(ξ) |²
      ≤ U(f)^(1/2).

The equality expands correlations, the first inequality is Parseval on the convolution and the normalized L² bound of 1 on B(·)B(·+s), and the last is Cauchy–Schwarz. The same holds for f(−t). Hence for sufficiently small ε and τ, there is z∈Q such that after translating positions by −z (not costs),

    D0=D,   Q0=Q−z,   O0=D0∩Q0,   I0=(−D0)∩Q0,
    R0=Q0 minus ((−D0)∪{0})

have the desired densities and nonzero Fourier errors: those of O0,I0 are as close to r² as desired, R0 is as close to r−r² as desired, and every nonconstant coefficient is as small as desired. Indeed Markov's inequality applied to the two fourth-power sums excludes fewer than rp/2 targets, and adding w B(t+z) handles the mean part of D. Mixed-pattern lower bounds transfer, since translating each Q map preserves compatibility within its stock.

We do not have to assume all but a bounded number of shifts have uniform two-site counts. For any fixed tolerance κ>0, throughout the attack there are at most κp turns with a legal row smaller than r²p/2. To see this take any D'⊆D0, Q'⊆Q0 obtained by deleting ≤6r²p members from each. On any X of shifts of density s, by the Fourier bounds,

    E_{v,d} 1_X(v) 1_{D'}(d) 1_{Q'}(d+v)
         ≥ (r²−12r³)s − O(τ+1/p).

Indeed use the initial count w²s+O(τ), subtracting separately the losses due to each deletion set paired against the other initial stock. Each loss is ≤6r² w s+O(τ), by Parseval and Cauchy–Schwarz using the maximum nonzero coefficient of the opposite stock. Taking X to be the exceptional shifts proves s≤κ for small enough τ. Current positions are distinct and row sizes nonincreasing, so the final subsets of any reached prefix control the total exceptional steps of that prefix. The bound holds even for fully adaptive deletions. Taking κ small compared with all later tolerances permits direct charging as in the following section.

## 6. Closing the game

Use kpost01.md §§4–7 with the following substitutions:

    γ = r^10000,     γ′=r^(20000+100K),    b=1,    k=K.

Use its λ,ρ,δ,L locally in those sections, unrelated to the notation in (1). The upper atom bound for K proposals is K divided by menu size, and the lower probability for any j-element subset is at least (j/p)^K. These hold even with adaptive selection, before an override. The number of reserve scales is O_K(log(1/r)), so kpost01 (2) holds for small enough fixed r. Its guard counts (3) at entry use only our mixed-pattern bound, and its reserve estimates use only the Fourier bounds on R0,O0. Its bounded exceptional-steps term M can everywhere be replaced by κp: that proof charges such steps by their count divided by p in the guard and test survival estimates (§§4–5), and never needs individual regularity in the deterministic stall count or the finish. Choose κ and c small enough compared with the guard and reserve tolerances. During ≤3r²p rounds of attack the deletion condition in §5 holds (use floors for round budgets, or absorb O(1/p) into the same inequality). Thus the protected attack retires every exit and forces the terminal hit in at most (1−r/2)p plies from the start, outside probability exp(−Ω(p)). No attack assertion is needed for warm histories failing its stated entry conditions.

For clarity the choice order is K, then r satisfying the survival, first-half and scale inequalities, then the attack tolerances including κ, then ε, then τ, then the remaining cumulative errors η and override budget c. These choices are independent of p. In particular no choice of τ is required before selecting the post-warm guard thresholds. No lower bound on individual responder choices is used for witness creation: the *opponent* supplies the two-choice square bound, which is why even very small responder caps suffice.

Finally the proof constructed a best response given an arbitrary B strategy, averaged over its conditioned public-history laws. Against any mixed B strategy the same construction applies by conditioning on the public history and treating the hidden choices as private past information; histories of zero probability can be assigned arbitrary nominal laws. Thus for the finite win-by-deadline payoff, minimax gives one A strategy independent of B with the stated guarantee. Equivalently, after taking this value one can use backward induction at public A nodes and B proposal nodes: the legal future and remaining public override budget are determined by the public state, proposals are fresh, and B can minimize anew conditional on their identities. Unseen previous proposals are not additional state constraints. This does **not** require A to observe an unplayed proposal or to estimate the opponent's strategy in the actual game.

There is no contradiction with either seat being able to win against the specified opponent: the two players cannot both be the unrestricted responder in a single instance of this assertion.
