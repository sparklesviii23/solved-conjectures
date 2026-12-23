# Can a structure in the sea be invisible to surface waves?

Statements, proofs and limits. `README.md` has the short version, and `paper.pdf` is an introduction with the same proofs.

## 1. The question

A fixed body in the sea scatters surface waves. A *perfect cloak* is a structure around the body, made of other fixed bodies or of a changed seabed, such that no scattered wave goes to infinity. Porter and Newman (2014) and Newman (2014) found designs by optimisation that scatter only a very small part of the energy, down to about $`10^{-9}`$ to $`10^{-10}`$ in their units. The first paper says that this is strong evidence that perfect cloaks exist. The second speaks of tentative evidence and names a proof for or against as a goal. McIver (2014) proved that a perfect cloak is not possible for structures with the John condition, and states that the general question remains open. This text gives the following answer.

- No structure with an ordinary outer edge is invisible from all directions (Theorem 2). This includes the cloaks made of an annular seabed and of rings of cylinders. The published numbers agree with this, because they are small and not zero. The conclusion that they show perfect cloaks for all directions does not. For an axisymmetric design, one direction is the same as all directions. For a ring of separate cylinders, one single direction stays open.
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

where $`N_b< \infty`$ is the largest dimension of a space of incident waves on which $`b\le0`$. If no body touches the surface, $`N_b=0`$. In particular, a fully submerged structure is invisible from at most $`N(K)`$ directions.

(b) Let the structure be fully submerged, only remove fluid, and be below the level $`z=-t`$, $`0< t\le h`$. Then $`\dim\mathcal T`$ is at most the number of Neumann eigenvalues of $`-\Delta`$ in $`\hat P`$ below $`k_t^2`$, where $`k_t\tanh k_tt=K`$ (for $`\hat P`$ with a Lipschitz boundary).

(c) Let the structure only add fluid ($`D_+=\emptyset`$, dug bed). Then $`\dim\mathcal T`$ is at most the number of Dirichlet eigenvalues of $`-\Delta`$ in $`\hat P`$ below $`k_0^2`$ (on the functions in $`H^1(\mathbb R^d)`$ that are zero in $`E`$). In particular, for $`d=2`$ a dug bed with the area $`|\hat P|\le\pi j_{0,1}^2/k_0^2=0.460\,\lambda^2`$ ($`\lambda=2\pi/k_0`$ is the wavelength), and for $`d=1`$ a dug bed with the full width $`\le\lambda/2`$ from the first to the last dug point, is not transparent to any wave. The depth has no influence on this.

*Proof of (a).* Choose $`w`$ as a linear function of $`U\in\mathcal T`$. Let $`\mathcal T_1`$ be a subspace of $`\mathcal T`$ of finite dimension $`m`$. The form $`b`$ on $`\mathcal T_1`$ is positive definite on a subspace of dimension at least $`m-N_b`$. There $`a(w)=-b(U)<0`$ for $`U\ne0`$. So $`U\mapsto w`$ is injective on this subspace, $`a`$ is negative definite on the image, and $`m-N_b\le N(K)`$. If $`F_b=\emptyset`$, then $`b(U)=\int_{D_+}|\nabla U|^2>0`$ for $`U\neq0`$, since $`U`$ is analytic and not constant. In general, let $`\mathcal N`$ be the neighbourhood of $`\overline{F_b}`$ in which $`D_+`$ is a Lipschitz set. The trace inequality $`K\int_{F_b}|U|^2\le\frac12\int_{D_+\cap\mathcal N}|\nabla U|^2+C\int_{D_+\cap\mathcal N}|U|^2`$ and the compact embedding of $`H^1(D_+\cap\mathcal N)`$ in $`L^2`$ give

```math
b(U)\ge\tfrac14\int_{D_+}|\nabla U|^2\quad\text{if }U\text{ satisfies a finite number of linear conditions.}\qquad\mathrm{(4a)}
```

So $`N_b< \infty`$. Plane waves from different directions are linearly independent.

