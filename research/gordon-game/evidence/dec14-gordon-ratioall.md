# Gordon: arbitrary bounded tables on a positive density of ratios fail

Research note (14 Dec 2026), extending dec14-gordon-ratio03.md and dec14-gordon-ratio01.md. The ratio obstruction below has no assumption on sums, slopes, injectivity, or shared parameters. This does not give the unrestricted winner.

## 1. Generic ratio theorem

In the additive Gordon game on G=F_p use ordinary positions and colors. Record visited positions V and used colors T including zero. The restricted player can be either side. Immediately after a move of theirs of color d at position x, if the opponent plays e=sd, the next restricted color b must satisfy

    b/d ∈ M(s)   whenever s∈S.                              (1)

Here S⊂G* has size ≥κp, and each M(s)⊆G has size ≤K. All these data can depend on p. At other turns there is no restriction.

For any fixed positive κ, ε and positive integer K, no strategy obeying (1) covers all opponent moves through the first εp plies for all sufficiently large prime p. Equivalently, a violation can be forced in o(p) plies, uniformly in the prescribed menus. In fact the same holds starting after an arbitrary preassigned o(p) plies. The argument stays far enough from the end of the game that legal play without (1) is guaranteed by counting: at least p−|V|−|T| colors are possible.

One consequence: after any such prefix, for all but o(p) of the ratios s, the number of possible normalized restricted responses b/d somewhere in a positive-linear-depth strategy tree must exceed K, for each fixed K. Otherwise list the actual normalized responses at all those ratios. The statement is about all histories in the tree, not one history or a single depth.

Assume to the contrary a sequence p→∞ with an obeying strategy through εp plies from the starting prefix, ε<1/4. Fix such a deterministic strategy. At each row (d,x) above, the next opponent turn followed by the restricted reply will be called a round. The first row may be arranged by a bounded number of initial plies. The row d and the row x are separately distinct along any path.

Remove s=1,−1 and candidates u∈M(s) with u=0 or s+u=0, all irrelevant by legality. Apart from o(p) ratios all are available at the initial row, so empty menus cause immediate failure or can be discarded. Pass to a linear-size subset S′ with fixed menu length m, 1≤m≤K. Order the distinct entries as u_i(s) and put v_i(s)=s+u_i(s), 1≤i≤m. We further thin S′, keeping |S′|≥κ′p with fixed κ′>0 after passing to subsequences.

* Each u_i is affine, or its graph has uniformly o(p) points on every affine line. Indeed if the maximum line intersection has positive limiting superior after dividing by p, restrict to such an intersection on a subsequence.
* Each u_i has fibers of size ≤p^{3/4}, or has range size ≤p^{1/4}. Each v_i has fibers of size ≤√p, or has range size ≤√p. To obtain each dichotomy retain the larger portion split according to whether the value lies in a fiber larger than the specified threshold. All previously obtained properties persist.

## 2. Target coverage with a square-root residual

For sufficiently small fixed τ>0 in terms of κ′,K,ε, the opponent can visit any prescribed sets P,Q of colors and vertices except for O(√p) items in each, provided |P|,|Q|≤τp/20. This takes at most 2τp rounds. All constants may depend on τ,κ′,K. First use ⌊τp⌋ rounds targeting P, then another such phase targeting Q.

Within a phase, whenever a remaining target can be legally reached, take such a move. There are at most τp/20 such successes, since the unspent or unvisited set decreases. On failure sample s uniformly and independently from S′. Play e=sd if legal, and if not play arbitrarily. For analysis, sample s also on successes but ignore it there. Throughout these phases |V|,|T|≤5τp for large p. The expected number of samples per phase giving illegal e is ≤10τ²p/κ′. With probability bounded below, in both phases this number is ≤τp/20, by taking τ small.

Analyze disjoint consecutive triples of rounds. At a triple's start record (d,x) and let s,s′ be the first two samples. If all three rounds failed and the first two samples were legal, one of the following **potential** vertices must be an actual starting position at a failure:

