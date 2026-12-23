# Two dark matter halos with the same complete line-of-sight data

This file has the exact statements and the proofs. `README.md` has the short version.

## 1. Question

A spherical, stationary population of tracer stars has the distribution function $`f(E,L)\ge 0`$ in a potential $`\Phi(r)`$. $`E=\tfrac12|v|^2+\Phi(r)`$ is the energy and $`L=|x\times v|`$ is the angular momentum, both per unit mass. The stars have no mass of their own. An observer measures, without error and for infinitely many stars, the projected radius $`R`$ and the line-of-sight velocity $`v`$. The result is the exact density $`P(R,v)`$.

**Does $`P`$ determine $`\Phi`$ on the region that the stars reach?**

The stars must reach all radii $`0\le r\le 1`$ of that region. Without this condition the question is trivial, because mass can be moved inside a central hole.

For a given $`\Phi`$, the function $`f`$ is unique (Dejonghe & Merritt 1992). Thus the question is only about $`\Phi`$.

## 2. Results

Units: the largest radius that a star reaches is $`1`$. The circular frequency of halo 1 is $`1`$. Let $`G=1`$. To get physical units, multiply lengths by $`a`$, frequencies by $`\omega`$, velocities by $`a\omega`$ and densities by $`\omega^2/G`$.

**The pair.** Let $`0< c<3`$ and $`C=1+c`$.

| | halo 1 | halo 2 |
|---|---|---|
| potential | $`\Phi_1=\tfrac12r^2`$ | $`\Phi_2=-\dfrac{1+c}{2c\,(1+cr^2)}`$ |
| halo density | $`\rho_1=\dfrac{3}{4\pi}`$ | $`\rho_2=\dfrac{3}{4\pi}\,\dfrac{(1+c)(1-cr^2/3)}{(1+cr^2)^3}`$ |
| stars | $`f_1(E,L)`$, equation (1) | $`f_2=1`$ if $`E<-\dfrac1{2c}`$, else $`0`$ |

For equation (1), use $`\tilde x=\sqrt c\,x`$ and $`\tilde v=\sqrt c\,v`$. Let $`\ell=\tilde x\times\tilde v`$ (a vector), $`A=1+\tilde x\tilde x^T+\tilde v\tilde v^T`$ and $`D=\det A=1+|\tilde x|^2+|\tilde v|^2+|\ell|^2`$. For $`D< C`$,

```math
f_1=\frac1{\pi^2}\frac{\partial}{\partial C}\int_{n^TAn< C-D}\mathrm{Re}\sqrt{1-|\ell|^2+|n|^2-2i\,n\cdot\ell}\;\frac{d^3n}{\sqrt{C-D-n^TAn}},\qquad\mathrm{(1)}
```

and $`f_1=0`$ for $`D\ge C`$. In the first units, $`D< C`$ is the condition $`2E+cL^2<1`$ with $`E=\tfrac12(r^2+|v|^2)`$.

**Theorem 1.** For each $`0< c<3`$:
(a) both halo densities are positive and do not increase with radius for $`r\le1`$;
(b) $`f_1`$ is a function of $`E`$ and $`L`$ only, it is bounded, and it is positive for $`2E+cL^2<1`$;
(c) $`P_1(R,v)=P_2(R,v)`$ for all $`R`$ and $`v`$.

Thus complete line-of-sight data do not determine the potential. The two central densities have the ratio $`1+c`$, which can have any value between $`1`$ and $`4`$.

**Regular-edge models.** Theorems 2 and 3 compare models of this class.

- (H1) $`\Phi\in C^2(0,1]`$ and $`\Phi'>0`$. The largest line-of-sight speed $`|v|`$ at the projected radius $`R`$ is $`W(R)`$; it is $`C^1`$ and positive on $`(0,1)`$. The function $`RW(R)`$ increases on $`(0,R_c)`$ and decreases on $`(R_c,1)`$, from $`0`$ to $`L_m`$ to $`0`$.
- (H2) There are $`k\ge0`$, a $`C^1`$ function $`e(L)`$ and a continuous $`a(L)>0`$ on $`(0,L_m)`$ with $`f=0`$ for $`E>e(L)`$ and $`f=(a(L)+o(1))(e(L)-E)^k`$ as $`E\uparrow e(L)`$, locally uniformly in $`L`$. $`f`$ is bounded.
- (H3) At each $`R\ne R_c`$, the star with the largest $`|v|`$ is at $`z=0`$ and moves along the line of sight. This is the only point where the largest $`|v|`$ is reached, and the maximum is not degenerate (the matrix $`H`$ in section 6 is positive definite).

