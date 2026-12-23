# Seamounts that the tide cannot hear: proofs

Status: not peer reviewed.

## 1. The model

The model is the standard linear model of internal tide generation. The fluid is inviscid, Boussinesq and uniformly stratified. The buoyancy frequency is $`N`$, the Coriolis parameter is $`f`$ and the tidal frequency is $`\omega`$, with $`|f|< \omega< N`$. The surface is a rigid lid. All fields are proportional to $`e^{-i\omega t_{\rm phys}}`$, and $`p`$ is the pressure amplitude divided by the density. The linear equations give

```math
\mathbf u_h=-\frac{i\omega}{\omega^2-f^2}\left(\nabla p-iF\,\hat z\times\nabla p\right),\qquad w=\frac{i\omega}{N^2-\omega^2}\,\partial_zp,\qquad F=\frac f\omega,\quad |F|<1 .
```

Here $`\nabla`$ is the horizontal gradient. Use the scaled vertical coordinate

```math
t=z\sqrt{\frac{N^2-\omega^2}{\omega^2-f^2}} .
```

It has the unit of a horizontal length. The letter $`t`$ is chosen because $`t`$ enters like a time. The seabed is $`t=\tau(x)`$ with $`\tau<0`$, $`x\in\mathbb R^2`$. Then

```math
p_{tt}=\Delta p\ \ (\tau< t<0),\qquad p_t=0\ \ (t=0),\qquad p_t+(\nabla p-iF\,\hat z\times\nabla p)\cdot\nabla\tau=0\ \ (t=\tau).\qquad\mathrm{(1)}
```

The seabed is *subcritical* if $`\tau`$ is Lipschitz with a constant smaller than 1. This says that the seabed is less steep than the internal wave rays. The topography is *isolated* if $`\tau=-H`$ outside a disc. $`H`$ is the scaled depth of the ocean.

**Solutions.** A solution of (1) has finite energy in each bounded part of the fluid: $`p`$, $`p_t`$ and $`\nabla p`$ are square integrable there, and (1) holds in the weak sense,

```math
\int\left[p_t\,\varphi_t-(\nabla p-iF\,\hat z\times\nabla p)\cdot\nabla\varphi\right]dx\,dt=0\quad\text{for all }\varphi\in C_c^\infty(\mathbb R^2\times\mathbb R).
```

The solutions that we construct are classical.

**Tide.** The tide over a flat seabed is $`p_0=a\cdot x`$ with a constant vector $`a\in\mathbb C^2`$, $`a\neq0`$. This is a current that is uniform in space, with an arbitrary tidal ellipse.

**Internal tide.** Over the flat seabed outside the disc the pressure is a sum of vertical modes $`\cos(n\pi t/H)`$, $`n\ge0`$. Mode $`n=0`$ does not depend on depth: it is the barotropic part, and it is harmonic in $`x`$. The modes $`n\geq1`$ are the internal tide. Their horizontal wavenumbers are $`k_n=n\pi/H`$. The wavelength of mode 1 is $`\lambda_1=2H`$.

**Definition.** The topography is *silent* for the tide $`a`$ if (1) has a solution $`p`$ which, outside a disc, does not depend on $`t`$, with $`p-a\cdot x\to0`$ at infinity.

**Lemma 1 (what silence means).** Let the topography be silent for the tide $`a`$. Then every solution of (1) with this tide, whose modes $`n\ge1`$ are outgoing waves and whose mode 0 is $`a\cdot x`$ plus a decaying function, has no internal tide outside the disc. The conversion of tidal energy into internal tides is exactly zero.

*Proof.* Let $`q`$ be the difference of the given solution and the silent one. It solves (1) without a tide at infinity. The time-averaged energy flux $`\mathrm{Re}(\bar q\,\mathbf u)`$ has zero divergence, and no flux goes through the lid or the seabed. (In the weak form: take $`\varphi=\chi\bar q`$ with a cutoff function $`\chi(|x|)`$. The terms without $`\nabla\chi`$ are real.) So the flux of $`q`$ through a large vertical cylinder is zero. The modes are orthogonal in $`t`$. The mode-0 part of $`q`$ is harmonic and decays, so it is $`O(1/r)`$ with a gradient $`O(1/r^2)`$, and its flux tends to zero. For mode $`n\geq1`$ and the angular dependence $`e^{im\theta}`$, the term with $`F`$ in the radial part of $`\mathbf u_h`$ adds an imaginary number times $`m|q|^2/r`$ to $`\bar q\,\mathbf u`$. Its real part is zero. What remains is a sum over $`n\ge1`$ and $`m`$ of positive multiples of the squared far-field amplitudes. So all these amplitudes vanish. By Rellich's lemma the modes $`n\ge1`$ of $`q`$ vanish outside the disc. $`\square`$

## 2. Results

**Theorem 1 (size limit).** Let an isolated, subcritical topography be silent for one tide $`a\ne0`$, and let it be not flat. Let $`K`$ be the support of $`\tau+H`$ together with the bounded holes of this set. Then $`K`$ contains a disc of radius $`H`$.

So a silent topography is at least $`2H=\lambda_1`$ wide, one wavelength of the mode-1 internal tide, in each horizontal direction. There is no other assumption on the shape. In particular, a ridge of finite length that is narrower than $`\lambda_1`$ is never silent.

**Theorem 2 (no rotation, or one circular tide).** Let $`g\in C_c^\infty(\mathbb R^2)`$ be a real radial function that is not zero, with support in the disc of radius $`\varrho`$. There is a number $`\eta_0(g,H,F)>0`$ such that for $`0<|\eta|< \eta_0`$ the ordinary differential equation (5) below gives a smooth, axisymmetric, isolated topography, which is not flat and has support in the disc of radius $`\varrho+H`$, such that:
(a) if $`f=0`$, it is silent for every tide $`a`$ at once;
(b) if $`0<|F|<1`$, there is one such topography that is silent for the tides that rotate clockwise and another one that is silent for the tides that rotate counterclockwise.
So the size limit in Theorem 1 cannot be improved for $`f=0`$, or for circular tides. These topographies are hills with a hollow around them: to first order in $`\eta`$ their total volume is zero. We do not know if the size limit is sharp for $`0<|F|<1`$ and all tides at once.

