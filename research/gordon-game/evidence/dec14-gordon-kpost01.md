# Gordon game: an unrestricted chooser of boundedly many full proposals in the terminal phase

Research note. This still restricts the opponent. The designation of the target, clearing its exits, and forcing the final hit all occur **after** the local symmetry assumption ends. The attack has its usual meaning from attack01 and lateatt03; the new issue is that a chooser who sees full identities can concentrate on arbitrary numerical patterns. No affine tests or local-pattern symmetry constrain the chooser during the attack or finish.

## 1. Claim

Use ordinary coordinates. At the current location v, choose d in D (remaining nonzero costs) with q=v+d in Q (unvisited locations). Delete d and q from their respective sets and set v=q. Initially D=Q=F_p minus 0 and v=0. Either designated person A can use the following guarantee against an opponent B, for either starting order. All constants below are independent of p.

Fix m,C,K ≥1, b in (0,1], k≥1. There are fixed r in (0,.01), c,a>0 such that for all sufficiently large odd primes p, A can win in at most (1−r/2)p plies with probability at least 1−exp(−ap), with these restrictions on B:

* Up to the first A turn at which at least floor((1−r)p) plies have been played, use the warm proposal law in lateatt03 §1: the probabilities on legal moves are individually ≤C divided by the legal menu size and are equal on each pattern of D,Q bits at the images of each endpoint d,q under at most m invertible affine maps fixed and public at the outset. The probability table itself may change arbitrarily and adaptively.
* In the subsequent attack, B's conditional proposal law has probabilities ≤K divided by the legal menu size. **No symmetry, coordinate restriction or lower bound** is imposed in this phase.
* In the two short finishing blocks each j-element subset of the legal menu has conditional proposal probability ≥b(j/p)^k. No upper bound or coordinate restriction is needed there.
* As in lateatt03, B can override at most cp proposals in total, after inspecting them, with arbitrary legal moves. The phase boundaries and A's policy may be public. All proposal-law conditions are conditional on the full prior history and private past information.

Example: in the warm phase use uniform legal proposals. Thereafter B receives K independent uniform legal samples per turn, for any fixed positive integer K; it may inspect all their identities and choose any of them, with any adaptive numerical strategy, and may still override cp times. This has b=1 and k=K. The theorem does not cover a full-identity chooser starting from the empty board. Its effective adversarial phase has length Θ(p), with an extremely small constant allowed.

## 2. A warm state with a polynomial local-pattern lower bound

The only input from lateatt03 beyond ordinary bounded-difference concentration is its finite-hierarchy mixing lemma (§2), including cumulative marginal drift errors. A plays uniformly on legal moves in the warm phase. Write u for the current remaining density. Then u≥r−O(1/p). Apply that lemma with fixed cap parameter 10(C+1)/r², with exceptional displacements the bounded word-ball list from that lemma, and with a provisional stop at any regular menu smaller than u²p/2. The two-site estimate excludes the stop. The all-present witness argument in lateatt03 §3 ensures all displacements have a legal move, even at exceptional steps, because the time and cap are fixed. Its crude exp(−O(C/r²)) lower bound suffices **only** for that purpose.

For the mixed compatible 8-bit prescriptions of lateatt03 §3 (D or Q at fixed invertible affine maps), improve that argument as follows. In the formal marginal drift, a present bit has death rate at most 2C/(up): every legal regular pair has weight at most 2C/u² in (3) there, and the opposite marginal has total mass u. A gain from a precursor on a regular A turn has coefficient at least u/p. Thus for a pattern of at most 8 bits its formal survival multiplier per ply is at least 1−16C/(up). These estimates are on **the formal marginals**, not a pointwise assertion about actual pairs. The errors in the recurrence have arbitrarily small normalized cumulative prefix sums by the lemma and direct charging of overrides and exceptional steps. They cost at most twice that tolerance when summing against geometrically or otherwise monotonically decreasing survival products by summation by parts.

In the first half of play, u≥.49, so inducting on the number of zeros as in lateatt03 (eight successive intervals of length .05p) gives a fixed positive lower bound depending on C only, not r. From half until warm end the product of the survival factors is at least (r/2)^(32C) for large p: use log(1−x)≥−2x for small positive x and sum 1/(up) over this interval. In particular for all sufficiently small fixed r one can ensure every prescribed pattern has density at least
     
    γ = r^(40(C+1))

at warm end. The target tolerances, and c, can be decreased after r is fixed. This conclusion includes all polynomials-in-p many lists of affine maps in question.

Choose an unused target w so that the maps t and t+w are separated, as are −t and t+w, beyond the warm order-two word radius. There are only boundedly many forbidden w. Translate positions by −w, not costs. Write D0,Q0 for the resulting sets and
     
    O0=D0∩Q0,    I0=Q0∩(−D0),    R0=Q0 minus ((−D0)∪{0}).

