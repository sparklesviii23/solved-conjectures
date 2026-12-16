# An LCK surface of Kodaira dimension zero that is not Vaisman

**Pomirleanu Vlad-Andrei** · George Emil Palade University of Medicine, Pharmacy, Science, and Technology of Târgu Mureș · December 2026

PDF: [`paper.pdf`](paper.pdf) · source: [`paper.tex`](paper.tex)

## Abstract

Ornea and Verbitsky ask whether LCK manifolds of non-negative Kodaira dimension are Vaisman (Question 47.35). The blow-up of a primary Kodaira surface at a point gives a negative answer. It is LCK, it has Kodaira dimension $`0`$, and it is not Vaisman, because its exceptional curve would have to be tangent to the canonical foliation, which would force a nowhere-vanishing holomorphic vector field on $`\mathbb CP^1`$. The question for minimal manifolds is not addressed.

## The question

> Question 47.35 \[1\]. Are LCK manifold of non-negative Kodaira dimension Vaisman?

The book shows that Vaisman manifolds with $`\kappa\ge0`$ are quasi-regular, and asks (Question 47.34) whether LCK manifolds with potential and $`\kappa\ge0`$ are Vaisman.

## The example

<div class="theorem">

**Theorem 1**. *Let $`S`$ be a primary Kodaira surface and $`\check S`$ its blow-up at a point. Then $`\check S`$ is an LCK surface with $`\kappa(\check S)=0`$ that admits no Vaisman metric.*

</div>

<div class="proof">

*Proof.* *LCK.* $`S`$ is Vaisman (\[1, Proposition 25.46\], Belgun), in particular LCK, and the blow-up of an LCK manifold at a point is LCK \[1, Theorem 37.16\], after Tricerri and Vuletescu.

*Kodaira dimension.* $`K_S`$ is trivial, so $`\kappa(S)=0`$, and the Kodaira dimension is a bimeromorphic invariant, so $`\kappa(\check S)=0`$.

*Not Vaisman.* Suppose $`\check S`$ carries a Vaisman metric with Lee form $`\theta`$. The vector field $`\theta^\sharp-\sqrt{-1}\,I\theta^\sharp`$ is holomorphic and nowhere zero, since $`|\theta|`$ is a non-zero constant. It spans the canonical foliation $`\Sigma`$. Every positive-dimensional compact subvariety of a Vaisman manifold is tangent to $`\Sigma`$ \[1, proof of Corollary 25.7\]. Applying this to the exceptional curve $`E\cong\mathbb CP^1`$, the restriction of this vector field to $`E`$ is a nowhere-vanishing holomorphic vector field on $`\mathbb CP^1`$. This is impossible: by the Poincaré–Hopf theorem, a vector field on $`\mathbb CP^1`$ has zeros summing to $`\chi(\mathbb CP^1)=2`$. ◻

</div>

<div class="remark">

*Remark 2*. The same argument shows that the blow-up at a point of any Vaisman manifold is not Vaisman, and that blow-ups of Vaisman manifolds with $`\kappa\ge0`$ are counterexamples in every dimension. A natural refinement is to ask the question for minimal LCK manifolds, or up to bimeromorphic equivalence; this is not addressed here.

</div>

## References

\[1\]  
L. Ornea and M. Verbitsky, *Principles of Locally Conformally Kähler Geometry*, arXiv:2208.07188 (v6, 2024).
