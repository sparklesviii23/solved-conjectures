# 554 · OEIS A003192 - The longest uncrossed knight path on a 15 × 15 board

**Status: Proved by exhaustive enumeration**

The maximum is **158 moves** on 159 distinct squares. A move joins two square centers by a straight segment with absolute coordinate differences 1 and 2 in either order. Consecutive moves meet at their shared endpoint. All other pairs must be disjoint. The path is open.

[Paper (PDF)](paper.pdf) · [LaTeX source](paper.tex) · [Path](path.txt) · [Terminal records](terminal.txt) · [Verification log](verification.txt)

## Construction and optimality

Robin Merson gave a [158-move path in 1990](https://mayhematics.com/t/2nb.htm). Its coordinates in [path.txt](path.txt) start at the upper left with column and row numbered from zero. The [archived entry for A003192](https://github.com/oeis/oeisdata/blob/dd7c14a1e21389ed337666e390d3288dfe58134a/seq/A003/A003192.seq) reports Jeff Sponaugle’s optimality calculations through side 14. The result here excludes every path with 159 moves on side 15. Every longer path would have such a prefix.

Split each move at the midpoint of a grid edge. The central axes divide the board into four quarters of 7 × 7 unit cells. Counting half-moves and subtracting finished endpoints forces one horizontal half and one vertical half to score at least 158 each. Their common quarter and its two neighbors can therefore be selected from a finite catalogue. A final search fills the fourth quarter against the two exposed boundaries.

| Stage at 159 moves | Count |
|---|---:|
| Retained quarter configurations | 362,267 |
| Triples within degree and endpoint budgets | 19,356,198 |
| Triples meeting both bounds on the last quarter | 6,410 |
| Acyclic triples | 3,526 |
| Complete assemblies | 5 |
| Connected assemblies | 0 |

All five assemblies contain a separate four-cycle. The same cell search at 158 moves returns four connected records. Counts refer to search records and can include symmetric copies.

## Verification

Run `bash verify.sh` with Elan, Python 3 and a C++17 compiler. The primary search uses about 3.7 GB of memory. The two programs run sequentially.

* [search.cpp](search.cpp) enumerates individual cells and retains all predecessor transitions for exact reconstruction.
* [independent.cpp](independent.cpp) enumerates ordered segments in whole strips. Both programs produce the same sorted catalogue and exclude 159 moves.
* [verify.py](verify.py) checks all 12,246 nonadjacent pairs in Merson’s path, enumerates the 256 local subsets, and reconstructs and tests every record in [terminal.txt](terminal.txt).
* [Proof.lean](Proof.lean) proves the selection of the two halves and the score inequalities used in pruning. The finite searches run in C++.

Each terminal record gives a move count and four 49-letter words in the order $A,B,D,C$ of the paper. Each word lists the cells in increasing local row, then column. Letters A through Q denote the empty cell, the eight singletons and the eight pairs in the order of Section 1.2. The maps of local coordinates $(x,y)$ into global coordinates are $(x,y)$, $(x,14-y)$, $(14-y,x)$ and $(14-x,14-y)$, respectively.
