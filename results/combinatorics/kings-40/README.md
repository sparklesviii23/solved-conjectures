# 564 · OEIS A063443 - Nonattacking kings on the 40 × 40 board

**Status** · Proved by exact modular enumeration

[Paper (PDF)](paper.pdf) · [LaTeX source](paper.tex) · [Exact integer](count.txt) · [Residues](kings40.txt) · [Lean](Proof.lean) · [Verification log](verification.txt)

The number of subsets of the labeled 40 × 40 board with no two cells sharing a side or corner, including the empty set, is

    281551447628418811665435134416086079414506296673213401807228597700574264992380448706201419415700834809108397206693312483554790762010663540353128326208756635718751507396133055300189529623524016997022900388975382

The board has free boundaries. Each placement determines a tiling of a 41 × 41 square by 1 × 1 and 2 × 2 tiles. The kings specify the upper left cells of the large squares. Two such squares overlap precisely when their anchors coincide or share a side or corner. Unit tiles fill the remaining cells uniquely.

## Prior data

The [A063443 square table](https://oeis.org/A063443/b063443.txt) reaches side 40. The [A245013 rectangular table](https://oeis.org/A245013/b245013.txt) reaches side sum 80. Tiling side 41 has side sum 82. The [archived sequence](https://github.com/oeis/oeisdata/blob/68e507827919acaee9083f6f70bef6baa912ae51/seq/A063/A063443.seq) gives Reiner Martin's definition. Related king graph counts appear in [Kai Liang, arXiv:2505.12776v2](https://arxiv.org/abs/2505.12776v2).

## Transfer on legal rows

Let $L_n$ be the length-$n$ binary strings without consecutive ones. The order $L_n=0L_{n-1}\sqcup10L_{n-2}$ gives the Fibonacci recurrence, with one empty word at width zero and two words at width one. Thus $|L_{40}|=267{,}914{,}296$. The symmetric matrix $K_n$ couples legal rows $x,y$ when $x_i y_j=0$ for every $|i-j|\le1$. This imposes all vertical and diagonal exclusions. The vector $v_r=K_n^{r-1}\mathbf1$ counts placements by final row. Therefore the required count is $\mathbf1^{\mathsf T}K_{40}^{39}\mathbf1=v_{20}^{\mathsf T}v_{21}$.

Let $E$ embed vectors on $L_{n-2}$ into the initial part of $L_{n-1}$, extending by zeros. Write $P=E^{\mathsf T}$. With $K_0$ the scalar identity and $K_1(a,b)=(a+b,a)$, the split by the leading bit gives

$$
u=K_{n-1}a,\qquad v=K_{n-2}b,\qquad K_n(a,b)=(u+Ev,K_{n-2}Pa).
$$

Two initial zeros reduce to width $n-1$. An initial one forces a zero in the next position of its own row and zeros in both initial positions of the other row. When the old row starts with one the output has a forced prefix, yielding $Ev$. When the new row starts with one the admissible inputs are exactly those selected by $Pa$. The left recursive call has already computed $K_{n-2}Pa$ as its own first child. [kings.cpp](kings.cpp) saves that child before merging. At width two the saved value is the first scalar input to $K_1$.

## Independent sweep

[scan.cpp](scan.cpp) places one site at a time. With $x_{-1}=0$ the stored legal word before step $i$ is $y_0\cdots y_{i-1}x_{i-1}x_i\cdots x_{n-1}$. Replace $x_{i-1}$ by $y_i$. If either immediate neighbor is occupied, both bits must be zero. Otherwise counts $(a,b)$ for the old zero and one become $(a+b,a)$ if $x_{i+1}=0$ and $(a+b,0)$ if $x_{i+1}=1$. Missing positions are zero. No later site touches the discarded old one. A final summation removes $x_{n-1}$.

Cutting the three vertical seams between four strips of width ten removes constraints. The count of legal subsets of a 10 × 40 strip, found by direct testing of all pairs of legal rows in [verify.py](verify.py), is

    1343803011887706480603960283931607413550444520264567966

Its fourth power is a 720-bit upper bound. The 24 primes in [kings40.txt](kings40.txt) have a 744-bit product. The 25 disjoint primes in [second40.txt](second40.txt) have a 750-bit product. The checker verifies primality and reconstructs the integer twice, first by successive congruence lifting and then by the Chinese remainder sum. The [full sweep](scan40.txt) uses all 39 transfers and gives 1899663662421725974 modulo $2^{64}$.

## Reference controls and verification

All values through tiling side 40 are used as controls. The diagonal for tiling side $d$ occurs at index $2d(d+1)$ of A245013. Direct small boards and [earlier residues](anchors40.txt) together with the [width-38 table](kings38.txt) reproduce all 41 diagonal values through tiling side 40. A063443 agrees except at index 39. The A245013 value at index 3120 is

    1787682122474681888461357035887343433445383748465035449672598599890324002459029135915807312533077247949992657290340935036703127437555617743990714224477910126679099273729884402929768487852563

It gives 598615054 modulo 2147483647. The conflicting entry of A063443 gives 952836178, and its leading digits agree with [Nilsson, Table 4](https://cs.uwaterloo.ca/journals/JIS/VOL20/Nilsson/nilsson15.pdf#page=15). The calculation at width 38 uses 22 primes and a strip bound from widths 10, 10, 10 and 8. The [separate sweep](scan38.txt) agrees with A245013 modulo $2^{64}$. The checker compares SHA-256 digests of the consecutive decimal index and value pairs separated by one space, with one line feed per pair and the diagonal reindexed by side.

The [Lean proof](Proof.lean) verifies uniqueness for side 41 under the residue and strip-bound hypotheses. The side-39 checks repeat the same test as a control. The least common multiple of the corresponding moduli exceeds each bound and divides both truncated differences of any two solutions.

Run [bash verify.sh](verify.sh) with Elan, Python 3.9 or later and a C++17 compiler supporting unsigned 128-bit integers. The replay compares direct row tests at sides 10 through 13, regenerates all residue tables and compiles the Lean file. The largest state occupies about 5.7 GB. CXX selects the compiler and THREADS sets the worker count. The default is four.

For a quick check, run `python3 -I verify.py` to reconstruct the count from the saved residues. Run `python3 -I verify.py --full` to repeat the computations without Lean.
