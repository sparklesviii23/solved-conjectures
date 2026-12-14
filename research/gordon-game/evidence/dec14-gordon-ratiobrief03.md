# Gordon game: forcing an escape from a two-choice ratio rule

Private 2026-12-14 checkpoint, pending audit. This yields an overlap property of a hypothetical White strategy, not a solution of Isbell's conjecture. Everything below uses ORDINARY (not signed) positions.

**Lemma.** Work over F_p, p a sufficiently large prime. Fix S⊆F_p*∖{−1} of size at least (p−3)/2. For each s∈S prescribe two nonzero entries r_s,t_s, possibly equal, with

    r_s + t_s = −1−s,

and r_s distinct as s varies. One player tries to obey the following restriction. Whenever their own previous increment was d and the opponent then played sd with s∈S, their next move must be r_s d or t_s d. No condition at any other turn is required. For each fixed ε>0 the opponent can force a violation within the first εp plies for every sufficiently large p, uniformly in the table. No unrestricted early terminal position occurs this soon if ε<1/3, by counting occupied positions and colors. We can take ε this small.

Equivalently, no strategy tree has this prefix property: arguing by contradiction, take an unbounded sequence of primes and arbitrary such tables with a deterministic strategy obeying the rule through εp plies regardless of opposition. All constants and subsequences in the argument are for that contradiction. Probabilistic choices by the opposing player are merely a proof of existence.

## 1. Collision mechanism

After a constrained player's move d let the current position be x and the prior position X=x−d. T,V are the colors spent and vertices visited (include zero in both). For any s∈S one may use q_s=r_s or t_s. Put q=d q_s. If

    q∈T  and  X−q∈V,

then the opponent cannot legally play e=sd. Indeed the reply with increment q is spent, and the other reply, with increment −d−e−q, lands exactly at the old vertex X−q. Thus each such s requires e∈T or x+e∈V. This is a two-step constraint at EVERY history of the strategy.

## 2. A plane observation

Let G⊂F_p² be of size ≤p, with points (u,v) having u≠0 (the u need not be distinct). Suppose no affine line contains Ω(p) points along our sequence, i.e. every line contains o(p), uniformly. For every fixed η>0, all but o(p) nonzero slopes a have

    max_b |G ∩ {(a u,a v+b):(u,v)∈G}| < ηp.                  (1)

Here is a self-contained group proof. Regard (u,v) as the affine map z↦uz+v, composition denoted by multiplication. If (1) fails, pass to a subsequence with a set J of Ω(p) affine maps of distinct slopes, each having Ω(p) products with G in G. The bipartite relation (j,g) with jg∈G has Ω(p²) edges.

There is X⊂J of size Ω(p) with |XX⁻¹|=O(p). For details, call two left vertices bad if they have fewer than λp common neighbors. Take the neighborhood U of a random right vertex; E|U|≥cp for fixed c>0 and the expected number of ordered bad pairs in U is ≤O(λp²), since |G|=Ω(p). With λ sufficiently small in terms of c and |G|/p, some U has size ≥cp/2 and ≤c²p²/128 bad pairs. Remove vertices with >cp/8 bad partners in U to get X of size Ω(p). Each x,x′∈X has Ω(p) intermediate left vertices j∈U good with both. Thus there are Ω(p³) paths x,g,j,h,x′. Along each,

    xx′⁻¹ = (xg)(jg)⁻¹(jh)(x′h)⁻¹.

For fixed x,x′ the four elements of G determine the path, so at most O(p) distinct products xx′⁻¹ occur.

Let P be the right shifts l with |X∩Xl|≥ρp for a sufficiently small fixed ρ>0. Then |P|=Ω(p): the sum over l of |X∩Xl|² equals the analogous sum for left shifts by rearranging pairs and is Ω(p³) by Cauchy and |XX⁻¹|=O(p). Contributions below ρp total at most ρp|X|². Each slope occurs O(1) times in P, because X has distinct slopes and each eligible pair for a given slope ratio fixes its shift. Also for every fixed k, |P^k|=O_k(p): write each l_i=x_i⁻¹ y_i with x_i,y_i∈X in ≥ρp ways. The tuple

    x₁, y₁ x₂⁻¹, …, y_{k−1} x_k⁻¹, y_k