**Theorem 3 (with rotation, all tides).** Let $`0<|F|<1`$, let $`0< h< H`$ and let $`k\geq2`$ be an integer. There is a radius $`R_0`$ such that for every $`R\ge R_0`$ there is an axisymmetric subcritical seamount of class $`C^{k}`$ with these properties:
(i) it has a flat top at the scaled depth $`h`$, out to the radius $`R-h`$;
(ii) the ocean floor outside is flat at the scaled depth $`H`$, and the flank between the two has a width that stays bounded when $`R\to\infty`$;
(iii) it is silent for every tide $`a\in\mathbb C^2`$ at once: for each direction and each ellipticity of the tidal current.

The ratio $`H/h>1`$ is arbitrary. So the seamount can be low or it can fill most of the water column.

**Shape of the flank.** When $`R\to\infty`$, the flank tends to a profile that can be chosen as close as desired, in $`C^1`$, to an explicit one. With $`\kappa=(H/h-1)/2`$ and $`e_0=2h/(\mathrm e-1)`$, where $`\mathrm e=2.718\ldots`$, let

```math
Z(\vartheta)=0\ (\vartheta\le0),\qquad Z(\vartheta)=(\vartheta+e_0)\ln\left(1+\frac{\vartheta}{e_0}\right)-\vartheta\ (0\le\vartheta\le2h),\qquad Z(\vartheta)=\vartheta-2h+e_0\ (\vartheta\ge2h),\qquad\mathrm{(2)}
```

and $`\sigma(\vartheta)=\vartheta+2\kappa Z(\vartheta)`$. The profile is the curve

```math
r-R=\tfrac12\left[\sigma(\vartheta)+\sigma(\vartheta+2h)\right]+\text{const},\qquad -\tau=\tfrac12\left[\sigma(\vartheta+2h)-\sigma(\vartheta)\right].\qquad\mathrm{(3)}
```

The idea of Theorem 3 is as follows. A tidal ellipse is a sum of two circular tides that rotate in opposite senses. On a rotating Earth the two parts feel different seabed conditions. For a straight ridge the difference disappears after a normalisation, and Maas (2011) described all silent straight ridges. For a round seamount of large radius $`R`$ the difference has the relative size $`1/R`$. We compute this difference to leading order. It vanishes if and only if the function that describes the ridge satisfies one quadratic equation, $`W=\text{const}`$. The flank (2) satisfies it. The derivative of $`W`$ has a bounded right inverse, and the implicit function theorem then gives an exact solution for every large $`R`$.

## 3. Proof of Theorem 1

Let $`U`$ be the unbounded component of the complement of the support of $`\tau+H`$. Then $`K=\mathbb R^2\setminus U`$, and $`K`$ is compact. Let the topography be silent, let $`p`$ be the silent solution, and let $`K`$ contain no disc of radius $`H`$. We show that $`\tau=-H`$ everywhere. For each $`x`$ the closed disc of radius $`H`$ around $`x`$ contains a point of the open set $`U`$. So $`\mathrm{dist}(x,U)< H`$. Because $`K`$ is compact, there is $`\delta>0`$ with $`\mathrm{dist}(x,U)\le H-\delta`$ for all $`x`$.

*Step 1.* Over $`U`$ the pressure is $`p=p_b(x)`$: it does not depend on $`t`$. (It is so outside a large disc by definition. Over $`U`$ the seabed is flat, so each mode $`n\ge1`$ solves $`\Delta p_n+k_n^2p_n=0`$ in $`U`$. It vanishes outside the large disc, and $`U`$ is connected, so it vanishes in $`U`$.) Continue $`p`$ to $`t>0`$ as an even function. The continued function is a weak solution of the wave equation in $`\{|t|<|\tau(x)|\}`$, and $`u=p_t`$ is one too. We have $`u=0`$ for $`x\in U`$, $`|t|< H`$.

*Step 2.* Let $`x_0\in U`$. Because $`|\tau(x_0)|=H`$ and $`\tau`$ has a Lipschitz constant smaller than 1, we have $`|\tau(y)|\ge H-|y-x_0|`$. So the double cone $`\{|y-x_0|+|t|< H\}`$ is in the domain. The function $`u`$ vanishes near the axis $`\{x_0\}\times(-H,H)`$. By the unique continuation theorem of Holmgren and John for the wave equation, which holds for distributions, $`u`$ vanishes in the double cone. (Apply it in the cones $`\{|y-x_0|+|t|< T'\}`$ with $`T'< H`$, and let $`T'\to H`$.)

*Step 3.* Each point $`x`$ has a distance of at most $`H-\delta`$ to $`U`$. So $`u(x,t)=0`$ for $`|t|< \delta`$ and all $`x`$. Hence, near $`t=0`$, $`p=p_b(x)`$ for all $`x\in\mathbb R^2`$, where $`p_b`$ is now defined on the whole plane, and the wave equation gives $`\Delta p_b=0`$. Then $`p_b-a\cdot x`$ is harmonic in the plane and tends to zero, so $`p_b=a\cdot x`$.

*Step 4.* Both $`p`$ and $`a\cdot x`$ solve the wave equation with the same data at $`t=0`$. For a point $`(x,t)`$ in the fluid the backward cone $`\{|y-x|\le|t|-|t'|\}`$ is in the fluid, because $`\tau`$ has a Lipschitz constant smaller than 1. So $`p=a\cdot x`$ in the whole fluid.

*Step 5.* The seabed condition in (1) becomes $`c\cdot\nabla\tau=0`$ with $`c=a-iF\,\hat z\times a`$. The map $`a\mapsto a-iF\hat z\times a`$ has the eigenvalues $`1\pm F\ne0`$, so $`c\neq0`$. The real part or the imaginary part of $`c`$ is a nonzero real vector $`c'`$, and $`c'\cdot\nabla\tau=0`$. These equations hold almost everywhere, and $`\tau`$ is Lipschitz. So $`\tau`$ is constant on each line parallel to $`c'`$. Each line leaves the bounded set $`K`$, so $`\tau=-H`$. $`\square`$

