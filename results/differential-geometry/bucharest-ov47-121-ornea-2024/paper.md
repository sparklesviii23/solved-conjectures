# Compact LCK manifolds with potential are not complex parallelizable

**Pomirleanu Vlad-Andrei** · George Emil Palade University of Medicine, Pharmacy, Science, and Technology of Târgu Mureș · December 2026

PDF: [`paper.pdf`](paper.pdf) · source: [`paper.tex`](paper.tex)

## Abstract

Ornea and Verbitsky expect that a compact LCK manifold with potential is never complex parallelizable (Question 47.121 of \[1\]). We prove this for complex dimension $`n\ge3`$, using their description of the Stein completion of the Kähler $`\mathbb Z`$-cover as an affine algebraic cone. We also note that the case $`n=2`$ follows from Wang’s classification. The key point is that every holomorphic $`1`$-form on such a manifold vanishes on a fixed nowhere-vanishing holomorphic vector field. The second part of the question, whether any compact complex parallelizable manifold admits an LCK structure, is not settled here.

## The question

> Question 47.121 \[1\]. …In Exercise 27.27 it is shown that a compact Vaisman manifold cannot be complex parallelizable. We expect that an LCK manifold with potential is never complex parallelizable. It is unknown whether a compact complex parallelizable manifold can admit an LCK structure.

## Input from the theory of LCK manifolds with potential

Let $`M`$ be a compact LCK manifold with potential, $`\dim_{\mathbb C}M=n\ge3`$. We use the following facts from \[1, Ch. 14–16\].

1.  <span id="F1" data-label="F1"></span> The Kähler $`\mathbb Z`$-cover $`\tilde M`$ of $`M`$ has a Stein completion $`Z=\tilde M\cup\{0\}`$. This is a normal affine algebraic cone. The generator $`\gamma`$ of the deck group extends to an algebraic automorphism of $`Z`$ that contracts $`Z`$ to the vertex $`0`$.

2.  <span id="F2" data-label="F2"></span> The Zariski closure $`G_\gamma`$ of $`\langle\gamma\rangle`$ in $`\mathrm{Aut}(Z)`$ is a commutative algebraic group. It contains a one-parameter subgroup $`\mathbb C^*`$ acting on $`Z`$ with positive weights, so $`\mathcal O(Z)=\bigoplus_{k\ge0}\mathcal O(Z)_k`$, $`\mathcal O(Z)_0=\mathbb C`$, and $`Z\setminus0`$ has no $`\mathbb C^*`$-fixed points. This $`\mathbb C^*`$-action is the one that exhibits $`M`$ as a small deformation of a Vaisman manifold with the same cone (Remark 16.22 of \[1\]). The quotient $`X=(Z\setminus0)/\mathbb C^*`$ is a projective orbifold, and $`Z\setminus 0\to X`$ is the complement of the zero section in an orbifold line bundle whose dual is ample.

Let $`E`$ be the Euler field of this $`\mathbb C^*`$-action. It is holomorphic, has no zeros on $`Z\setminus0`$, and commutes with $`\gamma`$ by <a href="#F2" data-reference-type="ref" data-reference="F2">[F2]</a>. So it descends to a nowhere-vanishing holomorphic vector field on $`M`$, also denoted $`E`$.

## Holomorphic $`1`$-forms vanish on $`E`$

<div id="forms" class="proposition">

**Proposition 1**. *Every holomorphic $`1`$-form $`\eta`$ on $`M`$ satisfies $`\eta(E)\equiv0`$.*

</div>

<div class="proof">

