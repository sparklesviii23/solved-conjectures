# A proof of Conjecture 1 of Ballantine and Merca on truncated sums for $`Q_2(n)`$

**Pomirleanu Vlad-Andrei** · George Emil Palade University of Medicine, Pharmacy, Science, and Technology of Târgu Mureș · December 2026

PDF: [`paper.pdf`](paper.pdf) · source: [`paper.tex`](paper.tex)

## Abstract

Ballantine and Merca proved that $`Q_2(n)`$, the number of partitions of $`n`$ into distinct parts not congruent to $`\pm2\pmod 6`$, equals $`\sum_{j\ge0}\rho_jp(n-j(j+1))`$ with $`\rho_j=-2`$ for $`j\equiv1\pmod3`$ and $`\rho_j=1`$ otherwise, and they conjectured inequalities with strictness thresholds for the truncations. We prove the conjecture by grouping the tail in blocks of three terms; each block is a product with all coefficients at least $`1`$.

## Statement

<div class="conjecture">

**Conjecture 1** (\[1, Conjecture 1\]). For $`n,k\ge0`$: (i) $`\sum_{j=0}^{3k}\rho_jp(n-j(j+1))\ge Q_2(n)`$, strictly if $`n\ge(3k+1)(3k+2)`$; (ii) $`\sum_{j=0}^{3k+1}\rho_jp(n-j(j+1))\le Q_2(n)`$, strictly if $`n\ge(3k+2)(3k+3)`$.

</div>

We use \[1, Theorem 8(i)\]: $`\sum_nQ_2(n)q^n=R(q)/(q;q)_\infty`$ with $`R=\sum_{j\ge0}\rho_jq^{u_j}`$, $`u_j=j(j+1)`$.

<div id="lem:block" class="lemma">

**Lemma 2**. *Let $`P(q)=\prod_{t\in T}(1-q^t)^{-1}`$ for a set $`T`$ of positive integers with $`1\in T`$, and let $`s\in T`$, $`s\ge2`$. Then $`(1-q^s)P(q)=\prod_{t\in T\setminus\{s\}}(1-q^t)^{-1}`$ has all coefficients $`\ge1`$.*

</div>

<div class="proof">

*Proof.* The product still contains $`(1-q)^{-1}`$, and all other factors have nonnegative coefficients and constant term $`1`$. ◻

</div>

<div class="theorem">

**Theorem 3**. *Conjecture 1 of \[1\] is true.*

</div>

<div class="proof">

*Proof.* (i) The difference is $`[q^n]\,{-\sum_{j\ge3k+1}\rho_jq^{u_j}}/(q;q)_\infty`$. Grouping $`j=3m+1,3m+2,3m+3`$ ($`\rho=-2,1,1`$), $`m\ge k`$:
``` math
-\sum_{j\ge3k+1}\rho_jq^{u_j}=\sum_{m\ge k}q^{u_{3m+1}}\big[(1-q^{u_{3m+2}-u_{3m+1}})+(1-q^{u_{3m+3}-u_{3m+1}})\big].
```
Here $`u_{3m+2}-u_{3m+1}=2(3m+2)\ge4`$ and $`u_{3m+3}-u_{3m+1}=2(6m+5)`$. By Lemma <a href="#lem:block" data-reference-type="ref" data-reference="lem:block">2</a> with $`T=\mathbb Z_{>0}`$, each block divided by $`(q;q)_\infty`$ has nonnegative coefficients, and the block $`m=k`$ contributes at least $`2`$ to every $`q^n`$ with $`n\ge u_{3k+1}=(3k+1)(3k+2)`$. (ii) Similarly $`\sum_{j\ge3k+2}\rho_jq^{u_j}=\sum_{m\ge k}\big[q^{u_{3m+2}}(1-q^{u_{3m+4}-u_{3m+2}})+q^{u_{3m+3}}(1-q^{u_{3m+4}-u_{3m+3}})\big]`$, and the same argument gives $`\ge0`$, and $`>0`$ for $`n\ge u_{3k+2}=(3k+2)(3k+3)`$. The blocks start at strictly increasing exponents, so the sums are formal power series. ◻

</div>

The script `code/check.py` checks both parts and the thresholds for $`k\le8`$, $`n\le2000`$.

## References

\[1\]  
C. Ballantine and M. Merca, *$`6`$-regular partitions: new combinatorial properties, congruences, and linear inequalities*, arXiv:2302.01253.
