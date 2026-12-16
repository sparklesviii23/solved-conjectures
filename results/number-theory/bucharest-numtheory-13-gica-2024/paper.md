# On Gica’s strong conjecture: a check to $`10^8`$ and a reduction to a thin set of primes

**Pomirleanu Vlad-Andrei** · George Emil Palade University of Medicine, Pharmacy, Science, and Technology of Târgu Mureș · December 2026

PDF: [`paper.pdf`](paper.pdf) · source: [`paper.tex`](paper.tex)

## Abstract

Gica conjectured that every integer $`n>163`$ is a sum $`a+b`$ of positive integers with $`\Omega(ab)`$ even and with every prime factor of $`ab`$ less than $`n/4`$. The conjecture implies the class number one theorem. We check it for all $`164\le n\le10^8`$. We also prove it for every $`n>163`$ that is not of the form $`p`$, $`2p`$ or $`3p`$ with $`p`$ in an explicit set $`R`$ of primes. The set $`R`$ is defined by nine Legendre symbol conditions and contains about $`1.6\%`$ of the primes up to $`3\cdot10^5`$; it contains $`163`$. The conjecture for $`p,2p,3p`$ with $`p\in R`$ stays open.

## Statement

<div class="conjecture">

**Conjecture 1** (Strong Conjecture, \[1\]). For every integer $`n>163`$ there are positive integers $`a,b`$ with $`a+b=n`$, $`\Omega(ab)`$ even, and every prime divisor of $`ab`$ less than $`n/4`$.

</div>

We call such $`(a,b)`$ a *good pair* for $`n`$. We use the weak form, proved by Gica \[1, Theorem 1.2\]: for $`n>3`$ there are $`a,b\ge1`$ with $`a+b=n`$ and $`\Omega(ab)`$ even.

## Computation

The program `code/gica.c` sieves the greatest prime factor and $`\Omega`$ up to $`N=10^8`$ and searches $`a=1,2,\dots`$ for each $`n`$. The only $`n`$ with $`4\le n\le10^8`$ and no good pair are $`4,5,6,7,8,9,11,12,19,27,43,67,163`$. Every $`n\in[164,10^8]`$ has a good pair with $`a\le32`$.

## Reduction

Let $`R`$ be the set of primes $`p\equiv3\pmod4`$ with $`\left(\frac{-d}{p}\right)=-1`$ for every $`d\in\{6,10,15,22,58,60,210,330,462\}`$.

<div class="theorem">

**Theorem 2**. *If $`n>163`$ and $`n\notin\{p,2p,3p:p\in R\}`$, then $`n`$ has a good pair.*

</div>

<div class="proof">

*Proof.* For $`n\le10^8`$ use the computation. Let $`n>10^8`$.

*Case 1: $`n`$ has a divisor $`m`$ with $`5\le m\le n/5`$.* Put $`u=n/m\ge5`$ and take $`v+w=m`$ with $`\Omega(vw)`$ even (weak form, $`m>3`$). Then $`(uv,uw)`$ is good: $`\Omega(uv\cdot uw)=2\Omega(u)+\Omega(vw)`$ is even, the primes of $`u`$ are at most $`n/5`$, and those of $`v,w`$ are less than $`m\le n/5`$.

*Case 2: $`4\mid n`$.* Put $`m=n/4>3`$, take $`v+w=m`$ with $`\Omega(vw)`$ even, and use $`(4v,4w)`$.

*Case 3: otherwise.* Each divisor $`d\le n/5`$ of $`n`$ is in $`\{1,2,3\}`$, and each divisor $`d>n/5`$ has $`n/d\in\{1,2,3\}`$. Let $`d_0`$ be the least divisor of $`n`$ greater than $`3`$. If $`d_0=n`$, then $`n`$ is prime. If $`d_0=n/2`$, each divisor of $`n/2`$ is at most $`3`$ or equal to $`n/2`$; so $`n/2`$ is prime or $`n/2\in\{4,6,9\}`$, and the second case is excluded by $`n>10^8`$. If $`d_0=n/3`$, the same argument shows that $`n/3`$ is prime. So $`n=cp`$ with $`c\in\{1,2,3\}`$ and $`p>3\cdot10^7`$ prime.

*Diagonal forms.* Suppose $`p=Ax^2+Cy^2`$ with $`x,y\ge1`$ and $`\Omega(AC)`$ even. Put $`a=cAx^2`$, $`b=cCy^2`$. Then $`a+b=n`$, $`\Omega(ab)=2\Omega(c)+\Omega(AC)+2\Omega(x)+2\Omega(y)`$ is even, and every prime of $`ab`$ is at most $`\max(3,\ \text{primes of }AC,\ \sqrt p)<p/4`$.

*Genus theory.* The script `code/forms.py` lists the $`d<5000`$ such that every reduced primitive form of discriminant $`-4d`$ is diagonal; the ones with $`\Omega(d)`$ even are $`d=1,4,6,10,15,22,58,60,210,330,462`$ (`code/forms.log`). For these $`d`$ every reduced form is $`Ax^2+Cy^2`$ with $`AC=d`$, so $`\Omega(AC)`$ is even, and the primes of $`AC`$ are at most $`29`$. Let $`p\nmid 2d`$ be a prime with $`\left(\frac{-d}{p}\right)=1`$. Then $`p`$ is represented by a primitive form of discriminant $`-4d`$, hence by one of the reduced forms $`Ax^2+Cy^2`$. Since $`p`$ is prime and $`p>d\ge C\ge A`$, both $`x`$ and $`y`$ are nonzero. For $`d=1`$ the condition is $`p\equiv1\pmod4`$. Thus every prime $`p>3\cdot10^7`$ not in $`R`$ has a representation as in the previous paragraph, and $`n=cp`$ has a good pair. ◻

</div>

<div class="remark">

*Remark 3*. The script `code/cover.py` searches representations $`p=Ax^2+Cy^2`$ directly for all primes $`59\le p\le3\cdot10^5`$; it agrees with the Legendre symbol prediction in every case. In this range $`403`$ of $`25981`$ primes are in $`R`$; the smallest are $`163, 907, 1151, 1559, 2347`$. By the Chebotarev density theorem, $`R`$ is infinite. So a finite list of diagonal forms cannot complete the proof.

</div>

## References

\[1\]  
A. Gica, *Class numbers, Ono invariants and some interesting primes*, arXiv:2401.10930.
