# A non-Stein domain with Stein hypersurface sections in every dimension at least four

**Pomirleanu Vlad-Andrei**

[Research files](https://github.com/sparklesviii23/solved-conjectures/tree/main/results/differential-geometry/bucharest-geometry-10-coltoiu-2009/report) · Proposed counterexample

## Abstract

For each $d\geq4$ the construction gives a normal affine cone of dimension $d$ and a relatively compact open subset that fails to be Stein. Its intersection with every proper closed analytic subset of the cone is Stein. The proof first identifies the obstruction on the full domain. Restriction to proper analytic sections removes this obstruction and gives the asserted hypersurface property.

## Introduction

### The problem

A domain can fail to be Stein even though every cut by a closed analytic hypersurface is Stein. The construction works in each dimension from four onward. The proof explains why the obstruction in the full domain disappears on all proper closed analytic sections.

### Method

The domain is constructed on a cone so that the obstruction is visible along the base. Proper analytic sections admit an additional function with positive horizontal Levi form. Combining the horizontal and fiber directions gives the needed exhaustion on the section.

## Statement of the problem

[Colţoiu, §5, pp. 6–7](https://arxiv.org/pdf/0905.2343) asks for a Stein space $X$ of dimension at least four and a non-Stein open $D\subset X$ such that $D\cap H$ is Stein for **every** closed analytic hypersurface $H\subset X$. This paper gives such a domain in each dimension $d\ge4$. The domain can be relatively compact in a normal affine cone, and the proof works for every proper closed analytic subset of the cone. The basic strategy of passing from a weakly pseudoconvex open set in a projective variety to its cone is suggested at the end of §5 of the source. The proof covers general analytic sections of the cone.

## 1. Base and open set

Put $k=d-2$ and let $E=\mathbb C/(\mathbb Z+i\mathbb Z)$. Choose real numbers $\alpha_1,\ldots,\alpha_k$ with $1,\alpha_1,\ldots,\alpha_k$ rationally independent, for instance the first $k$ powers of a transcendental real number. Let
\[
 M=\big(\mathbb C\times(\mathbb P^1)^k\big)/(\mathbb Z+i\mathbb Z),\qquad
 (m+in)(z,v)=\big(z+m+in,(e^{2\pi i m\alpha_j}v_j)_j\big).
\]
Here the notation on the left denotes the lattice action. This smooth compact $(k+1)$-fold is projective. It is the fiber product over the elliptic curve of projectivizations of the sums of a trivial line and a degree-zero flat holomorphic line, which are algebraic by GAGA. Let $U$ be the open subset where every $v_j\in\mathbb C^*$.

The complex translation action $T_\zeta(z,v)=(z+\zeta,v)$ descends and has nowhere vanishing generator $V$. Its orbits are the horizontal leaves of the flat bundle. At any base point each leaf returning to the fiber is dense in the product of the circles of the given radii, by the character criterion for density in a torus. Thus **no proper analytic subset of $M$ contains a horizontal leaf in $U$**. Indeed its intersection with every fiber would contain such a real torus, forcing the entire fiber by uniqueness on a maximal totally real product of circles. In local coordinates this follows by the one-variable identity theorem successively in the $k$ variables.

Also $\mathcal O(U)=\mathbb C$. Restriction to any horizontal leaf is a bounded entire function since that leaf stays in a compact bundle of fixed radii, hence constant. Density and the same identity theorem give constancy in each fiber and then on all of $U$. On the other hand
\[
 \varphi=\sum_{j=1}^k(\log |v_j|^2)^2
\]
is a smooth nonnegative plurisubharmonic exhaustion of $U$. In local flat frames its Levi form is $2\sum |dv_j/v_j|^2$ and its kernel is exactly the line spanned by $V$. Every $T_\zeta$ preserves $\varphi$.

## 2. Cone and failure of Steinness

Embed $M$ projectively by a sufficiently high power of a very ample bundle so that it is projectively normal. Let $X\subset\mathbb C^N$ be its affine cone with vertex $o$. It is a normal Stein space of dimension $d$, smooth off $o$. The punctured cone is the tautological line minus its zero section, with projection $\pi:X\setminus\{o\}\to M$. Put $R(w)=\|w\|^2$ and
\[
 D=\{0<R<1,\quad \pi(w)\in U\}.
\]
It is a connected relatively compact open subset. It is not Stein. If it were, the fibers over two distinct points of $U$ are disjoint closed analytic subsets of $D$, so Cartan's Theorem B would supply a holomorphic function equal to 0 on one and 1 on the other. Average the function under scalar circle rotations. The resulting holomorphic function is constant on every punctured disc fiber by rotation invariance, and hence is the pullback of a holomorphic function on $U$. This contradicts $\mathcal O(U)=\mathbb C$.

Write $\mathcal L$ for the Hermitian complex Hessian. On the punctured cone,
\[
 \mathcal L\log R=\pi^*\omega ,
\]
where $\omega$ is the Fubini–Study form on $M$ with the matching normalization. Indeed writing a local vector as $w=\lambda e(p)$ gives $\log R=\log|\lambda|^2+\log\|e(p)\|^2$.

## 3. A function with positive horizontal Levi form near the limiting directions

Fix a proper closed analytic subset $H\subset X$. Take a nonzero holomorphic germ on $X$ at $o$ vanishing on $H$ there, using the constant 1 if $o\notin H$. Such a germ exists since $X$ is irreducible. Extend to an ambient germ and take its first homogeneous Taylor term $P$ that does not vanish identically on the cone. Some such term exists by homogeneity of $X$. Its restriction defines a nonzero section of $\mathcal O_M(l)$, $l=\deg P$. Let $A$ be its zero set on $M$, possibly empty. Then
\[
 w_j\in H\setminus\{o\},\quad R(w_j)\longrightarrow0,\quad
 \pi(w_j)\longrightarrow p
 \quad\Longrightarrow\quad p\in A.                                      \tag{1}
\]
To see this take a converging subsequence of unit representatives, divide the germ by $\|w_j\|^l$ and pass to the limit. The earlier homogeneous terms vanish on $X$.

Choose a smooth Hermitian bundle metric and let $f=|P|^2$ on $M$. Define
\[
 h(p)=\int_{|\zeta|<1}\log(1/|\zeta|)\, f(T_\zeta p)\,dA(\zeta).
\]
This globally smooth function is nonnegative. Smoothness follows by differentiation under an integrable kernel on a bounded disc. Green's formula for the real Laplacian along a leaf gives
\[
 4\mathcal L h(V,\bar V)(p)
 =2\pi\left(\frac1{2\pi}\int_0^{2\pi} f(T_{e^{it}}p)\,dt-f(p)\right).
\]
Indeed differentiation along $T_\zeta$ commutes with the integral, and the kernel has boundary value zero and normal derivative $-1$ on the unit circle. At every point of $A\cap U$ this expression is **strictly positive**. Otherwise the entire boundary circle belongs to $A$, forcing the whole complex orbit into $A$ by the identity theorem, impossible by §1.

There is a smooth nonnegative function $B$ on $U$ with $B\ge\varphi$ such that
\[
 \mathcal L B>\omega\quad\text{on an open neighborhood }O
                  \text{ of }A\cap U \text{ in } U.                       \tag{2}
\]
Here is the detail needed when $A\cap U$ is noncompact. On each compact shell $j\le\varphi\le j+1$, $j\ge0$, choose a finite positive constant larger than $(\omega(V,\bar V)+1)/\mathcal L h(V,\bar V)$ on its intersection with $A$, ignoring empty intersections. Choose a smooth positive majorant $a(\varphi)$ of these constants, for example by locally finite smooth cutoffs equal to 1 on the respective intervals. Because $\varphi$ is constant along horizontal orbits, $\mathcal L(a(\varphi)h)(V,\bar V)=a(\varphi)\mathcal L h(V,\bar V)$. Thus $\mathcal L(a(\varphi)h)-\omega$ is positive on the kernel of $\mathcal L\varphi$ at every point of $A\cap U$. On each compact shell a sufficiently large constant times $\mathcal L\varphi$ makes this difference positive definite there, by continuity and compactness of the unit tangent bundle over that set. Choose a smooth increasing convex function $b\ge\mathrm{id}$ on $[0,\infty)$ whose derivative dominates the required shell constants. Such a function is obtained by integrating a smooth increasing majorant of the running maxima. Then $B=a(\varphi)h+b(\varphi)$ works, since the term involving $b''$ is nonnegative. Strictness extends to an open neighborhood. When $A=\varnothing$, take $O=\varnothing$ and $B=\varphi$.

## 4. A strictly plurisubharmonic exhaustion on the section

Base functions below are pulled back by $\pi$. The claim is that with a suitable smooth increasing convex $c$ the function
\[
 \Psi=-\log R+B+R e^{c(\varphi)}-\log(1-R)
\]
is strictly plurisubharmonic at every point of $H\cap D$, even as a function in the ambient punctured cone near that point. The last term is plurisubharmonic. For $E_c=R e^{c(\varphi)}$,
\[
 \mathcal L E_c=E_c\big(\pi^*\omega+c'\mathcal L\varphi+
                  c''|\partial\varphi|^2+|\partial\log E_c|^2\big).
\]
In particular it dominates $E_c\pi^*\omega$, and is strictly positive on nonzero vertical vectors by the final square. Over $O$, (2) proves the claim without any growth requirement on $c$.

On the rest of $H\cap D$ with $j\le\varphi\le j+1$ there is a lower bound $R\ge r_j>0$. Otherwise compactness of the base shell and closedness of its part outside $O$ produce a limit violating (1). On that shell let $\mathcal L B-\omega\ge -C_j\omega$ with finite $C_j\ge0$. Choose $c$ increasing convex with $r_j e^{c(t)}>C_j+1$ for $j\le t\le j+1$, disregarding empty sets. A smooth convex majorant exists by the same running-maxima construction, taking the derivative large enough on the preceding interval and choosing the initial value for the first interval. Then the Levi form has positive horizontal lower bound and is strictly positive vertically. This proves the claim, including at singular points of $H\cap D$ by ambient restriction.

The exhaustion is proper on $H\cap D$: all terms in $\Psi$ are nonnegative, the two log terms keep $R$ in a compact subinterval of $(0,1)$, and $B\ge\varphi$ keeps the projective direction in a compact subset of $U$. The set $H$ is closed in $X$. Thus the section is Stein by the strictly plurisubharmonic exhaustion theorem for complex spaces. If nonreduced analytic sections are allowed, Steinness is equivalent to Steinness of the reduction. This completes the construction for arbitrary analytic hypersurfaces, including those singular at the vertex and those with nonhomogeneous equations.

**Verification and limitations.** The previous use of a thickened Cœuré–Loeb graph only controlled product sections. Here the leading-term test (1) is the only use of an equation for $H$ and does not assume a global equation. To replay, check the sign in the Green formula on $f(\zeta)=|\zeta|^2$, which gives $2\pi$ on both sides, then check (2) on compact shells. The special case $k=1$ also gives dimension three. A further independent test is to apply the proof to a cone section with leading term vanishing to arbitrarily high order. The circle average remains strictly positive at a zero without a transversality assumption.

## References and supporting material

Mihnea Colţoiu, *The Levi problem on Stein spaces with singularities. A survey* (2009), [arXiv:0905.2343](https://arxiv.org/abs/0905.2343).

[Problem statement](../problem.md) · [Earlier material](../answer.md)