Models with a constant energy cut-off satisfy (H3). Both models of Theorem 1 are regular-edge models with $`k=0`$ (section 7).

**Theorem 2 (exactly two).** Let a regular-edge model in the potential $`\Phi`$ have the density $`P`$ of Theorem 1. Then $`\Phi-\Phi_1`$ or $`\Phi-\Phi_2`$ is constant on $`(0,1)`$.

If both models have a constant cut-off energy, the function $`W`$ gives the potential at once, because $`W^2=2(e-\Phi)`$. This is known (Dejonghe & Merritt 1992, who credit Dejonghe 1987; Gerhard 1993). Dejonghe & Merritt also note that the potential is unique for stars on circular orbits only. In Theorem 3 the second model can have any cut-off $`e(L)`$.

**Theorem 3 (one, if the cut-off is smooth and at a constant energy).** Let a regular-edge model have a constant $`e(L)`$ and $`k>0`$, and let its halo have positive density and a mean interior density that does not increase with radius. Let a second regular-edge model have the same $`P`$. If the mean interior density of the second halo does not increase with radius near $`R_c`$, then the two potentials are equal up to a constant on $`(0,1)`$. The same is true without a condition on the second halo if the rotation curve of the first halo does not increase near $`R_c`$.

## 3. Why Theorem 1 is plausible

In a uniform halo, a quarter of a period moves a star from $`(x,v)`$ to $`(v,-x)`$. Take two perpendicular directions $`a`$, $`b`$, and let $`p(X,V)`$ be the joint density of $`X=x\cdot a`$ and $`V=v\cdot b`$. In a uniform halo $`p(X,V)=p(V,X)`$. Data with this symmetry have exactly one matching stationary $`f_1`$ in a uniform halo, but this $`f_1`$ can have negative values. All virial relations are satisfied.

The stars of halo 2 fill the region $`r^2+|v|^2+c\,r^2|v|^2<1`$. This region does not change when $`r`$ and $`|v|`$ are exchanged. Thus the data of halo 2 have the symmetry of a uniform halo, although halo 2 is not uniform. The remaining question is if the matching $`f_1`$ is positive. Theorem 1 says that it is.

## 4. Reduction to two components

Let $`\hat F(k,h)`$ be the Fourier transform of the star density $`F(x,v)`$ on $`\mathbb R^6`$. The Fourier transform of $`P`$ (as a function of the two sky coordinates and $`v`$) is $`\hat F(k,hb)`$, where $`b`$ is the line of sight and $`k\perp b`$. Since $`F`$ is invariant under rotations, this number depends only on $`|k|`$ and $`|h|`$, and it is equal to $`\hat p(|k|,|h|)`$. Hence $`p_1=p_2`$ implies $`P_1=P_2`$ almost everywhere. For fixed sky position and $`v`$, the edge of each star region has measure zero in the slice $`(z,v_x,v_y)`$. Since $`f_1`$ and $`f_2`$ are bounded, have compact support and are continuous off the edge, $`P_1`$ and $`P_2`$ are continuous everywhere. So they are equal everywhere.

## 5. Proof of Theorem 1

**(a)** $`r^2\Phi_2'=(1+c)r^3(1+cr^2)^{-2}`$ has the derivative $`(1+c)r^2(3-cr^2)(1+cr^2)^{-3}`$. This is positive for $`r\le1`$, $`c<3`$. The factors $`1-cr^2/3`$ and $`(1+cr^2)^{-3}`$ decrease.

Use the variables $`\tilde x,\tilde v`$ and omit the tilde. This multiplies $`p_1`$ and $`p_2`$ by the same constant. The stars of model 2 fill $`(1+|x|^2)(1+|v|^2)< C`$, because $`E<-1/2c`$ is the same as $`|v|^2<(1-r^2)/(1+cr^2)`$ in the first units. $`C`$ is between $`1`$ and $`4`$. Write $`f_1^C`$, $`p_1^C`$, $`p_2^C`$ to show the dependence on $`C`$, and let $`Q=(1+X^2)(1+V^2)`$.

**Step 0. Model 2.** Integration over the four components that are not observed gives

