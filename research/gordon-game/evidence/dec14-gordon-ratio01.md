# Gordon game: shadow continuation from every bounded odd prefix

Private research checkpoint. Joint method with lane 03; the model argument and affine-group input are from dec14-gordon-ratio03.md. This establishes a local extension for a hypothetical White strategy, not Isbell's conjecture. All positions in this note are ordinary (not sign-reversed).

## 1. The finite ratio-menu theorem

Fix a positive integer L and κ>0. In G=F_p for prime p, take nonempty sets A,B⊂G* of size at most L. Let S⊂G*∖{−1}, |S|≥κp. For s∈S let v_s∈G* be distinct, with

    b v_s ≠ 1+s       for every b∈B.                          (1)

Suppose a player tries to maintain the following rule throughout a strategy tree. Immediately after their own move of color d, whenever the opponent uses a legal color e=sd with s∈S, they reply with a color of the form

    a d v_s                (a∈A),           or
    −d−e+b d v_s           (b∈B).                            (2)

At other turns they are unrestricted. For every ε>0, this is impossible through εp plies for all sufficiently large primes. In other words the opponent can force a violation in o(p) plies uniformly for fixed L,κ. We take ε<1/4 so legality itself cannot run out. The restricted player can be either side and answers may depend on the full history.

The proof is by contradiction along a sequence p→∞ with strategy trees obeying (2). A row is the history immediately after a restricted move, recorded as the pair (d,x), with x the new position and X=x−d the previous position. In a single play d,x,X each takes distinct values. Let T be all used colors plus zero, and V all visited positions.

## 2. Affine-group input

We use this two-set form of §2 of dec14-gordon-ratio03.md. Let H₁,H₂⊆G*×G have at most p points each; suppose no affine line contains more than o(p) points of either, uniformly. Then for any fixed η>0 all but o(p) slopes r∈G* satisfy

    max_c |H₂ ∩ {(r u,r v+c):(u,v)∈H₁}| < ηp.               (3)

Here is the proof to make the two-set extension precise. Think of each point as z↦uz+v with composition written as multiplication. Otherwise, take J of Ω(p) distinct-slope maps, each having Ω(p) products with H₁ in H₂. Join j to g iff jg∈H₂. There is X₀⊆J of size Ω(p) with |X₀X₀⁻¹|=O(p). Indeed, for a random right vertex the expected neighborhood size is ≥cp. Pairs of left vertices with fewer than λp common neighbors appear together in the random neighborhood in expected number O(λp²). For λ sufficiently small there is a neighborhood U of size ≥cp/2 with ≤c²p²/128 such ordered bad pairs. Remove vertices having >cp/8 bad partners in U to obtain X₀. Each x,x′∈X₀ has Ω(p) vertices j∈U good with both, giving Ω(p³) paths x,g,j,h,x′. Along each

    xx′⁻¹=(xg)(jg)⁻¹(jh)(x′h)⁻¹.

For fixed x,x′ the four elements of H₂ determine the path. Different products require disjoint tuples, giving the claimed bound.

Let P be the right shifts l with |X₀∩X₀l|≥ρp for small fixed ρ. Then |P|=Ω(p), since Σ_l |X₀∩X₀l|² equals the same energy for left shifts (rearrange the four factors), which is Ω(p³) by Cauchy; small terms contribute ≤ρp|X₀|². Each slope occurs O(1) times in P since the elements of X₀ have distinct slopes. For fixed j, |P^j|=O_j(p): take l_i=x_i⁻¹y_i in at least ρp ways, x_i,y_i∈X₀. The tuple

    x₁, y₁ x₂⁻¹,…,y_{j−1}x_j⁻¹,y_j

determines the product l₁⋯l_j and, given its list of factors, all the choices. There are O_j(p^{j+1}) such tuples. The symmetric set P must commute: otherwise P⁴ contains a nonidentity translation by a commutator, P⁶ contains Ω(p) different conjugates of that translation, and |P⁷|=Ω(p²) by multiplying by P with its Ω(p) distinct slopes. Commuting maps with a member of slope other than 1 fix a common point w. Then Ω(p²) pairs x,y∈X₀ satisfy x(w)=y(w), so Ω(p) members of J have translation parts w′−r w for one w′. Every such member sends Ω(p) points of H₁ into H₂. The pairs it generates obey

    (v′−w′)/u′=(v−w)/u,

and determine the slope r uniquely. Having Ω(p²) distinct such pairs forces Ω(p) points on a single line in H₁, by grouping on the common ratio. This proves (3).

## 3. Tests and their costs

