# Statements and proofs

## 1. Setting

Units: $`G=c=1`$. A *universe* is a connected smooth solution of the Einstein equations with a cosmological constant $`\Lambda\ge0`$ and dust,

```math
G_{ab}+\Lambda g_{ab}=8\pi\rho\,u_au_b,\qquad \rho>0 .\qquad\mathrm{(1)}
```

It is given by its initial data on a three-dimensional surface $`\Sigma`$: a Riemannian metric $`g`$ and a symmetric tensor $`k`$ (the second fundamental form). Let $`\tau=\mathrm{tr}\,k`$ and

```math
\mu=\tfrac12\bigl(R(g)+\tau^2-|k|^2\bigr)-\Lambda,\qquad J=\mathrm{div}\,k-d\tau .\qquad\mathrm{(2)}
```

Data are *admissible* if $`\mu>|J|`$ at each point. Admissible data are exactly the data of a dust with $`\rho>0`$: the constraint equations are $`\mu=8\pi\rho\gamma^2`$ and $`|J|=8\pi\rho\gamma^2|v|`$, so $`v=J/\mu`$ (up to the sign convention) and $`8\pi\rho=\mu-|J|^2/\mu`$. Thus the only condition is an open inequality.

Three standard facts are used. (F1) Admissible data have a unique maximal globally hyperbolic development $`M`$ (Choquet-Bruhat and Geroch 1969; for dust see Friedrich and Rendall 2000). (F2) If two data sets agree on an open set $`U`$, the domain of dependence $`D(U)`$ in one development is isometric to a part of the other development. (F3) On compact sets the solution depends continuously on the data (Cauchy stability). All developments in this paper are maximal, globally hyperbolic and obey (1). No points are removed from them.

*Observers.* Let $`q`$ be an event in the future of $`\Sigma`$. The observer at $`q`$ is *bounded* if there is a compact set $`K\subset\Sigma`$, $`K\ne\Sigma`$, such that $`J^-(q)\cap J^+(\Sigma)\subset D^+(\mathrm{int}\,K)`$. This says that the observer has not seen all of $`\Sigma`$. If $`\Sigma`$ is not compact, each event is bounded. An observer with an infinite life (a curve $`\gamma`$) is bounded if the same is true with one $`K`$ for all points of $`\gamma`$.

## 2. The neck

**Theorem 1.** Let $`(\Sigma,g,k)`$ be admissible, $`p\in\Sigma`$, $`W`$ a neighbourhood of $`p`$, and $`c>0`$. For all sufficiently small $`m>0`$ there are admissible data on $`\Sigma\setminus\{\text{a ball}\}`$ that are equal to $`(g,k)`$ outside $`W`$, and near the new boundary sphere are

```math
g=\frac{df^2}{F(f)}+f^2d\Omega^2,\quad k=0,\qquad F(f)=1-\frac{2m}f-2cf^2-\frac{\Lambda f^2}3,\qquad f\ge f_0,\qquad\mathrm{(3)}
```

where $`f_0`$ is the smallest root of $`F`$ (about $`2m`$).

*Proof.* **Step 1 ($`k=0`$ and a flat metric near $`p`$).** Use normal coordinates at $`p`$, $`s=|x|`$, on a ball $`s\le r_0`$ in $`W`$ where $`\mu-|J|\ge2\delta>0`$. For $`r\ll r_0`$ let $`\psi=1`$ for $`s\le r`$, $`\psi=0`$ for $`s\ge2r`$, and $`g_r=\psi\,\delta_{ij}+(1-\psi)g`$, $`k_r=(1-\psi)k`$. Since $`g-\delta_{ij}=O(s^2)`$, the scalar curvature of $`g_r`$ is bounded independently of $`r`$, and $`|\nabla k_r|\le C/r`$. Let

```math
u=1+B\,r^{3/2}\chi(s)\,v,\qquad v=(s^2+r^2)^{-1/4},
```

with $`\chi=1`$ for $`s\le r_0/2`$ and $`\chi=0`$ near $`s=r_0`$. The new data are $`\hat g=u^4g_r`$, $`\hat k=k_r`$. Then $`\hat J=u^{-4}\bigl[J+2u^{-1}(k_r(\nabla u,\cdot)+\tau\,du)\bigr]`$, so this change costs at most $`C(|u-1|+|\nabla u|)`$. A direct calculation gives

