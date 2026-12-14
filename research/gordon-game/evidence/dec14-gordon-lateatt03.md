# Gordon game: a late target against adaptive local bias

Research note, 14 Dec 2026, lane 03. This strengthens the *restricted-opponent* opening result in attack01. It makes no claim that Black wins against unrestricted White: in fact either designated seat can do this. The proof uses the exit attack and favorable cleanup idea from lane 01. The new ingredients are a late unannounced target, propagation of correlations in fixed affine neighborhoods, and a protected cleanup reserve.

## 1. Statement and example

Use ordinary positions, so the current position v, unused nonzero costs D and unvisited locations Q (both sizes rp) have moves

    d in D, q in Q, q=v+d,

deleting d from D and q from Q and setting v=q. Initially v=0 and D=Q=F_p minus 0. The mover without a legal move loses.

Fix arbitrary constants m≥1, C≥1, b in (0,1], k≥1. There exist c,a>0 such that for all sufficiently large odd primes p, either designated seat A can win by .89p plies with probability ≥1−exp(−ap) against the following B, even with public phase announcements and full knowledge of A's policy.

* Through the warm and attack phases below, B makes fresh random proposals. In each phase B may use any fixed list of ≤m invertible affine maps on F_p, chosen at its start. Both lists are public at the time chosen: the warm list at the outset, and the attack list after seeing the new origin and the auxiliary mark field. Each proposal distribution on the current legal moves has individual probabilities ≤C divided by the number of legal moves. It is otherwise arbitrary subject to one symmetry: equal probabilities on moves with equal observed patterns. The pattern of (d,q) consists of the current membership bits in D and Q at all images of d and of q under the list; the attack list may inspect the auxiliary bit there too. In particular, observations at both signs and at any fixed finite set of affine offsets are allowed. The table of probabilities across patterns can change after every move, adaptively, arbitrarily and using the full history. The two endpoints need not receive product weights. Some patterns can be suppressed entirely. Each phase uses the coordinates in force there.
* During the two short cleanup blocks, instead require that every set of j legal moves receives conditional proposal probability ≥b(j/p)^k. No symmetry or upper bound is required for cleanup.
* At up to cp turns total, B may replace the proposal, after seeing it, by an arbitrary legal choice. In particular neither the presence nor the location of these overrides is a probabilistic assumption.

For example, at each B turn draw K fresh independent uniformly random legal moves, for **any fixed K**. B sees all their observed patterns and selects a slot adaptively using those patterns (not additional information about the identities within the classes); the entire game history up to these draws is unrestricted information. In cleanup the K proposed moves may be inspected in full. This fits with C=K,b=1,k=K, since each selected move is one of the proposed moves, identities in each observed class are exchangeable, and if all K samples hit a set, so does the selection. B may in addition override cp times, for example after inspecting all K identities. Another example uses any adaptive weights in [η,1] on the local patterns, η>0 fixed, however small. This is not restricted to tiny perturbations of uniform selection.

Statements about conditional proposal probabilities include conditioning on all prior public play and announcements and on the opponent's own prior private information. A uses fresh independent randomness. A deterministic policy attaining the same guarantee also exists; see §8.

## 2. A local mixing lemma

Work within one phase. The state at a field site is a letter comprising the D,Q indicators and possibly an additional unchanged mark bit. Include the identity in the fixed family G of affine maps, and all maps needed for A's proposal tests. Let g bound |G|, a fixed constant. For invertible affine maps ψ and φ, say their labels are L-close when ψφ^{-1} is a composition of length ≤L of members of G or their inverses, including the empty composition. Here equality means equality as maps, not equality at a point. The set of L-close neighbors of each map has size bounded only in g,L.

Consider all observations

    H = E_t χ(t) Π_i 1[state(ψ_i(t))=a_i],                     (1)

with at most j distinct invertible affine maps ψ_i and χ an additive character. Throughout, E_t is the p-point mean. The discrepancy Δ(j,L) is the maximum absolute value of

* H for nontrivial χ;
* for χ=1, H minus the product of the unweighted means of the factors in each group, for any partition of the list into groups such that maps in different groups are not L-close.

Coincident maps in a product can be merged or, for incompatible letters, the product is zero. Means for observations of only some bits are recovered by a bounded sum. The trivial bound for all discrepancies is 2.

Fix a point cap K_0/p. Suppose that except for a bounded number of designated exceptional steps, the conditional move distributions through this phase have this cap and the equal-pattern symmetry for G. Exceptional steps are arbitrary; overrides are counted separately and act *after* proposing. Bounded here may depend on all fixed constants but not p. A phase can stop predictably before any violation of these requirements. Then given j and η>0, one can choose J≥j and L≥0 and an initial accuracy η'>0 and override bound c>0, all fixed, so that

    Δ_start(J,0) ≤ η'  ⇒  Δ(j,L) ≤ η                             (2)

