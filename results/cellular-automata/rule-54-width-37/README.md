# 581 · OEIS A204714 - Maximum Rule 54 period at width 37

**Status** · Proved by exact enumeration

[Paper (PDF)](paper.pdf) · [LaTeX source](paper.tex) · [Computation record](width37.txt) · [Lean](Proof.lean) · [Verification log](verification.txt)

The maximum eventual period of synchronous Rule 54 over all binary words on a ring of 37 fixed sites is 7,363. The hexadecimal word 0x17ee22311, padded on the left to 37 bits, attains this period.

Rule 54 updates the middle bit of a triple by $b\mathbin{\mathrm{xor}}(a\mathbin{\mathrm{or}} c)$. The truth table has output one at the four indices $4a+2b+c=1,2,4,5$. It is invariant under reflection, but reflected words are counted separately whenever they differ.

All sites update simultaneously. The eventual period of a word $x$ under the map $f$ is the least positive $p$ such that $f^{t+p}(x)=f^t(x)$ for some $t\ge0$. Equality is tested at fixed sites. Every trajectory in this finite state space eventually enters a cycle.

## Prior data

[Ben Branman's OEIS A204714](https://github.com/oeis/oeisdata/blob/dd7c14a1e21389ed337666e390d3288dfe58134a/seq/A204/A204714.seq) gives the definition. The [earlier table](https://oeis.org/A204714/b204714.txt) reaches width 36. Lars Blomberg supplied terms 15 through 36. The [local rule](https://mathworld.wolfram.com/Rule54.html) is applied with wraparound at both ends.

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

The [cycle records](width37.txt) give 2,299 quotient cycles on 3,714,566,312 rotation classes. Grouping by labelled period gives the following counts.

| Period | Quotient cycles | Labelled cycles | Periodic words |
|:---|:---|:---|:---|
| 1 | 1 | 1 | 1 |
| 4 | 2,039 | 75,443 | 301,772 |
| 14 | 1 | 37 | 518 |
| 111 | 132 | 132 | 14,652 |
| 259 | 2 | 2 | 518 |
| 333 | 2 | 2 | 666 |
| 1147 | 2 | 2 | 2,294 |
| 1221 | 10 | 10 | 12,210 |
| 1517 | 56 | 56 | 84,952 |
| 1591 | 28 | 28 | 44,548 |
| 2072 | 8 | 8 | 16,576 |
| 2146 | 14 | 14 | 30,044 |
| 2590 | 2 | 2 | 5,180 |
| 7363 | 2 | 2 | 14,726 |

The two maximizing records each have quotient length 199 and 37 distinct rotations. Each lift is one labelled cycle, since $199\cdot37=7363$.

The [Python checker](verify.py) reconstructs the local truth table from the integer rule code and uses it to update eight adjacent outputs at a time. For every supplied cycle it checks the first labelled return, the first return up to rotation and the rotation count. It also checks that no rotation class occurs twice among the listed cycles. The complete replay compares the regenerated records byte for byte.

Direct enumeration without rotation reduction checks the labelled cycle frequencies at widths 6 through 14. The full replay also compares the [earlier sequence terms](previous.txt) at widths 6 through 23.

The [Lean proof](Proof.lean) evaluates the Burnside sums and checks the ordered lists of periods, their maxima, the numbers of quotient and labelled cycles, and the periodic word counts. These statements use the recorded frequencies. The scan establishes completeness and the direct checker verifies the dynamics.

Run [bash verify.sh](verify.sh) with Elan, Python 3.9 or later and a C++17 compiler such as GCC or Clang. The width-37 mark array occupies 823,091,696 bytes. CXX selects the compiler.

For a quick check, run `python3 -I verify.py` to verify the supplied records and smaller examples. Run `python3 -I verify.py --full` for the complete computation without Lean.
