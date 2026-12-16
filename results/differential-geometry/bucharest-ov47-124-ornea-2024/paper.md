# Every smooth holomorphic foliation by curves on a Hopf manifold has a compact leaf

**Pomirleanu Vlad-Andrei** · George Emil Palade University of Medicine, Pharmacy, Science, and Technology of Târgu Mureș · December 2026

PDF: [`paper.pdf`](paper.pdf) · source: [`paper.tex`](paper.tex)

## Abstract

Let $`H=(\mathbb C^n\setminus0)/\langle A\rangle`$ be a linear Hopf manifold, where $`A\in GL_n(\mathbb C)`$ has all eigenvalues of modulus $`<1`$, and let $`n\ge3`$. We prove that every smooth $`1`$-dimensional holomorphic foliation on $`H`$ has a compact leaf, which is an elliptic curve. Ornea and Verbitsky proved this for classical Hopf manifolds ($`A=\lambda\,\mathrm{Id}`$) using the Baum–Bott formula. Corrêa, Fernández-Pérez and Ferreira proved it for diagonal $`A`$, and Mall for surfaces. Question 47.124 of \[1\] asks whether the same holds for all Hopf manifolds. Our result answers it for all linear Hopf manifolds. The proof has three steps. First, the foliation lifts to a polynomial vector field that is quasi-homogeneous for a positive $`\mathbb C^*`$-action in the Zariski closure of $`\langle A\rangle`$. Second, a Chern-number computation on weighted projective space forces the field to be tangent to some $`\mathbb C^*`$-orbit. Third, Borel’s fixed point theorem makes such an orbit periodic under $`A`$. Section 4 extends the result to Hopf manifolds defined by non-linear contractions, via the Poincaré–Dulac normal form. The part of the question about singular foliations is not treated.

## Statement

<div id="main" class="theorem">

**Theorem 1**. *Let $`n\ge3`$, $`A\in GL_n(\mathbb C)`$ with spectral radius $`<1`$, $`H=(\mathbb C^n\setminus0)/\langle A\rangle`$, and $`\mathcal F\subset TH`$ a holomorphic line subbundle (a smooth $`1`$-dimensional holomorphic foliation). Then $`\mathcal F`$ has a compact leaf, and every compact leaf is an elliptic curve.*

</div>

Together with Mall’s classification for $`n=2`$ (see \[2\]), this covers every linear Hopf manifold of dimension at least two.

## Proof

#### Step 1: a global generating field.

Let $`\tilde{\mathcal F}`$ be the pullback of $`\mathcal F`$ to $`\mathbb C^n\setminus0`$. For $`n\ge3`$, $`H^1(\mathbb C^n\setminus0,\mathcal O)=0`$ and $`H^2(\mathbb C^n\setminus0,\mathbb Z)=0`$, so every holomorphic line bundle on $`\mathbb C^n\setminus0`$ is trivial. Hence $`\tilde{\mathcal F}=\mathcal O\cdot V`$ for a holomorphic vector field $`V`$ that vanishes nowhere on $`\mathbb C^n\setminus0`$. By Hartogs, $`V`$ extends to $`\mathbb C^n`$. Since $`A`$ preserves $`\tilde{\mathcal F}`$, $`AV(z)=f(z)V(Az)`$ with $`f`$ holomorphic and nowhere zero on $`\mathbb C^n\setminus0`$. The function $`f`$ extends to $`\mathbb C^n`$, and $`f(0)\ne0`$, because the zero set of a holomorphic function is empty or of codimension one.

#### Step 2: normalising $`f`$.

Write $`f=f(0)e^{k}`$ with $`k`$ entire and $`k(0)=0`$. Then $`|k(A^jz)|\le C q^j|z|`$ on compact sets for some $`q<1`$, so $`\ell(z)=-\sum_{j\ge0}k(A^jz)`$ is entire and $`\ell(Az)-\ell(z)=k(z)`$. Replacing $`V`$ by $`e^{\ell}V`$ gives
``` math
\begin{equation}
\label{eq}
AV(z)=c\,V(Az),\qquad c=f(0)\ne0 .
\end{equation}
```

#### Step 3: if $`V(0)\ne0`$.

Then $`\tilde{\mathcal F}`$ extends as a regular foliation near $`0`$. Its local leaf $`D`$ through $`0`$ is a disc invariant under $`A`$, and $`A|_D`$ is a contraction. Thus $`(D\setminus0)/\langle A\rangle`$ is an elliptic curve. It maps injectively into a leaf $`\ell`$ of $`\mathcal F`$, since $`A^m(D)\cap D\ne\emptyset`$ forces both points to lie on $`D`$. Its image is open in $`\ell`$ (an immersion of curves) and compact, so it equals $`\ell`$. Hence $`\ell`$ is compact.

#### Step 4: if $`V(0)=0`$, $`V`$ is a quasi-homogeneous polynomial.

