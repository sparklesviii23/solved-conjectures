# Winning openings for 126 through 129

[The recursive checker](openings.cpp) evaluates the four positions after the indicated first moves. Each remaining position has Sprague–Grundy value zero, so the first player has a winning move.

| Initial maximum | Move | Value after the move | Memoized connected masks |
|---:|---:|---:|---:|
| 126 | 36 | 0 | 33,971 |
| 127 | 96 | 0 | 16,875 |
| 128 | 112 | 0 | 748,158 |
| 129 | 112 | 0 | 884,670 |

## Recursion

Put $b=\lfloor n/2\rfloor$. For a move $i$, let $D_i$ consist of its divisors in $[2,b]$. Let $S$ and $U$ denote the remaining numbers in $[2,b]$ and $[b+1,n]$ respectively. Define

$$
B(S)=\{i:b<i\le n,\ D_i\cap S\ne\varnothing\}.
$$

A move removes all surviving divisors of the chosen number, so every multiple of a surviving number also survives. Hence $B(S)\subseteq U$. The elements of $U\setminus B(S)$ are isolated. Each has value one and is independent of every other move.

Write $g$ for Sprague–Grundy value, $\oplus$ for bitwise xor and $p(A)$ for the parity of the size of $A$. Define

$$
H(S)=g(S\cup B(S))\oplus p(B(S)).
$$

The disjoint-sum theorem gives $g(S\cup U)=H(S)\oplus p(U)$. In the representative position $S\cup B(S)$, a move $i$ leaves $S\setminus D_i$ below and removes exactly one upper element if $i>b$. Thus for $p=p(B(S))$,

$$
H(S)=p\oplus \operatorname{mex}
\{H(S\setminus D_i)\oplus p\oplus [i>b]: i\in S\cup B(S)\}.
$$

Every move in this representative removes at least one lower number. The recursion terminates at $H(\varnothing)=0$. Immediately after the opening $x$, the required value is $H([2,b]\setminus D_x)\oplus ((n-b-[x>b])\bmod 2)$.

## Decomposition and implementation

Join distinct $i,j\in S$ if $\operatorname{lcm}(i,j)\le n$. Vertices in distinct components cannot divide one another or have a common upper multiple. The associated upper sets are disjoint, so $H$ is the xor of its component values. An isolated lower number has $r\ge1$ upper multiples. Its component permits a move leaving either $r$ or $r-1$ isolated upper elements, giving both parities and hence ordinary value two. Its contribution to $H$ is $2\oplus(r\bmod 2)$.

The checker recursively evaluates only positions reached after the four openings. It uses no table from the bottom-up computation. Each memoized key is the full lower mask, compared for equality by the associative container. Every upper prime is isolated from the outset. At most 115 moves occur in any representative in these four searches, so its ordinary value is at most 115. All option values, including the parity adjustments, fit in the 128-bit set.

Run the following commands with Clang or GCC and C++17 support. A nonzero child value causes a nonzero exit status.

~~~sh
c++ -std=c++17 -O3 openings.cpp -o openings
./openings
~~~