## 4. Proof of Theorem 2, and the reduction to two circular tides

**Reduction.** For an axisymmetric seabed $`\tau=\tau(r)`$ write a tide as

```math
a\cdot x=\alpha_+\,re^{i\theta}+\alpha_-\,re^{-i\theta}.
```

The two parts are the circular tides. For $`p=P(r,t)e^{is\theta}`$, $`s=\pm1`$, the radial component of $`\nabla p-iF\hat z\times\nabla p`$ is $`(P_r-sFP/r)e^{is\theta}`$. So (1) becomes

```math
P_{tt}=P_{rr}+\frac{P_r}r-\frac P{r^2},\qquad P_t|_{t=0}=0,\qquad P_t+\left(P_r-sF\frac Pr\right)\tau'(r)=0\ \text{ at }t=\tau(r),\qquad\mathrm{(4)}
```

and $`P=O(r)`$ at $`r=0`$. The function $`P=r`$ solves the first two equations. An axisymmetric seabed is silent for every tide if and only if it is silent for $`s=1`$ and for $`s=-1`$. It is silent for $`s`$ if and only if (4) has a solution that is equal to $`c_1r+c_2/r`$ outside a disc, with $`c_1\neq0`$: divide it by $`c_1`$.

**Proof of Theorem 2.** Let $`q(r,t)e^{i\theta}`$ be the solution of the wave equation in $`\mathbb R^2\times\mathbb R`$ with the data $`q\,e^{i\theta}=(\partial_1+i\partial_2)g`$ and $`\partial_tq=0`$ at $`t=0`$. It is smooth and even in $`t`$, and it vanishes for $`r\ge\varrho+|t|`$. Take $`P=r+\eta q`$. It satisfies the first two equations in (4). The third equation is the ordinary differential equation

```math
\tau'(r)=-\frac{\eta\,q_t(r,\tau)}{1-sF+\eta\left(q_r-sFq/r\right)(r,\tau)} .\qquad\mathrm{(5)}
```

The functions $`q_t/r`$, $`q_r`$ and $`q/r`$ are smooth functions of $`r^2`$ and $`t`$. For small $`\eta`$ the denominator is larger than $`(1-|F|)/2`$. Solve (5) from $`r=\varrho+2H`$, $`\tau=-H`$ towards $`r=0`$. For small $`\eta`$ the solution exists, it stays near $`-H`$, $`|\tau'|<1`$, and it is a smooth function of $`r^2`$. So it defines a smooth seabed. For $`r\ge\varrho+H`$ it is $`\tau=-H`$, because there $`q_t(r,-H)=0`$. The pressure outside is $`P=r`$. So the seabed is silent for the tide $`re^{is\theta}`$. If $`F=0`$, equation (5) does not contain $`s`$, so the same seabed is silent for $`s=\pm1`$, hence for every tide.

The seabed is not flat for small $`\eta\neq0`$: if $`\tau\equiv-H`$ then $`q_t(\cdot,-H)=0`$. The Hankel transform of $`q_t(\cdot,-H)`$ is $`k\sin(kH)`$ times the one of $`q(\cdot,0)`$. The latter is analytic and not zero, so this is impossible. $`\square`$

## 5. Straight ridges and the quadratic form $`W`$

This section contains the limit $`R=\infty`$. It is a computation with functions of one variable.

**Notation.** For a function $`y`$ on $`\mathbb R`$ write $`y^+(\vartheta)=y(\vartheta+2h)`$, and $`y_j(\vartheta)=y(\vartheta+2hj)`$ for $`j\in\mathbb Z`$. $`\mathbb T=\mathbb R/2h\mathbb Z`$. The spaces $`C^{k,1}`$ contain the functions whose $`k`$-th derivative is Lipschitz.

Let $`\rho`$ be a function with $`\rho=0`$ for $`\vartheta\le0`$ and with $`\rho'`$ constant for $`\vartheta\ge4h`$, and let $`1-2\rho'>0`$. Put $`\sigma=\vartheta-2\rho`$. Consider the seabed

```math
x=\tfrac12(\sigma+\sigma^+),\qquad\tau=\tfrac12(\sigma-\sigma^+).\qquad\mathrm{(6)}
```

It is a graph over $`x`$, and $`|d\tau/dx|<1`$, because $`\sigma'>0`$. The point with label $`\vartheta`$ is joined to the surface by two rays. They reach the surface at $`x+\tau=\sigma(\vartheta)`$ and at $`x-\tau=\sigma(\vartheta+2h)`$. So the labels $`\vartheta+2hj`$ describe a chain of rays. This is Maas's description of silent ridges in another notation: define $`G`$ by $`G(\sigma(\vartheta))=\rho(\vartheta)`$; then $`v=G(x+t)+G(x-t)`$ solves $`v_{tt}=v_{xx}`$, $`v_t(x,0)=0`$ and $`v_t+(1+v_x)\tau'=0`$ on the seabed, because (6) is the same as $`G(x+\tau)-G(x-\tau)+\tau=-h`$.

Define, for such $`\rho`$,

```math
W[\rho](\vartheta)=\sum_{j\in\mathbb Z}(\rho_j+\rho_{j+1})(\rho_{j+1}-\rho_j)'(\vartheta).\qquad\mathrm{(7)}
```

The sum is finite, because $`(\rho_{j+1}-\rho_j)'=0`$ for large $`|j|`$. $`W[\rho]`$ is a function on $`\mathbb T`$.

**Lemma 2 (profiles).** For each $`\eta>0`$ there is a function $`\zeta\in C^\infty(\mathbb R)`$ and there are numbers $`a\in(0,2h)`$ and $`e=2h-a+e_0`$ such that $`\zeta=0`$ for $`\vartheta\le a/2`$, $`\zeta=\vartheta-4h+e`$ for $`\vartheta\geq4h`$, $`W[\zeta]=e_0`$ (a constant), and $`|\zeta-Z(\cdot-a)|+|\zeta'-Z'(\cdot-a)|\le\eta`$ everywhere.

