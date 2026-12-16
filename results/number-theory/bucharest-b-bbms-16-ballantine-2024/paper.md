# Conjecture 16 of Ballantine, Beck, Merca and Sagan is false as stated, and a corrected form

**Pomirleanu Vlad-Andrei** · George Emil Palade University of Medicine, Pharmacy, Science, and Technology of Târgu Mureș · December 2026

PDF: [`paper.pdf`](paper.pdf) · source: [`paper.tex`](paper.tex)

## Abstract

Conjecture 16 of Ballantine, Beck, Merca and Sagan gives a table of values of $`r_{d,2}(n)-r_{d,3}(n)`$ for $`d=2,3,4,5`$. We show that the conjecture is false as stated. The column for $`d=5`$ is false already at $`n=2`$, under any reading of the definition. With the definition in the paper (distinct image partitions), the columns for $`d=2,3,4`$ also fail, first at $`n=31`$, $`n=14`$ and $`n=16`$. The cause is that $`\mathrm{pre}_3`$ is not injective. If the images are counted with multiplicity, the columns for $`d=2,3,4`$ become true for all $`n\ge1`$, and the column for $`d=5`$ becomes true after a shift of $`n`$ by one. We prove these corrected statements.

## Definitions

For a partition $`\lambda`$ of $`n`$ with $`\ell(\lambda)\ge k`$, the partition $`\mathrm{pre}_k(\lambda)`$ has as parts the products of the $`k`$-element subsets of the parts of $`\lambda`$ (taken by index) \[1\]. Let $`P_k(n)`$ be the set of partitions of $`n`$ with at least $`k`$ parts, and $`\mathrm{ImP}_k(n)=\mathrm{pre}_k(P_k(n))`$. A partition is *$`d`$-regular* if no part is a multiple of $`d`$. The source defines
``` math
r_{d,k}(n)=|\{\mu\in\mathrm{ImP}_k(n):\mu\ d\text{-regular}\}|.
```
We also use the count with multiplicity,
``` math
\tilde r_{d,k}(n)=|\{\lambda\in P_k(n):\mathrm{pre}_k(\lambda)\ d\text{-regular}\}|.
```
If $`\mathrm{pre}_k`$ is injective on $`P_k(n)`$, then $`r_{d,k}(n)=\tilde r_{d,k}(n)`$. This is true for $`k=1`$ and for $`k=2`$ \[2\]. It is false for $`k=3`$. Partitions of length $`3`$ give the simplest examples: $`\mathrm{pre}_3(25,3,3)=\mathrm{pre}_3(15,15,1)=(225)`$. Non-injectivity for $`k\ge3`$ on longer partitions is shown in \[3\].

<div class="conjecture">

**Conjecture 1** (\[1, Conjecture 16\]). Write $`f_m=\lfloor n/m\rfloor`$. Then $`r_{d,2}(n)-r_{d,3}(n)`$ is given by:

<div class="center">

| $`n \bmod m`$ | $`d=2`$, $`m=2`$ | $`d=3`$, $`m=6`$ | $`d=4`$, $`m=4`$ | $`d=5`$, $`m=10`$ |
|:--:|:--:|:--:|:--:|:--:|
| 0 | $`\lfloor (n+2)/4\rfloor`$ | $`2f_6`$ | $`f_4`$ | $`3f_{10}`$ |
| 1 | $`0`$ | $`f_6`$ | $`f_4`$ | $`4f_{10}`$ |
| 2 |  | $`f_6+1`$ | $`f_4+1`$ | $`3f_{10}`$ |
| 3 |  | $`2f_6+1`$ | $`f_4+1`$ | $`3f_{10}+1`$ |
| 4 |  | $`f_6+1`$ |  | $`3f_{10}+1`$ |
| 5 |  | $`f_6+1`$ |  | $`3f_{10}+2`$ |
| 6 |  |  |  | $`4f_{10}+2`$ |
| 7 |  |  |  | $`3f_{10}+2`$ |
| 8 |  |  |  | $`3f_{10}+2`$ |
| 9 |  |  |  | $`3f_{10}+3`$ |

</div>

</div>

We denote the entry of the table for $`d`$ and $`n`$ by $`T_d(n)`$.

## Counterexamples

<div id="prop:d5" class="proposition">

**Proposition 2**. *$`r_{5,2}(2)-r_{5,3}(2)=\tilde r_{5,2}(2)-\tilde r_{5,3}(2)=1`$, but $`T_5(2)=3\lfloor 2/10\rfloor=0`$.*

</div>

<div class="proof">

*Proof.* $`P_2(2)=\{(1,1)\}`$ and $`\mathrm{pre}_2(1,1)=(1)`$, which is $`5`$-regular. $`P_3(2)`$ is empty. ◻

</div>

<div id="prop:set" class="proposition">

**Proposition 3**. *With the definition of the source, the table fails for $`d=2`$ at $`n=31`$, for $`d=3`$ at $`n=14`$ and for $`d=4`$ at $`n=16`$:
``` math
r_{2,2}(31)-r_{2,3}(31)=1\ne 0,\quad r_{3,2}(14)-r_{3,3}(14)=4\ne3,\quad r_{4,2}(16)-r_{4,3}(16)=5\ne4 .
```*

</div>

<div class="proof">

