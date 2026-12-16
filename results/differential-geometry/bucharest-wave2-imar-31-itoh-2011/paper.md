# Orientable cut locus structures are fewer than non-orientable ones: an answer to Question 5.9 of Itoh and Vîlcu

**Pomirleanu Vlad-Andrei** · George Emil Palade University of Medicine, Pharmacy, Science, and Technology of Târgu Mureș · December 2026

PDF: [`paper.pdf`](paper.pdf) · source: [`paper.tex`](paper.tex)

## Abstract

Itoh and Vîlcu observed that on every graph they studied there are fewer orientable cut locus (CL) structures than non-orientable ones, and asked whether this is always true. We prove that it is, for every graph whose cyclic part is not a point. The proof uses a toggle lemma for orientable strips and a double count. For $`3`$-edge-connected graphs it gives $`N(G)\ge m'\,O(G)`$, where $`m'`$ is the number of non-bridge edges. We also note that Lemma 5.1 of the source fails for non-orientable CL-structures; the source uses it only in the orientable case.

## Definitions

We follow . Let $`G`$ be a finite connected graph with cyclic part $`G_{cp}`$ and first Betti number $`q`$. A *patch* on $`G`$ is a ribbon surface: a disc for each vertex, drawn in the plane (this fixes a cyclic order of the edges at each vertex), and a band for each edge, either untwisted or *switched* (with a half twist). Switching a bridge does not change the patch, so a patch is given by the set $`s\subseteq E'`$ of switched edges, where $`E'`$ is the set of non-bridge edges . A *CL-structure* (or strip) is a patch with exactly one boundary component. The surface of a patch is orientable if and only if every cycle of $`G`$ contains an even number of switched edges. Let $`O(G)`$ and $`N(G)`$ be the numbers of orientable and non-orientable CL-structures.

<div id="lem:toggle" class="lemma">

**Lemma 1** (Toggle lemma). *Let $`C`$ be an orientable CL-structure and $`e`$ any edge. Then the patch obtained from $`C`$ by switching or un-switching $`e`$ is again a CL-structure. If $`e`$ is not a bridge, the new CL-structure is non-orientable.*

</div>

<div class="proof">

*Proof.* Let $`\Sigma`$ be the surface of $`C`$, $`B`$ the band of $`e`$, and $`\Sigma_0=\overline{\Sigma\setminus B}`$. The band is attached to $`\Sigma_0`$ along two arcs $`I,J`$ of $`\partial\Sigma_0`$. For a band attached to a surface along two boundary arcs: (a) if $`I`$ and $`J`$ lie on different boundary circles, the number of circles decreases by one, for either twist; (b) if $`I`$ and $`J`$ lie on the same circle, the number increases by one if the attachment is orientation-compatible, and is unchanged otherwise. $`\Sigma_0`$ is orientable. If $`I,J`$ were on the same circle, then, because $`\Sigma`$ is orientable, case (b) would be orientation-compatible and $`\Sigma`$ would have at least two boundary circles. So $`I,J`$ lie on different circles, and by (a) the band with the other twist gives again one boundary circle. If $`e`$ is not a bridge, it lies on a cycle, whose number of switched edges changes parity. ◻

</div>

## Result

<div class="conjecture">

**Conjecture 2** (\[1, Question 5.9\]). Is the number of orientable CL-structures on $`G`$ always less than the number of non-orientable ones?

</div>

<div class="theorem">

**Theorem 3**. *If $`q\ge1`$, then $`O(G)<N(G)`$.*

</div>

<div class="proof">

*Proof.* Let $`m'=|E'|`$ and let $`Z`$ be the cycle space of $`G`$ over $`\mathbb F_2`$, viewed in $`\mathbb F_2^{E'}`$. For $`e_1,e_2\in E'`$ write $`e_1\sim e_2`$ if every cycle contains both or neither; this is an equivalence relation. Let $`k`$ be the size of the largest class.

Define $`\Psi:\{\text{orientable strips}\}\times E'\to\{\text{non-orientable strips}\}`$ by $`\Psi(\sigma,e)=\sigma\triangle\{e\}`$. By Lemma <a href="#lem:toggle" data-reference-type="ref" data-reference="lem:toggle">1</a> the map is well defined. Let $`\tau`$ be a non-orientable strip. Its preimages are the pairs $`(\tau\triangle\{e\},e)`$ with $`\tau\triangle\{e\}`$ orientable, that is, with $`\tau\triangle\{e\}`$ orthogonal to $`Z`$. For two such $`e_1,e_2`$, the set $`\{e_1,e_2\}`$ is orthogonal to $`Z`$, so $`e_1\sim e_2`$. Hence $`|\Psi^{-1}(\tau)|\le k`$ and
``` math
\begin{equation}
\label{eq:dc}
O(G)\,m'\le k\,N(G).
\end{equation}
```
If $`q`$ is odd, then $`O(G)=0`$: an orientable surface with one boundary circle has odd Euler characteristic $`1-2g`$, while a strip on $`G`$ has Euler characteristic $`1-q`$. Since every graph has at least one strip \[1, Theorem 3.3\], $`N(G)\ge1>0=O(G)`$. Let $`q\ge2`$. If $`k=m'`$, every two edges of $`E'`$ are equivalent, so every cycle equals $`E'`$, and $`\dim Z\le1`$, a contradiction. So $`k<m'`$, and if $`O(G)\ge1`$, <a href="#eq:dc" data-reference-type="eqref" data-reference="eq:dc">[eq:dc]</a> gives $`N(G)\ge O(G)m'/k>O(G)`$. If $`O(G)=0`$, again $`N(G)\ge1`$. ◻

</div>

For $`q=0`$ the only CL-structure is the disc, so $`O=1>N=0`$; this trivial case is the only exception. If $`G`$ is $`3`$-edge-connected, every class has one element ($`k=1`$), and $`N(G)\ge m'O(G)`$.

## A remark on Lemma 5.1 of the source

Lemma 5.1 of \[1\] states that switching a non-switched edge of any CL-structure gives a CL-structure. This fails for non-orientable structures. On $`K_4`$ with its planar frame and edges ordered $`01,12,20,03,13,23`$, the strip $`s=(0,0,1,0,1,1)`$ is non-orientable, and switching the edge $`01`$ gives a patch with two boundary components. The script `code/lemma51_cex.py` finds $`36`$ such pairs on $`K_4`$. The source uses the lemma only for orientable structures, where Lemma <a href="#lem:toggle" data-reference-type="ref" data-reference="lem:toggle">1</a> proves it.

## Computation

The script `code/check_ON.py` computes boundary components by face tracing (`code/ribbon.py`) and checks the toggle lemma and $`O<N`$ on random multigraphs; there are no violations. The theta graph reproduces the strips described in \[1\].

## References

\[1\]  
J.-I. Itoh and C. Vîlcu, *On the number of cut locus structures on graphs*, arXiv:1103.1764.