Let $`V_d`$ be the homogeneous part of degree $`d`$. By <a href="#eq" data-reference-type="eqref" data-reference="eq">[eq]</a>, $`T(V_d)=c^{-1}V_d`$, where $`T(W)(z)=A^{-1}W(Az)`$. On degree-$`d`$ fields the eigenvalues of $`T`$ are $`\lambda^m/\lambda_i`$ with $`|m|=d`$, where $`\lambda_i`$ are the eigenvalues of $`A`$. These tend to $`0`$ as $`d\to\infty`$, so $`V_d=0`$ for large $`d`$ and $`V`$ is a polynomial.

Let $`A=SU`$ be the Jordan decomposition. The map $`T`$ is the action of $`A`$ in an algebraic representation $`\Phi`$ of $`GL_n`$ on fields of bounded degree, and $`\Phi(A)_s=\Phi(S)`$. Since $`V`$ is an eigenvector of $`\Phi(A)`$, it is an eigenvector of $`\Phi(S)`$. The stabiliser of the line $`\mathbb CV`$ is Zariski closed, so $`V`$ is an eigenvector of $`\Phi(g)`$ for every $`g`$ in the Zariski closure $`\overline{\langle S\rangle}`$. Choose coordinates with $`S=\mathrm{diag}(s_i)`$. The subspace $`W=\{w\in\mathbb R^n:\sum m_iw_i=0`$ whenever $`s^m=1\}`$ is rational and contains the positive vector $`(-\log|s_i|)_i`$, so it contains a positive integer vector $`w`$. Then $`\rho(t)=\mathrm{diag}(t^{w_1},\dots,t^{w_n})`$ lies in $`\overline{\langle S\rangle}`$, and there is $`\delta\in\mathbb Z`$ with
``` math
\rho(t)^{-1}V(\rho(t)z)=t^{\delta}V(z),
```
that is, $`V_i`$ is quasi-homogeneous of weighted degree $`\delta+w_i`$. Moreover $`\rho`$ commutes with $`A`$.

#### Step 5: $`V`$ is somewhere parallel to the weighted Euler field.

Let $`E=\sum w_iz_i\partial_i`$ and $`Z=\{z\ne0: V(z)\wedge E(z)=0\}`$. Suppose $`Z=\emptyset`$. Then $`V`$ defines a nowhere-vanishing section of the orbibundle $`T\mathbb P(w)\otimes\mathcal O(\delta)`$ on the weighted projective space $`\mathbb P(w)=(\mathbb C^n\setminus0)/\rho`$. Hence the orbifold Euler number vanishes:
``` math
\int_{\mathbb P(w)}c_{n-1}\big(T\mathbb P(w)\otimes\mathcal O(\delta)\big)=0 .
```
From the Euler sequence $`0\to\mathcal O\to\bigoplus_i\mathcal O(w_i)\to T\mathbb P(w)\to0`$, with $`h=c_1(\mathcal O(1))`$ and $`\int h^{n-1}=1/\prod w_i`$, this integral equals the coefficient of $`h^{n-1}`$ in $`\prod_i(1+(w_i+\delta)h)/(1+\delta h)`$ divided by $`\prod w_i`$. A direct computation gives that coefficient as
``` math
c(\delta)=\frac{\prod_i(w_i+\delta)-\prod_iw_i}{\delta}\quad(\delta\ne0),\qquad c(0)=e_{n-1}(w)>0 .
```
If $`\delta>0`$, then $`c(\delta)>0`$. If $`\delta<0`$, let $`w_j=\max_iw_i`$. Since $`V`$ does not vanish on the $`z_j`$-axis, some component $`V_i`$ restricted to that axis is a non-zero monomial $`z_j^a`$ with $`aw_j=\delta+w_i`$, $`a\ge0`$. But $`0\le\delta+w_i<w_i\le w_j`$ forces $`a=0`$, so $`\delta+w_i=0`$. Then $`\prod(w_i+\delta)=0`$ and $`c(\delta)=-\prod w_i/\delta\ne0`$. In every case $`c(\delta)\ne0`$, a contradiction. Hence $`Z\ne\emptyset`$. The script `code/chern.py` checks this conclusion by enumeration for $`n\le5`$ and weights $`\le12`$.

#### Step 6: a compact leaf.

The set $`Z`$ is $`\rho`$-invariant, and its image $`\bar Z\subset\mathbb P(w)`$ is a non-empty closed algebraic subset. It is invariant under $`\langle A\rangle`$, hence under the Zariski closure $`G`$ of the image of $`\langle A\rangle`$ in $`\mathrm{Aut}\,\mathbb P(w)`$. The identity component $`G^\circ`$ is a connected commutative algebraic group, and $`A^k\in G^\circ`$ for some $`k\ge1`$. By Borel’s fixed point theorem, $`G^\circ`$ fixes a point $`p\in\bar Z`$. Let $`O=\rho(\mathbb C^*)\cdot\tilde p`$ be the corresponding orbit in $`\mathbb C^n\setminus0`$. Along $`O`$ the field $`V`$ is non-zero and tangent to $`O`$, so $`O`$ is a leaf of $`\tilde{\mathcal F}`$. Moreover $`A^kO=O`$, and $`A^k|_O`$ commutes with $`\rho`$, so it acts on $`O\cong\mathbb C^*/\mu_r`$ as $`\rho(s_0)`$ with $`|s_0|<1`$, because $`A^k`$ contracts. Therefore $`O/\langle A^k\rangle`$ is an elliptic curve, and the leaf of $`\mathcal F`$ it covers is compact.  ◻

