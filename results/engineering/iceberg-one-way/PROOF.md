# Can a homogeneous convex body float in only one stable position?

## 1. Statement

A body $`K\subset\mathbb R^3`$ is a compact convex set with interior points. It is homogeneous. Its density divided by the density of the liquid is $`\rho\in(0,1)`$. The liquid is at rest, its surface is flat and unbounded, and gravity is uniform. Surface tension is neglected. $`V`$ is the volume of $`K`$ and $`G`$ is its centroid.

An orientation is given by the unit vector $`v\in S^2`$ that points down, written in the frame of the body. Rotation about the vertical and horizontal translation do not change the energy, so they are not counted. For each $`v`$ there is one number $`t(v)`$ such that the cap $`\{x\in K: x\cdot v\ge t(v)\}`$ has the volume $`\rho V`$ (Archimedes). $`B(v)`$ is the centroid of this cap (the centre of buoyancy). Define

```math
U_\rho(v)=(B(v)-G)\cdot v .\qquad\mathrm{(1)}
```

The orientation $`v`$ is an *equilibrium* if $`B(v)-G`$ is parallel to $`v`$. An equilibrium is *stable* if $`v`$ is a strict local minimum of $`U_\rho`$.

**Theorem 1 (density one half).** Let $`\rho=1/2`$. For each body $`K`$, $`U_{1/2}(v)=U_{1/2}(-v)`$ for all $`v`$. Thus the position of least energy is never unique: if $`v`$ has the least energy, then the body upside down, $`-v`$, has the least energy too. If there is one stable equilibrium, there are at least two. This does not use convexity.

**Theorem 2 (all other densities).** Let $`\rho\in(0,1)`$, $`\rho\ne 1/2`$. For each $`\delta>0`$ and each integer $`k`$ there is a convex homogeneous body $`K`$ with these properties.

1. Its boundary is real-analytic, has positive curvature, and is $`\delta`$-close to the unit sphere in $`C^k`$.
2. It has exactly two equilibria. One is a nondegenerate minimum of $`U_\rho`$ (stable). The other is a nondegenerate maximum of $`U_\rho`$ (unstable).

**Corollary.** A convex homogeneous body that floats in exactly two configurations exists if and only if $`\rho\neq1/2`$. This answers the question of Beig and Schmidt (Proc. R. Soc. A 477 (2021), after their Theorem 3).

**Theorem 3 (small errors are permitted).** Let $`K`$ be a body from Theorem 2 for the density $`\rho`$, with the radial function $`r`$. There is $`\eta>0`$ with this property. Take an object with the radial function $`r'`$ (from the same interior point), the mean relative density $`\rho'`$ and the centre of mass $`G'`$. It need not be convex or homogeneous. If $`|\rho'-\rho|< \eta`$, $`\|r'-r\|_{C^1}< \eta`$ and $`|G'-G|< \eta`$, then it has exactly two equilibria, one stable and one unstable.

Theorem 2 is an existence result near the ball. Section 7 gives larger shapes found by computation, and a proof for explicit polyhedra (Theorem 4). Section 8 treats two dimensions, where the convex case stays open.

## 2. Energy and equilibria

Put $`s_+=\max(s,0)`$ and

```math
F(v,t)=\int_K (x\cdot v-t)_+\,dx .\qquad\mathrm{(2)}
```

Place the body with the direction $`v`$ down and with the point $`x`$ at the depth $`x\cdot v-t`$. The potential energy of the body and the liquid is, up to a constant,

```math
E(v,t)=\rho_w g\,\bigl[F(v,t)+\rho V t-\rho V\,G\cdot v\bigr].\qquad\mathrm{(3)}
```

The first term is the work to lift the displaced liquid to the surface. The other two terms are the energy of the body, which has the mass $`\rho\rho_wV`$. We have $`-\partial_tF=\mathrm{vol}\{x\in K:x\cdot v>t\}`$, and $`\partial_t^2F`$ is the area of the waterplane section, which is positive while the plane meets the interior of $`K`$. Thus $`E`$ is convex in $`t`$, with one minimum at $`t=t(v)`$, and

```math
\min_tE(v,t)=\rho_wg\,\rho V\,U_\rho(v).\qquad\mathrm{(4)}
```

For $`w\perp v`$ the envelope rule gives

```math
dU_\rho(v)[w]=\frac1{\rho V}\int_{\rm cap}x\cdot w\,dx-G\cdot w=(B(v)-G)\cdot w .\qquad\mathrm{(5)}
```

So the critical points of $`U_\rho`$ are exactly the equilibria. A strict local minimum of $`U_\rho`$ is a strict local minimum of $`E`$ in $`(v,t)`$, thus it is stable. At a nondegenerate maximum the energy decreases in each direction of tilt, thus the equilibrium is unstable.

**Second derivative.** Extend $`\Phi(y)=\min_t\,[F(y,t)+\rho Vt]-\rho V\,G\cdot y`$ to $`y\in\mathbb R^3\setminus\{0\}`$. It is homogeneous of degree one and equals $`\rho V U_\rho`$ on $`S^2`$. For $`|y|=1`$ the Hessian of $`F`$ in $`(y,t)`$ is $`\int_{\Sigma}(x,-1)\otimes(x,-1)\,dS`$, where $`\Sigma`$ is the waterplane section. Elimination of $`t`$ gives $`D^2\Phi=\int_\Sigma(x-x_\Sigma)\otimes(x-x_\Sigma)\,dS`$, where $`x_\Sigma`$ is the centroid of $`\Sigma`$. On the sphere, for a unit vector $`w\perp v`$,

```math
\mathrm{Hess}\,U_\rho(v)[w,w]=\frac{1}{\rho V}\int_\Sigma\bigl((x-x_\Sigma)\cdot w\bigr)^2dS-U_\rho(v).\qquad\mathrm{(6)}
```

This is the classical metacentre formula.

## 3. Duality and Theorem 1

The part of $`K`$ above the water has the volume $`(1-\rho)V`$ and a centroid $`B'`$ with $`\rho(B-G)+(1-\rho)(B'-G)=0`$. It is the cap of $`K`$ for the direction $`-v`$ and the density $`1-\rho`$. Thus

```math
\rho\,U_\rho(v)=(1-\rho)\,U_{1-\rho}(-v).\qquad\mathrm{(7)}
```

(This is Lemma 2 of Beig and Schmidt.) With $`\rho=1/2`$ we get $`U_{1/2}(v)=U_{1/2}(-v)`$. If $`v`$ is a (strict local) minimum, $`-v`$ is one too, and $`-v\ne v`$. This proves Theorem 1. $`\square`$

*Proof of the corollary, case $`\rho=1/2`$.* $`U_{1/2}`$ has a minimum at some $`v`$, thus also at $`-v`$, and a maximum at some $`w`$, thus also at $`-w`$. If there are only two equilibria, then $`w=\pm v`$, so the minimum and the maximum are equal and $`U_{1/2}`$ is constant. Then each orientation is an equilibrium, a contradiction. $`\square`$

Equation (7) also shows that a body is good for $`\rho`$ if and only if it is good for $`1-\rho`$. The stable position is then upside down.

*Remark.* For convex $`K`$ the section by a plane through the interior changes continuously with the plane. So by (6) $`U`$ is of class $`C^2`$. At $`\rho=1/2`$ it is a $`C^2`$ function on the projective plane. By the Lusternik–Schnirelmann theorem it has at least three critical points there. So each body has at least six equilibria at this density.