By subsequence selection there are two cases. In case I, no line contains more than o(p) points of {(s,v_s)}. Take S′=S. In case II restrict to a set S′⊆S of size ≥κ′p for a fixed κ′>0 where

    v_s=αs+β,       α≠0.

In case I set κ′=κ. Take small fixed δ>0 in terms of ε,κ′,L. The positive quantities implicit in bounds here can depend on κ′,L. Membership tests will use independent Bernoulli(δ) sets P,Q of field elements, with Q representing vertices. For case I or β≠0 use the following tests on e=sd, s∈S′:

    P input z=d v_s;       Q inputs w_b=X+b z (b∈B).          (4)

Attempt initially to spend all colors az with a∈A, z∈P, and to visit all vertices in Q. Whenever the tests for e pass and these attempts on their inputs succeeded, every response in (2) is unavailable. Indeed the first colors have been spent, and the second responses would land in Q at X+bz.

If β=0 in case II instead use only Q, with inputs

    x+(1+aα)e   (a∈A, 1+aα≠0),       X+bαe  (b∈B).         (5)

The omitted replies would immediately undo the opponent's move. Here all tested replies land on the specified vertices. In (5) discard the O_L(1) values of e in each row where two inputs coincide: the anchors x and X differ, and slopes within each anchor are distinct. The numbers m of tests per row entry in either recipe satisfy 1≤m≤2L+1. Each input coordinate is injective in e on a row, and the m tested bits at each candidate are independent.

Here are details of the initial attempts. With probability 1−o(1), |P|,|Q| are between δp/2 and 2δp, and all nonzero normalized Fourier coefficients of each indicator are o(1), by bounded differences and a union bound. On the unrestricted turns attempt the union of desired colors (if used) in uniformly random order, then Q in uniformly random order. If the desired item already counts as spent, or cannot legally be obtained, take an arbitrary legal move. These phases take O_L(δp) plies, ending in a row with fixed T₀,V₀ of size O_L(δp). There is a choice giving at most O_L(δ^{3/2}p) failed items, even with the correlations among the desired colors.

To see this condition on P,Q, and do not reveal the remaining random orders to the strategy. On any path, for all but o(p) distinct current positions x, each |aP∩(V₀−x)| and |Q∩(x+T₀)| is O_L(δ²p). This holds simultaneously for arbitrary final T₀,V₀ of the given size: convolution with the centered indicator of P,Q (or a nonzero dilation of P) has unnormalized ℓ² operator norm o(p) by Fourier diagonalization. Thus the squared deviation of the full count vector from its mean is o(p³). The same instantaneous estimates with current T,V consequently have only o(p) exceptions along any possible path. When the remaining target list has size at least δ^{3/2}p and the current estimates hold, conditional failure probability is O_L(√δ). The last δ^{3/2}p trials per list can simply be charged. Taking expectations proves the claim. In particular the sets

    P_bad={z∈P: some az has not been spent},   Q_bad=Q∖V₀

have size O_L(δ^{3/2}p) each, since each failed color spoils at most L base points. This argument avoids assuming independence between attempts on different multiples of one color.

## 4. Disjoint-test counting and compression

The following high-probability facts are imposed on P,Q before the preceding choice of attempt order. In each row, consider the passing candidates, viewed on any one of the injective coordinates e, y=x+e, or one of the tested inputs. Each coordinate set has size between κ′δ^m p/2 and 2δ^m p. For two rows on a common e or y coordinate, if at most δ^{2m}p coordinate values have even one comparison bit shared between the two inputs (before applying the trials), the two passing sets intersect in at most 3δ^{2m}p elements. For two rows on the same tested input coordinate, allow the shared bit defining that coordinate, and require at most δ^{2m}p exceptional coordinate values with any other shared bit. The intersection bound is then 3δ^{2m−1}p. These estimates follow by expectation and bounded differences: one membership bit affects at most 2m candidate comparisons and there are only polynomially many pairs. All constants δ,κ′,L are fixed here.

A row observed in the strategy tree over a further o(p) plies must have at least c_L κ′δ^m p passing candidates in one of the following bad sets, measured on the indicated coordinate:

* T₀ on e, or V₀ on y;
* P_bad or Q_bad on a tested coordinate of the corresponding kind.

Indeed otherwise one could make a legal move for which all replies are impossible. Additional items spent over those o(p) plies account for o(p) further blockers on e,y. If necessary take only rows leaving at least two plies in the assumed strategy horizon. The constant c_L>0 is fixed by the number of coordinates.

There cannot be more than a bounded number of observed rows satisfying all the pairwise comparison requirements above. For n rows charged to one common coordinate with exceptional set W, Cauchy gives, with h=0 for e,y and h=1 otherwise,

    (n c_L κ′δ^m p)² ≤ |W| (2nδ^m p+3n²δ^{2m−h}p).

