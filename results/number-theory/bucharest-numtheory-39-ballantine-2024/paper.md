# Odd versus distinct parts in elementary symmetric partitions: a proof for $`j=2`$

**Pomirleanu Vlad-Andrei** · George Emil Palade University of Medicine, Pharmacy, Science, and Technology of Târgu Mureș · December 2026

PDF: [`paper.pdf`](paper.pdf) · source: [`paper.tex`](paper.tex)

## Abstract

Ballantine, Beck and Merca conjectured that among the partitions in $`\mathrm{pre}_j(P(n))`$, those with odd parts are at least as many as those with distinct parts, for $`j=2`$ and all $`n`$, and for $`j=3`$ and $`n\ge21`$. We prove the case $`j=2`$ using Li’s injectivity theorem and Euler’s theorem. For $`j=3`$ we confirm the inequality for $`21\le n\le46`$.

## Statement

For a partition $`\lambda`$ with at least $`j`$ parts, $`\mathrm{pre}_j(\lambda)`$ has as parts the products of the $`j`$-element index subsets of the parts of $`\lambda`$; $`o_j(n)`$ and $`d_j(n)`$ are the numbers of partitions with odd, respectively distinct, parts in the set $`\mathrm{pre}_j(P(n))`$ \[1\].

<div class="conjecture">

**Conjecture 1** (\[1, Conjecture 1\]). (i) $`o_2(n)\ge d_2(n)`$ for $`n\ge0`$; (ii) $`o_3(n)\ge d_3(n)`$ for $`n\ge21`$.

</div>

## The case $`j=2`$

<div class="theorem">

**Theorem 2**. *$`o_2(n)\ge d_2(n)`$ for all $`n\ge0`$.*

</div>

<div class="proof">

*Proof.* For $`n=0`$ both are $`0`$. Let $`n\ge1`$ and let $`q(n)`$ be the number of partitions of $`n`$ into distinct parts. By Li’s theorem \[2\], $`\mathrm{pre}_2`$ is injective on partitions of $`n`$ with at least two parts, so $`o_2(n)`$ and $`d_2(n)`$ count partitions $`\lambda`$ of $`n`$ with $`\ell(\lambda)\ge2`$. A product of two integers is odd if and only if both are odd, and every part of $`\lambda`$ occurs in some product; so $`\mathrm{pre}_2(\lambda)`$ has odd parts if and only if $`\lambda`$ has odd parts. By Euler’s theorem there are $`q(n)`$ partitions of $`n`$ into odd parts, and exactly one of them has one part if $`n`$ is odd. So $`o_2(n)=q(n)-[n\text{ odd}]`$. If a part $`a`$ occurs at least twice in $`\lambda`$ and $`\ell(\lambda)\ge3`$, then for another part $`b`$ the product $`ab`$ occurs twice; if $`a`$ occurs three times, $`a^2`$ occurs three times. So a partition counted by $`d_2(n)`$ has distinct parts, or is $`(a,a)`$ with $`n=2a`$. Hence $`d_2(n)\le(q(n)-1)+[n\text{ even}]`$. Therefore $`o_2(n)-d_2(n)\ge1-[n\text{ odd}]-[n\text{ even}]=0`$. ◻

</div>

## The case $`j=3`$

The script `code/od.py` computes $`o_3(n)`$ and $`d_3(n)`$ from the definition (as sets of image partitions). The inequality holds for $`21\le n\le46`$; it fails at $`n=18`$ ($`41<44`$), which the conjecture excludes. Output: `code/od46.log`. The case $`j=3`$ is not proved.

## References

\[1\]  
C. Ballantine, G. Beck and M. Merca, *Partitions and elementary symmetric polynomials – an experimental approach*, arXiv:2408.13346.

\[2\]  
S. J. Li, *A note on multiset reconstruction from sum and pairwise products*, arXiv:2508.00971.

\[3\]  
S. DeSalvo and I. Pak, *Log-concavity of the partition function*, Ramanujan J. 38 (2015), 61–73.