* x+d v_i(s) for an i with v_i fibers of size ≤√p;
* x+d[v_i(s)+u_i(s)v_j(s′)] for an i of the other type and any j.

Indeed use the actual first response i in the first case, and the actual first two responses i,j in the second case. In either kind of displayed expression x+d W, the distribution of W has maximum point probability O(1/√p). For the second, fix s′; then

    W=(1+v_j(s′))v_i(s)−v_j(s′)s,

where v_j(s′)≠0. For each of at most √p possible v_i(s), at most one s can give a prescribed W.

For each fixed expression separately the multiset of its values over all triples is Fourier-uniform to error O(p^{3/4}) in every nonzero unnormalized frequency. Here are details. Write χ_ξ(x)=exp(2πiξx/p), φ(a)=Eχ_a(W); Parseval gives Σ_a|φ(a)|²=pΣ_z Pr(W=z)²=O(√p). At a nonzero frequency ξ the sum of the absolute conditional expectations over the triples is at most

    Σ_{d∈G}|φ(ξd)| ≤ √(p Σ_a |φ(a)|²) = O(p^{3/4}),

since the observed d are distinct and the two samples are fresh given the starting row. The deviations about these conditional expectations are bounded martingale differences; real and imaginary parts give total deviations ≤p^{2/3} with probability 1−o(1) simultaneously for all frequencies and all finitely many expressions. Triples are used precisely to ensure that no overlap of fresh samples is assumed independent. Fix a realization satisfying these estimates and the illegal-sample bound above.

If U⊆P remains unspent at phase end, every actual failure start x satisfies x+U⊆V_final, since no color in U was legally playable there. For U⊆Q left unvisited in the other phase, U−x⊆T_final. In either case let W₀ be the corresponding V_final or T_final. At least τp/5 triples in the phase have all three failures and both first samples legal. Each such triple contributes at least |U| incidences to W₀ by the potential lists. For any one list, Fourier diagonalization bounds the count of pairs (potential vertex z, u∈U) with u±z∈W₀ by

    τ |U| |W₀| + O(p^{3/4}) √(|U| |W₀|).

This holds for any retrospective U,W₀. Sum over ≤K+K² lists and use |W₀|≤5τp. Taking τ small enough to absorb 5(K+K²)τ² into τ/10 leaves |U|=O(√p). This proves the coverage claim without any distributional assumption on the chosen targets.

## 3. Compression of all subsequent rows

Take δ=τ/100. Use independent Bernoulli(δ) sets P,Q. Test each e=sd with s∈S′ at the row (d,x) on one input per choice i:

* For affine u_i=a_i s+b_i with a_i b_i≠0, use color z_i=d u_i(s)∈P. For the other affine cases use vertex w_i=x+d v_i(s)∈Q.
* For nonaffine u_i, if its fibers have size ≤p^{3/4}, use z_i∈P. Otherwise use w_i∈Q. In the latter case v_i has fibers ≤p^{1/4}, because each value of u_i in its range permits at most one s for a given v_i.

Among the affine vertex tests, 1+a_i≠0 since either a_i=0 or b_i=0, and v_i≠0. Thus all affine test functions are injective in e, and all individual test functions have fibers ≤p^{3/4}. At each e the m bits are distinct, since the u_i(s) are distinct and the two test sets are independent.

With probability 1−o(1), |P|,|Q|≤τp/20 and every row has between κ′δ^m p/2 and 2δ^m p passing e. For two rows, project their passing candidates to a common opponent color e or a common opponent destination y=x+e. If the number of common labels with even one shared test bit before the trials is ≤δ^{2m}p, the two passing sets on that coordinate intersect in at most 3δ^{2m}p labels. These statements follow by expectations and bounded differences uniformly over polynomially many rows and pairs: the sum of the squares of the per-bit change bounds is O_K(p^{7/4}) since each bit occurs at most 2Kp^{3/4} times in a comparison and the sum of occurrences is O_K(p). The tail at fixed linear deviation decays like exp(−Ω(p^{1/4})).