Since |W|=O_L(δp) or O_L(δ^{3/2}p) respectively, the quadratic term on the right can be absorbed for δ small enough. This bounds n solely in terms of δ,κ′,L. Sum over the bounded list of coordinates.

For (4) the same-tested-input requirement is automatic up to O_L(1) coincidences whenever the two X values differ. On common z, the other inputs are X+bz. On common w_b, the remaining inputs are (w_b−X)/b and (1−b′/b)X+(b′/b)w_b for b′≠b. Comparison between rows of any such two inputs of the same test type gives at most one match, since equality identically would require equal slopes, then equal X.

In case I the e,y requirements follow from (3) outside o(p) exceptional ratios d_i/d_j, uniformly in the positions. Put r=d_i/d_j. On common e or y we have s′=r s+l, with l=0 or l=(x_i−x_j)/d_j, respectively.

* Coincident P inputs mean v_{s′}=r v_s. Use (3) on (v_s,s) with itself.
* Coincident Q inputs with indices b,b′ mean b′v_{s′}=rbv_s+(X_i−X_j)/d_j. On common e use (3) from (s,bv_s) to (s,b′v_s). On common y use (3) from (bv_s−1−s,s) to (b′v_s−1−s,s), since the first coordinate then scales exactly by r.

These are invertible affine transformations of the original graph and the first coordinates are nonzero by the hypotheses. Use η=δ^{2m}/(m+1)² in (3), then sum the comparisons. On one path all d are distinct and so are all X. Taking a number of additional rounds o(p) but sufficiently large compared with the o(p) exceptional slope count, greedy selection yields arbitrarily many rows passing the pairwise tests, contradicting the bound above. This eliminates case I.

In case II, for an arbitrarily chosen additional ⌊√p⌋ rounds, all observed rows across **every continuation** are in a fixed union of at most M lines in the (d,x) plane. Here M is bounded independently of p for the chosen δ,κ′,L. To see this, failure of any comparison requirement implies an equality of nonzero linear forms in the two row vectors drawn from a bounded list. Indeed two affine inputs compared as functions of the common coordinate can agree more than once only if their constant terms agree.

* For (4) on e the constant terms are βd and x+(bβ−1)d, and on y they are βd−αx and (1−bα)x+(bβ−1)d. The last is not identically zero by (1), since bα=bβ=1 is impossible. Include also the form X.
* For (5) write the tested coordinates as h_i+λ_i e with h_i equal to x or X and λ_i nonzero. On e and y the forms are h_i and h_i−λ_i x; none is zero as a linear form, because an x-anchored slope is never 1. On a common tested coordinate j the remaining forms are h_i−(λ_i/λ_j)h_j for i≠j. These are nonzero by independence of x,X and the distinct slopes within each anchor.

Now take a maximal collection of observed rows with no equalities between any listed forms of distinct rows. Its size is bounded by the comparison count. Every other row, and trivially every selected row, is covered by equating one listed form to its value on a selected row, allowing distinct forms on the two sides. This gives the finite lines as claimed.

## 5. Finite-line contradiction by preparing one target

Keep the entire fixed line cover from §4. An unrestricted opponent move landing at z followed by a restricted reply b gives the new row (b,z+b). Except at the finitely many z from lines x=d+C, every possible reply is consequently among affine functions

    h_j(z)=A_j z+B_j.

A line x=c d+C with c≠1 gives h_j(z)=(z−C)/(c−1); a vertical line d=D gives h_j(z)=D. Empty lists cause an immediate contradiction. Horizontal lines x=C are exactly the constant new positions z+h_j(z)=C.

Choose an unvisited target y* away from all exceptional z, all horizontal constants and all values 2B_j with A_j=−1/2. These exclusions are finite in addition to O_L(δp) visited vertices. The plan is to spend each h_j(y*) as an opponent increment without visiting y*, then land there. If a required color is already used (including zero), skip it. If at any time the restricted player has no legal reply, the contradiction is already obtained.

We justify the preparations carefully, because a naive union bound over M times the current spent fraction need not be small. A **repositioning** move uses s∈S′, e=sd. Its own legality excludes O_L(δp)+O(M) ratios over the bounded number of turns used below. Forbid also landing at y*. Each actual restricted response b among (2) is one of at most 2L affine functions of s. The new position x′=x+e+b is affine in s. If nonconstant, it can avoid any prescribed set of size O_L(δp)+O_L(M²) for all these functions at once by excluding O_L(δp)+O_L(M²) ratios. This leaves legal choices since δ was selected small in terms of κ′,L before M was known.