## 4. First-order change near a ball

Let $`g`$ be a finite sum of spherical harmonics of degrees $`\ge2`$, and let

```math
K_\varepsilon=\{r\omega:\ \omega\in S^2,\ 0\le r\le 1+\varepsilon g(\omega)\}.\qquad\mathrm{(8)}
```

For small $`|\varepsilon|`$ the boundary is real-analytic and near the sphere in each $`C^k`$, so its curvature is positive and $`K_\varepsilon`$ is convex. Let $`t_0=t_0(\rho)`$ be the value of $`t`$ for the unit ball. The cap of the ball has the volume $`\frac\pi3(1-t)^2(2+t)`$, so

```math
(1-t_0)^2(2+t_0)=4\rho .\qquad\mathrm{(9)}
```

The left side decreases strictly from 4 to 0 for $`-1< t_0<1`$. So $`t_0`$ is unique, and $`t_0=0`$ only for $`\rho=1/2`$.

**Lemma 1 (smooth dependence).** Let $`M`$ be a closed manifold with a smooth measure $`\mu`$, let $`Q`$ be a manifold of parameters, and let $`f,h\in C^\infty(M\times Q)`$. If 0 is a regular value of $`f(\cdot,q)`$ for each $`q`$, then $`q\mapsto\int_M h\,f_+\,d\mu`$ is $`C^\infty`$.

*Proof.* Fix $`q_0`$. By a partition of unity on $`M`$ it is sufficient to treat $`h`$ with small support in $`M`$, for $`q`$ near $`q_0`$. If $`f(\cdot,q_0)\neq0`$ on the support, then $`f_+`$ is smooth there for $`q`$ near $`q_0`$. If not, $`f(\cdot,q)`$ can be used as the first coordinate $`y_1`$ in a chart that depends smoothly on $`q`$. The integral becomes $`\int \tilde h(y,q)\,(y_1)_+\,dy`$ with $`\tilde h`$ smooth and of compact support in $`y`$. This is smooth in $`q`$. $`\square`$

**Lemma 2.** There is $`\varepsilon_0>0`$ such that $`(\varepsilon,v)\mapsto U_{\rho,K_\varepsilon}(v)`$ is $`C^\infty`$ on $`(-\varepsilon_0,\varepsilon_0)\times S^2`$. At $`\varepsilon=0`$ it is constant, and with $`V_0=4\pi/3`$

```math
\partial_\varepsilon U_{\rho,K_\varepsilon}(v)\big|_{\varepsilon=0}=\frac1{\rho V_0}\int_{S^2}(\omega\cdot v-t_0)_+\,g(\omega)\,d\omega .\qquad\mathrm{(10)}
```

*Proof.* Write $`F(\varepsilon,v,t)`$ for (2) with $`K=K_\varepsilon`$. In polar coordinates $`F=\int_{S^2}\int_0^{1+\varepsilon g}(r\,\omega\cdot v-t)_+r^2\,dr\,d\omega`$, so

```math
\partial_\varepsilon F=\int_{S^2}g\,(1+\varepsilon g)^2\bigl((1+\varepsilon g)\,\omega\cdot v-t\bigr)_+\,d\omega .\qquad\mathrm{(11)}
```

At $`\varepsilon=0`$ the function $`\omega\mapsto\omega\cdot v-t`$ has only the critical points $`\pm v`$, with the values $`\pm1-t`$. These are not zero if $`|t|<1`$. Fix $`\delta'>0`$ with $`|t_0|<1-\delta'`$. By compactness there is $`\varepsilon_0>0`$ such that 0 is a regular value for all $`v\in S^2`$, $`|t|\le1-\delta'`$ and $`|\varepsilon|< \varepsilon_0`$. By Lemma 1, $`\partial_\varepsilon F`$ is smooth there. $`F(0,v,t)=\pi\int_t^1(1-s^2)(s-t)\,ds`$ is a polynomial in $`t`$. Thus $`F`$ is smooth.

$`V(\varepsilon)`$ and $`V(\varepsilon)G(\varepsilon)`$ are polynomials in $`\varepsilon`$. The equation $`-\partial_tF(\varepsilon,v,t)=\rho V(\varepsilon)`$ has the solution $`t_0`$ at $`\varepsilon=0`$, and $`\partial_t^2F(0,v,t_0)=\pi(1-t_0^2)>0`$. The implicit function theorem and the compactness of $`S^2`$ give a smooth solution $`t(\varepsilon,v)`$ with $`|t|<1-\delta'`$, if $`\varepsilon_0`$ is made smaller. Then

```math
U=\frac{F(\varepsilon,v,t)+\rho V(\varepsilon)t}{\rho V(\varepsilon)}\Big|_{t=t(\varepsilon,v)}-G(\varepsilon)\cdot v
```

is smooth. At $`\varepsilon=0`$ the body is a ball, so $`U`$ does not depend on $`v`$. Because $`g`$ has no parts of degree 0 and 1, $`V'(0)=\int g=0`$ and $`V_0G'(0)=\int\omega g\,d\omega=0`$. The derivative of the bracket with respect to $`t`$ is zero at $`t(\varepsilon,v)`$. So only $`\partial_\varepsilon F`$ contributes, and (11) at $`\varepsilon=0`$ gives (10). $`\square`$

**Lemma 3 (multipliers).** If $`g=\sum_n g_n`$ with $`g_n`$ a harmonic of degree $`n\ge2`$, then the integral in (10) is $`\sum_n\lambda_n(t_0)g_n(v)`$ with

```math
\lambda_n(t)=\frac{2\pi\,(1-t^2)^2\,P_n''(t)}{(n-1)\,n\,(n+1)\,(n+2)} .\qquad\mathrm{(12)}
```

*Proof.* The Funk–Hecke formula gives $`\lambda_n(t)=2\pi\int_t^1(s-t)P_n(s)\,ds`$. The Legendre equation, used two times, gives $`\frac{d^2}{ds^2}\bigl[(1-s^2)^2P_n''(s)\bigr]=(n-1)n(n+1)(n+2)P_n(s)`$. The bracket and its first derivative are zero at $`s=1`$. Two integrations by parts give (12). $`\square`$

So a harmonic of degree $`n`$ is "invisible" at first order exactly if $`P_n''(t_0)=0`$. For $`t_0=0`$ all odd degrees are invisible, in agreement with Theorem 1.

## 5. Functions with only two critical points

The function of $`v`$ in (10) can be prescribed, but only among functions that have no part of degree 1 and no invisible degree. Let $`\theta,\phi`$ be the spherical coordinates, $`z=\cos\theta`$, $`s=\sin\theta`$.

**Lemma 4 (exact computation, part A).** For $`2\le n\le17`$ let $`R_n=P_n''`$ if $`n`$ is even and $`R_n=P_n''/z`$ if $`n`$ is odd. These are polynomials, $`R_2`$ and $`R_3`$ are nonzero constants, and $`R_n,R_m`$ have no common zero if $`n\neq m`$.

**Lemma 5 (exact computation, part B).** The file `coefs.json` gives five functions of the form

```math
f=\sum_{n,m}c_{nm}\,s^m\,\frac{d^mP_n}{dz^m}(z)\cos m\phi,\qquad m\ \text{even},\quad n+\tfrac m2\ \text{odd},\qquad\mathrm{(13)}
```