```math
p_2^C=\pi^2\int_{X^2}^{C/(1+V^2)-1}\Big(\frac C{1+\rho}-1-V^2\Big)d\rho=\pi^2\big[C\ln(C/Q)-C+Q\big]\quad(Q< C),
```

and $`p_2^C=0`$ for $`Q\ge C`$. This formula has a sense for all $`C>1`$, and

```math
\int_1^\infty C^{-s-2}\,p_2^C\,dC=\frac{\pi^2}{s^2(s+1)}\,Q^{-s}\qquad(s>0).\qquad\mathrm{(2)}
```

**Step 1. A family with $`p=Q^{-s}`$.** For $`s>\tfrac32`$ let

```math
N(n)=1+|x|^2+|v|^2+|n|^2+(n\cdot x)^2+(n\cdot v)^2+2i\,n\cdot(x\times v),
```

```math
\Psi_s(x,v)=k_s\int_{\mathbb R^3}\sqrt{1+|n|^2}\;N(n)^{-s-5/2}\,d^3n,\qquad k_s=\frac{s\,\Gamma(s+\frac52)}{\pi^{7/2}\,\Gamma(s)}.
```

*Claim: $`\Psi_s\in L^1(\mathbb R^6)`$, and its density of $`(X,V)`$ is $`Q^{-s}`$ for almost all $`(X,V)`$.*

Integrability. $`|N|\ge\mathrm{Re}\,N`$. For fixed $`n`$, $`\int(\mathrm{Re}\,N)^{-s-5/2}dx\,dv=\mathrm{const}\cdot(1+|n|^2)^{3-s-5/2}(1+|n|^2)^{-1}`$, because each of the quadratic forms $`|x|^2+(n\cdot x)^2`$ and $`|v|^2+(n\cdot v)^2`$ has the determinant $`1+|n|^2`$. With the factor $`\sqrt{1+|n|^2}`$ the result is $`\mathrm{const}\cdot(1+|n|^2)^{-s}`$, which has a finite integral for $`s>\tfrac32`$. Fubini's theorem applies below.

Fourier transform. Write $`N^{-s-5/2}=\Gamma(s+\frac52)^{-1}\int_0^\infty t^{s+3/2}e^{-tN}dt`$. Let $`w=|n|`$ and $`\hat n=n/w`$. The quadratic form $`N-1-w^2`$ in $`(x,v)\in\mathbb R^6`$ has determinant $`(1+w^2)^4`$, and

```math
\int e^{-tN-ik\cdot x-ih\cdot v}\,dx\,dv=\Big(\frac\pi t\Big)^3\frac{e^{-t(1+w^2)}}{(1+w^2)^2}\exp\Big(-\frac{|k|^2+|h|^2-2i\,w\,\hat n\cdot(k\times h)}{4t(1+w^2)}\Big).
```

Take $`k\perp h`$ and let $`\kappa=|k|`$, $`\eta=|h|`$, $`J=\kappa\eta`$. Substitute $`\tau=t(1+w^2)`$. The mean over $`\hat n`$ of the last factor is $`e^{-(\kappa^2+\eta^2)/4\tau}\sin(\zeta w)/(\zeta w)`$ with $`\zeta=J/2\tau`$. The $`w`$-integral is, by parts and by Basset's formula with $`\nu=s-\tfrac12`$,

```math
\int_0^\infty\frac{w\sin(\zeta w)}{\zeta(1+w^2)^{s+1}}dw=\frac1{2s}\int_0^\infty\frac{\cos(\zeta w)}{(1+w^2)^s}dw=\frac{\sqrt\pi}{2s\,\Gamma(s)}\Big(\frac\zeta2\Big)^{\nu}K_\nu(\zeta).
```

The $`\tau`$-integral is Macdonald's formula $`\int_0^\infty e^{-\tau-(\kappa^2+\eta^2)/4\tau}K_\nu(\kappa\eta/2\tau)\,d\tau/\tau=2K_\nu(\kappa)K_\nu(\eta)`$. Together,

```math
\hat\Psi_s=\frac{4\pi}{\Gamma(s)^2}\Big(\frac{\kappa\eta}4\Big)^{\nu}K_\nu(\kappa)K_\nu(\eta),
```

which is the transform of $`Q^{-s}`$, because $`(1+X^2)^{-s}`$ has the transform $`\frac{2\sqrt\pi}{\Gamma(s)}(\kappa/2)^\nu K_\nu(\kappa)`$. For $`k\parallel a`$ and $`h\parallel b`$ this proves the claim.

