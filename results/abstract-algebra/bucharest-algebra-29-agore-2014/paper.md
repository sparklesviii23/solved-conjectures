# A Frobenius Jacobi algebra with invertible Euler–Casimir element that is not semisimple

**Pomirleanu Vlad-Andrei** · George Emil Palade University of Medicine, Pharmacy, Science, and Technology of Târgu Mureș · December 2026

PDF: [`paper.pdf`](paper.pdf) · source: [`paper.tex`](paper.tex)

## Abstract

Agore and Militaru asked whether a finite dimensional Frobenius Jacobi algebra whose Euler–Casimir element is invertible has only completely reducible right Jacobi modules. With the definitions of their paper, the answer is negative. The field $`k`$ itself, with the zero bracket, is a Frobenius Jacobi algebra with Euler–Casimir element $`1`$, but the right Jacobi $`k`$-modules are the vector spaces with one arbitrary linear operator, and a nilpotent Jordan block of size $`2`$ gives a module that is not completely reducible. The same holds for every abelian Jacobi algebra $`k^n`$.

## The question

We use the definitions of \[1\]. A Jacobi algebra $`A`$ is a commutative unital algebra with a Lie bracket that satisfies $`[ab,c]=a[b,c]+[a,c]b-ab[1,c]`$. A *right Jacobi $`A`$-module* \[1, Definition 2.8\] is a vector space $`V`$ with a right $`A`$-module structure $`\triangleleft`$ and a right Lie module structure $`\leftharpoonup`$ such that
``` math
\begin{align}
x\leftharpoonup(ab)&=(x\leftharpoonup a)\triangleleft b+(x\leftharpoonup b)\triangleleft a-(x\leftharpoonup 1)\triangleleft(ab),\label{e8}\\
x\triangleleft[a,b]&=(x\triangleleft a)\leftharpoonup b-(x\leftharpoonup b)\triangleleft a+(x\triangleleft a)\triangleleft[1,b].\label{e9}
\end{align}
```
By \[1, Theorem 2.16\], a finite dimensional Jacobi algebra is Frobenius if and only if it has a pair $`(\nu,e=\sum e^1\otimes e^2)`$, with $`\nu`$ an integral, $`\sum ae^1\otimes e^2=\sum e^1\otimes e^2a`$ and $`\sum\nu(e^1)e^2=\sum e^1\nu(e^2)=1`$. The Euler–Casimir element is $`\omega_A=\sum e^1e^2`$.

<div class="conjecture">

**Conjecture 1** (Question 2 in \[1, Section 2\]). Let $`A`$ be a finite dimensional Frobenius Jacobi algebra such that $`\omega_A`$ is invertible in $`A`$. Is every right Jacobi $`A`$-module completely reducible?

</div>

## The answer

<div class="theorem">

**Theorem 2**. *Let $`A=k^n`$ $`(n\ge1)`$ with the zero bracket. Then $`A`$ is a Frobenius Jacobi algebra, $`\omega_A=1`$, and $`A`$ has a right Jacobi module of dimension $`2`$ that is not completely reducible.*

</div>

<div class="proof">

*Proof.* Let $`\epsilon_1,\dots,\epsilon_n`$ be the primitive idempotents. With the zero bracket every linear form is an integral, because both sides of $`\nu([a,b]c)=\nu(a[b,c])`$ are $`0`$. Let $`\nu(\epsilon_i)=1`$ for all $`i`$ and $`e=\sum_i\epsilon_i\otimes\epsilon_i`$. Then $`\sum_i a\epsilon_i\otimes\epsilon_i=\sum_ia_i\epsilon_i\otimes\epsilon_i=\sum_i\epsilon_i\otimes\epsilon_ia`$, and $`\sum_i\nu(\epsilon_i)\epsilon_i=1`$. So $`(\nu,e)`$ is a Jacobi–Frobenius pair and $`\omega_A=\sum_i\epsilon_i^2=1`$.

Let $`V=k^2`$ with basis $`f_0,f_1`$ and let $`L`$ be the operator $`L(f_1)=f_0`$, $`L(f_0)=0`$. Define $`x\triangleleft a=a_1x`$ (so $`V`$ is the right $`A`$-module through the projection to the first factor) and $`x\leftharpoonup a=a_1L(x)`$. The Lie algebra $`A`$ is abelian, and $`\leftharpoonup`$ is a Lie module because any two operators $`a_1L`$ and $`b_1L`$ commute. For <a href="#e8" data-reference-type="eqref" data-reference="e8">[e8]</a>: the left side is $`a_1b_1L(x)`$ and the right side is $`a_1b_1L(x)+a_1b_1L(x)-a_1b_1L(x)`$. For <a href="#e9" data-reference-type="eqref" data-reference="e9">[e9]</a>: all brackets are $`0`$, so the left side is $`0`$, and the right side is $`a_1b_1L(x)-b_1a_1L(x)+0=0`$. Hence $`V`$ is a right Jacobi $`A`$-module.

A subspace of $`V`$ is a submodule if and only if it is invariant under $`L`$ (the action $`\triangleleft`$ is by scalars). The line $`kf_0=\ker L`$ is a submodule. A complement would be a line $`kv`$ with $`v\notin kf_0`$ and $`L(v)\in kv`$; then $`v`$ is an eigenvector of the nilpotent operator $`L`$, so $`L(v)=0`$ and $`v\in\ker L=kf_0`$, a contradiction. So $`V`$ is not completely reducible. ◻

</div>

<div class="remark">

*Remark 3*. The obstruction comes from the Lie part: modules over an abelian Lie algebra are not completely reducible in general, and the compatibility conditions <a href="#e8" data-reference-type="eqref" data-reference="e8">[e8]</a>–<a href="#e9" data-reference-type="eqref" data-reference="e9">[e9]</a> do not exclude a nilpotent Lie action. A variant of the question that excludes such modules (for example, one that restricts to Jacobi algebras whose Lie algebra is semisimple) is not addressed here. The script `code/verify.py` checks the module axioms for $`n=2`$ with exact arithmetic.

</div>

## References

\[1\]  
A. L. Agore and G. Militaru, Jacobi and Poisson algebras, J. Noncommut. Geom. 9 (2015), arXiv:1406.3529.
