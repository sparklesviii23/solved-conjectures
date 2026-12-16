# Compact Vaisman manifolds of complex dimension at least 3 are not symplectic: an answer to Question 47.94 of Ornea and Verbitsky

**Pomirleanu Vlad-Andrei** · George Emil Palade University of Medicine, Pharmacy, Science, and Technology of Târgu Mureș · December 2026

PDF: [`paper.pdf`](paper.pdf) · source: [`paper.tex`](paper.tex)

## Abstract

Ornea and Verbitsky ask whether a compact Vaisman manifold of complex dimension greater than $`2`$ can have a pseudo-Kähler metric, that is, a closed nowhere degenerate real $`(1,1)`$-form. We show that the answer is no, in a stronger form: such a manifold has no symplectic form at all. The same is true for compact LCK manifolds with potential of complex dimension at least $`3`$. The proof uses the splitting theorem of Bazzoni, Marrero and Oprea and basic cohomology of Sasakian manifolds. The argument is short, and it is possibly known to experts; we did not find it in the literature.

## Question

<div class="conjecture">

**Conjecture 1** (\[1, Question 47.94\]). Can a compact Vaisman manifold $`M`$ with $`\dim_{\mathbb C}M>2`$ admit a pseudo-Kähler metric?

</div>

For complex dimension $`2`$ the answer is yes: Petean found a pseudo-Kähler metric on a Kodaira surface, which is Vaisman \[1\].

## Result

<div id="thm:main" class="theorem">

**Theorem 2**. *Let $`V`$ be a compact connected Vaisman manifold with $`\dim_{\mathbb C}V=N\ge3`$. Then $`V`$ has no symplectic form. In particular, $`V`$ has no pseudo-Kähler metric.*

</div>

<div class="proof">

*Proof.* *Step 1.* Let $`\omega`$ be a closed real $`2`$-form that is nondegenerate at each point. Then $`\omega^N`$ is a volume form, so $`\int_V\omega^N\ne0`$ and $`[\omega]^N\ne0`$ in $`H^{2N}(V;\mathbb R)`$. A pseudo-Kähler form is such an $`\omega`$.

*Step 2.* By \[2, Corollary 3.4\], $`V`$ has a finite covering $`p:S\times S^1\to V`$, where $`S`$ is a compact Sasakian manifold of dimension $`2m+1`$, $`m=N-1\ge2`$. If $`\omega`$ is symplectic on $`V`$, then $`p^*\omega`$ is symplectic on $`S\times S^1`$. So it is sufficient to show that for every closed $`2`$-form $`\omega`$ on $`S\times S^1`$, $`[\omega]^N=0`$.

*Step 3.* Let $`\xi`$ be the Reeb field and $`\eta`$ the contact form of $`S`$, and let $`H_B^\bullet`$ be the basic cohomology of the Reeb foliation. There is an exact Gysin sequence \[3, Section 7.2\]
``` math
\cdots\to H_B^q\to H^q(S;\mathbb R)\to H_B^{q-1}\xrightarrow{\ \wedge[d\eta]\ }H_B^{q+1}\to\cdots,
```
and the transverse hard Lefschetz theorem holds: $`[d\eta]^j\wedge\cdot:H_B^{m-j}\to H_B^{m+j}`$ is an isomorphism \[3, Theorem 7.2.9\]; see also \[2, Section 2\]. Thus $`\wedge[d\eta]:H_B^{q-1}\to H_B^{q+1}`$ is injective for $`q-1\le m-1`$. By exactness, the map $`H^q(S)\to H_B^{q-1}`$ is zero and $`H_B^q\to H^q(S)`$ is surjective for $`q\le m`$. Because $`m\ge2`$, each class in $`H^1(S)`$ and $`H^2(S)`$ has a closed basic representative, that is, a closed form $`\alpha`$ with $`\iota_\xi\alpha=0`$.

*Step 4.* By the Künneth formula, $`[\omega]=\mathrm{pr}_1^*b+\mathrm{pr}_1^*c\wedge[dt]`$ with $`b\in H^2(S)`$ and $`c\in H^1(S)`$. Choose basic representatives $`\beta`$ of $`b`$ and $`\gamma`$ of $`c`$. Since $`dt\wedge dt=0`$ and forms of even degree commute,
``` math
(\beta+\gamma\wedge dt)^N=\beta^N+N\,\beta^{N-1}\wedge\gamma\wedge dt .
```
The form $`\beta^N`$ has degree $`2N=2m+2>\dim S`$, so it is zero. The form $`\beta^{N-1}\wedge\gamma`$ has degree $`2m+1=\dim S`$ and satisfies $`\iota_\xi(\beta^{N-1}\wedge\gamma)=0`$. A top-degree form on $`S`$ that is annihilated by the contraction with the nowhere-zero field $`\xi`$ is zero. So $`[\omega]^N=0`$, which contradicts Step 1. ◻

</div>

<div class="corollary">

**Corollary 3**. *A compact LCK manifold with potential of complex dimension at least $`3`$ has no symplectic form.*

</div>

<div class="proof">

*Proof.* Such a manifold is a member of a smooth connected family of complex manifolds that contains a Vaisman manifold \[4\], \[1\]. By Ehresmann’s theorem it is diffeomorphic to a Vaisman manifold. Theorem <a href="#thm:main" data-reference-type="ref" data-reference="thm:main">2</a> applies, because the existence of a symplectic form is invariant under diffeomorphism. ◻

</div>

<div class="remark">

*Remark 4*. Step 3 needs $`m\ge2`$, which is $`N\ge3`$. For $`N=2`$ the conclusion is false: the primary Kodaira surface is Vaisman and symplectic. As a sanity check, `code/heis_check.py` takes random closed left-invariant $`2`$-forms on the Lie algebras $`\mathfrak h_{2k+1}\oplus\mathbb R`$ ($`k=1,2,3`$), whose compact quotients are Vaisman nilmanifolds. It finds nondegenerate forms only for $`k=1`$.

</div>

<div class="remark">

*Remark 5*. The open-ended part of the source question (which other LCK manifolds admit pseudo-Kähler metrics) is not answered here.

</div>

## References

\[1\]  
L. Ornea and M. Verbitsky, *Principles of Locally Conformally Kähler Geometry*, book manuscript, version 6.0 (2024), Chapter 47.

\[2\]  
G. Bazzoni, J. C. Marrero and J. Oprea, *A splitting theorem for compact Vaisman manifolds*, arXiv:1512.00491.

\[3\]  
C. P. Boyer and K. Galicki, *Sasakian Geometry*, Oxford University Press, 2008.

\[4\]  
L. Ornea and M. Verbitsky, *Locally conformal Kähler manifolds with potential*, Math. Ann. 348 (2010), 25–33.