**Step 2. Move the contour.** Let $`\ell=x\times v`$ and $`L=|\ell|`$. Since $`A\ell=\ell`$,

```math
N(n)=D+(n+i\ell)^TA\,(n+i\ell).
```

Let $`L<1`$. Replace $`n`$ by $`n-i\lambda\ell`$ and let $`\lambda`$ go from $`0`$ to $`1`$. Then $`\mathrm{Re}(1+n\cdot n)\ge1-L^2>0`$, and $`\mathrm{Re}\,N\ge D-(1-\lambda)^2L^2>0`$, and both grow like $`|n|^2`$. No singularity is crossed, so

```math
\Psi_s=k_s\int\sqrt{1-L^2+|n|^2-2i\,n\cdot\ell}\;(D+n^TAn)^{-s-5/2}\,d^3n\qquad(L<1).
```

**Step 3. Mellin transform of $`f_1`$.** Let $`L<1`$ and use (1) for all $`C>D`$. The integral in (1) is $`O(C-D)`$ at $`C=D`$ and $`O(C^{3/2})`$ for large $`C`$, so integration by parts in $`C`$ has no boundary terms. All integrals converge absolutely. Then use $`\int_N^\infty C^{-s-3}(C-N)^{-1/2}dC=\sqrt\pi\,\frac{\Gamma(s+5/2)}{\Gamma(s+3)}N^{-s-5/2}`$ with $`N=D+n^TAn`$. The imaginary part of the square root is odd in $`n`$ and gives zero. The result is

```math
\int_D^\infty C^{-s-2}f_1^C\,dC=\frac{\Gamma(s+\frac52)}{\pi^{3/2}\,\Gamma(s+2)}\cdot\frac{\Psi_s}{k_s}=\frac{\pi^2}{s^2(s+1)}\Psi_s\qquad(L<1).\qquad\mathrm{(3)}
```

**Step 4. Proof of (b).** Let $`T=C-D`$ and $`n=\sqrt T\,A^{-1/2}\mu`$. Then (1) becomes $`\pi^{-2}D^{-1/2}\,\partial_T\big[T\int_{|\mu|<1}\mathrm{Re}\sqrt Z\,(1-|\mu|^2)^{-1/2}d^3\mu\big]`$ with $`Z=1-L^2+|n|^2-2i\,n\cdot\ell`$. Thus

```math
f_1=\frac1{\pi^2\sqrt D}\int_{|\mu|<1}\mathrm{Re}\left[\frac{2(1-L^2)+3|n|^2-5i\,n\cdot\ell}{2\sqrt Z}\right]\frac{d^3\mu}{\sqrt{1-|\mu|^2}}.\qquad\mathrm{(4)}
```

Write $`\sqrt Z=\alpha-i\beta`$ with $`\alpha>0`$. Then $`\alpha\beta=n\cdot\ell`$, so $`\beta`$ and $`n\cdot\ell`$ have the same sign. The real part in (4) is $`\{[2(1-L^2)+3|n|^2]\alpha+5(n\cdot\ell)\beta\}/2|Z|>0`$. So $`f_1>0`$ if $`L<1`$.

This is always the case where it is necessary: $`|x|^2+|v|^2\ge2L`$ gives $`(1+L)^2\le D< C<4`$, so $`L< \sqrt C-1<1`$. This is the point where $`c<3`$ is used. Since $`|Z|\ge1-L^2\ge1-(\sqrt C-1)^2`$, $`f_1`$ is bounded. The integral over the ball depends only on the eigenvalues of $`A`$ and on $`L`$, because $`\ell`$ is an eigenvector of $`A`$. The eigenvalues are functions of $`|x|^2+|v|^2`$ and $`L`$. So $`f_1`$ is a function of $`E=\tfrac12(|x|^2+|v|^2)`$ and $`L`$. This proves (b), and $`f_1`$ is stationary in halo 1.

**Step 5. Proof of (c).** Let $`s\ge2`$ be an integer. For almost all $`(X,V)`$, Step 1 is true for all these $`s`$, and all integrals below converge absolutely. Take such a pair. Multiply Step 1 by $`\pi^2/s^2(s+1)`$ and split the integral over the four other components into $`L<1`$ and $`L\ge1`$.

