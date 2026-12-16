# Conjecture 41 of Krattenthaler, Merca and Radu holds for all $`k\ge1`$

**Pomirleanu Vlad-Andrei** · George Emil Palade University of Medicine, Pharmacy, Science, and Technology of Târgu Mureș · December 2026

PDF: [`paper.pdf`](paper.pdf) · source: [`paper.tex`](paper.tex)

## Abstract

Krattenthaler, Merca and Radu conjectured linear inequalities with strictness conditions for the partition function $`A(n)`$ attached to the Andrews–Gordon identity modulo $`7`$ (their Conjecture 41), as a consequence of a positivity conjecture for a truncated series (their Conjecture 40). Zhou proved Conjecture 40 for $`k>1`$ and observed that it fails for $`k=1`$ through three zero coefficients. We note that Conjecture 41 nevertheless holds for every $`k\ge1`$, including the strictness claims: its generating function is the Conjecture 40 series times a series with positive coefficients, which absorbs the three zeros.

## Statement

Let $`\sum_nA(n)q^n=1/\big((q,q^4;q^5)_\infty(q^2,q^3,q^4,q^5;q^7)_\infty\big)`$ and let $`\delta(n)`$ be the coefficients of $`\Theta=(q;q)_\infty\sum_nA(n)q^n`$ \[1, Section 11\].

<div class="conjecture">

**Conjecture 1** (\[1, Conjecture 41\]). For $`k>0`$, $`(-1)^{k-1}\big(\sum_{j=-(k-1)}^{k}(-1)^jA(n-j(3j-1)/2)-\delta(n)\big)\ge0`$, with strict inequality if $`n=k(3k+1)/2`$ or $`n\ge k(3k+1)/2+2`$.

</div>

## Reduction

Let $`T_k(q)=\sum_{j=-(k-1)}^k(-1)^jq^{j(3j-1)/2}`$. Since $`(q;q)_\infty=(q,q^6,q^7;q^7)_\infty(q^2,q^3,q^4,q^5;q^7)_\infty`$,
``` math
(-1)^{k-1}\big(T_k\textstyle\sum A(n)q^n-\Theta\big)=S_k(q)\,R(q),\quad
S_k=(-1)^{k-1}\Big(\frac{T_k}{(q;q)_\infty}-1\Big)(q,q^6,q^7;q^7)_\infty,\quad R=\frac1{(q,q^4;q^5)_\infty}.
```
$`S_k`$ is the series of \[1, Conjecture 40\], and it is the series $`C^k_{1,7}`$ of Zhou \[2, Theorem 2.1\].

<div class="theorem">

**Theorem 2** (Zhou \[2, Theorem 2.1, Corollary 2.3\]). *The coefficients $`S_k(n)`$ vanish for $`0\le n<k(3k+1)/2`$ and are positive for $`n\ge k(3k+1)/2`$, except $`S_k(k(3k+1)/2+1)=0`$ and $`S_1(5)=S_1(7)=S_1(9)=0`$.*

</div>

## Result

<div class="theorem">

**Theorem 3**. *Conjecture 41 of \[1\] holds for all $`k\ge1`$.*

</div>

<div class="proof">

*Proof.* $`R`$ has nonnegative coefficients and $`R(m)\ge1`$ for all $`m\ge0`$ (partitions into parts $`1`$). So the coefficient $`C_k(n)=\sum_{m\le n}S_k(m)R(n-m)`$ is nonnegative. Let $`a=k(3k+1)/2`$. If $`n=a`$ or $`n\ge a+2`$ and $`(k,n)\notin\{(1,5),(1,7),(1,9)\}`$, then $`C_k(n)\ge S_k(n)R(0)>0`$. For $`k=1`$ and $`n\in\{5,7,9\}`$, $`C_1(n)\ge S_1(2)R(n-2)\ge S_1(2)>0`$, since $`a=2`$ for $`k=1`$. ◻

</div>

The script `code/k1.py` checks the factorization and all claims for $`k\le4`$, $`n\le1500`$. The case $`k>1`$ is a direct consequence of \[2\]; the case $`k=1`$ is the only addition here.

## References

\[1\]  
C. Krattenthaler, M. Merca and C.-S. Radu, *Infinite product formulae for generating functions for sequences of squares*, arXiv:1912.04658.

\[2\]  
N. H. Zhou, *Positivity and tails of pentagonal number series*, arXiv:2403.06196.
