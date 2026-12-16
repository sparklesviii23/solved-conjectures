# The left edge of the Z-game triangle is squarefree for the first $`2^{19}+1`$ terms

**Pomirleanu Vlad-Andrei** · George Emil Palade University of Medicine, Pharmacy, Science, and Technology of Târgu Mureș · December 2026

PDF: [`paper.pdf`](paper.pdf) · source: [`paper.tex`](paper.tex)

## Abstract

Cobeli, Prunescu and Zaharescu conjectured that the left edge of the triangle generated from $`1,2,3,\dots`$ by the rule $`Z(a,b)=ab/\gcd(a,b)^2`$ contains only squarefree numbers. They checked $`8200`$ terms and proved that the exponent of $`2`$ is always at most $`1`$. We check the first $`524289=2^{19}+1`$ terms. A short reduction shows that only the $`128`$ primes $`p`$ with $`p^2\le 524289`$ need a computation, and each one is a Gilbreath triangle of small integers. The conjecture stays open.

## Statement

Let $`t_{1,k}=k`$ and $`t_{j,k}=Z(t_{j-1,k},t_{j-1,k+1})`$ with $`Z(a,b)=ab/\gcd(a,b)^2`$, and let $`W(m)=t_{m,1}`$.

<div class="conjecture">

**Conjecture 1** (\[1, Conjecture 2\]). $`W(m)`$ is squarefree for every $`m\ge1`$.

</div>

## Reduction

For a prime $`p`$, $`v_p(Z(a,b))=|v_p(a)-v_p(b)|`$. So the array $`v_p(t_{j,k})`$ is the Gilbreath triangle (iterated absolute differences) of the sequence $`a_n=v_p(n)`$ \[1\]. The conjecture says that the left edge of each of these triangles takes only the values $`0`$ and $`1`$.

<div class="lemma">

**Lemma 2**. *Let $`m\ge1`$. If $`p^2>m`$, then $`v_p(W(m))\le1`$.*

</div>

<div class="proof">

*Proof.* $`W(m)`$ depends only on $`a_1,\dots,a_m`$. Since $`|x-y|\le\max(x,y)`$ for $`x,y\ge0`$, each entry of the triangle is at most the maximum of the entries of the first row. If $`p^2>m`$, then $`a_n=v_p(n)\le1`$ for $`n\le m`$. ◻

</div>

## Computation

The program `code/edge.c` computes the Gilbreath triangle of $`(v_p(n))_{n\le N}`$ in place with one byte per entry and reports the largest left-edge value. The script `code/run.sh` runs it for $`N=524289`$ and all $`128`$ primes $`p\le 724`$, which are the primes with $`p^2\le N`$. For every such prime the left edge takes only the values $`0`$ and $`1`$ (`code/edge_N524289.log`). With the lemma:

<div class="theorem">

**Theorem 3**. *$`W(m)`$ is squarefree for $`1\le m\le 524289`$.*

</div>

As a cross-check, a direct big-integer computation of the triangle for $`m\le1200`$ (`../bucharest-numtheory-3-cobeli-2014/code/wvals.py`) agrees with the per-prime computation.

## Limits

No proof is given for odd primes. In the data, the regions where $`v_p(t_{j,k})\ge2`$ die out after a few rows, but we have no argument that bounds them for all rows.

## References

\[1\]  
C. Cobeli, M. Prunescu and A. Zaharescu, *A growth model based on the arithmetic Z-game*, arXiv:1511.04315.