*Proof.* Write $`\zeta_0(\theta)=\zeta(\theta)`$ and $`\zeta_1(\theta)=\zeta(\theta+2h)`$ for $`\theta\in[0,2h]`$, and $`\zeta_2=\theta+e`$. If $`\zeta`$ vanishes for $`\vartheta\leq0`$ and is $`\vartheta-4h+e`$ for $`\vartheta\ge4h`$, then three terms of (7) are not zero, and with $`u=\zeta_2-\zeta_0`$, $`R=\zeta_1`$ they give

```math
W[\zeta]=\zeta_0\zeta_0'+(\zeta_0+\zeta_1)(\zeta_1-\zeta_0)'+(\zeta_1+\zeta_2)(1-\zeta_1')=\theta+e-(uR'-Ru').\qquad\mathrm{(8)}
```

So $`W[\zeta]=e_0`$ if and only if $`uR'-Ru'=L`$ with $`L=\theta+e-e_0>0`$. Where $`u>0`$ this is $`(R/u)'=L/u^2`$.

*The explicit profile.* The function $`Z`$ in (2) is of class $`C^{1,1}`$, with $`Z'(\vartheta)=\ln(1+\vartheta/e_0)`$ on $`[0,2h]`$, which increases from 0 to $`\ln(1+(\mathrm e-1))=1`$. Also $`Z(2h)=\mathrm e\,e_0-2h=e_0`$. The function $`\zeta_*=Z(\cdot-a)`$ has the form above with $`e=2h-a+e_0`$. For $`\theta\in[a,2h]`$ put $`\vartheta=\theta-a`$. The chain has the one interior value $`Z(\vartheta)`$ and the later values $`\vartheta+e_0,\ \vartheta+2h+e_0,\dots`$. So

```math
W=ZZ'+(Z+\vartheta+e_0)(1-Z')=Z+(\vartheta+e_0)(1-Z')=e_0,
```

by (2). For $`\theta\in[0,a]`$ the same computation applies with $`\vartheta=\theta+2h-a`$. So $`W[\zeta_*]=e_0`$.

*Smoothing.* Let $`u_*,R_*`$ be the functions of $`\zeta_*`$. Then $`u_*=\theta+e`$ on $`[0,a]`$, $`u_*`$ is smooth on $`[a,2h]`$, $`u_*\ge e>0`$ because $`u_*(0)=e`$ and $`u_*'=1-\zeta_*'\ge0`$, and $`(R_*/u_*)'=L/u_*^2`$. Choose smooth functions $`u^{(\nu)}`$ that are equal to $`u_*`$ outside $`(a-\nu,a+\nu)`$ and that tend to $`u_*`$ in $`C^1`$ when $`\nu\to0`$. Let $`b\in C_c^\infty((a/2,a))`$ with $`b\geq0`$, $`b\not\equiv0`$. Put $`u=u^{(\nu)}-sb`$ and

```math
R=u\left(\frac{R_*(0)}{u_*(0)}+\int_0^\theta\frac{L}{u^2}\right).
```

The number $`\int_0^{2h}L/u^2`$ is increasing in $`s`$, with a derivative that is bounded from below. For $`\nu\to0`$ and $`s=0`$ it tends to $`\int_0^{2h}L/u_*^2`$. So there is a small $`s=s(\nu)\to0`$ for which it is equal to $`\int_0^{2h}L/u_*^2`$. With this $`s`$, $`R`$ is smooth, $`R\to R_*`$ in $`C^1`$, and $`R=R_*`$ near $`\theta=0`$ and near $`\theta=2h`$. Now $`\zeta_0=\theta+e-u`$ and $`\zeta_1=R`$ define $`\zeta`$. Near $`\vartheta=0`$, $`2h`$ and $`4h`$ it is equal to $`\zeta_*`$, which is smooth there. So $`\zeta\in C^\infty`$, and $`W[\zeta]=e_0`$ by (8). $`\square`$

**Lemma 3 (right inverse).** Let $`\kappa>0`$, let $`\eta`$ be small, let $`\zeta`$ be as in Lemma 2 and $`\rho_0=-\kappa\zeta`$. Let $`k\ge1`$. For functions $`\delta\in C^{k,1}`$ with support in $`[0,4h]`$,

```math
W[\rho_0+\delta]=\kappa^2e_0+\Lambda\delta+W[\delta],\qquad\Lambda\delta=\sum_j(\mu_j\delta_j'-\mu_j'\delta_j),\qquad\mu=\rho_0(\cdot-2h)-\rho_0(\cdot+2h).\qquad\mathrm{(9)}
```

There is a bounded linear map $`\mathcal R:C^{k-1,1}(\mathbb T)\to C^{k,1}(\mathbb R)`$ whose values have support in $`[0,4h]`$, and a bounded linear functional $`c`$, such that $`\Lambda\mathcal Rf=f-c(f)`$ for all $`f`$.

*Proof.* Expand (7). The bilinear part is $`\sum_j(\delta_j+\delta_{j+1})(\rho_{0,j+1}-\rho_{0,j})'+(\rho_{0,j}+\rho_{0,j+1})(\delta_{j+1}-\delta_j)'`$. Shift the index in the terms with $`\delta_{j+1}`$. The factor of $`\delta_j`$ is $`\rho_{0,j+1}'-\rho_{0,j-1}'=-\mu_j'`$, and the factor of $`\delta_j'`$ is $`\rho_{0,j-1}-\rho_{0,j+1}=\mu_j`$. This is (9).

On $`[0,4h]`$ we have $`\mu=\kappa[\zeta(\vartheta+2h)-\zeta(\vartheta-2h)]`$. For the explicit profile this is positive: $`\zeta_*`$ does not decrease, so for $`\vartheta\le2h`$ the bracket is at least $`\zeta_*(2h)=Z(2h-a)>0`$, and for $`\vartheta\geq2h`$ it is at least $`\zeta_*(4h)-\zeta_*(2h)>0`$. So $`\mu\geq\mu_{\min}>0`$ on $`[0,4h]`$ if $`\eta`$ is small. Choose $`\chi_0\in C_c^\infty((0,4h))`$, $`\chi_0\ge0`$, with $`\sum_j\chi_0(\vartheta+2hj)=1`$. Put $`m=\chi_0/\mu^2`$ and

