# Compact Vaisman manifolds with transversally flat canonical foliation are finite quotients of Heisenberg-type nilmanifolds

**Pomirleanu Vlad-Andrei** · George Emil Palade University of Medicine, Pharmacy, Science, and Technology of Târgu Mureș · December 2026

PDF: [`paper.pdf`](paper.pdf) · source: [`paper.tex`](paper.tex)

## Abstract

Ornea and Verbitsky ask whether a compact Vaisman manifold whose canonical foliation has transversal Kähler structure of vanishing holomorphic sectional curvature is biholomorphic to a finite quotient of the Heisenberg-type Vaisman nilmanifold (Question 47.83). We give a positive answer, regular or not, by combining four standard results:

- the structure theorem for compact Vaisman manifolds;

- Tanno’s classification of Sasakian space forms;

- the description of the automorphism group of the Heisenberg Sasakian structure;

- Auslander’s almost-Bieberbach theorem.

## The question

> Question 47.83 \[1\]. …Let $`M`$ be a compact Vaisman manifold, and $`\Sigma`$ its canonical foliation. …Assume that the holomorphic sectional curvature of the transversal Kähler structure on this leaf space vanishes. Can we prove that $`M`$ is biholomorphic to a finite quotient of the Heisenberg-type Vaisman nilmanifold?

The book proves this when $`M`$ has trivial canonical bundle and holomorphically trivial tangent bundle, using the quasi-regular leaf space \[1, Ch. 32, end\].

## Ingredients

1.  <span id="A" data-label="A"></span> (Structure theorem \[1, §8\].) For a compact Vaisman manifold $`M`$ there is a compact Sasakian manifold $`S`$ such that the universal cover $`\tilde M`$ is the Kähler cone $`C(\tilde S)=\mathbb R_{>0}\times\tilde S`$ over the universal cover $`\tilde S`$ of $`S`$, and $`\pi_1(M)`$ acts on $`C(\tilde S)`$ by holomorphic homotheties preserving the cone structure. Equivalently, $`M`$ is the mapping torus of a Sasakian isometry of $`S`$. Writing $`t=\log r`$, $`\tilde M\cong\mathbb R\times\tilde S`$, and $`\pi_1(M)`$ acts by isometries of the product metric $`dt^2+g_{\tilde S}`$, which is conformal to the cone metric. The transversal Kähler structure of $`\Sigma`$ is the transversal Kähler structure of the Reeb foliation of $`S`$.

2.  <span id="B" data-label="B"></span> (Polarization.) For a Kähler metric, the holomorphic sectional curvature determines the curvature tensor; in particular it vanishes identically if and only if the metric is flat \[2, Vol. II, Ch. IX, Prop. 7.1\]. This applies to the transversal Kähler structure.

3.  <span id="C" data-label="C"></span> (Sasakian space forms.) For a Sasakian manifold and a unit horizontal vector $`X`$, the $`\varphi`$-sectional curvature is $`K(X,\varphi X)=K^T(X,JX)-3`$, with $`K^T`$ the transversal holomorphic sectional curvature \[3\]. A complete simply connected Sasakian manifold of constant $`\varphi`$-sectional curvature $`-3`$ is isomorphic, as a Sasakian manifold, to the Heisenberg group $`H_{2n-1}`$ with its standard left-invariant Sasakian structure (Tanno \[4\]).

4.  <span id="D" data-label="D"></span> The group of Sasakian automorphisms of $`H_{2n-1}`$ is $`H_{2n-1}\rtimes U(n-1)`$, acting by left translations and unitary rotations of the horizontal distribution \[4\].

5.  <span id="E" data-label="E"></span> (Almost-Bieberbach theorem, Auslander \[5\].) Let $`N`$ be a connected, simply connected nilpotent Lie group and $`K`$ a compact group of automorphisms of $`N`$. Every discrete subgroup $`\Gamma\subset N\rtimes K`$ acting freely and cocompactly on $`N`$ contains a finite-index subgroup $`\Gamma\cap N`$ that is a lattice in $`N`$.