with decimal coefficients. They are finite sums of harmonics of these degrees:

| name | degrees used |
|---|---|
| `general` | 2, 3, 4, 5, 6, 7 |
| `no4` | 2, 3, 5, …, 11 |
| `no5` | 2, 3, 4, 6, …, 17 |
| `no6` | 2, 3, 4, 5, 7, …, 13 |
| `no7` | 2, …, 6, 8, 9 |

Each of them has exactly two critical points on $`S^2`$, the poles $`z=\pm1`$. One is a nondegenerate minimum and one is a nondegenerate maximum.

*Proof.* Put $`c=\cos2\phi`$. With $`\cos m\phi=T_{m/2}(c)`$ and $`\sin m\phi=\sin2\phi\,\mathcal U_{m/2-1}(c)`$ (Chebyshev polynomials) the gradient is

```math
\frac{\partial f}{\partial\theta}=s\,A(z,c),\qquad \frac1s\frac{\partial f}{\partial\phi}=s\,\sin2\phi\,D(z,c),\qquad |\nabla f|^2=s^2\bigl(A^2+(1-c^2)D^2\bigr),\qquad\mathrm{(14)}
```

where $`A`$ and $`D`$ are polynomials in $`z`$ and $`c`$ with rational coefficients. The program `certify.py` proves that $`A^2+(1-c^2)D^2>0`$ on the closed rectangle $`0\le z\le1`$, $`-1\le c\le1`$. It divides the rectangle into boxes. On each box, either all Bernstein coefficients of $`A`$ have the same strict sign, or all those of $`D`$ have the same strict sign and the box does not touch $`c=\pm1`$. All numbers are integers or fractions. The condition in (13) gives $`f(-z,\phi+\pi/2)=-f(z,\phi)`$, which maps $`(z,c)`$ to $`(-z,-c)`$, so the inequality holds for $`-1\le z\le1`$ also.

Thus there is no critical point with $`s\neq0`$. The poles are critical because (13) has no term with $`m=1`$. The Hessian of $`f`$ at a pole, applied to a unit vector $`e`$ with the azimuth $`\phi`$, has the length $`\lim|\nabla f|/s`$, which is $`(A^2+(1-c^2)D^2)^{1/2}>0`$ at $`z=\pm1`$. So both poles are nondegenerate. A continuous function on $`S^2`$ has a minimum and a maximum, and $`f`$ is not constant. So one pole is the minimum and the other is the maximum. $`\square`$

## 6. Proof of Theorems 2 and 3

*Proof of Theorem 2.* Let $`\rho\ne1/2`$. Then $`t_0\ne0`$ and $`|t_0|<1`$. By Lemma 4, $`P_2''(t_0)\ne0`$, $`P_3''(t_0)\neq0`$, and at most one $`n\in\{2,\dots,17\}`$ has $`P_n''(t_0)=0`$.

Choose $`f`$ as follows. If $`P_n''(t_0)\ne0`$ for $`n=4,5,6,7`$, take $`f`$ = `general`. If $`P_{n_0}''(t_0)=0`$ for one $`n_0\in\{4,5,6,7\}`$, take the function `no`$`n_0`$. In both cases $`\lambda_n(t_0)\neq0`$ for each degree $`n`$ that occurs in $`f=\sum f_n`$. Put

```math
g=\sum_n\frac{f_n}{\lambda_n(t_0)} .\qquad\mathrm{(15)}
```

By Lemmas 2 and 3, and Taylor's formula in $`\varepsilon`$ with a remainder that is smooth in $`v`$,

```math
U_{\rho,K_\varepsilon}(v)=U_{\rho,K_0}+\frac{\varepsilon}{\rho V_0}\,f(v)+\varepsilon^2R(\varepsilon,v),\qquad R\in C^\infty .\qquad\mathrm{(16)}
```

So $`\frac{\rho V_0}{\varepsilon}(U_{\rho,K_\varepsilon}-U_{\rho,K_0})\to f`$ in $`C^2(S^2)`$ when $`\varepsilon\downarrow0`$. The function $`f`$ has two critical points and both are nondegenerate. Near each of them the Hessian stays definite, so there is exactly one critical point there for small $`\varepsilon`$. Outside these neighbourhoods $`|\nabla f|`$ has a positive lower bound, so there is no critical point for small $`\varepsilon`$. Thus $`U_{\rho,K_\varepsilon}`$ has exactly two critical points, a nondegenerate minimum and a nondegenerate maximum. For small $`\varepsilon`$ the body is convex and as near to the ball as required. $`\square`$

*Proof of Theorem 3.* Formulas (5) and (6) use only $`F`$, so they hold for the new object with $`G'`$ in place of $`G`$. The first and second derivatives of $`U`$ are thus given by the cap and by the waterplane section. On $`\partial K`$ the normal is parallel to $`v`$ only at the two support points, and the planes through these points do not meet the interior of $`K`$. So each waterplane of $`K`$ cuts $`\partial K`$ transversally, uniformly in $`v`$ by compactness, and this stays true after a small change in $`C^1`$. The volume of the cap is monotone in $`t`$, and the area of the section is positive near $`t(v)`$, so $`t'(v)`$ is unique. Hence the cap, its centroid, the section and its second moments depend continuously on $`(\rho',r',G',v)`$ in the given norms, uniformly in $`v`$. Thus the new energy function is $`C^2`$-near to $`U`$, and the last argument of the proof of Theorem 2 applies. $`\square`$

## 7. Larger bodies, found by computation

The bodies in section 6 are extremely near to a ball. The program `shape_opt.py` looks for larger ones. A body is given by its gauge function $`u`$ on the sphere ($`r=1/u`$). It is convex if and only if $`\mathrm{Hess}\,u+u\ge0`$, which is a linear condition. The program maximises $`m`$ in the condition

```math
|(B-G)_\perp|\ \ge\ m\,R\,\sin\theta\qquad\text{for all orientations},\qquad\mathrm{(17)}
```

where $`(B-G)_\perp`$ is the horizontal distance between the centre of buoyancy and the centroid (the righting arm), $`\theta`$ is the angle from the stable axis, and $`R`$ is the radius of the ball with the same volume. The condition $`m>0`$ means that there are only two equilibria.

| file | density $`\rho`$ | same body upside down | $`r/R`$ | $`m`$ | largest arm |
|---|---|---|---|---|---|
| `shape_ice.json` | 0.1054 | 0.8946 (ice in sea water) | 0.965 to 1.042 | $`1.3\cdot10^{-4}`$ | $`4.3\cdot10^{-3}R`$ |
| `shape_020.json` | 0.2 | 0.8 | 0.966 to 1.024 | $`1.5\cdot10^{-4}`$ | $`4.2\cdot10^{-3}R`$ |
| `shape_030.json` | 0.3 | 0.7 | 0.973 to 1.029 | $`8.9\cdot10^{-5}`$ | $`3.5\cdot10^{-3}R`$ |

The values of $`m`$ and of the arm are for the density in the second column. By (7) the arm of the same body at the density $`1-\rho`$ is smaller by the factor $`\rho/(1-\rho)`$. Ice has 917 kg/m³ and sea water has 1025 kg/m³, so $`\rho=0.8946`$ and the factor is 0.118. The largest righting arm for ice is then $`5.1\cdot10^{-4}R`$, and $`m=1.5\cdot10^{-5}`$. For an iceberg with $`R=50`$ m the largest arm is 2.5 cm.