```math
\mathcal Rf=\mu\,y,\qquad y(\vartheta)=\int_0^\vartheta m\,(f-c(f)),\qquad c(f)=\frac{\int mf}{\int m} .
```

Then $`y=0`$ outside $`[0,4h]`$, $`y\in C^{k,1}`$, and $`\Lambda(\mu y)=\sum_j\mu_j^2y_j'=\sum_j\chi_{0,j}(f-c(f))=f-c(f)`$. $`\square`$

## 6. Proof of Theorem 3

Fix $`F,h,H,k`$ and put $`\kappa_0=(H/h-1)/2>0`$. Fix $`\zeta`$ from Lemma 2 with $`\eta<1/(8\kappa_0)`$, and with $`\eta`$ so small that Lemma 3 applies. Put $`\varepsilon=1/R`$ and $`r=R+x`$. All estimates are for $`|x|`$ and $`|t|`$ bounded by a fixed large number $`X`$, for $`0\le\varepsilon\le\varepsilon_0`$, and uniform in $`\varepsilon`$. All formulas below are smooth in $`\varepsilon`$ in a two-sided interval $`(-\varepsilon_0,\varepsilon_0)`$, because $`1+\varepsilon x>0`$ for $`|x|\le X`$. So the implicit function theorem can be used at the interior point $`\varepsilon=0`$.

**6.1 Equations.** For $`s=\pm1`$ write

```math
P_s=r+(1-sF)\,q_s,\qquad q_s=\varpi^{-1}v_s,\qquad\varpi=(r/R)^{1/2}=(1+\varepsilon x)^{1/2}.
```

Then (4) is equivalent to

```math
\partial_t^2v_s=\partial_x^2v_s-\tfrac34\varepsilon^2\varpi^{-4}v_s,\qquad\partial_tv_s|_{t=0}=0,\qquad\mathrm{(10)}
```

```math
\partial_tv_s+\left[\varpi+\partial_xv_s-\varepsilon\left(\tfrac12+sF\right)\varpi^{-2}v_s\right]\tau'=0\quad\text{at }t=\tau.\qquad\mathrm{(11)}
```

(Use $`1/r=\varepsilon\varpi^{-2}`$ and $`\partial_rq=\varpi^{-1}\partial_xv-\frac\varepsilon2\varpi^{-3}v`$, and multiply the seabed condition by $`\varpi/(1-sF)`$.) We look for solutions with $`v_s=0`$ over the flat top, so that $`P_s=r`$ there.

The solution of (10) with $`v(x,0)=2G(x)`$ is, by the Riemann function,

```math
v(x,t)=G(x+t)+G(x-t)+\varepsilon^2\mathcal K[G](x,t),\qquad\mathcal K[G](x,t)=\int_{x-|t|}^{x+|t|}K(x,y,t)G(y)\,dy,\qquad\mathrm{(12)}
```

with the kernel, for $`t\le0`$,

```math
K(x,y,t)=t\,\varpi(x)^{-2}\varpi(y)^{-2}\,P_{1/2}'\left(1+\varepsilon^2\,\frac{(x-y)^2-t^2}{2\,\varpi(x)^2\varpi(y)^2}\right).
```

$`P_{1/2}`$ is the Legendre function, which is analytic near 1. So $`K=K_\varepsilon`$ is smooth in all variables and in $`\varepsilon`$.

**6.2 Labels along rays.** We describe the seabed by a strictly increasing function $`\sigma`$ and (6). We describe $`G_s`$ by $`\rho_s(\vartheta)=G_s(\sigma(\vartheta))`$. At the seabed point with the label $`\vartheta`$ we have $`x+\tau=\sigma`$ and $`x-\tau=\sigma^+`$, so there

```math
v_s=\rho_s+\rho_s^++\varepsilon^2k_s,\qquad k_s(\vartheta)=\int_\vartheta^{\vartheta+2h}K(x,\sigma(\vartheta'),\tau)\,\rho_s(\vartheta')\,\sigma'(\vartheta')\,d\vartheta' .
```

Multiply (11) by $`dx/d\vartheta`$. The main part of $`\partial_tv+\tau'\partial_xv`$ becomes $`\frac d{d\vartheta}[G(x+\tau)-G(x-\tau)]=(\rho_s-\rho_s^+)'`$. So (11) is equivalent to

```math
\left(\rho_s-\rho_s^+\right)'+\tfrac12\left(\sigma-\sigma^+\right)'=\varepsilon\,b_s,\qquad\mathrm{(13)}
```

```math
b_s=\left[-\frac{\varpi-1}\varepsilon+\left(\tfrac12+sF\right)\varpi^{-2}v_s\right]\tau_\vartheta-\varepsilon\left(x_\vartheta\,\partial_t\mathcal K[G_s]+\tau_\vartheta\,\partial_x\mathcal K[G_s]\right).\qquad\mathrm{(14)}
```

The derivatives of $`\mathcal K[G_s]`$ at the seabed are boundary terms $`K\rho_s`$, $`K\rho_s^+`$ and integrals of the same kind as $`k_s`$. So no function is composed with an unknown function, except the smooth functions $`K`$ and $`\varpi`$. Hence

> (R) the map $`(\rho_s,\sigma,\varepsilon)\mapsto b_s`$ is of class $`C^1`$ from $`C^{k,1}\times C^{k,1}\times[0,\varepsilon_0]`$ to $`C^{k-1,1}`$, on bounded intervals of $`\vartheta`$.

(The spaces $`C^{k,1}`$ on an interval are Banach algebras, and composition from the left with a smooth function is a smooth map on them. For the integrals put $`\vartheta'=\vartheta+\xi`$, $`0\le\xi\le2h`$. For each $`\xi`$ the integrand $`K(x(\vartheta),\sigma(\vartheta+\xi),\tau(\vartheta))\,\rho_s(\vartheta+\xi)\,\sigma'(\vartheta+\xi)`$, and the same expression with a derivative of $`K`$, is a $`C^1`$ map into $`C^{k-1,1}`$. The bounds and the remainders are uniform in $`\xi`$, because the translation by $`\xi`$ is linear and bounded. Then integrate over $`\xi`$.)

