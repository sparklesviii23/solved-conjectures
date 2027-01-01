# 562 · OEIS A068253 - Miura-ori on a 25 × 25 face grid

**Status** · Proved by exact modular enumeration

[Paper (PDF)](paper.pdf) · [LaTeX source](paper.tex) · [Exact integer](count.txt) · [Residues](fold.txt) · [Lean](Proof.lean) · [Verification log](verification.txt)

The number of locally flat-foldable mountain–valley assignments of the Miura-ori crease pattern with 25 × 25 faces in fixed positions is

    14652458200758939228055239744737982156944258184223353430620768390307883806150651143561258668136526396204767241575041907380

Every face has a fixed position. The local rule requires flat-foldability at each vertex. Global layer ordering is outside the definition.

## Prior data

[Ginepro and Hull, Theorem 4](https://cs.uwaterloo.ca/journals/JIS/VOL17/Hull/hull.pdf#page=11), *Counting Miura-ori Foldings*, Journal of Integer Sequences 17 (2014), Article 14.10.8, identify the assignments with proper three-colorings of the face grid with one corner fixed. This is [A068253, R. H. Hardin](https://github.com/oeis/oeisdata/blob/68e507827919acaee9083f6f70bef6baa912ae51/seq/A068/A068253.seq), term 25. The [square table](https://oeis.org/A068253/b068253.txt) reaches side 24. The [rectangular table](https://oeis.org/A078099/b078099.txt) reaches entry 1,128. Its 25 × 25 entry has index 1,201.

## Transfer on signed differences

Use colors modulo three with the top left color fixed to zero. Each edge difference has a unique representative in $\{-1,1\}$. Write $x_i,y_i$ for horizontal differences in consecutive rows, and $h_i$ for downward differences between them. The constraints are

$$
 x_i+h_{i+1}=h_i+y_i,\qquad 0\le i<24.
$$

They hold in the integers since $-2,0,2$ are distinct modulo three. Given the top row and $h_0$, the lower row is reconstructed along its horizontal edges. The equations guarantee all remaining vertical differences.

Let $T_{y,x}$ count compatible vertical strings. The first row has one choice for each horizontal word. The count is $\mathbf1^{\mathsf T}T^{24}\mathbf1$. With bits encoding signs, the input pair $(h_i,x_i)$ and output pair $(h_{i+1},y_i)$ have equal signed differences. Unequal pairs are unchanged. Either equal pair permits both equal outputs. Thus the entries for $00,01,10,11$ change by

$$
 (a,b,c,d)\longmapsto(a+d,b,c,a+d).
$$

[direct.cpp](direct.cpp) starts both vertical channels at the input vector, updates each position and sums the two channels at the end. Each intermediate word comprises an output prefix and the unprocessed input suffix.

Exchanging the two rows and negating the vertical signs shows $T$ is symmetric. The answer equals the sum of squares of $T^{12}\mathbf1$. Complementing all signs preserves the initial weights and the update, so the two channels are reversals of one another. [fold.cpp](fold.cpp) retains only the zero channel. At position $i$, words having bit $i$ zero pair with their complements on every other bit. Both receive the pair sum. Adding the reversed vector at the end restores the full output.

## Exactness and verification

A spanning tree rooted at the fixed corner gives an upper bound $2^{624}$ since each remaining vertex has at most two colors after its parent. The 21 moduli in [fold.txt](fold.txt) have a 651-bit product. The ten in [direct.txt](direct.txt) have a 630-bit product. The [Python checker](verify.py) checks pairwise coprimality across both lists and reconstructs the integer from each list separately. The moduli are below $2^{31}$ and $2^{63}$ respectively. Pairwise sums fit in the corresponding unsigned word before reduction, and the sum of squares is below $2^{86}$.

The [Lean proof](Proof.lean) checks that the count lies in the bound and has the displayed residues. The least common multiple of either list exceeds the bound and divides both truncated differences of any two solutions. This proves uniqueness under each set of hypotheses.

Run [bash verify.sh](verify.sh) with Elan, Python 3.9 or later and a C++17 compiler supporting unsigned 128-bit integers. The replay enumerates colorings directly through side four, compares [sides 1 through 24](previous.txt) modulo each program's first modulus, reproduces both residue tables and compiles the Lean file. The largest pair of vectors uses 256 MiB. CXX selects the compiler.

For a quick check, run `python3 -I verify.py` to reconstruct the count from the saved residues. Run `python3 -I verify.py --full` to repeat the computations without Lean.
