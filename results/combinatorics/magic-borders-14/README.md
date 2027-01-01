# 589 · OEIS A091990 - Reduced magic borders of order fourteen

**Status** · Proved by exact enumeration

[Paper (PDF)](paper.pdf) · [LaTeX source](paper.tex) · [Counts](breakdown.txt) · [Lean](Proof.lean) · [Verification log](verification.txt)

There are exactly $122\,505\,829\,164$ reduced magic borders of order 14 on the 26 complementary pairs $(i,195-i)$, $0\le i<26$. All four edge sums are 1365.

## Prior data

The [OEIS A091990 table](https://oeis.org/A091990/b091990.txt) ends at $n=13$. The [archived entry](https://github.com/oeis/oeisdata/blob/68e507827919acaee9083f6f70bef6baa912ae51/seq/A091/A091990.seq) gives the definition and the terms submitted to the On-Line Encyclopedia of Integer Sequences. Andreas W. Reinhart’s border uses opposite pairs across parallel edges, with diagonally opposite corners paired. Write $M=n^2-1$. Each label $0\le i<2n-2$ supplies $i$ and $M-i$ once each. The two top corners are low entries in increasing order. The interiors of the top and left edges are separately sorted. The corresponding opposite entries are forced. Only the border is counted. No central square is chosen.

| Order | Ordered corners | Reduced borders |
| ---: | ---: | ---: |
| 8 | 56,980 | 28,490 |
| 10 | 8,234,012 | 4,117,006 |
| 12 | 1,390,050,932 | 695,025,466 |
| 14 | 245,011,658,328 | 122,505,829,164 |

## Seven high entries per edge

Each pair of opposite edges has total $14\cdot195$. Thus it suffices to impose the sum 1365 on the top and left. If an edge uses $k$ high entries, write $x$ for their index sum and $y$ for the index sum of its low entries. Then $x-y=195(k-7)$. For $k=8$ the largest possible difference is $(18+\cdots+25)-(0+\cdots+5)=157$. For $k\ge9$ even the sum $0+\cdots+25=325$ is too small. Complementation excludes $k<7$. Therefore $x=y$ and each side is balanced. The same extremal test for smaller even orders uses $k(4n-5-k)/2$ as the upper bound on the high index sum and $(n-k)(n-k-1)/2$ as the lower bound on the low sum.

## The six roles

Temporarily allow either order of the low top corners. Each label is assigned one of six roles. In order, these are top interior low or high, left interior low or high, northwest corner and northeast corner. Their required multiplicities and contributions per unit of index to the top and left differences are

$$
\begin{array}{c|rrrrrr}
 & T_+&T_-&L_+&L_-&NW&NE\\ \hline
 \text{multiplicity}&5&7&6&6&1&1\\
 \text{top}&1&-1&0&0&1&1\\
 \text{left}&0&0&1&-1&1&-1
\end{array}
$$

The [transfer](count.cpp) starts with one empty assignment. For each successive index $i$ it increments each available role in turn and translates the difference pair by $i$ times its column. The coefficient at the required counts and $(0,0)$ counts every assignment once. A partial difference is retained only if it lies within the prefix extrema and its negative lies within the suffix extrema. On an interval of indices the minimum with $a$ positive and $b$ negative signs uses the $a$ smallest and $b$ largest indices. The maximum reverses these choices. These bounds cannot exclude a solution.

Each partial assignment at a fixed count vector extends to a distinct full allocation if the sums are ignored. Thus $26\cdot25\cdot4^{24}<2^{64}$ bounds each coefficient. Swapping the corners and reversing all left interior signs preserves the top difference and negates the left. The involution has no fixed point and exactly one member has increasing corners. Division by two gives the reduced count.

## Independent computation

The [checker](verify.py) builds a polynomial on indices 0 through 12. For a complementary role vector with signed totals $(u,v)$ and differences $(x,y)$, reflecting each index $i$ to $25-i$ changes its contribution to $(25u-x,25v-y)$. Matching opposite contributions joins the two halves. Differences lie in $[-78,78]$, and each coefficient fits in 32 bits since even $13\cdot12\cdot4^{11}<2^{32}$. Thus the packed polynomial has no carries.

The [Lean file](Proof.lean) checks the extremal index inequalities, their implication for the seven high entries and the numerical corner reduction. The enumeration programs are checked by execution. Run [bash verify.sh](verify.sh) with Python 3.10 or later, a C++17 compiler such as Clang or GCC and the pinned Lean toolchain. The replay compares the computed [counts](breakdown.txt), runs the independent checks and compiles the formal proofs.
