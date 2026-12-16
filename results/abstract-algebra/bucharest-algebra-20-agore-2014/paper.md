# $`\mathfrak{gl}(n+1,k)`$ is a bicrossed product of $`\mathfrak{gl}(n,k)`$ and a solvable Lie algebra: an answer to a question of Agore and Militaru

**Pomirleanu Vlad-Andrei** · George Emil Palade University of Medicine, Pharmacy, Science, and Technology of Târgu Mureș · December 2026

PDF: [`paper.pdf`](paper.pdf) · source: [`paper.tex`](paper.tex)

## Abstract

Agore and Militaru asked whether there is a Lie algebra $`\mathfrak h`$ and a matched pair $`(\mathfrak{gl}(n,k),\mathfrak h,\triangleright,\triangleleft)`$ with $`\mathfrak{gl}(n,k)\bowtie\mathfrak h\cong\mathfrak{gl}(n+1,k)`$, and they found such a complement unlikely. We show that the answer is yes, for every $`n\ge1`$ and every field $`k`$. The canonical copy of $`\mathfrak{gl}(n,k)`$ in $`\mathfrak{gl}(n+1,k)`$ has an explicit complement that is a solvable Lie subalgebra of dimension $`2n+1`$.

## Question

<div class="conjecture">

**Conjecture 1** (\[1, Question 1\]). Let $`n\ge2`$. Does there exist a Lie algebra $`\mathfrak h`$ and a matched pair of Lie algebras $`(\mathfrak{gl}(n,k),\mathfrak h,\triangleright,\triangleleft)`$ such that $`\mathfrak{gl}(n,k)\bowtie\mathfrak h\cong\mathfrak{gl}(n+1,k)`$?

</div>

By the factorization theorem \[2, Proposition 8.3.2\], used in \[1\], if a Lie algebra $`L`$ is the direct sum, as a vector space, of two Lie subalgebras $`\mathfrak g`$ and $`\mathfrak h`$, then there is a matched pair $`(\mathfrak g,\mathfrak h,\triangleright,\triangleleft)`$ with $`L\cong\mathfrak g\bowtie\mathfrak h`$. So it is sufficient to find a Lie subalgebra complement of $`\mathfrak{gl}(n,k)`$ in $`\mathfrak{gl}(n+1,k)`$.

## The complement

Let $`N=n+1`$, let $`E_{ij}`$ be the matrix units and $`e_i`$ the standard basis vectors of $`k^N`$. The canonical $`\mathfrak{gl}(n,k)`$ is $`\{Y\in\mathfrak{gl}(N,k):Ye_N=0,\ e_N^{\mathsf T}Y=0\}`$. Let
``` math
\mathfrak h=\operatorname{span}\{E_{1j}:1\le j\le N\}\oplus\operatorname{span}\{E_{iN}:2\le i\le N\},\qquad \dim\mathfrak h=2n+1 .
```

<div class="lemma">

**Lemma 2**. *$`\mathfrak h`$ is a solvable Lie subalgebra.*

</div>

<div class="proof">

*Proof.* $`[E_{1j},E_{1l}]=\delta_{j1}E_{1l}-\delta_{l1}E_{1j}`$, $`[E_{iN},E_{lN}]=\delta_{Nl}E_{iN}-\delta_{Ni}E_{lN}`$ and $`[E_{1j},E_{iN}]=\delta_{ji}E_{1N}`$ for $`i\ge2`$ (because $`E_{iN}E_{1j}=0`$ when $`N\ge2`$). All lie in $`\mathfrak h`$. The derived algebra lies in $`D=\operatorname{span}\{E_{1j}:j\ge2\}+\operatorname{span}\{E_{iN}:2\le i\le N-1\}`$. By the same formulas $`[D,D]\subseteq kE_{1N}`$ and $`[E_{1N},D]=0`$, so $`D`$ is nilpotent and $`\mathfrak h`$ is solvable. ◻

</div>

Let $`T=I+E_{N1}`$, so $`T^{-1}=I-E_{N1}`$, and $`\mathfrak h'=T\mathfrak hT^{-1}`$, a Lie subalgebra isomorphic to $`\mathfrak h`$.

<div class="theorem">

**Theorem 3**. *$`\mathfrak{gl}(N,k)=\mathfrak{gl}(n,k)\oplus\mathfrak h'`$ as vector spaces. Hence $`\mathfrak{gl}(n+1,k)\cong\mathfrak{gl}(n,k)\bowtie\mathfrak h`$ for a suitable matched pair, for every $`n\ge1`$ and every field $`k`$.*

</div>

<div class="proof">

*Proof.* Since $`n^2+2n+1=N^2`$, it suffices to show $`\mathfrak{gl}(n,k)\cap\mathfrak h'=0`$. Let $`Y=TXT^{-1}`$ with $`X\in\mathfrak h`$, and write $`X=e_1a^{\mathsf T}+be_N^{\mathsf T}`$ with $`a,b\in k^N`$, $`b_1=0`$. Since $`T^{-1}e_N=e_N`$, $`Ye_N=T(Xe_N)=T(a_Ne_1+b)`$; so $`Ye_N=0`$ gives $`b=0`$ and $`a_N=0`$. Since $`e_N^{\mathsf T}T=(e_1+e_N)^{\mathsf T}`$, $`e_N^{\mathsf T}Y=(e_1+e_N)^{\mathsf T}XT^{-1}`$; with $`b=0`$, $`(e_1+e_N)^{\mathsf T}e_1a^{\mathsf T}=a^{\mathsf T}`$, so $`e_N^{\mathsf T}Y=0`$ gives $`a=0`$. Thus $`X=0`$. ◻

</div>

The script `code/explicit.py` checks closure of $`\mathfrak h'`$ and the direct sum over $`\mathbb F_p`$ for $`p\in\{2,3,5,7,1000003\}`$ and $`1\le n\le8`$.

<div class="remark">

*Remark 4*. The matched-pair actions are given by the factorization theorem; we do not write them out.

</div>

## References

\[1\]  
A. L. Agore and G. Militaru, *Bicrossed products, matched pair deformations and the factorization index for Lie algebras*, arXiv:1312.4018.

\[2\]  
S. Majid, *Foundations of Quantum Group Theory*, Cambridge University Press, 1995.
