# The number of distinct parts in $`\mathrm{Im}B_2(n)`$

**Pomirleanu Vlad-Andrei** · George Emil Palade University of Medicine, Pharmacy, Science, and Technology of Târgu Mureș · December 2026

PDF: [`paper.pdf`](paper.pdf) · source: [`paper.tex`](paper.tex)

## Abstract

Ballantine, Beck, Merca and Sagan conjectured that $`\chi(\mathrm{Im}B_2(n))`$, the number of distinct parts that occur in the images under $`\mathrm{pre}_2`$ of the binary partitions of $`n`$, equals the OEIS sequence A126236, the maximum codeword length of a Huffman code for weights $`1,2,\dots,n`$. We prove $`\chi(\mathrm{Im}B_2(n))=\lfloor\log_2 n\rfloor+\lfloor\log_2(2n/3)\rfloor`$ for $`n\ge2`$, and we prove that A126236$`(n)`$ is given by the same expression, which is Hickerson’s 2006 conjecture on the OEIS, for every tie-breaking rule of the Huffman algorithm. Hence the conjecture holds for all $`n\ge2`$; for $`n\le1`$ the sequence A126236 is not defined. The Huffman proof has two phases: a pairing phase on the original weights, after which every merged weight is a multiple of $`3`$ with an explicit height, and a first-in-first-out phase on a strictly increasing list whose maximum is below the sum of its two smallest entries.

## Statement

For a partition $`\lambda=(\lambda_1,\dots,\lambda_\ell)`$ with $`\ell\ge2`$, $`\mathrm{pre}_2(\lambda)`$ is the partition with parts $`\lambda_i\lambda_j`$, $`1\le i<j\le\ell`$ \[1\]. $`B_2(n)`$ is the set of binary partitions of $`n`$ (all parts powers of $`2`$) of length at least $`2`$, $`\mathrm{Im}B_2(n)=\mathrm{pre}_2(B_2(n))`$, and $`\chi(S)`$ is the number of distinct integers that occur as a part of some partition in $`S`$.

<div class="conjecture">

**Conjecture 1** (\[1, Conjecture 19, second line\]). For $`n\ge0`$, $`\chi(\mathrm{Im}B_2(n))=\mathrm{A126236}(n)`$.

</div>

## The value of $`\chi`$

<div class="theorem">

**Theorem 2**. *For $`n\ge2`$, let $`L=\lfloor\log_2n\rfloor`$. Then
``` math
\chi(\mathrm{Im}B_2(n))=\begin{cases}2L,& n\ge3\cdot2^{L-1},\\ 2L-1,& n<3\cdot2^{L-1},\end{cases}
\qquad\text{that is}\qquad
\chi(\mathrm{Im}B_2(n))=\lfloor\log_2n\rfloor+\lfloor\log_2(2n/3)\rfloor .
```
For $`n\le1`$, $`\chi(\mathrm{Im}B_2(n))=0`$.*

</div>

<div class="proof">

*Proof.* Every part of a partition in $`\mathrm{Im}B_2(n)`$ is $`2^a2^b=2^{a+b}`$, where $`2^a`$ and $`2^b`$ are two parts (at different positions) of a binary partition of $`n`$; hence $`2^a+2^b\le n`$. Conversely, if $`a\le b`$ and $`2^a+2^b\le n`$, the binary partition $`(2^b,2^a,1,\dots,1)`$ of $`n`$ has length at least $`2`$ and its image contains $`2^{a+b}`$. So the set of parts is $`\{2^s:s\in T\}`$ with $`T=\{a+b: 0\le a\le b,\ 2^a+2^b\le n\}`$.

$`T`$ is an interval $`\{0,1,\dots,s_{\max}\}`$: if $`a+b\in T`$ with $`a+b\ge1`$, then lowering $`b`$ (when $`a=0`$) or $`a`$ (when $`a\ge1`$) by $`1`$ keeps $`a\le b`$ (in the first case $`b\ge1`$) and keeps $`2^a+2^b\le n`$; and $`0\in T`$ because $`n\ge2`$. Thus $`\chi=s_{\max}+1`$.

