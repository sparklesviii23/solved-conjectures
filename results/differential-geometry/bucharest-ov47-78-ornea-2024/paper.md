# An irregular Vaisman surface with a non-degenerate holomorphic Poisson structure

**Pomirleanu Vlad-Andrei** · George Emil Palade University of Medicine, Pharmacy, Science, and Technology of Târgu Mureș · December 2026

PDF: [`paper.pdf`](paper.pdf) · source: [`paper.tex`](paper.tex)

## Abstract

Ornea and Verbitsky ask whether a Vaisman manifold carrying a non-degenerate holomorphic Poisson structure can be irregular (Question 47.78 of their book). We note that the answer is positive already for surfaces. The diagonal Hopf surface $`(\mathbb C^2\setminus0)/\langle\operatorname{diag}(2,3)\rangle`$ is Vaisman and irregular, and the bivector $`z_1z_2\,\partial_{z_1}\wedge\partial_{z_2}`$ descends to it as a holomorphic Poisson structure of maximal rank on a dense open set. The same works for every diagonal Hopf surface $`H_{\alpha,\beta}`$ with $`\alpha^m\neq\beta^n`$ for all $`m,n\ge1`$.

## The question

A holomorphic Poisson structure on a compact complex manifold is called non-degenerate if it has maximal rank somewhere \[1, Question 47.77\]. The book notes that holomorphic symplectic structures are incompatible with Vaisman structures in higher dimension, so a Poisson structure on a Vaisman manifold must have singularities, and asks:

> Question 47.78. Let $`M`$ be a Vaisman manifold equipped with a non-degenerate Poisson structure. Can $`M`$ be irregular?

A Vaisman manifold is quasi-regular if the leaves of its canonical foliation are compact, and irregular otherwise.

## The example

For complex numbers $`\alpha,\beta`$ with $`|\alpha|,|\beta|>1`$, let $`H_{\alpha,\beta}=(\mathbb C^2\setminus0)/\langle A\rangle`$ with $`A=\operatorname{diag}(\alpha,\beta)`$, the diagonal Hopf surface.

<div class="theorem">

**Theorem 1**. *If $`\alpha^m\ne\beta^n`$ for all integers $`m,n\ge1`$ (for instance $`\alpha=2`$, $`\beta=3`$), then $`H_{\alpha,\beta}`$ is an irregular Vaisman surface carrying a holomorphic Poisson structure that is non-degenerate on the dense open set $`\{z_1z_2\ne0\}`$.*

</div>

<div class="proof">

*Proof.* *Vaisman.* Diagonal Hopf surfaces admit Vaisman metrics (\[1, Ch. 25\], \[2\]).

*Irregular.* On diagonal Hopf surfaces, quasi-regularity of the canonical foliation is equivalent to the surface being elliptic, which is equivalent to $`\alpha^m=\beta^n`$ for some $`m,n\ge1`$ (\[1, Ch. 11, notes\], after Kodaira). By hypothesis this fails, so $`H_{\alpha,\beta}`$ is irregular. For $`\alpha=2`$, $`\beta=3`$: $`2^m=3^n`$ has no solution with $`m,n\ge1`$.

*Poisson structure.* On $`\mathbb C^2\setminus0`$ put $`\pi=z_1z_2\,\partial_{z_1}\wedge\partial_{z_2}`$. Every holomorphic bivector on a complex surface is Poisson, since $`[\pi,\pi]`$ is a $`3`$-vector. The linear map $`A`$ pushes $`\partial_{z_1}\wedge\partial_{z_2}`$ to $`\alpha\beta\,\partial_{z_1}\wedge\partial_{z_2}`$, so $`(A_*\pi)(Az)=\alpha\beta\,z_1z_2\,\partial_{z_1}\wedge\partial_{z_2}=\pi(Az)`$, because $`(Az)_1(Az)_2=\alpha\beta z_1z_2`$. Hence $`\pi`$ is $`A`$-invariant and descends to $`H_{\alpha,\beta}`$. It has rank $`2`$, the maximal rank, exactly where $`z_1z_2\ne0`$, a dense open set. ◻

</div>

<div class="remark">

*Remark 2*. The same construction gives non-degenerate Poisson structures on diagonal Hopf manifolds $`(\mathbb C^{2n}\setminus0)/\langle\operatorname{diag}(\alpha_1,\dots,\alpha_{2n})\rangle`$, using the log-canonical bivector $`\sum_{i=1}^n z_{2i-1}z_{2i}\,\partial_{z_{2i-1}}\wedge\partial_{z_{2i}}`$. It is Poisson because log-canonical bivectors $`\sum c_{ij}z_iz_j\partial_{z_i}\wedge\partial_{z_j}`$ always are, invariant for the same reason as above, and of rank $`2n`$ where all $`z_i\ne0`$. Diagonal Hopf manifolds are Vaisman, and for generic $`\alpha_i`$ they are irregular. The book’s discussion around Question 47.77 suggests that the authors are mainly interested in non-diagonal (symplectic) homotheties in higher dimension, which this example does not address.

</div>

## References

\[1\]  
L. Ornea and M. Verbitsky, *Principles of Locally Conformally Kähler Geometry*, arXiv:2208.07188 (v6, 2024).

\[2\]  
F. A. Belgun, On the metric structure of non-Kähler complex surfaces, Math. Ann. 317 (2000), 1–40.