Now 0 belongs to Q0, and O0,I0 have densities arbitrarily close to r². R0 has density arbitrarily close to r−r². The nonzero Fourier coefficients of the three indicator functions may be made arbitrarily small: they are partial affine two-site tests, with the omitted point costing O(1/p). D0 and Q0 have densities r+O(1/p), and all their difference correlations (D0 with D0, Q0 with Q0, D0 with Q0) are within an arbitrarily small tolerance of r² except for boundedly many shifts. This follows from the same two-site estimate, allowing the shift of Q0 by w. The mixed 8-bit count persists because the Q maps are merely translated.

## 3. A deterministic count of small legal menus

Write μ(F)=|F|/p for a set and use normalized averages E and normalized Fourier coefficients throughout. For **any** D⊆D0, Q⊆Q0 each missing at most 6r²p members of its original set, all but at most M shifts v satisfy

    |{d∈D:d+v∈Q}| ≥ r²p/2,                                    (1)

where M is fixed. Indeed, for a set X of M shifts, the initial number of pairs over X is at least (r²−η−B/M)Mp, with B the bounded exception count for a warm tolerance η. The normalized degree d↦E_{x∈X} 1_{Q0}(d+x) differs from r in L² by at most sqrt(η+B/M+O(1/p)): expand the square using the Q0-autocorrelations; for each x at most B of the second shifts are exceptional. Likewise for the opposite degrees. Thus all erasures together cost at most
     
    [12r³ + 2 sqrt(η+B/M+O(1/p))] Mp

pairs, even if the choices of subsets were adversarial and based on the entire history. Take η small compared with r⁴, then M large compared with B/r⁴, to prove (1). Because legal row sizes decrease and current positions are distinct, at most M plies can ever have subthreshold rows in such an interval, even when the final subsets are not known ahead of time.

## 4. Guards and parameters

Choose

    γ′ = r^(100(C+K+1)),     λ=γ′/2000,     ρ=b(γ′/2)^k,    δ=λρ/200.

Take a_j=2^(−j)r² and let L be the least j≥0 with a_j≤δ. Thus L=O_{C,K,b,k}(log(1/r)). Choose r small enough for the above statements and
     
    e^(−12K) r/(3(L+1)) > 10r².                               (2)

Only afterwards choose all error tolerances. Independently partition R0 by fresh labels: membership in B0 with probability 1/2 and in each of R^0,...,R^L with probability 1/(2(L+1)). Publish the partition. With exponentially high probability each R^j has density ≥r/(3(L+1)) and nonconstant Fourier coefficients as small as desired, by warm estimates and concentration. Independently here means the allocations at different labels are independent.

As in lateatt03 §5 use U=D0 minus Q0, P=Q0∩(−U). At entry the following counts are ≥γp/4 after harmless fixed losses, simultaneously for u≠0 and d≠0, d≠−u:
     
    #{e∈U:e+u∈B0},   #{g∈P:g−u∈U},   #{g∈P:g−u∈U, g+d∈B0}.    (3)

For example the third count prescribes D0 at −g and g−u and not at −g−d, Q0 at g and g+d and not at −g and g−u; the same-slope conditions are compatible, the distinct-slope coincidences cost boundedly many labels, and require the B0 mark at g+d. The mark requirement is independent for distinct g in a fixed count. During the attack U labels are retained while costs unused, P while unvisited with opposite costs unused, B0 while unvisited. A normal attack costs a member of O=D∩Q, lands in a remaining R^j, and hence does not hurt (3). An emergency A move uses the first count of (3), reaching a safe B0 position.

Until the attack has lasted 3r²p rounds or A has made εp emergency moves, for fixed ε>0 small, the counts (3) stay ≥γ′p except with exponentially small probability. Indeed (1) gives B atom cap 2K/(r²p) outside at most M exceptional turns. Each witness is vulnerable at no more than 8 endpoints; a single step kills at most 8 witnesses per count. The regular B survival factor over all rounds is at least exp(−96K), using log(1−x)≥−2x. The bounded-difference estimate with summation by parts as above permits arbitrarily small fixed cumulative errors. Charge exceptional steps, emergency moves, and overrides directly. This works up to the first stopping board by taking ε,c and tolerances sufficiently small. The first count provides emergency moves; the second provides any necessary B move at exceptional shifts. In particular B is always allowed a legal choice unless already defeated.

## 5. The surviving part of a reserve

Let S_j(t) be R^j with **only B landings** through time t removed, ignoring A landings. For any tolerance ζ>0, throughout the same stopped interval,
     
    E_{d,x} 1_F(d) 1_X(x) 1_{S_j(t)}(d+x)
       ≥ e^(−12K) μ(R^j) μ(F) μ(X) − ζ                        (4)

