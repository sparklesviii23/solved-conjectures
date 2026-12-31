# 551 · OEIS A175002 - Strict still lifes with twelve cells in Maze

**Status: Proved by exhaustive enumeration**

There are **40,747** strict still lifes with twelve live cells under the Maze rule B3/S12345, up to translation, rotation and reflection. Identifying translations alone gives 323,084 configurations.

[Paper (PDF)](paper.pdf) · [LaTeX source](paper.tex) · [Catalogue](patterns.txt) · [Lean lemma](Proof.lean) · [Verification log](verification.txt)

## Counting convention

A live cell survives with one to five live neighbors. A dead cell is born with exactly three. Neighbors include the four diagonals. Following [Cruz Cabrera’s convention](https://github.com/joelcanary/still-lifes-move-highlife-2x2/blob/7f22aef99c6c8716f07b2af5f8e02b9110789ee1/src/stilllife.c), an island is an eight-connected component. Strictness excludes every partition of the islands into two or more nonempty stable groups.

| Islands | 1 | 2 | 3 | 4 | 5 | 6 | Total |
|---|---:|---:|---:|---:|---:|---:|---:|
| Translations only | 135,416 | 133,992 | 47,516 | 5,960 | 200 | 0 | 323,084 |
| All square symmetries and translations | 17,116 | 16,836 | 6,006 | 760 | 29 | 0 | 40,747 |

## Exhaustion

If a stable partial set has a strict completion with no adjacent additions, the complementary islands must be unstable in isolation. Their live cells retain their neighbors. Some dead cell on the boundary of the partial set must therefore have exactly three neighbors in the complement. This gives a finite set of candidate triples. [Maze.extension](Proof.lean) formalizes this step.

The [breadth-first search](layer.cpp) merges equivalent states after each insertion. The [depth-first search](maze.cpp) fixes the first cell and uses disjoint branches. Both recover the [A175002 prefix](https://github.com/oeis/oeisdata/blob/main/seq/A175/A175002.seq) through eleven cells and give the same set of twelve-cell patterns.

## Verification

Run `bash verify.sh` with Elan, Python 3 and a C++17 compiler. The [independent checker](verify.py) tests stability, island partitions and the eight symmetries for every catalogue entry. Each line in [patterns.txt](patterns.txt) gives the rows of a tight bounding rectangle separated by `/`, with `O` for live cells and `.` for dead cells.