*Proof of (b).* $`\Omega`$ contains the strip $`-t< z<0`$. By Lemma 2, $`a(w)\ge\int_{\hat P\times(-t,0)}|\nabla w|^2-K\int_{\hat P}|w|^2dx`$. Expand $`w`$ in the eigenfunctions $`\cosh k_t(z+t)`$, $`\cos k_m(z+t)`$ of the depth $`t`$. They are orthogonal, also for the form $`\int|w_z|^2-K|w(x,0)|^2`$, and only the first one has a negative value, $`-k_t^2`$. So a space on which $`a`$ is negative definite has at most the dimension that is stated.

*Proof of (c).* Here $`\int_\Gamma\bar v\,\partial_nU\,dS=\int_{D_-}\nabla\bar v\cdot\nabla U`$ for $`v=u,w`$ (section 3). So (3) is $`\int_{D_-}\nabla\bar u\cdot\nabla U=0`$, and the first equation in the proof of (4) is $`a(w)=-\int_{D_-}\nabla\bar w\cdot\nabla U`$. Let $`a_S`$ be the form (2) for the undisturbed water $`S`$. Then $`a(w)=a_S(w)+\int_{D_-}|\nabla w|^2`$, and with $`u=U+w`$ the sum gives

```math
a_S(w)=-\int_{D_-}|\nabla u|^2 .
```

The right side is negative for $`U\ne0`$. If it is zero, $`u`$ is constant in $`D_-`$ and by unique continuation in $`\Omega`$. Then $`\partial_zu=Ku`$ gives $`u=0`$ and $`w=-U`$, but $`w_0=0`$ in $`E`$, so $`U=0`$. So $`U\mapsto w|_S`$ is injective on $`\mathcal T`$ and $`a_S`$ is negative definite on the image. Expand $`w`$ in the vertical eigenfunctions of $`S`$: $`a_S(w)`$ is a positive multiple of $`\int|\nabla w_0|^2-k_0^2|w_0|^2dx`$ plus a part that is not negative. $`w_0`$ is zero in $`E`$. So the dimension is at most the number of Dirichlet eigenvalues of $`\hat P`$ below $`k_0^2`$. The Faber-Krahn inequality gives the last statement. $`\blacksquare`$

*Remarks.* The area in (c) is $`|\hat P|`$ and not the dug area. A narrow and deep ring moat can have a small dug area and be transparent to the waves of one angular mode (section 7). (0) The number $`N_b`$ is necessary. A vertical circular cylinder of radius $`a_0`$ from the surface to the bed is transparent to $`H=J_n(k_0r)e^{in\theta}`$ if $`J_n'(k_0a_0)=0`$, with $`w=0`$. For one plane wave and structures with the John condition, McIver's result (no transparency) is stronger than (5). (i) If $`u`$ belongs to the direction $`\theta`$, then $`\bar u`$ belongs to the opposite direction. So the invisible directions come in opposite pairs. (ii) A structure with $`m`$-fold rotational symmetry that is invisible from one direction is invisible from $`m`$ directions. So for a structure that only removes fluid, $`N(K)+N_b\ge m`$ is necessary. (iii) The bound (c) is not far from the truth: in the numerical examples a very deep circular pit in shallow water is transparent to the modes $`n=1,2`$ for $`k_0R`$ only 6% to 9% above the zero $`j_{n,1}`$ of $`J_n`$ (section 7).

## 5. No perfect cloak

An *opening* is an open set $`M\subset\mathbb R^2`$ such that $`M\times(-h-\eta,-h+\eta)\subset\Omega`$ for an $`\eta>0`$. A point $`x_0`$ of the outer edge $`\partial E`$ is *one-signed* if there is a ball $`B=B_\rho(x_0)`$ with one of these properties:

1. $`D_-`$ has no part over $`B`$, and $`D_+`$ has (*only removed fluid*).
2. $`D_+`$ has no part over $`B`$, and $`B`$ contains an opening (*only added fluid*).

"Over $`B`$" means in $`B\times\mathbb R`$.