Fix such P,Q, and a history giving the coverage in §2. For the O(√p) missed vertices, the total loss in any row with vertex tests is O(p^{3/4}) since their fibers are ≤p^{1/4}. For the missed colors P₀, exclude a set of O(√p) exceptional row labels d, using

    Σ_{d≠0} #{s∈S′ : d u_i(s)∈P₀} ≤ |S′| |P₀|

for each i. Indeed each u_i(s) is nonzero. The exceptional labels are those with total color-test losses at least κ′δ^m p/8, counted across all tested color columns. This exclusion is global and independent of x.

Consider the entire strategy tree after that history for a further o(p) rounds, with the exact window chosen below. For every observed row with nonexceptional d, at least κ′δ^m p/4 passing candidates must have e or y already blocked by the color or vertex sets at the end of §2. Otherwise some candidate could be played legally, defeating all the replies. The new blockers since that phase cost only o(p) tests per row. By the intersection estimates, a family satisfying the comparison requirements pairwise on e and y has bounded cardinality M₀. In detail, for n rows Cauchy–Schwarz on disjoint color and vertex universes gives

    (nκ′δ^m p/4)² ≤ 10τp (4nδ^m p + 6n²δ^{2m}p).

Take τ small enough in terms of κ′ to absorb the second term. Here τ is chosen after thinning S′, whereas M₀ may depend on τ.

We next identify all exceptional comparisons. Use the two-graph affine incidence lemma (3) of dec14-gordon-ratio01.md, §2: if graphs H,H′⊂G*×G have size ≤p and uniformly o(p) points on each line, then for fixed η>0

    max_l |H′ ∩ {(r u,r v+l):(u,v)∈H}| < ηp

outside o(p) slopes r. Its proof there is self-contained. If just one graph is noncollinear in this sense and the other is on one line, the same conclusion is automatic without exceptional slopes.

For two rows let r=d/d′; comparison at common e or y gives s′=r s+l, where l=0 or l=(x−x′)/d′. Shared color tests require u_j(s′)=r u_i(s), using the two graphs (u_i(s),s), (u_j(s′),s′). The same is true for shared vertex tests at a common y since w_i=y+d u_i(s). For shared vertex tests at a common e one has v_j(s′)=r v_i(s)+(x−x′)/d′, so use the two graphs (s,v_i(s)), (s′,v_j(s′)). Each nonaffine case is covered since these are invertible affine transforms of the relevant original graph. Taking η=δ^{2m}/(2K²) leaves o(p) exceptional ratios, uniformly in x,x′. Include their inverses too.

For comparisons of two affine tests, equality on more than one common coordinate requires equality of two nonzero linear forms of the row variables. Indeed the constant terms on e and y respectively are

    b_i d,           b_i d−a_i x                (color);
    x+b_i d,         b_i d−a_i x                (vertex).

For vertex tests a_i=b_i=0 is impossible by u_i≠0. This exhausts all comparisons.

Take a maximal observed family avoiding the exceptional d, all exceptional ratios and all equalities between the finitely many listed nonzero forms on distinct rows. Its size is at most M₀. Every observed row is therefore on a fixed finite union of lines, or its color d belongs to a fixed exceptional set D₀ of size o(p). Include selected rows themselves in D₀ if needed. The lines arise by equating one form on a new row to a fixed value on a selected row; the extra exceptional d are the forbidden ratios times the selected d. All sizes are bounded uniformly over the tree and over the choice of window. In particular a bound M on the number of lines and a bound g_p=o(p) on |D₀| are known from the comparison estimates alone. We take the further window to have length ⌈√(p(g_p+M+1))⌉, so it is o(p) but much longer than g_p+M+1. Include a spare final round for the tests.

## 4. Destroying the resulting pencil

