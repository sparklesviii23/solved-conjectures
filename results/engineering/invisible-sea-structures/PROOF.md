# Can a structure in the sea be invisible to surface waves?

Statements, proofs and limits. `README.md` has the short version, and `paper.pdf` is an introduction with the same proofs.

## 1. The question

A fixed body in the sea scatters surface waves. A *perfect cloak* is a structure around the body, made of other fixed bodies or of a changed seabed, such that no scattered wave goes to infinity. Porter and Newman (2014) and Newman (2014) found designs by optimisation that scatter only a very small part of the energy, down to about $`10^{-9}`$ to $`10^{-10}`$ in their units. The first paper says that this is strong evidence that perfect cloaks exist. The second speaks of tentative evidence and names a proof for or against as a goal. McIver (2014) proved that a perfect cloak is not possible for structures with the John condition, and states that the general question remains open. This text gives the following answer.

- *One direction: yes.* In water of finite depth there is an uneven seabed that is exactly invisible to a wave from one direction (and from the opposite one). Such a bed can also hide a thin post or another thin body completely from this wave (Theorem 5).
- *All directions: no.* No structure with an ordinary outer edge is invisible from all directions (Theorem 2). This includes the cloaks made of an annular seabed and of rings of cylinders. The published numbers agree with this, because they are small and not zero. The conclusion that they show perfect cloaks for all directions does not. For an axisymmetric design, one direction is the same as all directions. So exact invisibility from one direction needs a design that is not axisymmetric.
- A structure that only removes fluid, or only adds fluid, is invisible to at most a finite number of independent waves (Theorem 1). For a dug bed the bound is explicit: if the outline of the dug part encloses an area (holes included) below 0.46 square wavelengths, the bed is not invisible to any wave.
- Exact invisibility to the cylindrical waves of one angular mode ($`e^{in\theta}`$ and $`e^{-in\theta}`$) exists for circular pits (Theorem 3).
- In two dimensions there are only two incident waves, and exact invisibility is possible. A submerged circular cylinder in deep water has it, at each frequency with $`\omega^2s/g>1/8`$ ($`s`$ is the depth of the centre), for an infinite sequence of radii (Theorem 4).

## 2. Model

**Water.** Linear time-harmonic waves, $`K=\omega^2/g>0`$. The coordinates are $`(x,z)`$ with $`x\in\mathbb R^d`$, $`d=2`$ (or $`d=1`$ for plane problems), and the undisturbed surface is $`z=0`$. The undisturbed water is $`S=\mathbb R^d\times(-h,0)`$, $`0< h\le\infty`$. Let $`k_0>0`$ with $`k_0\tanh k_0h=K`$, and $`Z(z)=\cosh k_0(z+h)`$; for $`h=\infty`$, $`k_0=K`$ and $`Z=e^{Kz}`$.

**Structure.** The fluid region with the structure is $`\Omega`$. It is equal to $`S`$ outside a bounded set. $`D_+=S\setminus\overline\Omega`$ is the removed fluid (bodies, raised bed). $`D_-=\Omega\setminus\overline S`$ is the added fluid (dug bed, only for $`h< \infty`$). $`\Omega`$ is connected and has a Lipschitz boundary, and $`D_+\cup D_-\ne\emptyset`$. $`D_+`$ and $`D_-`$ can have cusps, for example where a smooth bed joins the flat bed. There is only this condition: $`\overline{F_b}`$ (see below) has a neighbourhood in which $`D_+`$ is a Lipschitz set. A hull that is tangent to the surface at the waterline is excluded. $`F`$ is the free surface. $`F_b`$ is the part of $`z=0`$ that is covered by bodies. $`\Gamma`$ is the solid boundary of $`\Omega`$, and $`n`$ is the normal that points out of $`\Omega`$. All solids are fixed.

**Waves.** An incident wave is $`U=H(x)Z(z)`$ with $`\Delta H+k_0^2H=0`$ in $`\mathbb R^d`$. It is harmonic for all $`z`$, so it is also defined in $`D_-`$. The total field $`u`$ satisfies

```math
\Delta u=0\ \text{in }\Omega,\qquad \partial_zu=Ku\ \text{on }F,\qquad \partial_nu=0\ \text{on }\Gamma,\qquad\mathrm{(1)}
```

and $`w=u-U`$ is an outgoing wave at infinity.

**Transparency.** The structure is *transparent to* $`U`$ if there is a solution of (1) for which $`w`$ has zero far field. These $`U`$ are a linear space $`\mathcal T`$. The structure is a *perfect cloak* if $`\mathcal T`$ contains all plane waves.

Let $`P`$ be the closure of the projection of $`D_+\cup D_-`$ on $`\mathbb R^d`$ and let $`E`$ be the unbounded component of $`\mathbb R^2\setminus P`$ (for $`d=1`$: the two unbounded intervals). Over $`E`$ the water is undisturbed. For a function $`w`$ let $`w_0(x)=\int_{-h}^0w(x,z)Z(z)\,dz`$ for $`x\in E`$.

**Lemma 1.** If $`w`$ has zero far field, then $`w_0=0`$ in $`E`$.

*Proof.* From (1), $`\Delta w_0+k_0^2w_0=0`$ in $`E`$, and $`w_0`$ is outgoing with zero far field. By Rellich's lemma $`w_0=0`$ for large $`|x|`$, and by unique continuation in $`E`$. (For $`d=1`$ this is clear.) $`\blacksquare`$

The rest of $`w`$ consists of local modes. It decays as $`e^{-k_1|x|}`$ for $`h< \infty`$, and as the field of a dipole for $`h=\infty`$.

