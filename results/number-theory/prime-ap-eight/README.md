# 592 · OEIS A115613 - Eight-term prime progressions below 100 million

**Status** · Proved by exact enumeration

[Paper (PDF)](paper.pdf) · [LaTeX source](paper.tex) · [Counts](breakdown.txt) · [Lean](Proof.lean) · [Verification log](verification.txt)

There are exactly $4\,513\,153$ pairs of positive integers $(a,d)$ such that $a+7d<10^8$ and $a+jd$ is prime for every $j$ from 0 to 7. A longer prime progression contributes every qualifying eight-term subprogression.

## Prior data

The [OEIS A115613 table](https://oeis.org/A115613/b115613.txt) ends at $n=7$. The [archived entry](https://github.com/oeis/oeisdata/blob/68e507827919acaee9083f6f70bef6baa912ae51/seq/A115/A115613.seq) gives the definition and the terms submitted to the On-Line Encyclopedia of Integer Sequences. T. D. Noe introduced this sequence in 2006. The bound applies to the last prime, and the difference is positive. For example, the progression from 199 to 1669 with step 210 contributes one pair. Reversal gives no additional pair.

| $n$ | Bound | Progressions |
| ---: | ---: | ---: |
| 4 | $10^4$ | 8 |
| 5 | $10^5$ | 243 |
| 6 | $10^6$ | 5,222 |
| 7 | $10^7$ | 140,667 |
| 8 | $10^8$ | 4,513,153 |

## Restrictions on the difference

Take $p$ in $\{2,3,5,7\}$. If $p$ does not divide $d$, the first $p$ terms exhaust the residues modulo $p$. One term $a+jd$ must therefore equal $p$. If $j=0$, the term at index $p\le7$ is a larger multiple of $p$. If $j>0$, then $a<p$.

In the latter case the first term $a$ is itself a prime smaller than $p$. The term at index $a$ is $a(1+d)$, which is composite and has index at most 7. This contradiction proves $210\mid d$. Moreover $a$ cannot have a common prime divisor with 210, since the second term would be a larger multiple of that prime. There are exactly $(2-1)(3-1)(5-1)(7-1)=48$ available residues.

## Counting translated intersections

Fix an available residue $1\le r<210$. For $N=10^8$ and $m=1+\lfloor(N-1-r)/210\rfloor$, let $P_r(i)$ be the prime indicator of $r+210i$ for $0\le i<m$, extended by zero elsewhere. Each admissible pair has the unique coordinates $a=r+210i$ and $d=210h$. The class contributes

$$
C_r=\sum_{h=1}^{\lfloor(m-1)/7\rfloor}\ \sum_{i=0}^{m-1-7h}
       \prod_{j=0}^7 P_r(i+jh).
$$

The [word counter](count.cpp) sieves integers below $N$ by crossing out multiples of each prime from its square. Every composite has a prime factor at most its square root, so the sieve is exact. The counter packs each row into 64-bit words. At starts $i=0,64,128,\ldots$ it aligns the eight windows beginning at $i+jh$ and counts bits in their intersection. Two extra zero words and zero tail bits exclude all starts past the bound. A zero shift has its own branch. The sum is below $N^2<2^{63}$ because the two coordinates $a,d$ are both below $N$.

## Independent computation

The [Python checker](verify.py) sieves only odd integers, packs each residue class as one integer and starts with its single-prime indicator $B_1$. For fixed $h$ the identity $B_{2k}(i)=B_k(i)B_k(i+kh)$ tests the two halves of a block. Three shifts and intersections yield $B_8$. The checker compares all 48 class counts separately and recovers the four smaller nonzero table entries above. The sum of the 48 values is 4,513,153.

The [Lean file](Proof.lean) checks the finite step-residue obstruction for each of the four primes, the 48 unit residues and the sum of the 48 supplied counts. The enumeration programs are checked by execution. Run [bash verify.sh](verify.sh) with Python 3.10 or later, a C++17 compiler such as Clang or GCC and the pinned Lean toolchain. The replay compares the computed [counts](breakdown.txt), runs the independent checks and compiles the formal proofs.
