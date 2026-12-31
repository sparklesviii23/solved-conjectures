# 559 · OEIS A054759 - Square ice on the 18 × 18 torus

**Status** · Proved by two exact transfer calculations

[Paper (PDF)](paper.pdf) · [LaTeX source](paper.tex) · [Sectors](exact.txt) · [Second calculation](second.txt) · [Lean](Proof.lean) · [Verification log](verification.txt)

**Result.** The number of labeled Eulerian orientations of the square torus at order 18, equivalently the partition function of the six-vertex model with all six weights equal to one, is

$$
\boxed{15418601384202410131740365748140282161901199044675804122886520}.
$$

The [OEIS A054759 table](https://oeis.org/A054759/b054759.txt) retrieved on 31 December 2026 ends at order 17. Its [source](https://github.com/oeis/oeisdata/blob/68e507827919acaee9083f6f70bef6baa912ae51/seq/A054/A054759.seq) credits Vladeta Jovovic for the entries at orders 15 through 17. This calculation addresses one further finite size. For the limiting entropy see [Lieb, Physical Review 162 (1967)](https://doi.org/10.1103/PhysRev.162.162).

## Transfer matrix

Use periodic coordinates in both directions. Encode an eastward or northward edge by 1, the opposite direction by 0. For a row with bottom and top vectors $s,t\in\{0,1\}^n$ and horizontal edge directions $h_0,\ldots,h_n$ the two-in, two-out rule at column $j$ is

$$
 s_j+h_j=t_j+h_{j+1}, \qquad h_n=h_0.
$$

Let $T_{s,t}$ count the horizontal completions. Summation over $j$ shows $|s|=|t|$ for each nonzero entry, where $|\cdot|$ denotes Hamming weight. Exchanging $s,t$ and complementing every $h_j$ is a bijection, so $T$ is symmetric. Each assignment of the vertical edge rows has exactly the product of the corresponding horizontal completion counts. Closing the final vertical seam gives

$$
 Z_n=\operatorname{tr}(T^n)
 =\sum_s\sum_t (T^p)_{s,t}(T^{n-p})_{s,t}.
$$

No origin is forgotten. Changing the labeled location of an edge can change the configuration. The scalar summand after summing over $t$ is invariant under rotation of the columns, reversing their order (and reversing the horizontal directions) and simultaneous reversal of all arrows. Thus a single representative per orbit of $s$ suffices if its contribution is multiplied by the number of distinct orbit elements. At $n=18$ there are 3,914 such orbits on 262,144 profiles.

## First evaluation

[ice.cpp](ice.cpp) applies $T$ to a vector with fixed weight $k$. For each initial horizontal direction $b=0,1$, process the vertices in order. The frontier carries the already produced output bits, the untouched input bits and the current horizontal direction. The sum of these bits remains $k+b$. The vector with horizontal direction $b$ therefore has profile weight $k$, and the other vector has profile weight $k+2b-1$.

At one vertex, local bits $00$ and $11$ remain fixed. For incoming bits $01$ or $10$ both orders are possible, so the two entries with switched bits are replaced by their sum at both positions. The pairs are disjoint at this vertex. After all vertices retain only the direction $b$ and sum the two passes. Induction on the number of vertices shows that the resulting vector counts every compatible row with its exact multiplicity.

Choose $p=\lfloor n/2\rfloor$. At order 18 each profile contributes the sum of squares of the entries after nine rows. At odd orders the product uses successive powers. [exact.txt](exact.txt) lists the sectors and totals for all orders 1 through 18. Each sector line gives order, smaller weight of the complementary pair, number of orbits, number of profiles and contribution. The middle sector counts each profile once.

## Second evaluation

[blocks.cpp](blocks.cpp) enumerates a strip of two vertices for each triple of lower and upper frontier bits. For each of the 64 pairs it tests both possible internal edge directions against the indegree condition at each vertex. Write the two vertical bits as the low bits and the horizontal bit as the high bit. With input labels $1,2,4$ of weight one and output labels in the same order the matrix is

$$
\begin{pmatrix}1&1&1\\0&1&1\\1&1&1\end{pmatrix}.
$$

Complementing all three bits gives the weight-two rule on labels $6,5,3$. Weights zero and three are fixed. The program checks this table by exhaustive enumeration before using it. It stores all 19 frontier bits in one conserved-weight index and sweeps nine such blocks per row. It takes $p=8$, $18-p=10$ in the trace identity. The orbit representative is the least word in the image set under all rotations, reflections and complements. These representatives can have weight greater than nine.

[second.txt](second.txt) lists the maximum row sum of $T$, then representative weight, number of profiles accounted for and contribution. Grouping by the smaller of the two complementary weights gives the first evaluation's ten contributions separately.

## Integer range

For a fixed output bit $t_j$ and horizontal pair $h_j,h_{j+1}$, the input bit must be $t_j+h_{j+1}-h_j$. Exactly one of the four horizontal pairs fails the binary condition. With a fixed initial bit, the two counts of ways to end in either direction therefore change from $(a,b)$ to $(a,a+b)$ or $(a+b,b)$, starting from $(1,0)$ or $(0,1)$. Their sum after $j$ steps is at most $F_{j+2}$, by induction with $F_0=0,F_1=1$. The argument applies to each intermediate frontier as its untouched input bits are fixed. For $n\le18$ each pass thus multiplies the maximum vector entry by at most $F_{20}=6765$. The first program uses at most nine rows and $(2\cdot6765)^9<2^{128}$.

For order 18 the second program also checks all $2^{18}$ output words by this two-state recurrence with the seam closed. Their maximum row sum is 5,778. Ten rows and their intermediate values are bounded by $6765\cdot5778^9<10^{38}<2^{128}$. All additions of nonnegative terms stay within these bounds.

The first total uses products of four base-$2^{32}$ limbs per input. Expanding orbit multiplicities gives at most $2^{18}$ starting profiles and $2^{18}$ final profiles per start. Each of the seven unnormalized coefficients in the total is below $4\cdot 2^{36}\cdot 2^{64}=2^{102}$, since at most four limb products contribute per profile pair. Conversion to decimal uses successive multiplication by $2^{32}$ and addition of a coefficient. The second program splits each input into two base-$10^{19}$ limbs, each limb product below $10^{38}$. It normalizes after each addition. Four output limbs suffice since $2^{18}5778^{18}<10^{76}$.

## Verification

Run [bash verify.sh](verify.sh) with Elan to execute both enumerations and the [Lean checks](Proof.lean). Lean verifies the binary local update, the reversal identity, the sums of the ten recorded sectors, the profile and orbit totals and the integer capacity inequalities. The two C++ programs compute the entries of the sector tables.


Run `python3 -I verify.py` in this directory with a C++17 compiler supporting unsigned 128-bit integers. Set `CXX` if required. The script compiles both programs in a temporary directory, compares both full outputs to the saved logs, checks the ten grouped contributions, and tests orders 1 through 3 by direct enumeration of the edge directions.

The 412 bytes generated for orders 1 through 17 match the SHA-256 digest `01d22ea8c5877010cc0f84e509bdaeab641d355429830ac040fd56b87dfc3820` of the published table as retrieved on 31 December 2026. No network connection is required to replay the [verification](verification.txt).
