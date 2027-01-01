# 585 · OEIS A394479 - Staircase hexominoes on a 24 × 24 square

**Status** · Proved by exact enumeration

[Paper (PDF)](paper.pdf) · [LaTeX source](paper.tex) · [Exact integer](count.txt) · [Computation record](table.txt) · [Lean](Proof.lean) · [Verification log](verification.txt)

The number of tilings of a fixed 24 × 24 square by monominoes and translations of the staircase hexomino in its given orientation is 28592607555320950560020781182019447473589162.

Place the origin at the lower left. The staircase consists of the six cells with lower-left coordinates $(x,y)$ satisfying $x,y\ge0$ and $x+y\le2$. Thus its rows have lengths three, two and one from bottom to top. Each copy is a translate of this same set. All remaining cells are filled with unit squares. Different placement sets count separately.

## Prior data

[Alois P. Heinz's OEIS A394479](https://github.com/oeis/oeisdata/blob/09211eb3df212684d905542ce0a35386fb751dd1/seq/A394/A394479.seq) gives the definition. The [earlier table](https://oeis.org/A394479/b394479.txt) ends at 23. The staircase is the Ferrers tile $(3,2,1)$. The related [width-five table](https://oeis.org/A396311) uses a strip with the same tile.

## Boundary transfer for the staircase

### Placement sets

Write $n$ for the side of the square and index the rows from zero. Specify a staircase by the lower-left cell of its bounding box, called its anchor. An anchor at $(x,y)$ uses the intervals $[x,x+2]$, $[x,x+1]$ and $\{x\}$ in the three rows starting at $y$. Both coordinates lie between zero and $n-3$. Every set of pairwise disjoint staircase placements determines one tiling because the remaining monominoes are forced.

### Two rows suffice

Before choosing anchors in row $y$, let $A$ be the set of occupied columns in row $y$ and $B$ those in row $y+1$, due to previous anchors. Nothing in later rows can be occupied. The horizontal intervals of each earlier placement are nested, so $B\subseteq A$.

An anchor column $x$ is individually feasible precisely when $x,x+1,x+2$ lie outside $A$. Indeed the second interval then avoids $B$ and the third row has no earlier placements. A set $C$ of feasible columns is simultaneously possible exactly when distinct elements have distance at least three. This separates their first intervals, and hence all their intervals.

### Recurrence

Write $C+1=\{x+1:x\in C\}$. With the current row complete, the next state is

$$(A',B')=\big(B\cup C\cup(C+1),C\big).$$

Begin with weight one at $(\varnothing,\varnothing)$. For every possible $C$, including the empty set, add the current weight to its successor. At the end sum the weights of all states. There are exactly $n-2$ rows of legal anchor positions, and arbitrary occupancy in the two remaining rows is allowed because a monomino covers each unoccupied cell.

Induction on the row gives a bijection between transition histories and placement sets. In one direction the successive sets $C$ specify the placement set uniquely. Conversely the anchors of any tiling satisfy the feasibility test when their row is processed, and force a unique transition at that step.

### Enumeration of the transitions

The [program](stairs.cpp) stores each column set as a bit mask. The available mask deletes $A$ and its right shifts by one and two. The recursion emits the current selection, then tries each possible least additional column in increasing order. For a chosen column it removes that column and the next two positions, retaining only higher candidates. Every legal set has one increasing order, so this enumerates it exactly once.

Starting from the empty pair, the program constructs the closure under these transitions. The column bound depends only on the width. The same transition list therefore applies at each admissible height.

## Counts and verification

There are 22 possible starting columns at side 24. Separation by three permits at most eight anchors in the last admissible row. The [computed table](table.txt) separates the [total](count.txt) by this number.

| Anchors in the last possible row | Tilings |
|:---|:---|
| 0 | 355374989223558494091136213093697683916350 |
| 1 | 2501687222208368390665768246416257200076752 |
| 2 | 6895214085405143356311496176639108506618254 |
| 3 | 9429331774348097299692648916037899987900080 |
| 4 | 6691589659912942659266662315050731761752675 |
| 5 | 2351050532142188501867304959448198726902377 |
| 6 | 352558669195871967683718401110023203844366 |
| 7 | 15745728169588493382026396640840686032778 |
| 8 | 54894715191397060019557582689716545530 |

The state closure has 367,411 pairs and 11,014,368 transitions. After 22 applications of this map the entries in the second column sum to the integer in Result 1.1. The row with no final anchors agrees with the count at height 23 because deleting the last row then removes only monominoes.

The transfer stores a nonnegative integer as three 64-bit limbs. Each limb sum, including the incoming carry, fits in 65 bits and is formed in an unsigned 128-bit register. A check after every addition rejects any outgoing carry beyond the third limb. Thus a completed run has performed exact integer additions.

The [independent Python enumeration](verify.py) generates translated tile masks, selects the first uncovered square and tries each tile covering that square and disjoint from all earlier tiles. Every completed tiling has one tile covering that chosen square. The recursion checks rectangles of widths three through eight and heights between three and the width. The full transfer agrees with the [earlier squares](previous.txt) through side 23.

The [Lean proof](Proof.lean) adds the nine hexadecimal counts and verifies the decimal result, conditional on the computed subdivision. Completeness of the subdivision follows from the transfer argument.

Run [bash verify.sh](verify.sh) with Elan, Python 3.9 or later and a C++17 compiler such as GCC or Clang. The compiler must support unsigned 128-bit integers. Assertions remain enabled. CXX selects the compiler.

For a quick check, run `python3 -I verify.py` to verify the supplied records and smaller examples. Run `python3 -I verify.py --full` for the complete computation without Lean.