Suppose that $`\rho_s=0`$ and $`\sigma=\vartheta`$ for $`\vartheta\le0`$. Then $`b_s=0`$ for $`\vartheta\leq-2h`$. Sum (13) over the shifts $`\vartheta-2hi`$, $`i\ge1`$. Because $`\sigma'+2\rho_s'=1`$ on the far left, (13) is equivalent to

```math
\sigma'+2\rho_s'=1-2\varepsilon\,\mathcal S\,b_s,\qquad\mathcal Sb(\vartheta)=\sum_{i\geq1}b(\vartheta-2hi).\qquad\mathrm{(15)}
```

The value of $`\mathcal Sb_s`$ at $`\vartheta`$ uses $`\rho_s`$ and $`\sigma`$ only up to $`\vartheta`$.

**6.3 The seabed is chosen so that $`s=+1`$ is silent.** Unknowns: $`\delta\in C^{k,1}`$ with support in $`[0,4h]`$, and a number $`\kappa`$ near $`\kappa_0`$. Put $`\rho=-\kappa\zeta+\delta`$ and $`\lambda=1/(1+2\kappa)`$. For $`\vartheta\ge4h`$ we have $`\rho=-\kappa(\vartheta-\vartheta_0)`$ with $`\vartheta_0=4h-e`$. Let $`\mathrm{St}=\mathrm{St}_{\varepsilon,\kappa}`$ be the solution of

```math
\mathrm{St}''=\tfrac34\varepsilon^2\varpi^{-4}\,\mathrm{St},\qquad\mathrm{St}(\vartheta_0)=0,\quad\mathrm{St}'(\vartheta_0)=-\kappa\lambda .
```

The functions $`v(x,t)=2\,\mathrm{St}(x)`$ solve (10) and do not depend on $`t`$. They are the static fields $`q=c_1r+c_2/r`$. At $`\varepsilon=0`$, $`\mathrm{St}(y)=-\kappa\lambda(y-\vartheta_0)`$. If $`y=\sigma(\vartheta)=\vartheta+2\kappa(\vartheta-\vartheta_0)`$, this is equal to $`-\kappa(\vartheta-\vartheta_0)`$.

Let $`\chi\in C^\infty(\mathbb R)`$ be nondecreasing with $`\chi=0`$ for $`\vartheta\le4h`$ and $`\chi=1`$ for $`\vartheta\ge5h`$. Put

```math
\rho_+=(1-\chi)\rho+\chi\,\mathrm{St}(\sigma).\qquad\mathrm{(16)}
```

Then (15) for $`s=+1`$, integrated from $`\vartheta=0`$, is the equation

```math
\sigma+2(1-\chi)\rho+2\chi\,\mathrm{St}(\sigma)+2\varepsilon\int_0^\vartheta\mathcal Sb_+=\vartheta\qquad\mathrm{(17)}
```

for $`\sigma`$ in the closed affine subspace $`\{\sigma\in C^{k,1}[-4h,12h]:\ \sigma=\vartheta\text{ on }[-4h,0]\}`$. On this subspace $`b_+=0`$ for $`\vartheta\le-2h`$, so the sum $`\mathcal Sb_+`$ is finite, and the left side of (17) minus $`\vartheta`$ vanishes for $`\vartheta\le0`$. At $`\varepsilon=0`$ and $`\delta=0`$, $`\kappa=\kappa_0`$ it has the solution $`\sigma=\vartheta+2\kappa_0\zeta`$. The derivative of the left side with respect to $`\sigma`$ at $`\varepsilon=0`$ is the multiplication by $`1-2\chi\kappa\lambda=1-\chi(1-\lambda)\geq\lambda>0`$. This is an isomorphism of the space of functions in $`C^{k,1}[-4h,12h]`$ that vanish on $`[-4h,0]`$. By (R) and the implicit function theorem, (17) has a unique solution $`\sigma=\sigma[\delta,\kappa,\varepsilon]\in C^{k,1}`$ near the first one, for small $`\delta`$, $`\kappa-\kappa_0`$, $`\varepsilon`$, and it depends on them in a $`C^1`$ way. (Small $`\delta`$ is meant in $`C^{k,1}`$.) At $`\varepsilon=0`$,

```math
\sigma=\vartheta-2\rho,\qquad\rho_+=\rho,\qquad\tau_\vartheta=(\rho^+-\rho)'.\qquad\mathrm{(18)}
```

Because $`1+2\kappa\zeta'\ge1-2\kappa\eta>0`$, $`\sigma'`$ is positive. So $`\sigma`$ defines a subcritical seabed.

*Flatness on the right.* For $`\vartheta\ge5h`$ the field $`v_+`$ is static at the seabed point with the label $`\vartheta`$, because $`G_+=\mathrm{St}`$ on $`[\sigma(\vartheta),\sigma(\vartheta+2h)]`$. So $`\partial_tv_+=0`$ in (11). The factor of $`\tau'`$ in (11) is close to $`1+2\,\mathrm{St}'=\lambda\ne0`$. So $`\tau'=0`$ there: the seabed is flat for $`\vartheta\geq5h`$ (and we continue it as a flat seabed to $`r=\infty`$), with a depth $`H'[\delta,\kappa,\varepsilon]`$, and $`H'[\delta,\kappa,0]=h(1+2\kappa)`$.

**6.4 The other circular tide.** Take the same seabed and $`s=-1`$. Equation (15) for $`\rho_-`$ is linear. Put $`\rho_-=\rho_++\varepsilon e`$. Subtract the two equations (15):

```math
e'=\mathcal S\left(b_+-b_-\right),\qquad e=0\ \text{ for }\vartheta\leq0.\qquad\mathrm{(19)}
```

From (14),

```math
b_+-b_-=\left[2Fv_+-\varepsilon\left(\tfrac12-F\right)v_e\right]\varpi^{-2}\tau_\vartheta+\varepsilon^2\left(x_\vartheta\partial_t\mathcal K[E]+\tau_\vartheta\partial_x\mathcal K[E]\right),\qquad\mathrm{(20)}
```

