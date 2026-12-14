# Gordon: simultaneous linear separation from every affine color–vertex identification

Private research checkpoint, 14 December 2026. This is an actual forcing theorem, not the empty-board winner. It strengthens the square-root discrepancy scale of dec14-gordon-separation.md. The argument is elementary and uses no solver, asymptotic additive-combinatorics input or conjecture about outcomes of supplied positions.

## 1. Statement

Work in the prime field of odd order p. Use signed positions, the negatives of ordinary partial sums. Put T for spent colors including zero, V for visited signed positions including zero, D,Y for their complements. At current k the legal play d spends d∈D and moves to y=k−d∈Y. For g(z)=cz+β with c≠0 put

    α_g = |D ∖ g(Y)| = |T ∖ g(V)| = |g(V) ∖ T|.

For all sufficiently large p, either designated player can force

    α_g ≥ 10^(−20) p   simultaneously for every affine bijection g

within at most 3·10^(−10)p further plies, measured at a common round boundary. This works in particular from either starting role, or if the designated player is to move after an arbitrary preassigned o(p)-length prefix. By taking a smaller fixed initial scale the count of further plies can be made ≤εp for any fixed ε>0, with a positive discrepancy constant depending on ε.

Each individual move changes α_g by at most one. Thus the result persists with half the indicated discrepancy through a further positive-linear window of play. In particular at such a point the sets D and Y cannot be made equal with just o(p) changes of labels, even using a board-dependent affine identification. Conclusions about approximate set matching do not by themselves determine the parity of termination.

## 2. Reduce to at most two exceptional identifications

Write τ=10^(−10), n=⌊τp⌋. Start with the designated player (call that player B, the opponent W) to move, with |T|=|V|≤n/100. Use n rounds (a B move and then a W move). There is no early termination anywhere in the proof since |T|,|V|≤3n throughout, and k−d∈Y, d∈D excludes at most 6n possibilities for d.

Choose B's new colors P so that |P∩h(P)|≤n/10 for every nonidentity affine bijection h. Here is a deterministic construction. Count m_h, the number of times the chosen new B color belongs to h(P_old)∪h⁻¹(P_old)∪Fix(h), where P_old records only B's earlier moves in this stage. On each B turn minimize the updated sum of 2^{m_h} over those h. A uniform legal choice would multiply its conditional expectation by at most

    1+(2n+1)/(p−6n) ≤ 1+3τ,

since such h has at most one fixed point. Thus every m_h≤2 log₂ p + n log₂(1+3τ)<n/20 for all sufficiently large p. Each new color increases |P∩h(P)| by at most two, and an increase is counted by m_h. This proves the desired property against any opponent.

Now at most two identifications g have α_g<n/10. Indeed each would place at least .9n members of g⁻¹(P) inside V, and intersections of two distinct such sets are ≤.1n. Three would require |V|≥2.4n, whereas |V|≤2.01n.

## 3. Targeting one fixed identification

We will show that in a block of N rounds within the indicated budget, from any starting position, B can guarantee

    N ≤ 145 α_g(final)+73.                                       (1)

Call a B move clean if both its color d and its landing image g(y) are distinct and outside T∪g(V). At any step at most 12n choices fail the two membership tests, by |T|,|V|≤3n. The equality d=g(k−d) costs at most one additional choice except for c=−1, k=β. That exceptional turn occurs at most once, and there B may play arbitrarily.

Here is the accounting independent of how clean moves are chosen. In round i let k_i be the B start, d_i the B color, y_i=k_i−d_i; let e_i be the W color and a_i=y_i−e_i the W landing. Thus k_{i+1}=a_i. Put α=α_g(final). Among the W arrivals all but at most α+2 have g(a_i)=d_j for some **clean** index j, with distinct matching indices. Indeed each clean d_j was outside the initial g(V), and cannot be g(y_s) for any clean B move, including itself, by cleanliness at the later of the two moves. At most one clean d_j is paired to the exceptional B arrival, and at most α stay outside g(V_final). There were at least N−1 clean moves. Similarly all but at most α+2 of the W colors e_i have e_i=g(y_j) at distinct clean indices j. For c≠−1 the bounds improve to α. All these are retrospective matchings, not advance matching instructions for B.

