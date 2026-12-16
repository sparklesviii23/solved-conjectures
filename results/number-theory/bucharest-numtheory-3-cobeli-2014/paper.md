# Small values on the left edge of the Z-game triangle of the positive integers

**Pomirleanu Vlad-Andrei** · George Emil Palade University of Medicine, Pharmacy, Science, and Technology of Târgu Mureș · December 2026

PDF: [`paper.pdf`](paper.pdf) · source: [`paper.tex`](paper.tex)

## Abstract

Cobeli and Zaharescu asked whether the sorted distinct values of the left edge of the Z-game triangle of the positive integers begin $`1,2,3,5,6,15,17,33,55,65,70,105`$, and whether there is a proof that $`4`$ never appears. The second part was later proved by Cobeli, Prunescu and Zaharescu, who also found the missing values $`41`$ and $`57`$. We compute the left edge exactly for the first $`524289=2^{19}+1`$ terms by a parity formula and a filter. In this range the distinct values up to $`1100`$ are exactly the $`22`$ values listed in the later paper, with nothing added. Completeness for all terms stays open.

## Statement

Let $`W(m)`$ be the left edge of the triangle with first row $`1,2,3,\dots`$ and rule $`Z(a,b)=ab/\gcd(a,b)^2`$.

<div class="conjecture">

**Conjecture 1** (\[1, Question 3\]). Is the sorted list of distinct values of $`W`$ equal to $`1,2,3,5,6,15,17,33,55,65,70,105,\dots`$ up to $`105`$ (OEIS A222313)? Is there a proof that $`4`$ never appears?

</div>

That $`4`$ never appears is \[2, Corollary 2\]; that paper also shows $`W(513)=57`$ and $`W(1025)=41`$, so the list in the question is incomplete.

## Method

For $`m\le2^{19}+1`$, $`W(m)`$ is squarefree (folder `B-CPZ-2`). With the parity lemma of folder `B-CPZ-3` and Lucas’ theorem,
``` math
W(m)=\prod_p p^{\varepsilon_p(m)},\qquad \varepsilon_p(m)=\Bigl(\sum_{s\subseteq m-1}v_p(s+1)\Bigr)\bmod2,
```
where $`s\subseteq m-1`$ means that the binary digits of $`s`$ are a subset of those of $`m-1`$. If a prime $`q>m/2`$ satisfies $`q-1\subseteq m-1`$, then $`q`$ divides exactly one number $`s+1\le m`$, namely $`q`$, once; so $`q\mid W(m)`$ and $`W(m)>m/2`$. The program `code/filt.c` lists the $`2087`$ values $`m\le2^{19}+1`$ without such a prime. The script `code/wvals.py` computes $`W(m)`$ exactly for these $`m`$ and for all $`m\le2200`$. Every other $`m`$ has $`W(m)>m/2>1100`$. For $`m\le1200`$ the formula agrees with a direct big-integer computation of the triangle.

## Result

<div class="proposition">

**Proposition 2**. *The distinct values $`W(m)\le1100`$ with $`1\le m\le2^{19}+1`$ are $`1,2,3,5,6,15,17,33,41,55,57,65,70,105,129,257,273,385,561,897,969,1001`$.*

</div>

This is list (6.1) of \[2\] (from $`8200`$ terms) with nothing added. So up to $`105`$ the values in this range are $`1,2,3,5,6,15,17,33,41,55,57,65,70,105`$. A proof of completeness for all $`m`$ would need control of the squarefree part of $`\prod_{s\subseteq m-1}(s+1)`$ for all $`m`$, and also Conjecture 2 of \[2\].

## References

\[1\]  
C. Cobeli and A. Zaharescu, *A game with divisors and absolute differences of exponents*, arXiv:1411.1334.

\[2\]  
C. Cobeli, M. Prunescu and A. Zaharescu, *A growth model based on the arithmetic Z-game*, arXiv:1511.04315.
