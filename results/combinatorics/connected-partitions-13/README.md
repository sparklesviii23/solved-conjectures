# 565 · OEIS A145835 - Connected partitions of the 13 × 13 grid

**Status** · Proved by exact modular enumeration

[Paper (PDF)](paper.pdf) · [LaTeX source](paper.tex) · [Exact integer](count.txt) · [Residues](reflect13.txt) · [Lean](Proof.lean) · [Verification log](verification.txt)

The number of partitions of the 13 × 13 grid into nonempty, orthogonally connected blocks is

    4369608833708093108806919582081093164331017658881782038990345887750961523349816

The 169 sites have fixed positions, the blocks are unlabelled and a block may contain holes. A rotation or reflection counts separately whenever it changes the partition.

## Prior data

Brian Kell's [OEIS A145835](https://oeis.org/A145835) counts compositions of the square grid graph. Its [archived entry](https://github.com/oeis/oeisdata/blob/956eed35b669811a09e2e883867ac382134c1a7d/seq/A145/A145835.seq) credits Frank Simon for sides 7 through 10 and John F. Rudge for sides 11 and 12. The [smaller square checks](previous.csv) use [Rudge's table](https://github.com/johnrudge/oeis/blob/main/tables/a145835.csv). The rectangular version is [A110476](https://oeis.org/A110476).

## Signed transfer

Write $E$ for the adjacency edges. A connected partition has exactly one edge set $S$ containing all edges internal to its blocks and no others. Conversely the components of $S$ give such a partition with this representative precisely when each absent edge has disconnected endpoints. For an edge $e$ let $J_e(S)$ indicate that its endpoints are connected by $S$. The count is

$$
\sum_{S\subseteq E}\prod_{e\in E\setminus S}(1-J_e(S)).
$$

Selecting the negative term of an absent edge marks the edge and changes the sign. For the set $D$ of marks, let $P$ and $Q$ be the connectivity relations of $S$ and $S\cup D$ restricted to the current boundary. Every block of $P$ lies inside one of $Q$. A completed term contributes its sign exactly when every mark has endpoints connected in $S$.

When the last site of a $P$-block leaves the boundary, that component cannot acquire another edge. Reject the term if the corresponding $Q$-block still has a representative. Otherwise that $Q$-block also closes. Forgetting one site at a time ensures that no unsatisfied mark can be lost when a whole block closes.

An absent horizontal edge remains unexpanded while its endpoints are on the boundary. If the endpoints become equal in $Q$, every completion satisfying the marks makes its factor zero. Such a branch can be discarded. For a processed horizontal edge still on the boundary, equal $P$-labels therefore encode a selected edge and unequal labels encode a pending factor.

The [fixed-direction scan](transfer.cpp) starts with the $2^{12}$ interval partitions of the first row. At each subsequent site it expands the pending edge to the right of the old site, if present. It tries a selected, unmarked absent or marked absent vertical edge, forgets the old site and processes the edge to the new site's left. It checks all remaining pending factors after the joins. After the last row only states with $P=Q$ contribute, and all their pending factors are one.

## Exactness and verification

The grid has 312 edges. The count is at most $2^{312}$, so the [residue modulo $2^{320}$](13.txt) fixes the integer uniquely. The [second scan](reflect.cpp) reverses the boundary after each row, gives the new site a separate position and relabels both partitions on deletion. Both programs use the same state cache. The second scan computes the [six residues](reflect13.txt) modulo $2^k-1$ for $k=63,62,61,59,55,53$. Their pairwise coprime moduli have product greater than $2^{312}$.

The [Lean proof](Proof.lean) establishes uniqueness of the displayed integer from either residue calculation and the bound, conditional on the transfer evaluations. The [Python checker](verify.py) compares both scans at all thirteen heights, checks the published square terms and independently enumerates connected blocks on stored rectangles of at most 16 cells.

Run [bash verify.sh](verify.sh) with Elan, Python 3.9 or later and a C++17 compiler supporting unsigned 128-bit integers. The two large scans run consecutively. Allow about 12 GB of memory for the transfer.

For a quick check, run `python3 -I verify.py` to verify the supplied tables and repeat small transfers. Run `python3 -I verify.py --full` for both full transfers without Lean.
