# Q9.3: a shelling extension after the full star at one rung vertex

Scope: G is the circular or Möbius ladder on n≥5 columns, 3≤k≤2n−5. Rows are 0,1; the seam between n−1 and 0 adds t=0,1 to the row. Write x=(0,0). In the shelling notation a generator B denotes facet V minus B, where B is a disconnected induced k-set. An order is a shelling precisely when for every earlier A and later B there is u in A−B and some z in B with B−z+u earlier than B. If the order is divided by a coordinate u with all positive B first, it suffices for each negative B to have such an exchange with u into the positive group, in addition to shelling each group. This criterion also works with fixed included/excluded coordinates.

**Extension lemma.** Any shelling of the subfamily with x in B can be followed by a shelling of the rest. The proof uses the open grid order in comb_ladder_01_open for two terminal patterns. It does not prove existence of the initial shelling.

Among B avoiding x, let L be those with an exchange B−z+x disconnected; call the rest hard. Order the initial family, then L, then all hard sets in arbitrary order. For L the exchange with x suffices against the entire initial family. Every hard B contains all three neighbors of x: if B+x were disconnected, deleting some vertex of B would leave it disconnected, since k≥3. Otherwise x is its only cut vertex. Any nonsingleton component of B needs at least two neighbors of x or deletion of its unique such neighbor separates the rest from x. There are at least two components, or at least three if all singletons. This proves the assertion.

The following finite check is **over arbitrary word lengths**, not just small graphs. Run the companion Python 3.10+ check without optimization. For fixed n,t use the three neighboring bits p in order (1,0), (n−1,t), (0,1), of values 1,2,4. All other vertices apart from x correspond to free bits

    (1,1), (2,0), (2,1), …, (n−2,0), (n−2,1), (n−1,1−t).

A 1 means inclusion in B. Length is 2n−4; total free ones plus popcount(p) is k.

## 1. Exact finite automata

Function autom(p,t,hard) recognizes precisely this encoding, whether for L or for hard. An open strip tracks first mask i, last mask v, and number j of connected components truncated above 3. Masks are two-bit column occupancy. Since an occupied column is connected, appending mask s adds a component exactly when s is nonempty and disjoint from v. The seam reduces the number of components by one if it connects the end columns and there are at least two components. Hence final disconnectedness is j≥2+[i intersects twisted v]. First track this on B itself. In parallel track B+x, and the set of all strip states reached by dropping one B vertex from B+x. The latter starts with the option of dropping (0,1) if included. At each column all prior single drops continue, and new ones are obtained by dropping one bit of the new mask on the undropped run. Test membership by disconnectedness of B and existence (L) or nonexistence (hard) of a disconnected single-drop run.

The first input is the remaining bit of column 1. Each subsequent odd-position bit could be the terminal bit closing column n−1 or could be the first bit of an interior column (positions indexed from 0). Store the former decision as the current acceptance flag, and continue by the latter interpretation. The next bit if any completes the interior column, clearing the flag. Counters capped at 6, 3−popcount(p), 1+popcount(p) impose minima on length, ones, zeros respectively, exactly the required n and k ranges. Standard state refinement by acceptance flag and both transition classes terminates at a finite congruence, so passage to the quotient preserves every word. Independent graph traversal checks the encoding on 87,040 masks (all n=5…8, both twists), but this sample is not the proof.

## 2. Entering and leaving L

Split on the three neighboring coordinates in order 1,2,4, positive first. Upon splitting h with mask p missing h, a valid negative B can swap out any later positive neighboring bit r>h, or any free 1. The function initial reads the L state u for the original mask and v for p+h. It tracks every single-free-deletion state S of the latter, and separately the runs for masks p+h−r. At the end of any word accepted at u, acceptance of some alternative is required. The complete product reachability checks for masks in increasing order for h=1, then 2, then 4 visit respectively:

    t=0: 96 122 223 493 | 67 76 164 400 | 129 160 164 400
    t=1: 92 105 217 434 | 59 68 152 348 | 123 156 152 348

