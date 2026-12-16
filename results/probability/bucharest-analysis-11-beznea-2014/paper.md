# $`U_\alpha u=uU_\alpha1`$ alone does not imply invariance: a three-state example

**Pomirleanu Vlad-Andrei** · George Emil Palade University of Medicine, Pharmacy, Science, and Technology of Târgu Mureș · December 2026

PDF: [`paper.pdf`](paper.pdf) · source: [`paper.tex`](paper.tex)

## Abstract

Beznea, Cîmpean and Röckner showed that $`u\in L^p(E,m)`$ is $`\mathcal U`$-invariant if and only if $`U_\alpha u=uU_\alpha1`$ and $`U^*_\alpha u=uU^*_\alpha1`$, and asked whether the first condition alone suffices. It does not. A sub-Markovian resolvent on three points with a sub-invariant measure of full support carries a function satisfying $`U_\alpha u=uU_\alpha1`$ for every $`\alpha>0`$ which is not $`\mathcal U`$-invariant.

## The question

Let $`\mathcal U=(U_\alpha)_{\alpha>0}`$ be a sub-Markovian resolvent of kernels and $`m`$ a $`\mathcal U`$-sub-invariant $`\sigma`$-finite measure. A function $`v`$ is $`\mathcal U`$-invariant if $`U_\alpha(vf)=vU_\alpha f`$ $`m`$-a.e. for all $`\alpha>0`$ and bounded $`f\ge0`$ \[1, Section 2\]. By \[1, Theorem 2.27\], $`u\in L^p`$ is $`\mathcal U`$-invariant iff $`U_\alpha u=uU_\alpha1`$ and $`U^*_\alpha u=uU^*_\alpha1`$; for indicator functions the first identity suffices.

<div class="conjecture">

**Conjecture 1** (\[1, Remark 2.28 iii)\]). For $`u\in L^p(E,m)`$, $`1\le p\le\infty`$, is $`U_\alpha u=uU_\alpha1`$ $`m`$-a.e. enough for $`u`$ to be $`\mathcal U`$-invariant?

</div>

## The example

Let $`E=\{1,2,3\}`$, $`m=(1,1,1)`$, and let $`U_\alpha=(\alpha-L)^{-1}`$ with
``` math
L=\begin{pmatrix}-2&1&1\\0&-1&0\\0&0&-1\end{pmatrix},
```
the generator of the chain that jumps from $`1`$ to $`2`$ or $`3`$ at rate $`1`$ each and is killed at rate $`1`$ in $`2`$ and $`3`$. $`L`$ has nonnegative off-diagonal entries and row sums $`\le0`$, so $`\mathcal U`$ is a sub-Markovian resolvent of kernels (it is the resolvent of a right process); $`mL=(-2,0,0)\le0`$, so $`m`$ is sub-invariant.

<div class="theorem">

**Theorem 2**. *Let $`u=(0,1,-1)`$. Then $`U_\alpha u=uU_\alpha1`$ for all $`\alpha>0`$, but $`u`$ is not $`\mathcal U`$-invariant.*

</div>

<div class="proof">

*Proof.* States $`2,3`$ are absorbing for the motion, so $`U_\alpha(2,\cdot)=(\alpha+1)^{-1}\delta_2`$, $`U_\alpha(3,\cdot)=(\alpha+1)^{-1}\delta_3`$ and the identity holds at $`2,3`$. Swapping $`2`$ and $`3`$ preserves $`L`$, hence $`U_\alpha(1,2)=U_\alpha(1,3)`$ and $`U_\alpha u(1)=U_\alpha(1,2)-U_\alpha(1,3)=0=u(1)U_\alpha1(1)`$. For $`f=1_{\{2\}}`$, $`U_\alpha(uf)(1)=U_\alpha(1,2)>0=u(1)U_\alpha f(1)`$, so $`u`$ is not invariant. ◻

</div>

Consistently with \[1, Theorem 2.27\], the dual identity fails: $`U^*_\alpha=U_\alpha^{T}`$ here, and $`U^*_\alpha u(2)=U_\alpha(1,2)\cdot0+U_\alpha(2,2)\ne u(2)U^*_\alpha1(2)`$. `code/check.py` verifies all statements in exact arithmetic for several $`\alpha`$.

## Remarks

The mechanism is general: $`U_\alpha u=uU_\alpha1`$ only says that $`u(x)`$ is a $`U_\alpha(x,\cdot)`$-weighted average of $`u`$, which a non-constant $`u`$ can satisfy along branching transitions; invariance forces $`u`$ to be constant along transitions. For two-valued $`u`$ (indicators) averaging and constancy coincide, which explains the positive result for sets.

## References

\[1\]  
L. Beznea, I. Cîmpean, M. Röckner, Irreducible recurrence, ergodicity, and extremality of invariant measures for resolvents, arXiv:1409.6492.