## Non-linear Hopf manifolds

A Hopf manifold is $`(\mathbb C^n\setminus0)/\langle\gamma\rangle`$ with $`\gamma`$ a holomorphic contraction of $`(\mathbb C^n,0)`$. By the Poincaré–Dulac theorem in the Poincaré domain, $`\gamma`$ is holomorphically conjugate to a polynomial automorphism $`P(z)=Az+(\text{resonant terms})`$ that commutes with the semisimple part $`S`$ of $`A`$ \[3\]. So we may assume $`\gamma=P`$.

<div id="nonlin" class="theorem">

**Theorem 2**. *Theorem <a href="#main" data-reference-type="ref" data-reference="main">1</a> holds for every Hopf manifold $`(\mathbb C^n\setminus0)/\langle P\rangle`$, $`n\ge3`$.*

</div>

<div class="proof">

*Proof.* Steps 1–3 use only that $`P`$ is a contraction fixing $`0`$. In Step 1 and Step 2 replace $`AV(z)`$ by $`DP(z)V(z)`$ and $`A^jz`$ by $`P^j(z)`$. We obtain $`DP(z)V(z)=c\,V(P(z))`$. If $`V(0)\ne0`$ we conclude as in Step 3.

For Step 4, let $`T(W)=DP^{-1}\cdot W\circ P`$ on formal vector fields, and $`T_S(W)=S^{-1}W(S\,\cdot)`$. Since $`P\circ S=S\circ P`$, $`T`$ commutes with $`T_S`$. The $`\chi`$-eigenspace of $`T_S`$ is spanned by the monomial fields $`z^m\partial_i`$ with $`s^m/s_i=\chi`$. Only finitely many $`m`$ satisfy $`|s^m|=|\chi||s_i|`$, so each eigenspace is finite-dimensional. On it, $`T=T_S\,T_N`$ with $`N=S^{-1}P`$, and $`T_N`$ is unipotent: it preserves the order filtration and acts on the graded pieces through the unipotent part of $`A`$. Hence $`T`$ acts on the $`\chi`$-eigenspace with the single eigenvalue $`\chi`$. The eigenvector $`V`$ of $`T`$ with eigenvalue $`c^{-1}`$ therefore lies in the $`c^{-1}`$-eigenspace of $`T_S`$, so $`V`$ is a polynomial and an eigenvector of $`T_S`$. The rest of Step 4 applies verbatim. The set $`\{g\in GL_n: g\circ P=P\circ g\}`$ is Zariski closed and contains $`S`$, so $`\rho`$ commutes with $`P`$. Hence each $`P_i`$ is quasi-homogeneous of weighted degree $`w_i`$.

Step 5 uses only $`V`$ and $`\rho`$. In Step 6, $`P`$ is an element of the linear algebraic group $`\mathrm{Aut}_{gr}`$ of weighted-graded automorphisms of $`\mathbb C[z_1,\dots,z_n]`$, which acts on $`\mathbb P(w)`$. Replace $`\langle A\rangle`$ by the Zariski closure of $`\langle P\rangle`$ in $`\mathrm{Aut}_{gr}`$. This group is commutative, its identity component contains some $`P^k`$, and Borel’s theorem gives an orbit $`O`$ with $`P^kO=O`$. Then $`P^k|_O`$ commutes with $`\rho`$, so it equals $`\rho(s_0)`$ with $`|s_0|<1`$, and $`O/\langle P^k\rangle`$ is a compact leaf. ◻

</div>

## Consequences

<div class="corollary">

**Corollary 3**. *Question 47.124 \[1\], first part: for every Hopf manifold (with Mall’s theorem for $`n=2`$), every smooth rank-$`1`$ holomorphic foliation has a compact leaf. Question 47.130 \[1\], Hopf part: a Hopf manifold admits no smooth $`1`$-dimensional holomorphic foliation without compact leaves.*

</div>

<div class="remark">

*Remark 4*. Not covered here:

- Secondary Hopf manifolds (finite quotients) were not examined.

- The question about singular rank-$`1`$ foliations and leaves with compact closure.

- The Vaisman and LCK-with-potential parts of Question 47.130.

</div>

## References

\[1\]  
L. Ornea and M. Verbitsky, *Principles of Locally Conformally Kähler Geometry*, arXiv:2208.07188 (v6, 2024).

\[2\]  
M. Corrêa, A. Fernández-Pérez, A. M. Ferreira, Classification of holomorphic foliations on Hopf manifolds, arXiv:1502.00834.

\[3\]  
V. I. Arnold, *Geometrical Methods in the Theory of Ordinary Differential Equations*, Springer, 1983, §25 (Poincaré–Dulac).

\[4\]  
A. Borel, *Linear Algebraic Groups*, 2nd ed., Springer, 1991 (fixed point theorem, §10.4).
