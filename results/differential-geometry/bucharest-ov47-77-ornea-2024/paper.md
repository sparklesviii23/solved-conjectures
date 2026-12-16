# Every linear Hopf manifold carries a non-degenerate holomorphic Poisson structure

**Pomirleanu Vlad-Andrei** · George Emil Palade University of Medicine, Pharmacy, Science, and Technology of Târgu Mureș · December 2026

PDF: [`paper.pdf`](paper.pdf) · source: [`paper.tex`](paper.tex)

## Abstract

In Question 47.77 of their book, Ornea and Verbitsky ask which Hopf manifolds of complex dimension $`>2`$ admit a holomorphic Poisson structure of maximal rank somewhere, and in particular whether a linear Hopf manifold $`(\mathbb C^{2n}\setminus0)/\langle A\rangle`$ with $`A`$ a symplectic homothety does. We show that every linear Hopf manifold $`(\mathbb C^m\setminus0)/\langle A\rangle`$ carries a holomorphic Poisson structure of rank $`2\lfloor m/2\rfloor`$ on a dense open set. The Poisson structure is a sum of wedge products of pairwise commuting linear vector fields $`z\mapsto Bz`$, with $`B`$ in a commutative algebra of matrices that contains $`A`$ and has a cyclic vector. Part 2 of the question (quasi-regular Vaisman manifolds) and non-linear Hopf manifolds are not treated.

## The question

A holomorphic Poisson structure on a compact complex manifold is non-degenerate if it has maximal rank somewhere \[1, Question 47.77\]. The book observes that the classical Hopf manifold $`(\mathbb C^{2n}\setminus0)/\langle\lambda\,\mathrm{Id}\rangle`$ carries the non-degenerate Poisson structure $`\sum_i p_iq_i\,\partial_{p_i}\wedge\partial_{q_i}`$, and asks: *Let $`H:=(\mathbb C^{2n}\setminus0)/\langle A\rangle`$ be a linear Hopf manifold, with $`A`$ acting on $`\mathbb C^{2n}`$ by a symplectic homothety. Will $`H`$ be holomorphic Poisson?* More generally, *it is not clear which of the Hopf manifolds admit a non-degenerate Poisson structure in complex dimension $`>2`$*.

## The construction

<div id="lem:comm" class="lemma">

**Lemma 1**. *Let $`X_1,\dots,X_{2k}`$ be pairwise commuting holomorphic vector fields. Then $`\pi=\sum_{i=1}^kX_{2i-1}\wedge X_{2i}`$ is a holomorphic Poisson bivector.*

</div>

<div class="proof">

*Proof.* The Schouten bracket is a biderivation, so $`[\pi,\pi]`$ is a sum of terms each containing a factor $`[X_a,X_b]=0`$. ◻

</div>

<div class="theorem">

**Theorem 2**. *Let $`A\in GL(m,\mathbb C)`$ have all eigenvalues of modulus $`>1`$, and $`H_A=(\mathbb C^m\setminus0)/\langle A\rangle`$. Then $`H_A`$ carries a holomorphic Poisson structure of rank $`2\lfloor m/2\rfloor`$ on a dense open subset. In particular, every linear Hopf manifold of even dimension, including those defined by symplectic homotheties, admits a non-degenerate holomorphic Poisson structure.*

</div>

<div class="proof">

*Proof.* Choose coordinates in which $`A=J_1\oplus\dots\oplus J_r`$ is in Jordan form, with $`J_i`$ a single Jordan block of size $`k_i`$. Let $`\mathcal C=\mathbb C[J_1]\oplus\dots\oplus\mathbb C[J_r]`$, the algebra of block-diagonal matrices whose $`i`$-th block is a polynomial in $`J_i`$. It is commutative, contains $`A`$, and has dimension $`\sum k_i=m`$, since $`\mathbb C[J_i]`$ has dimension $`k_i`$. Each $`\mathbb C[J_i]`$ has a cyclic vector $`c_i\in\mathbb C^{k_i}`$, the last standard basis vector. So for $`c=(c_1,\dots,c_r)`$ the map $`\mathcal C\to\mathbb C^m`$, $`B\mapsto Bc`$, is an isomorphism. The set $`U`$ of $`z`$ with $`B\mapsto Bz`$ injective on $`\mathcal C`$ is therefore a non-empty Zariski open subset of $`\mathbb C^m`$, and it is $`A`$-invariant because $`A`$ is invertible and commutes with $`\mathcal C`$.

Let $`B_1,\dots,B_m`$ be a basis of $`\mathcal C`$, and $`X_j`$ the linear vector field $`X_j(z)=B_jz`$. For linear vector fields, $`[Bz,Cz]=(CB-BC)z=0`$, so the $`X_j`$ pairwise commute. They are $`A`$-invariant: $`(A_*X_j)(Az)=AB_jz=B_jAz=X_j(Az)`$. By Lemma <a href="#lem:comm" data-reference-type="ref" data-reference="lem:comm">1</a>, $`\pi=\sum_{i=1}^{\lfloor m/2\rfloor}X_{2i-1}\wedge X_{2i}`$ is an $`A`$-invariant holomorphic Poisson bivector on $`\mathbb C^m\setminus0`$, which descends to $`H_A`$. At $`z\in U`$ the vectors $`X_1(z),\dots,X_m(z)`$ form a basis of $`\mathbb C^m`$, so $`\pi(z)`$ has rank $`2\lfloor m/2\rfloor`$. The image of $`U\setminus0`$ in $`H_A`$ is dense and open. ◻

</div>

<div class="remark">

*Remark 3*. For $`A=\lambda\,\mathrm{Id}`$ and $`\mathcal C`$ the diagonal matrices, the construction gives $`\sum z_{2i-1}z_{2i}\,\partial_{z_{2i-1}}\wedge\partial_{z_{2i}}`$, the book’s example. For a symplectic homothety $`A=\lambda S`$, $`S\in Sp(2n,\mathbb C)`$, it gives a non-degenerate Poisson structure, which answers the first part of the question positively. The structures are degenerate along a hypersurface, consistent with the absence of holomorphic symplectic structures on Hopf manifolds. Hopf manifolds defined by non-linear (resonant) contractions and the second part of Question 47.77, on quasi-regular Vaisman manifolds, are not addressed.

</div>

## References

\[1\]  
L. Ornea and M. Verbitsky, *Principles of Locally Conformally Kähler Geometry*, arXiv:2208.07188 (v6, 2024).
