# The best constant between maximal and standard discrete Lorentz norms exceeds $`p'`$

**Pomirleanu Vlad-Andrei** · George Emil Palade University of Medicine, Pharmacy, Science, and Technology of Târgu Mureș · December 2026

PDF: [`paper.pdf`](paper.pdf) · source: [`paper.tex`](paper.tex)

## Abstract

Barza, Marcoci and Marcoci note that $`\|x\|^*_{p,s}\le A_{p,s}\|x\|_{p,s}`$ on Lorentz sequence spaces, that $`A_{p,p}=p'`$, that $`A_{p,s}\ge p'`$, and that the best constant for $`p\ne s`$ seems unknown. We show that $`A_{p,s}\ge\zeta(1+s/p')^{1/s}`$, and that this is strictly larger than $`p'`$ for every $`p`$ and all $`s>1`$ close enough to $`1`$. So the value $`p'`$ of the continuous case is not the answer in general. The exact value of $`A_{p,s}`$ is not determined.

## Statement

For a nonnegative sequence $`x`$ with decreasing rearrangement $`x^*`$, and $`1<p,s<\infty`$,
``` math
\|x\|_{p,s}^s=\sum_{n\ge1}n^{s/p-1}(x^*_n)^s,\qquad(\|x\|^*_{p,s})^s=\sum_{n\ge1}n^{s/p-1}\Big(\frac{x^*_1+\dots+x^*_n}n\Big)^s .
```
Let $`A_{p,s}`$ be the best constant in $`\|x\|^*_{p,s}\le A_{p,s}\|x\|_{p,s}`$, and $`p'=p/(p-1)`$.

<div class="conjecture">

**Conjecture 1** (\[1, Remark 3.11\]). For $`p\ne s`$, $`A_{p,s}\ge p'`$, but the value of the best constant seems to be unknown.

</div>

## Result

<div class="lemma">

**Lemma 2**. *For $`a>1`$, $`\zeta(a)\ge\frac1{a-1}+\frac12`$.*

</div>

<div class="proof">

*Proof.* $`f(x)=x^{-a}`$ is convex, so $`\int_n^{n+1}f\le\frac{f(n)+f(n+1)}2`$. Summing over $`n\ge1`$: $`\frac1{a-1}\le\zeta(a)-\frac12`$. ◻

</div>

<div class="theorem">

**Theorem 3**. *(i) $`A_{p,s}\ge\max\big(p',\zeta(1+s/p')^{1/s}\big)`$ for all $`1<p,s<\infty`$. (ii) If $`\frac{p'}s+\frac12>(p')^s`$, then $`A_{p,s}>p'`$. For each $`p\in(1,\infty)`$ this holds for all $`s\in(1,s_0(p))`$ with some $`s_0(p)>1`$.*

</div>

<div class="proof">

*Proof.* (i) For $`u=(1,0,0,\dots)`$, $`\|u\|_{p,s}=1`$ and $`(\|u\|^*_{p,s})^s=\sum_nn^{s/p-1-s}=\zeta(1+s/p')`$. (ii) By the lemma, $`A_{p,s}^s\ge\zeta(1+s/p')\ge p'/s+1/2>(p')^s`$. At $`s=1`$ the two sides are $`p'+\frac12>p'`$, and both sides are continuous in $`s`$. ◻

</div>

For example, for $`(p,s)=(3,1.01)`$, $`A_{p,s}\ge2.09`$ while $`p'=1.5`$; for $`(p,s)=(100,1.1)`$, $`A_{p,s}\ge1.505`$ while $`p'=1.0101`$. The script `code/check.py` checks the condition of (ii) in exact rational arithmetic (with Bernoulli’s inequality) for several pairs; `code/ratio.py` evaluates the bounds and further block test sequences. For $`p=s`$ the condition fails, as it must, since $`A_{p,p}=p'`$. For $`s\ge p`$ the block sequences tried gave no value above $`p'`$; that range is not settled.

## References

\[1\]  
S. Barza, A.-N. Marcoci and L.-G. Marcoci, *Discrete reversed Hardy inequalities and Hölder estimates in Lorentz sequence spaces*, arXiv:2603.25856.
