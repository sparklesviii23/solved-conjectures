# 574 · OEIS A399102 - Klein bottle hard squares on a 17 × 17 grid

**Status** · Proved by exact modular enumeration

[Paper (PDF)](paper.pdf) · [LaTeX source](paper.tex) · [Exact integer](count.txt) · [Primary residues](residues.txt) · [Independent residues](independent.txt) · [Lean](Proof.lean) · [Verification log](verification.txt)

The number of independent vertex sets on the labeled $17\times17$ Klein bottle grid, including the empty set, is

    1396877059750378934795234899387255758480845662866657

The left and right sides are joined with a reversal, while the top and bottom are joined without a reversal. In coordinates starting at zero, add the edges $(r,0)\sim(16-r,16)$ and $(0,c)\sim(16,c)$ to the usual side adjacencies. The resulting grid has Klein bottle boundary conditions. An independent set occupies no two adjacent vertices. The empty set is included, and all sites are labeled.

## Prior data

This is term 17 of [OEIS A399102, Andrew Howroyd](https://github.com/oeis/oeisdata/blob/68e507827919acaee9083f6f70bef6baa912ae51/seq/A399/A399102.seq). The [square table](https://oeis.org/A399102/b399102.txt) reaches side 16. The [rectangular table A399101](https://oeis.org/A399101/b399101.txt) also reaches square side 16. Its last entry is 496. The diagonal entry at side 17 has index 545.

## Two transfers

### Paired rows

For side $n$, write rows $r,n-1-r$ consecutively as $a,b$, both read left to right. The two horizontal seam edges of this pair join the end of each word to the start of the other. The concatenation is therefore an independent set on a cycle of length $2n$. The top and bottom are adjacent at matching columns, so the initial weight of $(a,b)$ is one if $a\cap b=\varnothing$ and zero otherwise.

Between successive pairs the only edges join corresponding positions. Transfer by summing weights of all previous words disjoint from the new one. Each placement has a unique previous sequence of pairs, so this counts all legal prefixes once. For $n=17$, seven transfers reach the eighth pair. The central row forms a cycle of length 17 and must avoid $a\cup b$. Initialize an array by the indicator of legal cyclic words. For each bit, add the entry with this bit deleted to every entry containing it. After processing a set of bits the sum allows arbitrary deletions of those bits. The final value at the complement of $a\cup b$ counts the possible central rows. Multiply by the pair weight and sum. On an even board the last two rows instead require $a\cap b=\varnothing$.

### Disjointness without a dense matrix

Write $T_w$ for the disjointness matrix on length-$w$ words with no consecutive ones. To use it on a cycle, set entries having both endpoints occupied to zero before and after the product. Order path words by prefixes $0,10$. Let $E$ pad a vector for width $w-2$ by zeros into the initial segment for width $w-1$, and put $P=E^{\mathsf T}$. Two leading ones conflict. With just one leading one, dropping that bit leaves a suffix starting with zero. Thus

$$
 T_w=\begin{pmatrix}T_{w-1}&T_{w-1}E\\ PT_{w-1}&0\end{pmatrix},
 \qquad PT_{w-1}E=T_{w-2}.
$$

The [primary program](fold.cpp) evaluates $u=T_{w-1}(a+Eb)$ and returns $(u,Pu-T_{w-2}b)$. Start with $T_0=1$ and $T_1(a,b)=(a+b,a)$.

### Twisted trace

Read single columns instead. Let $B$ denote disjointness on cyclic words of length $n$, and let $J$ reverse a word. The first column $s$ has to meet the last column through $Js$. Hence the count is $\sum_s(B^n)_{Js,s}$, with $n-1$ ordinary steps and one closing step. For a cyclic shift $Q$, the matrix commutes with $Q$ and $JQ^{-k}=Q^kJ$. The term for $Q^{-k}s$ equals $(B^n)_{Q^{2k}Js,s}$. Compute one column per orbit and sum these entries for one complete orbit of $s$, retaining every multiplicity.

The [independent recursion](independent.cpp) computes $u=T_{w-1}a$ and $v=T_{w-2}b$ separately. It returns $(u+(v,P'v),Pu)$, where $P'$ selects the initial width-$(w-3)$ block. Indeed $T_{w-1}Eb$ has these two blocks by the same prefix split. At $w=2$ the second block is a second copy of $v$.

## Exactness and verification

A path of width $w$ has $f_w=f_{w-1}+f_{w-2}$ legal words by the two prefixes, with $f_0=1,f_1=2$. Thus $f_{17}=4181$. Deleting all constraints except horizontal path edges bounds the count by $4181^{17}$. The bound has 205 bits. The two modulus products have 244 and 240 bits respectively.

The [Python checker](verify.py) verifies pairwise coprimality across both lists. For either list of pairs $(p_j,a_j)$, let $D=\prod_j p_j$ and $D_j=D/p_j$. The canonical residue is

$$
  \left(\sum_j a_j D_j (D_j^{-1}\bmod p_j)\right)\bmod D .
$$

At each modulus only the matching summand contributes. Two solutions differ by a multiple of $D$. Each product exceeds the bound, so the two reconstructions independently determine the integer above.

Every modulus is below $2^{62}$, so the sum of two reduced residues fits in unsigned 64-bit arithmetic. The subset sums for the middle row are at most 4,181. The final accumulation has fewer than $2^{24}$ terms, each below $2^{62}\cdot4181$, and fits in 128 unsigned bits. A [separate run](check.txt) of the independent program with unsigned wraparound gives $15525079015590743265$ modulo $2^{64}$.

The [Lean file](Proof.lean) proves the equivalence of a legal doubled cycle with two legal paths and the two seam tests. It also proves uniqueness from each residue list and the stated bound. The least common multiple of the moduli divides both truncated differences of any two solutions. Since it exceeds the bound, both differences vanish. The counting argument is given above and the transfers are checked by execution.

The [replay](verify.sh) checks direct enumeration through side four. On [earlier sides](previous.txt) 2 through 16, the primary program checks the first modulus and the independent program checks modulo $2^{64}$. Both recompute their complete tables for side 17.

Run [bash verify.sh](verify.sh) with Elan, Python 3.9 or later and a C++17 compiler supporting unsigned 128-bit integers. CXX selects the compiler. For a quick check, run `python3 -I verify.py` to reconstruct the count from the saved residues. Run `python3 -I verify.py --full` to repeat the computations without Lean.
