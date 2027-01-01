# 580 · OEIS A354119 - Dominoes, right trominoes and squares on a 17 × 17 board

**Status** · Proved by exact modular enumeration

[Paper (PDF)](paper.pdf) · [LaTeX source](paper.tex) · [Exact integer](count.txt) · [Primary residues](residues.txt) · [Independent residues](independent.txt) · [Lean](Proof.lean) · [Verification log](verification.txt)

The number of tilings of a $17\times17$ square by dominoes, right trominoes and $2\times2$ squares is

    33577340650414416275610102035360931411175096849334225918733977693960

The square board has fixed labeled cells. A right tromino is a $2\times2$ block with one corner removed. All four orientations are allowed. The other tiles are horizontal or vertical dominoes and complete $2\times2$ blocks. Each cell belongs to exactly one tile. Changing the order of the tiles does not change a tiling.

## Prior data

This is term 17 of [OEIS A354119, Alois P. Heinz](https://github.com/oeis/oeisdata/blob/68e507827919acaee9083f6f70bef6baa912ae51/seq/A354/A354119.seq). The [square table](https://oeis.org/A354119/b354119.txt) reaches side 16. The [rectangular table A354010](https://oeis.org/A354010) has rows through nine. The square of side 17 would be its entry 170, beyond the 45 entries tabulated there.

## Two orders of evaluation

### Tiles at the first uncovered cell

Use row-major order with offsets measured from the earliest cell of a tile. Write $n$ for the side length. A complete square occupies offsets $\{0,1,n,n+1\}$. The four right trominoes occupy

$$
  \{0,1,n\},\quad\{0,1,n+1\},\quad\{0,n,n+1\},\quad\{0,n-1,n\}.
$$

The last possibility occurs when the missing corner is the upper left one, so the lower row extends one column to the left. The two dominoes use $\{0,1\}$ and $\{0,n\}$. Keep a placement only when every indicated cell is within the board, checking rows and columns separately. This list contains each possible tile at a given first cell exactly once.

### Forward transfer

Immediately before cell $i$, a mask $m$ records which of cells $i,\ldots,i+n$ are covered by tiles started earlier. All preceding cells are covered exactly once. No earlier tile can reach beyond $i+n$, since the greatest offset of any tile is $n+1$. Begin at the empty mask with weight one.

If bit zero is set, the next state is $m$ shifted one bit to the right. Otherwise choose a permissible tile with offset mask $s$ disjoint from $m$. The new mask is their union shifted one bit to the right. Add the previous weight for every such transition. The intermediate union may use bit $n+1$, but after the shift only $n+1$ bits are needed. The [forward calculation](transfer.cpp) stores two arrays of this size.

By induction the weight of each mask is the number of partial tilings giving that mask. In a tiling the first uncovered cell specifies a unique next tile. Conversely, disjointness and the boundary checks ensure that any sequence ending in the empty mask after $n^2$ steps covers every cell exactly once.

### Backward completion counts

The [second program](independent.cpp) visits all geometric $2\times2$ blocks. It retains each full block and each of its four three-cell subsets. It obtains dominoes by testing every pair of cells for side adjacency. Group the resulting tiles by their minimum index $i$, delete that index, and express the remaining offsets from $i+1$. Let $C_i(m)$ count completions and put $C_{n^2}(m)=\mathbf1_{m=0}$. If $e$ ranges over the remaining masks at $i$, then

$$
 C_i(2j+1)=C_{i+1}(j),\qquad C_i(2j)=\sum_{e\cap j=\varnothing}C_{i+1}(e\cup j).
$$

The two cases distinguish an occupied first cell from a free one. This calculation starts at the end of the board and returns $C_0(0)$.

## Exactness and verification

Let $f(u)$ be the largest tiling count on a subset of $u$ cells, or zero when no subset has that size. The first four counts are at most $1,3,9,27$, respectively, by direct inspection. For $u\ge4$, branch on the first free cell and assume $f(v)\le3^v$ at smaller areas. There are at most two dominoes, four right trominoes and one square. Relative to $3^u$, the total bound is at most $2/9+4/27+1/81<1$. Thus the initial bound is $3^{289}$. The bound has 459 bits. The two modulus products have 488 and 480 bits respectively.

The [Python checker](verify.py) verifies pairwise coprimality across both lists. For either list of pairs $(p_j,a_j)$, let $D=\prod_j p_j$ and $D_j=D/p_j$. The canonical residue is

$$
  \left(\sum_j a_j D_j (D_j^{-1}\bmod p_j)\right)\bmod D .
$$

At each modulus only the matching summand contributes. Two solutions differ by a multiple of $D$. Each product exceeds the bound, so the two reconstructions independently determine the integer above.

Every modulus is below $2^{62}$, so the sum of two reduced residues fits in unsigned 64-bit arithmetic. Both programs reduce after each pairwise addition. The largest stored offset is $n+1$, so a 32-bit mask suffices. A [separate run](check.txt) of the independent program with unsigned wraparound gives $2593638741854695176$ modulo $2^{64}$.

The [Lean file](Proof.lean) proves the power-of-three bound from the area recurrence and its four initial inequalities. It also proves uniqueness from each residue list and the stated bound. The least common multiple of the moduli divides both truncated differences of any two solutions. Since it exceeds the bound, both differences vanish. The counting argument is given above and the transfers are checked by execution.

The [replay](verify.sh) checks direct enumeration through side four. On [earlier sides](previous.txt) 1 through 16, the primary program checks the first modulus and the independent program checks modulo $2^{64}$. Both recompute their complete tables for side 17.

Run [bash verify.sh](verify.sh) with Elan, Python 3.9 or later and a C++17 compiler supporting unsigned 128-bit integers. CXX selects the compiler. For a quick check, run `python3 -I verify.py` to reconstruct the count from the saved residues. Run `python3 -I verify.py --full` to repeat the computations without Lean.