except for probability exp(−Ω(p)), simultaneously at all times in the phase, including the board immediately after its last move. More generally the starting condition may be Δ_start(J,L_0)≤η' for any fixed L_0; the concluding separation is then L_0+L. The choice of L,J,η',c does not depend on L_0 or the number of bounded exceptional steps. We give the estimates to justify the uniformity and the order of all parameters.

On each nonexceptional proposal, write the probabilities along the diagonal as

    p^{-1} Σ_{a,b} w_ab U_a(d) V_b(d+v),     0≤w_ab≤K_0,      (3)

where U,V are indicator functions of the G patterns of the individual endpoints, including legality bits. There are boundedly many a,b. Empty cells have coefficient zero. For the formal single-coordinate drift in (1), a deletion of the D bit at ψ_i(t) is assigned rate

    p^{-1} Σ_ab w_ab U_a(ψ_i(t)) E V_b,

and the Q bit rate is defined by interchange. These rates do not need their own common normalization.

For a fixed coordinate of (1), writing d=ψ_i(t), the single-bit change multiplied by p is a bounded function F(d) formed from current letters at a fixed list of invertible affine images of d, the character pulled back by ψ_i^{-1}, and the transition at the bit. Thus the difference between conditional expected p times that change and the formal marginal prescription is a bounded combination of

    E_{a,b,F}(v) = E_d F(d) U_a(d) (V_b(d+v)−E V_b).