```math
-\Delta_{\rm flat}v=\tfrac14(s^2+6r^2)(s^2+r^2)^{-9/4}\ \ge\ \tfrac14(s^2+r^2)^{-5/4},\qquad|\nabla v|\le\tfrac12(s^2+r^2)^{-3/4}.\qquad\mathrm{(4)}
```

For $`r_0`$ small the same is true for $`g_r`$ with $`\frac18`$ in place of $`\frac14`$. The scalar curvature is $`\hat R=u^{-5}(-8\Delta u+R(g_r)u)`$. There are three zones. The constants are chosen in the order $`r_0`$, $`B`$, $`r`$.

- $`s\le2r`$: $`-8\Delta u\ge c_1B/r`$ with a fixed $`c_1>0`$. All losses are at most $`C/r+CB+C`$ with $`C`$ independent of $`B`$ and $`r`$. Choose $`B`$ large, then $`r`$ small. Then $`\hat\mu-|\hat J|\ge C'/r`$.
- $`2r\le s\le r_0/2`$: here $`g_r=g`$, $`k_r=k`$. The gain is at least $`\frac14Br^{3/2}(s^2+r^2)^{-5/4}`$. The loss is at most $`C(|u-1|+|\nabla u|)\le C'r_0\,Br^{3/2}(s^2+r^2)^{-5/4}`$. For $`r_0`$ small the gain is larger.
- $`r_0/2\le s\le r_0`$: $`u-1=O(r^{3/2})`$ with two derivatives. For $`r`$ small, $`\hat\mu-|\hat J|\ge\delta`$.

**Step 2 (mass function).** For $`s\le r`$ the data are spherically symmetric with $`\hat k=0`$. With the area radius $`f`$ they have the form $`df^2/(1-2M/f-\Lambda f^2/3)+f^2d\Omega^2`$, and $`M'(f)=\frac12f^2\hat\mu>0`$. By step 1, $`M\ge C''f^3/r`$. Take $`r`$ so small that $`C''/r>2c`$. Choose $`f_1`$ in this ball and a cutoff $`\zeta(f)`$ that increases from 0 at $`f_1/2`$ to 1 at $`f_1`$. Let

```math
M_{\rm new}=(1-\zeta)(m+cf^3)+\zeta M .
```

For $`m`$ small, $`m+cf^3< M`$ on $`[f_1/2,f_1]`$. So $`M_{\rm new}'>0`$ and $`\mu=2M'_{\rm new}/f^2>0`$. On this interval $`M_{\rm new}\le M`$, so $`1-2M_{\rm new}/f-\Lambda f^2/3>0`$. For $`f\le f_1/2`$ this function is $`F`$. $`F`$ is concave, and it is positive at $`f_1/2`$. So it is positive on $`(f_0,f_1/2]`$, and $`f_0`$ is a simple root. ∎

The arc length $`t`$ from the sphere $`f=f_0`$ is a smooth coordinate, and $`f(t)`$ extends to an even function because $`f''=F'(f)/2`$. So two ends of the form (3) with the same $`m`$, $`c`$ can be joined at $`f=f_0`$, and the result is smooth and admissible.

**Corollary (gluing).** Two admissible data sets can be joined by a neck at any two points. The data do not change outside small balls at these points. The surface is the connected sum $`\Sigma_1\#\Sigma_2`$. The same is true for countably many necks in disjoint balls that are locally finite.

## 3. What nobody can find out

**Theorem 2.** (a) Let an observer in a universe $`M`$ be bounded, and let $`S`$ be any admissible data set. There is a universe $`M'`$ with Cauchy surface $`\Sigma\#S`$ in which an observer sees exactly the same: a neighbourhood of $`J^-\cap J^+(\Sigma)`$ in $`M`$ is isometric to its image in $`M'`$, with the same dust, and the image contains the complete past of the observer in $`M'`$ after $`\Sigma'`$.

(b) Let $`M`$ be the standard flat expanding model with dust and $`\Lambda>0`$. Let $`N`$ be any closed 3-manifold and $`\varepsilon>0`$. There is a universe $`M'`$ with the compact Cauchy surface $`N`$ in which an observer sees exactly the same as a comoving observer in $`M`$, during an infinite life and back to the big bang. On one Cauchy surface of $`M'`$ the expansion rate is the same everywhere, and at each point the density $`\rho'`$ obeys $`|\rho'-\rho|< \varepsilon\rho`$, where $`\rho`$ is the density of $`M`$.

