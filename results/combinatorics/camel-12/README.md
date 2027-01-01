# 577 · OEIS A366513 - Nonattacking camels on a 12 × 12 board

**Status** · Proved by exact modular enumeration

[Paper (PDF)](paper.pdf) · [LaTeX source](paper.tex) · [Exact integer](count.txt) · [Primary residues](residues.txt) · [Independent residues](independent.txt) · [Lean](Proof.lean) · [Verification log](verification.txt)

The number of subsets of a $12\times12$ board with no two cells at a camel move, including the empty set, is

    2478664042604968600786756

A [camel](https://mathworld.wolfram.com/CamelGraph.html) is a leaper with absolute coordinate differences $1,3$ in either order. The board is labeled and has free boundaries. A placement is any subset of its cells containing no attacking pair, including the empty subset. Reflections and rotations give distinct placements when they change the subset.

## Prior data

This is term 12 of [OEIS A366513, Eric W. Weisstein](https://github.com/oeis/oeisdata/blob/68e507827919acaee9083f6f70bef6baa912ae51/seq/A366/A366513.seq). The [square table](https://oeis.org/A366513/b366513.txt) reaches side 11. The terms start at side one. For sides one through three no move is possible and the count is $2^{n^2}$.

## Two checkerboard calculations

### Separation by color

Number both coordinates from zero. Each move changes both coordinates by odd numbers. Consequently the parity of $r+c$ is invariant and the row parity changes. The two checkerboard colors impose independent constraints. For even board side, reflection in a vertical axis exchanges the colors, so their two counts are equal. Both programs evaluate the two factors separately, which also handles the earlier odd sides.

Fix a color $b\in\{0,1\}$. In row $i$, admissible columns have parity $i+b$ modulo two. A mask records which of these columns are occupied. On a board of side 12 there are six available sites per row and no edge lying in a single row.

### Last three rows

In [the first calculation](transfer.cpp), let $D_j(X)$ contain the columns at horizontal distance $j$ from a member of $X$, omitting positions off the board. Before processing row $i$, the state $(A,B,C)$ records the subsets of columns selected in rows $i-3,i-2,i-1$. Missing rows are empty. With $U_i$ the columns of the chosen color in row $i$, the possible new masks are precisely

$$
   S\subseteq U_i\setminus\bigl(D_1(A)\cup D_3(C)\bigr).
$$

Indeed the only allowed vertical differences are three and one, respectively. Add the old weight to $(B,C,S)$ for every such subset. Start with the triple of empty sets at weight one. No future row can attack the discarded row. Restriction to preceding rows is unique, so induction counts every valid placement once. Sum all terminal weights. The largest state space has $2^{18}$ entries.

### Elimination of the odd rows

The [second calculation](independent.cpp) chooses even rows in increasing order. They impose no mutual exclusions. Before an even index $i$, store the union of attacks already made in odd rows $i-3,i-1,i+1$. All earlier odd rows have been settled, and no later row has yet been attacked.

A choice in even row $i$ attacks some sites in rows $i-3,i-1,i+1,i+3$. Take unions with the stored masks. No later even row can reach $i-3$, so multiply the weight by $2^u$ for the $u$ unattacked sites of the fixed color in that row. Off-board rows contribute one. Discard its mask and advance by two. After the last even row the same factor is applied to all remaining odd rows. Distinct odd rows have no edges between them or within them. Hence these factors count every completion of the even rows exactly.

## Exactness and verification

Each of the 144 cells is either occupied or empty. Thus the count is at most $2^{144}$. The two color factors are equal and the displayed integer is $1574377350766^2$. The bound has 145 bits. The two modulus products have 183 and 180 bits respectively.

The [Python checker](verify.py) verifies pairwise coprimality across both lists. For either list of pairs $(p_j,a_j)$, let $D=\prod_j p_j$ and $D_j=D/p_j$. The canonical residue is

$$
  \left(\sum_j a_j D_j (D_j^{-1}\bmod p_j)\right)\bmod D .
$$

At each modulus only the matching summand contributes. Two solutions differ by a multiple of $D$. Each product exceeds the bound, so the two reconstructions independently determine the integer above.

Every modulus is below $2^{62}$, so the sum of two reduced residues fits in unsigned 64-bit arithmetic. Each multiplication of two residues uses an unsigned 128-bit intermediate. In the elimination calculation the number of free sites at any one update is at most 18, so the power of two fits in a 64-bit word. A [separate run](check.txt) of the independent program with unsigned wraparound gives $11934908763569248068$ modulo $2^{64}$.

The [Lean file](Proof.lean) proves the parity rule for camel moves and the separation of independent sets by color. It also proves uniqueness from each residue list and the stated bound. The least common multiple of the moduli divides both truncated differences of any two solutions. Since it exceeds the bound, both differences vanish. The counting argument is given above and the transfers are checked by execution.

The [replay](verify.sh) checks direct enumeration through side four. On [earlier sides](previous.txt) 1 through 11, the primary program checks the first modulus and the independent program checks modulo $2^{64}$. Both recompute their complete tables for side 12.

Run [bash verify.sh](verify.sh) with Elan, Python 3.9 or later and a C++17 compiler supporting unsigned 128-bit integers. CXX selects the compiler. For a quick check, run `python3 -I verify.py` to reconstruct the count from the saved residues. Run `python3 -I verify.py --full` to repeat the computations without Lean.