## The answer

<div class="theorem">

**Theorem 1**. *Let $`M`$ be a compact Vaisman manifold of complex dimension $`n`$ whose canonical foliation has transversal Kähler structure with vanishing holomorphic sectional curvature. Then $`M`$ is biholomorphic to a finite quotient of a Heisenberg-type Vaisman nilmanifold $`(H_{2n-1}\times\mathbb R)/\Lambda`$.*

</div>

<div class="proof">

*Proof.* By <a href="#B" data-reference-type="ref" data-reference="B">[B]</a> the transversal Kähler structure is flat. By <a href="#A" data-reference-type="ref" data-reference="A">[A]</a> this is the transversal structure of the Reeb foliation of the compact Sasakian manifold $`S`$, so by <a href="#C" data-reference-type="ref" data-reference="C">[C]</a> $`S`$ has constant $`\varphi`$-sectional curvature $`-3`$. Its universal cover $`\tilde S`$ is complete and simply connected, so it is the Heisenberg group $`H_{2n-1}`$ with its standard Sasakian structure, again by <a href="#C" data-reference-type="ref" data-reference="C">[C]</a>.

Hence $`\tilde M=C(\tilde S)\cong N:=H_{2n-1}\times\mathbb R`$ ($`t=\log r`$). Its complex structure is the cone complex structure over the standard Sasakian $`H_{2n-1}`$, which is the left-invariant complex structure of the Heisenberg-type Vaisman nilmanifold \[1, Example 43.16\]. By <a href="#A" data-reference-type="ref" data-reference="A">[A]</a>, $`\pi_1(M)`$ acts freely, properly discontinuously and cocompactly on $`N`$ by holomorphic maps that are products of a Sasakian automorphism of $`H_{2n-1}`$ and a translation of $`\mathbb R`$. By <a href="#D" data-reference-type="ref" data-reference="D">[D]</a>, $`\pi_1(M)`$ is a discrete subgroup of $`(H_{2n-1}\rtimes U(n-1))\times\mathbb R=N\rtimes U(n-1)`$. By <a href="#E" data-reference-type="ref" data-reference="E">[E]</a>, $`\Lambda=\pi_1(M)\cap N`$ is a lattice in $`N`$ of finite index in $`\pi_1(M)`$. Left translations of $`N`$ are holomorphic for the left-invariant complex structure, so $`N/\Lambda`$ is a Heisenberg-type Vaisman nilmanifold. The map $`N/\Lambda\to\tilde M/\pi_1(M)=M`$ is a finite holomorphic covering, so $`M`$ is biholomorphic to a finite quotient of it. ◻

</div>

<div class="remark">

*Remark 2*. The argument also shows that $`\pi_1(M)`$ is virtually nilpotent, so $`M`$ is an infra-nilmanifold. The quotient can be a proper finite quotient: secondary Kodaira surfaces are examples in complex dimension $`2`$.

</div>

## References

\[1\]  
L. Ornea and M. Verbitsky, *Principles of Locally Conformally Kähler Geometry*, arXiv:2208.07188 (v6, 2024).

\[2\]  
S. Kobayashi and K. Nomizu, *Foundations of Differential Geometry*, Vol. II, Wiley, 1969.

\[3\]  
D. E. Blair, *Riemannian Geometry of Contact and Symplectic Manifolds*, 2nd ed., Birkhäuser, 2010.

\[4\]  
S. Tanno, Sasakian manifolds with constant $`\varphi`$-holomorphic sectional curvature, Tôhoku Math. J. 21 (1969), 501–507.

\[5\]  
L. Auslander, Bieberbach’s theorems on space groups and discrete uniform subgroups of Lie groups, Ann. of Math. 71 (1960), 579–590.