*Proof.* (a) Take $`p\in\Sigma\setminus K`$ and a neighbourhood $`W`$ of $`p`$ that does not meet $`K`$. Join $`S`$ at $`p`$ by the corollary. The data on $`K`$ do not change. Now use (F2). It gives one isometric image of $`D^+(\mathrm{int}\,K)`$. For each event $`q`$ of the observer, $`J^-(q)\cap J^+(\Sigma)`$ is compact and lies in the interior of this region. So a causal curve that goes to the past from $`q`$ in $`M'`$ stays in the image of this set until it meets $`\Sigma'`$.

(b) Let $`\eta`$ be conformal time, with the big bang at $`\eta=0`$ and $`\eta\to\eta_\infty< \infty`$ in the infinite future. Let $`\Sigma`$ be the surface $`\eta=\eta_1`$, with Hubble rate $`H`$ and scale factor 1. The past of the observer at the origin is $`\{|x|< \eta_\infty-\eta\}`$. The domain of dependence of a ball of radius $`L`$ in $`\Sigma`$ is $`\{|x|< L-|\eta-\eta_1|\}`$. So the past is in this domain, with a margin, if

```math
L>\eta_\infty+\eta_1 .\qquad\mathrm{(5)}
```

Take a metric $`g_1`$ on $`N`$ that is flat in a small ball of radius $`a`$. Let $`g=\lambda^2g_1`$ and $`k=Hg`$ with $`\lambda a>L`$. Since $`H`$ is constant, $`J=0`$, and (2) gives

```math
8\pi\rho'=\tfrac12R(g)+3H^2-\Lambda=8\pi\rho+\frac{R(g_1)}{2\lambda^2}.\qquad\mathrm{(6)}
```

For $`\lambda`$ large the data are admissible, and the density differs from $`\rho`$ by less than $`\varepsilon\rho`$. On the ball the data are those of $`M`$. Use (F2). Causal curves to the past stay in the image until $`\eta\to0`$. There $`\rho\to\infty`$, so they end. ∎

So no observation, by any comoving observer at any time in the standard model, can show that space is infinite, that it is finite, or which shape it has. If $`\Sigma`$ is compact and the observer is bounded, part (a) with $`S=\mathbb R^3`$ gives an infinite universe with the same observations.

That nearly homogeneous universes can have each closed topology is known (Ringström 2013, for collisionless matter, with future stability). Part (b) adds exact equality for the observer and a short proof.

## 4. Inside a black hole

**Theorem 3.** Let an observer in a universe $`M`$ be bounded. Let $`\bar M`$ be a flat expanding model with the same $`\Lambda\ge0`$, and $`\varepsilon>0`$. For all sufficiently small $`m>0`$ there is a universe $`M'`$ with these properties.

1. The observer sees exactly the same in $`M'`$ as in $`M`$.
2. $`M'`$ contains the complete future of $`\bar M`$ after an initial surface, without a ball of comoving radius $`\varepsilon`$, exactly and for all time.
3. No signal from the side of the observer reaches this outer region at any time.
4. The neck between the two sides has the area radius $`f_0\approx2m`$ at the start, and then collapses.

From outside, the universe of the observer is the interior of a black hole. The mass $`m`$ is arbitrarily small, whatever the size of the interior.

*Proof.* **The outer side.** Use spherically symmetric dust (Lemaître–Tolman–Bondi). The area radius $`R(t,r)`$ of the shell $`r`$ obeys

```math
R_t^2=2E+\frac{2M}R+\frac{\Lambda R^2}3,\qquad R_{tt}=-\frac M{R^2}+\frac{\Lambda R}3,\qquad\mathrm{(7)}
```