determines the product and for a fixed list l₁,…,l_k determines all the choices. There are O_k(p^{k+1}) tuples and at least (ρp)^k for each product.

The symmetric set P must commute: otherwise P⁴ contains a nonidentity translation from a commutator and P⁶ all its conjugates by P, Ω(p) distinct translations. Multiplying by P gives Ω(p²) elements in P⁷. A commuting family with an element of slope other than 1 fixes a common point w. Then Ω(p²) pairs x,y∈X satisfy x(w)=y(w), since x⁻¹y∈P for so many. Hence Ω(p) maps in X, still of distinct slopes a, have b=w′−aw for one w′. Each sends Ω(p) points of G into G. For (u′,v′)=(au,av+b) the ratio (v′−w′)/u′=(v−w)/u, and each point pair determines a. Thus Ω(p²) point pairs share such ratios, forcing a line to contain Ω(p) points of G, a contradiction. This proves (1). The statement is invariant under fixed invertible affine changes of the two coordinates, with the action transformed accordingly.

## 3. Random color and vertex tests

Pass to a subsequence so that either the graph {(s,r_s):s∈S} has uniformly o(p) points on any affine line, or it has a segment of ≥κp points on one affine line for a fixed κ>0. In the first case use S′=S, q_s=r_s and κ=1/3. In the second case there is such a segment S′ on which

    q_s = αs+β,   αβ≠0.

Indeed r_s is injective, so its slope is nonzero. If its intercept is zero, replace it by t_s, with intercept −1. If this gives zero slope, that entire segment has choices −s,−1. The former immediately reverses the opponent's move and is illegal, and forcing two successive ratios from this segment repeats the original d (the only response each time is the negative of the preceding own increment). At fixed early depth a legal opponent ratio exists in that segment twice. This is impossible. In both remaining cases q_s is injective on S′.

Fix δ>0 sufficiently small in terms of κ and ε. At the first O(δp) plies have the opponent attempt to spend independent Bernoulli(δ) test sets P,Q of colors and destinations. Include zero in the test sets when sampled; zero already counts as spent. Do the tests in uniform random order within each set, first P then Q. If a target is already spent the test succeeds; if a target cannot be attained, record a failure. Play any legal move when the test needs no move or is impossible. Conditional on the sizes (≤2δp each with probability 1−o(1)) the orders are uniform samples without replacement, so each next target has failure probability O(δ), since T,V each have at most 9δp elements for large p. Thus with probability at least 3/4 at most Kδ²p tests fail for an absolute K. Fix T₀,V₀ when these tests are over, including a constrained move immediately following if needed. They each have size ≤10δp. Then |P∖T₀|,|Q∖V₀| ≤ Kδ²p on success.

For a potential row (d,x), d≠0, define the test set of moves

    A(d,x) = {e=sd : s∈S′, d q_s∈P, X−d q_s∈Q},    X=x−d.

Simultaneously, the following estimates hold with probability 1−o(1):
* Every row has at least (κ/2)δ²p entries and at most 2δ²p entries.
* For distinct X,X′, the two sets P∩(X−Q), P∩(X′−Q) have intersection at most 2δ³p. Likewise interchange P,Q.
* For two rows compare A_i and A_j on a common coordinate, either the color e or the destination y=x+e. If at most δ⁴p coincidences are possible for the P-test input and at most δ⁴p for the Q-test input (before applying the tests), the two sets on that coordinate intersect in at most 4δ⁴p entries.

Indeed in the last estimate the expectation is at most 3δ⁴p by independence on noncoincident entries, and all estimates follow by bounded differences with exponentially small failure per test. Each random membership bit affects at most two comparisons per pair because q_s is injective. There are only polynomially many rows and row pairs. These claims concern δ fixed as p grows.

