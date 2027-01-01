# 578 · OEIS A398748 - Double total domination on the 14 × 14 grid

**Status** · Proved by exact modular enumeration

[Paper (PDF)](paper.pdf) · [LaTeX source](paper.tex) · [Exact integer](count.txt) · [Primary residues](residues.txt) · [Independent residues](independent.txt) · [Lean](Proof.lean) · [Verification log](verification.txt)

The number of subsets $S$ of the $14\times14$ grid with $|N(v)\cap S|\ge2$ for every vertex $v$ is

    1755653086078406715957521705558104024321

Join cells sharing a side on a labeled board with free boundaries. The open neighborhood $N(v)$ does not contain $v$. A set $S$ is counted precisely when $|N(v)\cap S|\ge2$ at every vertex, including each member of $S$. There is no restriction on the size or minimality of $S$.

## Prior data

This is term 14 of [OEIS A398748, Christopher Smolen](https://github.com/oeis/oeisdata/blob/68e507827919acaee9083f6f70bef6baa912ae51/seq/A398/A398748.seq). The [square table](https://oeis.org/A398748/b398748.txt) reaches side 13. At side one the isolated vertex makes the condition impossible. At side two every vertex has degree two and the only solution is the full grid.

## Counting by checkerboard color

### Factorization

Let $V_b$ contain all cells $(i,j)$ with $i+j\equiv b\pmod2$. Every neighbor of a vertex in $V_{1-b}$ lies in $V_b$. Call a subset of $V_b$ admissible if it gives every vertex in $V_{1-b}$ at least two selected neighbors. Sending a solution $S$ to $(S\cap V_0,S\cap V_1)$ is a bijection onto the Cartesian product of the two families. The inverse takes the union. This uses the open-neighborhood definition also at vertices in $S$.

On an even board a vertical reflection interchanges the colors, so the two factors are equal. Both calculations evaluate both factors separately and also apply to odd sides.

### Forced masks

Fix $b$. Let $U_i$ be the available columns of $V_b$ in row $i$. Choices in missing rows are empty. In the [first program](transfer.cpp), a pair $(A,B)$ records the choices in rows $i-1,i$. The weight counts prefixes through row $i$ satisfying all tests in earlier rows. Initialize $(\varnothing,B)$ at weight one for each $B\subseteq U_0$.

For every column $j$ of the opposite color in row $i$, compute

$$
 s_j=\mathbf1_{j\in A}+\mathbf1_{j-1\in B}+\mathbf1_{j+1\in B}.
$$

Only the neighbor directly below remains undecided. If $s_j=0$ the state cannot be extended. If $s_j=1$ the column must be occupied below. Larger values impose no constraint. Thus with $F=\{j:s_j=1\}$ the admissible next rows are precisely

$$
 C=F\cup X,\qquad X\subseteq U_{i+1}\setminus F,
$$

provided $F\subseteq U_{i+1}$. At the lower boundary this means $F=\varnothing$. Add the weight to $(B,C)$. Each row is tested once and each extension has a unique prefix. Summing terminal weights counts the required family. Each state uses at most 14 bits.

### Intersection test

The [second calculation](independent.cpp) enumerates all triples of choices for three successive rows, padding by empty rows at the boundaries. For target positions let $A,B,C,D$ be the masks reached from above, from the left, from the right and from below. The positions reached at least twice form the mask

$$
 (A\cap B)\cup(C\cap D)\cup\bigl((A\cup B)\cap(C\cup D)\bigr).
$$

Two hits must occur within one of the pairs or meet both pairs. This proves the formula. Keep a triple precisely when this mask contains every target. Summing over the outgoing first mask enforces all row tests in order.

## Exactness and verification

The board has 196 vertices, so $2^{196}$ bounds the count. The equal color factors give the square $41900514150525727361^2$. The bound has 197 bits. The two modulus products have 244 and 240 bits respectively.

The [Python checker](verify.py) verifies pairwise coprimality across both lists. For either list of pairs $(p_j,a_j)$, let $D=\prod_j p_j$ and $D_j=D/p_j$. The canonical residue is

$$
  \left(\sum_j a_j D_j (D_j^{-1}\bmod p_j)\right)\bmod D .
$$

At each modulus only the matching summand contributes. Two solutions differ by a multiple of $D$. Each product exceeds the bound, so the two reconstructions independently determine the integer above.

Every modulus is below $2^{62}$, so the sum of two reduced residues fits in unsigned 64-bit arithmetic. Each color contributes a residue below its modulus. Their product is below $2^{124}$ and is reduced using an unsigned 128-bit intermediate. A [separate run](check.txt) of the independent program with unsigned wraparound gives $9653880308358391041$ modulo $2^{64}$.

The [Lean file](Proof.lean) proves the checkerboard separation and the forced-neighbor rule. It also proves uniqueness from each residue list and the stated bound. The least common multiple of the moduli divides both truncated differences of any two solutions. Since it exceeds the bound, both differences vanish. The counting argument is given above and the transfers are checked by execution.

The [replay](verify.sh) checks direct enumeration through side four. On [earlier sides](previous.txt) 1 through 13, the primary program checks the first modulus and the independent program checks modulo $2^{64}$. Both recompute their complete tables for side 14.

Run [bash verify.sh](verify.sh) with Elan, Python 3.9 or later and a C++17 compiler supporting unsigned 128-bit integers. CXX selects the compiler. For a quick check, run `python3 -I verify.py` to reconstruct the count from the saved residues. Run `python3 -I verify.py --full` to repeat the computations without Lean.
