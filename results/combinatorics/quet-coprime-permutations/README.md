# 590 · OEIS A117541 - Quet’s coprime permutations and their inverses

**Status** · Proved by exact enumeration

[Paper (PDF)](paper.pdf) · [LaTeX source](paper.tex) · [Counts](breakdown.txt) · [Lean](Proof.lean) · [Verification log](verification.txt)

There are exactly $15\,034\,842$ permutations $p$ of $\{1,\ldots,16\}$ such that, for every $1\le i<16$,

$$
\gcd(p(i),p(i+1))=\gcd(p^{-1}(i),p^{-1}(i+1))=1.
$$

There is no adjacency between the two ends. A permutation and its inverse are counted separately when distinct.

## Prior data

The [OEIS A117541 table](https://oeis.org/A117541/b117541.txt) ends at $n=15$. The [archived entry](https://github.com/oeis/oeisdata/blob/68e507827919acaee9083f6f70bef6baa912ae51/seq/A117/A117541.seq) gives the definition and the terms submitted to the On-Line Encyclopedia of Integer Sequences. Giovanni Resta submitted the sequence following a question of Leroy Quet on the SeqFan mailing list. The [one-direction condition](https://oeis.org/A076220) concerns only the order of the values. Quet’s question adds the same test to the positions of consecutive values.

| $v$ | $p(1)=v$ | $v$ | $p(1)=v$ | $v$ | $p(1)=v$ | $v$ | $p(1)=v$ |
| ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| 1 | 678,228 | 5 | 855,316 | 9 | 1,080,458 | 13 | 777,894 |
| 2 | 941,207 | 6 | 1,207,262 | 10 | 1,016,252 | 14 | 861,143 |
| 3 | 1,149,458 | 7 | 847,606 | 11 | 749,164 | 15 | 1,360,800 |
| 4 | 829,517 | 8 | 835,158 | 12 | 1,287,593 | 16 | 557,786 |

## Placing a new letter

Suppose positions before $i$ have been filled and $v$ is unused. Write $q(w)$ for the known position of a placed value $w$, with zero meaning that its position is still undetermined. Only three tests can become newly applicable when $p(i)=v$ is chosen. If $i>1$, require $\gcd(p(i-1),v)=1$. For each of $w=v-1,v+1$ already present, require $\gcd(i,q(w))=1$. Values outside the alphabet impose no constraint.

The [prefix counter](count.cpp) branches over unused values passing these tests and restores the inverse position on return. No rejected pair can be repaired later. Every required pair of positions is tested at its right endpoint, and every required pair of values is tested at the later of its two positions. A completed branch thus contributes exactly one valid permutation.

There is one additional pruning rule. If $r$ positions remain and $e$ even values are unused, two consecutive even values would violate the direct test. A previous even value forces the next letter to be odd, so $2e\le r$ is necessary in that case. Otherwise the necessary bound is $2e\le r+1$.

## The even positions

Let $s_1<\cdots<s_8$ be the values occupying even positions. If $s_j$ and $s_{j+1}$ differed by one, their inverse positions would both be even, violating the inverse test. The nine nonnegative integers

$$
s_1-1,\qquad s_{j+1}-s_j-2\quad(1\le j<8),\qquad 16-s_8
$$

sum to one. Hence exactly one of these gaps carries the excess unit. Equivalently, for a cut $0\le c\le8$ take $s_j=2j-1$ when $j\le c$ and $s_j=2j$ otherwise. This gives nine possible sets and each set determines its cut uniquely.

## Independent enumeration

The [parity counter](parity.cpp) selects each of these sets by filtering eight-element subsets, then enumerates all $8!$ assignments to the even positions. Each odd position has only even-position neighbors. Its candidate set is determined by their values, the remaining letters, and inverse conditions with placed letters. When the odd positions are filled, any remaining inverse constraints are checked as their second endpoint becomes known.

This independent partition gives the sixteen first-letter counts displayed above. Both programs use signed 64-bit counters, sufficient since every class and total is at most $16!<2^{63}$. The [checker](verify.py) also compares the prefix counts at every smaller order with the source table.

The [Lean file](Proof.lean) checks the nine-gap identity, distinctness and validity of the nine patterns, and the sum of the 16 first-letter counts. The enumeration programs are checked by execution. Run [bash verify.sh](verify.sh) with Python 3.10 or later, a C++17 compiler such as Clang or GCC and the pinned Lean toolchain. The replay compares the computed [counts](breakdown.txt), runs the independent checks and compiles the formal proofs.
