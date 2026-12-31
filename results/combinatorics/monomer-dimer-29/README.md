# 560 · OEIS A028420 - Monomer–dimer tilings of a 29 × 29 board

**Status** · Proved by exact modular enumeration

[Paper (PDF)](paper.pdf) · [LaTeX source](paper.tex) · [Exact integer](count.txt) · [Residues](md29.txt) · [Lean](Proof.lean) · [Verification log](verification.txt)

The number of coverings of a 29 × 29 board by single cells and horizontal or vertical dominoes is

    9317531262573264386906327675180903744254955132020287717172779927359345403014051112753639628317974316866599018495466558510230109070193360879259068337150061130251390448666666043904313136805928545871543410161508484294047601543747251870400480

The grid is labeled and has free boundaries. Rotations and reflections are counted separately when they give different configurations.

## Prior data

The [A028420 table](https://oeis.org/A028420/b028420.txt) reaches side 27. The previous [28 × 28 computation](https://github.com/elder-plinius/V3R1T4S/pull/849) supplies the next check. A separate [row-29 computation](https://github.com/elder-plinius/V3R1T4S/pull/1038) ends at 29 × 28. The [archived source](https://github.com/oeis/oeisdata/blob/68e507827919acaee9083f6f70bef6baa912ae51/seq/A028/A028420.seq) identifies the sequence and contributors. The [smaller square checks](anchors_md.txt) use the terms at sides 1 through 28 modulo 2,147,483,647.

## Matching along a diagonal

Each domino corresponds to a grid edge. A tiling is uniquely specified by a matching, with unmatched vertices occupied by monomers. Number the grid coordinates from zero. The anti-diagonal $D$ of vertices with $i+j=28$ splits the grid into two isomorphic closed triangles. Every edge belongs to a unique triangle because there is no edge with both endpoints on $D$. Reflection in $D$ fixes each of its vertices. For a subset $A$ of the diagonal, let $f(A)$ count the matchings in one triangle meeting precisely $A$ on $D$.

A pair of matchings indexed by $A,B$ glues to a full matching exactly when $A\cap B$ is empty. The two constituent matchings are uniquely recoverable. The count is therefore

$$
\sum_{A,B}f(A)f(B)\,\mathbf 1_{A\cap B=\varnothing}
 =\sum_{S\subseteq D}(-1)^{|S|}\left(\sum_{A\supseteq S}f(A)\right)^2 .
$$

Indeed the coefficient of $f(A)f(B)$ on expansion is $\sum_{S\subseteq A\cap B}(-1)^{|S|}$.

To compute $f$, grow a triangle one anti-diagonal at a time, starting with the single corner and counts $(1,0)$. Every old vertex has two children on the next diagonal. Process the old diagonal from one end to the other. The right child of a vertex is the left child of its successor. At the current vertex use bits $(a,b)$ recording whether the left child has already been matched and whether the current old vertex has already been matched. The right child is new and free. The operation replaces the two bits by the occupancy of the children. If $b=1$ the only output is $(a,0)$. If $b=0$, leaving the vertex unmatched produces $(a,0)$ and matching it right produces $(a,1)$. Matching it left is possible only when $a=0$ and then yields $(1,0)$. In the order $00,01,10,11$, the count update is

$$
(x_0,x_1,x_2,x_3)\longmapsto
(x_0+x_1,\ x_0,\ x_0+x_2+x_3,\ x_2).
$$

The first child starts free, represented by extending the old vector with a zero upper half. Induction over the successive vertices and layers enumerates every matching exactly once. The last vector has $2^{29}$ entries. The ordinary superset transform, adding the entry for bit one to that for bit zero for each bit in succession, supplies all inner sums in the formula.

An upper bound is $5^{421}$. Color the grid like a chessboard. Each of the 421 vertices in its larger color class records either the monomer choice or one of four possible incident edges. These records determine the matching. The 33 moduli in [md29.txt](md29.txt) have product exceeding this bound.

[md.cpp](md.cpp) evaluates the diagonal construction. [rows.cpp](rows.cpp) instead scans all rows by tracking occupied cells on a moving boundary. At each cell it propagates a monomer, a horizontal domino into a free neighbor or a vertical domino to the next row, with the forced transition when the cell is already occupied. Only the empty boundary at the end contributes. The two modular checks in [check29.txt](check29.txt) include a prime outside the reconstruction.

## Exactness and verification

Every modular sum uses unsigned 32-bit operands below $p<2^{31}$. A sum is reduced by the smaller of $s$ and $s-p$ in unsigned arithmetic. Products of two residues fit in 64 bits. Fewer than $2^{30}$ products enter any unreduced sum, which fits in 128 bits. The [Python checker](verify.py) tests the primes by trial division and performs Chinese remaindering with unbounded integers. The product exceeds the stated upper bound.

The [Lean proof](Proof.lean) verifies the decimal reconstruction. Equality of residues forces the least common multiple of the moduli to divide both truncated differences. If the span exceeds both numbers, the numbers agree. The concrete theorem checks by kernel evaluation that the displayed integer satisfies its bound and has the recorded residues. Its hypotheses on the unknown count are the bound and residue equalities established above.

Run [bash verify.sh](verify.sh) with Elan, Python 3.9 or later and a C++17 compiler supporting unsigned 128-bit integers. The replay runs [md.cpp](md.cpp) and [rows.cpp](rows.cpp) separately, checks [check29.txt](check29.txt), repeats the smaller-grid checks and compiles the Lean file. The largest state occupies about 2.2 GB. CXX selects the compiler and THREADS sets the primary worker count. The default is four.

For a quick check, run `python3 -I verify.py` to reconstruct the count from the saved residues. Run `python3 -I verify.py --full` to repeat the computations without Lean.
