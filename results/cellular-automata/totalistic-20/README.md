# 583 · OEIS A205599 - Maximum periods of totalistic code 20

**Status** · Proved by exact enumeration

[Paper (PDF)](paper.pdf) · [LaTeX source](paper.tex) · [Computation record](width32.txt) · [Lean](Proof.lean) · [Verification log](verification.txt)

The maximum eventual periods of totalistic code 20 over all starting words on binary rings of widths 24 through 32, in increasing width order, are 216, 225, 234, 243, 252, 290, 330, 279 and 288.

The new bit is one when the previous five bits at offsets $-2,-1,0,1,2$ have sum two or four. As the sum lies in $[0,5]$, this is equivalent to being positive and even. The program intersects the bitwise OR of five cyclic shifts with the complement of their XOR.

All sites update simultaneously. The eventual period of a word $x$ under the map $f$ is the least positive $p$ such that $f^{t+p}(x)=f^t(x)$ for some $t\ge0$. Equality is tested at fixed sites. Every trajectory in this finite state space eventually enters a cycle.

## Prior data

[Ben Branman's OEIS A205599](https://github.com/oeis/oeisdata/blob/571197984aeda7b8b680fe3a1f6a43f9898cd441/seq/A205/A205599.seq) gives the definition. The [earlier table](https://oeis.org/A205599/b205599.txt) ends at 23. The code $20=2^2+2^4$ indexes a rule by neighbourhood sum. The local convention includes the updated site.

## Enumeration up to rotation

### Canonical words

The local rule commutes with cyclic shifts. Replace each word by its numerically least rotation and apply the update followed by this replacement to obtain the quotient map. For a nonconstant word the least rotation begins with a longest cyclic run of zeros. The [census](census.cpp) tests every run start with at least three zeros if any exist, otherwise every run start with at least two zeros if any exist, and otherwise every run start. The minimum occurs among these candidates. Constant words are handled directly.

### Completeness

The generator builds binary prefixes. At length $t>0$ with parameter $d$, first append the bit at zero-based index $t-d$ and retain $d$. When that bit is zero, a second branch appends one and sets $d=t+1$. The root uses zero as the copied bit and starts with $d=1$. At length $n$ emit only if $d$ divides $n$.

The distinct next bits preclude duplicate leaves. Every emitted word is tested for minimality under rotation. A shift by $j$ fixes $2^{\gcd(n,j)}$ words because it partitions the sites into $\gcd(n,j)$ cycles. Burnside's lemma gives the class count

$$B_n=\frac1n\sum_{j=0}^{n-1}2^{\gcd(n,j)}.$$

The program checks that the number of emitted words equals $B_n$. Together with minimality and distinctness, this equality proves coverage independently of any completeness theorem for the generator.

### Class indices

Reserve two indices for the constant words. Every other representative starts with $z\ge1$ zeros and ends with a one. If $z\ge4$, removing the last bit gives an injective index below $2^{n-5}$. For $z=1,2,3$ remove the prefix $0^z1$ and the final one. Split the remainder into two fixed lengths differing by at most one. Neither part contains $z+1$ consecutive zeros. Rank both in increasing order among the strings satisfying this restriction, and combine the ranks in mixed radix. Separate offsets for the ranges ensure injectivity.

### From classes to cycles

Follow the quotient map from each unvisited class until a marked class appears. If it lies on the current path, the suffix from its first occurrence is a new cycle. Otherwise the trajectory reaches a previously classified component. Every class is visited exactly once.

For a quotient cycle of length $q$, let $m$ count the distinct rotations of a representative. Equivariance makes $m$ nonincreasing under each step and hence constant around the cycle. After $q$ steps the word is shifted by some $s$, so after $kq$ steps it is shifted by $ks$. The shift by one has order $m$ on this class. Thus the first labelled return $p$ satisfies $q\mid p$ and $p\mid qm$. Direct iteration finds $p$. All rotations and temporal shifts have this same period and together account for $qm$ words. The lift therefore has $qm/p$ labelled cycles. Every periodic word projects to a periodic class, so these lifts are exhaustive.

## Cycle records and verification

Each last-column entry is hexadecimal, with leading zeros implicit. The [cycle records](width32.txt) at width 32 use the same format as those at the preceding widths.

| Width | Classes | Quotient cycles | Labelled cycles | Maximum | Word |
|:---|:---|:---|:---|:---|:---|
| 24 | 699,252 | 3,826 | 69,957 | 216 | bb |
| 25 | 1,342,184 | 14 | 230 | 225 | bb |
| 26 | 2,581,428 | 55 | 1,102 | 234 | bb |
| 27 | 4,971,068 | 21 | 377 | 243 | bb |
| 28 | 9,587,580 | 177 | 1,134 | 252 | bb |
| 29 | 18,512,792 | 31 | 647 | 290 | cb4e0f |
| 30 | 35,792,568 | 64 | 738 | 330 | 34a249 |
| 31 | 69,273,668 | 37 | 817 | 279 | bb |
| 32 | 134,219,796 | 1,260 | 31,078 | 288 | bb |

The full cycle records are supplied for [width 24](width24.txt), [width 25](width25.txt), [width 26](width26.txt), [width 27](width27.txt), [width 28](width28.txt), [width 29](width29.txt), [width 30](width30.txt), [width 31](width31.txt), [width 32](width32.txt).

The maximizing word 0xbb occurs at seven of these widths. At 29 and 30, periods $10\cdot29$ and $11\cdot30$ exceed $9n$. At width 24, 3,826 quotient cycles lift to 69,957 labelled cycles.

The [Python checker](verify.py) reconstructs the local truth table from the integer rule code and uses it to update eight adjacent outputs at a time. For every supplied cycle it checks the first labelled return, the first return up to rotation and the rotation count. It also checks that no rotation class occurs twice among the listed cycles. The complete replay compares the regenerated records byte for byte.

Direct enumeration without rotation reduction checks the labelled cycle frequencies at widths 6 through 14. The full replay also compares the [earlier sequence terms](previous.txt) at widths 6 through 23.

The [Lean proof](Proof.lean) evaluates the Burnside sums and checks the ordered lists of periods, their maxima, the numbers of quotient and labelled cycles, and the periodic word counts. These statements use the recorded frequencies. The scan establishes completeness and the direct checker verifies the dynamics.

Run [bash verify.sh](verify.sh) with Elan, Python 3.9 or later and a C++17 compiler such as GCC or Clang. The largest width in the replay is 32. CXX selects the compiler.

For a quick check, run `python3 -I verify.py` to verify the supplied records and smaller examples. Run `python3 -I verify.py --full` for the complete computation without Lean.
