# The west edge of the Z-game triangle at $`2^g+1`$: a reduction to the squarefree conjecture and a proof for $`g\le19`$

**Pomirleanu Vlad-Andrei** · George Emil Palade University of Medicine, Pharmacy, Science, and Technology of Târgu Mureș · December 2026

PDF: [`paper.pdf`](paper.pdf) · source: [`paper.tex`](paper.tex)

## Abstract

Cobeli, Prunescu and Zaharescu conjectured that the west edge $`W`$ of the Z-game triangle satisfies $`W(2^g+1)=\mathrm{core}(2^g+1)`$, the squarefree part of $`2^g+1`$, and checked it for $`g\le13`$. We show that this conjecture follows from their Conjecture 2 (the west edge is squarefree), restricted to the rows $`2^g+1`$. With a computation of Conjecture 2 for the first $`2^{19}+1`$ rows, the conjecture holds for $`0\le g\le19`$.

## Statement

Let $`W(m)`$ be the left (west) edge of the triangle with first row $`1,2,3,\dots`$ and rule $`Z(a,b)=ab/\gcd(a,b)^2`$ \[1\].

<div class="conjecture">

**Conjecture 1** (\[1, Conjecture 3\]). For every $`g\ge0`$, $`W(2^g+1)=(2^g+1)/D_g`$, where $`D_g`$ is the largest square that divides $`2^g+1`$.

</div>

The text layer of the source loses the superscript; the exponent $`2^g`$ is confirmed by the examples of the paper, $`W(2^9+1)=W(3^3\cdot19)=57`$ and $`W(2^{10}+1)=41`$.

## Parity of the edge exponents

<div id="lem:par" class="lemma">

**Lemma 2**. *For every prime $`p`$ and $`j\ge1`$, $`v_p(W(j))\equiv\sum_{i=0}^{j-1}\binom{j-1}{i}v_p(i+1)\pmod2`$.*

</div>

<div class="proof">

*Proof.* The array $`v_p(t_{j,k})`$ is the Gilbreath triangle of $`a_n=v_p(n)`$ \[1\], so $`v_p(t_{j,k})=|v_p(t_{j-1,k})-v_p(t_{j-1,k+1})|`$. Since $`|x-y|\equiv x+y\pmod2`$, induction on $`j`$ gives $`v_p(t_{j,k})\equiv\sum_i\binom{j-1}{i}a_{k+i}\pmod 2`$. ◻

</div>

<div id="thm:red" class="theorem">

**Theorem 3**. *Let $`g\ge0`$. If $`W(2^g+1)`$ is squarefree, then $`W(2^g+1)=\mathrm{core}(2^g+1)`$.*

</div>

<div class="proof">

*Proof.* Let $`j=2^g+1`$. By Lucas’ theorem, $`\binom{2^g}{i}`$ is odd only for $`i=0`$ and $`i=2^g`$. By Lemma <a href="#lem:par" data-reference-type="ref" data-reference="lem:par">2</a>, $`v_p(W(j))\equiv v_p(1)+v_p(2^g+1)=v_p(2^g+1)\pmod2`$ for every prime $`p`$. If $`W(j)`$ is squarefree, $`v_p(W(j))\in\{0,1\}`$, so $`v_p(W(j))=v_p(2^g+1)\bmod 2`$ for all $`p`$. This is the prime factorization of $`\mathrm{core}(2^g+1)`$. ◻

</div>

<div class="corollary">

**Corollary 4**. *Conjecture 3 of \[1\] holds for $`0\le g\le19`$.*

</div>

<div class="proof">

*Proof.* $`W(m)`$ is squarefree for $`m\le2^{19}+1`$ (see the folder `B-CPZ-2`). Apply Theorem <a href="#thm:red" data-reference-type="ref" data-reference="thm:red">3</a>. ◻

</div>

The script `code/conj3.py` lists $`W(2^g+1)=\mathrm{core}(2^g+1)`$ for $`g\le19`$; for example $`g=9`$ gives $`57`$ and $`g=10`$ gives $`41`$, as in \[1\]. For all $`g`$ the conjecture stays open; by Theorem <a href="#thm:red" data-reference-type="ref" data-reference="thm:red">3</a> it follows from Conjecture 2 at the rows $`2^g+1`$.

## References

\[1\]  
C. Cobeli, M. Prunescu and A. Zaharescu, *A growth model based on the arithmetic Z-game*, arXiv:1511.04315.
