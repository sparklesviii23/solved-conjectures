# 561 · OEIS A006506 - Hard squares on the 40 × 40 grid

**Status** · Proved by exact modular enumeration

[Paper (PDF)](paper.pdf) · [LaTeX source](paper.tex) · [Exact integer](count.txt) · [Residues](hs40.txt) · [Lean](Proof.lean) · [Verification log](verification.txt)

The number of subsets of the 40 × 40 grid with no two cells sharing a side, including the empty set, is

    3266829399239105497973045961584412496703153805898024408588073766781485334542834396449882872084604840304325580926779409525443681962945544157178109524780040883579049292487939716703821349623638847355363826306433268940959970760948760656750577257317096255605511205158536448562517148471040922

The grid is labeled and has free boundaries. Rotations and reflections are counted separately when they give different configurations.

## Prior data

The [A006506 table](https://oeis.org/A006506/b006506.txt) reaches side 39. The [antidiagonal-79 extension](https://github.com/elder-plinius/V3R1T4S/pull/462) includes 39 × 40. The board in this calculation has side sum 80. The [archived source](https://github.com/oeis/oeisdata/blob/68e507827919acaee9083f6f70bef6baa912ae51/seq/A006/A006506.seq) identifies the sequence and contributors. The [smaller square checks](anchors_hs.txt) use the terms at sides 9 through 39 modulo 2,147,483,647.

## Transfer on legal rows

A row is represented by a bit string containing no consecutive ones. Let $L_w$ denote the legal strings of width $w$. Put the strings beginning with 0 first, in the order of $L_{w-1}$, followed by those beginning with 10 in the order of $L_{w-2}$. The initial sets are the empty string at width zero and the strings 0, 1 at width one. The sizes obey the Fibonacci recurrence, giving $|L_{40}|=267{,}914{,}296$.

Define $T_w(x,y)=\mathbf 1_{x\cap y=\varnothing}$ for legal rows. This checks every vertical exclusion between two rows, while membership in $L_w$ enforces every horizontal exclusion. For $r$ rows of width 40 the vector of counts by final row is $v_r=T_{40}^{r-1}\mathbf 1$. The matrix is symmetric, so the desired count is $\mathbf 1^{\mathsf T}T_{40}^{39}\mathbf 1=v_{20}^{\mathsf T}v_{21}$.

The transfer is small enough to apply implicitly. Split an input vector into $(a,b)$ according to the first bit. Let $E$ extend a vector on $L_{w-2}$ by zeros into the initial part of $L_{w-1}$, indexed by strings beginning with 0. Put $P=E^\mathsf T$. For $w\ge2$,

$$
T_w=\begin{pmatrix}
T_{w-1}&T_{w-1}E\\
P T_{w-1}&0
\end{pmatrix},
\qquad P T_{w-1}E=T_{w-2}.
$$

The lower-right block vanishes because the two leading occupied positions conflict. In a mixed block one row begins with 10, so dropping the first bit leaves a suffix beginning with 0. This gives the two off-diagonal blocks. Thus

$$
d=T_{w-1}(a+Eb),\qquad T_w(a,b)=(d,Pd-T_{w-2}b).
$$

The boundary cases are identity at width zero and $(a,b)\mapsto(a+b,a)$ at width one. This recursion in [hs.cpp](hs.cpp) evaluates one product with $T_w$ in linear storage. The independent computation in [hs_wrap.cpp](hs_wrap.cpp) instead computes $u=T_{w-1}a$ and $v=T_{w-2}b$ separately. For $w\ge3$ its output is $(u+(v,P'v),Pu)$, where $P'$ selects the first $|L_{w-3}|$ entries. Indeed $T_{w-1}Eb$ is the concatenation of $v$ and its restriction to prefixes with a forced zero. For $w=2$ this concatenation is $(v,v)$. The second program evaluates all 39 transfers and sums the resulting vector in unsigned arithmetic modulo $2^{64}$.

Cutting the three vertical seams between four strips of width 10 removes constraints. The count of legal subsets of a 10 × 40 strip, found by direct testing of all pairs of legal rows in [verify.py](verify.py), is

    1875094376927236030219469005663921788960929224570002297220917118542198928

Its fourth power is an upper bound smaller than the product of the first 31 moduli in [hs40.txt](hs40.txt). [check40.txt](check40.txt) supplies the separate 64-bit check.

## Exactness and verification

Every modular sum or difference uses unsigned 32-bit operands below $p<2^{31}$. A sum is reduced by the smaller of $s$ and $s-p$ in unsigned arithmetic. A difference is reduced by the smaller of $d$ and $d+p$. The second implementation uses intentional unsigned wraparound modulo $2^{64}$. Products of two residues fit in 64 bits. Fewer than $2^{30}$ products enter any unreduced sum, which fits in 128 bits. The [Python checker](verify.py) tests the primes by trial division and performs Chinese remaindering with unbounded integers. The product exceeds the stated upper bound.

The [Lean proof](Proof.lean) verifies the decimal reconstruction. Equality of residues forces the least common multiple of the moduli to divide both truncated differences. If the span exceeds both numbers, the numbers agree. The concrete theorem checks by kernel evaluation that the displayed integer satisfies its bound and has the recorded residues. Its hypotheses on the unknown count are the bound and residue equalities established above.

Run [bash verify.sh](verify.sh) with Elan, Python 3.9 or later and a C++17 compiler supporting unsigned 128-bit integers. The replay runs [hs.cpp](hs.cpp) and [hs_wrap.cpp](hs_wrap.cpp) separately, checks [check40.txt](check40.txt), repeats the smaller-grid checks and compiles the Lean file. The largest state occupies about 2.2 GB. CXX selects the compiler and THREADS sets the primary worker count. The default is four.

For a quick check, run `python3 -I verify.py` to reconstruct the count from the saved residues. Run `python3 -I verify.py --full` to repeat the computations without Lean.
