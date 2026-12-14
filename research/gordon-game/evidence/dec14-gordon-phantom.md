# Gordon game: one virtual opening at an arbitrary legal prefix
Private 2026-12-14 checkpoint. This isolates necessary phenomena, not a proof that Black wins for all primes.

## 1. Live coordinates and exact simultaneous recurrence
Use additive increments in F_p*, with p odd prime. Write signed locations as negatives of the ordinary partial sums. A legal word P = (x₁,…,x_t) has distinct nonzero entries, and its signed locations including 0 are distinct. Let D be the unused entries and Y the unused signed locations, k the final signed location. Then k = sum D. A legal right move has d∈D, y=k−d∈Y; it removes d and y and changes k to y. A state with no right move is losing (P-state); other losing states are exactly those with no move to a losing state.

**Prepending b≠0.** This is legal precisely for b∈H=D∩Y. Indeed one new color is required, and the signed locations are the old locations translated by −b, plus a new 0. Collision occurs precisely if b was an old location. Translate the virtual signed board by +b. Its current location is then literally k, and its unused sets are D∖{b} and Y∖{b}. The rule d+y=k is unchanged; target zero in the old coordinates was already forbidden, and the virtual zero is now b, also forbidden. Crucially k is NOT the sum of the reduced D: it is that sum plus b. One may either carry k explicitly, or translate the virtual remaining locations back by −b and use k−b. No unvisited vertex or unused increment condition is omitted.

Let E be the legal d from P, and use the special label 0 for no deletion. Define L(P) as the subset of {0}∪H whose virtual board is losing for the player to move. Then

    L(P) = ({0}∪H) ∖ ⋃_{d∈E} L(Pd).

Indeed a deletion b forbids just those previously legal d with d=b or k−d=b. Equivalently b is retained in the domain at the child exactly when that move survives. Translation of the old signed coordinates commutes with every surviving step, proving the recursion. For a longer phantom header B, the same proof deletes its increments from D and its nonempty suffix sums from Y, provided B is itself legal and those two deletion sets are contained in D,Y. Translate locations by the sum of B.

## 2. Necessary escape for a hypothetical White strategy
If White wins the original game, every one-letter word a is a losing state, by field scaling. Hence every legal two-letter word is winning for the player to move and L(a)={0}. Conversely 0∈L(a) already suffices for White to win.

Suppose P is losing, b∈H∖L(P). On the real board, the player to move can copy a winning strategy of the b-deleted board. Their opponent has a real winning strategy. When these strategies play each other the opponent must eventually make the first move violating the shadow, by using b as color, reaching b as signed location, or doing both. Otherwise all the shadow player's moves are legal in reality, all the real winner's moves legal virtually, and the two winning strategies contradict each other. The real winner cannot get stuck after the shadow player's move; the shadow player cannot get stuck when required to act before a violation, since the virtual game is winning for them. Thus there is an actual first violation, not merely a potential obstruction.

At P=a in a hypothetical White win, actual Black plays the winning moves of virtual White starting after (b,a), and actual White plays a real winning strategy. The first violating move is an odd real ply ≥3. The attempted full word starting with b now either repeats its very first color, closes a zero-sum cycle of even length, or both. Its proper prefix and proper suffix are legal losing states. More precisely all odd-length prefixes of the real play are losing (following real White), and all odd-length prefixes of the virtual play, including b but stopping short of the violation, are losing (following virtual White).

## 3. A maximal coupled state
One can continue with any losing-to-winning interleaving, not just a preselected strategy. A real losing state with a winning virtual deletion will be called coupled. Starting at a coupled state choose any d winning virtually, making the virtual child losing. Real d is legal, making the real child winning. Any winning real reply e either violates the shadow as above, or yields another coupled state: the new real state is losing and the new virtual state is winning because its parent was losing.

Consequently among coupled states reachable this way with any continuing pivot, take one of maximum depth S. If d∈E(S) and L(Sd)≠∅, then every winning reply e on the real child Sd satisfies

    L(Sd) ⊆ { e, k_d−e },   k_d = k−d.