## 4. Nonsingular slope c≠2

For a residue r let |r|_p be least absolute representative. Choose u with |(2−c)u|_p=(p−1)/2 and put ρ=1/100. Require B's clean d to satisfy

    |d−u|_p, |c(d−u)|_p, |c⁻¹(d−u)|_p ≤ ρp.

There are at least p/10⁶ candidates: partition the triples (d,cd,c⁻¹d) into 100³ boxes of side p/100 in the usual fundamental cube, take all differences from one chosen point of a largest box, then add u. The exclusions in §3 cost strictly less. Call a W landing matched if matched as in §3, and put v=(u−β)/c. Except for at most α+2 indices,

    |a_i−v|_p≤ρp,     |g(a_i)−u|_p≤ρp.

Except for the initial index and one per unmatched prior W landing, the same estimates hold with k_i in place of a_i. At a clean index i with such a start,

    |y_i−(v−u)|_p≤2ρp,      |g(y_i)−(1−c)u|_p≤2ρp.

Thus except for at most (α+2)+1+(α+3) indices the identity e_i=y_i−a_i places e_i within 3ρp of −u. Independently, all but at most (α+2)+(α+3) indices have e_i=g(y_j) matched to a clean j with such a start, and therefore lie within 2ρp of (1−c)u. The centers differ by (2−c)u, so the two neighborhoods are disjoint. Hence N≤4α+11, implying (1).

## 5. The resonant slope c=2

The two centers of §4 now coincide. Instead use the fact that nearly matching both multisets forces equality in a Euclidean norm estimate.

Require d_i=2z_i with |z_i|_p≤ρp, and demand also

    |z_i−(k_i+β/2)|_p ≥ ρp/2.

There are at least ρp−2 candidates before the cleanliness exclusions, so this is always possible. β/2 denotes division in the field. Use z_i from now on for its least representative divided by ρp, so |z_i|≤1 in the real numbers.

For each matched W landing set H_i equal to the similarly normalized representative of a_i+β/2, which equals its matched z_j; otherwise set H_i=0. Put K₁=0, K_i=H_{i−1} for i>1. For the resulting vectors of length N,

    ||K||≤||H||≤||z||,    ||K−z||²≥(N−α−1)/4,

since only the initial and ≤α unmatched prior landings escape the deliberate separation condition. Set U=K−2z and W'=U−H. These entries have absolute value at most 3 and 4 respectively.

Whenever k_i and a_i are represented by matched entries (i.e. a_{i−1},a_i are matched, i>1), the normalized W color is W'_i. If that color is matched to g(y_j) and k_j likewise comes from a matched entry, then

    W'_i=2U_j.

Indeed y_j+β/2 is represented by U_j, and e_i=(y_i+β/2)−(a_i+β/2). The corresponding equalities mod p lift to real equalities since the largest difference tested has size ≤10ρp<p. At most 4α+2 indices are lost (α+1 for k_i, α for a_i, α for e_i and α+1 for k_j; the matching is injective). Therefore

    4||U||² ≤ ||W'||² + 36(4α+2)
            ≤ (||U||+||z||)² + 36(4α+2).

But

    ||U||² = ||z||² + 2||K−z||² + (||z||²−||K||²)
           ≥ ||z||² + (N−α−1)/2.

In particular ||U||≥||z|| by the exact identity. Thus

    36(4α+2) ≥ 4||U||²−(||U||+||z||)²
             ≥ 2(||U||²−||z||²) ≥ N−α−1,

as required. This proves (1).

## 6. Combining the stages

Target the first of the at most two exceptions from §2 for N₁=⌊n/100⌋ rounds, the second for N₂=⌊n/10⁶⌋ rounds, omitting absent targets. All untargeted identifications initially had α_g≥n/10 at the end of §2 and can lose at most 2(N₁+N₂). The first target has α_g≥(N₁−73)/145 after its block, losing ≤2N₂ later, and the second has α_g≥(N₂−73)/145. Each lower bound exceeds 10^(−20)p for sufficiently large p. The prescribed move count and |T|,|V|≤3n follow directly.

The actual opening winner still does not follow. In particular, this rules out near-equality certificates with an affine relabeling throughout the early game, not arbitrary dynamic matching or prefix-dependent strategy trees.
