# The sharp bound at scalar equality through rank and corank nine

**Theorem.** A weighted binary matroid of rank at most nine or corank at most nine satisfies the $8/7$ conjecture if the scalar inequality of McBee is an equality, namely $\sum_{i=1}^3 r_i=1$ in the notation of [fibers.md](fibers.md). Here the three classes are on the plane of the marked pair, with $I,S>0$. This is an extra hypothesis beyond the unconditional rank-five theorem.

The proof below enumerates supports using necessary conditions valid at arbitrary positive weights. To check the finite part run in this directory

~~~sh
for m in 6 7 8 9
do
  g++ -std=c++17 -DRR=$m -O3 -march=native -ftrapv scalar.cpp -o /tmp/scalar-check
  /tmp/scalar-check || exit 1
done
~~~

The output is

~~~text
R=6 roots=2 nodes=26
R=7 roots=6 nodes=594
R=8 roots=13 nodes=15339
R=9 roots=23 nodes=362454
~~~

The checker exits unsuccessfully and prints a support if its tests leave a possibility. It uses no numerical optimization. Integer elimination uses signed long long arithmetic with overflow trapping. The binary coordinates and set indices never exceed 511. Every input to elimination has entries $0,1,-1$. Each row operation multiplies and subtracts signed integers then divides by their gcd if nonzero.

## Reductions

Take a violation with smallest minimum of rank and corank, breaking ties by the number of columns. Take the dual with reciprocal weights if necessary to make the rank $R$ this minimum. This preserves the scalar equality. Indeed the four cells on complementing bases are interchanged in opposite pairs up to a common factor. Among the intermediate sets, being completable by both marks separately is preserved and the two exclusive classes exchange. Thus the three normalized class weights are permuted. By [the unconditional theorem](small-ranks.md), $6\le R\le9$. There are at least $2R-2$ ordinary columns.

There is no absent class, by the first paragraph of the paired-column theorem in [fibers.md](fibers.md). No ordinary vector lies on the marked plane $U$ except possibly a loop. A nonzero such column would have deterministic nonzero residual on every lower set, contrary to the rigidity of the insertion probabilities. Loops can be removed, and parallel ordinary vectors combined by adding weights, since neither operation changes any of the five counts. No two ordinary columns have a difference in $U$ by the paired-column theorem. These conditions also hold for the dual. In particular any binary functional nonzero on $U$ must be nonzero on **at least three ordinary columns**. Otherwise the primal row it defines, a dependency in the dual representation, would express a nonzero marked direction there by at most two ordinary vectors. The dual marks are independent since $S>0$.

Every upper basis admits deletions in all three classes and every lower set admits insertions in all three classes by the full transfer totals at equality. Recall that for an upper basis the class of a possible deletion is the kernel on $U$ of its nonzero coordinate functional. Coordinate functionals vanishing on $U$ correspond to unavailable deletions.

## The roots of the search

The row test in [fibers.md](fibers.md) forces a lower set $D$ and an element $y\in D$ with a singleton direction set. Name its direction $e+f$, labeling the other two directions of $U$ by $e,f$. These labels are used only for the enumeration. Take two ordinary columns of residuals $e,f$ at $D$, and use them with $D$ as the initial upper basis. In their expressions using $D$ and the residuals, neither column uses $y$. Thus $y$ has zero coordinate in both $e,f$ in this basis.

Partition the basis coordinates according to the ordered pair of bits they see on $e,f$. Use blocks $A,B,C$ for $10,01,11$ respectively, with the remaining block for $00$. The first two chosen columns may be put first in $A,B$, and $y$ last in the remaining block. We can assume $|A|\le |B|$ by exchanging the two labels. The active blocks are nonempty, and the sum of any two of their sizes is at least three since the corresponding marked vector is a sum of that many basis vectors. These are exactly the roots enumerated by the main loop.

For any column, its residual at $D$ has the two bits in the first coordinates of $A,B$ when written in the basis $e,f$ of $U$. Its coefficient on $y$ in the expression using $D$ and this residual is the last coordinate. Therefore every ordinary vector whose last coordinate is one must have the two first bits equal, and at least one must have both bits one as well. This gives the initial exclusions and the mask called mandatory in the checker.

## Linear tests in upper bases

Fix any upper basis $E$ drawn from the selected columns. Put a variable $g_h=\beta_{Eh}$ on each coordinate with nonzero functional on $U$, and zero on the others. The sums on the three active blocks of $E$ must be the three $r_i$ in some order. They are positive and cannot all be equal, since equality of all three gives odds one.

For a selected column $z$ outside $E$, take its binary support in this basis. If it meets block $A$, then the sums of $g_h$ on its intersections with $B,C$ must agree. To prove this, exchange a touched coordinate in $A$ for $z$. The touched coordinates of $B,C$ switch blocks, with no affected coordinate of another block entering either. The values of the deletion transfers on $B,C$ stay unchanged. Indeed removing any such coordinate and the exchanged one gives a lower set common to the old and new bases, so the two transfers coincide with the same lower transfer by the zero swap difference. The fixed class totals prove the claimed equation. The permutations of the three blocks work identically.

The procedure rootspan forms all these homogeneous equations for one basis. If their row space contains an active block indicator, the corresponding total is zero. If it contains two independent pairwise differences of block indicators, all three totals agree. Either event excludes every completion of the partial support. The procedure nearby also checks bases reached by single exchanges, and at surviving leaves goes up to three exchanges. No assumption that these are all possible bases is needed, since each tested basis gives necessary conditions.

## The remaining support tests and branching

An independent selected $(R-1)$-set whose span meets $U$ only in direction $i$ has a unique subset $C_i$ representing $i$. Neither other direction, translated by any sum of the set outside $C_i$, can be another ordinary column. Such an extension to a basis would represent two distinct directions by disjoint subsets, forcing an absent deletion class. The procedure forbid removes precisely these forbidden candidates for the selected sets it examines. It also checks that no selected column is forbidden. When a column is added it suffices to examine sets containing the new one.

For every lower set already selected, lower computes the residual classes by binary elimination and requires all three classes to occur. The search also imposes the three-column minimum for each functional nonzero on $U$, the mandatory mask, and the lower bound on the overall number of columns.

If a requirement still needs $t$ hits among $m$ eligible columns it is impossible for $m<t$. Otherwise its first chosen hit must lie among the first $m-t+1$ eligible columns in increasing order. The search branches on those possibilities, omitting earlier hits and the entire coset modulo $U$ of the chosen vector. It prefers a requirement with the fewest such branches. All exclusions and rejected linear tests hold in every larger support. The search therefore cannot discard a violating support satisfying scalar equality. No support survives.