*Part $`L<1`$.* By (3) and Tonelli's theorem ($`f_1^C>0`$), this part is $`\int_1^4C^{-s-2}p_1^C\,dC+r_s`$, where $`r_s`$ is the integral over $`C\ge4`$ and $`L<1`$. For $`C<4`$ the condition $`L<1`$ is automatic, so $`p_1^C`$ is complete. Moreover $`0\le r_s\le4^{2-s}r_2`$.

*Part $`L\ge1`$.* Replace $`n`$ by $`n-i\lambda\ell/L`$ and let $`\lambda\uparrow1`$. Then $`\mathrm{Re}(1+n\cdot n)\ge1-\lambda^2`$, and

```math
\mathrm{Re}\,N=1+|x|^2+|v|^2+2\lambda L-\lambda^2+|n|^2+(n\cdot x)^2+(n\cdot v)^2>0.
```

At $`\lambda=1`$, $`\mathrm{Re}\,N\ge|x|^2+|v|^2+2L\ge4L\ge4`$. Also $`\mathrm{Re}\,N\ge M`$, where $`M=1+|x|^2+|v|^2+|n|^2+(n\cdot x)^2+(n\cdot v)^2`$ is the majorant of Step 1, and $`|1+n\cdot n|\le|n|^2+2|n|\le2(1+|n|^2)`$. So this part of $`\Psi_s`$ is at most $`k_s\,4^{2-s}\int\sqrt{2(1+|n|^2)}\,M^{-9/2}d^3n`$ in absolute value. The integral of the right side over the four components is finite for almost all $`(X,V)`$ (Step 1 with $`s=2`$). Thus this part is $`O(k_s4^{-s})`$, and $`k_s`$ grows like a power of $`s`$.

Compare with (2), where the part $`C\ge4`$ is also $`O(4^{-s})`$:

```math
\int_1^4C^{-s-2}\,(p_2^C-p_1^C)\,dC=O(4^{-s}s^4)\qquad(s=2,3,\dots).
```

Put $`C=4e^{-\sigma}`$ and $`g(\sigma)=(p_2^C-p_1^C)/C`$, $`0< \sigma< \ln4`$. Then $`\int_0^{\ln4}e^{s\sigma}g(\sigma)d\sigma=O(s^4)`$. For each $`\delta>0`$, $`\int_\delta^{\ln4}e^{s(\sigma-\delta)}g\,d\sigma`$ is bounded for all integers $`s\ge2`$. The function $`g`$ is integrable. By the theorem on bounded moments (Mikusiński 1951; see the lemma below), $`g=0`$ almost everywhere on $`(\delta,\ln4)`$. So $`p_1^C=p_2^C`$ for almost all $`C\in(1,4)`$.

Finally, $`p_1^C`$ is continuous in $`(X,V,C)`$: $`f_1^C`$ is bounded for $`C\le C_0<4`$, it has compact support, and it is continuous except on the set $`D=C`$, which has measure zero in each four-dimensional slice. $`p_2^C`$ is continuous too. So the equality is true for all $`X`$, $`V`$ and all $`C\in(1,4)`$. With section 4 this proves (c). $`\blacksquare`$

**Lemma (bounded moments).** Let $`g\in L^1(0,T)`$ and $`\big|\int_0^Te^{nu}g(u)\,du\big|\le M`$ for all integers $`n\ge n_0`$. Then $`g=0`$ almost everywhere.

*Proof.* Let $`0< t< T`$ and $`n\ge n_0`$. Expand the exponential function:

```math
\int_0^T\big(1-\exp(-e^{n(u-t)})\big)g(u)\,du=\sum_{j\ge1}\frac{(-1)^{j-1}}{j!}e^{-jnt}\int_0^Te^{jnu}g(u)\,du.
```

The right side is at most $`M(\exp(e^{-nt})-1)`$ in absolute value, which goes to $`0`$ as $`n\to\infty`$. The left side goes to $`\int_t^Tg\,du`$. So this integral is zero for each $`t`$. $`\blacksquare`$

## 6. The edge law

**Lemma.** In a regular-edge model let $`s(L)=e'(L)`$. For $`R\neq R_c`$ and $`L=RW(R)`$, as $`u\downarrow0`$,

```math
P(R,W-u)\sim\frac{(2\pi)^{3/2}\Gamma(k+1)}{\Gamma(k+\frac52)}\;a(L)\,(W-sR)^{k+1/2}\,L^{1/2}\,(s-W')^{-1/2}\,u^{k+3/2}.\qquad\mathrm{(5)}
```

