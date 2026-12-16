# Log-concavity of $`e_1p(n)`$ and a check of the other cases of Conjecture 4 of Ballantine, Beck and Merca

**Pomirleanu Vlad-Andrei** · George Emil Palade University of Medicine, Pharmacy, Science, and Technology of Târgu Mureș · December 2026

PDF: [`paper.pdf`](paper.pdf) · source: [`paper.tex`](paper.tex)

## Abstract

Let $`e_jp(n)=\sum_{\lambda\vdash n}e_j(\lambda)`$. Ballantine, Beck and Merca conjectured that $`e_jp(n)`$ is log-concave for $`n>23`$ ($`j=1`$), $`n>17`$ ($`j=2`$) and $`n>0`$ ($`j>2`$). The case $`j=1`$ follows from the log-concavity of the partition function (DeSalvo–Pak), because $`e_1p(n)=np(n)`$. For $`2\le j\le8`$ we confirm the inequalities for $`n\le399`$; the exceptions for $`j=1,2`$ are exactly inside the excluded ranges.

## Statement

<div class="conjecture">

**Conjecture 1** (\[1, Conjecture 4\]). $`e_1p(n)^2\ge e_1p(n-1)e_1p(n+1)`$ for $`n>23`$; $`e_2p(n)^2\ge e_2p(n-1)e_2p(n+1)`$ for $`n>17`$; $`e_jp(n)^2\ge e_jp(n-1)e_jp(n+1)`$ for $`j>2`$, $`n>0`$.

</div>

## The case $`j=1`$

<div class="theorem">

**Theorem 2**. *$`e_1p(n)^2\ge e_1p(n-1)e_1p(n+1)`$ for all $`n>23`$.*

</div>

<div class="proof">

*Proof.* $`e_1(\lambda)=|\lambda|`$, so $`e_1p(n)=np(n)`$. DeSalvo and Pak proved $`p(n)^2>p(n-1)p(n+1)`$ for $`n>25`$ \[3\]; with $`n^2>(n-1)(n+1)`$ this gives the claim for $`n>25`$. The cases $`n=24,25`$ are checked directly. ◻

</div>

## Computation

The script `code/ejp.py` computes $`e_jp(n)`$ exactly from $`\sum_{\lambda}\prod_i(1+t\lambda_i)q^{|\lambda|}=\prod_{m\ge1}\big(1-(1+tm)q^m\big)^{-1}`$ for $`j\le8`$, $`n\le400`$. The only failures of log-concavity are $`(j,n)=(1,n)`$ for $`n\in\{5,7,\dots,19,23\}`$ and $`(2,n)`$ for $`n\in\{5,7,11,13,17\}`$, all inside the excluded ranges (`code/ejp400.log`). The same computation confirms Conjecture 5 of \[1\] for $`j\le8`$, $`2\le n\le399`$. The cases $`j\ge2`$ are not proved here.

## References

\[1\]  
C. Ballantine, G. Beck and M. Merca, *Partitions and elementary symmetric polynomials – an experimental approach*, arXiv:2408.13346.

\[2\]  
S. J. Li, *A note on multiset reconstruction from sum and pairwise products*, arXiv:2508.00971.

\[3\]  
S. DeSalvo and I. Pak, *Log-concavity of the partition function*, Ramanujan J. 38 (2015), 61–73.