The Q case uses the opposite displacement. On any fixed board, the L² norm of this function of v is at most the largest absolute nonconstant Fourier coefficient of V_b by Parseval and |FU_a|≤1. This is bounded by Δ(g,0) in its nontrivial-character component, irrespective of the separation parameter; below we use that component of Δ(g,L') for the current required L'. Changing one D and Q site changes each E_{a,b,F} by O_{j,g}(1/p) uniformly in v, since all maps are invertible.

The displacement v of the current move is the preceding landing. On the board immediately before the preceding proposal, that landing as proposed has conditional point probabilities at most K_0/p when that step is nonexceptional. Its conditional expectation of |E_{a,b,F}| (on this preceding board) is thus at most sqrt(K_0) times the preceding nonconstant Fourier discrepancy of order g. The bounded-difference martingale inequality, summing *absolute* errors at these proposed locations, gives for every fixed tolerance h>0 and every prefix a bound

    sqrt(K_0) Σ_n FourierDiscrepancy_n(g)
      + O((h+c)p) + O_{j,g}(1+#exceptional steps)             (4)

for the sum of the absolute errors for this coordinate and pair of patterns, except with probability exp(−Ω_h(p)). An override of the previous proposal costs at most 2, the first step costs a constant, and the one-step board change was just estimated. Use the proposal whenever the preceding step is active; an unused last sample only enlarges the absolute-error upper bound. Current coefficients w_ab need not be fixed in advance. Apply (4) to every individual pattern pair, then multiply by K_0. The number of choices of fixed affine maps, characters, observations, groups and prefixes is polynomial in p at every fixed maximal order, so a union bound works. The actual changes of pH conditional on each proposal's draw differ in sum from their proposed conditional means by O_j((h+c)p) with the same probability guarantee by the bounded-difference martingale inequality and direct charging of overrides. This works also with predictable bounded multipliers, in particular products of other current group means.

Terms where a given t has two equal ψ values occur at only O_j(1) points t, since distinct affine maps coincide at most once. The conditional probability to affect one of these points is O_{j,K_0}(1/p) on each regular step. A simultaneous D and Q effect on one summand requires ψ_l(t)−ψ_i(t)=v. For different slopes there is at most one t for each pair, handled as above. For equal slopes v has a fixed value, hence occurs at most once in the episode because all current positions are distinct. Consequently the error of using only single-coordinate effects, in the sum of drift estimates for H, is O_{j,K_0}(1/p) plus the previously charged exceptions and martingale errors. Quadratic terms in the change of a product of group means cost O_j(1/p) in total.

The formal drift adds only the g pattern maps composed on the left of ψ_i in the affected group. The single-letter difference after clearing a bit is just a difference of indicators (or a bounded sum thereof), not a change to the other j−1 tests. A new map can reduce the separation of groups by at most 2. For nonconstant characters apply the corresponding Fourier discrepancy to these extended lists. For group products subtract the single-group drifts each multiplied by the unchanged other means; the same current scalar coefficients appear on both sides. Thus, over any time interval of the phase and all its prefixes, with D_{j,l}(n) denoting the discrepancy at time n,

    D_{j,l}(n) ≤ D_{j,l}(a) + O_{j,g,K_0}((h+c)+(1+#exceptions)/p)
      + (C_* j/p) Σ_{a≤s<n} D_{j+g,l−2}(s),                  (5)

for l≥2 and interval start a. The Fourier discrepancy of order g in (4) is absorbed in the last sum, up to a boundary term. Importantly C_* depends only on g,K_0 and the fixed alphabet, not j. Indeed (3) has boundedly many terms, the rates add the same fixed-size list at each coordinate, the coordinate score has magnitude at most 1, and the first-order product rule uses each coordinate once. The larger order-dependent constants for collisions and martingale tolerances occur only in the additive error.

Iterate (5) on time intervals of at most p/(4g C_*) steps, increasing C_* to ≥1. At depth h' the residual from the trivial bound 2 is at most

    2·(1/(4g))^{h'} Π_{i=0}^{h'−1}(j+i g) / h'!,

by ordered strict summation. This tends to zero, by the ratio test, for each fixed j. For the finitely many intervals choose required starting orders and starting accuracies backwards, choosing a large enough depth for each required order and increasing the separation budget by twice that depth going forwards. Then choose the common martingale tolerance and allowed override fraction sufficiently small. This proves (2).

Two consequences will be used. First the menu D,Q on a regular displacement v has size (r²+O(η))p, using two sites t,t+v whenever the translation by v is outside the chosen finite word ball. The exceptional v belong to a set of bounded size, and each occurs at most once. The same statement holds for any two single-site sets defined by letters, with the corresponding product of densities. Second the marginal drift calculations, including all single-coordinate formulas for any fixed finite list of tests, have cumulative errors as small as desired, by choosing the Fourier tolerance in the lemma and h,c small enough. All assertions hold also at a putative first stopping board, since only prior steps contribute to its discrepancies.

## 3. Warm phase and positive local patterns

A plays uniformly at random among legal moves until the first A turn with at least floor(.8p) plies made. Then r=.2+O(1/p). During warm, the lemma applies from the all-present state apart from the exceptional site 0; every fixed-order initial discrepancy is O_J(1/p). Use a provisional cap K_0=1000(C+1) for regular steps, and stop if a regular legal menu has <.02p elements. The lemma at the prior board rules this out except for exponentially small probability if its accuracy is sufficiently good. Exceptional displacements, as in §2, do not need this cap. We still need legal moves to exist at them.

For each fixed v, the number of pairs d in D, d+v in Q starts at least p−2. Each live pair is killed on a regular proposal with conditional probability ≤2K_0/p. Actual counts decrease by at most two per step. For all p choices of v, the bounded-difference martingale inequality and the scalar recurrence L_{n+1}≥(1−2K_0/p)L_n in conditional expectation give ≥γ_0 p survivors throughout, for some γ_0>0 depending only on C, except with exponentially small probability. More explicitly, each prefix of the proposal centered errors has absolute value ≤hp outside this event; iterating the lower recursion, the accumulated geometrically weighted errors are ≤2hp by summation by parts. Exceptional steps and overrides cost at most two each. Choose h,c small compared to exp(−2K_0). This holds up to a possible first failure and precludes even an exceptional stall. The same survivor argument will be used later for sets of witnesses whose members are each vulnerable at only a bounded number of endpoints and for which one deletion kills boundedly many witnesses.

At the end of warm we also have, for each compatible prescription on at most 8 bits D(ψ(t)) or Q(ψ(t)) with invertible affine maps ψ, ≥γ p values of t satisfying it, with fixed γ>0 depending only on C and g. Compatibility means not prescribing opposite values to the same bit and map; merge duplicate requirements. To see this, first take the prescribed bits all present. Their initial density is 1−O(1/p), and the preceding survivor estimate applies. For any pattern σ with zeros let F_σ be its fraction. Its single-step formal drift is bounded below by

    −K_1 F_σ/p + [A turn] · (.1/p) Σ_{j zero in σ} F_{σ(j→1)},     (6)

with e.g. K_1=16K_0. Death terms have per-coordinate rate ≤K_0/p. The nonnegative gain from clearing any specified coordinate on a regular A move is at least .1/p times the precursor density: its uniform proposal has w_ab=p/(menu size)≥1 on every pair of legal endpoint patterns, including pairs not occurring on that diagonal, and opposite marginal mass r≥.19. The prescribed terms are directly products of partial-bit tests, so the proof of §2 applies by linearity. Errors cumulative over prefixes are arbitrarily small, including exceptional and override costs; distinct bits at the same affine map in D and Q are handled by the same simultaneous-effect estimate. Induct on the number of zeros, reserving successive intervals of e.g. floor(.05p) steps each. A positive lower bound for each precursor throughout an interval yields a fixed positive lower bound for the pattern by its end and thereafter, by geometric summation of (6) (at least .02p A turns in the interval). Choose warm tolerances and c afterwards. This proves the assertion simultaneously for all the fixed-order prescriptions.

## 4. A fresh origin and transfer of mixing

At this A turn choose a target w∈Q, change coordinates to v−w, Q−w, keeping D. Thus now 0∈Q and the current position is nonzero until the target is entered. Choose w so that the maps t and t+w, and also −t and t+w, have separation beyond the warm conclusion required for order two. Only a bounded number of w are forbidden, since the word ball is finite. Consequently, writing all sets henceforth in the new coordinates,

    O=D∩Q,      I=Q∩(−D),      R=Q∖((−D)∪{0}),

both |O|/p and |I|/p differ from r² by <.0004. In particular |O|≤.041p and |R|≥.158p for large p. The labels O are exactly the exits from the target. A move to u∈R gives no immediate access to that target, since −u is already spent. Each of O and I can only decrease and one step decreases |R| by at most one.

Independently mark each field label with probability .1, publishing the mark set S. With exponentially high probability |R∖S|≥.135p. The compatible 8-bit counts from §3 persist under changing coordinates, and whenever we additionally require a single mark at an affine image, at least γp/20 witnesses remain, simultaneously by bounded-difference concentration.

We justify using §2 in the attack despite the change of coordinates. Enlarge the new generator family to include the warm one, the translation by w and sign reversal, in addition to the attack tests and the identity. The warm conclusion can be required at any fixed order and accuracy chosen before p. An unmarked new observation on j maps pulls back to one on at most 2j old maps (the Q maps translated on the left by w). Old maps in different groups remain separated to warm radius L_w if new groups were separated beyond L_w+2 in the enlarged family. Expand the partial old letters by summing over finitely many completions. The independent marks multiply predicted joint and separate means by their individual probabilities up to O_j(1/p) for coincident labels. Conditional on the prior state, changing one mark changes any weighted mean by at most 2j/p. Thus bounded-difference concentration for all fixed-order tests simultaneously gives the required starting discrepancies for the attack, at initial radius L_w+2. The new finite list of B tests can even be chosen after the marks are public, because these simultaneous estimates are over *all* the fixed-order maps. The required attack starting orders and accuracies were independent of L_w; there is no parameter cycle.

## 5. The protected rows

At target designation, label three fixed sets

    U=D∖Q,     P=Q∩(−U),      B_0=R∩S.

During the attack a U-label stays protected while its cost is unused. A P-label g stays protected while g is unvisited and its cost −g remains unused. A B_0-label stays protected while unvisited. A normal attack move chooses d∈O and q∈R∖S: it cannot touch U, nor a surviving P (its opposite cost is in U and g cannot be in R), nor B_0. In the next displays U,P,B_0 mean their surviving versions. At phase entry, for every u≠0 and every d≠0 with d≠−u, each of the following counts is ≥γp/20:

    #{e∈U:e+u∈B_0},                                          (7)
    #{g∈P:g−u∈U},                                            (8)
    #{g∈P:g−u∈U, g+d∈B_0}.                                 (9)

For example (9) prescribes D at −g and g−u and not at −g−d; Q at g and g+d and not at −g and g−u, with g+d marked and nonzero. Distinct affine slopes coincide at only one site, and the same-slope prescriptions do not conflict exactly because u,d,d+u≠0. Formula (7) uses e in D but not Q, e+u in Q with −e−u not in D, and a mark. Formula (8) is the corresponding subpattern of (9). A bounded number of individual zero-label exclusions is harmless (decrease γ if needed).

Throughout the attack, until r<.10, stop provisionally if a regular B legal menu has <.005p elements, so on regular B proposals the cap K_0/p applies with the same K_0=1000(C+1). Every witness in (7)–(9) survives regular A attacks automatically, and is at risk at only a bounded number of positions on B moves. Conversely at most a bounded number within each given test can be killed by a move. Thus §3's survivor argument gives a constant γ'>0 such that all these counts stay ≥γ'p throughout, with exponentially high probability if c is small enough. This is independent of the attack cutoff δ to be chosen below: only B's regular proposal cap, the initial γ, a bounded number of exceptional displacements on either side and the cp overrides entered the estimate. One may use the conservative one-step loss rate 8K_0/p and charge up to 8 per exceptional move. We will use (7) at exceptional A turns. Formula (8) also guarantees a legal move at every exceptional B turn. The assertions apply at any first stopping board.

## 6. Attack

Choose the small fixed δ>0 as in §7. While |O|>δp, A uses a uniformly random legal pair with cost in O and landing in R∖S at regular displacements; at exceptional displacements use any move from (7) with u=v. In all cases the new location is in R, so B cannot enter the target on its next move. Since every regular A move depletes O by at least one, there are at most .041p+O(1) rounds until the attack stops. A full round is one A move and the following B move, unless B has already lost. Until then r≥.115 and |R∖S|≥.05p by the crude per-step loss bounds, for large p.

Apply §2 with an overall regular point cap max(K_0,100/δ)/p and regular displacements defined by the resulting word ball, using a provisional stop if the specified regular A menu has size <.02δp. The two-site estimate gives ≥.05δp−o_*(p) on every regular A turn and ≥.115²p−o_*(p) for the ordinary legal menu on every regular B turn. Here o_* is an arbitrarily small fixed error fraction, chosen after δ. This precludes both menu stops, and §§4–5 preclude failure at the bounded exceptional turns, outside an exponentially unlikely event. Phase changes incur at most a constant number of boundary terms in the mixing estimate. No illegal play was assumed: a proposed strategy always falls back to an arbitrary legal choice if its specified menu fails, and the probability of ever using that fallback, or of A being stuck, has just been bounded.

## 7. Finishing

Choose 0<λ<min(.001,γ'/1000), put ρ=b(γ'/2)^k, and choose 0<δ<λρ/100. Allow two further blocks of at most floor(λp) A–B rounds each. No mixing or upper point cap is needed for these blocks. By direct loss bounds, (7)–(9) all retain at least γ'p/2 witnesses throughout them even if the protected labels are used arbitrarily.

First, while O is nonempty, A uses any available move with cost in O landing in R; failing that, A uses (7). After A lands at u∈R, fix any remaining d∈O, so d≠−u. On B's turn (9) now gives a proposal set of probability at least ρ. Any such nonoverridden choice reaches g with g+d in B_0 and spends g−u in U, so unless d was already retired by this choice, the next A can attack with d and a safe landing. Indeed g+d≠g and its opposite cost was already absent. Consequently, grouping rounds in disjoint pairs, the chance of a proposed success guaranteeing at least one retirement in the pair, save an override, is ≥ρ conditional on the past: if the first move already retires an exit there is nothing to prove. The bounded-difference martingale inequality gives >λρp/4 such successes in the first block outside an exponentially unlikely event, counting trials after completion as successful. This dominates δp exits plus cp overrides if c is small enough.

Second, after O empties, A enters 0 whenever legal, winning immediately since exits cannot be created by subsequent deletions. Otherwise keep using (7) to give B safe starts u. By (8), excluding the one label 2g=u, B's proposal with probability at least ρ reaches g leaving −g still available (the exclusion ensures g−u≠−g); the next A enters 0 and wins. The lower bound uses the ample slack in the loss estimates in the choice λ<γ'/1000. One more trial block suffices even allowing cp overrides, by the same inequality. Total plies are bounded by (.8+.082+.004)p+O(1)<.89p.

## 8. Quantifiers

The fixed positive γ in §3 and γ' in §5 can be chosen first from the regular warm and B caps and finite pattern size; next choose λ,ρ,δ; then the attack mixing orders and tolerances, followed by the required warm orders and tolerances and finally c sufficiently small to meet all tests. The number of exceptional turns is finite independently of p, even if it depends extremely badly on the constants. There are only polynomially many tests for fixed orders. All failure probabilities are exp(−Ω(p)) with constants depending on the fixed inputs only.

The guarantee holds against adaptive B with the announced lists and fixed class constraints, even if B knows A's future policy. Randomness for A is not needed for the existence claim. In this finite-horizon perfect-information stochastic game, include the remaining override budget, the announced marks and the policy's phase as public state, and count a failed fallback or overrun as loss if desired. At each A randomization one can take an action maximizing worst continuation instead, including the public marks. B may select any allowed proposal law at its turns and see the proposal before deciding on an override. Backwards induction (or infima for B's laws) therefore has deterministic A value at least that of the randomized policy.

This does not cover an arbitrary chooser inspecting K candidate identities throughout, an unboundedly changing collection of affine tests, a fully deterministic adversarial reply, or unrestricted Isbell.