*Proof.* Let $`x=(R,0,z)`$, and let the velocity be $`(v_x,v_y,v)`$ with the line of sight along the third axis. Let $`g=e(L)-E`$. By (H3), $`g=0`$ at $`z=v_x=v_y=0`$, $`v=W`$, so

```math
\tfrac12W^2+\Phi(R)=e(RW).\qquad\mathrm{(6)}
```

With $`v=W-u`$ and $`z,v_x,v_y`$ of order $`\sqrt u`$, $`L=Rv-zv_x+Rv_y^2/2W+o(u)`$. Then $`g=(W-sR)u-\tfrac12q+o(u)`$ with $`q=\Omega^2z^2+2s\,zv_x+v_x^2+(1-sR/W)v_y^2`$ and $`\Omega^2=\Phi'(R)/R`$. The matrix $`H`$ of $`q`$ has the determinant $`(\Omega^2-s^2)(1-sR/W)`$. The derivative of (6) gives

```math
\Omega^2-s^2=\Big(\frac WR-s\Big)(s-W').\qquad\mathrm{(7)}
```

(H3) says that the other points of the slice do not contribute as $`u\to0`$. The integral of $`a\,(g_0-\frac12q)_+^k`$ over $`\mathbb R^3`$ is $`(2\pi)^{3/2}\frac{\Gamma(k+1)}{\Gamma(k+5/2)}a\,g_0^{k+3/2}(\det H)^{-1/2}`$. With $`g_0=(W-sR)u`$ and (7) this is (5). $`\blacksquare`$

Positive definite $`H`$ means $`W-sR>0`$ and $`\Omega^2>s^2`$, so also $`s-W'>0`$.

**Comparison of two models with the same $`P`$.** They have the same $`W`$ and, by (5), the same $`k`$. Let $`0< L< L_m`$. The equation $`RW(R)=L`$ has two solutions $`R_1< R_c< R_2`$: the same orbit is seen at its pericentre and at its apocentre. Write $`v_i=W(R_i)/R_i`$ and $`m_i=-W'(R_i)`$. Then $`v_1>v_2>0`$, and $`m_1\le v_1`$, $`m_2\ge v_2`$, since $`(RW)'=R(v_i-m_i)`$. Divide (5) at $`R_1`$ by (5) at $`R_2`$. The factor $`a(L)`$ cancels. For the two slopes $`s`$ and $`\bar s`$ of the two models,

```math
\Theta(s)=\Theta(\bar s),\qquad\Theta(s)=\ln\frac{s+m_1}{s+m_2}-(2k+1)\ln\frac{v_1-s}{v_2-s}.\qquad\mathrm{(8)}
```

If $`s=\bar s`$ for all $`L`$, then the two functions $`e`$ differ by a constant, and by (6) the two potentials differ by a constant.

**Remark (the mass that the data do fix).** By (7), $`\Omega^2(R)-s^2=(v-s)(m+s)`$ with $`v=W/R`$, $`m=-W'`$, so $`\Omega^2=vm+s(v-m)`$. At $`R\to R_c`$, $`v-m\to0`$ and $`|s|< \Omega`$. So $`\Omega(R_c)=W(R_c)/R_c`$ for each regular-edge model: the data fix the mass inside $`R_c`$. For the pair of Theorem 1, $`R_c^2=(\sqrt{1+c}-1)/c`$, and the two enclosed masses are equal there.

## 7. Proof of Theorem 2

Model 2 is a regular-edge model with $`e=-1/2c`$, $`k=0`$, $`a=1`$ and $`W^2=(1-R^2)/(1+cR^2)`$. (H3) is true for each constant $`e`$ if $`\Phi'>0`$, since $`v^2\le2(e-\Phi(r))-v_x^2-v_y^2`$. $`R^2W^2`$ has one maximum.

Model 1 has $`e=\tfrac12(1-cL^2)`$, $`s=-cL`$, $`k=0`$. By (4) at $`T=0`$, $`a(L)=\sqrt{(1-c^2L^2)/(1+c)}>0`$. For (H3), $`L^2=(R^2+z^2)v_y^2+(zv_x-Rv)^2`$; the maximum over $`v_x,v_y`$ of $`1-2E-cL^2`$ is $`1-R^2-v^2-cR^2v^2-z^2\big(1-\frac{c^2R^2v^2}{1+cz^2}\big)`$. By Theorem 1, no star has $`|v|>W(R)`$, so $`cRv\le cL_m=\sqrt{1+c}-1<1`$ and the bracket is positive. So the maximum is only at $`z=0`$, and it is not degenerate.

