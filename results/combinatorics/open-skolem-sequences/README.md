# 594 · OEIS A222320 - Open Skolem sequences through order nineteen

**Status** · Proved by exact enumeration

[Paper (PDF)](paper.pdf) · [LaTeX source](paper.tex) · [Counts](breakdown.txt) · [Lean](Proof.lean) · [Verification log](verification.txt)

Under Definition 2 of Burrill and Yen the numbers of open Skolem sequences of orders 16, 17, 18 and 19 are $9\,087\,024$, $36\,212\,612$, $147\,697\,928$ and $616\,946\,648$, respectively. At order 15 the count is $2\,342\,256$.

## Prior data

The [OEIS A222320 table](https://oeis.org/A222320/b222320.txt) ends at $n=15$. The [archived entry](https://github.com/oeis/oeisdata/blob/68e507827919acaee9083f6f70bef6baa912ae51/seq/A222/A222320.seq) gives the definition and the terms submitted to the On-Line Encyclopedia of Integer Sequences. The source is Sophie Burrill and Lily Yen, [Constructing Skolem sequences via generating trees](https://arxiv.org/abs/1301.6424v1), Definition 2 and Section 6 (2013). At order 15 the paper and N. J. A. Sloane’s entry both list 234,225. This is less than the preceding value 619,672, although appending an open position and incrementing all starred labels gives an injection. The authors report insufficient memory to count order 16.

| $n$ | Two arcs | Exactly $\lfloor n/2\rfloor$ arcs | All sequences |
| ---: | ---: | ---: | ---: |
| 15 | 3,689 | 164,837 | 2,342,256 |
| 16 | 4,956 | 85,169 | 9,087,024 |
| 17 | 6,524 | 1,848,041 | 36,212,612 |
| 18 | 8,436 | 944,221 | 147,697,928 |
| 19 | 10,740 | 23,104,359 | 616,946,648 |

## The matching model

At order $n$ a sequence occupies $n$ positions. Each unstarred label $d$ present occurs in two positions at distance $d$. Join those positions by an arc of length $d$. The arcs have disjoint endpoints and pairwise distinct lengths. Every unmatched position $i$ has the forced starred label $*(n+1-i)$. These labels are automatically distinct. A starred label and an unstarred label can have the same numerical part. Thus every such matching gives one sequence and conversely. No condition on the crossing of arcs or on a future completion is imposed.

The last two count columns on the preceding page refer respectively to matchings with exactly $\lfloor n/2\rfloor$ arcs and matchings of every size. A maximum matching here can have lengths beyond $\lfloor n/2\rfloor$, so that column need not count ordinary Skolem sequences.

## Two exact recursions

Let $F(U,D)$ be the generating polynomial by number of additional arcs when positions $U$ remain and the used lengths form $D$. With $i=\min U$ and $F(\varnothing,D)=1$, partition by the status of $i$ to obtain

$$
F(U,D)=F(U\setminus\{i\},D)+
 z\!\!\sum_{\substack{j\in U,\ j>i\\j-i\notin D}}
 F(U\setminus\{i,j\},D\cup\{j-i\}).
$$

The [endpoint recursion](count.cpp) uses bit masks for both sets and counts leaves separately by degree. Each step fixes the status of the least remaining position, so no matching can appear twice.

The [independent calculation](verify.py) considers lengths from $n-1$ down to 1. Initially the empty mask has weight one. For each length $d$, retain every occupied mask and transfer its weight to each extension using a pair of free positions $i,i+d$. Iterating masks in decreasing numerical order prevents newly created states from using $d$ again. Each matching has a unique decomposition by length. Grouping by half the final population count yields the same coefficients for every order through 19.

## Small coefficients and bounds

There are $3\binom n4$ unrestricted two-arc matchings. At fixed length $d$, exactly $\binom{n-d}2-\max(0,n-2d)$ pairs of arcs have disjoint endpoints, since overlaps have the form $(i,i+d),(i+d,i+2d)$. Subtracting these contributions over $d$ gives the two-arc column. The total number of matchings is at most $19!<2^{63}$ by encoding each matching as an involution. This bounds all leaf counts in the endpoint recursion.

The [Lean file](Proof.lean) checks the generating tree through order 9, the two-arc formula at orders 15 through 19 and the supplied order-19 profile sum. The enumeration programs are checked by execution. Run [bash verify.sh](verify.sh) with Python 3.10 or later, a C++17 compiler such as Clang or GCC and the pinned Lean toolchain. The replay compares the computed [counts](breakdown.txt), runs the independent checks and compiles the formal proofs.
