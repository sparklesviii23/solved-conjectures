# A computer-assisted proof of Merca’s Conjecture 4 on truncated theta series and partitions into distinct parts

**Pomirleanu Vlad-Andrei** · George Emil Palade University of Medicine, Pharmacy, Science, and Technology of Târgu Mureș · December 2026

PDF: [`paper.pdf`](paper.pdf) · source: [`paper.tex`](paper.tex)

## Abstract

Merca conjectured that for every $`k\ge1`$ the series $`(-q;q)_\infty\sum_{n\ge0}(-1)^{T_n}q^{T_{n+2k}}`$, with $`T_n=n(n+1)/2`$, has nonnegative coefficients. Ballantine and Feigon proved the cases $`k\le3`$, and Ding and Sun proved it for $`k`$ larger than about $`2\cdot10^6`$. We prove it for all $`k\ge1`$. After a reduction to a series $`H_k`$ with three denominator factors, an exact formula with an explicit error term reduces positivity to the positivity of finitely many polynomials with nonnegative coefficients and a finite computation; all steps use exact rational arithmetic.

## Statement

<div class="conjecture">

**Conjecture 1** (\[1, Conjecture 4\]). For $`k\ge1`$, the series $`(-q;q)_\infty\sum_{n\ge0}(-1)^{T_n}q^{T_{n+2k}}`$ has nonnegative coefficients.

</div>

By \[2\], this is equivalent to Merca’s stronger truncated Jacobi triple product conjecture for $`(R,S)=(4,1)`$; \[2\] proves $`k\in\{1,2,3\}`$ and \[3, Corollary 1.6\] proves $`k\ge2{,}097{,}152`$.

## Reduction

Since $`T_{n+2k}-T_n\equiv k`$, $`T_{2j}\equiv j`$ and $`T_{2j+1}\equiv j+1\pmod2`$, grouping $`m=n+2k`$ in pairs gives
``` math
\text{series}=q^{T_{2k}}\frac{F_k(q)}{(q;q^2)_\infty},\qquad F_k=\sum_{i\ge0}(-1)^iq^{e_i}(1-q^{d_i}),\quad e_i=2i^2+(4k+1)i,\ d_i=2i+2k+1,
```
using $`(-q;q)_\infty=1/(q;q^2)_\infty`$. Since $`\prod_{m\text{ odd},\,m\ge7}(1-q^m)^{-1}`$ has nonnegative coefficients, it suffices to show that $`H_k=F_k/\big((1-q)(1-q^3)(1-q^5)\big)`$ has nonnegative coefficients $`h_k(n)`$.

## An exact formula with error term

Let $`c(t)`$ be the number of $`(a,b)\in\mathbb Z_{\ge0}^2`$ with $`3a+5b=t`$. Then
``` math
h_k(n)=\sum_{i=0}^I(-1)^iW_i,\qquad W_i=\sum_{t=\max(0,x_i-d_i+1)}^{x_i}c(t),\qquad x_i=n-e_i,\ I=\max\{i:e_i\le n\}.
```
For $`t\ge0`$, $`c(t)=\lfloor t/15\rfloor+[t\bmod15\notin\{1,2,4,7\}]=\frac{t+4}{15}+\zeta(t)`$ with $`\zeta`$ periodic of period $`15`$ and mean $`0`$. Every sum of $`\zeta`$ over consecutive $`t\ge0`$ lies in $`[-B,B]`$ with $`B=\frac{11}{15}`$ (the spread of the prefix sums). For $`i<I`$ the window is not clipped, and $`\sum_t\frac{t+4}{15}=M(i)`$ with $`30M(i)=DL+(2L-4D^2)i-12Di^2-8i^3`$, $`D=2k+1`$, $`L=2n+8-2k`$. With $`A=\frac12M-\frac14M'+\frac1{48}M'''`$ one has $`A(i)+A(i+1)=M(i)`$ exactly (Boole summation for cubics), so $`\sum_{i<I}(-1)^iM(i)=A(0)-(-1)^IA(I)`$. The term $`i=I`$ is $`M(I)`$ if $`x_I\ge d_I-1`$ and $`(x_I+1)(x_I+8)/30`$ otherwise. Hence $`h_k(n)\ge V-(I+1)B`$, where $`V`$ is an explicit polynomial in $`(k,I,x)`$, $`n=e_I+x`$, $`0\le x\le4I+4k+2`$.

## Certificate

On each range of $`x`$, $`V`$ is linear (unclipped), concave quadratic (clipped, $`I`$ odd) or convex quadratic (clipped, $`I`$ even). Linear and concave cases are checked at the endpoints; the convex case is bounded below by the tangent lines at the midpoints of four equal sub-intervals, each checked at its endpoints. Each check is a polynomial $`G`$ in $`(a,b)`$ after the substitution $`k=k_0+a`$, $`I=i_1+2b`$ (with fixed parity), and all its coefficients are nonnegative with positive constant term, so $`G>0`$ for $`a,b\ge0`$. This covers $`\{k\ge3,I\ge1\}`$, $`\{k=2,I\ge3\}`$ and $`\{k=1,I\ge21\}`$; for $`I=0`$, $`h_k(n)=W_0\ge0`$. The remaining cases $`k=1`$, $`n<e_{21}=987`$ and $`k=2`$, $`n<e_3=45`$ are computed directly; no coefficient is negative.

<div class="theorem">

**Theorem 2**. *Conjecture 4 of \[1\] holds for all $`k\ge1`$. Equivalently \[2\], Merca’s stronger truncated Jacobi triple product conjecture holds for $`(R,S)=(4,1)`$.*

</div>

The script `code/proof.py` performs all checks in exact rational arithmetic and prints `PROOF COMPLETE`; it also checks the reduction against the series for $`k\le10`$, $`n\le3000`$. `code/validate_bound.py` checks $`|h_k(n)-V|\le(I+1)B`$ for $`k\le12`$, $`n\le6000`$.

## References

\[1\]  
M. Merca, *Truncated theta series and partitions into distinct parts*, arXiv:2006.07704.

\[2\]  
C. Ballantine and B. Feigon, *Truncated theta series related to the Jacobi triple product identity*, arXiv:2401.04019.

\[3\]  
X. Ding and L. H. Sun, *Proof of Merca’s stronger conjecture on truncated Jacobi triple product series*, arXiv:2411.13818 (v3). The same authors prove the case $`R=3S`$ in arXiv:2403.11608.
