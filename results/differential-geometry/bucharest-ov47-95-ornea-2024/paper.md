# Oeljeklaus–Toma manifolds are not symplectic: an answer to Question 47.95 of Ornea and Verbitsky

**Pomirleanu Vlad-Andrei** · George Emil Palade University of Medicine, Pharmacy, Science, and Technology of Târgu Mureș · December 2026

PDF: [`paper.pdf`](paper.pdf) · source: [`paper.tex`](paper.tex)

## Abstract

Ornea and Verbitsky ask whether an Oeljeklaus–Toma (OT) manifold can have a pseudo-Kähler metric, and they expect a negative answer. We show that no OT manifold has a symplectic form, so no OT manifold has a pseudo-Kähler metric. For OT manifolds of simple type this was known from Kasuya’s computation of $`H^2`$. The proof uses the description of the de Rham cohomology by Istrati and Otiman and a parity argument on the weights of the invariant forms.

## Setup

Let $`K`$ be a number field with $`s\ge1`$ real and $`2t\ge2`$ complex embeddings, and let $`X=X(K,U)`$ be the OT manifold of type $`(s,t)`$ for an admissible group $`U`$ of totally positive units \[2\]. Then $`\dim_{\mathbb C}X=s+t`$. Put $`n=s+2t`$. On $`\mathbb H^s\times\mathbb C^t`$ with coordinates $`w_j=r_j+iv_j`$ ($`j\le s`$) and $`z_j`$ ($`j\le t`$), let $`e_j=dr_j`$ for $`j\le s`$, $`e_{s+j}=dz_j`$ and $`e_{s+t+j}=d\bar z_j`$ for $`j\le t`$. Let $`\sigma_1,\dots,\sigma_s`$ be the real embeddings, $`\sigma_{s+j}`$ the complex ones and $`\sigma_{s+t+j}=\bar\sigma_{s+j}`$. A unit $`u\in U`$ acts by $`u^*e_a=\sigma_a(u)e_a`$. For $`I=\{i_1<\dots<i_q\}`$ write $`e_I=e_{i_1}\wedge\dots\wedge e_{i_q}`$ and $`\sigma_I=\prod_{i\in I}\sigma_i`$.

<div id="thm:IO" class="theorem">

**Theorem 1** (\[2, Theorem 3.1\]). *Every class in $`H^\bullet(X;\mathbb C)`$ has a closed representative in the span $`W`$ of the forms $`(d\log v)_J\wedge e_I`$ with $`J\subseteq\{1,\dots,s\}`$ and $`\sigma_I\equiv1`$ on $`U`$. These forms descend to $`X`$, and $`W`$ is closed under the wedge product. Moreover $`b_1(X)=s`$, so no single $`\sigma_a`$ is identically $`1`$ on $`U`$.*

</div>

The equality $`b_1=s`$ is from \[3\]; with Theorem <a href="#thm:IO" data-reference-type="ref" data-reference="thm:IO">1</a> it gives $`\sigma_a\not\equiv1`$ for every $`a`$. Admissibility means that $`u\mapsto(\log\sigma_1(u),\dots,\log\sigma_s(u))`$ maps $`U`$ onto a lattice of full rank in $`\mathbb R^s`$ \[2, Section 2\].

## Result

<div class="theorem">

**Theorem 2**. *No OT manifold has a symplectic form. In particular, no OT manifold has a pseudo-Kähler metric.*

</div>

<div class="proof">

*Proof.* Suppose that $`\omega`$ is symplectic on $`X`$. Then $`\omega^{s+t}`$ is a volume form and $`[\omega]^{s+t}\ne0`$.

*Step 1 (representative).* By Theorem <a href="#thm:IO" data-reference-type="ref" data-reference="thm:IO">1</a>, $`[\omega]=[\omega_0]`$ with $`\omega_0\in W`$ of degree $`2`$. A term $`(d\log v)_j\wedge e_a`$ would need $`\sigma_a\equiv1`$, which is false. So $`\omega_0=\alpha+\gamma`$, where $`\alpha`$ is a combination of $`d\log v_j\wedge d\log v_k`$ and $`\gamma=\sum c_{ab}\,e_a\wedge e_b`$, the sum over pairs with $`\sigma_a\sigma_b\equiv1`$. Since $`\omega^{s+t}-\omega_0^{s+t}`$ is exact, $`\omega_0^{s+t}\ne0`$ as a form.

*Step 2 (degree count).* $`\omega_0^{s+t}=\sum_a\binom{s+t}{a}\alpha^a\wedge\gamma^{s+t-a}`$. A nonzero form of top degree $`2s+2t`$ must contain all $`s`$ factors $`d\log v_j`$ and all $`n`$ factors $`e_a`$. So only the term with $`2a=s`$ can be nonzero, and then $`\gamma^{n/2}`$ must have a nonzero coefficient on $`e_1\wedge\dots\wedge e_n`$. This coefficient is a sum over perfect matchings of $`\{1,\dots,n\}`$ that use only pairs $`\{a,b\}`$ with $`\sigma_a\sigma_b\equiv1`$. So such a perfect matching must exist.

*Step 3 (parity).* Fix the real index $`1`$ and let $`\chi=\sigma_1|_U`$, a positive real character. Let $`A=\{a:\sigma_a|_U=\chi\}`$ and $`B=\{a:\sigma_a|_U=\chi^{-1}\}`$. Since $`\log\sigma_1`$ is a nonzero functional on the lattice, $`\chi^2\not\equiv1`$, so $`A\cap B=\emptyset`$. A pair $`\{a,b\}`$ with $`\sigma_a\sigma_b\equiv1`$ and $`a\in A`$ has $`b\in B`$, and conversely. So a perfect matching restricts to a bijection between $`A`$ and $`B`$, and $`|A|=|B|`$.

Real indices: for $`k\le s`$, $`k\ne1`$, the functionals $`\log\sigma_1-\log\sigma_k`$ and $`\log\sigma_1+\log\sigma_k`$ are nonzero on the full-rank lattice, and $`2\log\sigma_1`$ is nonzero. So the only real index in $`A\cup B`$ is $`1`$, and it lies in $`A`$.

Complex indices: if $`\sigma_{s+j}|_U`$ equals the real character $`\chi^{\pm1}`$, then so does its conjugate $`\sigma_{s+t+j}|_U`$. So the complex indices enter $`A`$ and $`B`$ in conjugate pairs.

Hence $`|A|`$ is odd and $`|B|`$ is even, which contradicts $`|A|=|B|`$. ◻

</div>

<div class="remark">

*Remark 3*. For OT manifolds of simple type, $`H^2`$ is spanned by classes $`[d\log v_j\wedge d\log v_k]`$ and they are not symplectic; see \[4\]. For Inoue surfaces $`S^0`$ ($`s=t=1`$) one has $`b_2=0`$, which agrees with the theorem.

</div>

## References

\[1\]  
L. Ornea and M. Verbitsky, *Principles of Locally Conformally Kähler Geometry*, book manuscript, version 6.0 (2024), Question 47.95.

\[2\]  
N. Istrati and A. Otiman, *De Rham and twisted cohomology of Oeljeklaus–Toma manifolds*, arXiv:1711.07847.

\[3\]  
K. Oeljeklaus and M. Toma, *Non-Kähler compact complex manifolds associated to number fields*, Ann. Inst. Fourier 55 (2005), 161–171.

\[4\]  
H. Kasuya, *Formality and hard Lefschetz property of aspherical manifolds*, arXiv:0910.1175.
