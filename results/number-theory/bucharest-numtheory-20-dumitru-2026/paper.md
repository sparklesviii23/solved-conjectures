# Laurberg’s conjecture on nonzero Delannoy residues: exact certificates for further prime powers

**Pomirleanu Vlad-Andrei** · George Emil Palade University of Medicine, Pharmacy, Science, and Technology of Târgu Mureș · December 2026

PDF: [`paper.pdf`](paper.pdf) · source: [`paper.tex`](paper.tex)

## Abstract

Laurberg conjectured that, for a prime $`p`$ and $`e\ge1`$, the number $`N_{p^e}(r)`$ of Delannoy numbers $`D_{m,n}`$, $`0\le m,n<p^r`$, with $`D_{m,n}\not\equiv0\pmod{p^e}`$ is eventually $`c_p^{\,r}`$ times a polynomial in $`r`$ of degree $`e-1`$, where $`c_p^{\,r}=N_p(r)`$. Dumitru and Prunescu proved the case $`p=3`$, $`e=3`$. We give exact certificates, in the same automaton framework, for the cases listed in Table <a href="#t" data-reference-type="ref" data-reference="t">1</a>, among them $`e=2`$ for $`p=3,5,7,11`$. Each certificate is a finite computation: a reachable state set of rational functions modulo $`p^e`$, its Moore minimisation, and an exact linear-recurrence identity. The general conjecture stays open.

## The question

$`D_{m,n}`$ is defined by $`D_{m,0}=D_{0,n}=1`$ and $`D_{m,n}=D_{m-1,n}+D_{m,n-1}+D_{m-1,n-1}`$; its generating function is $`1/Q`$ with $`Q=1-X-Y-XY`$.

<div class="conjecture">

**Conjecture 1** (Laurberg, quoted in \[1, Section 13\]). For every prime $`p`$ and $`e\ge1`$ there is a polynomial $`\pi_{p,e}`$ of degree $`e-1`$ with $`N_{p^e}(r)=N_p(r)\,\pi_{p,e}(r)`$ for all large $`r`$ (for $`p=2`$ the multiplier is constant, since every $`D_{m,n}`$ is odd).

</div>

By the Lucas property of $`D`$ modulo $`p`$, $`N_p(r)=c_p^{\,r}`$ with $`c_p=\#\{0\le a,b<p:D_{a,b}\not\equiv0\pmod p\}`$.

## The certificate

Let $`R=\mathbb Z/p^e`$ and $`d=p^{e-1}`$. In $`R[X,Y]`$ one has $`Q^{p^e}=Q(X^p,Y^p)^{d}`$. Write $`1/Q=P_0/Q^{d}`$ with $`P_0=Q^{d-1}`$. For $`0\le i,j<p`$ let $`\Lambda_{i,j}\bigl(\sum f_{a,b}X^aY^b\bigr)=\sum f_{pa+i,pb+j}X^aY^b`$. Then
``` math
\Lambda_{i,j}\Bigl(\frac{P}{Q^{d}}\Bigr)=\frac{\Lambda_{i,j}\bigl(P\,Q^{p^e-d}\bigr)}{Q^{d}},
```
and the numerator has degree at most $`d`$ in each variable when $`P`$ has. So the numerators reachable from $`P_0`$ form a finite automaton; reading the base-$`p`$ digit pairs of $`(m,n)`$, least significant first, ends in a state $`P`$ with $`P(0,0)\equiv D_{m,n}\pmod{p^e}`$. After Moore minimisation for the output $`[P(0,0)\ne0]`$ we have $`S`$ states and $`N_{p^e}(r)=u^{\mathsf T}A^rv`$ with an $`S\times S`$ transition-count matrix $`A`$. Hence $`a_r=N_{p^e}(r)`$ satisfies a linear recurrence of order $`S`$, and so does $`b_r=\sum_{k=0}^e\binom ek(-c_p)^{e-k}a_{r+k}`$. If $`b_r=0`$ for $`S`$ consecutive $`r\ge r_0`$, then $`b_r=0`$ for all $`r\ge r_0`$, so $`a_r=c_p^{\,r}\pi(r)`$ with $`\deg\pi\le e-1`$ for $`r\ge r_0`$. $`\pi`$ is then read off from $`e`$ values, and its leading coefficient is checked to be nonzero.

## Results

| $`p`$ | $`e`$ | reachable | minimal $`S`$ | $`c_p`$ | $`N_{p^e}(r)`$ for $`r\ge r_0`$ |
|---:|---:|---:|---:|---:|:---|
| 3 | 2 | 58 | 8 | 8 | $`8^r(\tfrac{63}{64} + \tfrac{3}{32}r)`$, $`r\ge2`$ |
| 5 | 2 | 505 | 27 | 21 | $`21^r(\tfrac{8683}{9261} + \tfrac{1696}{9261}r)`$, $`r\ge2`$ |
| 7 | 2 | 1730 | 44 | 44 | $`44^r(\tfrac{20815}{21296} + \tfrac{2369}{21296}r)`$, $`r\ge2`$ |
| 3 | 3 | 1362 | 38 | 8 | $`8^r(\tfrac{3993}{4096} + \tfrac{471}{4096}r + \tfrac{9}{2048}r^2)`$, $`r\ge4`$ |
| 11 | 2 | 11342 | 112 | 112 | $`112^r(\tfrac{5451}{5488} + \tfrac{13899}{175616}r)`$, $`r\ge2`$ |

Certified cases. The row $`(3,3)`$ reproduces \[1, Theorem 12.1\]: $`8^{r-4}(18r^2+471r+3993)`$ for $`r\ge4`$, with the same 1362 reachable states. {#t}

<div class="theorem">

**Theorem 2**. *Laurberg’s conjecture holds, with the formulas of Table <a href="#t" data-reference-type="ref" data-reference="t">1</a>, for the pairs $`(p,e)`$ listed there.*

</div>

## Limits

No uniform argument in $`p`$ or $`e`$ is given. The state counts grow quickly with $`p^e`$; a proof for all $`p`$ at $`e=2`$ would need a description of $`D_{m,n}`$ modulo $`p^2`$ in terms of digits.

## Replay

`python3 -I code/dela.py p e` (pure Python, exact).

## References

\[1\]  
B. Dumitru and M. Prunescu, Automatic $`n`$-dimensional recurrences over finite $`p`$-groups with negative predecessor coordinates, arXiv:2611.17358 (2026).