The program `test_shape.py` checks each body in two ways: with caps in polar coordinates and an adaptive search over all orientations, and with a triangle mesh that is cut by the water plane. `shape_ice.json` has exactly two equilibria at the five tested densities from 0.10427 to 0.10647, which are 0.8935 to 0.8957 upside down. At 0.1037 and at 0.107 it has more. So the property is real, but it needs a density that is correct to about 0.1 % for ice. A real iceberg has no such precision. These results for the smooth shapes are numerical. The next part gives a proof for polyhedra that are very near to them.

### A proof for three explicit polyhedra

For a polyhedron the cap, the waterplane section, their centroids and the second moments are finite sums. So they can be computed with guaranteed error bounds.

**Theorem 4.** Let $`P`$ be the convex polyhedron whose vertices are the points $`(\pm x,\pm y,z)\,2^{-30}`$ with the integers $`(x,y,z)`$ from `body_ice.json` (4586 vertices, 9168 facets). For each density $`\rho`$ in the interval $`0.1043\le\rho\le0.1064`$, and for each density $`1-\rho`$, $`P`$ has exactly two equilibria: a nondegenerate minimum of $`U_\rho`$ and a nondegenerate maximum. The density $`917/1025`$ of ice in sea water is in this range. The same is true for `body_020.json` at the densities 0.2 and 0.8, and for `body_030.json` at 0.3 and 0.7.

*Proof.* The proof is by computer with interval arithmetic (`certify_shape.cpp`). The mathematical part is as follows.

Put the origin $`O`$ in $`P`$, on the axis of symmetry. By (7) it is sufficient to treat $`\rho<1/2`$. Let $`W=\rho V`$ be the volume of the cap, $`\Sigma`$ the section, $`A`$ its area, $`x_\Sigma`$ its centroid, and $`D(v)=(B-G)_\perp=\nabla U_\rho(v)`$. By (6), $`\mathrm{Hess}\,U_\rho=I_\Sigma/W-U_\rho`$, where $`I_\Sigma`$ is the tensor of second moments of $`\Sigma`$ about $`x_\Sigma`$.

*Step 1 (the shape).* Integer arithmetic proves that $`O`$ is strictly on the inner side of each triangle in the list, and that for each triangle all other vertices are strictly on the inner side of its plane. So each triangle is a facet of the convex hull $`P`$ of the vertices. It also proves that each edge of a triangle in the list belongs to exactly one other triangle in the list. The facets of a convex polyhedron are connected through their edges, so the list contains all facets of $`P`$. The vertex set is symmetric in $`x`$ and in $`y`$. Thus $`G`$ is on the $`z`$ axis, $`D=0`$ at the two poles $`v=\pm e_z`$ for each $`\rho`$, and it is sufficient to examine the azimuths $`0\le\phi\le\pi/2`$.

*Step 2 (constants).* Let $`P`$ contain the ball of radius $`R_0`$ and be contained in the ball of radius $`R_1`$, both with the centre $`O`$. Let $`\gamma`$ be the largest angle between the normal of a facet and the position vector of a point of this facet. A cap of the ball of radius $`R_0`$ or $`R_1`$ gives bounds $`0< \tau_0\le t(v)\le\tau_1< R_0`$ for the distance of the waterplane from $`O`$. Then $`\Sigma`$ is in a disc of radius $`s_1=(R_1^2-\tau_0^2)^{1/2}`$ and contains the concentric disc of radius $`s_0=(R_0^2-\tau_1^2)^{1/2}`$. Therefore

```math
|y-x_\Sigma|\le d:=s_1+\frac{2(s_1^3-s_0^3)}{3\pi s_0^2}\quad(y\in\Sigma),\qquad |\partial\Sigma|\le2\pi s_1,\qquad A\ge\pi s_0^2 .\qquad\mathrm{(18)}
```

The angle between $`v`$ and the normal of a facet that is cut by the waterplane is at least $`\beta=\arccos(\tau_1/R_0)-\gamma`$, and at most $`\pi-\beta`$.

*Step 3 (Lipschitz bound).* Turn the waterplane by a small angle $`d\alpha`$ in the direction of the unit vector $`a\perp v`$, with constant $`W`$. It turns about a line through $`x_\Sigma`$, and a boundary point $`y`$ of $`\Sigma`$ moves in the plane by $`((y-x_\Sigma)\cdot a)\cot\beta_y\,d\alpha`$ along the normal of $`\partial\Sigma`$, up to sign, where $`\beta_y`$ is the angle in step 2. The change of $`x_\Sigma`$ has no first-order effect on $`I_\Sigma`$. So, for a unit vector $`e`$, $`|dI_\Sigma[e,e]|\le\cot\beta\int_{\partial\Sigma}|(y-x_\Sigma)\cdot e|^2|(y-x_\Sigma)\cdot a|\,ds\,d\alpha`$. Also $`|dU_\rho|\le|D|\,d\alpha\le2R_1d\alpha`$. Hence $`\mathrm{Hess}\,U_\rho`$ has the Lipschitz constant

```math
L=\frac{2\pi s_1d^3\cot\beta}{W}+2R_1 .\qquad\mathrm{(19)}
```

In the same way, with $`dt=-dW/A`$, one gets bounds for a change of $`W`$:

```math
\begin{aligned}|\partial_WD|&\le\frac{|(x_\Sigma-B)_\perp|}{W},\qquad |\partial_W(x_\Sigma-B)_\perp|\le K_D:=\frac{2\pi s_1d\cot\beta}{A_{\min}^2}+\frac{2R_1}W,\\ \|\partial_W\mathrm{Hess}\,U_\rho\|&\le K_H:=\frac{2\pi s_1d^2\cot\beta}{A_{\min}W}+\frac{\pi s_1^4}{4W^2}+\frac{2R_1}W,\end{aligned}\qquad\mathrm{(20)}
```

where $`A_{\min}=\pi s_0^2`$. For `body_ice.json` and $`\rho=0.1054`$ the program finds $`R_0>0.965`$, $`R_1<1.043`$, $`\gamma<12.7^\circ`$, $`L<21.3`$ and $`K_H<19`$.

*Step 4 (the poles).* The program encloses $`\mathrm{Hess}\,U_\rho`$ at the two poles. It is positive definite at one pole and negative definite at the other, with eigenvalues of absolute value at least $`\mu>0`$. Along a geodesic from the pole, the second derivative of $`U_\rho`$ keeps its sign up to the distance $`\mu/L`$. So there is no other critical point nearer than $`\mu/L`$ to the pole.

*Step 5 (the rest of the sphere).* The remaining part is divided into boxes in $`(\theta,\phi)`$. Let $`v_0`$ be the centre of a box and $`\delta`$ a bound for the distance of its points from $`v_0`$. If

```math
|D(v_0)|>\delta\Bigl(\|\mathrm{Hess}\,U_\rho(v_0)\|+\tfrac12L\delta\Bigr),\qquad\mathrm{(21)}
```