Here 0∉L(Sd) because S is losing. Each b∈L(Sd) is a winning deletion at S with d a winning virtual move. Any surviving real winning reply would continue the coupling for this b. Thus the set of such pivots has size ≤2, and for each d carrying even one pivot the number of winning real replies is ≤2, with the two replies complementary if there are two. If one fixes a single pivot throughout, only the assertion for that one pivot follows. To use the displayed full inclusion, permit resetting to any winning deletion at the current losing state before each new coupled pair of moves.

## 4. The rigid immediate-escape alternative
Suppose White wins, and there is **no** legal four-letter word (a,b,c,d) whose first and last triples are both losing. Form the directed graph on R=F_p*∖{±1} with arc r→s for every losing triple (1,r,rs). Every vertex has positive outdegree. Along any directed path of ratios, the actual colors obey

    x_{i+3}=x_i   or   x_{i+3}=−x_i−x_{i+1}−x_{i+2}.

Indeed otherwise the two overlapping losing triples form a legal four-letter word, since all its shorter factors are legal. Thus the multiset of the three entries and the negative of their sum is invariant along the path. For any selected single outgoing arc per vertex, every weak component has at most 12 vertices: all of its ratios occur among ordered pairs in the same four-element multiset up to common scaling. The alternatives at a step are rotation of the first three entries or of all four.

In fact some normalized two-letter position must have a **unique winning reply** in this immediate-escape case. Otherwise every vertex has outdegree ≥2. Every vertex also has indegree ≤2, because fixing one outgoing arc leaves just two possible preceding colors by the same alternative. Thus both degrees are exactly 2 everywhere. In the four-multiset Q attached to any triple, all four elements are then distinct (the two candidate next colors must differ and both be distinct from the last two), and no two are opposite. To see the latter claim, successive rotations of the first three and all four are both allowed; these permutations generate S₄ (their quotient transposes two entries, and conjugation by the 4-cycle gives adjacent transpositions). Hence every ordered pair is adjacent somewhere, so cannot be opposite. The 12 ordered ratios from Q are distinct. Indeed at any shared ratio, the two possible next colors determine the remaining two elements after normalizing the first to 1. Two equal ordered ratios would therefore give a nonidentity scaling stabilizing Q. Its order divides 4 because it acts freely on Q, and its subgroup would contain −1, a contradiction. Each component consequently has exactly 12 vertices. But 12 does not divide p−3 for any prime p>3. This proves the alternative:

*If White wins for p>3, either some legal two-letter position has a unique winning reply, or one can interleave a pair of winning shadows beyond real ply 3.*

The immediate-escape constraints alone are consistent: the prescription that a winning third move should always be minus the first color is legal for every two-letter word and destroys every such four-letter overlap by its zero total. At p=5 this is exactly the actual winning response. Thus neither the escape characterization nor the bounded component conclusion settles the conjecture.

## 5. A stronger symmetric descent is false (lane 01)
Actual one-letter states have D=H∪{k}, Y=H∪{−k}, H=−H omitting 0,±k. It would suffice if every such losing state with H nonempty retained at least one losing joint deletion. But lane 01 found the uniform counterexample

    k=4, H={±2,±3,±5,±6,±10}.

It is losing, and all ten joint deletions at unchanged k are winning. The companion checker verifies this independently by ordinary integer recursion, 506 distinct positions. The same holds at every prime p≥29: the only tests are k−d−y=0, with each term of magnitude ≤10. Absolute value 29 would require a 9, which is absent; no larger prime enters the range. The p=29 instance scaled by 1/4 was also independently found in a symmetric subset search. Thus any use of this descent must also exploit the entire support or a stronger reachability condition; symmetricity alone is insufficient.

The exact simultaneous recurrence and maximal-state conclusions in §§1,3 were verified on every state reachable after the normalized opening 1 at p=5,7,11,13: 101,097 states and 164,918 virtual shifts, compared to the translated ordinary solver.