simultaneously for all subsets F,X, all j, outside an exponentially unlikely event. The subsets may in particular depend on the whole play.

First take any one predetermined test f:G→[0,1] and track E f·1_{S_j(t)}. The same cap on B gives multiplicative survival of at least exp(−12K) with an arbitrarily small additive error, including exceptional steps and overrides. This also holds for polynomially many tests at once. Now for the normalized convolution f=1_F*1_X we have the sum of absolute values of its Fourier coefficients ≤1 by Cauchy–Schwarz and Parseval. Every such f lies within any desired fixed L² tolerance h of a member of a polynomial-sized fixed net: discard coefficients of modulus <h²/16 (the tail L² norm is ≤h/4), keep at most 16/h² coefficients, quantize their real and imaginary parts on a sufficiently fine fixed mesh, take the real part after Fourier reconstruction and clip to [0,1]. The error against any indicator in normalized average is bounded by the L² error. The initial mean E f·1_{R^j} differs from μ(F)μ(X)μ(R^j) by as little as desired by the Fourier bound for R^j and the same ℓ¹ estimate. This proves (4) without any independence assumption on B's selections.

## 6. The attack and a deterministic stall count

While o=μ(O)>a_L on A turns, use the unique epoch j with a_j<o≤2a_j. This includes every needed size, since initially o<2r². At current v, try any unused cost d∈O reaching a remaining q=v+d∈R^j; if impossible use an emergency from (3). All such landings are safe since R0 never gains direct access to 0, and none is 0. A normal attack retires at least one exit. Epochs are monotone in j, possibly skipping some altogether.

At any reached prefix and epoch j let X be the set of emergency starts in that epoch, with μ(X)=s. If nonempty let F be O just before the last such emergency. Thus μ(F)>a_j. Take S_j(t) then, and let B_j be the subset of R^j already spent by A. No other epoch or emergency step uses it, so μ(B_j)≤2a_j by the retirement count. For x∈X,d∈F the sum x+d cannot lie in S_j(t) minus B_j: if it did, the corresponding earlier emergency would have had an ordinary attack available. Consequently the left side of (4) is at most
     
    E_{x,q} 1_X(x) 1_{B_j}(q) 1_{O0}(q−x)
       ≤ μ(O0) μ(X) μ(B_j) + ζ
       ≤ 3r² s μ(F) + ζ.                                     (5)

Here we used F⊆O0 and the arbitrarily small nonconstant Fourier coefficients of 1_{O0}, by Cauchy–Schwarz. Comparing (4),(5) using (2) gives s≤2ζ/(7r²a_L). Choose ζ so that even after summing over L+1 epochs this is less than ε/2. This excludes the emergency stop. There are at most 2r²p normal moves, so the 3r²p round stop is excluded as well, taking ε<r²/2. All guards and concentration estimates above therefore hold through this attack outside probability exp(−Ω(p)). This argument is the reason for splitting the field into reserves by exit-count scale, rather than trying to keep every shift regular for a single shrinking attack menu.

## 7. Finish and limitations

At most δp exits now remain. The two blocks of lateatt03 §7 apply verbatim, but the details are short. Use at most floor(λp) rounds for each block. The (3) counts remain ≥γ′p/2 even after arbitrary further removals and a bounded number of exclusions. First let A attack any remaining exit with safe landing when possible, and otherwise use the first count of (3). After such a safe landing u, any remaining exit d satisfies d≠−u. The third count gives conditional B proposal probability ≥ρ of reaching g with g+d still safe and its cost g−u in U. Unless overridden or d already removed, this permits the next attack. Group into disjoint pairs of rounds. Each pair has conditional proposed success probability at least ρ if success is counted automatically after completion or a first immediate retirement. Hence except with exponentially small probability there are at least λρp/4 proposed successes by the martingale bound, more than δp+cp for sufficiently small c. The target has no exits after this.

Now A takes the target when possible; otherwise use the first count. At u the second count, excluding 2g=u, gives B probability ≥ρ to propose g with −g still unused after its move. If not overridden this gives the winning hit on 0. Another such block suffices. All procedure failures can be handled by legal fallback moves and counted as unsuccessful trials; no illegal move is assumed possible. The total plies are at most (1−r+6r²+4λ)p+O(1)<(1−r/2)p.

All tolerances can be chosen after r, taking ε small compared with γ′ and r², then ζ, then the warm Fourier and correlation errors and the finite M, then all remaining martingale tolerances and the override budget c small enough. The required warm exceptional-set bound can be arbitrarily large but fixed. Every union bound is polynomial in p after fixing these constants. Backward induction as in lateatt03 gives a pure policy when the phase data and budgets are publicly recorded. No inference from this attack to the unrestricted Isbell winner is made.