We compute $`s_{\max}`$. Since $`2^b<n<2^{L+1}`$, we have $`b\le L`$. If $`b=L`$, then $`2^a\le n-2^L<2^L`$, which is possible only if $`n>2^L`$, and then the largest $`a`$ is $`\lfloor\log_2(n-2^L)\rfloor`$; this equals $`L-1`$ if $`n\ge3\cdot2^{L-1}`$ and is at most $`L-2`$ otherwise. If $`b=L-1`$ (here $`L\ge1`$), then $`a=L-1`$ is allowed since $`2^{L-1}+2^{L-1}=2^L\le n`$, which gives $`2L-2`$. If $`b\le L-2`$, then $`a+b\le2L-4`$. So $`s_{\max}=2L-1`$ if $`n\ge3\cdot2^{L-1}`$, and $`s_{\max}=2L-2`$ otherwise.

Finally, $`2^{L-1}\le 2n/3<2^{L+1}`$, and $`2n/3\ge2^L`$ if and only if $`n\ge3\cdot2^{L-1}`$; so $`\lfloor\log_2(2n/3)\rfloor`$ is $`L`$ or $`L-1`$ in the two cases. For $`n\le1`$ there is no partition of length at least $`2`$. ◻

</div>

## Hickerson’s formula for A126236

Run the Huffman algorithm on leaves of weights $`1,\dots,n`$, $`n\ge2`$: repeatedly replace the two smallest weights $`x\le y`$ by a node of weight $`x+y`$ whose height is $`1+\max`$ of the two heights (leaves have height $`0`$). A126236$`(n)`$ is the height of the final tree.

<div class="theorem">

**Theorem 3**. *For every $`n\ge2`$ and every tie-breaking rule, the Huffman tree for weights $`1,\dots,n`$ has height $`\lfloor\log_2n\rfloor+\lfloor\log_2(2n/3)\rfloor`$.*

</div>

<div class="lemma">

**Lemma 4** (pairing phase). *Write $`\nu(m)`$ for the $`2`$-adic valuation. For $`j\ge0`$, suppose that the current multiset consists of the leaves $`3j+1,\dots,n`$ and the merged nodes of weights $`3(j+1),\dots,3(2j)`$, the node of weight $`3m`$ having height $`1+\nu(m)`$. If $`3j+3\le n`$, the next two merges are forced (independently of ties): $`(3j+1)+(3j+2)\to3(2j+1)`$ with height $`1`$, and the leaf $`3j+3`$ with the node $`3(j+1)`$, giving $`3(2j+2)`$ with height $`2+\nu(j+1)=1+\nu(2j+2)`$. Afterwards the hypothesis holds for $`j+1`$.*

</div>

<div class="proof">

*Proof.* All merged weights are $`\ge3j+3>3j+2`$, so the two smallest are the leaves $`3j+1<3j+2`$. Next the smallest weights are the leaf $`3j+3`$ and the node $`3(j+1)`$, both equal to $`3j+3`$, while every other weight is at least $`\min(3j+4,3j+6)>3j+3`$; so these two are merged whatever the tie rule. The valuation identity is $`\nu(2j+2)=1+\nu(j+1)`$. ◻

</div>

Starting from $`j=0`$ and writing $`n=3J+r`$, $`r\in\{0,1,2\}`$, the lemma applies for $`j=0,\dots,J-1`$. Then:

- $`r=0`$: the list is the nodes $`3m`$, $`m=J+1,\dots,2J`$ ($`k=J`$ items).

- $`r=2`$: the leaves $`3J+1<3J+2`$ are merged (both below $`3J+3`$) into $`3(2J+1)`$ of height $`1`$; the list is $`3m`$, $`m=J+1,\dots,2J+1`$ ($`k=J+1`$).

- $`r=1`$: the leaf $`3J+1`$ and the node $`3(J+1)`$ are the two smallest (the next is $`3(J+2)`$); they give $`X=6J+4`$ of height $`2+\nu(J+1)`$; the list is $`3m`$, $`m=J+2,\dots,2J`$, followed by $`X`$ ($`k=J`$ items).

In each case the list is strictly increasing and its maximum is smaller than the sum of its two smallest entries ($`6J<6J+9`$, $`6J+3<6J+9`$, $`6J+4<6J+15`$).

<div class="lemma">

**Lemma 5** (FIFO phase). *Let $`w_1<\dots<w_k`$ with $`w_k<w_1+w_2`$. Then the Huffman algorithm merges $`w_1,w_2`$, and the new list $`w_3<\dots<w_k<w_1+w_2`$ satisfies the same hypothesis. Consequently the algorithm is first-in-first-out pairing, no ties occur, and with $`a=\lfloor\log_2k\rfloor`$ the item in position $`i`$ ($`0\le i<k`$) ends at depth $`a+1`$ if $`i<2(k-2^a)`$ and at depth $`a`$ otherwise.*

</div>

<div class="proof">

