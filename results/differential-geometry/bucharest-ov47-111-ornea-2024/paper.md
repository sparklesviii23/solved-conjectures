# A Mall bundle on a Hopf surface without holomorphic connections

**Pomirleanu Vlad-Andrei** · George Emil Palade University of Medicine, Pharmacy, Science, and Technology of Târgu Mureș · December 2026

PDF: [`paper.pdf`](paper.pdf) · source: [`paper.tex`](paper.tex)

## Abstract

Ornea and Verbitsky ask whether every Mall bundle on a Hopf manifold, that is, every holomorphic bundle whose pullback to $`\mathbb C^n\setminus0`$ is trivial, admits a holomorphic connection (Question 47.111); they know no counterexample. We give one. On the classical Hopf surface $`(\mathbb C^2\setminus0)/\langle z\mapsto az\rangle`$, the rank-2 bundle with automorphy factor $`M(z)=\begin{pmatrix}\mu_1&z_1^2\\0&\mu_2\end{pmatrix}`$, $`\mu_1=\mu_2a^2`$, has no holomorphic connection. The obstruction is a resonance in degree $`1`$. An exact linear-algebra computation confirms the result, and the same computation with a non-resonant $`\mu_1`$ finds a connection.

## The question

Let $`H=(\mathbb C^n\setminus0)/\langle A\rangle`$ be a Hopf manifold. A holomorphic vector bundle $`B`$ on $`H`$ is a Mall bundle if its pullback to $`\mathbb C^n\setminus0`$ extends to a locally free sheaf on $`\mathbb C^n`$, equivalently if the pullback is trivial. Non-resonant Mall bundles and line bundles admit flat holomorphic connections \[1, Theorem 27.32, Proposition 27.29\].

> Question 47.111 \[1\]. …we have no example of a Mall bundle that does not admit a holomorphic connection. Do all Mall bundles admit a holomorphic connection?

## Connections in terms of automorphy factors

Let $`n\ge2`$, $`A`$ linear, and $`B=(\mathbb C^n\setminus0)\times\mathbb C^r/\sim`$, $`(z,v)\sim(Az,M(z)v)`$, with $`M:\mathbb C^n\to GL_r(\mathbb C)`$ holomorphic. Sections of $`B`$ correspond to maps $`f`$ with $`f(Az)=M(z)f(z)`$. A holomorphic connection on $`B`$ pulls back to $`d+\Gamma`$ on the trivial bundle, with $`\Gamma`$ a holomorphic $`\mathfrak{gl}_r`$-valued $`1`$-form on $`\mathbb C^n\setminus0`$, which extends to $`\mathbb C^n`$ by Hartogs. Applying $`A^*`$ to $`\nabla f=df+\Gamma f`$ and using $`f\circ A=Mf`$ gives $`A^*(\nabla f)=dM\,f+M\,df+(A^*\Gamma)Mf`$. This must equal $`M\nabla f`$ for all such $`f`$, so
``` math
\begin{equation}
\label{eq}
M\Gamma=(A^*\Gamma)\,M+dM .
\end{equation}
```
Conversely, every holomorphic solution of <a href="#eq" data-reference-type="eqref" data-reference="eq">[eq]</a> defines a holomorphic connection on $`B`$.

## The example

<div class="theorem">

**Theorem 1**. *Let $`0<|a|<1`$, $`A=a\,\mathrm{Id}`$ on $`\mathbb C^2`$, $`\mu_2\ne0`$, $`\mu_1=\mu_2a^2`$, and $`M(z)=\begin{pmatrix}\mu_1&z_1^2\\0&\mu_2\end{pmatrix}`$. The Mall bundle $`B`$ on the Hopf surface $`(\mathbb C^2\setminus0)/\langle A\rangle`$ defined by $`M`$ admits no holomorphic connection.*

</div>

<div class="proof">

*Proof.* Write $`\Gamma=(\Gamma_{ij})`$ and decompose each entry into homogeneous parts; a $`1`$-form with coefficients homogeneous of degree $`k`$ satisfies $`A^*\omega=a^{k+1}\omega`$. Equation <a href="#eq" data-reference-type="eqref" data-reference="eq">[eq]</a> reads, entrywise, with $`f=z_1^2`$ and $`\tilde\Gamma=A^*\Gamma`$:
``` math
\begin{align*}
(2,1):&\quad \mu_2\Gamma_{21}=\mu_1\tilde\Gamma_{21},\\
(1,1):&\quad \mu_1\Gamma_{11}+f\Gamma_{21}=\mu_1\tilde\Gamma_{11},\\
(2,2):&\quad \mu_2\Gamma_{22}=f\tilde\Gamma_{21}+\mu_2\tilde\Gamma_{22},\\
(1,2):&\quad \mu_1\Gamma_{12}+f\Gamma_{22}=f\tilde\Gamma_{11}+\mu_2\tilde\Gamma_{12}+df.
\end{align*}
```
From $`(2,1)`$, in degree $`k`$: $`(\mu_2-\mu_1a^{k+1})\Gamma_{21,k}=0`$, and $`|\mu_1a^{k+1}|<|\mu_1|<|\mu_2|`$, so $`\Gamma_{21}=0`$. Then $`(1,1)`$ and $`(2,2)`$ give $`(1-a^{k+1})\Gamma_{11,k}=0`$ and $`(1-a^{k+1})\Gamma_{22,k}=0`$, so $`\Gamma_{11}=\Gamma_{22}=0`$. Equation $`(1,2)`$ becomes $`\mu_1\Gamma_{12}-\mu_2\tilde\Gamma_{12}=df`$. In degree $`1`$ its left side is $`(\mu_1-\mu_2a^2)\Gamma_{12,1}=0`$, while its right side is $`d(z_1^2)=2z_1\,dz_1\ne0`$, a contradiction. ◻

</div>

## Computer check

`code/check.py` sets $`a=1/2`$, $`\mu_2=1`$, $`\mu_1=1/4`$, takes a general $`\Gamma`$ with polynomial coefficients of degree $`\le3`$, and imposes <a href="#eq" data-reference-type="eqref" data-reference="eq">[eq]</a> in all degrees $`\le1`$. These equations are exact, because an equation of degree $`e`$ involves only the parts of $`\Gamma`$ of degree $`e`$ and $`e-2`$. The linear system over $`\mathbb Q`$ is inconsistent. The control `code/control.py`, with the non-resonant value $`\mu_1=1/3`$, is solvable (`code/check.log`).

<div class="remark">

*Remark 2*. The example is resonant: $`\mu_1/\mu_2=a^{2}`$ is an eigenvalue of the action of $`A^*`$ on linear $`1`$-forms, matching the degree-$`2`$ term of $`M`$. This is consistent with the existence results for non-resonant bundles. Question 47.112, whether a resonant Mall bundle that admits holomorphic connections always admits a flat one, is not addressed here.

</div>

## References

\[1\]  
L. Ornea and M. Verbitsky, *Principles of Locally Conformally Kähler Geometry*, arXiv:2208.07188 (v6, 2024).