then $`D\neq0`$ in the box. A box that does not pass is divided. The program ends when all boxes pass. For ice this takes about 77 000 orientations for one density. An interval of densities is divided into short intervals. For each of them (20) gives the error of $`D`$ and of the Hessian. Near a pole, at the distance $`\theta'`$, the error of $`D`$ is also at most $`\theta'K_H|\Delta W|`$, because $`D`$ is zero at the pole for each $`\rho`$.

All quantities are enclosed in intervals with outward rounding. The water level $`t`$ is found approximately, and the difference between the true and the enclosed cap volume is included as an error $`\Delta W`$. $`\square`$

As a control, the program does not accept `body_ice.json` at the density 0.1037, where the numerical search also finds more equilibria.

## 8. Two dimensions: logs

A long log of constant cross-section that floats with its axis horizontal is a two-dimensional body. Várkonyi (Stud. Appl. Math. 122 (2009) 195–218) asked for the smallest number of equilibria of a homogeneous planar floating body. He proved that there are at least four in special cases, which include infinitesimal changes of a circle. He wrote that "the general question remains open". The definitions of section 1 are used with areas in place of volumes. $`U(\theta)`$ is a function on the circle.

**Proposition 1 (without convexity, two is possible).** Let $`\rho<1/2`$. Let $`K`$ be the unit disc without a disc of radius $`\eta`$ with its centre at the distance $`a>0`$ from the centre. If $`a+\eta< t`$, where $`t`$ is the distance of the water line from the centre of the unit disc, then $`K`$ has exactly two equilibria. The same is true for a ball with a ball-shaped hole.

*Proof.* The condition says that the water line does not touch the hole in any orientation, so the cap is always a cap of the full disc. Thus $`B(v)=b\,v`$ with a constant $`b`$, measured from the centre of the disc. Let $`x_0`$ be the centre of the hole and $`\mu=\eta^2`$ its share of the area ($`\mu=\eta^3`$ for a ball). Then $`G=-\frac{\mu}{1-\mu}x_0`$ and $`U(v)=b+\frac{\mu}{1-\mu}\,x_0\cdot v`$. This function has one maximum and one minimum, both nondegenerate. $`\square`$

So in two dimensions the question is of interest only for convex bodies. By (7) the same body is good for $`1-\rho`$ if water can fill the hole.

**Proposition 2 (small density).** Let $`K`$ be a convex planar body with a $`C^2`$ boundary of positive curvature, not a disc. There is $`\rho_0(K)>0`$ such that $`K`$ has at least four equilibria, two of them minima of $`U_\rho`$, for each $`\rho< \rho_0(K)`$ and for each $`\rho>1-\rho_0(K)`$.

*Proof.* Put $`G=0`$, let $`h`$ be the support function and $`r`$ the distance from $`G`$ to the boundary. At the boundary point $`p(\theta)`$ with the normal $`v(\theta)`$ we have $`r^2=h^2+h'^2`$ and $`(r^2)'=2h'(h+h'')`$ with $`h+h''>0`$. So $`h`$ and $`r`$ increase on the same arcs. Suppose that the set $`\{h>s\}`$ is an arc for each $`s`$. Then $`\{r>s\}`$ is an arc of polar angles for each $`s`$, and $`\{r\ge s\}`$ also. There is a level $`r_1`$ for which $`\{r>r_1\}`$ has a length of at most $`\pi`$ and $`\{r\ge r_1\}`$ has a length of at least $`\pi`$. So there is a half circle $`H`$ with $`\{r>r_1\}\subset H\subset\{r\ge r_1\}`$. The line through $`G`$ at the ends of $`H`$ has $`r\ge r_1`$ on one side and $`r\le r_1`$ on the other side. The centroid of $`K`$ is on this line, so $`r=r_1`$ everywhere and $`K`$ is a disc, a contradiction (this is the argument of Domokos, Papadopulos and Ruina, 1994). Thus some set $`\{h>s\}`$ is not an arc, and there are four directions $`\theta_1< \theta_2< \theta_3< \theta_4`$ with $`h(\theta_1),h(\theta_3)< h(\theta_2),h(\theta_4)`$. When $`\rho\to0`$, $`U_\rho(\theta)=B\cdot v\to h(\theta)`$ uniformly. So the same inequalities hold for $`U_\rho`$ if $`\rho`$ is small, and $`U_\rho`$ has at least two minima and two maxima. The case $`\rho\to1`$ follows from (7). $`\square`$

### Two exact laws

The next result holds for every density. Let $`K`$ be a convex planar body with a $`C^2`$ boundary curve. Each waterline goes through interior points, so it cuts the boundary transversally in exactly two points. (The proof uses convexity only for this and for the statement after (25).) Put $`G=0`$ and $`a=\rho|K|`$. Let $`v=(\cos\theta,\sin\theta)`$ and $`w=v'=(-\sin\theta,\cos\theta)`$, so $`w'=-v`$. The prime is $`d/d\theta`$, and $`\oint`$ is the integral over $`0\le\theta\le2\pi`$. The waterline has the end points $`p`$ and $`q`$, the midpoint $`m`$ and the half length $`l`$:

```math
p=m-l\,w,\qquad q=m+l\,w .\qquad\mathrm{(22)}
```

Let $`M(\theta)`$ be the first moment of the cap (its area times its centroid), and let $`\mathcal V=M\cdot v=\rho|K|\,U_\rho`$. The equilibria are the zeros of $`\mathcal V'`$. Write $`m=s\,v+\tau\,w`$. For planar vectors let $`x\times y=x_1y_2-x_2y_1`$, and let $`\mathrm iy`$ be $`y`$ turned by $`+90^\circ`$, so $`\mathrm iv=w`$ and $`\mathrm iw=-v`$.

**Lemma 6.** There is a function $`\mu(\theta)`$ with

```math
m'=\mu w,\quad s'=\tau,\quad \mu=s+s'',\quad M'=\tfrac23l^3w,\quad \mathcal V'=M\cdot w,\quad \mathcal V+\mathcal V''=\tfrac23l^3 .\qquad\mathrm{(23)}
```

*Proof.* A point $`m+\sigma w`$ of the waterline ($`|\sigma|\le l`$), kept fixed while $`\theta`$ grows, enters the cap with the speed $`\sigma-m'\cdot v`$. The area of the cap is constant, so $`\int_{-l}^l(\sigma-m'\cdot v)\,d\sigma=0`$ and $`m'\cdot v=0`$. Then $`s'=m'\cdot v+m\cdot w=\tau`$ and $`\mu=m'\cdot w=s+\tau'`$. The moment changes by $`M'=\int_{-l}^l(m+\sigma w)\sigma\,d\sigma=\frac23l^3w`$. The other formulas follow. $`\square`$

**Theorem 5 (exact laws).** Let $`Q=\mu\,m+\bigl(l^2+(l^2)''\bigr)v+\tfrac32(l^2)'\,w`$. Then

```math
\oint\mathcal V'\,d\theta=0,\qquad \oint\mathcal V'\,\mu\,d\theta=0,\qquad \oint\mathcal V'\,Q\,d\theta=0 .\qquad\mathrm{(24)}
```

*Proof.* From (22) and (23),

```math
\begin{aligned}p'&=(\mu-l')w+l\,v,& p\times p'+q\times q'&=2(s\mu+l^2),\\ q'&=(\mu+l')w-l\,v,& q\times q'-p\times p'&=2(ls)' .\end{aligned}\qquad\mathrm{(25)}
```