For $`k=0`$, (8) with $`\bar s=0`$ is

```math
(s+m_1)(v_2-s)\,m_2v_1=(s+m_2)(v_1-s)\,m_1v_2 .
```

This is a polynomial equation of degree at most $`2`$ in $`s`$. It is not an identity: the left side is zero at $`s=v_2`$, and the right side is not zero there, since $`v_1>v_2>0`$, $`m_2>0`$, and $`m_1>0`$ ($`W`$ decreases). So it has at most two roots. Models 1 and 2 have the same $`P`$, so $`0`$ and $`-cL`$ are roots. They are different for $`L>0`$. A third model has $`s(L)\in\{0,-cL\}`$ for each $`L\in(0,L_m)`$. $`s`$ is continuous, so it is $`0`$ for all $`L`$ or $`-cL`$ for all $`L`$. $`\blacksquare`$

## 8. Proof of Theorem 3

Let the first model have $`\bar s=0`$ and the frequency $`\Omega`$. (H1) for $`W`$: the derivative of $`R^2W^2`$ is $`2R(W^2-R\Phi')`$, and $`W^2-R\Phi'`$ decreases since the density is positive ($`(r^2\Phi')'>0`$ gives $`(R\Phi')'>-\Phi'`$). By (7), $`\Omega^2(R_i)=v_im_i`$. The mean interior density is $`3\Omega^2/4\pi`$, so

```math
v_1m_1\ge v_2m_2.\qquad\mathrm{(9)}
```

Consider $`\Theta(s)-\Theta(0)`$ on the interval $`\max(-m_1,-m_2)< s< v_2`$. Its derivative is

```math
\Theta'(s)=\frac{m_2-m_1}{(s+m_1)(s+m_2)}-(2k+1)\frac{v_1-v_2}{(v_1-s)(v_2-s)}.\qquad\mathrm{(10)}
```

**(i) $`s=0`$ is a simple root for all $`L`$.** Since $`W^2=2(e-\Phi)`$, $`W(R_1)^2-W(R_2)^2=\int_{R_1^2}^{R_2^2}\Omega^2d(r^2)\le\Omega^2(R_1)(R_2^2-R_1^2)`$. With $`\Omega_i=\Omega(R_i)`$ and $`W_i=W(R_i)`$,

```math
\frac{W_1^2}{\Omega_1^2}-\frac{W_2^2}{\Omega_2^2}=\frac{W_1^2-W_2^2}{\Omega_1^2}-W_2^2\Big(\frac1{\Omega_2^2}-\frac1{\Omega_1^2}\Big)\le R_2^2-R_1^2 .
```

Since $`\frac1{m_i}=\frac{v_i}{\Omega_i^2}=\frac{W_i^2}{L\,\Omega_i^2}`$ and $`\frac1{v_i}=\frac{R_i^2}L`$, this gives $`\Theta'(0)=\frac1{m_1}-\frac1{m_2}-(2k+1)\big(\frac1{v_2}-\frac1{v_1}\big)\le-2k\,\frac{R_2^2-R_1^2}L<0`$.

**(ii) $`s=0`$ for $`L`$ near $`L_m`$, second statement of the theorem.** The rotation curve satisfies $`V^2(R_i)=R_i^2\Omega_i^2=L\,m_i`$. If it does not increase near $`R_c`$, then $`m_1\ge m_2`$ for $`L`$ near $`L_m`$. Both terms of (10) are then $`\le0`$ and the second is negative. So $`\Theta`$ is strictly monotone and $`s=0`$ is the only root.

**(iii) $`s=0`$ for $`L`$ near $`L_m`$, first statement.** Assume that $`s=s(L)\neq0`$ for a sequence $`L\to L_m`$. Then $`R_1,R_2\to R_c`$ and $`m_1,m_2,v_1,v_2\to c_0=W(R_c)/R_c`$, since $`(RW)'=0`$ at $`R_c`$. Write $`y=\ln\frac{s+m_2}{s+m_1}`$, $`y_0=\ln\frac{m_2}{m_1}`$, $`q=\ln\frac{v_1-s}{v_2-s}>0`$, $`q_0=\ln\frac{v_1}{v_2}>0`$. Equation (8) is

```math
y-y_0=(2k+1)(q_0-q).\qquad\mathrm{(11)}
```

