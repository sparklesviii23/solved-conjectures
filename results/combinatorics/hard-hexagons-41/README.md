# 563 · OEIS A027740 - Hard hexagons on a triangle of side 41

**Status** · Proved by exact modular enumeration

[Paper (PDF)](paper.pdf) · [LaTeX source](paper.tex) · [Exact integer](count.txt) · [Residues](triangle41.txt) · [Lean](Proof.lean) · [Verification log](verification.txt)

The number of independent sets of the labeled triangular grid of 861 sites with row lengths 1 through 41, including the empty set, is

    43788234088423320815940886401168460548860380938324018372723506751259743332525060555645232617970560367137680787554968969822797554

The boundaries are free. The empty configuration is included. Reflections and rotations give separate placements whenever they change the occupied sites. This count is the hard-hexagon partition function at activity one.

## Prior data

The [A027740 table](https://oeis.org/A027740/b027740.txt) and [Kai Liang, arXiv:2507.04007v2, Table 1](https://arxiv.org/pdf/2507.04007v2#page=3) reach side 40. The [archived sequence](https://github.com/oeis/oeisdata/blob/68e507827919acaee9083f6f70bef6baa912ae51/seq/A027/A027740.seq) gives R. H. Hardin's definition. The 41 earlier terms at indices 0 through 40 agree exactly with the reconstruction from [triangle41.txt](triangle41.txt).

## Recursive row transfer

Within a row, consecutive sites are joined. Number sites from zero. Site $i$ has neighbors $i,i+1$ in the next row. Write $L_r$ for the legal words of length $r$ without consecutive ones. In lexicographic order $L_r=0L_{r-1}\sqcup10L_{r-2}$. With the empty word at width zero and 0, 1 at width one, the sizes $f_r$ satisfy the Fibonacci recurrence and $f_{41}=433{,}494{,}437$.

Let $R_r$ transfer from length $r-1$ to length $r$. An old row $x$ contributes once to $y$ precisely when $x_i y_i=x_i y_{i+1}=0$ at every old site. Let $E$ embed a vector on $L_{r-2}$ in the first part of $L_{r-1}$, extending by zeros. Put $P=E^{\mathsf T}$. With $R_0$ the scalar identity and $R_1(z)=(z,z)$, the split by the leading bit gives

$$
u=R_{r-1}a,\qquad v=R_{r-2}b,\qquad R_r(a,b)=(u+Ev,Pu).
$$

Two initial zeros reduce to width $r-1$. An initial one in the old row forces two initial zeros in the new row and a zero in the next old position if present. This gives $Ev$. An initial one in the new row forces the first old bit and the second new bit to zero, yielding $Pu$. At width two the inputs are scalars. [triangle.cpp](triangle.cpp) evaluates the two smaller transfers on disjoint blocks before merging. Starting at the empty row and summing the final vector counts each configuration once by its unique sequence of rows.

## Independent sweep

[scan.cpp](scan.cpp) prepends a dummy $x_{-1}=0$ to the old row. Before inserting site $i$, the stored word is $y_0\cdots y_{i-1} x_{i-1}x_i\cdots x_{r-2}$. Replace $x_{i-1}$ by $y_i$. If either immediate neighbor is occupied, both bits are forced to zero. Otherwise, counts $(a,b)$ for the old zero and one become $(a+b,a)$ since the old and new sites are adjacent. Missing neighbors count as zero. No later new site touches the discarded old one. This update leaves only the new row after the last insertion.

## Exactness and verification

From $H_0=1$ the successive bounds $H_r\le f_r H_{r-1}$ follow by counting possible last rows. The last bound has 433 bits and the product of the 15 primary primes has 465 bits. Separately, removing edges between successive vertical strips of width ten gives a 436-bit upper bound by direct integer transfer on each strip. The final strip has width one. The 15 disjoint primes in [second41.txt](second41.txt) have a 450-bit product.

The [Python checker](verify.py) reconstructs the integer by successive congruence lifting and independently by the Chinese remainder sum. A third [frontier sweep](scan41.txt) gives 2982193933977845490 modulo $2^{64}$. All prime residues are below $2^{31}$. Pairwise additions fit in unsigned 32-bit words and sums of fewer than $2^{30}$ residues fit in 64 bits.

The [Lean proof](Proof.lean) checks that the integer satisfies the final bound and primary residues. The least common multiple of the moduli exceeds the bound and divides both truncated differences of any two solutions. This proves uniqueness under the hypotheses established by the transfer calculation.

Run [bash verify.sh](verify.sh) with Elan, Python 3.9 or later and a C++17 compiler supporting unsigned 128-bit integers. The replay compares direct row tests at sides 10 through 13, regenerates all three tables, checks the earlier sequence and compiles the Lean file. The largest vector uses about 3.5 GB. CXX selects the compiler and THREADS sets the worker count. The default is four.

For a quick check, run `python3 -I verify.py` to reconstruct the count from the saved residues. Run `python3 -I verify.py --full` to repeat the computations without Lean.