Each of the curves $`p`$ and $`q`$ runs one time along $`\partial K`$, in the positive direction. (Turn a line about a fixed boundary point $`x`$. The area of the cap grows strictly from 0 to $`|K|`$ while the line turns from one side of the tangent to the other. So $`x=p(\theta)`$ for exactly one $`\theta`$, and the same is true for $`q`$. The direction is positive: let $`n`$ be the outward normal and $`T=\mathrm in`$ the positive tangent. Then $`T\cdot v=-n\cdot w`$ is positive at $`p`$ and negative at $`q`$, and by (25) $`p'\cdot v=l>0`$ and $`q'\cdot v=-l<0`$.) So for each continuous function $`\varphi`$ on $`\partial K`$, with values in $`\mathbb R`$ or $`\mathbb R^2`$, $`\oint\varphi(p)\,p\times p'\,d\theta=\oint\varphi(q)\,q\times q'\,d\theta`$. With (25) this is

```math
\oint\bigl[\varphi(q)-\varphi(p)\bigr](s\mu+l^2)+\bigl[\varphi(q)+\varphi(p)\bigr](ls)'\,d\theta=0 .\qquad\mathrm{(26)}
```

*First law.* Take $`\varphi(x)=|x|^2`$ in (26). Here $`|q|^2-|p|^2=4l\tau`$ and $`|q|^2+|p|^2=2(|m|^2+l^2)`$. Integrate the second term by parts, with $`(|m|^2)'=2\mu\tau`$. The terms with $`\mu`$ cancel, and $`\oint4l^3\tau-4l^2l's\,d\theta=0`$ is left. Because $`\oint l^2l's\,d\theta=-\frac13\oint l^3\tau\,d\theta`$, we get

```math
\oint l^3\tau\,d\theta=0 .\qquad\mathrm{(27)}
```

Then $`\oint\mathcal V'\mu=\oint\mathcal V'(s+s'')=\oint s(\mathcal V'+\mathcal V''')=\oint s\,(\tfrac23l^3)'=-\tfrac23\oint l^3\tau=0`$.

*A cubic identity.* Take $`\varphi(x)=|x|^2x`$ in (26) and put $`N=|m|^2+l^2`$. Then $`\varphi(q)-\varphi(p)=4l\tau m+2lNw`$ and $`\varphi(q)+\varphi(p)=2Nm+4l^2\tau w`$. Integrate by parts to remove $`(ls)'`$, and then use $`l^2l'=(l^3)'/3`$ to remove $`l'`$. The terms with $`\mu`$ cancel, and the result is

```math
\oint l^3\bigl(15\tau^2w+10s\tau v+5s^2w\bigr)+3l^5w\ d\theta=0 .\qquad\mathrm{(28)}
```

*The integral of $`M`$.* Let $`\hat A`$ and $`\hat m`$ be the area and the first moment of the sector from a fixed boundary point to a variable boundary point, with the apex at $`G=0`$. Along the boundary $`d\hat A=\frac12x\times dx`$ and $`d\hat m=\frac13x\,(x\times dx)`$. The function $`\hat m`$ is single-valued on $`\partial K`$, because the first moment of $`K`$ about $`G`$ is zero. The cap is the sector from $`p`$ to $`q`$ without the triangle $`0pq`$, which has the area $`\frac12p\times q=ls`$ and the centroid $`\frac23m`$. So

```math
M=\hat m(q)-\hat m(p)-\tfrac23ls\,m,\qquad \hat A(q)'-\hat A(p)'=(ls)',\qquad \hat A(q)'+\hat A(p)'=s\mu+l^2 .\qquad\mathrm{(29)}
```

Now $`\oint\hat m(q)\hat A(q)'=\oint\hat m(p)\hat A(p)'`$. Therefore

```math
\oint[\hat m(q)-\hat m(p)](s\mu+l^2)=-\oint[\hat m(q)+\hat m(p)](ls)'=\oint ls\,\bigl[\hat m(q)+\hat m(p)\bigr]'=\tfrac23\oint ls\bigl[(s\mu+l^2)m+l(ls)'w\bigr],
```

and with (29)

```math
\oint M\,(s\mu+l^2)\,d\theta=\tfrac23\oint l^2s\,(ls)'\,w\,d\theta .\qquad\mathrm{(30)}
```

*Second law.* For planar vectors $`(c\cdot b)a-(c\cdot a)b=-(a\times b)\,\mathrm ic`$. With $`a=m`$, $`b=m'=\mu w`$, $`c=M`$ and $`m\times m'=s\mu`$ this gives $`(M\cdot m')m-(M\cdot m)m'=-s\mu\,\mathrm iM`$. The integral of $`\bigl((M\cdot m)m\bigr)'`$ is zero, so

```math
\oint\mathcal V'\mu\,m=\oint(M\cdot m')m=-\tfrac12\oint(M'\cdot m)m-\tfrac12\oint s\mu\,\mathrm iM .
```

Here $`M'\cdot m=\frac23l^3\tau`$. Use (30) for the last term, with $`\mathrm iw=-v`$ and $`\mathrm iM=\mathcal Vw-\mathcal V'v`$:

```math
\oint\mathcal V'\mu\,m=-\tfrac13\oint l^3\tau\,m+\tfrac13\oint l^2s(ls)'v+\tfrac12\oint l^2(\mathcal Vw-\mathcal V'v) .\qquad\mathrm{(31)}
```

Put $`e=l^2`$ and $`\kappa=\mathcal V+\mathcal V''=\frac23l^3`$. Use $`(\mathcal Vv)'=\mathcal V'v+\mathcal Vw`$, $`M=\mathcal Vv+\mathcal V'w`$ and $`M'=\kappa w`$. Then

```math
\begin{aligned}\oint\tfrac12e(\mathcal Vw-\mathcal V'v)+\mathcal V'\bigl[(e+e'')v+\tfrac32e'w\bigr]&=\oint-\tfrac12e'\mathcal Vv-e'\mathcal V''v+\tfrac12e'\mathcal V'w\\ &=\oint-e'\kappa v+\tfrac12e'M=-\oint\kappa\bigl(e'v+\tfrac12ew\bigr)=-\tfrac1{15}\oint l^5w .\end{aligned}
```

The last step uses $`l^4l'=(l^5)'/5`$. Add this to (31). In the first two terms on the right side of (31), use $`l^2l'=(l^3)'/3`$ again. The sum is

```math
\oint\mathcal V'Q=-\oint l^3\bigl(\tfrac13\tau^2w+\tfrac29s\tau v+\tfrac19s^2w\bigr)-\tfrac1{15}\oint l^5w ,
```

which is $`-\frac1{45}`$ times the left side of (28). So it is zero. $`\square`$

(If $`\partial K`$ is only $`C^2`$, then $`l`$ and $`m`$ are $`C^2`$, because they are given by the implicit function theorem from the boundary curve and its area function. This is sufficient for all steps.)

**Theorem 6 (a criterion, and all densities near the disc).** (a) Suppose that there are constants $`\alpha,\beta`$ with $`\alpha+\beta\mu(\theta)>0`$ for all $`\theta`$, such that the closed curve $`\theta\mapsto\gamma(\theta)=Q/(\alpha+\beta\mu)`$ is injective and is the boundary of a strictly convex region. Then either $`K`$ floats in equilibrium in every orientation, or $`\mathcal V'`$ has at least four changes of sign. In the second case $`K`$ has at least four equilibria, and $`U_\rho`$ has at least two separate sets of local minima.