By (ii) we can assume $`m_2>m_1`$, so $`y,y_0>0`$. Then $`y\le y_0+(2k+1)q_0\to0`$ and $`q\le q_0+y_0/(2k+1)\to0`$.

*$`s`$ stays away from $`0`$.* If $`s\to0`$ on a subsequence, then by Rolle's theorem $`\Theta'(\xi)=0`$ for some $`\xi`$ between $`0`$ and $`s`$. By (10), $`m_2-m_1=(2k+1+o(1))(v_1-v_2)`$. But (9) gives $`m_2-m_1\le\frac{m_1}{v_2}(v_1-v_2)=(1+o(1))(v_1-v_2)`$. This is a contradiction, since $`k>0`$.

*Ratio of $`y`$ and $`q`$.* Exactly, $`e^{y_0}-1=(e^y-1)(1+\frac s{m_1})`$ and $`e^{q_0}-1=(e^q-1)(1-\frac s{v_2})`$. Since $`y,q\to0`$, (11) becomes $`-\frac s{c_0}\,y\,(1+o(1))=-(2k+1)\frac s{c_0}\,q\,(1+o(1))`$. As $`|s|`$ is bounded below, $`y/q\to2k+1>1`$.

*Contradiction.* By (7), the frequency $`\Omega_*`$ of the second halo satisfies $`\Omega_*^2(R_i)-s^2=(v_i-s)(s+m_i)`$. The quotient of the values at $`R_1`$ and $`R_2`$ is $`e^{q-y}<1`$. So $`\Omega_*^2(R_1)< \Omega_*^2(R_2)`$: the mean interior density of the second halo increases near $`R_c`$. This is excluded.

**(iv) All $`L`$.** The set of $`L\in(0,L_m)`$ with $`s(L)=0`$ is closed because $`s`$ is continuous. It is open by (i): near $`(L,0)`$ the only root of (8) is $`s=0`$. It is not empty by (ii) or (iii). So $`s=0`$ for all $`L`$, and (6) gives the result. $`\blacksquare`$

## 9. Limits

- The stars have a largest energy or a largest radius with a sharp boundary. In Theorem 1, $`f_2`$ is a step and $`f_1`$ has a jump. Distributions without an edge are not covered.
- Theorem 1 gives two cores with different central densities. It does not give a core and a cusp ($`\rho\propto1/r`$ at the centre) with the same complete data. That question stays open.
- Theorems 2 and 3 compare regular-edge models only.
- Theorem 1 is about one star population in each halo. Other populations in halo 2 separate it from halo 1. Examples are stars with $`f\propto(E_0-E)^k`$, $`k>0`$ (Theorem 3), or two populations with different cut-off energies.
- Pairs with a continuous $`f`$ are not proved. `explore_continuous.py` fits $`f_1,f_2\ge0`$ to the condition $`P_1=P_2`$ for potentials from the edge law; `exploration.txt` has the output. For $`k=0.05`$, with both densities decreasing outward, the largest relative mismatch falls from $`2\times10^{-3}`$ to $`1\times10^{-6}`$ as the degree of the fit goes from 2 to 8. For $`k=0.25`$, both mean densities decrease and it falls to $`3\times10^{-6}`$, but the density of the second halo does not decrease everywhere. For $`k=0.5`$ and $`k=1`$ it falls to $`3\times10^{-5}`$ and $`1\times10^{-3}`$, but the density of the second halo increases outward in some region in all cases tested.
- `explore_other_stars.py` fits a partner for $`f_2=a(L)\times`$ step. The partner is positive if $`a(L)`$ does not change too much with $`L`$, and it is negative in places for $`a\propto L^2`$ and $`a\propto L^4`$.
- For $`r>1`$ the halos are free, because no star goes there. The stars are tracers without mass. No measured data were used.

## 10. References

- H. Dejonghe, D. Merritt, ApJ 391, 531 (1992), doi:10.1086/171368.
- D. Merritt, P. Saha, ApJ 409, 75 (1993). O. Gerhard, MNRAS 265, 213 (1993). D. Merritt, astro-ph/9510150.
- E. Vasiliev, M. Valluri, ApJ 889, 39 (2020), arXiv:1912.04288.
- D. Goel, Zenodo, doi:10.5281/zenodo.25349084 (2026, not refereed).
- J. Mikusiński, Colloq. Math. 2, 138 (1951), doi:10.4064/cm-2-2-138-141.
