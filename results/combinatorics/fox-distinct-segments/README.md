# 587 · OEIS A401316 - Self-avoiding paths with distinct run lengths

**Status** · Proved by exact enumeration

[Paper (PDF)](paper.pdf) · [LaTeX source](paper.tex) · [Computation record](table.txt) · [Lean](Proof.lean) · [Verification log](verification.txt)

There are 96,532,352 self-avoiding paths from (0,0) to (16,16) on the integer lattice inside the closed square with these opposite corners, using unit horizontal and vertical steps and having pairwise distinct lengths of maximal straight segments.

The square contains $17^2$ vertices. A path may touch the boundary but may never visit a vertex twice. A run is a maximal consecutive sequence of steps in one direction. Reusing its length later is forbidden even on a different axis. Paths are distinguished by their ordered vertex sequences.

## Prior data

[Eric Fox's OEIS A401316](https://github.com/oeis/oeisdata/blob/57bbd254e161585873f56950ff19ba6dc4aeb66c/seq/A401/A401316.seq) gives the definition. The [earlier entries](https://oeis.org/A401316/b401316.txt) end with 21,117,612 paths at side 15. In the related sequence [A400112](https://oeis.org/A400112), the restriction applies only to consecutive runs.

## Exhaustive search by runs

### Decomposition

Let $n>0$ be the side length. A path starts east or north, and reflection in $y=x$ gives a bijection between the two possibilities. A reversal of direction without a turn immediately revisits a vertex. Thus successive runs alternate horizontal and vertical, and at every run after the first there are at most two signs to try.

Each run length belongs to $\{1,\ldots,n\}$. As the lengths are distinct, there can be at most $n$ runs. This also proves termination of the following recursion, independently of the size of the visited set.

### Recurrence

A state consists of the endpoint $z$, the next axis $a$, the set $U$ of unused lengths and the set $S$ of vertices already visited. Let $e_a$ denote a positive unit vector along axis $a$ and write $b$ for the other axis. For $s\in\{-1,1\}$ define

$$R(z,a,s,j)=\{z+tse_a:1\le t\le j\}.$$

If $z=(n,n)$ the contribution is one. Otherwise, for each sign and each $j\in U$, include the child

$$(z+jse_a,\ b,\ U\setminus\{j\},\ S\cup R(z,a,s,j))$$

exactly when every vertex of the run lies inside the square and outside $S$. Sum these contributions. The empty sum is zero. At an east-first root of length $i$ the endpoint is $(i,0)$ and the visited vertices are $(0,0)$ through $(i,0)$.

### Exhaustiveness

The next run of any completion has one uniquely determined sign and length. It passes the tests above, and deleting it from the description leaves a completion of its child. Conversely an accepted run and a child completion concatenate to a simple path. Alternating the axes ensures a turn at the join and makes each selected segment maximal. Induction on $|U|$ establishes the recurrence. The far corner cannot lie strictly inside a straight run, since continuing would leave the square.

### Implementation

The [search](search.cpp) stores the same visited set by rows and by columns. It extends one unit at a time in each sign, stopping at the first occupied vertex or the boundary. An already used length prevents a recursive call at that distance, but the scan continues to larger lengths. Each new bit is marked in both representations and cleared on return from the sign. The first run is extended from one root to the next, so previously marked vertices in row zero remain part of the new prefix.

## East-first counts and verification

The [matrix](table.txt) records paths by first length and number of runs. The following two marginal distributions both sum to 48,266,176. Doubling accounts for north-first paths.

| First length | Paths | Segment count | Paths |
|:---|:---|:---|:---|
| 1 | 1,444,763 | 1 | 0 |
| 2 | 1,341,374 | 2 | 0 |
| 3 | 1,274,645 | 3 | 14 |
| 4 | 1,221,415 | 4 | 168 |
| 5 | 1,299,024 | 5 | 1,560 |
| 6 | 1,296,096 | 6 | 10,776 |
| 7 | 1,370,059 | 7 | 96,576 |
| 8 | 1,473,617 | 8 | 378,872 |
| 9 | 1,771,835 | 9 | 1,903,620 |
| 10 | 1,992,386 | 10 | 3,488,080 |
| 11 | 2,376,857 | 11 | 11,680,292 |
| 12 | 2,936,759 | 12 | 8,725,794 |
| 13 | 3,807,654 | 13 | 16,069,010 |
| 14 | 5,119,526 | 14 | 2,775,228 |
| 15 | 6,943,767 | 15 | 3,002,650 |
| 16 | 12,596,399 | 16 | 133,536 |

The search uses 64-bit unsigned counters. For $j$ available lengths, an upper bound on the number of prefixes including the current one is $B_0=1$, $B_j=1+2jB_{j-1}$. There are at most two signs for each next length. The bound $B_{16}<2^{64}$ includes the two choices of initial direction and every incomplete prefix.

The [second enumeration](endpoint.cpp) allows either initial direction and counts only paths with the first run shorter than the last. Reverse the path and rotate the square by a half turn. This involution exchanges the two lengths, which differ, and preserves the number of runs. Thus the new count at each run count must equal the corresponding east-first count.

After a first length $i$, some unused length larger than $i$ must remain for the last run. This run must also contain the $i$ vertices immediately before the target in its row or column as interior vertices. If both possible sets already meet the visited prefix, the program forbids a turn there. It still permits the current run to continue to the target. The two searches agree for each number of runs.

The [Python checker](verify.py) performs a separate unit-step search through side eight. It records a length as used only when a turn occurs and tests the final run at the endpoint. This permits comparison of every entry of the small matrices. The full replay compares the totals with the [earlier counts](previous.txt) through side 15 and the complete matrix at side 16.

The [Lean proof](Proof.lean) checks the dimensions and doubled sum of the 16 by 16 matrix, together with the counter bound. The matrix entries are supplied by the finite search.

Run [bash verify.sh](verify.sh) with Elan, Python 3.9 or later and a C++17 compiler such as GCC or Clang. The maximum recursion depth is sixteen. The complete replay runs two independent searches concurrently. CXX selects the compiler.

For a quick check, run `python3 -I verify.py` to verify the supplied records and smaller examples. Run `python3 -I verify.py --full` for the complete computation without Lean.
