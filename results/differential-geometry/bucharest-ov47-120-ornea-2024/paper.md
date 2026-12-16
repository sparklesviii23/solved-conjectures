# The canonical foliation of a compact Vaisman manifold never splits off holomorphically

**Pomirleanu Vlad-Andrei** · George Emil Palade University of Medicine, Pharmacy, Science, and Technology of Târgu Mureș · December 2026

PDF: [`paper.pdf`](paper.pdf) · source: [`paper.tex`](paper.tex)

## Abstract

Let $`M`$ be a compact Vaisman manifold of complex dimension $`n\ge2`$ with canonical foliation $`\Sigma\subset TM`$. Ornea and Verbitsky ask for which $`M`$ the exact sequence $`0\to\Sigma\to TM\to TM/\Sigma\to0`$ splits holomorphically, and whether it can split for elliptic fibrations over projective manifolds with ample canonical bundle (Question 47.120 of \[1\]). We observe that the sequence never splits. A splitting is the same as a holomorphic $`1`$-form that takes the value $`1`$ on the holomorphic Lee field. By a theorem of Tsukada, every holomorphic form on a compact Vaisman manifold vanishes on $`\Sigma`$. For Hopf manifolds we also give a self-contained proof by Hartogs extension. It shows that Remark 47.119 of \[1\], which states that the sequence splits for linear Hopf manifolds, needs correction.

## Setting

Let $`(M,I,\omega,\theta)`$ be a compact Vaisman manifold of complex dimension $`n\ge2`$. The Lee field $`\theta^\sharp`$ and the anti-Lee field $`I\theta^\sharp`$ are holomorphic Killing fields that do not vanish anywhere, since $`|\theta|`$ is a non-zero constant. So
``` math
X:=\tfrac12\big(\theta^\sharp-\sqrt{-1}\,I\theta^\sharp\big)
```
is a nowhere-vanishing holomorphic vector field. The canonical foliation $`\Sigma`$, as a holomorphic line subbundle of $`TM`$, is $`\mathcal O_M\cdot X`$ \[1, Ch. 7–8\]. Set $`B:=TM/\Sigma`$. The question concerns the sequence
``` math
\begin{equation}
\label{seq}
0\to\Sigma\to TM\to B\to0 .
\end{equation}
```

<div id="equiv" class="lemma">

**Lemma 1**. *The sequence <a href="#seq" data-reference-type="eqref" data-reference="seq">[seq]</a> splits holomorphically if and only if there is a holomorphic $`1`$-form $`\eta`$ on $`M`$ with $`\eta(X)\equiv1`$.*

</div>

<div class="proof">

*Proof.* A splitting is a holomorphic projection $`p\colon TM\to\Sigma`$ with $`p|_\Sigma=\mathrm{id}`$. Since $`\Sigma=\mathcal O\cdot X`$ is trivial, $`p(v)=\eta(v)X`$ for a unique holomorphic $`1`$-form $`\eta`$, and $`p|_\Sigma=\mathrm{id}`$ means $`\eta(X)=1`$. Conversely, given such an $`\eta`$, the map $`p(v)=\eta(v)X`$ is a splitting, and $`\ker\eta`$ is a holomorphic complement of $`\Sigma`$. ◻

</div>

## The answer

<div id="main" class="theorem">

**Theorem 2**. *For every compact Vaisman manifold of dimension $`n\ge2`$, the sequence <a href="#seq" data-reference-type="eqref" data-reference="seq">[seq]</a> does not split holomorphically.*

</div>

<div class="proof">

*Proof.* By Tsukada’s theorem \[2\], which is \[1, Exercise 33.3\], every holomorphic differential form on a compact Vaisman manifold is basic with respect to $`\Sigma`$; in particular $`\eta(X)=0`$ for every holomorphic $`1`$-form $`\eta`$. For closed holomorphic $`1`$-forms this is proved in full in \[1, Proposition 29.10\]. Lemma <a href="#equiv" data-reference-type="ref" data-reference="equiv">1</a> finishes the proof. ◻

</div>

<div class="corollary">

**Corollary 3**. *The answer to the second part of Question 47.120 is negative. For a compact (quasi-)regular Vaisman manifold that is an elliptic fibration over a projective (orbifold) base with ample canonical bundle, the sequence <a href="#seq" data-reference-type="eqref" data-reference="seq">[seq]</a> does not split. For the first part, among compact Vaisman manifolds the sequence splits exactly in complex dimension $`1`$ (elliptic curves, where $`B=0`$).*

</div>

## A self-contained proof for Hopf manifolds

Theorem <a href="#main" data-reference-type="ref" data-reference="main">2</a> relies on Tsukada’s theorem. The Hopf case, which is the case Remark 47.119 of \[1\] addresses, has an elementary proof.

<div id="hopf" class="proposition">

**Proposition 4**. *Let $`H=(\mathbb C^n\setminus0)/\langle A\rangle`$ with $`n\ge2`$, $`A\in GL_n(\mathbb C)`$ with all eigenvalues of modulus $`<1`$, and let $`v`$ be any $`A`$-equivariant holomorphic vector field on $`\mathbb C^n\setminus0`$, that is, $`v(Az)=Av(z)`$, which does not vanish anywhere. Then there is no holomorphic $`1`$-form $`\eta`$ on $`H`$ with $`\eta(v)\equiv1`$. In particular, no holomorphic line subbundle of $`TH`$ spanned by such a field has a holomorphic complement. This includes the canonical foliation of every Vaisman-type Hopf manifold.*

</div>

<div class="proof">

*Proof.* Let $`\tilde\eta=\sum_i f_i\,dz_i`$ be the pullback of $`\eta`$ to $`\mathbb C^n\setminus0`$. By Hartogs’ theorem ($`n\ge2`$), the coefficients $`f_i`$ and the components of $`v`$ extend holomorphically to $`\mathbb C^n`$. From $`v(Az)=Av(z)`$ at $`z=0`$ we get $`(A-1)v(0)=0`$, so $`v(0)=0`$, since $`1`$ is not an eigenvalue of $`A`$. The function $`\tilde\eta(v)`$ is holomorphic on $`\mathbb C^n`$ and equals $`1`$ off the origin, while at $`0`$ it equals $`\tilde\eta_0(v(0))=0`$. This contradicts continuity. ◻

</div>

<div class="remark">

*Remark 5*. Proposition <a href="#hopf" data-reference-type="ref" data-reference="hopf">4</a> contradicts the first sentence of \[1, Remark 47.119\], which states that <a href="#seq" data-reference-type="eqref" data-reference="seq">[seq]</a> splits for linear Hopf manifolds. The argument given there shows that $`TH`$ is a direct sum of flat line bundles when $`A`$ is diagonal. However, the subbundle $`\Sigma`$, spanned by the field $`z\mapsto(\log A)z`$, is not one of these flat summands, and it has no holomorphic complement. The remark’s conclusion for Kodaira surfaces and Heisenberg-type Vaisman manifolds, that <a href="#seq" data-reference-type="eqref" data-reference="seq">[seq]</a> does not split, agrees with Theorem <a href="#main" data-reference-type="ref" data-reference="main">2</a>.

</div>

## References

\[1\]  
L. Ornea and M. Verbitsky, *Principles of Locally Conformally Kähler Geometry*, arXiv:2208.07188 (v6, 2024).

\[2\]  
K. Tsukada, Holomorphic forms and holomorphic vector fields on compact generalized Hopf manifolds, Compositio Math. 93 (1994), 1–22.
