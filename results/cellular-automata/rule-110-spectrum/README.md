# 582 · OEIS A332718 - The Rule 110 period spectrum through width 38

**Status** · Proved by exact enumeration

[Paper (PDF)](paper.pdf) · [LaTeX source](paper.tex) · [Computation record](width38.txt) · [Lean](Proof.lean) · [Verification log](verification.txt)

On binary rings of widths 35, 36, 37 and 38, the numbers of distinct eventual periods of synchronous Rule 110 are respectively 12, 14, 6 and 15. The maximum at width 38 is 10,260, attained by 0x7fb2cf7d9 padded on the left to 38 bits.

The local update of Rule 110 is $(b\mathbin{\mathrm{or}} c)\mathbin{\mathrm{and}}\neg(a\mathbin{\mathrm{and}} b\mathbin{\mathrm{and}} c)$. It is one precisely at $4a+2b+c=1,2,3,5,6$. Here $a$ is the neighbour at the lower index.

All sites update simultaneously. The eventual period of a word $x$ under the map $f$ is the least positive $p$ such that $f^{t+p}(x)=f^t(x)$ for some $t\ge0$. Equality is tested at fixed sites. Every trajectory in this finite state space eventually enters a cycle.

## Prior data

[Hans Havermann's OEIS A332718](https://github.com/oeis/oeisdata/blob/40ecb6c02197ffb0e02d362bfb872bcc77d8399b/seq/A332/A332718.seq) gives the definition. Its companion [A332717](https://github.com/oeis/oeisdata/blob/c9e151e1bd16e60ed631bfe4071ae47dc6c80807/seq/A332/A332717.seq) lists the periods themselves. [Joshua Trommel's computation](https://github.com/nulljosh/ergot/blob/main/docs/oeis/A332718.md) reaches width 34. [A204371](https://oeis.org/A204371) gives maxima through 36 and a [separate computation](https://github.com/elder-plinius/V3R1T4S/pull/1173) gives 4,403 at width 37. The [single-cell sequence](https://oeis.org/A180001/b180001.txt) gives 76 at width 38 for one specified starting word.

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

The following table counts cycles before and after lifting. The complete records are supplied for [width 35](width35.txt), [width 36](width36.txt), [width 37](width37.txt), [width 38](width38.txt).

| Width | Rotation classes | Quotient cycles | Labelled cycles | Maximum |
|:---|:---|:---|:---|:---|
| 35 | 981,706,832 | 47 | 625 | 3,920 |
| 36 | 1,908,881,900 | 258 | 743 | 1,584 |
| 37 | 3,714,566,312 | 60 | 1,860 | 4,403 |
| 38 | 7,233,642,930 | 428 | 1,207 | 10,260 |

**Width 35** · 1, 5, 7, 14, 105, 350, 525, 595, 1050, 2065, 2205, 3920.

**Width 36** · 1, 2, 3, 7, 9, 18, 27, 54, 60, 72, 81, 162, 180, 1584.

**Width 37** · 1, 7, 37, 555, 1369, 4403.

**Width 38** · 1, 7, 19, 57, 76, 95, 190, 228, 285, 342, 798, 1064, 2166, 6270, 10260.

The width-38 maximizing orbit has quotient period 270 and 38 rotations. Its 10,260 labelled words form a single cycle.

The [Python checker](verify.py) reconstructs the local truth table from the integer rule code and uses it to update eight adjacent outputs at a time. For every supplied cycle it checks the first labelled return, the first return up to rotation and the rotation count. It also checks that no rotation class occurs twice among the listed cycles. The complete replay compares the regenerated records byte for byte.

Direct enumeration without rotation reduction checks the labelled cycle frequencies at widths 6 through 14. The full replay also compares the [earlier sequence terms](previous.txt) at widths 6 through 23.

The [Lean proof](Proof.lean) evaluates the Burnside sums and checks the ordered lists of periods, their maxima, the numbers of quotient and labelled cycles, and the periodic word counts. These statements use the recorded frequencies. The scan establishes completeness and the direct checker verifies the dynamics.

Run [bash verify.sh](verify.sh) with Elan, Python 3.9 or later and a C++17 compiler such as GCC or Clang. The largest mark array occupies 1,617,046,240 bytes. CXX selects the compiler.

For a quick check, run `python3 -I verify.py` to verify the supplied records and smaller examples. Run `python3 -I verify.py --full` for the complete computation without Lean.
