# 591 · OEIS A090931 - Perry’s circular parity-alternating permutations

**Status** · Proved by exact enumeration

[Paper (PDF)](paper.pdf) · [LaTeX source](paper.tex) · [Counts](breakdown.txt) · [Lean](Proof.lean) · [Verification log](verification.txt)

Let $A_n$ count permutations of $1,\ldots,2n$ that start with an odd entry, alternate parity, and have $|x_i-x_{i+1}|\ne1$ for every $i$ with $x_{2n+1}=x_1$. Then $A_9=1\,823\,469\,948$ and $A_{10}=188\,617\,746\,780$. The block formula below determines $A_n$ for every positive $n$.

## Prior data

The [OEIS A090931 table](https://oeis.org/A090931/b090931.txt) ends at $n=8$. The [archived entry](https://github.com/oeis/oeisdata/blob/68e507827919acaee9083f6f70bef6baa912ae51/seq/A090/A090931.seq) gives the definition and the terms submitted to the On-Line Encyclopedia of Integer Sequences. Perry’s program and examples fix the first entry to be odd. Rotation by two places and reversal with an odd initial entry are counted separately. The edge from the last position to the first is tested, while the labels $1$ and $2n$ are allowed to meet for $n>1$. Alois P. Heinz supplied terms 7 and 8.

| $n$ | $A_n$ | $n$ | $A_n$ |
| ---: | ---: | ---: | ---: |
| 7 | 316,708 | 10 | 188,617,746,780 |
| 8 | 21,536,080 | 11 | 23,437,909,699,380 |
| 9 | 1,823,469,948 | 12 | 3,448,237,928,619,672 |

## Contracting forbidden adjacencies

Set $A_1=0$ and take $n\ge2$. Apply inclusion-exclusion to the edges of the path $1,2,\ldots,2n$, each event requiring the corresponding unordered pair to be adjacent. A chosen edge set decomposes the path into ordered components, including isolated vertices. Component sizes form a composition of $2n$, and every composition occurs once. A required path appears contiguously in either direction in a cyclic arrangement.

Let $e$ components have even size and $2q$ have odd size. Of the odd components, let $s$ have size greater than one. The sign is $(-1)^{2n-e-2q}=(-1)^e$. Each even component uses the same number of odd and even labels. The odd components therefore come in two equal groups of size $q$ according to the parity of their endpoints.

## Circular order and orientation

If $q>0$, odd components must alternate between these groups. A string of intervening even components leaves the required starting parity unchanged. There are $q!(q-1)!$ cyclic orders of the distinguishable odd components, obtained by anchoring a fixed component of the first group. Insert the $e$ distinguishable even components into the $2q$ gaps in arbitrary order. Their orientations are forced. Each nonsingleton odd component still has two orientations. When $q=0$, a cyclic order of the even components admits two choices of starting parity, after which all orientations are fixed. Put

$$
C(q,e)=\begin{cases}
  2(e-1)!, & q=0,\\
  q!(q-1)!(2q+e-1)!/(2q-1)!, & q>0 .
\end{cases}
$$

Every directed cyclic word has $n$ choices of odd starting label. Thus $A_n$ is $n$ times the sum of $(-1)^e2^sC(q,e)$ over the compositions. The [composition program](count.py) appends one part at a time, multiplying by $-1$ for an even part, $1$ for a singleton and $2$ for every other odd part. Partial sums are indexed by total size and the numbers of odd and even parts.

## Independent enumeration

The [checker](verify.py) groups compositions by $(q,e,s)$. Choose the locations of the even parts among $2q+e$ parts and the $s$ long odd parts among $2q$. After assigning lengths $2,3,1$ to the even, long odd and singleton parts respectively, the remaining $n-q-e-s$ pairs of vertices can be distributed in $\binom{n-q-1}{e+s-1}$ ways when $e+s>0$. If all parts are singletons there is one composition.

A second check starts at label 1, appends each unused opposite-parity label differing by more than one from the last, and groups paths by their vertex set and endpoint. Closing to 1 and multiplying by $n$ reproduces all values through $n=10$.

The [Lean file](Proof.lean) checks the grouped inclusion-exclusion formula at orders 9 and 10 by kernel evaluation. The enumeration programs are checked by execution. Run [bash verify.sh](verify.sh) with Python 3.10 or later and the pinned Lean toolchain. The replay compares the computed [counts](breakdown.txt), runs the independent checks and compiles the formal proofs.