*Proof.* By Theorem <a href="#thm:multi" data-reference-type="ref" data-reference="thm:multi">5</a> below, $`\tilde r_{d,2}(n)-\tilde r_{d,3}(n)=T_d(n)`$ for these $`d`$ and $`n`$. By Lemma <a href="#lem:adm" data-reference-type="ref" data-reference="lem:adm">4</a> below and $`k=2`$ injectivity, $`r_{d,2}(n)=\tilde r_{d,2}(n)`$. Thus $`r_{d,2}(n)-r_{d,3}(n)=T_d(n)+(\tilde r_{d,3}(n)-r_{d,3}(n))`$, and the last term counts the coincidences of $`\mathrm{pre}_3`$ on admissible partitions. The following pairs are admissible and have the same image: $`\mathrm{pre}_3(25,3,3)=\mathrm{pre}_3(15,15,1)=(225)`$ (odd parts, $`n=31`$); $`\mathrm{pre}_3(10,2,2)=\mathrm{pre}_3(8,5,1)=(40)`$ ($`3`$-regular, $`n=14`$); $`\mathrm{pre}_3(10,3,3)=\mathrm{pre}_3(9,5,2)=(90)`$ ($`4`$-regular images, $`n=16`$). The script `code/check16.py` computes $`r_{d,k}(n)`$ directly from the definition by enumeration of all partitions, and it gives the stated values. ◻

</div>

## The corrected statement

<div id="lem:adm" class="lemma">

**Lemma 4**. *Let $`k\ge2`$ and $`\lambda\in P_k(n)`$.*

1.  *If $`d`$ is prime, $`\mathrm{pre}_k(\lambda)`$ is $`d`$-regular if and only if $`\lambda`$ is $`d`$-regular.*

2.  *$`\mathrm{pre}_k(\lambda)`$ is $`4`$-regular if and only if no part of $`\lambda`$ is a multiple of $`4`$ and at most one part of $`\lambda`$ is even.*

*In both cases the condition on $`\lambda`$ does not depend on $`k\ge2`$.*

</div>

<div class="proof">

*Proof.* (a) A product is a multiple of the prime $`d`$ if and only if a factor is. (b) A product of integers is a multiple of $`4`$ if and only if a factor is a multiple of $`4`$ or two factors are even. In both cases, because $`\ell(\lambda)\ge k\ge2`$, every set of one or two indices lies in some $`k`$-subset of indices. ◻

</div>

<div id="thm:multi" class="theorem">

**Theorem 5**. *Let $`d\in\{2,3,4,5\}`$ and $`n\ge1`$. Let $`a_d(n)=|\{b:1\le b\le \lfloor n/2\rfloor,\ d\nmid b(n-b)\}|`$. Then $`\tilde r_{d,2}(n)-\tilde r_{d,3}(n)=a_d(n)`$. Moreover $`a_d(n)=T_d(n)`$ for $`d=2,3,4`$, and $`a_5(n-1)=T_5(n)`$ for all $`n\ge1`$.*

</div>

<div class="proof">

*Proof.* Let $`A_d(n)`$ be the set of partitions of $`n`$ that satisfy the condition of Lemma <a href="#lem:adm" data-reference-type="ref" data-reference="lem:adm">4</a> for $`d`$. By the lemma, $`\tilde r_{d,k}(n)=|\{\lambda\in A_d(n):\ell(\lambda)\ge k\}|`$ for $`k=2,3`$. The difference counts $`\lambda\in A_d(n)`$ with $`\ell(\lambda)=2`$. A partition $`(n-b,b)`$ with $`1\le b\le n/2`$ is in $`A_d(n)`$ if and only if $`d\nmid b(n-b)`$; for $`d=4`$ this is the condition of Lemma <a href="#lem:adm" data-reference-type="ref" data-reference="lem:adm">4</a>(b) with two parts. This gives $`a_d(n)`$.

For the closed forms, the condition $`d\nmid b(n-b)`$ depends only on $`b\bmod d`$ and $`n\bmod d`$. When $`n`$ increases by $`2d`$, the range of $`b`$ gains exactly $`d`$ consecutive values, one in each residue class mod $`d`$. So $`a_d(n+2d)-a_d(n)=c_d(n\bmod d)`$, where $`c_d(s)`$ is the number of residues $`b\bmod d`$ with $`d\nmid b(s-b)`$. Each formula $`T_d`$ has the same increments under $`n\mapsto n+2d`$ (direct inspection of the table; for $`d=4`$ the period $`4`$ of the table divides $`2d`$). Hence $`a_d=T_d`$ for all $`n\ge1`$ follows from the equality for $`1\le n\le 2d`$, and $`a_5(n-1)=T_5(n)`$ follows from the equality for $`1\le n\le 10`$. The script `code/twopart.py` checks the base cases and, as a further check, all $`n\le5000`$. ◻

</div>

<div class="remark">

*Remark 6*. For $`d=5`$ the correct values are $`a_5(n)=4f_{10},3f_{10},3f_{10}+1,3f_{10}+1,3f_{10}+2,4f_{10}+2,3f_{10}+2,3f_{10}+2,3f_{10}+3,3f_{10}+3`$ for $`n\equiv0,\dots,9\pmod{10}`$. The printed column is this list shifted by one row.

</div>

## Summary

Conjecture 16 is false as stated, for every $`d`$ in the table. The intended statement is probably the one with multiplicities, which the authors expected to coincide with the set version if $`\mathrm{pre}_k`$ were injective \[1, Section 5\]. That version is true for $`d=2,3,4`$ and true for $`d=5`$ after the shift of one row.

## References

\[1\]  
C. Ballantine, G. Beck, M. Merca and B. E. Sagan, *Elementary symmetric partitions*, arXiv:2409.11268 (v3, 2024).

\[2\]  
S. J. Li, *A note on multiset reconstruction from sum and pairwise products*, arXiv:2508.00971 (2025).

\[3\]  
V. Hadelyn, H. Niergarth, W. Li and W. Li, *Counterexamples regarding elementary symmetric partitions*, arXiv:2606.00420 (2026).
