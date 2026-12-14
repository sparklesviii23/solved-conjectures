# Gordon game: terminal forcing by permanent threat and color certificates

Private research checkpoint, 14 Dec 2026. This is an exact endgame reduction, not a proof of the winner at the empty board. Replay: dec14-gordon-terminal.py. The proof works for any additive group with the indicated labeled arcs, not just primes; the replay uses prime fields.

## 1. The terminal target projection

Fix a current board in ordinary coordinates. Let x be the current vertex, Y the unvisited vertices and D the unused nonzero increments. The next player may choose y∈Y with d=y−x∈D, removing y,d and moving to y. The current vertex x is not in Y.

Let Z⊆Y consist of vertices z with (z+D)∩Y empty. Any legal move into Z wins immediately. For y∈Y∖Z put A(y)=D∩(Z−y). All its colors d are unpaired in D: if y+d=z and −d∈D then y=z−d∈Y is a forbidden exit from z. If the first player at x can hit Z, they win. Otherwise to prevent the opponent winning immediately, a move x→y with d=y−x has to satisfy A(y)⊆{d}; a singleton therefore requires y=(x+z)/2 for the relevant z. Along any path avoiding Z that has never gifted the opponent such a win, all entries of A(y) must have been spent by the instant of arrival at each y. Consequently, if W is its set of arrivals, then

    |D ∩ (Z−W)| ≤ |W|.                                    (1)

This is the terminal version of a simultaneous target projection: it is the opponent who actually takes an exposed target. A multiply threatened vertex need not remain forbidden forever, since other moves may consume its threatening colors. The following iterative test takes this irreversibility into account.

## 2. Arcs and the precise invariant

Form the directed arcs (a,b,c) with a∈{x}∪Y, b∈Y and b−a=c∈D. Partition them into certified winning arcs W, excluded arcs L and unresolved arcs Q, initially W=L=∅. Record the stage of insertion of each W arc. A path always means an actual legal continuation from x: every destination and every color is used at most once, even if its edges all occur in the directed graph.

A Q-path uses only Q arcs. Check after each arrival whether there is a currently legal outgoing W: both its target and color must still be unused. A Q-path is **clean** if there is no such active W after any of its arrivals. The empty path is clean; no check is required before its first move. The maintained invariant is:

1. At the end of any Q-path clean except possibly at the final arrival (including the empty path), if a legal W move is available, **any earliest-stage** such move wins for the player about to act.
2. At the end of any clean Q-path, every legal L move loses for the player choosing it.

These are conditional certificates. Neither a W arc whose color has since been spent, nor a W arc whose target has already been visited, can be used. No conclusion is drawn from a potentially later W arc when an earlier-stage W is still available.

Use the following operations, any number of times, with simultaneous updates referring only to the partition at the start of their stage:

* **Winning update.** Mark a Q arc e=(u,v,d) as W when every outgoing arc (v,w,c) with w≠u and c≠d belongs to L. Returning to u is forbidden and reuse of d is forbidden, regardless of the earlier history. The case of no such outgoing arc is included.
* **Exclusion update.** Mark a Q arc e as L when no clean Q-path ends in e. Section 3 gives polynomial sufficient tests, not an assumption that all such paths are enumerable cheaply.

Proof by induction. For a winning update, on the tested path all arrivals before the last are also clean under the old partition. If a previous W is legal at its end, the earlier-stage guarantee applies by induction. Otherwise the entire path is old-clean. Play the new e. This still gives an old-clean path: all legal replies use old L, so no old W is active. By the old second invariant, every such reply is losing for the opponent choosing it. This proves the first invariant; the old second invariant still applies because cleanliness became stricter. For an exclusion update, take a clean path and legally append a newly excluded e. The resulting path was old-Q and old-clean up to the last arrival, but cannot be old-clean in full. The **opponent** now has a legal earliest-stage old W move and wins by the first invariant. Older L and W guarantees persist since Q shrank and W did not change. In particular no circular use of the new L or W is needed, and all earlier consumption of colors and vertices is respected.

