# A common ending for all starts through 2,147,483,648

**Finite, computer-assisted result.** Put
$$
 K=2^{31}=2{,}147{,}483{,}648,\qquad H=39{,}554{,}086{,}678.
$$
Every $n$ with $1\le n\le K$ admits a representation of $n/2^n$ as a finite sum of distinct terms $j/2^j$ with $j>n$ and largest index **exactly $H$**. In fact every number $a/2^K$ strictly between 0 and 2, with $a$ integral, has a finite representation with positive indices and the same largest index. This result leaves the unbounded-start question open.

## 1. Why one finite calculation suffices for this range

At level $k$ use the scaled remaining target $r_k$. At the next level $l=k+1$ it becomes $2r_k-l b_l$, with $b_l=0$ or $1$. A prefix is strict when $0<r_k<k+2$. This is precisely positivity and being below the entire infinite remaining tail in scaled units. Any strict prefix can be extended strictly by taking $b_l=1$ when $2r_k>l$, otherwise 0. For a prescribed $n\le K$ begin at $r_n=n$. For the general dyadic assertion begin at $r_0=a/2^K$. At level $K$ either construction has an integer remainder in $[1,K+1]$.

Write $d_k=\min(r_k,k+2-r_k)$. For a strict integer remainder this ranges from 1 to $\lfloor(k+2)/2\rfloor$. Both strict orientations give exactly the same next value
$$
 d_l=\min(2d_k,l+2-2d_k). \tag{1}
$$
Indeed, the smaller remainder can skip the term because $2d_k\le l+1$. The larger can take it, giving $l+2-2d_k$. The only time there is a choice within a single strict state is $2r_k=l+1$, precisely when $2d_k=k+2$. At this midpoint, called a split, the next remainders are 1 and $l+1$. Thereafter both orientations $d_i,i+2-d_i$ are attainable at every level, including their common value at any further split. These facts also follow from [the contact rule](contacts.md).

Consequently, a sufficient test for the common endpoint is as follows.

1. Begin with all $1\le d_K\le (K+2)/2$.
2. Run (1) through $H-1$, merging equal states at equal levels. Verify that every original state encounters a split before $H-1$.
3. Verify that $2d_{H-1}=H$ for all states.

Then every initial remainder can reach the smaller orientation $H/2$ at $H-1$. Taking $H$ makes the remainder zero. This proves the claimed finite sum by unrolling the recurrence. For the diagonal starts, a sole term at $H$ has smaller weight than $n/2^n$, so at least two terms are present. This includes $n=1$.

## 2. Finite verification and audit points

[all_states.cpp](all_states.cpp) implements this test. It starts with every integer from 1 through 1,073,741,825, applies 64 iterations in chunks, and records the union in a bit set. It then uses exact equality to remove duplicates periodically. Each merged state has the same future under (1). The first phase ignores earlier splits, which can only make the sufficient test more demanding. At the checkpoint $J=5{,}145{,}362{,}666$ the resulting set has exactly three elements.

| Level | Values or count |
|---:|---|
| 2,147,483,712 | 57,843,962 values |
| 2,148,007,936 | 8,190 values |
| 5,145,362,666 | 1,668,595,318 and 2,367,418,934 and 2,572,681,334 |
| 5,837,029,610 | 2 values |
| 13,335,134,442 | 6,035,723,966 with both orientations |
| 39,554,086,677 | 19,777,043,339 with both orientations |

After $J$ the test records whether every input to a state has obtained both orientations. Equality $2d_j=j+2$ sets the flag, and equal states combine flags by logical AND. The third checkpoint value is already the midpoint. The other two paths reach a midpoint at 7,605,359,870. The final value passes step 3. Reported merge levels are upper bounds since duplicate removal is batched.

The initial pass uses unsigned 32-bit values through at most $K+2^{21}$, with $2d_k\le k+2$ and $l+2-2d_k\ge1$. The later pass uses unsigned 64-bit arithmetic. The largest doubled state is at most $H+1$. Every set index in the bit set is an actual value of $d$, so there are no hash collisions. Sorting and exact comparison replace the bit set at later levels.

From this directory run

```sh
clang++ -O3 -std=c++17 -Wall -Wextra all_states.cpp -o /tmp/erdos261_all
/tmp/erdos261_all 2147483648 5145362666 39554086678 > /tmp/erdos261_result
cmp /tmp/erdos261_result all31.txt
```

[The output](all31.txt) contains the intermediate counts and final test. A nonzero process exit or a missing PASS line is not a certificate. No randomness or heuristic cutoff enters the successful test.

## 3. Alternative verification

For a separate check at a nearby range, [suffix_sync.cpp](suffix_sync.cpp) starts at $N=2^m$. At level $N-m$ every strict integer remainder admits a continuation through level $N$ with $1\le r_N\le N$. The possible positive representatives are contained in the set $D(q)\bmod N$, using $N$ for zero. This follows by unrolling the last $m$ steps. The program builds this entire set by starting with the single residue zero, then adjoining the translate by $j2^j$ for $j=1,\ldots,m-1$. It runs the positive remainder rule up to the requested split. After a split it follows the branch starting at 1, testing both that branch and its complement at the end. This check uses no folded state.

```sh
clang++ -O3 -std=c++17 -Wall -Wextra suffix_sync.cpp -o /tmp/erdos261_suffix
/tmp/erdos261_suffix 30 5145362666 7775911264 > /tmp/erdos261_cross
cmp /tmp/erdos261_cross sync30.txt
/tmp/erdos261_all 1073741824 5145362666 7775911264
```

The suffix test gives coverage through $2^{30}-30$ and the folded-state test covers through $2^{30}$, both ending at 7,775,911,264.

## 4. A sufficient condition without a span limit

Suppose there are arbitrarily large $K$ such that all states in step 1 reach a common midpoint (at a level allowed to depend on $K$) followed by a level with $2d_{H-1}=H$. Then the finite representation question holds for every $n$. This stronger strategy would give all dyadic targets in $(0,2)$ as well. A common midpoint is sufficient, and separate midpoints as in the actual calculation also suffice. We have no proof of such events for unbounded $K$.