**Theorem 2.** Let $`d=2`$ and let the outer edge have a one-signed point. Then the structure is not transparent to all plane waves. It is transparent to plane waves from at most a finite number of directions.

So a perfect cloak would have to add and remove fluid at *each* point of its outer edge, at each scale (or have an outer edge that is only a tunnel below an intact bed). Each structure for which the outer edge has an ordinary part (a raised bed, a dug bed, a body over a flat bed) is excluded, for all shapes and combinations inside. The bed can be smooth at the edge.

**Corollary.** (a) An axisymmetric structure with a one-signed outer edge is not transparent to any plane wave. (b) Take a family of structures with parameters in a compact set (for example seabeds with a fixed finite number of bounded shape parameters). Let near members be related by bi-Lipschitz maps that act in a bounded region and tend to the identity, and let each member have a one-signed point. If no member supports trapped waves, the scattering cross-section, averaged over the directions, has a positive minimum on the family.

*Proof of Theorem 2.* Assume first that $`\mathcal T`$ contains all plane waves, so it contains all finite sums of them.

*Test waves.* Let $`Q_2`$ be the union of $`P\setminus B`$ and of the bounded components of $`\mathbb R^2\setminus(P\setminus B)`$. $`B\cup E`$ is connected and does not meet $`P\setminus B`$, so $`B\cap Q_2=\emptyset`$. Let $`Q_1\subset B`$ be a small closed disc with centre $`x_1`$ that is contained in an opening (case 2), or such that $`D_+`$ has a part over it (case 1). Then $`\mathbb R^2\setminus(Q_1\cup Q_2)`$ is connected. Let $`\mathcal G`$ be the space of functions that are $`\sum_{m< M}c_mJ_m(k_0|x-x_1|)e^{im\theta}`$ near $`Q_1`$ and 0 near $`Q_2`$. Its dimension is $`M`$. By Runge's theorem for the Helmholtz equation, for each $`\varepsilon>0`$ there is a linear map $`G\mapsto H`$ from $`\mathcal G`$ to the finite sums of plane waves with $`\|H-G\|_{C^1(Q_1\cup Q_2)}\le\varepsilon\|G\|`$. Let $`U=HZ`$ and let $`w`$ depend linearly on $`U`$. In the following $`c`$, $`C`$ do not depend on $`\varepsilon`$; $`c`$ can depend on $`M`$.

*Case 1: over $`B`$ the structure only removes fluid.* Then $`D_-`$ is over $`Q_2`$, and (4) gives

```math
a(w)\le-b(U)+C\varepsilon^2\|G\|^2 .
```

By (4a) there is a finite number $`N_1`$, independent of $`M`$ and $`\varepsilon`$, such that $`b(U)\ge\frac14\int_{D_+}|\nabla U|^2`$ if $`U`$ satisfies $`N_1`$ linear conditions. By Lemma 3, $`a(w)\ge0`$ if $`w`$ satisfies a finite number $`N'`$ of linear conditions. Let $`M>N_1+N'`$. Then there is a $`G\ne0`$ for which all conditions are satisfied. The gradient of $`GZ`$ is not zero on an open set, so

