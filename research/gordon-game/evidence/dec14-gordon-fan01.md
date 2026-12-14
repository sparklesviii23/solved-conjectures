# Gordon: a common two-landing terminal attack

Private 2026-12-14 checkpoint. This gives an explicit adversarial strategy from a board satisfying the conditions, not a proof that one can force that board from the empty game. In particular, a target first visited by the other player does NOT count as a win here.

## 1. The persistent reset

Use signed (negative) locations. Translate a presently unvisited sink to 0, so that D is the set of remaining increments, Y the translated signed unvisited locations, x the translated signed current position. Thus 0∈Y, 0∉D, x∉Y and D∩(−Y)=∅. A move to y costs x−y∈D, and deletes this increment and the destination. Throughout, whenever a player has the direct move to 0, this wins: no later deletion can create a new exit. If an opponent moves to c, the direct move to 0 costs c; it is available exactly when c is still in the unused set, even after subtracting their last move.

Let A=Y∖(D∪{0}), the unvisited locations whose own cost to the target was already spent. Suppose some a∈A satisfies the following, all at the current board:

* y=2a∈Y, d=x−2a∈D, and **2a∉D∖{d}**. Also a/2∉D∩Y.
* For every b∈A∖{a,2a}, a−b∉D.
* Form the set C of all c∈(A∪({d}∩Y))∖{a,2a} with e=2a−c∈D∖{d}. For each, c−a∈D∖{d,e}.
* If d∈Y and C has a member other than d, require a−d∉D.

Then the player about to move wins in at most five plies. Play to 2a. The opponent cannot take 0, by the bold condition. They cannot land on a because that costs a. Any legal reply to c outside C permits the immediate winning hit on 0: the only ways not to are c∈A, c=d, or c=e=2a−c, and the last case would mean c=a.

Against c∈C, land on a with f=c−a. The identity

    e+f = a

is the reset. Both newly spent colors are immune as potential next denial destinations: landing on either costs the other. The opponent cannot land on 0 since a∉D. A legal reply to b can prevent our immediate hit on 0 only if (i) b was an original member of A, (ii) b=d,e,f, or (iii) b=a/2. The second bullet excludes (i) except the already visited a,2a. The last bullet handles d if not already occupied by the opponent; the reset handles e,f. The first bullet excludes (iii). Thus every legal reply loses, and lack of any reply also loses. Note that this accounts for the opponent's consumption of a previously available cost, not just their chosen destination.

The same conclusion is valid if the untranslated goal was not a sink but becomes one on the first move (delete d,2a and test again). Likewise the later portion can be used independently at a position reached during a longer controlled attack.

## 2. Arbitrary branching with a unique reply

Let m≥4, p a prime >50m. Work in the same translated coordinates. Set

    x=4,    c_i=10m+10+4i,    f_i=c_i−1,    e_i=2−c_i  (1≤i≤m),
    D={2} ∪ {e_i,f_i:1≤i≤m},
    Y={0,1,2} ∪ {c_i:1≤i≤m} ∪ {f_i:1≤i≤m−2}.

Both sets have size 2m+1. The sets D and −Y are disjoint, and §1 applies at a=1. In fact there is exactly one legal move at every turn of the initial mover, and the game always ends in exactly five more plies:

    4 → 2 → c_i → 1 → f_j → 0,      1≤j≤m−2,   j≠i.

Indeed the only small cost is 2, the negative band is 2−c_i and the positive band is c_i−1, with the c_i all in the same residue class modulo 4. The edges before deletions from 4 go only to 2; those from 2 go to 0 or any c_i (2 was just spent, excluding 0); those from c_i go only to 1; those from 1 go to the listed f_j; and those from f_j go only to 0. The bounds on p preclude wraparound coincidences. On reaching 1, an e_i and its mate f_i were spent, excluding j=i. Each other j leaves f_j available for the final hit. The first opponent turn thus has m choices; the second has either m−2 or m−3. The input has linearly many remaining increments and all these adversarial choices are handled by the one policy.

For compatibility with actual play, translate Y and x back by adding z=m−2. The actual signed position is x+z=m+2=ΣD; the actual unvisited set excludes 0 and x+z. For all sufficiently large p with 2m+2≤√p, these supplied boards are reachable by the prescribed-endpoint path result applied as in dec14-gordon-universal.md §1. This is cooperative reachability. That result alone does not establish reachability throughout the larger p>50m range.

## 3. A separate erosion-tolerant capture test

This test can run for arbitrarily many rounds and does not require an individual distinguished sink. Use the signed coordinates of any board. Suppose the defender moves second from the present state at x. Partition disjoint L,H⊆Y with |H|=m. Assume every possible edge from {x}∪L goes into H. The remaining locations outside L,H are permitted but inaccessible from those sources.

For h∈H let R_h be the set of all return destinations u∈L with h−u∈D. Label a return protected if its cost is not in ({x}∪L)−H; no attacking move can then use its cost. Suppose for every h,

    |R_h| ≥ 3m−1,  or  at least 2m−1 returns in R_h are protected.

Then the defender can always answer by landing anywhere still legal in R_h. Indeed at the jth visit to H, j≤m, at most j−1 return destinations and 2j−1 return colors have been spent; for fixed h all its return colors are distinct. For protected returns only j−1 can have been spent. So one admissible reply survives either way. Every next attack consumes a new H vertex until no attack is possible. The hypotheses are sufficient after arbitrary earlier erosion of the two resources, evaluated on that actual board. They are not themselves guaranteed from an opening.

## 4. Exact replay

Run python3 dec14-gordon-fan01.py with assertions enabled. For §1 the independent solver knows only the rules; it tests the resulting position after the designated first move in direct minimax, not just the winner before that choice. It also checks every legal first and second reply along the proposed strategy. For §2 the replay reconstructs all possible area edges for 4≤m≤149, with 1,080,546 possible (i,j) pairs in aggregate. Section 3 is elementary and not dependent on the replay.

For p=7,11,13 all boards after normalizing the opening to +1 were enumerated. The counts of (board,goal,a) certificates were 0/43, 143/5,931, 2,463/95,118 respectively (denominators count boards, not triples). An additional 5,000 sampled actual games per prime 17,23,31, testing each state with ≤9 colors left, gave 554,638,730 certificates. Some of these explicitly have up to three distinct obstructing c, and some use the fifth-ply hit. All certified choices agree with exact minimax. These checks are not a statistical extrapolation.