$`E`$, $`M`$ depend on $`r`$ only, and the metric is $`-dt^2+R'^2dr^2/(1+2E)+R^2d\Omega^2`$. Label the shells by the initial area radius $`f`$. Prescribe $`M=q(f)f^3`$ and $`R_t=w(f)f`$ at $`t=0`$. Let $`q_0=\frac{4\pi}3\bar\rho`$ and $`\bar H`$ be the values of $`\bar M`$, so that $`\bar H^2=2q_0+\Lambda/3`$. We may assume $`\varepsilon<1/\bar H`$. Fix $`0< c< q_0`$. Let $`q`$ be a smooth maximum of $`m/f^3+c`$ and $`q_0`$, equal to the first function for small $`f`$ and to $`q_0`$ for $`f\ge\varepsilon`$. Let $`w`$ be nondecreasing, zero for small $`f`$ and equal to $`\bar H`$ for $`f\ge\varepsilon`$. For $`m`$ small this is possible, and

```math
q'\le0,\qquad(f^3q)'>0,\qquad w'\ge0,\qquad 1+2E=1+f^2\bigl(w^2-2q-\tfrac\Lambda3\bigr)>0\ \ (f>f_0).\qquad\mathrm{(8)}
```

For $`f\ge\varepsilon`$ this is $`\bar M`$. Near $`f_0`$ it is the neck (3).

**The shells do not cross.** Write $`R=f\,a`$, where $`a(t;q,w)`$ solves $`\ddot a=-q/a^2+\Lambda a/3`$, $`a(0)=1`$, $`\dot a(0)=w`$. The derivatives $`y=\partial a/\partial q`$ and $`z=\partial a/\partial w`$ obey

```math
\ddot y=\Bigl(\frac{2q}{a^3}+\frac\Lambda3\Bigr)y-\frac1{a^2},\quad y(0)=\dot y(0)=0;\qquad\ddot z=\Bigl(\frac{2q}{a^3}+\frac\Lambda3\Bigr)z,\quad z(0)=0,\ \dot z(0)=1 .
```

So $`y\le0`$ and $`z\ge0`$ while $`a>0`$, and

```math
\frac{\partial R}{\partial f}=a+f(y\,q'+z\,w')\ \ge\ a>0 .\qquad\mathrm{(9)}
```

Each shell $`f\ge f_0`$ exists until its own collapse $`R=0`$, if it collapses. The shells $`f\ge\varepsilon`$ expand for all time.

**The complete space.** Join the room of the observer, prepared with Theorem 1 at a point outside $`K`$ with the same $`c`$ and $`m`$, to the outer side at $`f=f_0`$. Then 1 follows as in Theorem 2. Let $`r`$ be the arc length at $`t=0`$ from the neck, with $`r>0`$ outside. The data are symmetric under $`r\to-r`$ for $`|r|< r_1`$. Everything that is not in the causal future of the room $`\{r\le-r_1\}`$ is in the domain of dependence of $`\{r>-r_1\}`$. There the solution is (7), and its boundary is the light ray $`N`$ that starts at $`r=-r_1`$ and goes in the direction of increasing $`r`$.

**The ray never gets out.** Let $`e=\sqrt{1+2E}`$ for $`r\ge0`$. Along $`N`$, $`dr/dt=e/R'`$ and

```math
\theta:=\frac{dR}{dt}\Big|_N=R_t+e .
```

At the neck shell $`r=0`$, $`e=0`$, and $`R_t<0`$ for $`t>0`$, because $`R_{tt}<0`$ there. So when $`N`$ passes $`r=0`$ (if it is not stopped by the collapse before), $`\theta<0`$ and $`R< f_0`$. For $`r>0`$, equation (7) gives

```math
\frac{d\theta}{dt}=-\frac{M'}{R\,R'}<0\qquad\text{when }\theta=0 .\qquad\mathrm{(10)}
```

(Differentiate (7): $`R_tR_t'=E'+M'/R+R'R_{tt}`$. With $`R_t=-e`$ this is $`eR_t'+E'=-M'/R-R'R_{tt}`$. Insert it into $`d\theta/dt=R_{tt}+(eR_t'+E')/R'`$.) So $`\theta`$ stays negative, and $`R< f_0`$ on $`N`$ for $`r\ge0`$ until $`N`$ ends at $`R=0`$. In the outer region $`R\ge\varepsilon>f_0`$ at all times. So $`N`$ does not enter it.

**The outer region is complete.** It remains to show that no collapsed shell disturbs the outer region. Take an event with $`f\ge\varepsilon`$ and follow the outgoing radial light ray through it back in time. At the event $`R_t>0`$, so $`\theta>0`$. By (10), $`\theta`$ cannot become positive again after a zero. So $`\theta>0`$ at all earlier times with $`r\ge0`$. The ray does not meet the neck shell $`r=0`$ at a time $`t>0`$, because $`\theta<0`$ there. It does not meet a collapsed shell:

