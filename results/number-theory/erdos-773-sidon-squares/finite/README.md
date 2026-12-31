# Sidon subsets of the first 77 squares

**Result.** $F(77)=35$. [Issue 799](https://github.com/teorth/erdosproblems/issues/799) reported this value assuming $F(76)=35$. Each of the two searches below proves the upper bound without assuming earlier values.

The squares of the following roots have 630 distinct unordered pair sums, including the 35 diagonal sums. [The direct check](check_witness.py) also counts 25 forbidden triples and 905 forbidden quadruples among all 77 roots by grouping equal positive differences.

```text
 2  4  5  6  8  9 10 12 15 16 18 22 31 41 42 43 45 47
48 52 53 55 60 61 62 65 66 68 69 70 72 74 75 76 77
```

## Exhaustive search

Group unordered pairs of roots, allowing repetition, by their sum of squares. Distinct pairs in one group share no root, by cancellation. Their union is a forbidden triple or quadruple. Avoiding all these unions is equivalent to the Sidon property.

Both programs branch on the largest remaining root, either excluding or selecting it. As soon as all but the smallest two roots of a forbidden set have been selected, an edge joins those two roots. Selecting a vertex removes its neighbors. This excludes exactly the completions containing a forbidden set. A partition of the remaining vertices into $q$ cliques gives an upper bound of $q$ further choices.

## Parity decomposition

For a root set $X$, put $D(X)=\{b^2-a^2:a,b\in X,\ a<b\}$. Sums of even squares, mixed sums and sums of odd squares are respectively $0,1,2$ modulo $4$. If the odd and even parts $O,E$ each have Sidon squares, the union has Sidon squares exactly when $D(O)\cap D(E)=\varnothing$. Indeed, a mixed collision rearranges to an equal positive difference, and conversely.

[The parity search](parity.cpp) computes the two maxima by increasing the prefix length one root at a time. At each step the maximum increases by at most one, so testing for an increase suffices. The resulting maxima are 20 odd and 21 even roots. A set of size 36 must therefore have between 15 and 20 odd roots.

For each split, the search enumerates the larger part $X$, choosing the odd part in a tie. On the other part an initial edge joins each pair whose difference of squares lies in $D(X)$. The middle count below ignores the forbidden triples and quadruples of the second part. The last column enforces all constraints.

| Odd | Even | Choices of $X$ | Admit enough roots under initial edges | Admit a Sidon completion |
|---:|---:|---:|---:|---:|
| 15 | 21 | 69 | 0 | 0 |
| 16 | 20 | 7,660 | 11 | 0 |
| 17 | 19 | 300,421 | 352 | 0 |
| 18 | 18 | 161,636 | 114 | 0 |
| 19 | 17 | 3,104 | 0 | 0 |
| 20 | 16 | 18 | 0 | 0 |
| **Total** | | **472,908** | **477** | **0** |

Every larger Sidon set would contain a 36-element Sidon subset. This proves $F(77)\le 35$.

## Prefix induction

[The second search](prefix.cpp) uses all roots together. The candidate bounds $B(n)$ follow [A390813](https://oeis.org/A390813) through 68 and [Eldergenix's computations](https://github.com/Eldergenix/erdos-773-a390813) through 76, with $B(77)=35$. Starting at $B(0)=0$, a unit rise is justified by deleting the largest root. At each plateau a set of size $B(n)+1$ must contain $n$ by the preceding bound. The program fixes $n$ and partitions the search by all choices on the next $\min(11,n-1)$ largest roots. After removing $q$ cliques, if all remaining candidates lie in $[1,j]$, at most $q+B(j)$ further roots are possible. Here $j<n$, so the prefix bound is already proved. All 42 plateau searches exclude their targets.

## Replay

Run `bash finite/verify.sh` from the parent directory with Python 3.7 or later and GCC or Clang supporting C++17, 128-bit integers and POSIX threads. The default is six threads. Set `SIDON_THREADS` to an integer from 1 to 32 to change it. The [verification log](../verification.txt) records both searches.