If x′ is constant as a function of s for a response, b varies with nonzero slope. The row must therefore lie on a horizontal line, except at most M special s for this response, which we also exclude. Charge each actual such outcome as a retry: it does not hit y*, and there are at most M in the entire procedure because positions cannot repeat.

For a color l=h_j(y*) still to be spent, reposition as above. Require each nonconstant x′ to avoid

    {y*} ∪ (V−l) ∪ {y*−l} ∪ {z−l : z+h_i(z)=y* for some i}.

Here V is taken just before repositioning. The last set has at most M elements since no horizontal constant equals y*. Also exclude the finitely many z−l for exceptional z. Retry horizontal outcomes as before. If l is now spent, move on. Otherwise the opponent can use l immediately: x′+l avoids the old V and y*, it differs from x′ since l≠0, and equality to the intervening opponent vertex would require b=−l. Such equality is impossible when b≠−l; when b=−l we simply retry, at most once per l since b cannot repeat. After a legal plant the next restricted position cannot be y* by the last exclusion. This prepares all possible replies at y*.

Finally reposition to reach y*. Let x be the current starting position. A start with x=B_j−y* for some j with A_j=−2 may be bypassed by an extra repositioning avoiding y* (including horizontal retries); such a start occurs at most M times. Otherwise write z=x+e. Require nonconstant x′ to avoid {y*}∪(y*−T) for T just before repositioning. Exclude exceptional z and all solutions of

    y*−z−h_j(z)=z−x      or      y*−z−h_j(z)=h_j(z).

Neither equality can hold identically: the first would require A_j=−2 and x=B_j−y*, the second A_j=−1/2 and y*=2B_j. Thus only O(M) further exclusions occur. Retry any horizontal outcome. The opponent color y*−x′ is now unspent including both latest moves, and y* is still unvisited; hence this move is legal. It has no possible reply consistent with the line cover.

All these preparations take O(M+1) rounds, strictly inside the ⌊√p⌋-round window. At steps using unrestricted increments such as l or the final move the line cover still applies because it covered the whole tree. This proves the theorem.

## 6. Consequence for virtual openings

Suppose White wins Gordon's game. Fix a winning strategy scaled from opening 1 so that scaling any history and all past choices by the same nonzero factor scales White's next reply. Let U be any bounded odd prefix reached in that strategy. The argument also applies to any bounded legal odd prefix U that is a losing board for the side to move, taking any winning responses to its continuations. Write x_U for its endpoint, A for its used colors and B for all its previously visited positions other than x_U, translated by −x_U. Thus A,B are nonempty nonzero sets of size |U|. For every legal Black color d₀ after U choose a winning White reply e₀, and put s=e₀/d₀; necessarily s≠0,−1.

There must exist a virtual odd history of the scaled White strategy ending with color d₀, such that e₀ is legal also on the virtual board and the next virtual White answer is legal also on the real board U,d₀,e₀. Thus the two winning-strategy histories can be interleaved through the next real Black move. Uniformly for bounded |U| and sufficiently large p, a virtual prefix of o(p) plies suffices.

For if not, at any virtual row ending with d, when s d is legal as the next opponent move, the scaled virtual history with d changed to d₀ permits e₀. Its answer, upon scaling back, must be

    d·a/d₀       or       d·(−1−s+b/d₀),   a∈A, b∈B.

Indeed the only extra obstacles on the real board are repeating an earlier real-only color or reaching an earlier real-only vertex; d₀,e₀ and the aligned three most recent positions are already shared. The same constraint holds for **every** d₀ giving s. For each s take a virtual history of just one opening d and legal second move sd. This is possible because d₀ and e₀ are distinct, so s≠1 as well as s≠0,−1. A fixed normalized answer u on that history is nonzero and u+1+s≠0 by legality. Each d₀ in this fiber must then belong to

    {a/u:a∈A} ∪ {b/(u+1+s):b∈B}.

Thus each fiber has size at most 2|U|. There are p−O(|U|) legal d₀, and their ratios form S of positive linear size. Choose one representative d₀ per s and put v_s=1/d₀, which is injective. Condition (1) holds because the real reply e₀ is legal. The virtual strategy would satisfy (2), contradicting the theorem. For the uniform o(p) claim, if no witness existed up to some fixed εp on a sequence of primes and bounded lengths, the same argument would give a strategy satisfying (2) through εp−O(1) plies on that sequence.

This does not say a single virtual history works for all U. It does not authorize switching virtual histories partway through a coupled play while preserving the opponent's choices, and it does not establish the winner from the empty position.