- If $`R_t<0`$ on the ray, then $`R_t^2< e^2`$, and (7) gives $`2M/R+\Lambda R^2/3<1`$. So $`R>2M\ge2m`$.
- If $`R_t\ge0`$ on the ray, then $`R_t\ge0`$ on this shell at all earlier times, because a shell that starts to fall has $`R_{tt}<0`$ from then on. So $`R\ge f_0`$.

So the ray goes back to $`t=0`$ at a point $`r\ge0`$. All other causal curves from the event to the past stay on the outer side of this ray, where $`R`$ is larger by (9). They all reach $`t=0`$ in $`r\ge0`$. Therefore each event with $`f\ge\varepsilon`$ is in the domain of dependence of $`\{r\ge0\}`$, where the solution is (7). This gives 2. The outer region does not meet the future of the room, which gives 3. ∎

## 5. One universe with every possible sky

**Theorem 4.** For each $`\Lambda\ge0`$ there is one universe $`\mathcal U`$ with this property. Let $`M`$ be any universe with the same $`\Lambda`$, and let $`q`$ be the event of any bounded observer in $`M`$. Then for each accuracy $`\varepsilon`$ and each number $`n`$ of derivatives there is an observer in $`\mathcal U`$ whose complete past after the initial surface is the same as that of $`q`$ (metric and dust) up to an error $`\varepsilon`$ in $`C^n`$. This means: there is a diffeomorphism $`\Phi`$ from a neighbourhood $`V`$ of $`J^-(q)\cap J^+(\Sigma)`$ into $`\mathcal U`$ such that the metric, $`\rho`$ and $`u`$ of $`\mathcal U`$, taken back with $`\Phi`$, differ from those of $`M`$ by less than $`\varepsilon`$ in $`C^n(V)`$, and the past of $`\Phi(q)`$ after the initial surface is in $`\Phi(V)`$.

Moreover, $`\mathcal U`$ can be chosen so that outside countably many separate balls of radius $`\varepsilon'`$ it is exactly the flat expanding model, for all time, and each sky is behind the horizon of a black hole in one of these balls.

*Proof.* The set of all pairs (compact domain $`K`$ with smooth boundary, admissible data on $`K`$), where the data are a part of the data of a universe, is separable: there are countably many compact 3-manifolds with boundary up to diffeomorphism, and for each one the smooth pairs $`(g,k)`$ with the $`C^\infty`$ topology are a separable metric space. A subset of a separable metric space is separable. Let $`(K_i,S_i)`$, $`i=1,2,\dots`$, be a dense sequence, where $`S_i`$ is a universe that contains $`K_i`$ and $`K_i\neq S_i`$. Take the data of $`\bar M`$ on $`\mathbb R^3`$ and the points $`p_i=(i,0,0)`$. At each $`p_i`$ join $`S_i`$ at a point outside $`K_i`$, as in Theorem 3, with a ball of radius $`\varepsilon'< \frac12`$. The balls are locally finite, so the result is a smooth connected admissible data set. Let $`\mathcal U`$ be its development.

Let $`q`$ be a bounded observer in $`M`$. Choose a domain $`K`$ with smooth boundary, $`K\ne\Sigma`$, whose interior contains the compact set $`J^-(q)\cap\Sigma`$, and so that $`J^-(q)\cap J^+(\Sigma)\subset D^+(\mathrm{int}\,K)`$. There is an $`i`$ such that $`K_i`$ is diffeomorphic to $`K`$ and its data are as near as necessary. By (F3) the development of $`K_i`$ is near that of $`K`$ on a neighbourhood of the compact set $`J^-(q)\cap J^+(\Sigma)`$. The light cones are also near, so the past of the image of $`q`$ is in the image of this neighbourhood. The last statement follows from Theorem 3 for each ball. The domains of dependence of separate balls do not disturb each other, because by Theorem 3 the solution outside the balls is $`\bar M`$. ∎

**Theorem 5.** The words "up to an error" cannot be removed. For each universe $`M'`$, and also for each countable family of universes, there is a bounded observer in another universe whose past is not isometric to that of any observer in $`M'`$.

