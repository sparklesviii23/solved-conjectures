# In dimension at least three, only trees can be cut loci of points

**Pomirleanu Vlad-Andrei** · George Emil Palade University of Medicine, Pharmacy, Science, and Technology of Târgu Mureș · December 2026

PDF: [`paper.pdf`](paper.pdf) · source: [`paper.tex`](paper.tex)

## Abstract

Itoh and Vîlcu proved that every finite connected graph is the cut locus of a point on some compact Riemannian surface. In Question 2.7(iii) of \[1\] they ask whether this result extends to higher dimensions. We show that it does not, in its literal form. If a finite connected graph $`G`$ is the cut locus of a point in a compact connected Riemannian $`n`$-manifold with $`n\ge3`$, then $`G`$ is a tree. The argument uses only homology. Parts (i) and (ii) of the question are not treated here.

## The question

\[1, Theorem 2.6\]: every connected graph $`G`$ (finite, possibly with loops and multiple edges) is the cut locus $`C(p)`$ of a point $`p`$ on some compact Riemannian surface $`S_G`$.

> Question 2.7 (iii). Can Theorem 2.6 be extended to higher dimensions?

## The result

<div id="retract" class="lemma">

**Lemma 1** (standard). *Let $`M`$ be a compact connected Riemannian manifold, $`p\in M`$ and $`C(p)`$ the cut locus of $`p`$. Then $`M\setminus C(p)`$ is the diffeomorphic image under $`\exp_p`$ of an open star-shaped domain in $`T_pM`$. Moreover, $`M\setminus\{p\}`$ deformation retracts onto $`C(p)`$: push each point along the minimizing geodesic from $`p`$ until it reaches $`C(p)`$. The cut time is continuous on the unit sphere of $`T_pM`$, so the push is continuous. In particular $`C(p)\hookrightarrow M\setminus\{p\}`$ is a homotopy equivalence.*

</div>

<div class="theorem">

**Theorem 2**. *Let $`M`$ be a compact connected Riemannian manifold of dimension $`n\ge3`$ and $`p\in M`$. If $`C(p)`$ is homeomorphic to a finite connected graph $`G`$, then $`G`$ is a tree.*

</div>

<div class="proof">

*Proof.* By Lemma <a href="#retract" data-reference-type="ref" data-reference="retract">1</a>, $`H_k(M\setminus\{p\})\cong H_k(G)`$ for all $`k`$. Hence $`H_k(M\setminus\{p\};A)=0`$ for $`k\ge2`$ and every coefficient group $`A`$, and $`H_1(M\setminus\{p\};\mathbb Z)\cong\mathbb Z^{b}`$, where $`b`$ is the cycle rank of $`G`$.

Removing a point from an $`n`$-manifold does not change $`H_1`$ when $`n\ge3`$: use Mayer–Vietoris for $`M=(M\setminus\{p\})\cup B`$, with $`B`$ a small ball and $`B\setminus\{p\}\simeq S^{n-1}`$ simply connected. Hence $`H_1(M;\mathbb Z)\cong\mathbb Z^b`$ and $`H^1(M;\mathbb Z/2)\cong(\mathbb Z/2)^b`$.

Lefschetz duality with $`\mathbb Z/2`$ coefficients holds without orientability. For the compact manifold $`M`$ and the closed set $`\{p\}`$ it gives
``` math
H_{n-1}(M\setminus\{p\};\mathbb Z/2)\cong H^{1}(M,\{p\};\mathbb Z/2)\cong H^1(M;\mathbb Z/2)\cong(\mathbb Z/2)^b .
```
Since $`n-1\ge2`$, the left-hand side vanishes. Therefore $`b=0`$, and $`G`$ is a tree. ◻

</div>

<div class="remark">

*Remark 3*. The same argument shows more generally that $`C(p)`$ always has the homotopy type of $`M\setminus\{p\}`$. A one-dimensional cut locus in dimension $`n\ge3`$ therefore forces $`M`$ to be a $`\mathbb Z/2`$-homology sphere with $`H_1(M;\mathbb Z)=0`$. Trees do occur: on the round sphere $`S^n`$ the cut locus of a point is a single point, a tree with one vertex. We do not decide which trees occur in dimension $`n\ge3`$. A nontrivial positive extension of Theorem 2.6 to higher dimensions would need a different class of cut loci, for example $`(n-1)`$-dimensional complexes, and this lies outside the scope of this note.

</div>

## References

\[1\]  
J. Itoh and C. Vîlcu, Every graph is a cut locus, J. Math. Soc. Japan 67 (2015), 1227–1238; arXiv:1103.1759.

\[2\]  
A. Hatcher, *Algebraic Topology*, Cambridge Univ. Press, 2002, Theorem 3.44 (Lefschetz duality with $`\mathbb Z/2`$ coefficients).