*Proof.* $`w_1+w_2>w_k`$ places the new weight last; the new two smallest are $`w_3,w_4`$ (or $`w_3`$ and $`w_1+w_2`$), with sum $`>2w_2>w_1+w_2`$. After $`k-2^a`$ merges the first $`2(k-2^a)`$ items have been paired and the queue holds $`2^a`$ items; FIFO pairing of $`2^a`$ items builds a perfect binary tree of depth $`a`$. ◻

</div>

<div class="proof">

*Proof of the theorem.* The height is $`\max_i(\text{depth}_i+h_i)`$ over the final list, where $`h_i`$ is the height of item $`i`$. Let $`a=\lfloor\log_2k\rfloor`$.

*Case $`r=0`$* ($`k=J`$, $`2^a\le J<2^{a+1}`$). The unique $`m\in(J,2J]`$ with $`\nu(m)=a+1`$ is $`m^*=2^{a+1}`$, at position $`i^*=2^{a+1}-J-1`$; all other items have $`h\le a+1`$ and depth $`\le a+1`$. $`i^*<2(J-2^a)`$ iff $`3J\ge2^{a+2}`$. So the height is $`2a+3`$ if $`3J\ge2^{a+2}`$ and $`2a+2`$ otherwise. On the other side $`\lfloor\log_2(2J)\rfloor=a+1`$ and $`\lfloor\log_2(3J)\rfloor=a+2`$ iff $`3J\ge2^{a+2}`$ (else $`a+1`$).

*Case $`r=2`$* ($`k=J+1`$). If $`J+1=2^a`$, all depths equal $`a`$, the maximal $`\nu`$ on $`[J+1,2J+1]`$ is $`a`$ (at $`m=2^a`$), the height is $`2a+1`$, and $`n=3\cdot2^a-1`$ gives $`\lfloor\log_2n\rfloor+\lfloor\log_2(2n/3)\rfloor=(a+1)+a`$. Otherwise $`2^a\le J<2^{a+1}-1`$, $`m^*=2^{a+1}`$ sits at $`i^*=2^{a+1}-J-1`$, deep iff $`3J+3>2^{a+2}`$; the height is $`2a+3`$ or $`2a+2`$ accordingly, while $`\lfloor\log_2(2J+4/3)\rfloor=a+1`$ and $`\lfloor\log_2(3J+2)\rfloor=a+2`$ iff $`3J+3>2^{a+2}`$.

*Case $`r=1`$* ($`k=J`$, $`2^a\le J<2^{a+1}`$). $`X`$ is last and $`J-1\ge2(J-2^a)`$, so $`X`$ has depth $`a`$ and contributes $`a+2+\nu(J+1)`$. If $`J+1=2^{a+1}`$ this is $`2a+3`$, the other items give at most $`2a+2`$, and $`n=3\cdot2^{a+1}-2`$ gives $`(a+2)+(a+1)`$. Otherwise $`\nu(J+1)\le a-1`$, so $`X`$ contributes at most $`2a+1`$; $`m^*=2^{a+1}\in[J+2,2J]`$ sits at $`i^*=2^{a+1}-J-2`$, deep iff $`3J+2>2^{a+2}`$, giving $`2a+3`$ or $`2a+2`$; and $`\lfloor\log_2(2J+2/3)\rfloor=a+1`$, $`\lfloor\log_2(3J+1)\rfloor=a+2`$ iff $`3J+2>2^{a+2}`$.

In all cases the height equals $`\lfloor\log_2n\rfloor+\lfloor\log_2(2n/3)\rfloor`$ (for $`n=2,3,4`$ the lists have one item and the same computation applies). ◻

</div>

`code/huffman_proof_check.py` runs the Huffman algorithm with four tie rules for $`2\le n\le2000`$, evaluates the two-phase recipe of the proof for $`2\le n\le20000`$, and checks that no ambiguous tie occurs; all agree with the formula. `code/check.py` computes $`\chi(\mathrm{Im}B_2(n))`$ by enumeration.

#### Status.

The conjecture holds for all $`n\ge2`$. For $`n=0,1`$ the right side is not defined. A proof of Hickerson’s formula was also announced by K. Szewczyk \[2\]; the argument here is independent and self-contained.

## References

\[1\]  
C. Ballantine, G. Beck, M. Merca, B. E. Sagan, Elementary symmetric partitions, arXiv:2409.11268.

\[2\]  
K. Szewczyk, Settling a 2006 conjecture on Huffman codes, blog post (2026), linked from OEIS A126236.
