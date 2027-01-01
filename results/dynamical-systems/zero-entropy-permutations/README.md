# 588 · OEIS A006948 - Zero-entropy permutations of lengths fifteen and sixteen

**Status** · Proved by exact enumeration

[Paper (PDF)](paper.pdf) · [LaTeX source](paper.tex) · [Counts](breakdown.txt) · [Lean](Proof.lean) · [Verification log](verification.txt)

Let $\pi$ permute $0,\ldots,n-1$. Interpolate $(i,\pi(i))$ linearly between consecutive integers. The number of permutations whose interpolant has zero topological entropy is $1\,898\,940$ at $n=15$ and $6\,043\,968$ at $n=16$. All labeled permutations count separately.

## Prior data

The [OEIS A006948 table](https://oeis.org/A006948/b006948.txt) ends at $n=11$. The [archived entry](https://github.com/oeis/oeisdata/blob/68e507827919acaee9083f6f70bef6baa912ae51/seq/A006/A006948.seq) gives the definition and the terms submitted to the On-Line Encyclopedia of Integer Sequences. The convention is that of Louis Block, Alexander M. Blokh and Ethan M. Coven, [Zero Entropy Permutations](https://doi.org/10.1142/S0218127495001009), International Journal of Bifurcation and Chaos 5 (1995), 1331–1337. Ethan Coven proposed the table, and Sean A. Irvine extended it. A [public exact computation](https://github.com/Siddhartha-Mahajan/oeis-sequences-audit/tree/0da016565a2069af594324c2b3a91fe436605c6d/entries/exact_terms/A006948) already gives lengths 12 through 14 using interval graphs and block expansion. Those lengths serve as checks.

| $n$ | All permutations of zero entropy | First image 0 |
| ---: | ---: | ---: |
| 12 | 64,876 | 20,468 |
| 13 | 195,726 | 64,876 |
| 14 | 619,266 | 195,726 |
| 15 | 1,898,940 | 619,266 |
| 16 | 6,043,968 | 1,898,940 |

## Interval graph criterion

Write $f$ for the interpolant and $I_i=[i,i+1]$. Draw $i\to j$ when $f(I_i)$ contains $I_j$. A path of length $t$ gives a closed interval on which all iterates through $t$ are monotone, with $f^t$ mapping bijectively onto the last unit interval. This follows by successively taking inverse branches. Distinct paths from one vertex give intervals with disjoint interiors.

If a vertex has two successors in its strongly connected component, return paths give two closed walks starting with different edges. Concatenating them in the two orders gives distinct walks of equal length $L$. Repeating this construction with all four ordered pairs of length-$L$ walks gives four intervals mapped onto the starting interval by $f^{2L}$. The extreme two have positive separation. Any binary itinerary of length $k$ in those two intervals is realized by inverse branches, giving $2^k$ points separated at a fixed positive scale by time $2Lk$. Entropy is positive.

Otherwise each strongly connected component is a directed cycle or a loopless singleton. A path visits components without returning after it leaves. Its component order, boundary edges, initial vertex and lengths spent inside components determine it. Hence there are polynomially many length-$t$ paths for fixed $n$. Their intervals cover the domain because each image is a union of unit intervals. In one such interval, a set separated at scale $\epsilon$ through time $t$ has at most $1+(t+1)(n-1)/\epsilon$ points. Indeed, sum the successive gaps in the ordered set over all iterates, each contributing at most $n-1$ by monotonicity. The polynomial bound gives entropy zero.

## Counting and independent expansion

The [prefix search](count.cpp) adds the row for $I_i$ when $\pi(i+1)$ becomes known. Only predecessors of $i$, including $i$ itself, gain reachability. They gain the union of the old reachable sets of its new successors. The only possible change to a component involves $i$. Testing its component for internal branching suffices, and rejection is permanent because future rows only add edges.

The [second enumeration](expand.cpp) replaces every point of a permutation cycle by a block of size two or three, mapping each block monotonically to the next in either direction. Internal unit intervals form disjoint cycles. On the other unit intervals the induced graph is the old graph. This preserves the criterion.

Conversely, for $n>1$ take a sink component. Each of its unit intervals maps onto one other such interval. Their adjacency by shared endpoints is preserved in both directions since the endpoints are permuted. Maximal consecutive chains thus permute in cycles of equal size, with monotone maps. On a cycle of chains select the middle two vertices of each chain of even vertex count, or the middle three for odd count. Collapsing these blocks recovers a smaller admissible permutation. This proves completeness by induction from one point. Sorting exact four-bit-per-image encodings removes duplicates through length 16. Counts are bounded by $16!<2^{64}$.

The [Lean file](Proof.lean) checks walk concatenation, the equal-length branching witness, and the sum and initial class of the supplied length-16 profile. The enumeration programs are checked by execution. Run [bash verify.sh](verify.sh) with Python 3.10 or later, a C++17 compiler such as Clang or GCC and the pinned Lean toolchain. The replay compares the computed [counts](breakdown.txt), runs the independent checks and compiles the formal proofs.