After an unrestricted opponent move landing at z, the restricted answer b would give the next row (b,z+b). Except when z belongs to a fixed finite set Z from lines x=d+C, every such answer must belong to D₀ or have the form

    b=h_j(z)=A_j z+B_j.

Indeed lines x=c d+C, c≠1, give h_j(z)=(z−C)/(c−1), and vertical lines d=D give constants. There are at most M functions. The horizontal lines x=C correspond to constant final positions z+h_j(z)=C. Choose a still-unvisited target y* outside Z, all horizontal constants and all 2B_j with A_j=−1/2. We will spend every color in

    D₀ ∪ {h_j(y*) : all j}

without visiting y*, then visit y*. This is possible as follows.

A repositioning round starts from row (d,x) and uses a legal s∈S′. Write z=x+sd, b=d u_i(s), x′=z+b. Avoid z∈Z and z=y*. Exclude z∈y*−D₀, costing o(p) values, so even an exceptional reply b∈D₀ cannot hit the target. Any actual such reply costs a retry. Any horizontal outcome also costs a retry. The total of both kinds of retries is ≤|D₀|+M in the entire procedure, by distinctness of colors and visited vertices.

All other possible outcomes may be confined to the affine menu columns with v_i(s) nonconstant, after excluding o(p) more ratios. Indeed a nonaffine column giving a nonexceptional answer on any one fixed line satisfies a nontrivial affine equation on its graph (s,u_i(s)): the map to (b,x′) is invertible affine. A constant v_i gives constant x′ and b varying injectively; its intersection with each nonhorizontal line costs at most one ratio. There remain at most K affine possibilities for x′, each nonconstant. Consequently we can require every nonretry x′ to avoid any prescribed set F of size ≤6τp+o(p). This costs at most K|F| ratios. The opponent's own legality costs at most 10τp+o(p) ratios. Choosing τ small in terms of K and κ′ guarantees such a repositioning; crucially the coefficient K, not M, multiplies the size of a spent set. We always include y* in F.

To plant l from the required list, skip it if already spent. Otherwise reposition, taking

    F={y*} ∪ (V−l) ∪ {y*−l} ∪ (Z−l) ∪ (y*−l−D₀)
        ∪ {w−l : w+h_j(w)=y* for some j}.

Here V is taken before the round. The last set has at most M members by the horizontal exclusions. Retry as above. If l is now spent, proceed to the next requirement. Otherwise l is legal as an immediate opponent increment: x′+l avoids the old V, differs from x′ since l≠0, and can coincide with z only if b=−l. In this latter event simply retry the preparation for this l; this event occurs at most once per l. The plant x′+l avoids y* and Z, and no possible answer to it can hit y*, whether from D₀ or a line. This spends l safely. At most O(|D₀|+M+1) rounds suffice.

For the final move, reposition with F={y*}∪(y*−T), with T taken just before the round. If the old start x=B_j−y* for some j with A_j=−2, first take an extra repositioning avoiding y* and start again; at most M such starts occur. At other starts exclude z satisfying either

    y*−z−h_j(z)=z−x         or         y*−z−h_j(z)=h_j(z).

Neither equation can be identical: that would require A_j=−2 and x=B_j−y*, or A_j=−1/2 and y*=2B_j, respectively. Hence only O(M) additional exclusions arise. After a nonretry outcome the color y*−x′ is unspent even accounting for both new moves, and y* is unvisited. Thus the opponent can reach y*. Every possible restricted response is now spent; this contradicts the finite-line cover of the whole tree. All moves are within the chosen window, completing the proof.

## 5. Scope

For the bounded-prefix shadow application use §6 of dec14-gordon-ratio01.md. The obstruction there is the special menu {a v_s, −1−s+b v_s}; the present result allows arbitrary menus. Nothing herein allows reusing a virtual history after conflicting actions. The proof bounds the number of normalized answers over a whole strategy tree, not the number of winning replies at any fixed board. No priority claim.
