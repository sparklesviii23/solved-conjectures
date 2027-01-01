# 593 · OEIS A206477 - Butler’s 3-sum-rich circular permutations

**Status** · Proved by exact enumeration

[Paper (PDF)](paper.pdf) · [LaTeX source](paper.tex) · [Counts](breakdown.txt) · [Lean](Proof.lean) · [Verification log](verification.txt)

Place $1,\ldots,n$ once each around a circle. Require all $n$ sums of three consecutive entries, including those crossing the origin, to be distinct. Up to rotation and reflection there are exactly $107\,052\,558$ such placements at $n=14$ and $1\,088\,260\,443$ at $n=15$.

## Prior data

The [OEIS A206477 table](https://oeis.org/A206477/b206477.txt) ends at $n=13$. The [archived entry](https://github.com/oeis/oeisdata/blob/68e507827919acaee9083f6f70bef6baa912ae51/seq/A206/A206477.seq) gives the definition and the terms submitted to the On-Line Encyclopedia of Integer Sequences. Steve Butler’s [Backwards addition](https://www.gathering4gardner.org/g4g10gift/math/Butler_Steve-Backwards_Addition.pdf) defines sum-rich circular permutations and tabulates the width-three case through order 11 on page 1. Gregory Morse’s [general search](https://github.com/archmageirvine/joeis/blob/032bf2d3376e3f9db11cfb3799781acc36f4a76e/src/irvine/oeis/CircularDistinctWindowSumPermutations.java) implements several window widths in jOEIS. The values below count individual circles with the stated dihedral convention.

| $n$ | Dihedral classes | Labeled words |
| ---: | ---: | ---: |
| 11 | 147,472 | 3,244,384 |
| 12 | 1,284,653 | 30,831,672 |
| 13 | 11,006,509 | 286,169,234 |
| 14 | 107,052,558 | 2,997,471,624 |
| 15 | 1,088,260,443 | 32,647,813,290 |

## A canonical representative

Every orbit has a unique word starting at 1 with second entry smaller than last entry. Indeed, the starting label occurs once and its two neighbors are distinct. All $2n$ choices of starting position and direction produce different words. Reading a circle backwards permutes the triple sums, so this normalization preserves the condition. Partition the representatives by the smaller neighbor of 1, which ranges from 2 through $n-1$.

## Joining paths

In the [path calculation](join.cpp), choose a label $v\ne1$ as a second endpoint. The first path goes from 1 to $v$ with six interior labels. The other path has the same endpoints and uses all remaining labels. For each allocation, enumerate every linear order of each interior set. A path $a_0,\ldots,a_m$ supplies its first neighbor, its last neighbor and the set

$$
S(a)=\{a_{j-1}+a_j+a_{j+1}:1\le j<m\}.
$$

Discard a path if this set has fewer than $m-1$ elements. For a pair of surviving paths $a,b$ with lengths $m,\ell$, require disjoint sets. The only triple centers still untested are 1 and $v$. Their sums

$$
1+a_1+b_1,\qquad v+a_{m-1}+b_{\ell-1}
$$

must differ and avoid both sets. These tests are necessary and sufficient since every label is now the center of exactly one tested triple.

At order 14 the vertex opposite 1 is unique. Both paths have length seven. Comparing the two interior-set masks keeps one of their two orders. At order 15 the first path has length seven and the second has length eight. Requiring $a_1<b_1$ chooses the direction to follow for seven steps from 1, fixing $v$ uniquely. In both cases each accepted pair determines one orbit and the construction from that orbit is unique.

## Separate prefix count

The [word enumeration](count.cpp) appends each unused label and records the sum of the newly completed triple. A repeated sum remains repeated under every extension. At a full word the two wraparound sums are checked against each other and all earlier sums, and the neighbor order is enforced. The [checker](verify.py) recovers Butler’s table from 4 through 13 as extended in OEIS and compares all twelve and thirteen neighbor counts of the last two rows. All triple sums are at most $15+14+13=42$, so a single 64-bit mask suffices. The count of rooted words is bounded by $14!<2^{63}$.

The [Lean file](Proof.lean) checks freeness of the dihedral action using the images of two positions, the sums of both neighbor profiles and the corresponding labeled counts. The enumeration programs are checked by execution. Run [bash verify.sh](verify.sh) with Python 3.10 or later, a C++17 compiler such as Clang or GCC and the pinned Lean toolchain. The replay compares the computed [counts](breakdown.txt), runs the independent checks and compiles the formal proofs.
