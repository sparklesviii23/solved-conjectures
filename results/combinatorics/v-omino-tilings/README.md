# 586 · OEIS A322495 - Fixed V-ominoes on the 12 × 12 square

**Status** · Proved by exact enumeration

[Paper (PDF)](paper.pdf) · [LaTeX source](paper.tex) · [Exact integer](count.txt) · [Computation record](table.txt) · [Lean](Proof.lean) · [Verification log](verification.txt)

The number of tilings of the 12 × 12 square by translations of the standard V-ominoes of areas 1, 3, 5 and all larger odd sizes that fit is 3042688701839256277256.

For $m\ge0$, the tile has a horizontal arm and a vertical arm of $m+1$ cells meeting at a common end, for a total of $2m+1$ cells. In the standard orientation both arms extend from the lower left, one rightwards and one upwards. The case $m=0$ is a unit square. Positions are fixed and each tile must use this orientation.

## Prior data

[Alois P. Heinz's OEIS A322495](https://github.com/oeis/oeisdata/blob/571197984aeda7b8b680fe3a1f6a43f9898cd441/seq/A322/A322495.seq) gives the definition. The [square table](https://oeis.org/A322495/b322495.txt) ends at 11. The [rectangular array A322494](https://oeis.org/A322494/b322494.txt) covers side sums through 23. The square treated here has side sum 24.

## Row transfer by occupied heights

### Fixing an orientation

Reflect the entire board from left to right. This is a bijection to tilings in which each vertical arm rises from the right end of its horizontal arm. The reflection is applied to every tile at once. In particular it introduces no new orientation choices.

Every tile begins in its bottom row. At the start of row $r$, record in each column $j$ the number $h_j$ of consecutive cells, starting with this row, already occupied by vertical arms. An earlier tile has only one vertical column above its first row. If several earlier tiles use the same column at different heights, at most one can extend into the current row. Thus the vector records all constraints on future rows.

### A complete row

Let $s$ be the number of rows remaining including the present row. Scan columns in increasing order. When $h_j>0$, pass over the occupied cell and write $h_j-1$ in the new vector. Otherwise column $j$ is the first uncovered cell. Any tile covering it has its bottom row here. Its horizontal arm must start at $j$, because all cells further left in this row have already been assigned.

Try each $m$ with $0\le m<s$, $j+m<n$ and

$$h_j=h_{j+1}=\cdots=h_{j+m}=0.$$

The new vector has zeros at $j$ through $j+m-1$ and the value $m$ at $j+m$. Resume at column $j+m+1$. The conditions suffice because the only new cells in higher rows lie in a column with a zero height and the arm ends within the board.

### Counting histories

Give the all-zero vector weight one initially. After processing a row, sum the incoming weights at each output vector. A tiling determines all choices by the tile occupying its first free cell at each step. Conversely each choice satisfies all previously recorded constraints. The resulting disjoint placements cover the board after the last row. This proves by induction that the weight of the final zero vector is the tiling count.

At the start of the final row every height is zero or one and only $m=0$ fits. Each vector therefore has a unique completion. Grouping by the number of occupied cells in this row gives a disjoint subdivision before the final transfer.

### Exact storage

The [transfer](frontier.cpp) stores each of twelve heights in four bits. The largest possible height is eleven. One 64-bit word therefore identifies each vector without truncation. Separate maps hold the current and next layers, with equality checked on the full key. Nonnegative weights use unsigned 128-bit integers. Every addition is checked for wraparound before the result is stored.

## Boundary counts and verification

Immediately before the last row, 2,048 vectors have positive weight. The [transfer record](table.txt) groups them by the number of cells occupied from below. The sum is the [one-line count](count.txt).

| Occupied cells in the last row | Tilings |
|:---|:---|
| 0 | 37876651976198622789 |
| 1 | 259494999210196335380 |
| 2 | 705761312327405220373 |
| 3 | 973373810694692184820 |
| 4 | 722704234998699942162 |
| 5 | 284142358921894563727 |
| 6 | 54777117381510577536 |
| 7 | 4444278286348676392 |
| 8 | 113484874493584006 |
| 9 | 453143246256945 |
| 10 | 24570313125 |
| 11 | 1 |
| 12 | 0 |

The first column is necessarily below twelve for positive weight. In the reflected orientation the first column of the board cannot contain the vertical extension of a nontrivial tile. For eleven occupied cells there is exactly one tiling. The table counts the tilings with full multiplicity.

The [independent checker](verify.py) generates all translated tile masks. At each recursive call it tries every tile that covers the least uncovered cell and is disjoint from previously chosen tiles. This recurrence agrees on 45 rectangles through side eight with the [rectangular data](rectangles.txt). The full transfer reproduces the [earlier squares](previous.txt) through side eleven.

The largest layer occurs after row six with 4,139,644 vectors. The following layer has 4,101,888. At the last step only the all-zero vector remains, and its weight equals the sum of all the preceding weights.

The [Lean proof](Proof.lean) verifies that the thirteen hexadecimal subtotals add to the stated decimal integer. This uses the subtotals supplied by the transfer.

Run [bash verify.sh](verify.sh) with Elan, Python 3.9 or later and a C++17 compiler such as GCC or Clang. The compiler must support unsigned 128-bit integers. The computation retains only two adjacent layers. CXX selects the compiler.

For a quick check, run `python3 -I verify.py` to verify the supplied records and smaller examples. Run `python3 -I verify.py --full` for the complete computation without Lean.