If a legal W is active at the root, win by an earliest one. Otherwise, when all root moves are L, the root loses (including an already terminal board). When there remain undecided choices, recurse with the same partition: take an earliest available W if possible; if none are legal, ignore L and use normal minimax only on legal Q choices. This is exact. On entering any new recursive board the path was clean up to its last arrival. If continuing via Q, one has checked there was no legal W; thus the required invariant applies at the next board. The graph reduction does not imply that this residual search is polynomial.

This generalizes deletion of forbidden vertices from (1). A vertex with all incoming arcs excluded can never be visited on a clean path. A vertex whose every exit has become excluded now gives a winning landing (a virtual sink), even if it originally was not a sink. Arc-specific winning landings can be found sooner, by ignoring the reverse edge and the just-consumed color as in the winning update.

## 3. Flow and matching tests for an exclusion update

Consider a candidate final arc e=(u,v,d) of a clean Q-path. If u=x the path must be e alone, so any W arc at v with color different from d excludes e. Otherwise the prefix before e is a Q-path x→…→u with set I of arrivals, including u. Remove from the earlier candidate arcs all those of color d, entering v, or leaving u or v. In this remaining digraph, test reachability from x to u. Failure excludes e. Let S be the vertices other than x reachable from x and able to reach u. Necessarily u∈I⊆S and v∉S.

For y∈S∪{v}, let

    A(y)={c : some W arc (y,w,c) has w∉S}.

Each such w is still unvisited upon arrival at y: for y∈S the path is a prefix of the arrivals I, and for y=v there is no self-loop. Thus every c in A(y) must have been spent by then if the path is clean. We obtain

    d∉A(I),          |A(I) ∪ (A(v)∖{d})| ≤ |I|,          (2)

where A(I) is the union over y∈I. The earlier colors cover that union and are all distinct.

The simultaneous existence of an I in (2) with u∈I⊆S is a minimum-cut test. Put C=|S|+1. Draw source→y of capacity 1 for each y∈S except capacity C for y=u. Draw y→c of capacity C for each c∈A(y), and source→c of capacity C for c∈A(v)∖{d}. Every color c has capacity 1 to the sink except d, whose capacity is C. A cut of capacity ≤|S| cannot sever any capacity-C edge; the vertex set on its source side then gives a feasible I, since the cut pays |S|−|I| plus at least the cardinality in (2). Conversely a feasible I gives that cut by taking precisely the mandatory colors on the source side. Failure excludes e.

Finally, every c in A(u)∪(A(v)∖{d}) has to be used earlier on some arc in the earlier candidate graph with source in S∪{x} and destination in S. These arcs have mutually distinct sources and mutually distinct destinations. Require separate full bipartite matchings of the demanded colors to possible sources and to possible destinations. Failure of either excludes e. Success of all these tests is **not** a certificate that e is playable.

All operations use only polynomial graph searches, flows and matchings. At each nonempty stage at least one Q arc disappears, and no arc is ever reclassified. The resulting deletion takes polynomial time. If it does not suffice at the root, only the residual minimax may require exponential work.

## 4. Checks

The accompanying standard-library replay computes direct minimax from the rules, independently of the arc statuses. For each test starting board it checks every Q branch until an active W or a decision, not merely the solver's selected line. At each reached prefix board it separately verifies every available earliest-stage W against direct minimax, or, when no W is active, every legal L against direct minimax. It compares the reduced and direct outcomes at every such board.