where $`E(\sigma(\vartheta))=e(\vartheta)`$ and $`v_e=e+e^++\varepsilon^2\mathcal K[E]`$. The unknown $`e`$ is on the right side only with the factor $`\varepsilon`$. So (19) has a unique solution $`e=e[\delta,\kappa,\varepsilon]\in C^{k,1}[-4h,12h]`$ with $`e=0`$ on $`[-4h,0]`$, for small $`\varepsilon`$, which depends on its arguments in a $`C^1`$ way. At $`\varepsilon=0`$, by (18),

```math
e'=2F\,\mathcal S\left[(\rho+\rho^+)(\rho^+-\rho)'\right],\qquad\text{so}\qquad e'(\vartheta)=2F\,W[\rho](\vartheta)\ \text{ for }\vartheta\geq5h.\qquad\mathrm{(21)}
```

The second statement holds because $`(\rho^+-\rho)'=0`$ for $`\vartheta\ge4h`$, so that $`\mathcal S`$ contains all terms of (7).

**6.5 The conditions.** Let $`\varphi_1,\varphi_2`$ be the solutions of $`\varphi''=\frac34\varepsilon^2\varpi^{-4}\varphi`$ with $`\varphi_1=1,\varphi_1'=0`$ and $`\varphi_2=0,\varphi_2'=1`$ at the point $`\vartheta_0`$. For numbers $`c_1,c_2`$ put

```math
D=e-c_1\varphi_1(\sigma)-c_2\varphi_2(\sigma),\qquad z=D'\qquad\text{on }[5h,9h].
```

Choose $`\chi_1\in C_c^\infty((5h,9h))`$ with $`\sum_j\chi_1(\vartheta+2hj)=1`$ and define $`\mathcal Z\in C^{k-1,1}(\mathbb T)`$ by $`\mathcal Z=\sum_j(\chi_1z)(\cdot+2hj)`$. We solve the system

```math
\mathcal Z=0,\qquad D(6h)=0,\qquad H'=H\qquad\mathrm{(22)}
```

for $`\delta=\mathcal Rf`$, with $`f\in C^{k-1,1}(\mathbb T)`$ of mean value zero, and for the numbers $`c_1,c_2,\kappa`$.

*The case* $`\varepsilon=0`$: we have $`\varphi_1=1`$, $`\varphi_2=y-\vartheta_0`$, and $`\sigma'=1/\lambda`$ for $`\vartheta\geq4h`$. By (21) and Lemma 3 the system is

```math
2F\left(\kappa^2e_0+W\text{-terms}\right)-c_2(1+2\kappa)=0,\qquad e(6h)-c_1-c_2(\sigma(6h)-\vartheta_0)=0,\qquad h(1+2\kappa)=H,
```

where the first bracket is $`W[-\kappa\zeta+\mathcal Rf]`$. It has the solution $`f=0`$, $`\kappa=\kappa_0`$, $`c_2=2F\kappa_0^2e_0/(1+2\kappa_0)`$, and a suitable $`c_1`$. The derivative of the left sides at this solution, in the direction $`(\dot f,\dot c_1,\dot c_2,\dot\kappa)`$, is

```math
\left(2F(\dot f-c(\dot f))-(1+2\kappa_0)\dot c_2+C_1\dot\kappa,\quad-\dot c_1+\ell(\dot f,\dot c_2,\dot\kappa),\quad2h\dot\kappa\right)
```

with a constant $`C_1`$ and a bounded functional $`\ell`$. (The derivative of $`W`$ in $`\kappa`$ at $`-\kappa\zeta`$ is a constant function, because $`W[-\kappa\zeta]=\kappa^2e_0`$. The map $`\mathcal R`$ is kept fixed, with $`\kappa=\kappa_0`$ in its definition.) This is an isomorphism onto $`C^{k-1,1}(\mathbb T)\times\mathbb R\times\mathbb R`$: the third component gives $`\dot\kappa`$; in the first component the part with mean value zero gives $`\dot f`$, because $`F\neq0`$, and the mean value then gives $`\dot c_2`$; the second component gives $`\dot c_1`$. By the implicit function theorem (22) has a solution for every $`\varepsilon\in[0,\varepsilon_1]`$, with an $`\varepsilon_1>0`$, and it tends to the solution at $`\varepsilon=0`$ in $`C^{k-1,1}(\mathbb T)\times\mathbb R^3`$ when $`\varepsilon\to0`$.

**6.6 The conditions imply silence.** Let (22) hold. We show that $`z=0`$ on $`[5h,9h]`$ if $`\varepsilon`$ is small. The seabed is flat for $`\vartheta\ge5h`$. The field with the data $`E`$ is $`\varepsilon^{-1}(v_--v_+)`$. It satisfies (10), and there it satisfies $`\partial_t(\cdot)=0`$ at the seabed, by (11) with $`\tau'=0`$. The static fields satisfy the same equations. So the field with the data $`D\circ\sigma^{-1}`$ satisfies them too, and (13) reduces to

```math
z(\vartheta+2h)-z(\vartheta)=\varepsilon^2x_\vartheta\,\partial_t\mathcal K[D\circ\sigma^{-1}],\qquad5h\le\vartheta\leq7h .
```

The right side is bounded by $`C\varepsilon^2\sup|D|`$, and $`\sup|D|\le4h\sup|z|`$ because $`D(6h)=0`$. The suprema are over $`[5h,9h]`$. For $`\vartheta\in[5h,7h]`$, $`\mathcal Z=0`$ says $`\chi_1(\vartheta)z(\vartheta)+\chi_1(\vartheta+2h)z(\vartheta+2h)=0`$, with $`\chi_1(\vartheta)+\chi_1(\vartheta+2h)=1`$. So

```math
|z(\vartheta)|=\chi_1(\vartheta+2h)\,|z(\vartheta+2h)-z(\vartheta)|\le C'\varepsilon^2\sup|z| ,
```

and the same bound holds for $`z(\vartheta+2h)`$ with another constant. So $`\sup|z|\leq C''\varepsilon^2\sup|z|`$, and $`z=0`$ for small $`\varepsilon`$. Hence $`D=0`$ on $`[5h,9h]`$.