Discard a bounded number of exceptional X values. Everywhere else, loss from P∖T₀ and Q∖V₀ is ≤(κ/4)δ²p per row. For example if m values X each lost ≥(κ/8)δ²p to P∖T₀, Cauchy and the second estimate give

    ((κ/8)mδ²p)² ≤ Kδ²p (2mδ²p + 2m²δ³p),

where |P∩(X−Q)|≤2δ²p holds by the same bounded differences estimate. For small enough δ this bounds m; the other failure type is identical.

Fix a realization meeting these requirements. Consider any o(p) additional plies, on any continuation of the given strategy. In a nonexceptional observed row, the collision mechanism now requires at least (κ/5)δ²p entries of A(d,x) hit by e∈T₀ or y∈V₀. Indeed the additional colors and vertices block o(p) entries per row. Hence there cannot be arbitrarily large families of such rows having the last intersection estimate pairwise on both common coordinates. For m such rows Cauchy on the disjoint color and vertex universes would give

    ((κ/5)mδ²p)² ≤ 20δp (4mδ²p + 8m²δ⁴p),

bounding m solely in terms of δ,κ when δ is sufficiently small.

## 4. Compression to lines

In the no-segment case (1) gives both required pairwise intersection estimates whenever d_i/d_j avoids a fixed o(p) exceptional set of slopes, independently of x_i,x_j. To check, write a=d_i/d_j and s′=a s+b for the common-color or common-destination comparison, with b=0 or b=(x_i−x_j)/d_j. Coincident P inputs require q_{s′}=a q_s; use (1) on (q_s,s). Coincident Q inputs require q_{s′}=a q_s+c with c=(X_j−X_i)/d_j. On a common color b=0, use (1) on (s,q_s). On a common destination b+c=a−1, so −1−s′−q_{s′}=a(−1−s−q_s); use (1) on (t_s,s). This last coordinate choice is invertible affine on the graph, and t_s≠0, even if t_s is not injective. Taking η=δ⁴ suffices. Along a single path the constrained player uses distinct d and distinct X. From o(p) further turns, chosen sufficiently numerous compared with the exceptional set size but still o(p), we can greedily take any fixed number of rows avoiding all exceptional slopes in both directions and all exceptional X. This contradicts the preceding bound. Thus the affine-segment case holds.

For q_s=αs+β, coincident test inputs on the two comparison coordinates require equality between rows of at least one of these four quantities:

    d,    x−(1+β)d,    βd−αx,    (1+α)x−(1+β)d.

This follows by writing the tests as αe+βd and X−αe−βd and then substituting e=y−x. No form vanishes identically: α,β≠0 and α=β=−1 would give a zero complementary entry. Consequently a maximal family with all four forms pairwise different on the respective coordinates has bounded size. Every observed row across all possible continuations in our extra time interval therefore belongs to a fixed finite union of lines

    d = D,     x = c d + C,

including exceptional X as c=1. The number of lines is bounded by M=M(κ,δ), and apart from slopes 0 and 1 there are at most three different slopes c. The family is chosen for the whole tree, not after an individual random continuation.

## 5. Escaping finite pencils by planting colors (simplification due to lane 01)

In fact the finite line cover is already contradictory, without a limiting argument on the distribution of replies. The number M of lines is fixed after δ is chosen. All constants below depending on M are negligible compared with p, but Mδ need not be small.

At an opponent landing z, the restricted reply h takes the new row to (h,z+h). A line x=c d+C, c≠1, prescribes the affine function h(z)=(z−C)/(c−1); a vertical line prescribes a constant. A line of slope 1 merely requires z=C. Denote the finite list of affine functions by h_j(z)=A_j z+B_j. Moves using a horizontal line c=0, or a vertical line, can occur at most M times in all, since both visited vertices and colors are distinct.

Choose an unvisited target y* outside all slope-1 exceptional landings, all horizontal constants C, and the values 2B_j. The plan is to spend the at most M colors h_j(y*) in advance, never visiting y*, then play to y*. Already unavailable colors, including zero, are skipped.

