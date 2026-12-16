# A proof of Conjecture 17 of Ballantine, Beck, Merca and Sagan on $`p`$-regular elementary symmetric partitions

**Pomirleanu Vlad-Andrei** · George Emil Palade University of Medicine, Pharmacy, Science, and Technology of Târgu Mureș · December 2026

PDF: [`paper.pdf`](paper.pdf) · source: [`paper.tex`](paper.tex)

## Abstract

Ballantine, Beck, Merca and Sagan conjectured that $`r_{p,1}(n)-r_{p,2}(n)`$ is $`0`$ if the prime $`p`$ divides $`n`$ and $`1`$ otherwise. Here $`r_{d,k}(n)`$ is the number of $`d`$-regular partitions in the image of the elementary symmetric map $`\mathrm{pre}_k`$ on partitions of $`n`$ with at least $`k`$ parts. We give a short proof. The proof uses the injectivity of $`\mathrm{pre}_2`$, which S. J. Li proved.

## Definitions

A partition $`\lambda=(\lambda_1\ge\dots\ge\lambda_\ell)`$ of $`n`$ has length $`\ell(\lambda)=\ell`$. Let $`P(n)`$ be the set of partitions of $`n`$, and let $`P_k(n)=\{\lambda\in P(n):\ell(\lambda)\ge k\}`$. For $`\lambda\in P_k(n)`$, the partition $`\mathrm{pre}_k(\lambda)`$ has as parts the $`\binom{\ell}{k}`$ products $`\lambda_{i_1}\cdots\lambda_{i_k}`$, $`1\le i_1<\dots<i_k\le\ell`$ \[1\]. Let $`\mathrm{ImP}_k(n)=\mathrm{pre}_k(P_k(n))`$. A partition is *$`d`$-regular* if no part is a multiple of $`d`$. The source paper defines
``` math
r_{d,k}(n)=\bigl|\{\mu\in\mathrm{ImP}_k(n): \mu \text{ is } d\text{-regular}\}\bigr| .
```

<div class="conjecture">

**Conjecture 1** (\[1, Conjecture 17\]). If $`p`$ is prime, then for every $`n\ge1`$, $`r_{p,1}(n)-r_{p,2}(n)=0`$ if $`p\mid n`$, and $`=1`$ otherwise.

</div>

## Proof

<div id="thm:li" class="theorem">

**Theorem 2** (Li \[2). *\]For every $`n\ge0`$, the map $`\mathrm{pre}_2:P_2(n)\to P`$ is injective.*

</div>

Theorem <a href="#thm:li" data-reference-type="ref" data-reference="thm:li">2</a> was Conjecture 1 of \[1\] for $`k=2`$. Li proves that a multiset of positive integers is determined by its sum and the multiset of its pairwise products \[2\]. This is the same statement, because all partitions in $`P_2(n)`$ have the sum $`n`$.

<div id="lem:reg" class="lemma">

**Lemma 3**. *Let $`p`$ be prime, $`k\ge1`$ and $`\lambda\in P_k(n)`$. Then $`\mathrm{pre}_k(\lambda)`$ is $`p`$-regular if and only if $`\lambda`$ is $`p`$-regular.*

</div>

<div class="proof">

*Proof.* Each part of $`\mathrm{pre}_k(\lambda)`$ is a product of $`k`$ parts of $`\lambda`$. Because $`p`$ is prime, such a product is a multiple of $`p`$ if and only if one of its factors is a multiple of $`p`$. If $`\lambda`$ is $`p`$-regular, no factor is a multiple of $`p`$, so $`\mathrm{pre}_k(\lambda)`$ is $`p`$-regular. If $`\lambda_i`$ is a multiple of $`p`$, then $`\ell(\lambda)\ge k`$ gives a $`k`$-subset of indices that contains $`i`$. The product over this subset is a part of $`\mathrm{pre}_k(\lambda)`$ and a multiple of $`p`$. ◻

</div>

<div class="theorem">

**Theorem 4**. *Conjecture 17 of \[1\] is true.*

</div>

<div class="proof">

*Proof.* Let $`p`$ be prime and $`n\ge1`$. Let $`R(n)`$ be the set of $`p`$-regular partitions of $`n`$. Because $`\mathrm{pre}_1`$ is the identity, Lemma <a href="#lem:reg" data-reference-type="ref" data-reference="lem:reg">3</a> gives $`r_{p,1}(n)=|R(n)|`$. By Lemma <a href="#lem:reg" data-reference-type="ref" data-reference="lem:reg">3</a>, the $`p`$-regular elements of $`\mathrm{ImP}_2(n)`$ are the images of the elements of $`R(n)\cap P_2(n)`$. By Theorem <a href="#thm:li" data-reference-type="ref" data-reference="thm:li">2</a>, $`\mathrm{pre}_2`$ is injective on this set. Thus $`r_{p,2}(n)=|R(n)\cap P_2(n)|`$. The difference $`r_{p,1}(n)-r_{p,2}(n)`$ is the number of $`p`$-regular partitions of $`n`$ of length $`1`$. The only partition of length $`1`$ is $`(n)`$, and it is $`p`$-regular if and only if $`p\nmid n`$. ◻

</div>

<div class="remark">

*Remark 5*. The proof uses only that $`p`$ is prime in Lemma <a href="#lem:reg" data-reference-type="ref" data-reference="lem:reg">3</a>. For composite $`d`$ the lemma fails in general (for $`d=4`$, the partition $`(2,2)`$ is $`4`$-regular but $`\mathrm{pre}_2(2,2)=(4)`$ is not).

</div>

## Computational check

The script `code/check17.py` computes $`r_{p,1}(n)`$ and $`r_{p,2}(n)`$ from the definition (as sets of image partitions) for $`p\in\{2,3,5,7,11\}`$ and $`1\le n\le 40`$. All values agree with the theorem.

## References

\[1\]  
C. Ballantine, G. Beck, M. Merca and B. E. Sagan, *Elementary symmetric partitions*, arXiv:2409.11268 (v3, 2024).

\[2\]  
S. J. Li, *A note on multiset reconstruction from sum and pairwise products*, arXiv:2508.00971 (2025).
