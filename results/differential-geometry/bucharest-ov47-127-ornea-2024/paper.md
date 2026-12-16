# The logarithmic foliation of a non-diagonal Hopf surface is not transversally Kähler

**Pomirleanu Vlad-Andrei** · George Emil Palade University of Medicine, Pharmacy, Science, and Technology of Târgu Mureș · December 2026

PDF: [`paper.pdf`](paper.pdf) · source: [`paper.tex`](paper.tex)

## Abstract

Ornea and Verbitsky ask whether a logarithmic foliation on a non-Vaisman LCK manifold with potential can admit a transversally Kähler structure, and expect a negative answer (Question 47.127 of \[1\]). We confirm the expectation for the basic example, the non-diagonal Hopf surface $`H=(\mathbb C^2\setminus0)/\langle A\rangle`$ with $`A=\begin{pmatrix}\lambda&1\\0&\lambda\end{pmatrix}`$, $`0<|\lambda|<1`$. In fact every closed semi-positive $`(1,1)`$-form that vanishes on the logarithmic foliation is identically zero. The general case remains open.

## Setting

The surface $`H`$ is LCK with potential and not Vaisman \[1, Ch. 14\]. Its Kähler $`\mathbb Z`$-cover is $`\mathbb C^2\setminus0`$ with deck generator $`A`$. Fix a branch $`\log\lambda`$ and put
``` math
A^t:=\lambda^t\begin{pmatrix}1&t/\lambda\\0&1\end{pmatrix}=\exp(t\log A),\qquad t\in\mathbb C,
```
so $`A^1=A`$. The logarithm $`\vec r(z)=(\log A)z`$ is a holomorphic $`A`$-invariant vector field. The logarithmic foliation $`\Xi`$ is spanned by $`\vec r`$; its leaves are the orbits of the holomorphic $`\mathbb C`$-action $`t\mapsto A^t`$.

#### Leaves.

The line $`\{z_2=0\}`$ gives one leaf, the elliptic curve $`E=(\mathbb C^*\times0)/\langle\lambda\rangle`$. On $`U=\{z_2\ne0\}`$ the function
``` math
u=\frac{z_1}{z_2}-\frac{\log z_2}{\lambda\log\lambda}
```
is well defined modulo $`P=2\pi\sqrt{-1}/(\lambda\log\lambda)`$ and invariant under $`A^t`$ (checked in `code/check.py`). For fixed $`z_2`$ it determines $`z_1`$, so the level sets of $`u\bmod P`$ are exactly the orbits in $`U`$. Since $`A=A^1`$ preserves every leaf, $`u`$ descends to a holomorphic submersion $`U/\langle A\rangle\to\mathcal C:=\mathbb C/P\mathbb Z`$ whose fibres are the leaves of $`\Xi`$ other than $`E`$.

## Result

<div class="theorem">

**Theorem 1**. *Let $`\omega_0`$ be a closed real $`(1,1)`$-form on $`H`$ with $`\omega_0\ge0`$ and $`\vec r\in\ker\omega_0`$. Then $`\omega_0=0`$. In particular, $`\Xi`$ is not transversally Kähler.*

</div>

<div class="proof">

*Proof.* Since $`\omega_0`$ is closed and $`i_{\vec r}\omega_0=i_{\overline{\vec r}}\omega_0=0`$, it is basic for $`\Xi`$. On $`U`$ it is therefore the pullback of a form on the leaf space: $`\omega_0=\sqrt{-1}\,h(u)\,du\wedge d\bar u`$ with $`h\ge0`$ a smooth function on the cylinder $`\mathcal C`$.

Fix $`c\ne0`$ and the transversal $`T_c=\{z_1=c\}`$ to $`\Xi`$ near the point $`(c,0)\in E`$. On $`T_c`$,
``` math
\frac{du}{dz_2}=-\frac{c}{z_2^2}-\frac{1}{\lambda\log\lambda\,z_2},\qquad\text{so}\qquad
\Big|\frac{du}{dz_2}\Big|^2=\frac{|c|^2}{|z_2|^4}\,(1+O(|z_2|)).
```
Write $`\omega_0|_{T_c}=\sqrt{-1}\,g\,dz_2\wedge d\bar z_2`$, where $`g`$ is smooth and hence bounded by some $`M`$ near $`z_2=0`$. Then on $`T_c\cap U`$,
``` math
h(u(z_2))=g(z_2)\,\frac{|z_2|^4}{|c|^2}\,(1+O(|z_2|))\le 2M\,\frac{|z_2|^4}{|c|^2}\qquad(|z_2|\text{ small}).
```
Fix any point $`[u_0]\in\mathcal C`$. For $`k\in\mathbb N`$ large, the equation $`u(c,z_2)=u_0+kP`$ has a solution $`z_2^{(k)}`$ with $`z_2^{(k)}\sim c/(u_0+kP)\to0`$, because $`u\approx c/z_2`$ for small $`z_2`$. Since $`h`$ is a function of $`u\bmod P`$,
``` math
h([u_0])=h\big(u(c,z_2^{(k)})\big)\le 2M\frac{|z_2^{(k)}|^4}{|c|^2}\longrightarrow0 .
```
Hence $`h\equiv0`$, so $`\omega_0=0`$ on the dense set $`U`$, hence everywhere. ◻

</div>

<div class="remark">

*Remark 2*. The mechanism is that every leaf other than $`E`$ accumulates on $`E`$ with a parabolic rather than isometric return. The leaf space near $`E`$ is the whole cylinder $`\mathcal C`$, wrapped infinitely often around a shrinking transversal disc. No continuous transversal metric survives this. For diagonal (Vaisman) Hopf surfaces the logarithmic foliation is the canonical foliation, which is transversally Kähler. Higher-dimensional Hopf manifolds with a non-trivial Jordan block, and general LCK manifolds with potential, are not treated here.

</div>

## References

\[1\]  
L. Ornea and M. Verbitsky, *Principles of Locally Conformally Kähler Geometry*, arXiv:2208.07188 (v6, 2024).