```math
0\le a(w)\le-\tfrac14\int_{D_+\cap(Q_1\times\mathbb R)}|\nabla U|^2+C\varepsilon^2\|G\|^2\le-(c-C\varepsilon)\|G\|^2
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

*Remarks.* (i) In the shoal case the trapped waves are a possibility that the proof does not exclude. In the numerical examples (section 7) they do not occur: the phase shift passes the value $`\pi`$ with a non-zero and finite rate. For $`Ks\le1/8`$ nothing is claimed; in the numerical examples the phase of the circle then stays small. (ii) Theorem 4 does not contradict Theorem 2. In two dimensions $`\mathcal T`$ has at most two dimensions. (iii) By Theorem 1, an invisible circle must have $`N(K)\ge2`$.

## 7. Numerical examples

The scripts use two independent methods for rings (mode matching; finite elements) and two for the circle (Ursell's multipoles; a boundary integral equation). The numbers are examples. The proofs do not use them. Full output: `verification.txt`.

- *Shoal*, $`h=1`$, $`R=1`$, $`K=2`$: transparent to the modes $`n=0,1,2`$ at the depths $`t=0.08726,\ 0.06717,\ 0.06520`$. Both sides of (4) agree to about $`10^{-5}`$, and each case has one negative direction.
- *Raised disc and dug ring*: transparent to the mode $`n=1`$ with no negative direction. So the bound (5) is not valid if fluid is added and removed, and Theorem 2 is necessary for this class.
- *Circular pit* (dug disc): the first radius with transparency to the mode $`n`$ is above $`j_{n,1}/k_0`$ in all 12 examples in which such a radius was found, as Theorem 1(c) says (in 3 more examples there was none in the range of the search). The distance between consecutive transparent radii agrees with $`\pi/(k_0-k_t)`$, as in the proof of Theorem 3(a). For a pit of depth 300 in water of depth 1 with $`K=0.01`$ it is 9% ($`n=1`$) and 6% ($`n=2`$) above.
- *Ring moat* ($`h=1`$, $`k_0h=0.01`$, moat depth 400): transparent to the mode $`n=1`$ with a dug area of 0.35 $`\lambda^2`$, but 1.24 $`\lambda^2`$ with the hole filled. So the hole must be counted in Theorem 1(c).
- *Circle*, unit $`s=1`$: $`T=1`$ and $`R=0`$ to about $`10^{-14}`$ at $`a=0.99446`$ ($`K=1`$), $`0.98649`$ ($`K=2`$), $`0.98083`$ and $`0.99807`$ ($`K=4`$), $`0.97980`$ and $`0.99620`$ ($`K=8`$). The phase of $`T`$ grows as $`\sqrt{2Ks-1/4}\,\ln(1/\text{gap})`$, as the threshold $`Ks=1/8`$ suggests.
- *Ring structures*, 150 random examples: from some mode on, the phase has the sign of the outer edge and is not zero.
- *Optimised ring cloaks* of a vertical cylinder: 1, 2, 4, 6 rings scatter 0.40, 0.23, 0.0016, 0.0005 of the scattering of the cylinder.

## 8. What is not proved

- It stays open if a three-dimensional structure can be exactly invisible to *one single plane wave*. The opposite direction is then invisible too. So Theorem 1 gives necessary conditions: $`N(K)+N_b\ge2`$ for a structure that only removes fluid, and two Dirichlet eigenvalues of $`\hat P`$ below $`k_0^2`$ for a dug bed. For mixed structures there is no such condition here.
- Outer edges that add and remove fluid at each point are not excluded (for example a body exactly over a trench along the whole edge, or an infinite number of changes of sign). Also not excluded is an outer edge that is only a tunnel below an intact bed.
- Theorem 4 is for deep water and one frequency at a time. In water of finite depth, $`\mathcal R=0`$ at all frequencies is not valid for the circle (Davis and Hood 1976; only the abstract was read).
- The theorems do not say how small the scattering can become. Very small values are possible, and the optimised designs in the literature do not contradict the theorems.
- The structures are rigid and fixed and have volume. Floating bodies that move, flexible or porous bodies, and devices with power are not in the model. Thin plates are not in the model either: a vertical plate in the plane $`y=0`$ is transparent to all waves that are even in $`y`$, so Theorem 1 is false for plates.
- The theory is linear, without viscosity and current. For the circle the invisible cases have a very small gap to the surface, where linear theory is a poor model of real water.

## 9. References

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
- N. Kuznetsov, V. Maz'ya, B. Vainberg, *Linear Water Waves*, Cambridge University Press (2002): the method of vector fields for uniqueness.
- W. R. Dean, Proc. Camb. Phil. Soc. 44, 483 (1948), doi:10.1017/S0305004100024506. F. Ursell, Proc. Camb. Phil. Soc. 46, 141 and 153 (1950), doi:10.1017/S0305004100025561 and doi:10.1017/S0305004100025573.
