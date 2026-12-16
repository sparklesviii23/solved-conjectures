# Filtrable bundles on Hopf surfaces need not be extensible

**Pomirleanu Vlad-Andrei** · George Emil Palade University of Medicine, Pharmacy, Science, and Technology of Târgu Mureș · December 2026

PDF: [`paper.pdf`](paper.pdf) · source: [`paper.tex`](paper.tex)

## Abstract

Ornea and Verbitsky ask whether, for vector bundles on a Hopf surface, filtrability is equivalent to extensibility, where extensibility means that the pullback to $`\mathbb C^2\setminus0`$ extends to a coherent sheaf on $`\mathbb C^2`$ (Question 47.115). We show that every extensible bundle on a Hopf surface has $`c_2=0`$. Ballico and Gasparim proved that filtrable stable bundles with $`c_2>0`$ exist on classical Hopf surfaces. Hence filtrability does not imply extensibility, and the answer is negative.

## The question

Let $`X=(\mathbb C^2\setminus0)/\langle\gamma\rangle`$ be a Hopf surface, with $`\gamma`$ a holomorphic contraction of $`(\mathbb C^2,0)`$, and $`p:\mathbb C^2\setminus0\to X`$ the covering map. A holomorphic vector bundle $`B`$ on $`X`$ is *filtrable* if it admits a filtration by coherent sheaves with subquotients of rank $`\le1`$, and *extensible* if $`p^*B`$ extends to a coherent sheaf on $`\mathbb C^2`$.

> Question 47.115 \[1\]. Is filtrability equivalent to extensibility for any vector bundle?

## Extensible bundles have $`c_2=0`$

<div id="lem" class="lemma">

**Lemma 1**. *Let $`B`$ be an extensible vector bundle of rank $`r`$ on a Hopf surface $`X`$. Then $`p^*B`$ is holomorphically trivial, and $`c_2(B)=0`$ in $`H^4(X,\mathbb Z)\cong\mathbb Z`$.*

</div>

<div class="proof">

*Proof.* Let $`\mathcal F`$ be a coherent extension of $`p^*B`$ to $`\mathbb C^2`$, and $`\mathcal F^{**}`$ its reflexive hull. On a smooth surface reflexive sheaves are locally free. Since $`p^*B`$ is locally free, $`\mathcal F^{**}`$ restricts to $`p^*B`$ on $`\mathbb C^2\setminus0`$. So $`p^*B`$ extends to a holomorphic vector bundle on $`\mathbb C^2`$, which is trivial by the Oka–Grauert principle because $`\mathbb C^2`$ is Stein and contractible. Hence $`p^*B`$ is trivial.

A trivialization gives an automorphy factor: $`B\cong(\mathbb C^2\setminus0)\times\mathbb C^r/\sim`$ with $`(z,v)\sim(\gamma(z),M(z)v)`$ for a holomorphic $`M:\mathbb C^2\setminus0\to GL_r(\mathbb C)`$. By Hartogs, $`M`$ extends holomorphically to $`\mathbb C^2`$. Moreover $`\det M`$ extends without zeros, since its zero set would be a curve through $`0`$ meeting $`\mathbb C^2\setminus0`$.

For $`t\in[0,1]`$ put $`\gamma_t(z)=t^{-1}\gamma(tz)`$ and $`M_t(z)=M(tz)`$ for $`t>0`$, and $`\gamma_0=d\gamma_0`$, $`M_0=M(0)`$. These depend continuously on $`t`$, each $`\gamma_t`$ is a contraction, and the corresponding pairs (Hopf surface, bundle) form a continuous family over $`[0,1]`$. Hopf surfaces are diffeomorphic to $`S^1\times S^3`$, and the family is locally trivial as a family of smooth manifolds with complex vector bundles. Hence $`c_2(B)`$ equals $`c_2`$ of the bundle defined by the constant factor $`M(0)`$ over the linear Hopf surface $`(\mathbb C^2\setminus0)/\langle d\gamma_0\rangle`$. That bundle is flat, so its rational Chern classes vanish (Chern–Weil). Since $`H^4(S^1\times S^3,\mathbb Z)\cong\mathbb Z`$ is torsion-free, $`c_2(B)=0`$. ◻

</div>

## The answer

<div class="theorem">

**Theorem 2**. *Filtrability does not imply extensibility: on a classical Hopf surface there are filtrable vector bundles that are not extensible.*

</div>

<div class="proof">

*Proof.* Ballico and Gasparim \[2, Theorem 3.19\] prove that on a classical Hopf surface there exist stable filtrable vector bundles $`E`$ of any rank $`r\ge2`$, with $`\det E\cong\mathcal O_X`$ and $`c_2(E)=c`$ for any integer $`c>0`$. By Lemma <a href="#lem" data-reference-type="ref" data-reference="lem">1</a>, an extensible bundle has $`c_2=0`$, so these bundles are not extensible. ◻

</div>

<div class="remark">

*Remark 3*. The converse direction (whether extensible bundles, that is, bundles with trivial pullback, the Mall bundles, are always filtrable) is not settled here. For linear Hopf surfaces with constant automorphy factor it holds, since a single matrix can be triangularized; for general $`M(z)`$ it is not addressed. Since the question asks for an equivalence, one failing direction suffices for a negative answer.

</div>

## References

\[1\]  
L. Ornea and M. Verbitsky, *Principles of Locally Conformally Kähler Geometry*, arXiv:2208.07188 (v6, 2024).

\[2\]  
E. Ballico and E. Gasparim, Higher rank bundles on Hopf surfaces, arXiv:2602.06936 (v2, 2026).
