# No Hermitian metric of negative Chern holomorphic sectional curvature on compact LCK manifolds with potential

**Pomirleanu Vlad-Andrei** · George Emil Palade University of Medicine, Pharmacy, Science, and Technology of Târgu Mureș · December 2026

PDF: [`paper.pdf`](paper.pdf) · source: [`paper.tex`](paper.tex)

## Abstract

Ornea and Verbitsky ask whether a compact LCK manifold with potential can have holomorphic sectional curvature that is everywhere positive, or everywhere negative, for some choice of the conformal gauge (Question 47.85 of \[1\]). For the holomorphic sectional curvature of the Chern connection we answer the negative half. No Hermitian metric at all, conformal to the LCK metric or not, has negative Chern holomorphic sectional curvature on a compact complex manifold that contains an elliptic curve. Every compact LCK manifold with potential of dimension $`\ge3`$ contains one, and so does every compact Vaisman manifold. The positive half, and the version for the Levi-Civita connection, are not settled here.

## The question

> Question 47.85 \[1\]. …Let $`M`$ be a compact LCK manifold with potential. Can the holomorphic sectional curvature be positive or negative everywhere on $`M`$ for some choice of the conformal gauge? When the conformal gauge of $`M`$ is Gauduchon, we expect that the answer is negative.

The book does not specify the connection. We treat the Chern connection.

## Result

<div id="gr" class="lemma">

**Lemma 1** (curvature decreases on complex curves). *Let $`(M,h)`$ be a Hermitian manifold and $`C\subset M`$ a smooth complex curve with the induced metric. For a unit vector $`v\in T_xC`$ let $`H^{M}(v)=R^{Ch}(v,\bar v,v,\bar v)`$ be the Chern holomorphic sectional curvature of $`M`$, and $`K_C(x)`$ the Gaussian curvature of $`C`$. Then $`K_C(x)\le c\,H^M(v)`$ for a universal constant $`c>0`$ depending only on normalisation.*

</div>

<div class="proof">

*Proof.* $`TC\subset TM|_C`$ is a holomorphic subbundle. By Griffiths’ formula, the Chern curvature of a holomorphic subbundle with the induced metric equals the restriction of the ambient Chern curvature minus $`|B|^2`$, where $`B`$ is the second fundamental form \[2, Ch. I, §6\]. For the line bundle $`TC`$ over a curve, the Chern curvature with the induced metric is a fixed positive multiple of the Gaussian curvature of $`C`$. ◻

</div>

<div id="main" class="proposition">

**Proposition 2**. *If a compact complex manifold $`M`$ contains a smooth elliptic curve $`E`$, then no Hermitian metric on $`M`$ has everywhere negative Chern holomorphic sectional curvature.*

</div>

<div class="proof">

*Proof.* If $`H^M<0`$ everywhere, Lemma <a href="#gr" data-reference-type="ref" data-reference="gr">1</a> gives $`K_E<0`$ on $`E`$, so $`\int_EK_E\,dA<0`$. This contradicts Gauss–Bonnet, $`\int_EK_E\,dA=2\pi\chi(E)=0`$. ◻

</div>

<div class="corollary">

**Corollary 3**. *Let $`M`$ be a compact LCK manifold with potential of complex dimension $`n\ge3`$, or a compact Vaisman manifold of any dimension $`n\ge2`$. No Hermitian metric on $`M`$, in particular no metric in the conformal class of an LCK metric, has everywhere negative Chern holomorphic sectional curvature.*

</div>

<div class="proof">

*Proof.* For $`n\ge3`$, $`M`$ embeds holomorphically into a Hopf manifold \[1, Theorem 13.21 and Ch. 16\]. By Kato’s theorem \[3\], recalled in \[1, Ch. 36\], every compact complex submanifold of positive dimension in a Hopf manifold contains an elliptic curve. A compact Vaisman manifold has a compact leaf of its canonical foliation (Tsukada; \[1, Ch. 36\]), and such a leaf is an elliptic curve. Proposition <a href="#main" data-reference-type="ref" data-reference="main">2</a> applies in both cases. ◻

</div>

<div class="remark">

*Remark 4*. The argument cannot exclude positive curvature: Lemma <a href="#gr" data-reference-type="ref" data-reference="gr">1</a> gives only an upper bound for $`K_E`$. It also does not apply directly to the Riemannian (Levi-Civita) holomorphic sectional curvature, for which the Gauss equation on non-Kähler manifolds has no sign. The case of non-Vaisman LCK surfaces with potential is also not covered here.

</div>

## References

\[1\]  
L. Ornea and M. Verbitsky, *Principles of Locally Conformally Kähler Geometry*, arXiv:2208.07188 (v6, 2024).

\[2\]  
S. Kobayashi, *Differential Geometry of Complex Vector Bundles*, Princeton Univ. Press, 1987.

\[3\]  
Ma. Kato, Some remarks on subvarieties of Hopf manifolds, Tokyo J. Math. 2 (1979).
