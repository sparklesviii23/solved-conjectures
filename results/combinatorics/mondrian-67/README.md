# 555 · OEIS A276523 - The Mondrian square of side 67

**Status: Disproved by exhaustive enumeration**

A $67 \times 67$ square cannot be partitioned into at least two pairwise noncongruent integer rectangles with largest and smallest areas differing by at most 15. The minimum difference is **16**. All sides are parallel to the sides of the square. Rotating a tile preserves its shape.

[Paper (PDF)](paper.pdf) · [LaTeX source](paper.tex) · [Dissection](witness.txt) · [Counts](counts.txt) · [Lean](Proof.lean) · [Verification log](verification.txt)

**Prior result.** Michel Gaillard [reported an optimum of 16](https://github.com/HoustonWeHaveABug/MondrianPuzzle/blob/212ab841114c5cf988c9c6bc05161867ffb23159/mondrian_achievements.txt#L228-L251) in version 13.2 of *MondrianPuzzle*, [23 February 2026](https://github.com/HoustonWeHaveABug/MondrianPuzzle/commit/212ab841114c5cf988c9c6bc05161867ffb23159). The [OEIS A276523 entry](https://oeis.org/A276523) gives an upper bound of 16. The [December 2026 enumeration of rectangle sets](https://www.transoperability.com/research/061/) counts 93,349 sets with defect at most 15 and total area 4,489. A rectangle set need not admit a packing.

This directory checks Gaillard's dissection and gives an independent exhaustive search for the lower bound. The [original solver](https://github.com/HoustonWeHaveABug/MondrianPuzzle/blob/212ab841114c5cf988c9c6bc05161867ffb23159/mondrian.c) separates the search for the two coordinates. The [independent code](search.cpp) places a tile at a specified corner of an orthogonal staircase.

## Upper bound

The [20 rectangles](witness.txt) are Gaillard's coordinates. The notation `x×y;w×h` uses the ASCII letter x for multiplication. The covered cells have column indices from $x$ through $x+w-1$ and row indices from $y$ through $y+h-1$. [Direct verification](verify.py) gives one covering per cell, distinct unordered side pairs, minimum area 216 and maximum area 232.

## Area reduction

Cutting through the interior of a tile along a horizontal line avoiding horizontal edges expresses its left coordinate as a sum of integer widths. The bottom coordinate is integral by the vertical version of the argument. Cell enumeration therefore suffices.

Let $L$ be the minimum tile area, $k$ the number of tiles and $N=67$. Any dissection of defect at most 15 satisfies

$$
kL\le N^2\le k(L+15),\qquad k\ge 2.
$$

For each attainable $L\le\lfloor N^2/2\rfloor$, form the set of unordered side pairs of area between $L$ and $L+15$ with sides at most $N$. A subset sum with states indexed by area, cardinality and a flag for attaining $L$ counts all 93,349 qualifying sets. There are 64 values of $L$, and $4\le k\le26$.

Let $b$ be the shortest side available in a window. An edge of length strictly between $N-b$ and $N$ leaves a positive total gap smaller than $b$ on a parallel line through the tile. The gap cannot be filled. This removes all but 19,079 sets in 52 windows. The C++ program independently lists the surviving subsets by inclusion and exclusion. Each shape is available in both orientations, with a square entered only once. The coordinate search keeps all compatible subsets for a fixed pair $(k,L)$ together. Requiring a tile intersects the family with the subsets containing its shape. Rejecting a shape removes those subsets. In particular, a shape cannot recur after rotation.

## Exhaustion by staircases

Use Cartesian coordinates with origin at the southwest corner. The unfilled set is a union of rectangles reaching the northeast corner, with undominated southwest corners $P_i=(N-X_i,N-Y_i)$ listed from northwest to southeast. Their distances satisfy

$$
X_1>\cdots>X_m>0,\qquad 0<Y_1<\cdots<Y_m.
$$

Initially there is one corner with $X_1=Y_1=N$. Write $X_{m+1}=Y_0=0$ and let $d_i=X_i-X_{i+1}$ and $e_i=Y_i-Y_{i-1}$.

Each $P_i$ requires a distinct tile starting there. The cells immediately west and south are outside the remaining set. In a completion, choose the first $i$ whose tile width $w$ is at most $d_i$. Such an index exists since $d_m=X_m$. The tile height $h$ is at most $e_i$. For $i=1$ the north boundary gives this bound. For $i>1$ the preceding tile extends strictly east of $P_i$'s column and would overlap a taller tile.

The search branches on this first index and all its eligible tiles. For every earlier corner it records the strict lower bound on width. Since $w\le d_i$ and $h\le e_i$, removal leaves a staircase. Replace $(X_i,Y_i)$ in order by

* $(X_i,Y_i-h)$ if $h<e_i$,
* $(X_i-w,Y_i)$ if $w<d_i$.

Every other corner and its previous restrictions persist. A completed dissection follows one of the branches at each step. Each step removes one tile.

## Necessary conditions used for pruning

1. **Corner symmetry.** A rotation and possibly a reflection put a longest side among all tiles meeting a square corner at the southwest corner, running horizontally. Write $s$ for this initial width. Every tile subsequently covering an original square corner has both sides at most $s$. In a nonempty staircase the northeast cell is still free. If $X_1=N$ or $Y_m=N$, the northwest or southeast cell respectively is also free. Each requires some compatible tile. Ties in $s$ are allowed.

2. **Line gaps.** After discarding shapes outside every admissible subset, recompute $b$. With maximum perpendicular reach $t$, each side parallel to a line through a tile is at least $g(t)=\max(b,\lceil L/t\rceil)$. In a free interval of length $D$, a tile side must therefore equal $D$ or be at most $D-g(t)$. The tables `minC[t][D]` and `minH[t][D]` encode this test for widths and heights.

3. **Future orientations.** Put $B=X_1$ and $C=Y_m$. On the lowest row of any unplaced tile the free interval has length $X_i$ for some $i$, and its height is at most $Y_i$. Its width must pass the line test for $(t,D)=(C,X_i)$. Likewise, on its leftmost column the height passes the test for $(B,Y_j)$ and its width is at most $X_j$. The two indices may differ. Failure excludes this orientation throughout the branch. A tile at $P_i$ must satisfy both tests with index $i$. For a tile at the northeast corner the stronger search also tests the top row and rightmost column.

4. **Long tiles.** For each $i$, consider shapes whose only surviving orientation has width greater than both $B/2$ and $X_{i+1}$. These tiles overlap pairwise in horizontal projection, so they have disjoint vertical projections. Each lies within the northern $Y_i$ rows. At most $f$ such shapes may be omitted, where $f$ is the total number of available unused shapes minus the number still required. If $r$ shapes qualify, the necessary inequality is $3(r-f)\le Y_i$. All surviving windows have $b\ge3$. The transposed test uses height greater than both $C/2$ and $Y_{i-1}$.

5. **Adjacent corners.** At $P_i$ with $i>1$, consider the column of its first cell up to the level of $P_{i-1}$. In the basic search, if no candidate can stop within the $e_i$ rows, a tile in this column crosses that level. In the stronger search the same conclusion follows if no candidate has height equal to $e_i$ or at most $e_i-g(X_i)$. Indeed, if the first tile stops short by a positive distance smaller than $g(X_i)$, the next tile in this column must cross the level. It starts to the right of, or on, the vertical step at $P_i$ because the cells immediately west are already occupied. Hence its width is at most $X_i$. In either case the crossing tile blocks the row at $P_{i-1}$ after $d_{i-1}$ cells. A positive gap on this row needs width at least $g(C)$, strengthened to $g(Y_{i-1})$ because the cells below this interval are occupied. Applying this implication from southeast to northwest preserves all completions.

6. **Deferred corners.** When all earlier corners overhang their east steps, the available interval above $P_i$ is exactly $e_i$ cells high. Every tile intersecting this interval has width at most $X_i$. The stronger search applies the corresponding line test and checks that any newly exposed corner admits a candidate. For the upper new corner this includes the residual interval of height $e_i-h$. These checks use the old global breadth and height as safe upper bounds.

The stronger tests are enabled for $k\ge24$. The search terminates with an error on reaching depth $k$ in any of the defect-15 windows. A positive control forces the dimensions of the defect-16 witness after reflection and requires the complete tiling to be reached.

## Replay

Run `bash verify.sh` with Python 3, a C++17 compiler and Elan. The script verifies the dissection, recomputes both subset counts, audits every search log, runs the positive control and repeats the coordinate search through 21 tiles. [Proof.lean](Proof.lean) checks the concrete rectangles for containment, distinct shapes, disjoint interiors, area sum and extrema. It also checks the line-gap inequality and the height restriction at a step. The lower bound uses the C++ enumeration.

Run `bash verify.sh --full` to repeat every coordinate search and compare the counts at all depths. The default is four concurrent jobs. Set `JOBS` to change this number.

Each row of `counts.txt` gives $k$, $L$, the number of eligible shape sets, the inclusive lower and upper limits on $s$, the number of recursive calls and the counts at depths $0,1,\ldots,k$. The 26-tile case is split by $s$. The script checks exact coverage of the width ranges and compares all replayed counts.

## Counts

| Tiles | Shape sets | Search calls |
|---:|---:|---:|
| 4 | 7 | 8 |
| 5 | 64 | 36 |
| 6 | 54 | 35 |
| 7 | 45 | 175 |
| 8 | 74 | 759 |
| 9 | 1,581 | 6,953 |
| 10 | 557 | 5,728 |
| 11 | 281 | 44,735 |
| 12 | 841 | 50,673 |
| 13 | 2,891 | 370,605 |
| 14 | 168 | 277,576 |
| 15 | 1,237 | 1,175,323 |
| 16 | 3,018 | 2,513,607 |
| 17 | 1,152 | 12,312,185 |
| 18 | 367 | 35,923,966 |
| 19 | 2,716 | 143,268,665 |
| 20 | 137 | 121,543,042 |
| 21 | 89 | 125,978,251 |
| 22 | 1,642 | 9,792,846,635 |
| 23 | 61 | 3,507,970,916 |
| 24 | 1,317 | 9,090,132,634 |
| 26 | 780 | 43,076,924,039 |
| **Total** | **19,079** | **65,911,346,546** |

No branch reached the required tile count. Hence the defect is at least 16, and the 20-tile dissection attains 16.
