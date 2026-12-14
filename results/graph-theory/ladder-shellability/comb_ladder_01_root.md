# Lane 01: fixed single root on a two-row strip

Agarwal–Basak–Dubey–Ghosh, arXiv:2612.16996v1, Question 9.3. This is an exact sublemma, not the whole claim. Computer-assisted check: comb_ladder_01_root.py (Python 3, no dependencies; run with assertions enabled).

Write k-sets on the disconnected side, i.e. complements of facets. In any equal-size family a sufficient and necessary shell condition for A earlier than B is an earlier set B' obtained from B by deleting one element and adding one member of A∖B. Indeed the common-face inclusion criterion for a pure shelling gives exactly B'∖B={u}⊆A∖B.

Fix a root outside a two-row grid of m columns; root is adjacent only to the top corner of the first column and either one corner t of the last column. For any d, use d-subsets of the grid for which the induced graph on those vertices and the root is disconnected. Their complements admit a shell order. This applies to k-sets in either ladder containing vertex x at column 0 but not its mate y; delete the fixed x for the strip formulation, d=k−1.

Represent each column by . (empty, code 0), a (top, 1), b (bottom, 2), X (both, 3). Track the following signed states while reading left to right, before incorporating the final right attachment. State s starts at 1. State 0 means no current run; positive s records the last column when all vertices are attached to the root; negative s in −1,−2,−3 means the current run has no attachment and has last column −s. The state −4 records a permanently disconnected, completed component. The update for symbol q is:
* −4 is absorbing.
* For a negative run, if (−s)&q is nonzero, take −q, else −4.
* Otherwise take 0 for an empty column, q for a column meeting the preceding mask s, or −q for a disjoint nonempty column.
Here & is bitwise intersection; the rule follows because each occupied column is connected and consecutive columns communicate exactly when their masks meet. Final disconnection means −4 or a negative run not meeting t.

Order words at the first difference, with the symbol list depending on the common prefix state:

    t=1 (right top):     1 .baX; −1 a.Xb; −2 b.Xa; −4 Xb.a.
    t=2 (right bottom):  1 b.aX;  0 ab.X; −1 .aXb; −2 .bXa.
    All omitted states: .abX.

Each is a total order (trie with fixed child orders). The following finite check handles words of ALL lengths. Read a pair A,B with symbols a,v. Track both states, comparison of A vs B, and a bit indicating some vertex of B∖A seen. Discard A later than B. In parallel keep the set of possible records for earlier swaps B': current strip state, bits indicating removal and insertion used, comparison to B. The still-unmodified record is implicit. At each step try removing at most one selected bit of v and inserting at most one bit in a but not v, disallowing a second removal or insertion. Compare at the first differing symbol; its state is identical to B's until then. Discard later candidates. A completed earlier swap with state −4 will remain valid no matter what the suffix is, so discard that pair-state. The program's nxt function is precisely this powerset update.

Mark target states where A precedes B, both disconnected, B∖A nonempty, and no complete earlier disconnected swap survives. Weight each transition by popcount(a)−popcount(v). A shell violation must reach a target at total weight zero. Keep only states able to reach a target and compute a potential D with D[start]=0 and D[z]≥D[i]+weight for every edge i→z in this subgraph. In both runs all target potentials are ≤−1. By telescoping, no violation exists. Replay outputs columns t, reachable states/edges, target count, coaccessible states/edges, maximum target potential:

    1 749 6327 37 297 2432 −1
    2 715 6206 30 293 2431 −1