* p=7,11: all legal reachable boards after normalizing the opening to +1, with at most 6 increments left (43 and 5,872 boards respectively). The fixed partition alone decided 40 and 5,157 roots.
* Additional deterministic sample: 1,000 actual played paths at each of p=13,17,23,29,37,47,67. Each stops at a sampled 4–9 remaining colors, or earlier if terminal. Repetition between trials is permitted.
* Total: 12,915 test starts, 688,134 prefix-board evaluations (deduplicated within each start), 7,272 individual earliest-W and 4,007 legal-L checks. Direct and reduced outcomes all agree. The fixed partition decided 10,242 roots, of which 6,434 were nonterminal. There were 1,357 roots containing a W arc added strictly after the first stage. These totals are tests, not extrapolated frequencies or an opening strategy.

Commands:
    python3 dec14-gordon-terminal.py
    python3 dec14-gordon-terminal.py --large

Complete --large replay output:

7 {'L': 34, 'W': 53, 'nontrivial': 24, 'positions': 43, 'prefix_boards': 103, 'root_decided': 40, 'verified_loss_arcs': 13, 'verified_win_arcs': 21} {'direct': 16, 'size': 4, 'source': 4, 'unreachable': 10}
11 {'L': 10251, 'W': 13550, 'nontrivial': 3808, 'positions': 5872, 'prefix_boards': 17203, 'root_decided': 5157, 'secondary': 622, 'verified_loss_arcs': 1911, 'verified_win_arcs': 3521} {'cut': 64, 'direct': 2664, 'size': 575, 'source': 1615, 'target': 4, 'unreachable': 5329}
13 {'L': 2094, 'W': 1480, 'nontrivial': 309, 'positions': 1000, 'prefix_boards': 481764, 'root_decided': 341, 'secondary': 93, 'verified_loss_arcs': 323, 'verified_win_arcs': 415} {'cut': 23, 'direct': 395, 'size': 87, 'source': 437, 'target': 3, 'unreachable': 1149}
17 {'L': 2713, 'W': 2032, 'nontrivial': 373, 'positions': 1000, 'prefix_boards': 146838, 'root_decided': 460, 'secondary': 104, 'verified_loss_arcs': 336, 'verified_win_arcs': 734} {'cut': 18, 'direct': 373, 'size': 99, 'source': 563, 'target': 5, 'unreachable': 1655}
23 {'L': 4459, 'W': 2728, 'nontrivial': 453, 'positions': 1000, 'prefix_boards': 27736, 'root_decided': 654, 'secondary': 139, 'verified_loss_arcs': 420, 'verified_win_arcs': 942} {'cut': 24, 'direct': 491, 'size': 149, 'source': 793, 'target': 6, 'unreachable': 2996}
29 {'L': 5836, 'W': 3190, 'nontrivial': 484, 'positions': 1000, 'prefix_boards': 8644, 'root_decided': 773, 'secondary': 140, 'verified_loss_arcs': 414, 'verified_win_arcs': 724} {'cut': 25, 'direct': 479, 'size': 113, 'source': 1028, 'target': 9, 'unreachable': 4182}
37 {'L': 6581, 'W': 3305, 'nontrivial': 416, 'positions': 1000, 'prefix_boards': 3328, 'root_decided': 873, 'secondary': 124, 'verified_loss_arcs': 332, 'verified_win_arcs': 424} {'cut': 22, 'direct': 392, 'size': 132, 'source': 714, 'target': 2, 'unreachable': 5319}
47 {'L': 7135, 'W': 3451, 'nontrivial': 388, 'positions': 1000, 'prefix_boards': 1435, 'root_decided': 961, 'secondary': 106, 'verified_loss_arcs': 166, 'verified_win_arcs': 342} {'cut': 17, 'direct': 284, 'size': 93, 'source': 431, 'target': 1, 'unreachable': 6309}
67 {'L': 9985, 'W': 3352, 'nontrivial': 179, 'positions': 1000, 'prefix_boards': 1083, 'root_decided': 983, 'secondary': 29, 'verified_loss_arcs': 92, 'verified_win_arcs': 149} {'cut': 3, 'direct': 119, 'size': 31, 'source': 125, 'target': 1, 'unreachable': 9706}