*Proof.* In a universe with $`\rho>0`$ let $`h_{ab}=g_{ab}+u_au_b`$ and $`A_{ab}=h_a{}^ch_b{}^d\nabla_c\nabla_d\rho`$. Consider the six numbers

```math
I=\bigl(\rho,\ \nabla_au^a,\ h^{ab}\partial_a\rho\,\partial_b\rho,\ \mathrm{tr}A,\ \mathrm{tr}A^2,\ \mathrm{tr}A^3\bigr)
```

at an event. They depend only on the geometry near the event. $`I`$ is a smooth map from a four-dimensional manifold to $`\mathbb R^6`$. By Sard's theorem its image has measure zero. The same is true for a countable family.

But the values that occur in all universes contain an open set. Take $`k=Hg`$ with constant $`H`$ and $`g=\phi^4\delta_{ij}`$ near a point $`p`$. Then $`J=0`$, the dust is at rest on $`\Sigma`$, $`8\pi\rho=\frac12R+3H^2-\Lambda`$, and $`R=-8\phi^{-5}\Delta\phi`$. The Laplace operator maps the polynomials of degree $`j+2`$ onto those of degree $`j`$. So $`R(p)`$, $`dR(p)`$ and $`\nabla^2R(p)`$ can have any values. $`A`$ is the Hessian of $`\rho`$ on $`\Sigma`$ plus a multiple of $`h`$ that depends only on $`\rho`$ and $`H`$. So $`\rho`$, $`H`$, $`|d\rho|`$ and the three eigenvalues of $`A`$ are independent, and where the eigenvalues are different the six numbers $`I`$ fill an open set. Such data exist on a closed manifold, for example $`N=S^3`$ with $`H`$ large. The image of $`M'`$ has measure zero, so the data can be chosen such that $`I(p)`$ is not in this image. An event a short time after $`p`$ is a bounded observer with $`p`$ in its past. So this past is not isometric, with its dust, to the past of an observer in $`M'`$. ∎

More exactly: for almost all values of $`I`$ in this open set, no event of $`M'`$ has this value.

## 6. What can be known

**Corollary 6.** Let $`P`$ be a statement about universes. Assume that for each universe $`M`$ there is a data set $`S`$ such that $`P`$ is false in all universes with the Cauchy surface $`\Sigma\#S`$ that contain the data of $`S`$ outside a small ball. Then no bounded observer can verify $`P`$: there is always a universe with the same observations in which $`P`$ is false.

*Proof.* Theorem 2(a). ∎

Examples of such statements $`P`$: "space is finite", "space is simply connected", "there is no closed trapped surface" (the sign of a black hole), "the density is nowhere larger than $`\rho_{\max}`$", "space is nearly uniform everywhere", "there is no second exact copy of the part of the universe that I see". In the last one $`P`$ depends on the observer, and $`S`$ is a universe that contains $`K`$. For the standard model, Theorem 2(b) adds "space is infinite".

A statement of the form "there is a region with the local property $`X`$" is different. If the observer sees such a region, it is verified in each universe with the same observations. So observations can verify statements of existence. They can never verify a statement of the type "nowhere" or "everywhere" that a hidden region can make false.

## 7. Limits

- The equations are those of classical general relativity with dust and a cosmological constant. Radiation, quantum effects and a phase of inflation are not in the model. A very small black hole evaporates by the Hawking effect, which is not included. The mass $`m`$ must only be small compared with $`\varepsilon`$ and with the lengths of the data near the neck. In the standard model a hole with the mass of the sun is possible, and its evaporation is negligible.
- Theorems 2(a), 3 and 4 compare what is seen after an initial surface $`\Sigma`$. If $`\Sigma`$ is not compact, it can be chosen as early as necessary. If $`\Sigma`$ is compact, the observer must be bounded for the surface that is chosen. Theorem 2(b) includes everything back to the big bang.
- The theorems say what observations can prove. They do not say which universe is probable. Arguments of simplicity or of probability are not affected.
- An observer who sees all of $`\Sigma`$ is not bounded, and the theorems do not apply. Such an observer can see the same region several times. This alone does not prove that space is finite: a flat torus and the periodic infinite space above it send the same light signals.
- The neck in Theorem 3 is a part of the initial data. The theorem does not say that such a neck can be produced from a universe without one.