(b) For each $`\rho\in(0,1)`$ there is $`\delta>0`$ such that this holds for each body with the boundary $`r=1+h(\phi)`$, $`\|h\|_{C^4}< \delta`$.

*Proof.* (a) By (24), $`\oint\mathcal V'(\alpha+\beta\mu)\,(c+u\cdot\gamma)\,d\theta=0`$ for each constant $`c`$ and each vector $`u`$. Let $`\mathcal V'`$ be not identically zero. Its integral is zero, so it changes sign, and the number of changes is even. Suppose that it is two. Then there are $`\theta_1\ne\theta_2`$ such that $`\mathcal V'\ge0`$ on one of the arcs between them and $`\mathcal V'\le0`$ on the other. Choose $`c+u\cdot x`$ to be zero on the line through $`\gamma(\theta_1)`$ and $`\gamma(\theta_2)`$. By strict convexity it is positive on one open arc of $`\gamma`$ and negative on the other. So the integrand has one sign and is not identically zero, a contradiction.

(b) For the unit disc $`l`$, $`s`$ and $`\mu=s`$ are constant and $`\tau=0`$, so $`Q=(s^2+l^2)v=v`$. The end points $`p`$ and $`q`$ tend to those of the disc in $`C^4`$ when $`h\to0`$ in $`C^4`$ (they are given by an implicit equation that contains $`h`$ and an integral of $`h`$, but no derivative), and $`Q`$ contains at most two derivatives of $`m`$ and $`l`$. So $`Q`$ is $`C^2`$-near to the unit circle. Thus it is a strictly convex closed curve, and (a) applies with $`\alpha=1`$, $`\beta=0`$. $`\square`$

Part (b) needs no condition on the density. This is of interest at the densities where a first-order change of the disc has no effect on $`\mathcal V`$, for example for $`h=\cos n\phi`$ and $`\tan n\alpha=n\tan\alpha`$ ($`2\alpha`$ is the angle of the waterline seen from the centre). There the first-order theory gives no information. In the limit $`\rho\to0`$ we have $`l\to0`$, $`m\to p`$ and $`\mu\to`$ the radius of curvature, and the laws (24) become the laws for a body on a horizontal plane.

### Symmetric sections, and densities near one half

**Proposition 3.** Let $`K`$ be a planar body that is invariant under a rotation about its centroid by $`2\pi/k`$, with an integer $`k\ge2`$. At each density, $`K`$ has at least $`2k\ge4`$ equilibria or floats in every orientation. This includes each centrally symmetric section, for example a rectangle, an ellipse or a regular polygon.

*Proof.* The rotation carries the cap for $`\theta`$ to the cap for $`\theta+2\pi/k`$. So $`\mathcal V`$ has the period $`2\pi/k`$. If it is not constant, it has a maximum and a minimum in each period. $`\square`$

**Proposition 4.** Let $`K`$ be a convex planar body and let $`R`$ be the largest distance of a point of $`K`$ from the centroid. Let $`\mathcal V_\rho`$ be the function $`\mathcal V`$ for the density $`\rho`$, and $`\Omega=\max\mathcal V_{1/2}-\min\mathcal V_{1/2}`$. If

```math
\bigl|\rho-\tfrac12\bigr|< \frac{\Omega}{2|K|R},\qquad\mathrm{(32)}
```

then $`K`$ has at least four equilibria at the density $`\rho`$. So each convex section that does not float in every orientation at the density 1/2 has at least four equilibria in an open interval of densities about 1/2.

*Proof.* For a fixed $`\theta`$ the derivative of $`\mathcal V`$ with respect to the area $`\rho|K|`$ of the cap is $`s`$, and $`|s|\le R`$. Therefore $`|\mathcal V_\rho-\mathcal V_{1/2}|\le\varepsilon:=|K|R\,|\rho-\frac12|< \Omega/2`$. By (7), $`\mathcal V_{1/2}`$ has the period $`\pi`$. Let $`\theta_a`$ be a maximum and $`\theta_b`$ a minimum of $`\mathcal V_{1/2}`$, with $`\theta_a< \theta_b< \theta_a+\pi`$. Then $`\mathcal V_\rho\ge\max\mathcal V_{1/2}-\varepsilon`$ at $`\theta_a`$ and $`\theta_a+\pi`$, and $`\mathcal V_\rho\le\min\mathcal V_{1/2}+\varepsilon`$, which is less, at $`\theta_b`$ and $`\theta_b+\pi`$. These four angles alternate on the circle. So $`\mathcal V_\rho`$ has at least two maxima and two minima. $`\square`$

### Two facts for a general proof

The following two facts are true for all convex sections. They do not give the general answer, but they show what is missing.

**Lemma 7.** Let $`K`$ be strictly convex with a $`C^2`$ boundary. Let $`L(x)=\beta+c\cdot x`$ be an affine function whose zero line meets the interior of $`K`$. Then the function

```math
F_L=\beta\mu+c\cdot\bigl(\mu m-ll'w+l^2v\bigr)\qquad\mathrm{(33)}
```

has exactly two zeros on the circle of orientations, and it changes sign at each of them. Also

```math
\oint\mathcal V'F_L\,d\theta=\tfrac25\oint l^5\,c\cdot w\,d\theta .\qquad\mathrm{(34)}
```

If $`\mu\ne0`$, then $`F_L=\mu L(T)`$, where $`T`$ is the point in which the tangents at $`p`$ and $`q`$ meet.

*Proof.* Equation (34) follows from (24). $`Q`$ minus the vector in (33) is $`(l^2)''v+2(l^2)'w`$. With $`\mathcal V+\mathcal V''=\frac23l^3`$ one finds that $`\mathcal V'\bigl[(l^2)''v+2(l^2)'w\bigr]+\frac25l^5w`$ is the derivative of $`\mathcal V'(l^2)'v+l^2\mathcal V'w+l^2\mathcal Vv-\frac4{15}l^5v`$, so its integral is zero.

For the zeros, let $`N_p(y)=(y-p)\times p'`$ and $`N_q(y)=(y-q)\times q'`$. These affine functions are zero on the tangents at $`p`$ and $`q`$. An affine function is given by its values at $`p`$ and $`q`$ and its derivative in the direction $`v`$. With (25), the determinant of $`L,N_p,N_q`$ in these coordinates is

```math
\begin{vmatrix}L(p)&L(q)&c\cdot v\\0&-2l^2&\mu-l'\\-2l^2&0&\mu+l'\end{vmatrix}=-4l^2F_L .\qquad\mathrm{(35)}
```

So $`F_L=0`$ if and only if the line $`L=0`$ and the two tangents meet in one point (possibly at infinity).

Let the line $`L=0`$ meet $`\partial K`$ in $`A`$ and $`B`$. For $`x\in\partial K`$ let $`N_x`$ be an affine function that is zero on the tangent at $`x`$ and positive in the interior of $`K`$. Then $`N_x(A)\ge0`$ and $`N_x(B)\ge0`$, and they are not both zero. Put

```math
\xi(x)=\frac{N_x(A)}{N_x(A)+N_x(B)}\in[0,1].
```

