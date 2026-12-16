# Conjecture 4 of Ballantine and Merca on $`6`$-regular partitions: a proof of part (i) and of the corrected part (ii)

**Pomirleanu Vlad-Andrei** · George Emil Palade University of Medicine, Pharmacy, Science, and Technology of Târgu Mureș · December 2026

PDF: [`paper.pdf`](paper.pdf) · source: [`paper.tex`](paper.tex)

## Abstract

Ballantine and Merca conjectured inequalities with strictness thresholds for truncations of the identity $`\sum_j\rho_jb_6(n-T_j)=\beta_n`$, where $`b_6`$ counts $`6`$-regular partitions and $`T_j=j(j+1)/2`$. As printed, the strictness claim of part (ii) fails for every $`k`$: for example $`b_6(3)-2b_6(2)+b_6(0)=0=\beta_3`$. We prove part (i), and part (ii) with upper summation index $`3k+1`$ instead of $`3k+2`$, with exactly the printed strictness threshold.

## Statement

Let $`\rho_j=-2`$ for $`j\equiv1\pmod3`$ and $`\rho_j=1`$ otherwise; $`\beta_n=(-1)^m`$ if $`n=m(3m-2)`$ for some $`m\in\mathbb Z`$, else $`0`$.

<div class="conjecture">

**Conjecture 1** (\[1, Conjecture 4\]). For $`n,k\ge0`$: (i) $`\sum_{j=0}^{3k}\rho_jb_6(n-T_j)\ge\beta_n`$, strictly if $`n\ge(3k+1)(3k+2)/2`$; (ii) $`\sum_{j=0}^{3k+2}\rho_jb_6(n-T_j)\le\beta_n`$, strictly if $`n\ge(3k+2)(3k+3)/2`$.

</div>

We use \[1, Theorem 6\]: $`\sum_n\beta_nq^n=B_6(q)R(q)`$ with $`B_6=\prod_{s\not\equiv0\ (6)}(1-q^s)^{-1}`$ and $`R=\sum_j\rho_jq^{T_j}`$.

## The printed part (ii)

<div class="proposition">

**Proposition 2**. *For every $`k\ge0`$ and $`T_{3k+2}\le n<T_{3k+3}`$, the sum in (ii) equals $`\beta_n`$. So the strict inequality fails, for example at $`k=0`$, $`n=3`$: $`b_6(3)-2b_6(2)+b_6(0)=3-4+1=0=\beta_3`$.*

</div>

<div class="proof">

*Proof.* $`\beta_n`$ minus the sum is $`[q^n]B_6\sum_{j\ge3k+3}\rho_jq^{T_j}`$, which vanishes for $`n<T_{3k+3}`$. ◻

</div>

<div id="lem:block" class="lemma">

**Lemma 3**. *Let $`P(q)=\prod_{t\in T}(1-q^t)^{-1}`$ for a set $`T`$ of positive integers with $`1\in T`$, and let $`s\in T`$, $`s\ge2`$. Then $`(1-q^s)P(q)=\prod_{t\in T\setminus\{s\}}(1-q^t)^{-1}`$ has all coefficients $`\ge1`$.*

</div>

<div class="proof">

*Proof.* The product still contains $`(1-q)^{-1}`$, and all other factors have nonnegative coefficients and constant term $`1`$. ◻

</div>

<div class="theorem">

**Theorem 4**. *(i) holds as stated. (ii) holds with upper index $`3k+1`$: $`\sum_{j=0}^{3k+1}\rho_jb_6(n-T_j)\le\beta_n`$, strictly if $`n\ge(3k+2)(3k+3)/2`$.*

</div>

<div class="proof">

*Proof.* Use Lemma <a href="#lem:block" data-reference-type="ref" data-reference="lem:block">3</a> with $`T=\{t\ge1:t\not\equiv0\pmod6\}`$. (i) The difference is $`[q^n]B_6\sum_{m\ge k}q^{T_{3m+1}}\big[(1-q^{3m+2})+(1-q^{6m+5})\big]`$; neither $`3m+2`$ nor $`6m+5`$ is a multiple of $`6`$, so the coefficients are $`\ge0`$ and the block $`m=k`$ gives at least $`2`$ for $`n\ge T_{3k+1}`$. (ii) The difference is $`[q^n]B_6\sum_{m\ge k}\big[q^{T_{3m+2}}(1-q^{6m+7})+q^{T_{3m+3}}(1-q^{3m+4})\big]`$; $`6m+7\equiv1`$ and $`3m+4\equiv1,4\pmod6`$, so the same argument applies, with strictness for $`n\ge T_{3k+2}`$. ◻

</div>

The weak inequality of the printed (ii) holds numerically (`code/check.py`, $`k\le8`$, $`n\le2000`$) but is not proved here.

## References

\[1\]  
C. Ballantine and M. Merca, *$`6`$-regular partitions: new combinatorial properties, congruences, and linear inequalities*, arXiv:2302.01253.