*Proof.* Let $`\tilde\eta`$ be the pullback to $`Z\setminus0`$; it is $`\gamma`$-invariant. Since $`Z`$ is normal and $`\operatorname{codim}\{0\}\ge2`$, holomorphic $`1`$-forms on $`Z\setminus0`$ are sections of the reflexive sheaf $`\Omega^{[1]}_Z`$. Under the circle $`S^1\subset\mathbb C^*`$ such a section has a convergent expansion $`\tilde\eta=\sum_k\tilde\eta_k`$ into $`\mathbb C^*`$-weight components, $`\tilde\eta_k=\int_{S^1}t^{-k}\,(t^*\tilde\eta)\,dt`$. Each weight space $`\Omega^{[1]}(Z)_k`$ is a finite-dimensional algebraic representation of the commutative group $`G_\gamma`$, because $`\Omega^{[1]}(Z)`$ is a finitely generated graded module over the positively graded ring $`\mathcal O(Z)`$. Since $`\gamma`$ commutes with $`\mathbb C^*`$, the projections commute with $`\gamma`$, so each $`\tilde\eta_k`$ is $`\gamma`$-invariant. The stabiliser of $`\tilde\eta_k`$ in $`G_\gamma`$ is Zariski closed and contains $`\gamma`$, so it is all of $`G_\gamma`$. In particular $`\tilde\eta_k`$ is $`\mathbb C^*`$-invariant, hence $`\tilde\eta_k=0`$ for $`k\ne0`$. Therefore $`\tilde\eta=\tilde\eta_0`$ is $`\mathbb C^*`$-invariant.

The function $`c:=\tilde\eta(E)`$ is holomorphic of weight $`0`$ on $`Z\setminus0`$. It extends to $`Z`$, so it is a constant. Suppose $`c\ne0`$. Then $`\alpha=\tilde\eta/c`$ satisfies $`\alpha(E)=1`$ and $`\mathrm{Lie}_E\alpha=0`$, so $`\alpha`$ is a holomorphic connection form on the $`\mathbb C^*`$-orbibundle $`Z\setminus0\to X`$. Its curvature $`d\alpha`$ is the pullback of a holomorphic $`2`$-form $`\beta`$ on $`X`$, and $`[\beta]`$ is a non-zero multiple of the first Chern class of the orbibundle. That class is a non-zero multiple of an ample class, so it lies in $`H^{1,1}(X)`$ and is non-zero. A holomorphic $`2`$-form represents a class in $`H^{2,0}(X)`$, and $`H^{2,0}\cap H^{1,1}=0`$ by the Hodge decomposition on the projective orbifold $`X`$. This is a contradiction. Hence $`c=0`$. ◻

</div>

## The answer

<div class="theorem">

**Theorem 2**. *A compact LCK manifold with potential is not complex parallelizable.*

</div>

<div class="proof">

*Proof.* For $`n\ge3`$: if $`TM`$ were holomorphically trivial, there would be holomorphic $`1`$-forms $`\eta_1,\dots,\eta_n`$ that are linearly independent at every point. By Proposition <a href="#forms" data-reference-type="ref" data-reference="forms">1</a>, all of them vanish on the nowhere-vanishing field $`E`$. This is impossible.

For $`n=2`$: by Wang \[2\], a compact complex parallelizable manifold is $`G/\Gamma`$ with $`G`$ a complex Lie group and $`\Gamma`$ a cocompact lattice. A $`2`$-dimensional complex Lie group with a lattice is unimodular, hence abelian, so $`M`$ is a complex torus. A complex torus is Kähler and carries no strict LCK metric with potential (a compact LCK manifold with potential that is also Kähler is not strict). Hence it does not occur. ◻

</div>

<div class="remark">

*Remark 3*. The proof depends on the structure theory <a href="#F1" data-reference-type="ref" data-reference="F1">[F1]</a>–<a href="#F2" data-reference-type="ref" data-reference="F2">[F2]</a> from \[1\], which is cited and not reproved. For Vaisman manifolds the same conclusion is Exercise 27.27 of \[1\]. Proposition <a href="#forms" data-reference-type="ref" data-reference="forms">1</a> is the analogue for LCK manifolds with potential of Tsukada’s theorem that holomorphic forms on compact Vaisman manifolds are basic. Whether a compact complex parallelizable manifold, such as a quotient $`SL(2,\mathbb C)/\Gamma`$, can carry an arbitrary LCK metric is not decided here.

</div>

## References

\[1\]  
L. Ornea and M. Verbitsky, *Principles of Locally Conformally Kähler Geometry*, arXiv:2208.07188 (v6, 2024).

\[2\]  
H.-C. Wang, Complex parallisable manifolds, Proc. Amer. Math. Soc. 5 (1954), 771–776.