This number does not depend on the choice of $`N_x`$. It gives the point $`X(x)`$ in which the tangent at $`x`$ meets the line $`L=0`$ (possibly at infinity), and $`\xi=0`$ only at $`x=A`$, $`\xi=1`$ only at $`x=B`$. A point of the line outside $`K`$, or its point at infinity, is on exactly two tangents of $`K`$, and their contact points are on different sides of the line. So $`\xi`$ is continuous and injective on each of the two arcs. It increases strictly from 0 to 1 on the arc from $`A`$ to $`B`$, and decreases strictly from 1 to 0 on the arc from $`B`$ to $`A`$ (counterclockwise).

$`N_p`$ and $`N_q`$ above have the same constant sign in $`K`$, because $`N_p(q)=N_q(p)=-2l^2`$. Use the values at $`A`$, at $`B`$ and at a fixed point off the line as coordinates of an affine function. The change from the coordinates in (35) has the determinant $`-2l`$ times a constant that is not zero. So (35) is $`N_p(A)N_q(B)-N_p(B)N_q(A)`$ times a factor that is never zero and has a constant sign. This difference is a positive factor times $`\xi(p)-\xi(q)`$. So $`F_L`$ and $`h(\theta)=\xi(q)-\xi(p)`$ have the same zeros, and they change sign at the same angles.

If $`p`$ and $`q`$ are on the same closed arc, then $`h\ne0`$. By (25), $`p'\cdot v=l>0`$ and $`q'\cdot v=-l<0`$, so $`p`$ and $`q`$ both move counterclockwise. Let $`p`$ be on the arc from $`A`$ to $`B`$ for $`\theta\in[a_p,b_p]`$. Let $`a_q`$ and $`b_q`$ be the last angles before $`a_p`$ and $`b_p`$ at which $`q`$ is at $`A`$ and at $`B`$. Because $`q`$ is ahead of $`p`$ by less than one turn, $`a_q< a_p< a_q+2\pi`$ and $`b_q< b_p< b_q+2\pi`$. So $`p`$ is on the open arc from $`A`$ to $`B`$ and $`q`$ is on the open arc from $`B`$ to $`A`$ exactly for

```math
\max(a_p,b_q)< \theta< \min(b_p,a_q+2\pi).
```

This is one interval, and it is not empty. In it, $`\xi(p)`$ increases and $`\xi(q)`$ decreases, so $`h`$ decreases strictly. At its start $`p=A`$ or $`q=B`$, and $`h>0`$. At its end $`p=B`$ or $`q=A`$, and $`h<0`$. So $`h`$ has exactly one zero there, with a change of sign. With the arcs exchanged, the same argument gives exactly one more zero, with the opposite change of sign. $`\square`$

**A second form of the moment.** For each convex $`K`$, with the origin at the centroid,

```math
\mathcal V'(\theta)=\int_{\text{arc from }p\text{ to }q}(x\cdot v-s)\,d\bigl(\tfrac12|x|^2\bigr).\qquad\mathrm{(36)}
```

*Proof.* Let $`h=x\cdot v-s`$ and $`y=x\cdot w`$. Then $`\mathcal V'=\int_{\rm cap}y\,dA=\oint hy\,dy`$ by the theorem of Green, and $`h=0`$ on the chord. On the arc $`y\,dy=d(\frac12|x|^2)-(h+s)\,dh`$, and the integral of $`h(h+s)\,dh`$ is zero because $`h=0`$ at both ends. $`\square`$

The weight in (36) is not negative. For a very low density the moment has the sign of the slope of $`|x|^2`$, and the known result for a table follows.

**What is missing.** Assume that $`\mathcal V'`$ has only two changes of sign, and take the line through the two points $`T`$ that belong to these angles. If this line meets the interior of $`K`$, Lemma 7 gives $`\oint\mathcal V'F_L\ne0`$ with a known sign. The right side of (34) must then have the same sign. A proof that it cannot is missing. For sections near a circle the right side is of a smaller order, and this is the reason for Theorem 6. In the general case its size is not controlled here.

### The size of the gap

This part is numerical. Write $`\mathcal V=\mathcal V_0+\mathcal V_1`$, where $`\mathcal V_1`$ is the first harmonic of $`\mathcal V`$. The function $`\mathcal V_0`$ always has at least four critical points, because it has no first harmonic. Let $`\lambda(K,\rho)`$ be the smallest factor $`\lambda>0`$ for which $`\mathcal V_0+\lambda\mathcal V_1`$ has only two critical points. The general statement "at least four equilibria" follows if $`\lambda(K,\rho)>1`$ always. The program `search/gap.cpp` minimises $`\lambda`$ over convex polygons. The smallest values that it found are:

| density | 0.05 | 0.1 | 0.15 | 0.2 | 0.25 | 0.3 | 0.35 | 0.4 | 0.45 |
|---|---|---|---|---|---|---|---|---|---|
| smallest factor | 3.70 | 4.48 | 5.42 | 6.39 | 7.73 | 9.75 | 13.2 | 20.1 | 41.1 |

The values for $`1-\rho`$ are the same. At very low density the smallest value found is 2.9. At most densities many independent runs from different starts ended at the same value, and the best shapes there have few vertices. So the smallest factor grows with the density up to 1/2, and no section came near to 1. This is evidence that the general statement is true, with a margin. It is not a proof.

**What stays open.** For a convex planar body without rotational symmetry that is not near a disc, at a density that is not near 0, 1/2 or 1, no proof and no counterexample are given here. The reach of the criterion is small: for $`r=1+\varepsilon\cos n\phi`$ it holds up to about 1 % to 26 % of the largest $`\varepsilon`$ that keeps the body convex (`test_logs.py`). One simple way to a proof is closed: at the density 0.247 the known convex section with fourfold symmetry that floats in every orientation can be changed such that $`U>d`$ on one half circle of orientations and $`U< d`$ on the other half (a linear program at first order). So a proof must use more than a comparison of opposite orientations. For eight sections of this type with 4 to 12-fold symmetry, a linear program finds that the first-order form of (24) excludes every sign pattern with two changes, also when they are not convex. Numerical evidence is available for the answer "at least four". The program `search2d.py` looks for a convex polygon (36 or 40 sides with given directions) for which $`U'`$ changes sign only two times. It maximises $`\min_\theta U'(\theta)/q(\theta)`$, where $`q`$ changes sign at two free angles, by linear programs. A positive value would be a candidate for a counterexample. It was used at nine densities from 0.05 to 0.45. All 274 runs ended with a negative value. The values nearest to zero belong to shapes near a disc, or near the known bodies that float in every orientation. This is evidence from a search, not a proof.

## 9. Limits

- Theorem 2 gives a body near the ball. It does not say how large $`\varepsilon`$ can be. The larger bodies of section 7 are numerical results. For the smooth shapes there are two independent numerical tests. Theorem 4 is a proof, with the help of a computer, for three polyhedra that are very near to them.
- The model has a flat, unbounded, still liquid. Surface tension, waves, melting, added mass and trapped air are neglected.
- The effect is small. Section 7 gives the size.
- At $`\rho=1/2`$ no homogeneous body has only one stable position. For $`\rho`$ near $`1/2`$ the restoring torque of the bodies in section 6 must go to zero.
- The paper of Várkonyi (2009) includes remarks on three dimensions. Only its abstract was available for this work, so it is not known if these remarks touch Theorem 2. Beig and Schmidt asked the three-dimensional question in 2021, and no later answer was found.