One excluded subproblem is h=4, p=3, free ones ≤2, i.e. when both rail neighbors are already fixed positive and k≤4. Do not split on h at all here. For k=3 only one variable 1 remains, so any order works. For k=4 two 1s remain. The excluded pairs among these variables are:
* the pair consisting of (0,1) and either of its two rail neighbors;
* if n=5,t=0, also the pair (2,0),(3,0).

Indeed with the two rail neighbors of x fixed, connectivity without x requires a path joining them in three or fewer edges. The open strip route needs n−2 edges plus a possible row change; the route through (0,1) needs four. Hard sets necessarily contain (0,1), and the fourth vertex z must join two among N(x) by a two-edge path avoiding x. Those vertices are exactly (1,1),(n−1,1−t), and each gives the required hard four-set. In the graph of excluded pairs there are therefore only disjoint trees. Pick any vertex of degree at most one as the splitting coordinate. Each allowed pair avoiding it can retain at least one endpoint in an allowed pair with it. The positive part is trivial, the negative part again has a forest of exclusions. This gives the required order.

Finally for any hard B and **any** free 0 position u, B−z+u belongs to L for some z. Function terminal proves this assertion by reading the original hard automaton with mask 7, while marking exactly one 0 as a 1 on each alternative automaton. The mask-7 L automaton tracks all single free 1 deletions (never deleting the newly marked bit). Three more runs instead remove one of the three neighboring bits. The reachability counts are 1,843 and 1,603; no accepting original with a marked slot lacks an accepting alternative. Any earlier generator A avoiding x differs by at least one such u. The same holds for A containing x: if A−B={x}, then B would not be hard. Thus this supplies every required comparison for a hard B.

## 3. Within fixed neighboring patterns

For p=0,1 the (0,1) vertex is absent, as is the far rail neighbor (n−1,t). All hard cases disappear, and the residual is the ordinary open 2×(n−1) grid family with endpoint deletions, possibly also (1,0) pinned positive. Apply the open-grid lemma of lane 01.

For p=2,…,7 use this decision procedure. A residual automaton state Q=(q0,q1) means the language remaining is recognized by using q_b after the first remaining bit b, then processing the rest normally. The starting pair is the two transitions from the start state. Split on either the first or second remaining bit; let d=0 or 1 denote this choice. The pair of child states Q_b is exactly function splits: splitting first gives the two transitions out of q_b; splitting second gives the two states reached from q0 and q1 on b, respectively. A child with remaining weight at most 1 needs no further split, since any two generators differ by at most one exchange. Hence keep only weights j=2 or j=3 (the latter means ≥3). A split is tested even on words for which the positive child might be empty. For all negative words of weight j, demand a free 1 may be switched off to make a positive word of weight j. To check this criterion with arbitrary word length, badwords reads all remaining bits except the split one using Q_0 and Q_1 simultaneously. The state S tracks all ways of dropping one 1 in the positive run, while the negative run is unchanged. The discarded first or second coordinate itself is accounted for in the two child states. The test rejects the split if it reaches a negative acceptance with no accepting alternative at capped weight j. All trajectories including their one-bit initializations are explored; words of weight at least 2 always have a first remaining bit to read. A valid split leads to children of capped weights w in {2,3} with min(w+b,3)=j, ignoring trivial smaller ones.

Starting at both weight states, the reachable decision states under all passing choices, with ordinary automaton state counts first, are:

    p     2       3       4       5       6       7
    t=0  27/150  27/106  35/216  38/183  41/259  70/418
    t=1  25/130  28/106  36/208  37/172  39/242  65/391

Every reachable state has at least one passing choice. For any fixed input length each split shortens the number of free coordinates by one, so this is an induction proving the shelling order, not a claim that an infinite strategy eventually halts without decreasing a size. All the reachability searches are finite: the tuple components are finite automaton states, subsets thereof and bounded counters. The direct check contains no depth or graph-size cutoff outside its optional graph regression.