**Lemma 2 (John's inequality).** If $`g`$ is a function on $`(-h,0)`$ with $`\int gZ\,dz=0`$, then $`K|g(0)|^2\le\frac12\int_{-h}^0|g'|^2dz`$.

*Proof.* Partial integration gives $`g(0)\sinh k_0h=\int g'\sinh k_0(z+h)\,dz`$. By the Cauchy inequality, $`K|g(0)|^2\le q\int|g'|^2`$ with $`q=K\int\sinh^2k_0(z+h)dz/\sinh^2k_0h=\frac12\big(1-2k_0h/\sinh2k_0h\big)\le\frac12`$. For $`h=\infty`$, $`q=\frac12`$. $`\blacksquare`$

Let $`V`$ be the space of functions on $`\Omega`$ with finite norm $`\|w\|^2=\int_\Omega|\nabla w|^2+K\int_F|w|^2`$ and $`w_0=0`$ in $`E`$. Let

```math
a(w)=\int_\Omega|\nabla w|^2\,dx\,dz-K\int_F|w|^2\,dx .\qquad\mathrm{(2)}
```

**Lemma 3.** There are $`c>0`$ and a subspace of $`V`$ of finite codimension on which $`a(w)\ge c\|w\|^2`$. So the largest dimension $`N(K)`$ of a subspace of $`V`$ on which $`a`$ is negative definite is finite.

*Proof.* Over $`E`$, Lemma 2 gives $`\int|w_z|^2-K|w(x,0)|^2\ge\frac12\int|w_z|^2\ge\frac14\int|w_z|^2+\frac K2|w(x,0)|^2`$. So $`a(w)\ge\frac14\|w\|^2-C\int_{F'}|w|^2`$, where $`F'`$ is the part of $`F`$ that is not over $`E`$. $`F'`$ is bounded. The map $`w\mapsto w|_{F'}`$ is compact in $`L^2`$, since the norm controls $`H^1`$ in bounded parts of $`\Omega`$. A positive form minus a compact form has the stated property. $`\blacksquare`$

If each vertical line from $`F`$ reaches the flat bed in undisturbed water and $`F`$ is connected (the John condition), then $`F'=\emptyset`$ and $`N(K)=0`$.

## 3. The energy identity

Let the structure be transparent to $`U`$ and $`w=u-U\in V`$. Then

```math
\int_\Gamma\bar u\,\partial_nU\,dS=0,\qquad\mathrm{(3)}
```

```math
a(w)=\int_{D_-}|\nabla U|^2-b(U),\qquad b(U)=\int_{D_+}|\nabla U|^2-K\int_{F_b}|U|^2 .\qquad\mathrm{(4)}
```

*Proof.* Use Green's formula for $`\bar u`$ and $`U`$ in $`\Omega`$ inside a large vertical cylinder $`|x|=\rho`$. On $`F`$ the terms cancel. On $`|x|=\rho`$ the part $`\int(\bar U\partial_rU-U\partial_r\bar U)`$ is zero, since $`H`$ solves the Helmholtz equation in the full disc. The part $`\int(\bar w\,\partial_rU-U\partial_r\bar w)`$ is zero, since $`w_0=0`$ there. This is (3). Next, Green's formula for $`w`$, with $`\partial_nw=-\partial_nU`$ on $`\Gamma`$, and (3) give

```math
a(w)=-\int_\Gamma\bar w\,\partial_nU\,dS=\int_\Gamma\bar U\,\partial_nU\,dS .
```

Subtract Green's formula for $`\bar U,U`$ in $`S`$ from the same formula in $`\Omega`$ (both for $`|x|< \rho`$). On $`z=-h`$, $`\partial_zU=0`$, and on $`z=0`$, $`\partial_zU=KU`$. The result is $`\int_\Gamma\bar U\,\partial_nU\,dS=\int_{D_-}|\nabla U|^2-\int_{D_+}|\nabla U|^2+K\int_{F_b}|U|^2`$. This is (4). $`\blacksquare`$

*The dug part.* The field that is $`\nabla U`$ for $`z<-h`$ and zero for $`z>-h`$ has no divergence, since $`\partial_zU=0`$ on $`z=-h`$. So for each $`v\in H^1_{loc}(\Omega)`$

```math
\int_{\Gamma,\,z<-h}\bar v\,\partial_nU\,dS=\int_{D_-}\nabla\bar v\cdot\nabla U .
```

*Meaning.* For an invisible submerged structure that only removes fluid, the local field $`w`$ must have negative energy $`a(w)`$. Only a finite number of independent local fields can have this. Over a structure close to the surface such fields exist, because waves are slow in shallow water.

## 4. Invisible to a finite number of waves only

Let $`\hat P=\mathbb R^d\setminus E`$ be the footprint of the structure with its holes filled.

**Theorem 1.** (a) Let the structure only remove fluid ($`D_-=\emptyset`$). Then

```math
\dim\mathcal T\le N(K)+N_b,\qquad\mathrm{(5)}
```

where $`N_b< \infty`$ is the largest dimension of a space of incident waves on which $`b\le0`$. If no body touches the surface, $`N_b=0`$. In particular, a fully submerged structure that only removes fluid is invisible from at most $`N(K)`$ directions.

(b) Let the structure be fully submerged, only remove fluid, and be below the level $`z=-t`$, $`0< t\le h`$. Then $`\dim\mathcal T`$ is at most the number of Neumann eigenvalues of $`-\Delta`$ in $`\hat P`$ below $`k_t^2`$, where $`k_t\tanh k_tt=K`$ (for $`\hat P`$ with a Lipschitz boundary).

(c) Let the structure only add fluid ($`D_+=\emptyset`$, dug bed). Then $`\dim\mathcal T`$ is at most the number of Dirichlet eigenvalues of $`-\Delta`$ in $`\hat P`$ below $`k_0^2`$ (on the functions in $`H^1(\mathbb R^d)`$ that are zero in $`E`$). In particular, for $`d=2`$ a dug bed with the area $`|\hat P|\le\pi j_{0,1}^2/k_0^2=0.460\,\lambda^2`$ ($`\lambda=2\pi/k_0`$ is the wavelength), and for $`d=1`$ a dug bed with the full width $`\le\lambda/2`$ from the first to the last dug point, is not transparent to any wave. The depth has no influence on this.

*Proof of (a).* Choose $`w`$ as a linear function of $`U\in\mathcal T`$. Let $`\mathcal T_1`$ be a subspace of $`\mathcal T`$ of finite dimension $`m`$. The form $`b`$ on $`\mathcal T_1`$ is positive definite on a subspace of dimension at least $`m-N_b`$. There $`a(w)=-b(U)<0`$ for $`U\ne0`$. So $`U\mapsto w`$ is injective on this subspace, $`a`$ is negative definite on the image, and $`m-N_b\le N(K)`$. If $`F_b=\emptyset`$, then $`b(U)=\int_{D_+}|\nabla U|^2>0`$ for $`U\neq0`$, since $`U`$ is analytic and not constant. In general, let $`\mathcal N`$ be a neighbourhood of $`\overline{F_b}`$ such that $`D_+\cap\mathcal N`$ is a Lipschitz set (section 2). Let $`\delta'>0`$. The trace inequality $`K\int_{F_b}|U|^2\le\frac{\delta'}2\int_{D_+\cap\mathcal N}|\nabla U|^2+C\int_{D_+\cap\mathcal N}|U|^2`$ and the compact embedding of $`H^1(D_+\cap\mathcal N)`$ in $`L^2`$ give

```math
b(U)\ge(1-\delta')\int_{D_+}|\nabla U|^2\quad\text{if }U\text{ satisfies a finite number of linear conditions.}\qquad\mathrm{(4a)}
```

So $`N_b< \infty`$. Plane waves from different directions are linearly independent.

*Proof of (b).* $`\Omega`$ contains the strip $`-t< z<0`$. By Lemma 2, $`a(w)\ge\int_{\hat P\times(-t,0)}|\nabla w|^2-K\int_{\hat P}|w|^2dx`$. Expand $`w`$ in the eigenfunctions $`\cosh k_t(z+t)`$, $`\cos k_m(z+t)`$ of the depth $`t`$. They are orthogonal, also for the form $`\int|w_z|^2-K|w(x,0)|^2`$, and only the first one has a negative value, $`-k_t^2`$. So a space on which $`a`$ is negative definite has at most the dimension that is stated.

*Proof of (c).* Here $`\int_\Gamma\bar v\,\partial_nU\,dS=\int_{D_-}\nabla\bar v\cdot\nabla U`$ for $`v=u,w`$ (section 3). So (3) is $`\int_{D_-}\nabla\bar u\cdot\nabla U=0`$, and the first equation in the proof of (4) is $`a(w)=-\int_{D_-}\nabla\bar w\cdot\nabla U`$. Let $`a_S`$ be the form (2) for the undisturbed water $`S`$. Then $`a(w)=a_S(w)+\int_{D_-}|\nabla w|^2`$, and with $`u=U+w`$ the sum gives

```math
a_S(w)=-\int_{D_-}|\nabla u|^2 .
```

The right side is negative for $`U\ne0`$. If it is zero, $`u`$ is constant in $`D_-`$ and by unique continuation in $`\Omega`$. Then $`\partial_zu=Ku`$ gives $`u=0`$ and $`w=-U`$, but $`w_0=0`$ in $`E`$, so $`U=0`$. So $`U\mapsto w|_S`$ is injective on $`\mathcal T`$ and $`a_S`$ is negative definite on the image. Expand $`w`$ in the vertical eigenfunctions of $`S`$: $`a_S(w)`$ is a positive multiple of $`\int|\nabla w_0|^2-k_0^2|w_0|^2dx`$ plus a part that is not negative. $`w_0`$ is zero in $`E`$. So the dimension is at most the number of Dirichlet eigenvalues of $`\hat P`$ below $`k_0^2`$. The Faber-Krahn inequality gives the last statement. $`\blacksquare`$

*Remarks.* The area in (c) is $`|\hat P|`$ and not the dug area. A narrow and deep ring moat can have a small dug area and be transparent to the waves of one angular mode (section 8). (0) The number $`N_b`$ is necessary. A vertical circular cylinder of radius $`a_0`$ from the surface to the bed is transparent to $`H=J_n(k_0r)e^{in\theta}`$ if $`J_n'(k_0a_0)=0`$, with $`w=0`$. For one plane wave and structures with the John condition, McIver's result (no transparency) is stronger than (5). (i) If $`u`$ belongs to the direction $`\theta`$, then $`\bar u`$ belongs to the opposite direction. So the invisible directions come in opposite pairs. (ii) A structure with $`m`$-fold rotational symmetry that is invisible from one direction is invisible from $`m`$ directions. So for a structure that only removes fluid, $`N(K)+N_b\ge m`$ is necessary. (iii) The bound (c) is not far from the truth: in the numerical examples a very deep circular pit in shallow water is transparent to the modes $`n=1,2`$ for $`k_0R`$ only 6% to 9% above the zero $`j_{n,1}`$ of $`J_n`$ (section 8).

## 5. No perfect cloak

An *opening* is an open set $`M\subset\mathbb R^2`$ such that $`M\times(-h-\eta,-h+\eta)\subset\Omega`$ for an $`\eta>0`$. A point $`x_0`$ of the outer edge $`\partial E`$ is *one-signed* if there is a ball $`B=B_\rho(x_0)`$ with one of these properties:

1. $`D_+`$ has a part over $`B`$, and it dominates $`D_-`$ there: for a number $`\delta\in(0,1]`$, for $`f=Z^2`$ and $`f=Z'^2`$ and for almost all $`x\in B`$, the integral of $`f`$ over the points of $`D_-`$ above or below $`x`$ is at most $`(1-\delta)`$ times the same integral for $`D_+`$ (*removed fluid dominates*). This includes the case that $`D_-`$ has no part over $`B`$ (*only removed fluid*).
2. $`D_+`$ has no part over $`B`$, and $`B`$ contains an opening (*only added fluid*).

"Over $`B`$" means in $`B\times\mathbb R`$.

**Theorem 2.** Let $`d=2`$ and let the outer edge have a one-signed point. Then the structure is not transparent to all plane waves. It is transparent to plane waves from at most a finite number of directions.

So a perfect cloak would have to add and remove fluid at *each* point of its outer edge, at each scale (or have an outer edge that is only a tunnel below an intact bed). Each structure for which the outer edge has an ordinary part (a raised bed, a dug bed, a body over a flat bed) is excluded, for all shapes and combinations inside. The bed can be smooth at the edge. Property 1 also covers a body above a trench, if at each $`x\in B`$ the depth of the trench is at most $`1-\delta`$ times the thickness of the body at the same $`x`$ (its total length in the vertical direction): $`Z^2`$ and $`Z'^2`$ increase with the distance from the level $`z=-h`$, so the integral over the trench is at most $`1-\delta`$ times the integral over the body.

**Corollary.** (a) An axisymmetric structure with a one-signed outer edge is not transparent to any plane wave. (b) Take a family of structures with parameters in a compact set (for example seabeds with a fixed finite number of bounded shape parameters). Let near members be related by bi-Lipschitz maps that act in a bounded region, map the free surface to the free surface, and tend to the identity together with their first derivatives (in $`W^{1,\infty}`$), and let each member have a one-signed point. If no member supports trapped waves, the scattering cross-section, averaged over the directions, has a positive minimum on the family.

*Proof of Theorem 2.* Assume first that $`\mathcal T`$ contains all plane waves, so it contains all finite sums of them.

*Test waves.* Let $`Q_2`$ be the union of $`P\setminus B`$ and of the bounded components of $`\mathbb R^2\setminus(P\setminus B)`$. $`B\cup E`$ is connected and does not meet $`P\setminus B`$, so $`B\cap Q_2=\emptyset`$. Let $`Q_1\subset B`$ be a small closed disc with centre $`x_1`$ that is contained in an opening (case 2), or such that $`D_+`$ has a part over it (case 1). Then $`\mathbb R^2\setminus(Q_1\cup Q_2)`$ is connected. Let $`\mathcal G`$ be the space of functions that are $`\sum_{m< M}c_mJ_m(k_0|x-x_1|)e^{im\theta}`$ near $`Q_1`$ and 0 near $`Q_2`$. Its dimension is $`M`$. By Runge's theorem for the Helmholtz equation, for each $`\varepsilon>0`$ there is a linear map $`G\mapsto H`$ from $`\mathcal G`$ to the finite sums of plane waves with $`\|H-G\|_{C^1(Q_1\cup Q_2)}\le\varepsilon\|G\|`$. Let $`U=HZ`$ and let $`w`$ depend linearly on $`U`$. In the following $`c`$, $`C`$ do not depend on $`\varepsilon`$; they can depend on $`M`$.

*Case 1: over $`B`$ the removed fluid dominates.* The part of $`D_-`$ that is not over $`B`$ is over $`Q_2`$. We have $`|\nabla U|^2=|\nabla H|^2Z^2+|H|^2Z'^2`$, so property 1 gives $`\int_{D_-\cap(B\times\mathbb R)}|\nabla U|^2\le(1-\delta)\int_{D_+\cap(B\times\mathbb R)}|\nabla U|^2`$. Then (4) gives

```math
a(w)\le-b(U)+(1-\delta)\int_{D_+\cap(B\times\mathbb R)}|\nabla U|^2+C\varepsilon^2\|G\|^2 .
```

By (4a) with $`\delta'=\delta/2`$ there is a finite number $`N_1`$, independent of $`M`$ and $`\varepsilon`$, such that $`b(U)\ge(1-\frac\delta2)\int_{D_+}|\nabla U|^2`$ if $`U`$ satisfies $`N_1`$ linear conditions. By Lemma 3, $`a(w)\ge0`$ if $`w`$ satisfies a finite number $`N'`$ of linear conditions. Let $`M>N_1+N'`$. Then there is a $`G\ne0`$ for which all conditions are satisfied. The gradient of $`GZ`$ is not zero on an open set, so

```math
0\le a(w)\le-\tfrac\delta2\int_{D_+\cap(Q_1\times\mathbb R)}|\nabla U|^2+C\varepsilon^2\|G\|^2\le-(c-C\varepsilon)\|G\|^2
```

with $`c>0`$ that depends on $`M`$ but not on $`\varepsilon`$. For small $`\varepsilon`$ this is a contradiction.

*Case 2: over $`B`$ the structure only adds fluid.* First replace $`B`$ by a slightly smaller ball with the same centre that still contains a part of the opening. Then $`D_+`$ has a positive distance from $`B\times\mathbb R`$. Let $`D_1=D_-\cap(B\times\mathbb R)`$, $`D_2=D_-\setminus\overline{D_1}`$ and $`\Omega_1=\Omega\setminus\overline{D_1}`$. $`D_+`$ and $`D_2`$ are over $`Q_2`$. Let $`a_1`$ be the form (2) for $`\Omega_1`$, and for a function $`v`$ on $`\Omega`$ let

```math
L(v)=\int_{\Gamma,\,z>-h}\bar v\,\partial_nU\,dS+\int_{D_2}\nabla\bar v\cdot\nabla U .
```

By section 3, $`\int_\Gamma\bar v\,\partial_nU\,dS=L(v)+\int_{D_1}\nabla\bar v\cdot\nabla U`$ for $`v=u`$ and $`v=w`$. So (3) is $`\int_{D_1}\nabla\bar u\cdot\nabla U=-L(u)`$, and the first equation in the proof of (4) is $`a(w)=-L(w)-\int_{D_1}\nabla\bar w\cdot\nabla U`$. With $`a(w)=a_1(w)+\int_{D_1}|\nabla w|^2`$ and $`u=U+w`$ in $`D_1`$, the sum gives

```math
a_1(w)+\int_{D_1}|\nabla u|^2=-L(w)-\overline{L(u)} .\qquad\mathrm{(6)}
```

Over $`Q_2`$, $`|U|+|\nabla U|\le C\varepsilon\|G\|`$. The part of $`\Gamma`$ above $`z=-h`$ is away from $`D_1`$, so the trace of $`w`$ on it is controlled by the values of $`w`$ in $`\Omega_1`$. So the right side of (6) is at most $`C\varepsilon\|G\|\,\|w\|_{\Omega_1}+C\varepsilon^2\|G\|^2`$. (If a part of $`\Omega_1`$ is not connected to the free surface in $`\Omega_1`$, the norm controls $`w`$ there only up to a constant. But $`L`$ of such a constant is zero, since $`U`$ is harmonic.) The proof of Lemma 3 applies to $`\Omega_1`$, since only the bed is changed. So $`a_1(w)\ge c_2\|w\|^2_{\Omega_1}`$ if a finite number $`N''`$ of linear conditions is satisfied; $`c_2`$ and $`N''`$ do not depend on $`M`$ and $`\varepsilon`$. Let $`M>N''`$ and choose $`G\ne0`$ with these conditions. Then $`\|w\|_{\Omega_1}+\|\nabla u\|_{L^2(D_1)}\le C\varepsilon\|G\|`$. In $`D_1`$, just below the opening $`Q_1`$, $`u`$ differs from a constant by at most $`C\varepsilon\|G\|`$. In the water just above $`Q_1`$, $`u=U+w`$ differs from $`U`$ by at most $`C\varepsilon\|G\|`$. The traces of $`u`$ on $`Q_1\times\{-h\}`$ from the two sides are equal, and $`U=H`$ there. So $`G`$ differs from a constant by at most $`C\varepsilon\|G\|`$ in $`L^2(Q_1)`$. A constant that is not zero does not solve the Helmholtz equation, and $`\mathcal G`$ has finite dimension. So the distance of $`G`$ to the constants is at least $`c\|G\|`$ with $`c>0`$. For small $`\varepsilon`$ this is a contradiction.

*Finite number of directions.* The far field for a plane wave is a real-analytic function of its direction. (If there are trapped waves at this frequency, a solution still exists, because an incident wave is orthogonal to them, and trapped waves have no far field.) If it is zero for infinitely many directions, it is zero for all, and this was excluded. $`\blacksquare`$

*Proof of the corollary.* (a) By symmetry, one direction gives all. (b) Without trapped waves the scattering problem has a unique solution, and the averaged cross-section is a continuous function of the parameters: the maps carry the forms to one fixed domain, where the coefficients depend continuously on the parameters. By Theorem 2 it is not zero. $`\blacksquare`$

*Why the edge needs a condition.* Let $`T_1(x)`$ be the integral of $`Z^2`$ over the points of $`D_+`$ above or below $`x`$ minus the same integral for $`D_-`$, and let $`T_2(x)`$ be the same with $`Z'^2`$. If no body touches the surface, the right side of (4) is $`-\int(T_1|\nabla H|^2+T_2|H|^2)dx`$. Since $`|\nabla H|^2=(\frac12\Delta+k_0^2)|H|^2`$, this is zero for *all* incident waves if

```math
T_2=-(\tfrac12\Delta+k_0^2)\,T_1 .\qquad\mathrm{(4b)}
```

A body above a trench has three free functions: the thickness of the body, its height, and the depth of the trench. Structures with (4b) exist. In a computed example ($`h=k_0=1`$, radius 6), the lower side of the body is flat at the height 0.5 above the bed, the trench is up to 0.21 deep, the body is up to 0.12 thick, and both become zero at the edge. Its edge adds and removes fluid at each point, and the removed fluid does not dominate, so Theorem 2 does not apply.

*The balanced case is excluded too.* Let (4b) be true in the sense of distributions on $`\mathbb R^2`$, with $`T_1=T_2=0`$ outside $`P`$, and let no body touch the surface. Assume that the structure is transparent to infinitely many directions. As in the proof of Theorem 2, it is then transparent to all of them. By (4), $`a(w)=0`$ for all these waves. By Lemma 3, $`a(w)\ge c\|w\|^2`$ if $`U`$ satisfies a finite number of linear conditions. So $`w=0`$, $`u=U`$ and $`\partial_nU=0`$ on $`\Gamma`$ for a space of waves of finite codimension. This is not possible: at the points of $`\Gamma`$ with $`z\ne-h`$, $`\partial_nU`$ is a combination of $`H`$ and $`\nabla H`$ with coefficients that are not both zero, and by Runge's theorem the values of $`H`$ and $`\nabla H`$ at any finite number of different points $`x`$ can be prescribed. So a structure with (4b) is transparent to at most a finite number of directions. (A body with a cusp-shaped edge, as in the example, is not covered by the condition on $`\Omega`$ in section 2. Lemma 3 and (4) stay valid if $`\Omega`$ is locally a finite union of Lipschitz domains, here above and below the body.)

## 6. Structures that are exactly invisible to some waves

**Theorem 3.** Let $`d=2`$, $`h< \infty`$, $`K>0`$, and let $`n`$ be an integer. Let $`H=J_n(k_0r)e^{in\theta}`$.

(a) *Circular pits.* Let the seabed be dug to a fixed depth $`t>h`$ in the disc $`|x|< \rho`$. There is an infinite sequence of radii $`\rho`$ for which the pit is transparent to $`H\cosh k_0(z+h)`$.

(b) *Circular shoals.* Let the seabed be raised to the depth $`t< h`$ in a fixed disc $`|x|< \rho`$. There is a sequence of depths $`t_1>t_2>\dots\to0`$ for which the shoal is transparent to $`H\cosh k_0(z+h)`$ or supports a trapped wave of the angular form $`e^{in\theta}`$.

**Theorem 4 (the circle).** Let $`d=1`$, $`h=\infty`$. A circular cylinder with the radius $`a`$ and the depth $`s>a`$ of its centre is fully submerged. For each $`K>1/(8s)`$ there is a sequence of radii $`a_1< a_2< \dots\to s`$ for which the cylinder is exactly invisible: the reflection coefficient is 0 and the transmission coefficient is 1, without phase shift.

*Proof.* We compare a growing family of structures. The fluid region $`\Omega_\tau`$ shrinks continuously when $`\tau`$ grows (pits: $`\tau=-\rho`$; shoals: $`\tau=-t`$; circle: $`\tau=a`$). The structures are inside $`|x|< R`$. Consider only fields with the angular form $`e^{in\theta}`$ (circle: even fields, $`H=\cos Kx`$). For the comparison take $`R`$ larger than the radius of the structure, such that $`H\ne0`$ on $`|x|=R`$.

*The form.* Let $`W_\tau`$ be the space of functions $`w`$ on $`\Omega_\tau`$ with $`w_0=\gamma H\int Z^2dz`$ for $`|x|\ge R`$, where $`\gamma`$ is a number and $`w-\gamma HZ`$ has a finite norm there. For $`w\in W_\tau`$ let

```math
a^0(w)=\int_{\Omega_\tau,\,|x|< R}|\nabla w|^2-K\int_{F,\,|x|< R}|w|^2+a_{|x|>R}(w-\gamma HZ)-|\gamma|^2\beta,\qquad\beta=\int Z^2dz\int_{|x|=R}\bar H\,\partial_rH .
```

As in Lemma 3 (the number $`\gamma`$ adds one dimension), the number $`\nu(\tau)`$ of its negative directions is finite.

*Null vectors.* If $`a^0(w,v)=0`$ for all $`v\in W_\tau`$, then $`w`$ satisfies (1), and the propagating part of $`w`$ outside is $`\gamma HZ`$. (Test functions with $`\gamma_v=0`$ give the equations and the continuity of the flux of the local modes at $`|x|=R`$. A test function with $`\gamma_v=1`$ gives the continuity of the flux of the propagating mode, because $`H\ne0`$ there.) If $`\gamma\ne0`$, the structure is transparent to $`H`$. If $`\gamma=0`$, $`w`$ is a trapped wave.

*Growth.* Let $`\tau< \tau'`$. The restriction of $`w\in W_\tau`$ to $`\Omega_{\tau'}`$ is in $`W_{\tau'}`$, and $`a^0`$ becomes smaller or stays equal, because the free surface does not change. So a negative definite subspace stays negative definite and keeps its dimension, and $`\nu`$ does not decrease. The eigenvalues of $`a^0`$ (relative to the norm) depend continuously on $`\tau`$, since there are bi-Lipschitz maps between the fluid domains that are close to the identity and change only $`|x|< R`$. So each increase of $`\nu`$ is at a value $`\tau`$ with a null vector.

*Shoals.* Take functions $`w(x)`$ of the angular form $`e^{in\theta}`$ that do not depend on $`z`$ over the shoal and are zero outside it. Then $`a^0(w)=t\int|\nabla w|^2-K\int|w|^2`$, which is negative on spaces of any dimension if $`t`$ is small. So $`\nu`$ increases infinitely often. This proves (b).

*Pits.* For $`\rho=0`$ the water is undisturbed, and only the part $`w_0`$ of $`w`$ can make $`a^0`$ negative. For this part $`a^0`$ is the form of the radial Helmholtz equation on $`0< r< R`$ with the boundary condition of $`J_n`$ at $`R`$. By Sturm's oscillation theorem $`\nu(0)`$ is the number of zeros of $`J_n(k_0r)`$ in $`0< r< R`$. $`\nu`$ has the same value for small $`\rho`$, since functions on $`S`$ can be continued into a small pit with small energy. For $`\rho`$ near $`R`$, remove the continuity condition at $`r=\rho`$. This can only increase the number of negative directions. In the disc $`|x|< \rho`$ with depth $`t`$ there are at most as many as zeros of $`J_n'(k_tr)`$ in $`0< r\le\rho`$, plus one. In the narrow ring $`\rho< r< R`$ there is at most one. Since $`k_t< k_0`$, $`\nu`$ decreases from about $`k_0R/\pi`$ to at most about $`k_tR/\pi`$ when $`\rho`$ goes from 0 to $`R`$, with errors that do not depend on $`R`$. Each decrease is at a radius with a null vector. A pit has no trapped waves (Lemma 4), so $`\gamma\ne0`$ and the pit is transparent to $`H`$. This property does not depend on $`R`$. For fixed $`\rho`$ the null vectors have dimension one (two of them with the same $`\gamma`$ differ by a trapped wave). So the number of radii in $`0< \rho< R`$ is at least $`(k_0-k_t)R/\pi-C`$, which is not bounded for $`R\to\infty`$. This proves (a).

*Circle.* Over the cylinder the water depth is $`q(x)=s-\sqrt{a^2-x^2}`$. Take even functions $`w(x)`$ with support in $`|x|< a`$. Then $`a^0(w)=\int q|w'|^2-K|w|^2dx`$. For $`a\to s`$, $`q\to x^2/(2s)+O(x^4)`$. The best constant in $`\int_0^\infty x^2|w'|^2\ge\frac14\int_0^\infty|w|^2`$ is $`\frac14`$ and it is not changed by scaling. So for $`K>1/(8s)`$ there is a function $`w`$ with compact support in $`x>0`$ and $`\int\frac{x^2}{2s}|w'|^2< K\int|w|^2`$, and its copies $`w(\lambda^jx)`$, $`j=j_0,j_0+1,\dots`$ with disjoint supports give any number of independent negative directions, when $`a`$ is near $`s`$.

So $`\nu`$ increases infinitely often. For the circle there are no trapped waves (Lemma 5). So $`\gamma\ne0`$, and for infinitely many radii the cylinder is transparent to the even wave $`\cos(Kx)e^{Kz}`$. This means $`\mathcal R+\mathcal T_r=1`$ for the reflection and transmission coefficients. By Lemma 5, $`\mathcal R=0`$. So $`\mathcal T_r=1`$. $`\blacksquare`$

**Lemma 4.** A pit that is star-shaped with vertical walls ($`D_-=G\times(-t,-h)`$, $`x\cdot n\ge0`$ on $`\partial G`$) has no trapped waves.

*Proof.* Let $`\varphi`$ be a real trapped wave and $`V=(x,0)`$. For harmonic $`\varphi`$,

```math
\nabla\cdot\big[(2V\cdot\nabla\varphi+d\,\varphi)\nabla\varphi-|\nabla\varphi|^2V\big]=2|\nabla_x\varphi|^2 .
```

Integrate over $`\Omega`$. On $`F`$ the flux is $`K\nabla_x\cdot(x\varphi^2)`$ and has the integral zero. On the flat beds $`V\cdot n=0`$, and on the walls the flux is $`-|\nabla\varphi|^2\,x\cdot n\le0`$. (At the edge of the pit $`|\nabla\varphi|^2`$ has an integrable singularity.) So $`\nabla_x\varphi=0`$ and $`\varphi=0`$. $`\blacksquare`$

**Lemma 5 (Dean, Ursell).** For a submerged circle in deep water there are no trapped waves, and $`\mathcal R=0`$, at all frequencies.

*Proof.* The results are known (Dean 1948; Ursell 1950). For completeness, here are short proofs.

*No trapped waves* (vector field of Maz'ya's type). Write $`y=z`$, $`r^2=x^2+y^2`$ and $`V=\frac{x}{r^2}(x^2-y^2,\,2xy)`$. For a real trapped wave $`\varphi`$,

```math
\nabla\cdot\big[(2V\cdot\nabla\varphi+\varphi)\nabla\varphi-|\nabla\varphi|^2V\big]=\nabla\varphi\cdot A\nabla\varphi,\qquad A=DV+DV^T+(1-\nabla\cdot V)I .
```

$`A`$ has the trace 2 and the determinant 0, so $`A\ge0`$. On $`y=0`$, $`V=(x,0)`$ and the flux is $`K\partial_x(x\varphi^2)`$ with the integral zero. With the normal $`n_c=(x,y+s)/a`$ of the circle, the flux into the circle is $`-|\nabla\varphi|^2V\cdot n`$ with $`n=-n_c`$, and

```math
V\cdot n_c=\frac{x^2(x^2+y^2+2sy)}{a\,r^2}=\frac{x^2(a^2-s^2)}{a\,r^2}\le0 .
```

At infinity $`\varphi=O(1/r)`$, and there is no contribution. So $`0\le\int\nabla\varphi\cdot A\nabla\varphi=\int_{circle}|\nabla\varphi|^2V\cdot n_c\le0`$. Then $`\nabla\varphi=0`$ on the circle, so $`\varphi`$ is constant by unique continuation, and $`\varphi=0`$ by the surface condition.

*No reflection.* Let $`q=z+s+ix`$. The incident wave $`e^{K(z+ix)}=e^{-Ks}e^{Kq}`$ contains only powers of $`q`$. Take the multipoles

```math
\varphi_m=\frac1{\bar q^{\,m}}+\frac1{(m-1)!}\int_0^\infty\frac{k+K}{k-K}\,k^{m-1}e^{-ks}\,e^{k(z+ix)}\,dk ,
```

with the path below the pole. They satisfy the surface condition. The second part also contains only powers of $`q`$. On the circle, $`1/\bar q^{\,m}=q^m/a^{2m}`$. So the condition $`\partial_n(U+\sum\alpha_m\varphi_m)=0`$ is a linear system $`\alpha_m-\sum_jM_{mj}\alpha_j=\beta_m`$, one equation for each power of $`q`$. In suitable weights $`M`$ is compact because $`a< s`$. For $`x<0`$ the path can be moved to the lower half-plane, away from the pole. So all $`\varphi_m`$ radiate only to $`x\to+\infty`$. A solution of the homogeneous system has no wave at $`-\infty`$, by energy conservation none at $`+\infty`$, and is zero because there are no trapped waves. So the system has a solution, it is the scattering solution, and it has no wave at $`-\infty`$. $`\blacksquare`$

*Remarks.* (i) In the shoal case the trapped waves are a possibility that the proof does not exclude. In the numerical examples (section 8) they do not occur: the phase shift passes the value $`\pi`$ with a non-zero and finite rate. For $`Ks\le1/8`$ nothing is claimed; in the numerical examples the phase of the circle then stays small. (ii) Theorem 4 does not contradict Theorem 2. In two dimensions $`\mathcal T`$ has at most two dimensions. (iii) By Theorem 1, an invisible circle must have $`N(K)\ge2`$.

## 7. Invisible from one direction

This section answers the question for one plane wave in three dimensions. The answer is yes. The structure is an uneven seabed, and a thin body can stand in the middle of it. Let $`d=2`$, $`0< h< \infty`$ and $`x=(x_1,x_2)`$.

**Theorem 5.** Let $`K>0`$, let $`n\ge5`$ be an integer and let $`\eta_{max}>0`$.

(a) There is a bed $`z=-h+\eta(x)`$ with $`\eta\in C^n(\mathbb R^2)`$, $`|\eta|\le\eta_{max}`$, $`\eta\ne0`$ and $`\eta=0`$ for large $`|x|`$, that is transparent to the plane wave $`e^{ik_0x_1}Z(z)`$.

(b) Let $`r_1>0`$ and $`0< t< h`$. There is an $`a_0>0`$, which depends on $`K,h,n,\eta_{max},r_1,t`$, with the following property. Let $`B`$ be a body in $`|x|\le a_0`$ that is symmetric with respect to the planes $`x_1=0`$ and $`x_2=0`$. $`B`$ is a vertical circular post from the bed to the surface, or $`B`$ is below the level $`z=-t`$ and $`S\setminus B`$ is connected with a Lipschitz boundary. Then there is a bed as in (a), flat for $`|x|< r_1`$, such that the body and the bed together are transparent to $`e^{ik_0x_1}Z(z)`$.

In both cases $`\eta`$ is even in $`x_1`$ and in $`x_2`$, and the structure is also transparent to the opposite wave $`e^{-ik_0x_1}Z(z)`$. It is transparent to plane waves from at most a finite number of directions.

*Idea.* A low bed scatters in proportion to its height. For one incident wave there are many bed shapes for which this first-order scattering is zero in all directions. The rest is of second order, and a small correction of the bed must remove it. This is possible for all outgoing directions together, with one exception: a correction has no first-order influence on the wave that leaves at 90° to the incident wave. This one number is made zero in a different way. It is positive for one bed shape and negative for another one, so it is zero for a shape between them. A thin body is one more small disturbance, and the same argument removes its waves.

### 7.1 An exact identity

Let $`u`$ satisfy (1) over the bed $`z=-h+\eta(x)`$. Let $`v(x)=u(x,-h+\eta(x))`$ be the value on the bed, and

```math
m=\frac{\sinh k_0\eta}{k_0},\qquad p(x)=\int_{-h+\eta}^0u\,Z\,dz+m\,v .
```

Then

```math
\Delta p+k_0^2p=\nabla\cdot(m\nabla v).\qquad\mathrm{(7)}
```

*Proof.* Let $`q=\int_{-h+\eta}^0uZ\,dz`$. Differentiate two times, use $`\Delta_xu=-\partial_z^2u`$ and integrate by parts in $`z`$. The terms at $`z=0`$ cancel because $`Z'(0)=KZ(0)`$. The terms with the flux on the bed cancel because $`\partial_zu=\nabla\eta\cdot\nabla_xu`$ there. The rest is $`\Delta q+k_0^2q=-Z'v-\nabla\cdot(Zv\nabla\eta)`$ with $`Z`$, $`Z'`$ at $`z=-h+\eta`$. There $`Z\nabla\eta=\cosh(k_0\eta)\nabla\eta=\nabla m`$ and $`Z'=k_0\sinh k_0\eta=k_0^2m`$. So $`\Delta q+k_0^2q=-k_0^2mv-\nabla\cdot(v\nabla m)`$. Add $`(\Delta+k_0^2)(mv)`$. $`\blacksquare`$

Where the bed is flat, $`p=\int_{-h}^0uZ\,dz`$. We use $`m`$ in place of $`\eta`$ to describe the bed.

Let $`\mathcal A=\{r_1< |x|< R\}`$, let $`m=0`$ outside $`\mathcal A`$, and let the body (if there is one) be in $`|x|< r_1`$. In case (a) there is no body, and $`r_1>0`$ is arbitrary. Let $`H`$ be the incident wave and $`P=p-H\int Z^2dz`$. An *entire solution* is a solution of $`\Delta\varphi+k_0^2\varphi=0`$ in $`\mathbb R^2`$. Green's formula in $`r_1< |x|< r`$ and (7) give, for each entire solution $`\varphi`$ and each $`r>R`$,

```math
\int_{|x|=r}(P\,\partial_r\varphi-\varphi\,\partial_rP)\,ds=\int m\nabla v\cdot\nabla\varphi\,dx+e(\varphi),\qquad e(\varphi)=\int_{|x|=r_1}(p\,\partial_r\varphi-\varphi\,\partial_rp)\,ds .\qquad\mathrm{(8)}
```

If there is no body, $`p`$ solves the Helmholtz equation in $`|x|< r_1`$ and $`e(\varphi)=0`$.

### 7.2 Real fields

The body and the bed are even in $`x_1`$ and $`x_2`$. Use the two real waves $`H_1=\cos k_0x_1`$ and $`H_2=\sin k_0x_1`$. The *standing field* $`u_j=H_jZ+w_j`$ is the solution of (1) for which the propagating part of $`w_j`$ in $`|x|>R`$ is a sum of the terms $`Y_l(k_0r)\cos l\theta`$ and $`Y_l(k_0r)\sin l\theta`$, $`l=0,1,\dots`$, without $`J_l`$. The rest of $`w_j`$ is a sum of local modes. Lemma 8 gives existence and uniqueness. So $`u_1,u_2`$ are real, $`u_1`$ is even in $`x_1`$ and $`x_2`$, and $`u_2`$ is odd in $`x_1`$ and even in $`x_2`$. Let $`V=(v_1,v_2)`$ be their values on the bed and $`V_0=(H_1,H_2)`$.

Let $`\Phi`$ be the space of pairs $`\varphi=(\varphi_1,\varphi_2)`$ of real entire solutions with the same symmetries as $`(u_1,u_2)`$. Let

```math
D_V\varphi=\nabla v_1\cdot\nabla\varphi_1+\nabla v_2\cdot\nabla\varphi_2,\qquad e(\varphi)=e_1(\varphi_1)+e_2(\varphi_2),
```

where $`e_j`$ is $`e`$ from (8) for the field $`u_j`$.

*Condition.* The structure is transparent to $`e^{\pm ik_0x_1}Z`$ if

```math
\int m\,D_V\varphi\,dx+e(\varphi)=0\quad\text{for all }\varphi\in\Phi .\qquad\mathrm{(9)}
```

*Proof.* The right side of (8) is zero for $`u_1`$ and $`u_2`$ and for all entire $`\varphi`$ (parts of $`\varphi`$ with another symmetry give zero). Take $`\varphi=J_l(k_0r)\cos l\theta`$ and $`J_l(k_0r)\sin l\theta`$. The Wronskian of $`J_l`$ and $`Y_l`$ is not zero, so all coefficients of $`Y_l`$ in $`P_1`$ and $`P_2`$ are zero. So $`u_1\pm iu_2`$ solves the scattering problem for $`e^{\pm ik_0x_1}Z`$, and its scattered wave has no propagating part for $`|x|>R`$. $`\blacksquare`$

### 7.3 First order

Let $`\mathcal L=\Delta^2+4k_0^2\partial_1^2`$.

*Beds without first-order scattering.* For each $`\varphi\in\Phi`$, $`\mathcal L(D_{V_0}\varphi)=0`$. So for each $`\Theta\in C_c^\infty(\mathcal A)`$

```math
\int m\,D_{V_0}\varphi\,dx=0\quad\text{for all }\varphi\in\Phi,\qquad\text{if }m=\mathcal L\Theta .\qquad\mathrm{(10)}
```

*Proof.* $`D_{V_0}\varphi=k_0(-\sin k_0x_1\,\partial_1\varphi_1+\cos k_0x_1\,\partial_1\varphi_2)`$. This is a sum of terms $`e^{\pm ik_0x_1}f`$ with $`\Delta f+k_0^2f=0`$. Such a term satisfies $`(\Delta\mp2ik_0\partial_1)(e^{\pm ik_0x_1}f)=0`$, and $`\mathcal L=(\Delta-2ik_0\partial_1)(\Delta+2ik_0\partial_1)`$. $`\blacksquare`$

*The exception.* Let $`\varphi_1,\varphi_2`$ be real solutions of the Helmholtz equation in $`\mathcal A`$ with the symmetries of $`\Phi`$. If $`D_{V_0}\varphi=0`$ in $`\mathcal A`$, then

```math
\varphi=(C\cos k_0x_2,\;0)\quad\text{with a constant }C .\qquad\mathrm{(11)}
```

*Proof.* Let $`G+i\gamma=e^{-ik_0x_1}(\partial_1\varphi_1+i\,\partial_1\varphi_2)`$ with $`G,\gamma`$ real. Then $`k_0\gamma=D_{V_0}\varphi=0`$. From $`\Delta(G+i\gamma)+2ik_0\partial_1(G+i\gamma)=0`$ it follows that $`\Delta G=0`$ and $`\partial_1G=0`$. $`\mathcal A`$ is connected and $`G`$ is analytic, so $`G=A+A'x_2`$ in $`\mathcal A`$. By the symmetries $`G`$ is odd in $`x_1`$. So $`G=0`$, and $`\varphi_1`$, $`\varphi_2`$ depend only on $`x_2`$. The symmetries give (11). $`\blacksquare`$

In words: all outgoing directions can be corrected at first order, except the direction at 90° to the incident wave. Let $`c=(\cos k_0x_2,0)\in\Phi`$. Note that $`\nabla H_1\cdot\nabla\cos k_0x_2=0`$.

### 7.4 The main estimate

Let $`\rho(x)`$ be the distance of $`x\in\mathcal A`$ to $`\partial\mathcal A`$. Let $`Y`$ be the space of functions $`\kappa`$ that are even in $`x_1`$ and $`x_2`$, zero outside $`\mathcal A`$, and have a finite norm

```math
\|\kappa\|_Y=\max_{|\gamma|\le n+1}\ \sup_{\mathcal A}\ \rho^{|\gamma|-n-2}\,|\partial^\gamma\kappa| .
```

The unit ball of $`Y`$ is bounded in $`C^{n+1}(\mathbb R^2)`$. Let $`\mathcal K`$ be its closure in $`C^n`$. $`\mathcal K`$ is convex, symmetric and compact in $`C^n`$. For a function $`g`$ let $`\|g\|_*=\sup_{\kappa\in\mathcal K}\int\kappa g\,dx`$. For $`\varphi\in\Phi`$ let

```math
N(\varphi)=\sup_{\mathcal A}\rho^{M}\sum_{j=1,2}\big(|\varphi_j|+|\nabla\varphi_j|+|\nabla^2\varphi_j|\big),\qquad M=n+8 .
```

An entire solution is determined by its values in $`\mathcal A`$, with a bound:

```math
\|\varphi_j\|_{C^1(|x|\le r_1)}\le C\,N(\varphi).\qquad\mathrm{(12)}
```

(Expand $`\varphi_j`$ in the functions $`J_l(k_0r)e^{il\theta}`$. In a ring inside $`\mathcal A`$ the mean square of $`J_l(k_0r)`$ is not zero, and for large $`l`$ the maxima of $`J_l`$ and $`J_l'`$ in $`r\le r_1`$ are smaller than it by a factor that decreases exponentially with $`l`$.) Fix $`0< \sigma< 1`$ and a point $`x_*\in\mathcal A`$ with $`\cos k_0x_{*2}\ne0`$, and let $`e_*(\varphi)=\varphi_1(x_*)`$.

**Lemma 6.** There are $`\delta_0>0`$ and $`C_3`$ such that, for all $`V`$ with the symmetries of $`V_0`$ and $`\|V-V_0\|_{C^{4,\sigma}(\overline{\mathcal A})}\le\delta_0`$ and all $`\varphi\in\Phi`$,

```math
N(\varphi)\le C_3\big(\|D_V\varphi\|_*+|e_*(\varphi)|\big).
```

*Proof.* Let $`g=D_V\varphi`$. *Step 1, a differential inequality.* Let $`\partial=\frac12(\partial_1-i\partial_2)`$. Let $`b_j=\bar\partial v_j`$ and $`F_j=\partial\varphi_j`$. Then $`g=4\,\mathrm{Re}\sum b_jF_j`$ and $`\bar\partial F_j=-\frac14k_0^2\varphi_j`$. Let $`J=(\varphi_j,F_j,\partial F_j)_{j=1,2}`$. Differentiate $`g`$. All terms are bounded by $`C|J|`$ except those with $`\partial^2F_j`$:

```math
\sum_jb_j\,\partial^2F_j=\tfrac12\partial^2g+O(|J|),\qquad\sum_j\bar\partial b_j\,\partial^2F_j=\tfrac18\partial\Delta g+O(|J|).
```

For $`V=V_0`$ the determinant $`b_1\bar\partial b_2-b_2\bar\partial b_1`$ is $`k_0^3/8`$ at all points. So for small $`\delta_0`$ the system can be solved for $`\partial^2F_j`$. The other first derivatives of $`J`$ are components of $`J`$ times constants. So

```math
|\nabla J|\le C\Big(|J|+\sum_{|\alpha|\le3}|\partial^\alpha g|\Big)\quad\text{in }\mathcal A .\qquad\mathrm{(13)}
```

*Step 2, derivatives of $`g`$ from averages.* Let $`x_0\in\mathcal A`$, $`r=\tau\rho(x_0)`$ with $`0< \tau\le\frac12`$, and let $`\hat v_j`$ be the Taylor polynomial of $`v_j`$ of degree 4 at $`x_0`$. Let $`\hat g=\sum\nabla\hat v_j\cdot\nabla\varphi_j`$. Then $`\partial^\alpha\hat g(x_0)=\partial^\alpha g(x_0)`$ for $`|\alpha|\le3`$, and $`|g-\hat g|\le Cr^{3+\sigma}|J|`$ in the disc $`B_r(x_0)`$. The components of $`\nabla\hat v_j`$ are polynomials of degree 3, so $`(\Delta+k_0^2)^4\hat g=0`$. Let $`E_4`$ be a fundamental solution of $`(\Delta+k_0^2)^4`$, which behaves as $`|x|^6\log|x|`$, and let $`\zeta_r`$ be a cut-off function that is 1 near 0 and has its support in $`B_r(0)`$. Then $`\beta_r=\delta-(\Delta+k_0^2)^4(\zeta_rE_4)`$ is in $`C_c^\infty(B_r(0))`$, $`|\partial^\gamma\beta_r|\le Cr^{-2-|\gamma|}(1+|\log r|)`$, and

```math
\partial^\alpha g(x_0)=\int\kappa\,\hat g\,dx,\qquad\kappa(x)=(-\partial)^\alpha\beta_r(x-x_0).
```

$`g`$ is even in $`x_1`$ and $`x_2`$, so in $`\int\kappa g\,dx`$ we can replace $`\kappa`$ by its even part. Its norm in $`Y`$ is at most $`C_\tau\rho(x_0)^{-n-7}(1+|\log\rho(x_0)|)\le C_\tau\rho(x_0)^{-M}`$ for $`|\alpha|\le3`$. The error from $`g-\hat g`$ is at most $`Cr^{\sigma}(1+|\log r|)\sup_{B_r(x_0)}|J|`$. So

```math
|\partial^\alpha g(x_0)|\le\rho(x_0)^{-M}\big(C_\tau\|g\|_*+C\tau^{\sigma/2}N(\varphi)\big),\qquad|\alpha|\le3,\qquad\mathrm{(14)}
```

where $`C`$ does not depend on $`\tau`$.

*Step 3, integration.* Fix a point $`y_0`$ on the middle circle of $`\mathcal A`$. Connect $`x\in\mathcal A`$ with $`y_0`$ by a radial line to the middle circle and an arc of this circle. On this path $`\rho\ge\rho(x)`$ and $`\int\rho^{-M}ds\le C\rho(x)^{1-M}`$. Gronwall's inequality for (13) with (14) gives $`N(\varphi)\le C|J(y_0)|+C_\tau\|g\|_*+C\tau^{\sigma/2}N(\varphi)`$. Take $`\tau`$ small. Then

```math
N(\varphi)\le C\big(|J(y_0)|+\|D_V\varphi\|_*\big).\qquad\mathrm{(15)}
```

*Step 4, compactness.* If the lemma is false, there are $`V_i\to V_0`$ in $`C^{4,\sigma}`$ and $`\varphi_i\in\Phi`$ with $`N(\varphi_i)=1`$, $`\|D_{V_i}\varphi_i\|_*\to0`$ and $`e_*(\varphi_i)\to0`$. The $`\varphi_i`$ are bounded on compact subsets of $`\mathcal A`$, so a subsequence converges there with all derivatives to a pair $`\varphi`$ of solutions in $`\mathcal A`$. $`\int\kappa D_{V_0}\varphi=0`$ for each even $`\kappa\in C_c^\infty(\mathcal A)`$, so $`D_{V_0}\varphi=0`$. By (11), $`\varphi=(C\cos k_0x_2,0)`$, and $`e_*(\varphi)=0`$ gives $`\varphi=0`$. So $`J_i(y_0)\to0`$, and (15) gives $`N(\varphi_i)\to0`$. This is a contradiction. $`\blacksquare`$

**Lemma 7.** Let $`V`$ be as in Lemma 6. Let $`\ell`$ be a linear functional on $`\Phi`$ with $`|\ell(\varphi)|\le\Lambda N(\varphi)`$. Then there are $`\kappa\in C_3\Lambda\mathcal K`$ and a number $`|\lambda|\le C_3\Lambda`$ with

```math
\int\kappa\,D_V\varphi\,dx+\lambda\,e_*(\varphi)=\ell(\varphi)\quad\text{for all }\varphi\in\Phi .
```

*Proof.* The left sides, for all permitted $`(\kappa,\lambda)`$, form a set $`\mathcal S`$ of linear functionals on $`\Phi`$. $`\mathcal S`$ is convex, and it is compact in the topology of pointwise convergence on $`\Phi`$, since it is a continuous image of a compact set. If $`\ell`$ is not in $`\mathcal S`$, the Hahn-Banach theorem gives a $`\varphi\in\Phi`$ with $`\ell(\varphi)>\sup_{s\in\mathcal S}s(\varphi)=C_3\Lambda(\|D_V\varphi\|_*+|e_*(\varphi)|)\ge\Lambda N(\varphi)`$. This is a contradiction. $`\blacksquare`$

### 7.5 The standing fields

**Lemma 8.** There is a $`\delta>0`$ such that the following is true for all $`m`$ that are even in $`x_1`$ and $`x_2`$, zero outside $`\mathcal A`$, and have $`\|m\|_{C^n}\le\delta`$.

(i) Without a body the standing fields exist and are unique. $`V`$ depends continuously on $`m\in C^n`$, and $`\|V-V_0\|_{C^{4,\sigma}(\overline{\mathcal A})}\le C\|m\|_{C^n}`$. Let $`w`$ be the standing field in the undisturbed water with $`\partial_zw=Kw`$ on $`z=0`$ and $`\partial_zw=\nabla\cdot(m\nabla H_1)`$ on $`z=-h`$, and let $`\omega[m]=w|_{z=-h}`$. Then $`\|v_1-H_1-\omega[m]\|_{C^1(\overline{\mathcal A})}\le C\|m\|_{C^n}^2`$.

(ii) Let $`\mathcal M`$ be a compact set of such $`m`$ in $`C^n`$. Let $`B`$ be a body as in Theorem 5(b), contained in $`|x|\le a`$. If $`a`$ is small, the standing fields exist, are unique and depend continuously on $`m\in\mathcal M`$. For $`a\to0`$, the difference between $`V`$ and its value without the body tends to zero in $`C^{4,\sigma}(\overline{\mathcal A})`$, and $`\sup\{|e(\varphi)|:N(\varphi)\le1\}\to0`$, uniformly for $`m\in\mathcal M`$ and for all such $`B`$.

*Proof.* Choose $`R'>R`$ with $`Y_l(k_0R')\ne0`$ for all $`l`$. In $`|x|>R'`$ expand $`w`$ in the vertical eigenfunctions, with $`Y_l(k_0r)`$ for the propagating mode and the decaying functions $`K_l`$ for the local modes. This gives a real and symmetric operator $`\mathcal D`$ that maps the values of $`w`$ on $`|x|=R'`$ to $`\partial_rw`$. The logarithmic derivatives of $`K_l`$ are negative, and those of $`Y_l`$ at $`k_0R'`$ tend to $`-\infty`$ for $`l\to\infty`$. So $`\langle\mathcal Dw,w\rangle\le C\int_{|x|=R'}|w|^2`$. The standing problem is the problem with the form

```math
A(w,\psi)=\int_{\Omega,\,|x|< R'}\nabla w\cdot\nabla\psi-K\int_{F,\,|x|< R'}w\,\psi-\langle\mathcal Dw,\psi\rangle .
```

It is a positive form plus a compact form, so a solution exists if the homogeneous problem has only the solution zero. For the undisturbed water this is true: the propagating part is a sum of $`J_l`$ terms for $`|x|< R'`$ and of $`Y_l`$ terms for $`|x|>R'`$, with equal values and derivatives, and by the Wronskian it is zero. The local modes have a positive form.

(i) The map $`(x,z)\mapsto(x,z-\eta z/h)`$ takes the undisturbed water to the water over the bed. The coefficients of the transformed problem depend analytically on $`m\in C^n`$ with values in $`C^{n-1}`$. So the transformed fields depend analytically on $`m`$ near $`m=0`$, first in $`H^1`$ and by the Schauder estimates up to the bed in $`C^{4,\sigma}`$ for $`|x|\le R`$, since $`n\ge5`$. On the bed, $`U_1=H_1\cosh k_0\eta`$ has no term of first order. The bed condition for $`w=u_1-U_1`$ is, at first order, $`\partial_zw=\nabla\eta\cdot\nabla H_1-k_0^2\eta H_1=\nabla\cdot(\eta\nabla H_1)`$ on $`z=-h`$, and $`\eta=m+O(m^3)`$.

(ii) Use the norm $`\|w\|^2=\int|\nabla w|^2+K\int_F|w|^2`$ over the water in $`|x|< R'`$. *Compactness of the values at the surface:* if $`B`$ is below $`z=-t`$, the water contains the layer $`-t< z< 0`$. If $`B`$ is a post, a function in the water can be continued from $`a< |x|< 2a`$ to $`|x|\le a`$, and the bound for this does not depend on $`a`$. So a sequence that is bounded in this norm, with $`a\to0`$, has a subsequence whose values on $`F`$ and on $`|x|=R'`$ converge in $`L^2`$.

*Uniform inverse.* Assume that there are $`a_i\to0`$, $`m_i\to m`$ and $`w_i`$ with $`\|w_i\|=1`$ and $`A_i(w_i,\cdot)\to0`$ in the dual norm. A subsequence converges weakly away from the axis to a function $`w`$ with a finite norm. A line has capacity zero in three dimensions. So $`w`$ is in $`H^1`$, functions that are zero near the axis are dense, and $`w`$ is a solution of the homogeneous problem without the body. By (i), $`w=0`$. So the values of $`w_i`$ on $`F`$ and $`|x|=R'`$ tend to zero in $`L^2`$, and $`A_i(w_i,w_i)\to0`$ gives $`\int|\nabla w_i|^2\to0`$, a contradiction. So for small $`a`$ the solution exists, is unique, and has a bound that does not depend on $`a`$, $`B`$ and $`m`$.

*Convergence.* Let $`u^0`$ be a standing field for the same bed without the body and $`w=u-u^0`$. For each $`\psi`$, $`A(w,\psi)=-\int_{\partial B}\psi\,\partial_nu^0`$. Let $`\zeta`$ be a function of $`|x|`$ that is 1 for $`|x|\le2a`$, 0 for $`|x|\ge\sqrt a`$, and logarithmic between, so $`\int|\nabla\zeta|^2dx\to0`$. $`\psi(1-\zeta)`$ is zero near $`B`$, so

```math
|A(w,\psi)|=\Big|\int\nabla u^0\cdot\nabla(\zeta\psi)-K\int_Fu^0\zeta\psi\Big|\le C\big(\|\zeta\|_{L^2}+\|\nabla\zeta\|_{L^2}\big)\|\psi\| .
```

(Where $`\nabla\zeta\ne0`$ the water has its full depth, and $`\|\psi\|`$ controls the mean square of $`\psi`$ there.) So $`\|w\|\to0`$ uniformly. The Schauder estimates in $`|x|\ge r_1/2`$ give the statement for $`V`$. The function $`p`$ for $`u^0`$ gives $`e=0`$, so $`e(\varphi)`$ contains only $`w`$, and (12) gives the statement for $`e`$. Continuity in $`m`$ follows from the uniform bound in the same way. $`\blacksquare`$

### 7.6 The wave at 90 degrees

For $`m=\mathcal L\Theta`$ let $`Q(m)=\int m\,\nabla\omega[m]\cdot\nabla\cos k_0x_2\,dx`$. This is the second-order amplitude of the wave at 90°.

**Lemma 9.** Let $`r_1>0`$. If $`R`$ is large enough, there are even functions $`\Theta_0,\Theta_1\in C_c^\infty(\mathcal A)`$ with $`Q(\mathcal L\Theta_0)< 0< Q(\mathcal L\Theta_1)`$.

*Proof.* Let $`\hat f(\xi)=\int f e^{-i\xi\cdot x}dx`$, $`M_0(\xi)=|\xi|^4-4k_0^2\xi_1^2`$, so that $`\hat m=M_0\hat\Theta`$, and

```math
D(s)=\frac{s-K\tanh sh}{s\,(K-s\tanh sh)} .
```

In undisturbed water, a flux $`\partial_zw=f`$ on $`z=-h`$ gives $`\hat w=D(|\xi|)\hat f`$ on $`z=-h`$. $`D`$ has a pole only at $`|\xi|=k_0`$. For $`f=\nabla\cdot(m\nabla H_1)`$ the pole disappears, because $`\hat f(\xi)`$ is a sum of multiples of $`\hat m(\xi\mp k_0e_1)`$ and $`M_0(\xi\mp k_0e_1)=(|\xi|^2-k_0^2)(|\xi|^2\mp4k_0\xi_1+3k_0^2)`$. So $`\hat\omega=D\hat f`$ is smooth. $`\hat m`$ is real and even in $`\xi_1`$ and $`\xi_2`$. With Parseval's formula and these symmetries,

```math
Q(m)=-\frac{k_0^2}{4\pi^2}\int W(\xi)\,\hat\Theta(\xi)\,\hat\Theta(\xi+d)\,d\xi,\qquad W(\xi)=D(|\xi+k_0e_1|)\,(\xi_1+k_0)\,\xi_2\,M_0(\xi)\,M_0(\xi+d),\qquad\mathrm{(16)}
```

with $`d=k_0(e_1-e_2)`$. $`W`$ is continuous and has at most polynomial growth.

Let $`\chi\ne0`$ be a smooth radial function with support in $`\frac12< |x|< 1`$. Take $`q=(q_1,q_2)`$ with $`q_1>k_0`$, $`q_2>2k_0`$, and $`q'=q+d`$, and let

```math
\Theta_\pm(x)=\chi(x/R)\,\big(\cos q_1x_1\cos q_2x_2\pm\cos q_1'x_1\cos q_2'x_2\big).
```

For $`R>2r_1`$ the support is in $`\mathcal A`$. $`\hat\Theta_\pm`$ is concentrated near the eight points $`(\pm q_1,\pm q_2)`$, $`(\pm q_1',\pm q_2')`$ in discs with a radius of order $`1/R`$. Two of these points $`a,b`$ have the difference $`b-a=d`$ only for $`(a,b)=(q,q')`$ and $`(a,b)=(-q',-q)`$. All other products in (16) tend to zero faster than each power of $`1/R`$. So for $`R\to\infty`$

```math
\frac{Q(\mathcal L\Theta_\pm)}{R^2}\to\mp\frac{k_0^2}{64\pi^2}\int\hat\chi^2d\xi\;\,M_0(q)M_0(q')\Big[D(|q+k_0e_1|)(q_1+k_0)q_2+D(|q-k_0e_2|)\,q_1(q_2-k_0)\Big].
```

For $`s>k_0`$, $`D(s)< 0`$, because $`K< k_0`$ and $`s\tanh sh>K`$. So the bracket is negative. For almost all $`q`$, $`M_0(q)M_0(q')\ne0`$. So $`Q(\mathcal L\Theta_+)`$ and $`Q(\mathcal L\Theta_-)`$ have opposite signs for large $`R`$. $`\blacksquare`$

### 7.7 End of the proof of Theorem 5

Take $`R`$, $`\Theta_0`$, $`\Theta_1`$ from Lemma 9. Let $`m_t=(1-t)\mathcal L\Theta_0+t\mathcal L\Theta_1`$ for $`0\le t\le1`$. $`Q(\mathcal L\Theta_0)`$ and $`Q(\mathcal L\Theta_1)`$ have opposite signs, so the two functions are linearly independent and $`m_t\ne0`$. Let $`\varepsilon>0`$ be small, and

```math
X=C_2\varepsilon^2\mathcal K\times[0,1],\qquad m=\varepsilon m_t+\kappa\quad\text{for }(\kappa,t)\in X .
```

$`X`$ is convex and compact in $`C^n\times\mathbb R`$. The constant $`C_2`$ is chosen below. After $`\varepsilon`$, choose $`a_0`$ so small that $`|e(\varphi)|\le\varepsilon^3N(\varphi)`$ and that the influence of the body on $`V`$ is at most $`\varepsilon^3`$, for all these $`m`$ (Lemma 8(ii)). The proof of Lemma 8 does not use the symmetry of the waves, and (12) is valid for each entire solution. So we can choose $`a_0`$ such that the same bounds are valid for the incident plane waves from all directions. So $`\|V-V_0\|_{C^{4,\sigma}}\le C\varepsilon`$, where $`C`$ does not depend on $`C_2`$ if $`C_2\varepsilon\le1`$.

*Correction of all directions except one.* For $`(\kappa,t)\in X`$ let

```math
\ell(\varphi)=-\varepsilon\int m_t\,D_V\varphi\,dx-e(\varphi)=-\varepsilon\int m_t\,(D_V-D_{V_0})\varphi\,dx-e(\varphi).
```

The two forms are equal by (10). The support of $`m_t`$ is in a fixed compact subset of $`\mathcal A`$. So $`|\ell(\varphi)|\le C_1\varepsilon^2N(\varphi)`$, and $`C_1`$ does not depend on $`C_2`$. Let $`C_2=C_3C_1`$. By Lemma 7 there are $`\kappa'\in C_2\varepsilon^2\mathcal K`$ and $`|\lambda|\le C_2\varepsilon^2`$ with

```math
\int\kappa'\,D_V\varphi\,dx+\lambda\,e_*(\varphi)=\ell(\varphi)\quad\text{for all }\varphi\in\Phi .\qquad\mathrm{(17)}
```

*Correction of the last direction.* Let $`\Pi(\kappa,t)=\int m\,D_Vc\,dx+e(c)`$ with $`c=(\cos k_0x_2,0)`$. Since $`\nabla H_1\cdot\nabla\cos k_0x_2=0`$ and $`v_1=H_1+\varepsilon\,\omega[m_t]+O(\varepsilon^2)`$ in $`C^1`$,

```math
\Pi(\kappa,t)=\varepsilon^2\big(Q(m_t)+O(\varepsilon)\big)
```

uniformly in $`X`$. For small $`\varepsilon`$, $`\Pi< 0`$ for $`t=0`$ and $`\Pi>0`$ for $`t=1`$. Let $`t'=\min(1,\max(0,\,t-\Pi(\kappa,t)))`$.

*Fixed point.* Let $`\Psi(\kappa,t)`$ be the set of all $`(\kappa',t')`$ for which (17) is true with a number $`|\lambda|\le C_2\varepsilon^2`$. This set is convex and not empty. $`V`$, $`e`$ and $`\Pi`$ are continuous in $`(\kappa,t)`$, so the graph of $`\Psi`$ is closed. By the fixed-point theorem of Kakutani, Fan and Glicksberg there is a point with $`(\kappa,t)\in\Psi(\kappa,t)`$. For it, (17) with $`\kappa'=\kappa`$ is

```math
\int m\,D_V\varphi\,dx+e(\varphi)=-\lambda\,e_*(\varphi)\quad\text{for all }\varphi\in\Phi .\qquad\mathrm{(18)}
```

If $`t=0`$, then $`\Pi< 0`$ and $`t'>0`$, which is not possible for a fixed point. If $`t=1`$, then $`\Pi>0`$ and $`t'< 1`$, which is also not possible. So $`0< t< 1`$ and $`t=t-\Pi`$. This gives $`\Pi=0`$. With $`\varphi=c`$ in (18), $`0=\Pi=-\lambda\cos k_0x_{*2}`$, so $`\lambda=0`$. Now (18) is the condition (9), and the structure is transparent to $`e^{\pm ik_0x_1}Z`$. Since $`m=\varepsilon m_t+O(\varepsilon^2)`$ and $`m_t\ne0`$, the bed is not flat. Its height is $`O(\varepsilon)`$.

*Finite number of directions.* Let $`\alpha`$, $`\alpha'`$ be unit vectors. If the structure is transparent to $`e^{ik_0\alpha\cdot x}Z`$, then the scattered field has no propagating part outside, so it is also the standing field. Then (8) with $`\varphi=e^{-ik_0\alpha'\cdot x}`$ and Lemma 8 (which is valid for each incident plane wave) give $`\varepsilon\,(\alpha\cdot\alpha')\,\hat m_t(k_0(\alpha'-\alpha))=O(\varepsilon^2)`$, uniformly in $`\alpha,\alpha'`$, where $`\hat m_t`$ is the Fourier transform. $`\hat m_t`$ is analytic and not zero, and the vectors $`k_0(\alpha'-\alpha)`$ fill a disc. So for small $`\varepsilon`$ (uniformly in $`t`$, since $`[0,1]`$ is compact; $`\varepsilon`$ is chosen before $`a_0`$) this is not true for all $`\alpha`$. As in the proof of Theorem 2, the structure is transparent to at most a finite number of directions. $`\blacksquare`$

*Remarks.* (i) The proof is not constructive in the last step, but the iteration in section 8 finds such beds. (ii) Theorem 5 does not contradict Theorem 1. The integral of $`m_t=\mathcal L((1-t)\Theta_0+t\Theta_1)`$ is zero. So the bed is raised at some places and dug at others, and Theorem 1 has no bound for such structures. (iii) The body in (b) is thin. The theorem does not say that a given large body can be hidden.

## 8. Numerical examples

The scripts use two independent methods for rings (mode matching; finite elements), two for the circle (Ursell's multipoles; a boundary integral equation) and two for beds without symmetry. The numbers are examples. The proofs do not use them. Full output: `verification.txt`.

- *Shoal*, $`h=1`$, $`R=1`$, $`K=2`$: transparent to the modes $`n=0,1,2`$ at the depths $`t=0.08726,\ 0.06717,\ 0.06520`$. Both sides of (4) agree to about $`10^{-5}`$, and each case has one negative direction.
- *Raised disc and dug ring*: transparent to the mode $`n=1`$ with no negative direction. So the bound (5) is not valid if fluid is added and removed, and Theorem 2 is necessary for this class.
- *Circular pit* (dug disc): the first radius with transparency to the mode $`n`$ is above $`j_{n,1}/k_0`$ in all 12 examples in which such a radius was found, as Theorem 1(c) says (in 3 more examples there was none in the range of the search). The distance between consecutive transparent radii agrees with $`\pi/(k_0-k_t)`$, as in the proof of Theorem 3(a). For a pit of depth 300 in water of depth 1 with $`K=0.01`$ it is 9% ($`n=1`$) and 6% ($`n=2`$) above.
- *Ring moat* ($`h=1`$, $`k_0h=0.01`$, moat depth 400): transparent to the mode $`n=1`$ with a dug area of 0.35 $`\lambda^2`$, but 1.24 $`\lambda^2`$ with the hole filled. So the hole must be counted in Theorem 1(c).
- *Circle*, unit $`s=1`$: $`T=1`$ and $`R=0`$ to about $`10^{-14}`$ at $`a=0.99446`$ ($`K=1`$), $`0.98649`$ ($`K=2`$), $`0.98083`$ and $`0.99807`$ ($`K=4`$), $`0.97980`$ and $`0.99620`$ ($`K=8`$). The phase of $`T`$ grows as $`\sqrt{2Ks-1/4}\,\ln(1/\text{gap})`$, as the threshold $`Ks=1/8`$ suggests.
- *Ring structures*, 150 random examples: from some mode on, the phase has the sign of the outer edge and is not zero.
- *Optimised ring cloaks* of a vertical cylinder: 1, 2, 4, 6 rings scatter 0.40, 0.23, 0.0016, 0.0005 of the scattering of the cylinder.

*Invisible from one direction* (Theorem 5), $`h=1`$, $`k_0=1`$. The beds are stored in `beds.npz` as values on a grid, and the bed is the trigonometric interpolation of these values. The first solver expands the field over the uneven bed from the level of the flat bed and uses standing waves. The iteration of section 7 (solve (17) with the last field, repeat, and choose $`t`$ such that $`\Pi=0`$) reduces the scattered wave to about $`10^{-14}`$. A second solver treats the water as a volume on a mapped domain and uses outgoing complex waves. It gives the amplitudes (largest value over all outgoing directions):

| Structure | Bed height | From 0° and 180° | From 45° | From 90° |
|---|---|---|---|---|
| Bed only, radius 6 | $`-0.033`$ to $`0.030`$ | $`2\cdot10^{-9}`$ | 0.058 | 0.145 |
| Post of radius 0.1 and bed, radius 10 | $`-0.112`$ to $`0.110`$ | $`6\cdot10^{-7}`$ | 0.37 | 1.05 |

The post alone gives 0.094. The small values that remain decrease when the grid is refined (for the post $`1.5\cdot10^{-5}`$, $`3.6\cdot10^{-6}`$, $`4\cdot10^{-7}`$ for wave 0° with 160, 208 and 288 points in each direction), so they are errors of the grid. If all heights of the first bed are multiplied by 1.01, the value for 0° increases to $`4\cdot10^{-5}`$. So the zero is a property of this special shape and not of low beds in general. Two more programs, which were written separately and are not included here, gave the same values for 45° and 90°, and less than $`10^{-11}`$ for 0° and 180° for the first bed on their finest grids. From other directions the bed increases the scattering of the post.

## 9. What is not proved

- Theorem 5 is for water of finite depth, because it uses the seabed. For infinitely deep water, invisibility of a three-dimensional structure to one plane wave stays open.
- Theorem 5(b) hides a thin body. The proof gives no number for its largest size. It stays open if each given large body can be hidden from one direction. In the numerical examples, a post with a radius of 0.15 water depths is hidden with bed heights up to 0.17 water depths.
- Theorem 5 gives invisibility at one frequency. The bed is of class $`C^n`$ for any chosen $`n`$. It is not proved that the bed can be analytic or $`C^\infty`$.
- Theorem 2 does not exclude outer edges that add and remove fluid at each point if the removed fluid does not dominate. Examples are a body above a trench that is deeper than the body is thick, along the whole edge, and an infinite number of changes of sign. The exactly balanced case (4b) is excluded at the end of section 5. Also not excluded is an outer edge that is only a tunnel below an intact bed. More of these edges are excluded in the separate file `OPEN_CASES.md`, which also lists the edges for which it is not known if a perfect cloak exists.
- Theorem 4 is for deep water and one frequency at a time. In water of finite depth, $`\mathcal R=0`$ at all frequencies is not valid for the circle (Davis and Hood 1976; only the abstract was read).
- The theorems do not say how small the scattering can become. Very small values are possible, and the optimised designs in the literature do not contradict the theorems.
- The structures are rigid and fixed and have volume. Floating bodies that move, flexible or porous bodies, and devices with power are not in the model. Thin plates are not in the model either: a vertical plate in the plane $`y=0`$ is transparent to all waves that are even in $`y`$, so Theorem 1 is false for plates.
- The theory is linear, without viscosity and current. For the circle the invisible cases have a very small gap to the surface, where linear theory is a poor model of real water.

## 10. References

- M. McIver, Q. J. Mech. Appl. Math. 67, 631 (2014), doi:10.1093/qjmam/hbu021.
- R. Porter, J. N. Newman, J. Fluid Mech. 750, 124 (2014), doi:10.1017/jfm.2014.254.
- J. N. Newman, Eur. J. Mech. B/Fluids 47, 145 (2014), doi:10.1016/j.euromechflu.2013.11.005.
- F. John, Comm. Pure Appl. Math. 3, 45 (1950), doi:10.1002/cpa.3160030106.
- A. M. J. Davis, M. J. Hood, SIAM J. Appl. Math. 31, 16 (1976), doi:10.1137/0131002: a submerged horizontal cylinder.
- D. V. Evans, M. McIver, R. Porter, 29th Int. Workshop on Water Waves and Floating Bodies (2014): numerical examples in two dimensions with $`T=1`$ for a raised step and a plate.
- A.-S. Bonnet-Ben Dhia, S. A. Nazarov, J. Taskinen, Wave Motion (2015), doi:10.1016/j.wavemoti.2015.03.008: proof of $`T=1`$ in two dimensions for some small beds that are raised and dug. So exact invisibility in two dimensions was known.
- Source of the method of sections 4 and 5 (finite number of negative directions, localized waves): B. Harrach, V. Pohjola, M. Salo (2019), arXiv:1901.08495; R. Griesmaier, B. Harrach (2018), arXiv:1802.06264; T. Arens, R. Griesmaier, R. Zhang, Inverse Problems (2023), doi:10.1088/1361-6420/acd4e0. These papers identify acoustic objects from measured data. They do not treat water waves or cloaks.
- C. M. Linton, J. Fluid Mech. 670, 504 (2011), doi:10.1017/S0022112010005471: phase of a submerged circle, used as a check.
- E. Mehlum, Appl. Ocean Res. 2, 171 (1980), doi:10.1016/0141-1187(80)90015-2: a submerged circle only shifts the phase; use in wave lenses. S. Murashige, T. Kinoshita, J. Soc. Naval Arch. Japan 168, 183 (1990): design of wave lenses with a phase shift of 360° or more. The full text of Mehlum's paper was not available. An earlier statement of $`T=1`$ for a circle was not found, but cannot be excluded.
- Exact invisibility to one incident wave for other wave equations: B. Vial, Y. Liu, S. A. R. Horsley, T. G. Philbin, Y. Hao, Phys. Rev. B 94, 245119 (2016), doi:10.1103/PhysRevB.94.245119 (media with a variable permittivity and permeability in two dimensions); E. Hurwitz, G. Gbur, Phys. Rev. A 93, 041803 (2016), doi:10.1103/PhysRevA.93.041803 (localized media with gain and loss). There the material can be chosen at each point from the desired field. A seabed has only one free function of $`x`$.
- A.-S. Bonnet-Ben Dhia, L. Chesnel, S. A. Nazarov, Inverse Problems 31, 045006 (2015), doi:10.1088/0266-5611/31/4/045006: acoustic media that are invisible for a finite set of incident and outgoing directions, with a fixed-point method. Theorem 5 is for all outgoing directions.
- I. L. Glicksberg, Proc. Amer. Math. Soc. 3, 170 (1952), doi:10.1090/S0002-9939-1952-0046638-5: the fixed-point theorem of section 7.
- N. Kuznetsov, V. Maz'ya, B. Vainberg, *Linear Water Waves*, Cambridge University Press (2002): the method of vector fields for uniqueness.
- W. R. Dean, Proc. Camb. Phil. Soc. 44, 483 (1948), doi:10.1017/S0305004100024506. F. Ursell, Proc. Camb. Phil. Soc. 46, 141 and 153 (1950), doi:10.1017/S0305004100025561 and doi:10.1017/S0305004100025573.
