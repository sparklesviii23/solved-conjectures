# A non-Vaisman LCK surface with potential carrying a non-degenerate holomorphic Poisson structure

**Pomirleanu Vlad-Andrei** · George Emil Palade University of Medicine, Pharmacy, Science, and Technology of Târgu Mureș · December 2026

PDF: [`paper.pdf`](paper.pdf) · source: [`paper.tex`](paper.tex)

## Abstract

Ornea and Verbitsky ask whether a non-Vaisman LCK manifold with potential can support a non-degenerate holomorphic Poisson structure (Question 47.79 of their book). The answer is positive. On the non-diagonal Hopf surface $`(\mathbb C^2\setminus0)/\langle A\rangle`$, $`A=\begin{pmatrix}\lambda&1\\0&\lambda\end{pmatrix}`$, $`|\lambda|>1`$, the bivector $`z_2^2\,\partial_{z_1}\wedge\partial_{z_2}`$ is invariant and has maximal rank on the dense set $`\{z_2\ne0\}`$.

## The question

> Question 47.79 \[1\]. Can a non-Vaisman LCK manifold with potential support a non-degenerate holomorphic Poisson structure? What about other LCK manifolds?

Here non-degenerate means of maximal rank somewhere \[1, Question 47.77\].

## The example

<div class="theorem">

**Theorem 1**. *Let $`\lambda\in\mathbb C`$, $`|\lambda|>1`$, $`A=\begin{pmatrix}\lambda&1\\0&\lambda\end{pmatrix}`$, and $`H=(\mathbb C^2\setminus0)/\langle A\rangle`$. Then $`H`$ is a non-Vaisman LCK manifold with potential, and $`\pi=z_2^2\,\partial_{z_1}\wedge\partial_{z_2}`$ descends to a holomorphic Poisson structure on $`H`$ of rank $`2`$ on the dense open set $`\{z_2\ne0\}`$.*

</div>

<div class="proof">

*Proof.* All linear Hopf manifolds are LCK with potential \[1, §15.2.2\]. A Hopf surface defined by a non-diagonalizable linear map is non-diagonal, and non-diagonal Hopf surfaces are not Vaisman \[1, Ch. 39\].

Since $`A(z_1,z_2)=(\lambda z_1+z_2,\ \lambda z_2)`$, we have $`(Az)_2^2=\lambda^2z_2^2`$, and $`A_*(\partial_{z_1}\wedge\partial_{z_2})=\det(A)\,\partial_{z_1}\wedge\partial_{z_2}=\lambda^2\,\partial_{z_1}\wedge\partial_{z_2}`$. Hence $`(A_*\pi)(Az)=\lambda^2z_2^2\,\partial_{z_1}\wedge\partial_{z_2}=\pi(Az)`$, so $`\pi`$ is $`A`$-invariant and descends to $`H`$. On a surface every holomorphic bivector is Poisson, and $`\pi`$ has rank $`2`$ exactly where $`z_2\ne0`$. ◻

</div>

<div class="remark">

*Remark 2*. The book points out that holomorphic Poisson structures exist on primary Hopf surfaces (Pym), and asks about higher dimension in Question 47.77. The surface case of Question 47.79 is therefore settled by an explicit example. A higher-dimensional non-Vaisman example is obtained in the same way on $`(\mathbb C^{2n}\setminus0)/\langle A\rangle`$, with $`A`$ having a $`2\times2`$ Jordan block $`J_\lambda`$ on $`(z_1,z_2)`$ and diagonal entries $`\alpha_3,\dots,\alpha_{2n}`$ on the remaining coordinates. Take $`\pi=z_2^2\,\partial_{z_1}\wedge\partial_{z_2}+\sum_{i=2}^{n}z_{2i-1}z_{2i}\,\partial_{z_{2i-1}}\wedge\partial_{z_{2i}}`$. Each summand is $`A`$-invariant, the summands involve disjoint sets of variables, so $`[\pi,\pi]=0`$, and the rank is $`2n`$ where $`z_2\prod_{j\ge3}z_j\ne0`$. The manifold is non-Vaisman because $`A`$ is not diagonalizable.

</div>

## References

\[1\]  
L. Ornea and M. Verbitsky, *Principles of Locally Conformally Kähler Geometry*, arXiv:2208.07188 (v6, 2024).
