# 572 · Binary covering codes - Length eleven and radius three

**Status** · Proved by exhaustive enumeration

[Paper (PDF)](paper.pdf) · [LaTeX source](paper.tex) · [Search](verify.cpp) · [Counts](check.txt) · [Lean](Proof.lean) · [Verification log](verification.txt)

$$
K_2(11,3)=16.
$$

Here $K_2(n,R)$ is the least number of binary words of length $n$ whose closed Hamming balls of radius $R$ cover the binary cube. The centres are arbitrary. Linearity is not imposed.

The [published bounds table](https://leapsinbounds.org/constants/covering-code-2-11-3/) records the interval 15 to 16. The upper bound is due to [Graham and Sloane (1985)](https://doi.org/10.1109/TIT.1985.1057039). The construction in [Raval's proof archive](https://doi.org/10.5281/zenodo.22647766) is reproduced in the routine `witness`. For each of the 2,048 words it computes the minimum distance to those 16 centres. The maximum is three. The lower bound below is independent of [Raval’s earlier exclusions](https://github.com/ruturajr-raval/binary-covering-code-11-3).

A cover with fewer than fifteen centres could be enlarged to fifteen distinct centres. It therefore suffices to exclude a binary matrix with 15 distinct rows and 11 columns whose rows form a cover. The finite proof is implemented in [verify.cpp](verify.cpp).

## Distance profiles

Fix $q$ coordinates and a target word $u$ on those coordinates. Let $D_j(u)$ be the set of row indices at distance $j$ from $u$ in the projection. Write

$$
h=(a,b,c,d)=(|D_0|,|D_1|,|D_2|,|D_3|).
$$

Rows farther than three from $u$ cannot help cover any extension of $u$. On the remaining $m=11-q$ coordinates, the other rows must cover the entire cube with $a,b,c,d$ balls of respective radii $3,2,1,0$.

For a proposed next column, let $z=(i,j,k,l)$ count its ones in the four sets. Extending $u$ by zero and one gives the two profiles

$$
h_0=(a-i,b-j+i,c-k+j,d-l+k),\qquad
h_1=(i,j+a-i,k+b-j,l+c-k).
$$

The table $V_q$ retains necessary conditions for a profile of a cover. At $q=11$ it requires $a\le1$ and $a+b+c+d\ge1$. At smaller $q$ it requires the mixed covering tests below and at least one componentwise choice $0\le z\le h$ with $h_0,h_1\in V_{q+1}$. These conditions are necessary by backward induction. The search applies them to every projected target.

Each profile is packed as $a+16b+256c+4096d$. In this encoding the two successors are $h+15z$ and $16h-15z$ modulo $65536$, since each resulting digit lies between 0 and 15. The routine `profiles` uses the displayed component formulas. The search uses the packed version.

## Small mixed coverings

For the following triples $(m,a,b)$ the program computes the least number of uncovered vertices after placing $a$ radius-three balls, $b$ radius-two balls and at most $c$ radius-one balls.

| $m$ | $(a,b)$ | Values of $c$ tested |
|---:|:---|:---|
| 4 | $(0,0)$ | 0 through 7 |
| 5 | $(0,0),(0,1)$ | 0 through 7 |
| 6 | $(1,0),(0,1),(0,2),(0,3)$ | 0 through 6 |

This minimum cannot exceed $d$ for any feasible profile. Other entries use the trivial lower bound zero.

The routine `SmallCube::solve` translates the first large ball, if present, to zero. When there are two or three radius-two balls, their centres may be taken distinct. A repeated ball can be replaced without reducing the union. A coordinate permutation puts the second centre in the form $2^j-1$ for some $1\le j\le m$, and every possible third centre is tried.

The routine `visit` enumerates sets of radius-one centres in increasing order. A ball covering no new vertex can be omitted. A node with $n$ uncovered vertices and largest available gain $g$ can leave no fewer than $n-tg$ uncovered after $t$ further selections. A branch is discarded only if this estimate cannot improve any recorded minimum. Every vertex set here fits in a 64-bit mask.

## Symmetries and column order

Complementing any coordinate preserves the covering property. Each column can be uniquely oriented to have weight at most seven because there are fifteen rows. A column is a 15-bit mask with row zero in the low bit. All row permutations and all column permutations remain available.

Group $g\in\{0,1,2,3,4,5\}$ contains matrices of minimum column weight $g$. Group 6 contains those with all column weights at least six. For a pair of different column positions with masks $x,y$, weights $s,t$ and Hamming distance $r$, define the lexicographic key

$$
(\min(r,15-r),\min(s,t),\max(s,t),r).
$$

In groups below six, eligible pairs contain a column of minimum weight. In group 6 all pairs are eligible. Choose an eligible first pair of least key and put its lighter column first. The routine `key` represents this tuple by the respective place values $10000,1000,100,1$. A future column revealing a smaller eligible pair can be rejected. Testing only pairs with a previously placed minimum-weight column in the lower groups suffices for a necessary condition.

Among all such orders and row permutations, minimize the successive column keys lexicographically. At positions one through five the key is (weight, mask). At each later position first maximize the score defined below and then minimize (weight, mask) to break ties. This defines an order on the finite set of representations.

For a proposed extension to $q$ positions, its score is the sum over its $2^q$ target profiles of the number of 15-bit masks failing the two-successor test. For a profile $h$ the number of masks giving split $z$ is

$$
2^{15-a-b-c-d}\binom ai\binom bj\binom ck\binom dl.
$$

The last position uses score zero. This ordering accelerates the search. Only invariance matters for correctness. The score is unchanged under row permutations and permutations of the $q$ positions because these operations preserve the multiset of profiles.

## Canonical extensions

A prefix partitions the rows into ordered cells of equal projected words. In each cell, ones of the next column must precede zeros in increasing row index. Otherwise a permutation inside that cell decreases the column mask without changing earlier columns or the current score. Call this operation packing. A new column splits each cell into its one-part followed by its zero-part.

For prefixes of length three through six, `earlier` tries permutations of the selected columns. It packs them successively, retaining the chosen initial pair key and continuing along equal masks. A smaller column after the first two rejects the current prefix. At position six the score is identical for the two arrangements, since all six selected columns are being permuted. Every rejected prefix thus has an earlier representation of any completion. No comparison at a longer prefix uses this permutation test.

It remains to justify the propagated candidate lists. Initially every permitted weight is represented by its packed column. Given a prefix, represent each remaining column by its packed mask in the current cells. In a true completion every such mask passes all profile tests, since it can be appended after a row permutation fixing the prefix. It also satisfies the pair restriction. From position three onward the chosen mask must precede or tie the packed alternatives according to the current ordering. Otherwise one of those alternatives could be placed next to give an earlier representation.

After selecting $x$, a surviving alternative $y$ may distribute its ones inside each old cell in any way consistent with the new split. If the two parts have sizes $l,r$ and the old cell contains $s$ ones of $y$, the new left-hand number of ones ranges from $\max(0,s-r)$ to $\min(l,s)$. The routine `Refinement::expand` starts with all possible ones on the left and transfers them one by one to the right, retaining packed order in each part. It takes the Cartesian product over the split cells. Different original masks cannot produce the same refined mask because the old counts can be recovered by addition. Hence at most $2^{15}$ masks are stored. Identical columns at different positions are allowed.

These facts inductively preserve a least representation of any cover. The optional preliminary checks on a few target profiles during child construction use exactly the same necessary conditions as the full checks in that child. Reordering profiles to test frequent rejections earlier has no effect on feasibility or on the sum defining the score.

## Exhaustion and verification

The following counts are entries into the search procedure at depth $q$, summed over the seven groups. They include the empty starting node for each group. The implementation can discard a child before entering it if no further column passes preliminary tests. On selecting an eleventh column it would immediately report a surviving matrix and terminate with a failure status.

| Placed columns $q$ | Visits |
|---:|---:|
| 0 | 7 |
| 1 | 5 |
| 2 | 45 |
| 3 | 803 |
| 4 | 27,039 |
| 5 | 729,934 |
| 6 | 19,948,461 |
| 7 | 304,021,137 |
| 8 | 22,699,244 |
| 9 | 79 |
| 10 | 0 |
| 11 | 0 |

No complete representation survives. This excludes every fifteen-centre cover. The verified sixteen-centre construction gives equality.

The standalone search uses C++20 with assertions enabled. A single run requires no input files.

```sh
c++ -std=c++20 -O3 verify.cpp -o verify
./verify
```

The [parallel driver](verify.py) uses a C++20 compiler and Python 3.10 or later. It compiles the program in a temporary directory. The default uses up to four workers. An explicit worker count is optional.

```sh
python3 verify.py --jobs 7
```

The first five groups are each run as a single task. Groups 5 and 6 are split into 7 and 56 tasks respectively. At depth four, each task numbers the same deterministic sequence of prefixes from zero. It descends only on its designated residue class. All state used to construct the next depth-four prefix belongs to the enumeration through depth four and is independent of visits to deeper nodes. The driver checks that every residue has been processed exactly once. It takes the common counts through depth four once per group and sums deeper counts. Each row of the [recorded output](check.txt) gives the group followed by its twelve counts for depths zero through eleven.

## Formal verification

The [Lean proof](Proof.lean) checks that the construction consists of sixteen distinct eleven-bit words and covers every input within three steps. It proves the packed extension formulas for all admissible counts. The exhaustive exclusion uses the C++ program. The [Python verifier](verify.py) also constructs the sixteen-word code from four generators and computes the full distance distribution independently.

Run [bash verify.sh](verify.sh) with Python 3.10 or later, a C++20 compiler and Elan. The replay compares all seven count vectors with the stored record and checks the Lean theorems. The environment variable JOBS selects the number of workers.