For a preparatory repositioning, from (d,x) take a legal e=sd with s∈S′. There are ≥κp−O(δp) legal choices; δ is sufficiently small in terms of κ. There are at most two possible replies h=u(s)d, where u(s)=αs+β or −1−s−αs−β. Hence for fixed (d,x) both h and the new landing x′=x+(s+u(s))d are affine in s. If either is constant in s, the resulting family of rows lies on a vertical or horizontal line. Unless this is a line of the cover, its intersections with the cover cost O(M) choices of s to exclude, since the other coordinate is nonconstant. If the line belongs to the cover, this response can happen at most M times in total, so we may simply retry after it. Ensure the repositioning never uses y*: exclude z=x+e=y*, and exclude x′=y* whenever x′ is nonconstant (the constant case already avoids y* by the horizontal exclusions).

To plant an unspent color l=h_j(y*), first reposition so x′+l is a legal landing for the next opponent move if l is still unspent and the response did not trigger a retry. For each nonconstant branch this costs at most |V| exclusions from the old visited set, and at most one more for x′+l=z, because this means h=−l. Also exclude x′+l=y*, all slope-1 exceptional landings for x′+l, and the O(M) values of x′+l at which any nonhorizontal affine reply would end at y*. Horizontal replies avoid y* by construction. Thus this step can be completed: there are at most two branches in the exclusions involving |V|, and all other exclusions are O(M) points. Play l, or skip it if already spent. Repeat. There are O(M) moves including retries.

Finally reposition to make e*=y*−x′ legal. If the starting x is one of the finitely many values B_j−y* for A_j=−2, first take a repositioning step keeping y* unused and retry; such starts occur at most M times. For each nonconstant branch exclude e* in the old spent-color set T, costing at most |T| exclusions, and ensure z is not an exceptional landing. It remains to forbid e*=e or e*=h. As a function of z each possible affine reply h_j gives at most one further exclusion per equality: y*−z−h_j(z)=z−x would be identically true only in the excluded A_j=−2 case, and y*−z−h_j(z)=h_j(z) only when A_j=−1/2 and y*=2B_j. Again the bounded exceptional responses can be retried. Play e* to y*. No line permits a legal reply on the resulting row, since every listed h_j(y*) was spent and slope-1 exceptional landings were excluded. This contradicts the cover within bounded further time and proves the lemma.

## 6. Application to virtual openings

Suppose there is a White win. Fix a White winning strategy, extended to all openings by using the scaled copy of the strategy after opening 1. For r∈F_p*∖{±1}, let g(r) denote White's winning third move after (r,1). Each (r,1,g(r)) is a losing board. Put S=im g.

Take any odd prefix of this strategy ending with a White move d. Its last move can serve as the real first Black move after real White opening rd, aligning the two currents by translation. In the real game the strategy's White response is s d for s=g(r). If s d is legal also in the virtual game, let u d be the next White move by the virtual strategy there. All real return or repeat violations by u d must involve the real-only first color rd or real initial position 0. Indeed the real positions rd, rd+d, rd+d+sd and colors d,sd are shared. Hence u d is legal in reality unless u∈{r,−1−r−s}.

Assume no such alignment survives through this additional virtual reply. Then the displayed restriction holds for EVERY such r and every permissible d in the White strategy. Also each s has at most two preimages: taking the virtual prefix (r,1,s), any overlapping losing triple (1,s,s g(1/s)) must violate it at the last letter. Otherwise its next virtual move would automatically be legal on the real board with opening 1 and first Black move s, because that whole real prefix is already a suffix and the virtual board merely omits one extra color and vertex. Therefore r is one of s g(1/s), −1−s−s g(1/s). Thus |S|≥(p−3)/2. Choose one preimage r_s per s, set t_s=−1−r_s−s, and note t_s≠0 by legality of the original triple. This contradicts the lemma.

It follows that for every sufficiently large prime, a hypothetical White win admits a virtual alignment surviving through real B₂ (move 4), with virtual prefix of o(p) plies. Here both real and virtual players following White's strategy are using that same scaled strategy. The statement does not provide compatibility thereafter or an actual Black victory. It concerns much more than a fixed global response map, but does not exclude unrestricted strategies by itself.