So $`G_-=G_++\varepsilon E`$ is a static function on $`[\sigma(5h),\sigma(9h)]`$. By the domain of dependence, $`v_-`$ is static in the part of the fluid above the seabed points with labels in $`[5h,7h]`$. This part contains a neighbourhood of a vertical line $`x=x(\vartheta_1)`$ with $`5h< \vartheta_1<7h`$. The formula (12) defines $`P_-`$ up to this line. Near the line $`P_-=c_1^-r+c_2^-/r`$. For larger $`x`$ we define $`P_-`$ by this expression. It solves (4) over the flat seabed. In the same way $`P_+=c_1^+r+c_2^+/r`$ beyond the line. Over the flat top, $`P_\pm=r`$ for all smaller $`r`$, down to the centre. So $`P_\pm`$ are solutions of (4) for all $`r`$, and they are independent of $`t`$ beyond the flank.

**6.7 End of the proof.** The tide outside has the amplitude $`c_1^s=\frac12(P_s/r+\partial_rP_s)`$, evaluated on the flat outer seabed. When $`\varepsilon\to0`$, at bounded $`x`$, $`P_s/r\to1`$ and $`\partial_rP_s\to1+(1-sF)\,2\,\mathrm{St}'=1-(1-sF)(1-\lambda_0)`$ with $`\lambda_0=h/H`$. So

```math
c_1^s\to1-\tfrac12(1-sF)\left(1-\tfrac hH\right)>0 ,
```

because $`1-sF<2`$. So we can divide by $`c_1^s`$. For a tide $`a\cdot x=\alpha_+re^{i\theta}+\alpha_-re^{-i\theta}`$ the function

```math
p=\frac{\alpha_+}{c_1^+}P_+e^{i\theta}+\frac{\alpha_-}{c_1^-}P_-e^{-i\theta}
```

solves (1). Outside, $`p-a\cdot x`$ is a multiple of $`e^{\pm i\theta}/r`$, which decays and does not depend on $`t`$. So the seamount is silent for every tide $`a`$.

The functions $`\sigma`$ and $`G_\pm`$ are of class $`C^{k,1}`$. The function $`x(\vartheta)`$ is of class $`C^{k,1}`$ and $`x_\vartheta\ge c>0`$, so its inverse is of class $`C^{k,1}`$ too. So $`\tau`$ is a $`C^{k,1}`$ function of $`r`$, and $`P_\pm`$ is of class $`C^{k,1}`$. For $`\vartheta\le-2h`$, that is $`x\le-h`$, the seabed is the flat top at the depth $`h`$. The flank ends at the label $`5h`$, so its width is bounded for $`\varepsilon\to0`$. The seabed tends in $`C^{k,1}`$, as a curve with the parameter $`\vartheta`$, to the curve (6) with $`\sigma=\vartheta+2\kappa_0\zeta`$, and $`\zeta`$ is as close to $`Z(\cdot-a)`$ in $`C^1`$ as desired. This is (3). The radius $`R_0=1/\varepsilon_1`$ depends on $`F,h,H,k`$ and $`\zeta`$. $`\square`$

## 7. Remarks

1. **Why rotation is the difficulty.** For $`F=0`$ the two equations (11) are the same and $`e=0`$. For large $`R`$ every silent straight ridge can then be bent to a silent ring, after a change of its profile of the order $`1/R`$, for one circular tide and hence for all. For $`F\ne0`$ the first difference between the two circular tides is $`2FW[\rho]`$. So the seabed must satisfy $`W=\text{const}`$ in the limit. A silent straight ridge with a different $`\rho`$ gives a round seamount whose internal tide, measured in the same way as in remark 4, is at most of the order $`F/R`$, and in general it is of this order.
2. **Topography on the flat top.** A second topography on the flat top does not disturb the silence if its own silent pressure, for the depth $`h`$, is exactly $`a\cdot x`$ outside a disc on the top. The topographies of Theorem 2 have this property for their tides, so they can be put there. The seamounts of Theorem 3 do not have it. Outside such a seamount the pressure contains a term $`c_2e^{is\theta}/r`$. It does not depend on depth, but the outer flank is not made for it. So one seamount of Theorem 3 on the top of another one is not silent in general. For $`F\ne0`$ a topography of Theorem 2 is silent for one circular tide only, so the combined seamount is silent for this circular tide only.
3. **One frequency.** The scaled depth depends on $`\omega`$. A seamount of Theorem 3 is silent for all tides of one frequency, for example M$`_2`$. Theorem 8 in `PROOF-GENERAL.md` gives seamounts that are silent for two frequencies.
4. **Other rotation rates.** Take a seamount of Theorem 3 for the value $`F_0`$ and use it, with the same scaled depth, for another $`F`$. In (14) the numbers $`s`$ and $`F`$ occur only in the product $`\phi=sF`$. By (15) the part of the outer field that depends on $`t`$ is $`\varepsilon(N_0+\phi N_1)+O(\varepsilon^2)`$, where $`N_0,N_1`$ do not depend on $`\phi`$. It vanishes for $`\phi=\pm F_0`$. So $`N_0`$ and $`N_1`$ are of the order $`\varepsilon`$, and for each other $`F`$ the part that depends on $`t`$ is of the order $`R^{-2}`$, measured at the flank and relative to the tidal current. This field can contain incoming waves. Let $`q`$ be its difference (after division by $`c_1`$) from the solution with outgoing waves only, if that solution exists. By the flux identity in the proof of Lemma 1 the outgoing and the incoming energy of $`q`$ are equal. The incoming part of $`q`$ is of the order $`R^{-2}`$. So the outgoing part is too, and the internal tide for each other $`F`$ is of the order $`R^{-2}`$ only.
5. **Outside this file.** Steeper (supercritical) seabeds, stratification that changes with depth, friction and two frequencies are in `PROOF-GENERAL.md`. Nonlinear effects are in `nonlinear/NONLINEAR.md`. Explicit values for the radius in Theorem 3 are in `radius/RADIUS.md`.
