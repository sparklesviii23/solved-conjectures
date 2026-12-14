# Gordon: any short legal trace is compatible with a winning tail shadow

Private research checkpoint (14 Dec 2026). This identifies a distinction about strategy stealing, not a solution of the opening. Coordinates here are ORDINARY. The only external input for reachability is the near-complete rainbow-path theorem quoted in dec14-gordon-universal.md §1.

## Statement

Let B=(a₁,b₁,…,a_m,b_m), m≥1, be any 2m-move legal word over F_p. Its increments are nonzero and distinct, its partial sums including 0 distinct. Even allow a prescribed immediately preceding word A of length l with AB legal. For every sufficiently large prime p with

    10000 (m+l)² ≤ p,

there is a legal word C such that CAB is legal, and a **winning strategy from the board after CA for the replying player** which makes the prescribed replies b_j whenever the intended moves a_i have been played. Every state CA, CAa₁b₁, …, CAB is losing for the next player. Before B starts the board has exactly 9m unused moves and 9m unvisited vertices; the total prehistory has odd length when m is odd and even length otherwise. One can change this parity at will by adding one more completely isolated label and vertex.

In particular an arbitrary real play fragment comprising a move d and 2m more plies can be replicated by the final move d of a virtual header and a prespecified winning continuation for the player who made d. This holds with **no assumption on the winner from the empty board**. Thus a long overlap theorem allowing virtual histories of unrestricted length and merely a winning continuation (not winning from the start) cannot by itself discriminate the winner. This is not an overlap of two fixed scale-equivariant strategies from the empty board; those may be much harder to align.

## 1. Local certificate

Translate the current position just before B to y₀=0. Put x_i=y_{i−1}+a_i and y_i=x_i+b_i. In a supplied board let D be the live increments; let P contain the current vertex and all relative unvisited vertices. An arrow u→v is present if v−u∈D. An actual move also requires its endpoint still unvisited and its increment not used by an earlier move on this board.

Start P with all 2m+1 trace vertices and D with all 2m trace colors. **All extra arrows on these vertices are allowed.** The following certificate suffices even when the trace has many chords.

* At each x_j add an arrow to a private sink, using a new color.
* For each y_j with j≥1 add two private three-arrow paths
  y_j→z→w→v, one for each h in {a_j,b_j}. The first two colors are new, and v=w+h. Each path uses three fresh vertices. All newly introduced colors are distinct and avoid the original colors.
* Allow no further arrows incident to these auxiliary vertices, except the possible reverse v→w of the last edge of a three-arrow path. In particular v is terminal when entered from w.

Following B normally, both h at y_j have been spent. A move from y_j into a private path loses: after the reply z→w there is no live exit. If instead the first player deviates from the normal route by jumping to a still unused x_j, the reply to its private sink wins immediately. If the deviation jumps to y_j, the normal play so far has spent neither a_j nor b_j. The jump consumes at most one of them. The responder takes the private path with the other h. At z the opponent has the forced move to w, after which using h to v wins. These are all possible first deviations, since earlier trace vertices are visited. On the normal moves to x_j use b_j and follow the trace; at its end only losing private paths remain. This proves the certificate.

## 2. Realization and reachability

Relative to the endpoint of A, its earlier vertices are the negatives of its nonempty suffix sums; call the set L. Let I be the increments of A. We keep P disjoint from L and D disjoint from I. This holds initially by legality of AB. For m≥1 the final sizes before padding are |P|=9m+1, |D|=7m.

Add auxiliary vertices sequentially. For a leaf use a fresh variable u and color u−x_j. For a path use two variables z,w and add the coordinates z,w,w+h and colors z−y_j,w−z. Avoid equal points and equal colors, the lists L,I, and zero colors. Forbid every unlisted coincidence between an ordered difference and a live color:

* For old colors only differences involving a new vertex need be tested. For a three-arrow path the only identities are the allowed differences ±h on w,w+h.
* For new colors test all differences. For the leaf the only identity is the desired edge. For the path compare coefficient vectors in z,w. The color z−y_j can identically occur only from y_j to z, and w−z only from z to w. The vertex w+h does not cause another identity since h≠0.

Writing N=m+l, there are ≤3(10N+N)+3 point exclusions, ≤2(9N+N+1)+1 color exclusions, ≤6·10N·9N old-color comparisons and ≤2·(10N)² new-color comparisons per addition, fewer than 1000N². Every nontrivial affine equality costs at most a 1/p fraction of choices. The same argument allows an isolated extra vertex for the alternate parity (allowing 11N in place of 10N in the estimates).

Pad D with 2m new colors (2m+1 for alternate parity) avoiding all differences on P as well as D, I, and zero. For the last padding color also require k=ΣD not in P∪L. At most (11N)²+25N+1 exclusions per step suffice. The new labels do not affect the certificate. Now |D|=|P|−1.

Translate to ordinary current X=−k and remaining vertices X+(P∖{0}). To prescribe A just before this board, expose temporarily the earlier relative vertices L and the additional colors I. The earlier current is X−ΣI, distinct from zero, and the then unvisited vertices are X+(P∪L) with this earlier current omitted. Their number is |D|+l, not exceeding √p−1. They avoid 0, and the earlier current equals −Σ(D∪I). This is exactly the reachability criterion in dec14-gordon-universal.md §1 with empty prescribed initial prefix. It gives C. Now append A, returning to the desired live board, and use §1.

## 3. Scope

This deliberately leaves a freely chosen long gap before the virtual prefix. The exhibited continuation can answer every move on its supplied board, and all replies prescribed along the specific trace are winning there. It does **not** force an arbitrary actual opponent to visit the gadget, guarantee that earlier virtual moves followed a winning strategy, or place the gadget in a particular pre-existing winning strategy tree.

Replay dec14-gordon-tail03.py checks the induced arcs and backward placement of A for 384 examples, including 5956 trace chords, randomized and structured traces, plus direct minimax for m≤6 (32,036 distinct suffix and deviation subproblems). The theorem's large-p quantifier and the initial bridge rely on the symbolic proof, not these tests.
