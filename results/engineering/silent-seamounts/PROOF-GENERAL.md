# Silent seamounts beyond the first model: proofs

Status: not peer reviewed.

This file continues `PROOF.md`. That file treats one tidal frequency, a constant buoyancy frequency $`N`$, seabeds that are less steep than the wave rays, and no friction. Here these four restrictions are removed one by one. The numbering of the theorems continues. The equations (1) to (22) are in `PROOF.md`.

| question | answer | where |
|---|---|---|
| Does the size limit hold when $`N`$ changes with depth, and for steep seabeds? | Yes. For steep seabeds: if the seabed has bounded curvature, the solution is $`C^1`$ up to the seabed, and the tidal current does not go to and fro on one line | Theorem 4 |
| Are there silent seabeds that are steeper than the wave rays? | Yes, without rotation, or for one circular tide | Theorem 5 |
| Can a silent seabed be a hill without a moat? | Yes, in the same two cases, for constant $`N`$ | Theorem 5 |
| Does exact silence survive friction? | No, never. The power that the seabed takes is at most proportional to the friction | Theorem 6 |
| Are there silent seamounts for all tides when $`N`$ changes with depth? | Yes. Each wide smooth seamount becomes silent after a very small correction of the seabed around it | Theorem 7 |
| Can one seamount be silent for two tidal frequencies? | Yes, with rotation and constant $`N`$, for all tidal ellipses of both. The seabed has any finite number of continuous derivatives | Theorem 8 |
| Is the size limit of Theorem 1 sharp for all tides together when the Earth rotates? | Not for families of round seamounts that depend analytically on a parameter, together with their solutions, and that start from the flat sea floor: these need twice the radius | Theorem 9 |

## 1. The model with a stratification that changes with depth

The notation is the one of `PROOF.md`. The buoyancy frequency $`N(z)`$ is a positive function of depth with $`|f|< \omega< \min N`$. It is defined down to the deepest point of the seabed. Put

```math
c(z)=\sqrt{\frac{N(z)^2-\omega^2}{\omega^2-f^2}},\qquad t=\int_0^zc\,dz',\qquad \beta=\frac1c .
```

The slope of the wave rays is $`1/c`$. So $`|t|`$ is the horizontal distance that a ray travels between the surface and the depth $`z`$. The seabed is $`z=-d(x)`$, or $`t=\tau(x)`$. $`D`$ is the depth of the flat sea floor, and $`H=\int_{-D}^0c\,dz`$ is its value of $`|t|`$. The momentum equations, the buoyancy equation and the continuity equation of `PROOF.md`, section 1, give

```math
\partial_t(\beta p_t)=\beta\,\Delta p\ \ (\tau< t<0),\qquad p_t=0\ \ (t=0),\qquad p_t+(\nabla p-iF\hat z\times\nabla p)\cdot\nabla\tau=0\ \ (t=\tau).\qquad\mathrm{(23)}
```

(The vertical part of continuity is $`\partial_z(c^{-2}p_z)=\Delta p`$, and $`\partial_z=c\,\partial_t`$.) The weak form is the one of `PROOF.md` with the weight $`\beta(t)\,dx\,dt=dx\,dz`$. For constant $`N`$, (23) is (1).

The function $`a\cdot x`$ solves the first two equations in (23) for each $`N(z)`$. The vertical modes $`\varphi_n(z)`$, $`n\geq0`$, of the flat sea floor solve $`(c^{-2}\varphi')'=-k_n^2\varphi`$ with $`\varphi'=0`$ at $`z=0`$ and at $`z=-D`$. They are orthogonal in $`L^2(dz)`$, $`\varphi_0=1`$, $`k_0=0`$, and $`0< k_1< k_2< \dots`$ The definition of a silent topography, Lemma 1 and its proof do not change. Lemma 1 does not need a subcritical seabed.

For an axisymmetric seabed and $`p=P(r,\cdot)e^{is\theta}`$, $`s=\pm1`$, $`\sigma=sF`$, the equations are

```math
\partial_z(c^{-2}P_z)=P_{rr}+\frac{P_r}r-\frac P{r^2},\qquad P_z=0\ (z=0),\qquad c^{-2}P_z=d'(r)\Big(P_r-\sigma\frac Pr\Big)\ (z=-d(r)).\qquad\mathrm{(24)}
```

**Two solutions with the same $`\sigma`$.** Let $`P`$ and $`Q`$ solve (24). Then

```math
\mathcal W(P,Q)=r\int_{-d}^0(P_rQ-PQ_r)\,dz\quad\text{does not depend on }r.\qquad\mathrm{(25)}
```

*Proof.* $`\frac{d}{dr}\mathcal W`$ is the sum of $`\int\left[(rP_r)_rQ-(rQ_r)_rP\right]dz=r[c^{-2}(P_zQ-PQ_z)]_{-d}^0`$ and of $`rd'(P_rQ-PQ_r)`$ at the seabed. By the seabed condition the first term is $`-rd'[(P_r-\sigma P/r)Q-(Q_r-\sigma Q/r)P]`$. The sum is zero. $`\square`$

## 2. The size limit

**Theorem 4.** Let $`N\in C^1`$, and let an isolated topography be silent for the tide $`a\neq0`$. Let it be not flat. Let $`K`$ be the support of $`d-D`$ together with the bounded holes of this set. Then $`K`$ contains a disc of radius $`H`$ in each of these cases:

* (i) $`\tau`$ has a Lipschitz constant smaller than 1 (subcritical seabed);
* (ii) $`\tau\in C^{1,1}`$ with any steepness, the silent solution is $`C^1`$ up to the seabed, and the vector $`b=a-iF\hat z\times a`$ is not a complex multiple of a real vector.

*Remark on (ii).* The current $`\mathbf u_h`$ of the tide is proportional to $`b`$. So (ii) excludes only tides whose current goes to and fro on one line. It covers each topography that is silent for all tides, because then $`a`$ can be a circular tide.

The proof uses one lemma. It replaces the theorem of Holmgren and John, which needs analytic coefficients.

**Lemma 5.** Let $`\gamma>0`$ be a Lipschitz function on $`[-H,H]`$, $`\varsigma\ge1`$ and $`x_0\in\mathbb R^2`$. Let $`v\in L^2_{loc}`$ be a weak solution of $`\partial_t(\gamma v_t)=\gamma\Delta v`$ in the double cone $`C_\varsigma=\{|t|< H-\varsigma|x-x_0|\}`$, and let $`v=0`$ near the axis $`x=x_0`$. Then $`v=0`$ in $`C_\varsigma`$.

*Proof.* The coefficient does not depend on $`x`$. So we can smooth $`v`$ in $`x`$ by a convolution, and it is sufficient to treat functions that are smooth in $`x`$ and, by the equation, twice differentiable in $`t`$ in a slightly smaller cone. Let $`v_m(\varrho,t)`$ be the coefficients of the Fourier series of $`v`$ in the angle around $`x_0`$, with $`\varrho=|x-x_0|`$. Then

```math
\partial_\varrho^2v_m+\frac{\partial_\varrho v_m}\varrho-\frac{m^2v_m}{\varrho^2}=\partial_t^2v_m+\frac{\gamma'}\gamma\,\partial_tv_m .
```

We use $`\varrho`$ as the time. Let $`\varrho\geq\varrho_0>0`$ and $`E(\varrho)=\frac12\int_{|t|< H-\varsigma\varrho}(|\partial_\varrho v_m|^2+|\partial_tv_m|^2+|v_m|^2)\,dt`$. The interval shrinks with the speed $`\varsigma\ge1`$, so the end points give a contribution that is not positive. Hence $`E'\le C(\varrho_0,m)E`$. For small $`\varrho`$ we have $`E=0`$. So $`v_m=0`$ for all $`m`$. $`\square`$

**Proof of Theorem 4 (i).** Let $`K`$ contain no disc of radius $`H`$. The five steps in `PROOF.md`, section 3, apply with these changes. In step 1 the modes are $`\varphi_n`$. In steps 1 and 2 put $`u=\beta p_t`$. By (23), $`\partial_t(\beta^{-1}u_t)=\beta^{-1}\Delta u`$. Continue $`p`$ and $`\beta`$ as even functions and $`u`$ as an odd function of $`t`$. Use Lemma 5 with $`\gamma=\beta^{-1}`$, $`\varsigma=1`$ in place of the theorem of Holmgren and John. Step 4 is the energy inequality for (23) in a backward cone. $`\square`$

**Proof of Theorem 4 (ii).** Let $`U`$ be the unbounded component of the complement of the support of $`d-D`$, $`K=\mathbb R^2\setminus U`$.

*Step 1: cones with a contact point.* For $`x_0\in U`$ let

```math
\varsigma(x_0)=\max\Big(1,\ \sup_{x\ne x_0}\frac{\tau(x)+H}{|x-x_0|}\Big).
```

This is finite, because $`\tau=-H`$ near $`x_0`$. The double cone $`C_{\varsigma(x_0)}`$ around $`x_0`$ has no point of the seabed, because $`\tau(x)\le-H+\varsigma|x-x_0|`$. As before, $`u=\beta p_t`$ vanishes near its axis. By Lemma 5, $`p`$ does not depend on $`t`$ in this cone. The set $`\Omega=\bigcup_{x_0\in U}\{|x-x_0|< H/\varsigma(x_0)\}`$ is open and connected, and it contains $`U`$. For $`x\in\Omega`$ put $`p_b(x)=p(x,0)`$. Then $`p_b`$ is harmonic in $`\Omega`$, $`p=p_b`$ in all these cones, and $`p_b-a\cdot x\to0`$ at infinity. Let $`B=\nabla p_b-iF\hat z\times\nabla p_b`$. This is a real analytic complex vector field in $`\Omega`$, and $`B\to b`$ at infinity.

*Step 2: there is no contact.* Suppose that the open set $`O=\{x_0\in U:\varsigma(x_0)>1\}`$ is not empty. For $`x_0\in O`$ the supremum is attained at a point $`x_1\in K`$. Then $`\tau(x)-\varsigma|x-x_0|`$ has a maximum at $`x_1`$, so $`\nabla\tau(x_1)=\varsigma e`$ with $`e=(x_1-x_0)/|x_1-x_0|`$. The seabed point over $`x_1`$ is on the boundary of the cone, and $`x_1\in\Omega`$ because $`\tau(x_1)<0`$. The solution is $`C^1`$ up to the seabed, so at this point $`p_t=0`$ and $`\nabla p=\nabla p_b(x_1)`$. The seabed condition in (23) gives

```math
B(x_1)\cdot\nabla\tau(x_1)=0,\qquad\nabla\tau(x_1)\ne0.\qquad\mathrm{(26)}
```

So the real vectors $`\mathrm{Re}\,B(x_1)`$ and $`\mathrm{Im}\,B(x_1)`$ are parallel: $`J(x_1)=0`$ with $`J=\mathrm{Im}(B_1\bar B_2)`$. Let $`W`$ be the set of all contact points $`x_1`$ that belong to points $`x_0\in O`$. The equality $`x_0=x_1-(\tau(x_1)+H)\nabla\tau(x_1)/|\nabla\tau(x_1)|^2`$ shows that $`O`$ is the image of $`W`$ under a map that is locally Lipschitz, because $`\tau\in C^{1,1}`$ and $`|\nabla\tau|>1`$ on $`W`$. $`O`$ is open and not empty, so $`W`$ is not a null set. The function $`J`$ is real analytic in the connected set $`\Omega`$ and vanishes on $`W`$, so $`J=0`$ in $`\Omega`$. At infinity this gives $`\mathrm{Im}(b_1\bar b_2)=0`$. Then $`b`$ is a complex multiple of a real vector, and this case is excluded. So $`O`$ is empty, and $`\varsigma=1`$ on $`U`$.

*Step 3: near the surface.* Suppose that $`K`$ contains no disc of radius $`H`$. As in `PROOF.md`, there is $`\delta>0`$ with $`\mathrm{dist}(x,U)\leq H-\delta`$ for all $`x`$. The cones with $`\varsigma=1`$ cover all points with $`|t|< \delta`$. So $`p=p_b`$ is harmonic in the whole plane there, and $`p=a\cdot x`$ for $`|t|< \delta`$.

*Step 4: from the surface to the seabed.* Let $`T\le-\delta`$ be the infimum of all levels $`T'<0`$ for which $`p=a\cdot x`$ in all fluid points with $`t>T'`$. Consider the open set $`G=\{x:\tau(x)>T\}`$. Over $`G`$ the solution is $`a\cdot x`$ near the seabed, so $`b\cdot\nabla\tau=0`$ in $`G`$. The real part or the imaginary part of $`b`$ is a nonzero real vector $`b'`$, and $`\tau`$ is constant on the segments of $`G`$ that are parallel to $`b'`$. Let $`G`$ be not empty. If a segment of $`G`$ in this direction has an end point, then $`\tau=T`$ at the end point, and this contradicts $`\tau>T`$ on the segment. So all these segments are full lines, and $`\tau=-H`$ far away on them. Hence $`\tau=-H>T`$ on $`G`$. At a boundary point of $`G`$ we would have $`\tau=T\neq-H`$, and this contradicts the continuity. So $`G`$ is the whole plane, and the seabed is flat.

It remains to exclude that $`G`$ is empty and the seabed is not flat. In this case $`\max\tau\leq T`$. If $`\max\tau< T`$, the energy inequality in backward cones extends $`p=a\cdot x`$ from $`t>T`$ to $`t>\max\tau`$. This contradicts the choice of $`T`$. So $`\max\tau=T`$. At the points with $`\tau=T`$ we have $`\nabla\tau=0`$. So there is $`\epsilon>0`$ with $`|\nabla\tau|\le\frac12`$ at all points with $`\tau>T-2\epsilon`$. Let $`(x,t)`$ be a fluid point with $`T-\epsilon< t\le T`$. We claim that the cone $`\{|y-x|\leq t'-t,\ t'\le T+\epsilon\}`$ is in the fluid. If not, there is a segment in it from $`(x,t)`$ to a first seabed point $`(y,t')`$. There $`\tau\geq t>T-\epsilon`$, so $`|\nabla\tau|\le\frac12`$, but the segment goes up at a slope of at least 1 and meets the graph of $`\tau`$ from above, which needs $`|\nabla\tau|\geq1`$. This is a contradiction. The energy inequality in this cone gives $`p=a\cdot x`$ at $`(x,t)`$. So $`T`$ is not the infimum. $`\square`$

## 3. Hills without a moat, and steep seabeds

**Theorem 5.** Let $`s=\pm1`$ and $`\sigma=sF`$. "Silent" means here: silent for the circular tide $`re^{is\theta}`$, and for $`F=0`$ silent for every tide. Let $`N`$ be given to a depth a little below $`D`$, because some of these seabeds have a shallow moat.

* (a) Let $`N\in C^\infty`$. For each radius $`\varrho>0`$ there is a family of smooth axisymmetric silent topographies that are not flat and that are flat for $`r\geq\varrho+H`$.
* (b) Let $`N`$ be constant. In (a) the topography can be a hill without a moat: $`\tau>-H`$ for $`r< \varrho+H`$ and $`\tau=-H`$ for $`r\ge\varrho+H`$.
* (c) Let $`N\in C^\infty`$. For each $`S>0`$ and each $`\epsilon>0`$ there is a smooth axisymmetric silent topography with $`|\tau+H|< \epsilon`$ and $`\max|\tau'|>S`$. So silent seabeds can be steeper than the wave rays by any factor.

*Proof of (a).* The proof of Theorem 2 applies: let $`q\,e^{i\theta}`$ solve $`\partial_t(\beta q_t)=\beta\Delta q`$ for $`t\leq0`$ with the same data at $`t=0`$. The speed is 1, and $`q`$ is smooth. For the last step: if $`\tau\equiv-H`$ then $`q_t(\cdot,-H)=0`$, so for each $`k`$ the Hankel transform of $`q(\cdot,0)`$ times $`\psi_k'(-H)`$ is zero, where $`(\beta\psi_k')'=-k^2\beta\psi_k`$, $`\psi_k(0)=1`$, $`\psi_k'(0)=0`$. $`\psi_k'(-H)`$ is an entire function of $`k`$ and not zero, so the data are zero. $`\square`$

*Proof of (b).* Let $`\psi\in C_c^\infty(\mathbb R^2)`$ be radial, positive for $`|x|< \varrho`$, zero for $`|x|\geq\varrho`$, and with a negative radial derivative for $`0<|x|< \varrho`$. Let $`g=\frac1{2\pi}\log|x|*\psi`$, so $`\Delta g=\psi`$, and let $`G`$ solve $`G_{tt}=\Delta G`$ with $`G=g`$, $`G_t=0`$ at $`t=0`$. Put $`q=\partial_rG`$. Then $`q\,e^{is\theta}`$ solves the wave equation, it is smooth, and by Newton's theorem $`q=c_0/r`$ for $`r>\varrho+|t|`$ with a constant $`c_0`$. Such a term is permitted in the definition of a silent topography. So $`P=r+\eta q`$ and the equation (5) of `PROOF.md` give a smooth silent topography for small $`\eta>0`$, with $`\tau=-H`$ for $`r\geq\varrho+H`$. We show $`\tau>-H`$ for $`r< \varrho+H`$. With $`T=|t|`$ we have

```math
G_T(x,T)=\frac1{2\pi}\int_{|x-y|< T}\frac{\psi(y)\,dy}{\sqrt{T^2-|x-y|^2}},\qquad \tau'=\frac{\eta\,\partial_rG_T(r,|\tau|)}{1-\sigma+\eta(q_r-\sigma q/r)} .
```

*Near the edge.* Let $`T`$ be in a small interval around $`H`$ and $`x=(r,0)`$ with $`\varrho+T-\epsilon< r< \varrho+T`$. The integral for $`\partial_rG_T`$ contains $`\partial_1\psi(y)`$ in place of $`\psi(y)`$. The points $`y`$ with $`|y|< \varrho`$ and $`|x-y|< T`$ have $`y_1>0`$ when $`\epsilon< \varrho`$, so $`\partial_1\psi(y)<0`$. Hence $`\partial_rG_T<0`$ there. *Away from the edge.* For $`r\le\varrho+T-\epsilon/2`$ the function $`G_T`$ has a positive lower bound, because $`\psi>0`$ on a part of the domain of integration. By (5), $`\tau+H=\eta\,G_T(r,H)/(1-\sigma)+O(\eta^2)`$ uniformly. So for small $`\eta`$ it is positive for $`r\leq\varrho+H-\frac34\epsilon`$. For larger $`r`$ we follow the solution of (5) from $`r=\varrho+H`$ inwards. As long as $`r< \varrho+|\tau|`$, we have $`\tau'<0`$, so $`\tau`$ increases inwards. At $`r=\varrho+H`$, $`\tau=-H`$. If $`\tau=-H`$ for some $`r< \varrho+H`$ close to the edge, then $`r< \varrho+|\tau|`$ and $`\tau'(r)<0`$. So $`\tau+H`$ can only change from positive to negative values when $`r`$ increases, and if $`\tau(r_*)\leq-H`$ for an $`r_*< \varrho+H`$ near the edge then $`\tau'<0`$ from $`r_*`$ on and $`\tau<-H`$ at $`r=\varrho+H`$, a contradiction. $`\square`$

*Proof of (c).* Let $`\varrho>H+2`$, $`\phi\in C_c^\infty(-1,1)`$ and $`0< \delta<1`$. Take the data $`q(r,0)=\delta\,\phi((r-\varrho)/\delta)`$, $`q_t(r,0)=0`$ and $`P=r+q`$. Put $`q=(\beta(0)/\beta(t))^{1/2}r^{-1/2}u`$. Then $`u_{tt}=u_{rr}-Vu`$ with a function $`V`$ that is bounded for $`r\geq1`$, $`|t|\leq H+\ell`$, where $`\ell>0`$ is a small fixed number and $`\delta+\ell\leq1`$. By the finite speed of propagation $`u=0`$ for $`r< \varrho-\delta-|t|`$, and this number is larger than 1. So $`Vu`$ is not zero only where $`r\ge1`$. At $`t=0`$, $`u_t=\frac{\beta'(0)}{2\beta(0)}u_0`$, because $`q_t=0`$. Now d'Alembert's formula and Gronwall's lemma give, with $`T=|t|`$,

```math
u=\tfrac12\left[u_0(r-T)+u_0(r+T)\right]+w,\qquad|w|+|w_r|+|w_t|\le C\delta,\qquad u_0(r)=r^{1/2}\delta\,\phi((r-\varrho)/\delta).
```

(The data $`u_t=O(\delta)`$ have a support of length $`O(\delta)`$. So they add $`O(\delta^2)`$ to $`u`$ and $`O(\delta)`$ to its derivatives. The integral of $`Vu`$ over the backward triangle is $`O(\delta^2)`$, and the integral along one ray is $`O(\delta)`$, because $`|u|=O(\delta)`$.) For $`T`$ near $`H`$ there are two separate rings, near $`r=\varrho+T`$ and near $`r=\varrho-T>1`$. In them $`q_r=\frac12\kappa_\pm\phi'(\xi)+O(\delta)`$ with $`\xi=(r\mp T-\varrho)/\delta`$ and positive numbers $`\kappa_\pm`$, and $`q_t=\pm q_r+O(\delta)`$. The other values of $`q_r`$ and $`q_t`$ are $`O(\delta)`$. Equation (5) becomes

```math
\tau'=\mp\frac{q_r}{1-\sigma+q_r}+O(\delta)\ \text{ in the two rings},\qquad\tau'=O(\delta)\text{ elsewhere}.
```

Choose $`\phi`$ with $`\min\frac12\kappa_-\phi'=-(1-\sigma)\lambda`$, $`\lambda<1`$. Because $`\kappa_+< \kappa_-`$, the denominators are larger than a positive number, and the solution of (5) exists. In a ring $`\delta\,d\xi/dr=1\pm\tau'=(1-\sigma)/(1-\sigma+q_r)+O(\delta)>0`$. So the seabed crosses each ring completely, on a length $`O(\delta)`$, and there $`|\tau'|`$ takes the value $`\lambda/(1-\lambda)+O(\delta)`$. This is larger than $`S`$ for $`\lambda`$ near 1 and small $`\delta`$. The change of $`\tau`$ is $`O(\delta)`$. For $`r< \varrho-|t|-\delta`$ we have $`q=0`$, so the seabed is flat inside the inner ring. $`\square`$

The steep seabeds in (c) have one solution without waves. By Lemma 1 every other solution of finite energy with outgoing waves has no internal tide either.

## 4. Friction

**Theorem 6.** Let the seabed be a Lipschitz graph, isolated and not flat.

* (a) *Linear friction.* Let the momentum equations contain $`-r_u\mathbf u`$ and the buoyancy equation $`-r_bb`$, with $`r_u,r_b\ge0`$, not both zero. Let $`N`$ be real analytic. Then no tide $`a\ne0`$ has a solution that does not depend on depth outside a disc.
* (b) *Viscosity.* Let the equations contain $`\nu\nabla^2\mathbf u`$, with $`\nu>0`$, and $`\kappa\nabla^2b`$, with $`\kappa\geq0`$, and let the velocity be zero on the seabed. Let $`N`$ be real analytic. Then no tide $`a\neq0`$ has a solution that is, outside a disc, a barotropic tide with its Ekman layers: $`w=b=0`$, $`p=p_b(x)`$ and $`\mathbf u_h=\mathcal U(z)\nabla p_b`$. Here the matrix $`\mathcal U(z)`$ is the solution of the Ekman equations over the flat sea floor, with $`\mathcal U(-D)=0`$ and with the condition at the surface (no stress, or no velocity).
* (c) *Weak friction.* Let $`r_u=r_b=\rho\,\omega`$, and let the seabed be silent for the tide $`a`$ without friction. Then there is a constant $`C`$ such that, for $`0< \rho\leq\rho_0`$, the total power that the waves take from the tide (radiation and friction in the waves together) is at most $`C\rho`$.

*Proof of (a).* Put $`\omega_u=\omega+ir_u`$ and $`\omega_b=\omega+ir_b`$. The equations of `PROOF.md` become

```math
\partial_z\Big(\frac{p_z}{N^2-\omega_u\omega_b}\Big)=\frac{\omega_u}{\omega_b(\omega_u^2-f^2)}\Delta p,\qquad\mathbf u_h=-\frac{i\omega_u}{\omega_u^2-f^2}\Big(\nabla p-\frac{if}{\omega_u}\hat z\times\nabla p\Big).
```

The factor between $`p_{zz}`$ and $`\Delta p`$ is the product of

```math
\frac{\omega_u}{\omega_u^2-f^2}=\frac12\Big(\frac1{\omega_u-f}+\frac1{\omega_u+f}\Big)\quad\text{and}\quad\frac{N^2-\omega_u\omega_b}{\omega_b}=\frac{N^2}{\omega_b}-\omega_u .
```

The imaginary part of the first factor is negative if $`r_u>0`$; if $`r_u=0`$ the factor is positive. The imaginary part of the second factor is negative. So the argument of the product is in $`(-2\pi,0)`$, and the product is not a number in $`[0,\infty)`$. Hence the equation is elliptic, and $`p`$ is real analytic inside the fluid. If $`p_z=0`$ outside a disc, then $`p_z=0`$ in the whole fluid. So $`p=p(x)`$, $`\Delta p=0`$ in $`\mathbb R^2`$, and $`p-a\cdot x\to0`$ gives $`p=a\cdot x`$. Then $`w=0`$ and the seabed condition is $`(a-i\frac f{\omega_u}\hat z\times a)\cdot\nabla d=0`$. The vector is not zero because $`1\pm f/\omega_u\neq0`$. As in step 5 of the proof of Theorem 1, $`d`$ is constant. $`\square`$

*Proof of (b).* The linear equations with $`\nu>0`$ are an elliptic system (for $`\kappa=0`$, $`b`$ is a multiple of $`w`$) with coefficients that are analytic in $`z`$. So all fields are real analytic inside the fluid. Outside the disc $`\nabla\cdot\mathbf u=0`$ shows that $`p_b`$ is harmonic. (The part of $`\mathcal U`$ that is a multiple of the unit matrix is not identically zero. If it were, the equations would give a constant $`\mathcal U`$, and this contradicts $`\mathcal U(-D)=0`$.) The equations for $`\mathcal U`$ have constant coefficients, so $`\mathcal U(z)`$ is also defined for $`z<-D`$. By analyticity $`w=0`$, $`p_z=0`$ and $`\Delta p=0`$ in the whole fluid. So $`p=a\cdot x`$ everywhere, and $`\mathbf u_h=\mathcal U(z)a`$ outside the disc and hence in the whole fluid. The vector function $`\mathcal U(z)a`$ is analytic and not identically zero, because $`a\ne0`$ is its forcing. So its zeros in a bounded interval are isolated. On the seabed $`\mathcal U(-d(x))a=0`$ for all $`x`$. The function $`d`$ is continuous, so it is constant. $`\square`$

*Proof of (c).* With friction, the weak form is $`\mathcal A_\rho(p,\varphi)=\int[A\,p_z\varphi_z-(B\nabla p-iC\hat z\times\nabla p)\cdot\nabla\varphi]=0`$, where $`A,B,C`$ come from the frictionless coefficients by $`\omega\mapsto\omega(1+i\rho)`$. The numbers $`\mathrm{Im}A`$ and $`-\mathrm{Im}(B\pm C)`$ are positive and at least $`c_0\rho`$ (see the proof of (a)). Let $`P`$ be the silent solution, and write the solution with friction as $`P+q`$. Then $`\mathcal A_\rho(q,\varphi)=-\mathcal A_\rho(P,\varphi)=(\mathcal A_0-\mathcal A_\rho)(P,\varphi)`$. Outside the disc, $`P`$ does not depend on $`z`$ and is harmonic, so there the right-hand side is only a boundary term on the cylinder $`|x|=r_1`$, with zero mean. It follows that the right-hand side is at most $`C_1\rho\,\|\nabla_3\varphi\|_{L^2(|x|< r_1+1)}`$. By the lemma of Lax and Milgram there is one solution $`q`$ with finite $`\|\nabla_3q\|`$. The choice $`\varphi=\bar q`$ and the imaginary part give $`c_0\rho\|\nabla_3q\|^2\leq C_1\rho\|\nabla_3q\|`$. So $`\|\nabla_3q\|\le C_1/c_0`$, and the power that the forcing gives to $`q`$ is at most $`C\rho`$. This power is the sum of the dissipation in $`q`$ in each disc and of the flux out of this disc. $`\square`$

*Remark.* Over an ordinary subcritical seabed one expects that the same power tends to the positive power of the internal tide when $`\rho\to0`$. We did not prove this. The computed examples agree with it. The bound in (c) is not sharp in the computed examples: there the wave amplitude is proportional to $`\rho`$ and the radiated power to $`\rho^2`$ (`check_friction.py`). For $`\rho=10^{-3}`$ the amplitude is $`1\cdot10^{-3}`$ to $`3\cdot10^{-3}`$ of the amplitude of the ordinary flank.

## 5. Tools for wide seamounts

In sections 5 to 7, $`N\in C^\infty`$. The seamounts are

```math
d_L(r)=\bar D(r/L),\qquad\bar D\in C^\infty,\quad\bar D'\geq0,\quad\bar D=D_0\ (\rho\le\rho_0),\quad\bar D=D\ (\rho\geq1),\quad0< D_0< D.\qquad\mathrm{(27)}
```

So $`L`$ is the radius of the foot, $`D_0`$ is the depth of the flat top, and the slope is $`O(1/L)`$. For a seabed $`d=d_L+\gamma`$ let $`P^\sigma`$ be the solution of (24) with $`P^\sigma=r`$ over the flat top (near $`r=\frac12\rho_0L`$). We solve (24) in the direction of increasing $`r`$: it is a hyperbolic equation with the time $`r`$ on the interval $`-d(r)< z<0`$, and the end point moves slower than the waves. Over a flat ring, $`P^\sigma=\alpha r+\alpha'/r+w`$, where $`w=\sum_{n\ge1}w_n(r)\varphi_n`$ is the wave part. Its state is $`(w,w_r)`$, with the norms

```math
\|(w,w_r)\|_m^2=\sum_{n\ge1}k_n^{2m}\left(k_n^2|w_n|^2+|w_n'|^2\right),\qquad X^m=\{\|\cdot\|_m< \infty\}.
```

The state of a smooth solution over a flat ring is in all $`X^m`$: $`\partial_z(c^{-2}\partial_z)`$ of the solution is $`(\partial_r^2+r^{-1}\partial_r-r^{-2})`$ of it, so it satisfies the same conditions at $`z=0,-D`$ again. *The seabed is silent for all tides if the wave part is zero beyond all topography and $`\alpha\neq0`$, for $`\sigma=F`$ and for $`\sigma=-F`$.*

Over a slope the harmonic part and the wave part are coupled. So we use the full solution there. Let $`Z=\partial_r+(t\tau'/\tau)\partial_t`$. This field is tangent to the surface and to the seabed. Let $`[P]_m(r)`$ be the norm in $`L^2(\tau(r),0)`$ of $`P_r`$, $`P_t`$, $`P/r`$ and of their derivatives up to the order $`m`$ with respect to $`Z`$ and $`\partial_t`$. Over a flat ring $`[P]_m`$ is equivalent to $`\|(w,w_r)\|_m+|\alpha|+|\alpha'|/r^2`$, uniformly in $`L`$.

**Lemma 6 (energy).** (a) For the seabeds $`d_L`$, $`L\geq L_0`$, let $`P`$ solve (24) with a source $`S`$ in the equation and a source $`S_b`$ in the seabed condition. For $`r_a,r_b\in[\frac14\rho_0L,4L]`$, *in both directions* ($`r_b>r_a`$ or $`r_b< r_a`$),

```math
[P]_m(r_b)\leq C_m\Big([P]_m(r_a)+\Big|\int_{r_a}^{r_b}\|S\|_m\,dr\Big|+L^{1/2}\|S_b\|_{H^m(dr)}\Big),
```

where $`C_m`$ does not depend on $`L`$, $`r_a`$, $`r_b`$.
(b) Let $`\gamma\in C_c^\infty`$ have its support in rings of a fixed total width, and let $`\|\gamma\|_{C^\mu}`$ be small, with a fixed number $`\mu\ge2`$. Then the solution is a smooth function of $`\gamma`$, and the $`m`$-norms of the solution and of its derivatives with respect to $`\gamma`$ satisfy tame estimates with constants that do not depend on $`L`$.

*Proof.* (a) Use the coordinate $`t`$. Let $`E=\frac12\int_\tau^0\beta(P_r^2+P_t^2)dt`$ and $`M=\int_\tau^0\beta\,t\,P_rP_t\,dt`$. For the equation without the terms with $`1/r`$, integration by parts gives

```math
E'=\tfrac12\beta\tau'(P_r^2-P_t^2)|_\tau,\qquad M'=\tfrac12\beta|\tau|(P_r^2+P_t^2)|_\tau+O(E)+O(|\tau'|)(P_r^2+P_t^2)|_\tau .
```

With $`|\tau'|\leq C_0/L`$ and $`E^*=E-(C_1/L)M`$, $`C_1`$ large, the traces at the seabed have a good sign, and $`E^{*\prime}\le(C/L)E^*`$. For the direction of decreasing $`r`$ use $`E+(C_1/L)M`$. Add $`\int\beta(P/r)^2dt`$ to $`E`$. Then all terms with $`1/r=O(1/L)`$ give at most $`(C/L)E^*`$. So $`E`$ grows by a constant factor over a length $`O(L)`$. For the higher norms differentiate along the vector field $`Z`$. Its commutators with the equation and with the seabed condition have coefficients $`O(1/L)`$, so the same argument applies to all derivatives. The derivatives with respect to $`t`$ follow from the equation. (b) is the standard theory of linear hyperbolic equations in one space dimension with smooth coefficients, on an interval of $`r`$ of fixed length, with the interpolation inequalities for products. $`\square`$

**Lemma 7 (wide seamounts are almost silent).** For the seabed $`d_L`$, all $`m`$ and $`r\geq L`$, the wave part of $`P^\sigma`$ has $`\|w\|_m\leq C_mL^{-m}`$.

*Proof.* Let $`\rho=r/L`$ and $`\varepsilon=1/L`$. We look for a formal solution $`P=L\sum_l\varepsilon^{2l}p_l(\rho,z)`$. With $`\Delta_1=\partial_\rho^2+\rho^{-1}\partial_\rho-\rho^{-2}`$, (24) becomes

```math
\partial_z(c^{-2}\partial_zp_l)=\Delta_1p_{l-1},\quad\partial_zp_l=0\ (z=0),\quad c^{-2}\partial_zp_l=\bar D'(\partial_\rho p_{l-1}-\sigma p_{l-1}/\rho)\ (z=-\bar D),\quad p_{-1}=0 .
```

So $`p_0=A_0(\rho)`$. The equation for $`p_{l+1}`$ has a solution if and only if the integral of the first equation over $`z`$ agrees with the seabed condition. For $`p_l=A_l(\rho)+\hat p_l`$ with $`\hat p_l(\rho,0)=0`$ this is

```math
\frac1\rho(\rho\bar DA_l')'-\frac{\bar DA_l}{\rho^2}-\sigma\frac{\bar D'A_l}\rho=\text{a function of }\hat p_l .\qquad\mathrm{(28)}
```

This is an ordinary differential equation. For $`l=0`$ the right-hand side is zero, and (28) is the equation of the barotropic tide. Take $`A_0=\rho`$ and $`A_l=0`$ ($`l\ge1`$) for $`\rho\le\rho_0`$. By induction, $`\hat p_l=0`$ for $`\rho\leq\rho_0`$ and for $`\rho\ge1`$, and there the $`p_l`$ are harmonic and do not depend on $`z`$. The sum up to $`l=k`$ satisfies (24) up to errors $`O(L^{-2k-1})`$ with a smooth profile and a support in $`\rho_0\leq\rho\le1`$. By Lemma 6 (a) the difference from $`P^\sigma`$ is $`O(L^{-2k+1})`$ in each norm. Here $`k`$ is arbitrary. $`\square`$

**The effect of a small change of the seabed.** Let $`h\in C_c^\infty`$ and change $`d`$ to $`d+\epsilon h`$. Let $`\dot P`$ be the derivative of $`P=P^\sigma`$ at $`\epsilon=0`$. It solves the first two equations in (24), and differentiation of the third gives

```math
c^{-2}\dot P_z-d'\Big(\dot P_r-\sigma\frac{\dot P}r\Big)=\partial_r(hG)+he,\qquad G=\Big(P_r-\sigma\frac Pr\Big)\Big|_{z=-d},\quad e=\frac{1+\sigma}r\Big(P_r-\frac Pr\Big)\Big|_{z=-d}.\qquad\mathrm{(29)}
```

(Use $`\partial_z(c^{-2}P_z)=P_{rr}+P_r/r-P/r^2`$ and $`\partial_r[G]=P_{rr}-\sigma(P/r)_r-d'(P_{rz}-\sigma P_z/r)`$.) For a solution $`Q`$ of (24), the proof of (25) gives

```math
\mathcal W(\dot P,Q)\big|_{r\text{ large}}=-\int r\left[\partial_r(hG)+he\right]Q|_{z=-d}\,dr=\int h\left[G\,\partial_r(rQ|_{z=-d})-re\,Q|_{z=-d}\right]dr.\qquad\mathrm{(30)}
```

For a harmonic tide $`P=\alpha r+\alpha'/r`$ the right-hand side of (29) is $`h'A`$, with

```math
A(r)=P_r-\sigma\frac Pr=(1-\sigma)\alpha-(1+\sigma)\frac{\alpha'}{r^2}.\qquad\mathrm{(31)}
```

$`A`$ is the amplitude of the radial current of the tide. So a small ripple on a flat ring makes waves in proportion to the radial current. This is the reason why two rings can do what one ring cannot: *the ratio of the radial currents of the two circular tides is not the same at different radii.*

**Lemma 8 (condition (N1)).** Let $`F\neq0`$, let $`\bar D`$ be as in (27) and let $`A_\pm(\rho)`$ be the function (31) for the solution $`A_0`$ of (28) with $`\sigma=\pm F`$, $`\rho\geq1`$. Then $`A_+(\rho_1)A_-(\rho_2)\neq A_+(\rho_2)A_-(\rho_1)`$ for $`1\leq\rho_1< \rho_2`$.

*Proof.* For $`\rho\ge1`$, $`A_0=\alpha_\sigma\rho+\alpha_\sigma'/\rho`$. Let $`g_\sigma=\frac{1+\sigma}{1-\sigma}\,\frac{\alpha'_\sigma}{\alpha_\sigma}`$. Then $`A_\sigma=(1-\sigma)\alpha_\sigma(1-g_\sigma\rho^{-2})`$, and the statement is $`g_F\neq g_{-F}`$. Extend the definition to all $`\rho`$ by the decomposition of $`(A_0,A_0')`$ into $`\alpha\rho+\alpha'/\rho`$, with $`g=\frac{1+\sigma}{1-\sigma}\frac{\alpha'}{\alpha\rho^2}`$. With $`x=\log\rho`$ and $`\delta=\bar D_x/\bar D\geq0`$, (28) gives

```math
\frac{dg}{dx}=-2g+\frac\delta2(1-g)\left[1+g+\sigma(1-g)\right],\qquad g=0\ \text{on the flat top}.
```

So $`0\leq g<1`$, and the right-hand side increases with $`\sigma`$, strictly where $`\delta>0`$. The comparison of the solutions for $`\sigma=|F|`$ and $`\sigma=-|F|`$ gives $`g_{|F|}>g_{-|F|}`$. Also $`\alpha_x=-\frac\delta2(1-\sigma)(1-g)\alpha`$, so $`\alpha_\sigma>0`$. $`\square`$

**The Nash–Moser theorem.** Let $`\Phi(\gamma)`$ be a smooth tame map from a neighbourhood of 0 in $`C_c^\infty(\mathcal K)`$, $`\mathcal K`$ compact, to $`X^\infty=\bigcap X^m`$. We use two forms.

* (NM1) For each $`\gamma`$ in one neighbourhood $`\|\gamma\|_{C^\mu}\le\delta`$, let $`\Phi'(\gamma)`$ have a right inverse that satisfies tame estimates in *all* norms. Then $`\Phi(\gamma)=0`$ has a solution $`\gamma\in C_c^\infty`$ if $`\|\Phi(0)\|_{\mu'}\leq\epsilon_0`$, and $`\|\gamma\|_{C^k}\le C_k\|\Phi(0)\|_{k+\mu'}`$ (Hamilton 1982, part III).
* (NM2) Let the losses of derivatives in all estimates be at most $`\mu`$, with a number $`\mu`$ that does not depend on $`M`$ below. For each $`k`$ there is a number $`M=M(k,\mu)`$ with this property. Let $`\Phi'(\gamma)`$ have, for all $`\gamma`$ in a neighbourhood $`\|\gamma\|_{C^\mu}\le\delta_1`$, a right inverse that satisfies tame estimates for the norms with $`m\le M`$. Here $`\delta_1`$ and the constants can depend on $`M`$. Then there is $`\epsilon_0>0`$, which depends only on $`k`$, $`\mu`$, $`\delta_1`$ and these constants, such that $`\Phi(\gamma)=0`$ has a solution $`\gamma\in C_c^k`$ if $`\|\Phi(0)\|_{M}\leq\epsilon_0`$, and $`\|\gamma\|_{C^k}\leq C_k\|\Phi(0)\|_M`$. (Zehnder 1975, for maps of finite order, applied to $`\Phi(\gamma)-\Phi(0)+\varphi`$ with the data $`\varphi`$; see also Ekeland and Séré 2021.)

Both forms need smoothing operators. For $`X^m`$ take the first modes. For $`\gamma`$ write $`\gamma=\tilde\chi g`$, where $`g`$ is in a Sobolev space of periodic functions and $`\tilde\chi\in C_c^\infty`$ is 1 on the supports of all corrections that the right inverse makes, and truncate the Fourier series of $`g`$.

The numbers $`\mu'`$, $`\epsilon_0`$, $`C_k`$ depend only on the constants in the tame estimates. This quantitative form is not in the statement of Hamilton's theorem, but one can read it from the proof. So estimates that are uniform in $`L`$ give numbers that do not depend on $`L`$.

## 6. All tides of one frequency

**Theorem 7.** Let $`N\in C^\infty`$, $`0\le|f|< \omega< \min N`$, and let $`\bar D`$ be as in (27). For each $`k\ge2`$ there is $`L_0(k)`$ such that for each $`L\geq L_0(k)`$ there is a function $`\gamma_L\in C_c^k`$ with these properties. For constant $`N`$, $`L_0`$ does not depend on $`k`$ and $`\gamma_L\in C_c^\infty`$.

* the seabed $`d_L+\gamma_L`$ is silent for every tidal ellipse of the frequency $`\omega`$;
* $`\gamma_L`$ is zero outside two rings on the flat sea floor around the seamount. The width of each ring is $`2H+4\ell`$ with any fixed length $`\ell>0`$ (below we write $`\ell=1`$), and the rings are at $`r\approx\frac54L`$ and $`r\approx2L`$;
* $`\|\gamma_L\|_{C^k}\le C_{k,m}L^{-m}`$ for all $`m`$.

So each smooth wide seamount with a flat top is made exactly silent by a correction of the sea floor around it that is smaller than any power of the slope.

**Proof.** Let $`F\neq0`$; for $`F=0`$ the two values of $`\sigma`$ are the same and one ring is sufficient. Let $`\omega_1,\omega_2`$ be the two rings with the left ends $`r_i=\rho_iL`$, $`\rho_1=\frac54`$, $`\rho_2=2`$. Let $`\Phi(\gamma)=(w^{F},w^{-F})`$ be the states of the wave parts behind the second ring, for the seabed $`d_L+\gamma`$. By Lemma 6, $`\Phi`$ is smooth and tame with constants that do not depend on $`L`$, and by Lemma 7, $`\|\Phi(0)\|_m\le C_mL^{-m}`$ for all $`m`$. It remains to construct the right inverse.

*Step 1: one ring, one $`\sigma`$.* Consider in the ring $`\omega_i`$ the straight problem: (24) without the terms with $`1/r`$ and $`1/r^2`$, for the seabed $`D+\gamma`$. Let $`x`$ be a wave state behind the ring. *There is a function $`h_i`$ with a compact support in the ring such that the force $`h_i'`$ in the seabed condition, $`c^{-2}w_z-d'w_r=h_i'`$, makes the state $`x`$ from the state 0.* To show this, let $`\tilde x(r,z)`$ be the solution of the straight problem without force that has the state $`x`$ behind the ring. Let $`\chi(r)`$ be a smooth function that is 0 for $`r< r_i+H+1`$ and 1 for $`r>r_i+H+3`$. Let $`w`$ solve the wave equation in the direction of $`z`$, from the surface down, with $`w=\chi\tilde x`$ and $`w_z=0`$ at $`z=0`$. In the coordinate $`t`$ the speed is 1. So $`w=0`$ for $`r< r_i+H+1-|t|`$ and $`w=\tilde x`$ for $`r>r_i+H+3+|t|`$. The function $`h_i'=c^{-2}w_z-d'w_r`$ on the seabed has a support in the ring. Its integral is minus the difference of $`\int w_r\,dz`$ at the two ends of the ring, because $`\frac d{dr}\int_{-d}^0w_r\,dz`$ is equal to minus this force. At the left end it is zero. At the right end it is zero, because $`x`$ has no part in the mode $`n=0`$. So $`h_i`$ has a compact support. Write $`h_i=K_i(\gamma)x`$. This map satisfies tame estimates and loses no derivative: $`\|h_i\|_{H^{m+1}}\leq C\|x\|_m`$ for $`\gamma=0`$.

*Step 2: two rings.* Let $`\mathcal M`$ be the map from the state behind the first ring to the state behind the second ring, for the flat floor between the rings and the straight problem in the second ring. On the flat floor $`\sigma`$ does not occur. So $`\mathcal M`$ is the same for $`\sigma=\pm F`$. It is bounded, with a bounded inverse, uniformly in $`L`$, because $`k_nr`$ is large and the Bessel functions have their asymptotic form. Let $`A^i_\pm`$ be the values of $`A_\pm`$ in Lemma 8 at $`\rho_i`$. For $`y=(y^+,y^-)\in X^m\times X^m`$ let $`(x_1,x_2)`$ be the solution of

```math
A_\pm^1x_1+A_\pm^2x_2=y^\pm,\qquad\text{and}\quad h_1=K_1\mathcal M^{-1}x_1,\quad h_2=K_2x_2,\quad V_0y=h_1+h_2 .
```

By Lemma 8 this is possible, and $`V_0`$ satisfies tame estimates.

*Step 3: the error.* $`\Phi'(\gamma)V_0(\gamma)y-y`$ comes from the following differences between the exact linearised problem (29) and the straight one. (1) The function $`G`$ in (29) is $`A_\pm^i`$ plus a small function: the change of $`A_\pm`$ in the ring is $`O(1/L)`$, and the wave part of $`P`$ in the rings is small together with $`\gamma`$ and $`L^{-1}`$, in every norm. (2) $`e`$ is small for the same reason. (3) The terms with $`1/r`$, $`1/r^2`$ and $`\sigma`$ in the rings are of lower order, and they are $`O(1/L)`$. So

```math
\|\Phi'V_0y-y\|_m\le\theta\|y\|_m+C_m(1+\|\gamma\|_{C^{m+\mu}})\|y\|_0,\qquad\theta=C\left(L^{-1}+\|\gamma\|_{C^\mu}\right),
```

and the same estimate with $`C_m\theta`$ in the place of $`C_m`$ holds for $`m=0`$. For large $`L`$ and small $`\|\gamma\|_{C^\mu}`$ the Neumann series converges in each $`X^m`$. *Constant $`N`$.* The number $`\theta`$ does not depend on $`m`$. So there is one neighbourhood for all $`m`$. The reason is this. On the flat floor between the rings the straight problem moves each wave along the rays without a change of its form, because $`\kappa_n=n\pi/H`$ exactly. The curvature terms add only a phase $`O(1/(nL))`$. So the argument is uniform in $`L`$. $`V_0(\gamma)`$ uses the straight problem over the *true* seabed $`D+\gamma`$. So the exact problem and the straight problem have the same rays and the same bounce points on the seabed, for both signs of $`\sigma`$. Hence the part of highest order of $`\Phi'V_0-1`$ is a multiplication by a small matrix function on one bounce interval, and the commutator of a multiplication with $`m`$ derivatives has a lower order. The terms of lower order are absorbed by interpolation. So $`V=V_0(\Phi'V_0)^{-1}`$ is a right inverse of $`\Phi'(\gamma)`$ with tame estimates, uniformly in $`L\geq L_1`$.

*$`N`$ that changes with depth.* The way between the two rings has a length of the order $`L`$. There the wavenumbers are $`\kappa_n=n\pi/H+O(1/n)`$, and the terms $`O(1/n)`$ add up to phases $`O(L/n)`$. So the argument above for the part of highest order is not uniform in $`L`$ for all $`m`$ at once. For a fixed number $`M`$ and all $`m\le M`$ it is not necessary: on the flat floor $`\mathcal M^{\pm1}`$ is bounded by a constant that does not depend on $`m`$ and $`L`$, and in the rings the part of highest order changes by at most a factor $`(1+C\|\gamma\|_{C^\mu})^{M+1}\le2`$ if $`\|\gamma\|_{C^\mu}\le\delta_1(M)`$. So the estimate holds with $`\theta=C_M(L^{-1}+\|\gamma\|_{C^\mu})`$ for $`m\leq M`$, and $`V`$ is a right inverse with tame estimates in these norms.

*Step 4.* Because $`\|\Phi(0)\|_{\mu'}=O(L^{-m})`$ for all $`m`$, the theorem (NM1) gives $`\gamma_L`$ for constant $`N`$, and (NM2) gives $`\gamma_L\in C_c^k`$ for $`L\ge L_0(k)`$ for the other $`N`$, with the stated estimates. The number $`\alpha`$ is near $`\alpha_\sigma\neq0`$. $`\square`$

## 7. Two frequencies at once

**Theorem 8.** Let $`N`$ be constant, $`0<|f|< \omega_1< \omega_2< N`$ and $`0< D_0< D`$. There is a profile $`\bar D`$ as in (27) with this property: for each $`k\geq2`$ there is $`L_0(k)`$ such that for each $`L\ge L_0(k)`$ there is a function $`\gamma_L\in C_c^k`$ with

* the seabed $`d_L+\gamma_L`$ is silent for every tidal ellipse of the frequency $`\omega_1`$ and for every tidal ellipse of the frequency $`\omega_2`$;
* $`\gamma_L`$ is zero outside a finite number of rings, with a number and a width that do not depend on $`L`$;
* $`\|\gamma_L\|_{C^k}\leq C_{k,m}L^{-m}`$ for all $`m`$.

The profile has a flat top and two flat terraces between the top and the sea floor.

*Why the proof needs a new idea.* The construction in section 6 gives for each frequency its own correction. The same correction acts on both frequencies. If a wavenumber $`k_n`$ of the first frequency is equal or close to a wavenumber $`k_{n'}`$ of the second one, a ripple cannot make one wave without the other. Such pairs exist for arbitrarily large $`n`$. The way out is the current. The two frequencies have different values $`F_j=f/\omega_j`$, so the radial currents of the four circular tides change in four different ways from terrace to terrace.

**Notation.** The index $`j=1,2`$ is the frequency, $`s=\pm1`$ the circular tide, $`\sigma=sF_j`$. $`A_{js}(\rho)`$ is the function (31) for the barotropic tide $`A_0`$ of (28) over $`\bar D`$, on the flat parts of $`\bar D`$. $`H_j(\rho)=c_j\bar D(\rho)`$.

**Lemma 9 (condition (N2)).** There is a profile $`\bar D`$ with a flat top, two terraces and the sea floor, and there are positions $`\rho_1,\dots,\rho_I`$ on these four flat parts, such that the only real symmetric $`2\times2`$ matrices $`S_1,S_2`$ with

```math
\sum_{s,s'}S_1^{ss'}A_{1s}(\rho_i)A_{1s'}(\rho_i)=\sum_{s,s'}S_2^{ss'}A_{2s}(\rho_i)A_{2s'}(\rho_i),\qquad i=1,\dots,I,\qquad\mathrm{(32)}
```

are $`S_1=S_2=0`$.

*Proof.* We show this for sharp steps at the radii $`R_1< R_2< R_3`$. The solution of (28) with narrow smooth steps tends to the one with sharp steps ($`A_0`$ and $`\bar D\,(A_0'-\sigma A_0/\rho)`$ are continuous in the limit), and (32) is stable against small changes, so this is sufficient. Let $`a=A_{js}/(1-\sigma)`$ and $`\epsilon=A_0/\rho-a`$. On the flat top $`a=1`$, $`\epsilon=0`$. On a flat part, starting from a radius $`R`$,

```math
a(\rho)=a_R+\tfrac12(1+\sigma)\epsilon_Rv,\quad\epsilon(\rho)=\epsilon_R(1-v),\quad v=1-R^2/\rho^2\in[0,1).
```

At a step with the ratio of depths $`q<1`$, $`a\mapsto qa`$ and $`\epsilon\mapsto\epsilon+(1-q)a`$. So $`a`$ is a polynomial in $`\sigma`$, and all its coefficients are nonnegative. Write $`a=E_j\pm F_jO_j`$ for $`\sigma=\pm F_j`$, with $`E_j,O_j`$ even in $`F_j`$. Then (32) takes the form $`\Psi_1=\Psi_2`$, $`\Psi_j=a_jE_j^2+2b_jE_jO_j+c_jO_j^2`$, where $`(a_j,b_j,c_j)`$ is an invertible linear function of $`S_j`$ (here $`F_j\neq0`$). Suppose that $`\Psi_1=\Psi_2`$ on the four flat parts.

*Top:* $`E_j=1`$, $`O_j=0`$, so $`a_1=a_2=:\mathsf a`$.

*First terrace:* with $`e_1=(1-q_1)/2`$ we have $`E_j=q_1+e_1v`$, $`O_j=e_1v`$ for both $`j`$. So $`2(b_1-b_2)(q_1+e_1v)+(c_1-c_2)e_1v=0`$ for all $`v`$. Hence $`b_1=b_2=:\mathsf b`$ and $`c_1=c_2=:\mathsf c`$.

*Second terrace:* let $`v_2=1-R_1^2/R_2^2`$, $`h=e_1v_2`$, $`g=q_1+h`$, $`\mu=e_1(1-v_2)`$, $`e_2=(1-q_2)/2`$. The rules give $`E_j=q_2g+(\mu+e_2g)v+F_j^2e_2hv`$ and $`O_j=O=q_2h+(\mu+e_2g+e_2h)v`$. So $`\Psi_1-\Psi_2=(E_1-E_2)[\mathsf a(E_1+E_2)+2\mathsf bO]`$, and $`E_1-E_2=(F_1^2-F_2^2)e_2hv\ne0`$. The bracket is zero for all $`v`$. The constant term gives $`\mathsf b=-\mathsf ag/h`$. The coefficient of $`v`$ then is

```math
\mathsf a\left[2\mu\Big(1-\frac gh\Big)+e_2\Big((F_1^2+F_2^2)h-\frac{2g^2}h\Big)\right].
```

Because $`g>h`$ and $`F_1^2+F_2^2<2`$, the bracket is negative. So $`\mathsf a=\mathsf b=0`$.

*Sea floor:* now $`\mathsf c(O_1^2-O_2^2)=0`$. Here $`O_1-O_2=(F_1^2-F_2^2)a_3`$, where $`a_3`$ is the coefficient of $`\sigma^3`$ in $`a`$. It is $`(1-q_3)/2`$ times the positive coefficient of $`\sigma^2`$ at the end of the second terrace times $`v`$. So it is positive. Also $`O_1+O_2>0`$. Hence $`\mathsf c=0`$.

So the six products are linearly independent functions on the union of the four flat parts, and there are six positions with (32) $`\Rightarrow S_1=S_2=0`$. $`\square`$

(One terrace is not sufficient: then the matrices with $`E`$-part zero remain. `check_control.py tides` finds the ranks 6 and 5 in exact arithmetic.)

**Proof of Theorem 8.** Let $`\bar D`$ and $`\rho_i`$ be as in Lemma 9. Let $`\omega_i`$ be the ring $`\rho_iL< r< \rho_iL+W`$, with a large fixed $`W`$, and let $`\chi_i(r)=\chi((r-\rho_iL)/W)`$ with a cutoff function $`\chi\in C_c^\infty(0,1)`$. The ring on the flat top is at $`r>\frac12\rho_0L`$. Let $`\Phi(\gamma)`$ be the wave states $`(w^{js})`$ of the four solutions behind all topography, for $`\gamma`$ with a support in the rings. As in section 6, $`\Phi`$ is smooth and tame, uniformly in $`L`$ (the parts between the rings do not depend on $`\gamma`$; use Lemma 6 (a)), and $`\Phi(0)=O(L^{-m})`$. We need a right inverse of $`\mathcal T=\Phi'(\gamma)`$.

*Step 1: the adjoint.* For final wave states $`a=(a^{js})\in(X^0)^4`$ let $`Q^{js}`$ be the solution of (24) for $`c=c_j`$, $`\sigma=sF_j`$ with this state behind all topography. By (30), the adjoint of $`\mathcal T`$ with respect to the pairing $`\mathcal W`$ is

```math
\mathcal T^*a=\sum_{j,s}\left[G^{js}\,\partial_r(rQ^{js}|_{z=-d})-re^{js}Q^{js}|_{z=-d}\right]\quad\text{in the rings}.
```

We show that there are $`c_0>0`$, $`W`$, $`\delta_0`$ and $`L_1`$ such that for $`L\geq L_1`$ and $`\|\gamma\|_{C^\mu}\leq\delta_0`$

```math
\sum_i\int\chi_i^2\,|\mathcal T^*a|^2dr\ \geq\ c_0\,L^2\,\|a\|_{0}^2 .\qquad\mathrm{(33)}
```

*Step 2: bounces.* Let $`Y`$ solve the straight problem for the frequency $`j`$ (without $`1/r`$, $`1/r^2`$, $`\sigma`$) with the real seabed $`d_L+\gamma`$. Then $`Y=\phi(r+t)+\phi(r-t)`$, and with $`\tau=-c_jd`$ the seabed condition is $`\phi'(r+\tau)(1+\tau')=\phi'(r-\tau)(1-\tau')`$. Let $`y(r)=\frac d{dr}Y(r,\tau(r))`$ be the derivative along the seabed. Let $`\mathsf T`$ be the bounce map: the ray that leaves the seabed at $`r`$ goes up, is reflected at the surface and meets the seabed at $`\mathsf T(r)`$. So $`\mathsf T(r)+\tau(\mathsf T(r))=r-\tau(r)`$. Then $`y=2(1+\tau')\phi'(r+\tau)=2(1-\tau')\phi'(r-\tau)`$, and hence

```math
y(\mathsf T(r))\,\mathsf T'(r)=y(r).\qquad\mathrm{(34)}
```

The map $`\mathsf T`$ depends on $`j`$ but not on $`s`$ and not on the solution.

*Step 3: mean squares.* Let $`y,\hat y`$ belong to two solutions for the same $`j`$. For a flat part with the depth $`d_i`$ let $`\langle y\bar{\hat y}\rangle_i`$ be the mean value over one bounce interval $`[r,\mathsf T(r))`$, of the length $`2c_jd_i`$. In a ring, $`\mathsf T'=1+O(\|\gamma\|_{C^1})`$, and the ring contains $`W/(2c_jd_i)`$ bounce intervals. With (34),

```math
\int\chi_i^2\,y\bar{\hat y}\,dr=\Big(\int\chi_i^2dr\Big)\langle y\bar{\hat y}\rangle_i+O\big(W^{-1}+W\|\gamma\|_{C^1}\big)\,W\left(\langle|y|^2\rangle_i+\langle|\hat y|^2\rangle_i\right).
```

Between two flat parts we follow the bounces over the slope. There $`\tau'=O(1/L)`$ and $`\tau''=O(1/L^2)`$. So $`\mathsf T'(r)=(1-\tau'(r))/(1+\tau'(\mathsf T(r)))=1+2c_jd'(r)+O(L^{-2})=d(\mathsf T(r))/d(r)+O(L^{-2})`$. There are $`O(L)`$ bounces, so the product of these factors from the part $`i`$ to the part $`i'`$ is $`(d_{i'}/d_i)(1+O(1/L))`$. With (34) and the lengths of the bounce intervals,

```math
d_{i'}^2\,\langle y\bar{\hat y}\rangle_{i'}=d_i^2\,\langle y\bar{\hat y}\rangle_i+O(1/L)\,d_i^2\left(\langle|y|^2\rangle_i+\langle|\hat y|^2\rangle_i\right).\qquad\mathrm{(35)}
```

So the matrix $`M_j=(d_i^2\langle y^{js}\bar y^{js'}\rangle_i)_{s,s'}`$ does not depend on the flat part $`i`$, up to $`O(1/L)+O(W\|\gamma\|_{C^1})`$. It is Hermitian and nonnegative. On the last flat part the mean of $`|y|^2`$ is a positive multiple of the energy of the solution.

*Step 4: back to the ring geometry.* Write $`Q^{js}=r^{-1/2}\tilde Q`$. Then $`\tilde Q`$ solves the straight problem up to a term $`\frac34r^{-2}\tilde Q`$ in the equation and a term $`d'(\frac12+\sigma)r^{-1}\tilde Q`$ in the seabed condition. They are $`O(L^{-2})`$ and act on a length $`O(L)`$. Let $`Y^{js}`$ be the solution of the straight problem with the same final state as $`\tilde Q`$. This state is $`r^{1/2}a^{js}`$ plus $`O(L^{-1/2})\|a\|_0`$. So its size is $`L^{1/2}\|a\|_0`$, and $`\mathrm{tr}M_1+\mathrm{tr}M_2\geq cL\|a\|_0^2`$ for the functions $`y^{js}`$ that belong to $`Y^{js}`$. By Lemma 6, $`\tilde Q-Y^{js}`$ is $`O(L^{-1})L^{1/2}\|a\|_0`$ in the energy norm, and the same holds in $`L^2`$ for the derivatives along the seabed in the rings. (The mean value of $`\tilde Q`$ over the depth stays bounded by $`L^{1/2}\|a\|_0`$, because $`\frac{d}{dr}\int Y\,dz=d'\,Y|_{z=-d}`$ for a straight solution without a mean gradient.) Also $`G^{js}=A_{js}(\rho_i)+O(L^{-1}+\|\gamma\|_{C^\mu})`$ in the ring $`i`$, with the normalisation of $`A_0`$. So

```math
\mathcal T^*a=r^{1/2}(f_1+f_2)+O(\vartheta)L\|a\|_0\ \text{ in }L^2,\qquad f_j=\sum_sA_{js}(\rho_i)\,y^{js}\ \text{ in the ring }i,
```

with $`\vartheta=L^{-1}+\|\gamma\|_{C^\mu}`$ for fixed $`W`$.

*Step 5: the inequality.* Let $`\eta^2L\|a\|^2_0`$ be the sum over $`i`$ of $`\int\chi_i^2|f_1+f_2|^2dr`$. By the triangle inequality $`\big|\,\|\chi_if_1\|-\|\chi_if_2\|\,\big|\leq\eta L^{1/2}\|a\|_0`$ for each ring. So

```math
\Big|\int\chi_i^2|f_1|^2dr-\int\chi_i^2|f_2|^2dr\Big|\le C_W\,\eta\,L\,\|a\|_0^2 .
```

By step 3 the left-hand side is $`d_i^{-2}(\int\chi_i^2dr)\,\big|\sum_{ss'}(S_1^{ss'}A_{1s}A_{1s'}-S_2^{ss'}A_{2s}A_{2s'})(\rho_i)\big|`$ with $`S_j=\mathrm{Re}M_j`$, up to an error $`\left[O(W^{-1})+C_W\vartheta\right]WL\|a\|_0^2`$. The matrices $`S_j`$ are real and symmetric, and $`\mathrm{tr}S_j=\mathrm{tr}M_j`$. By Lemma 9 the maximum over $`i`$ of the last modulus is at least $`c(|S_1|+|S_2|)\ge c'L\|a\|_0^2`$. Choose first $`W`$ large and then $`\vartheta`$ small. Then $`\eta\geq c''>0`$, and (33) follows. *This argument uses only the moduli of $`f_1`$ and $`f_2`$ and not their phases. So it holds for pairs of equal or almost equal wavenumbers too.*

*Step 6: the right inverse.* Let $`\chi^2=\sum\chi_i^2`$ and $`\mathcal H=L^{-1}\mathcal T\chi^2\mathcal T^*`$. The pairing $`\mathcal W`$ is $`r`$ times a pairing of $`X^{-1}`$ and $`X^0`$, and $`r`$ has the size $`L`$ behind all topography. So by (33), $`\mathcal H:(X^0)^4\to(X^{-1})^4`$ is invertible with a uniform bound. We need this in higher norms. For a state $`x=(w,w_r)`$ over the flat sea floor let $`\mathcal D x=(w_r,\partial_z(c_j^{-2}\partial_zw))`$. This is the derivative along $`r`$ in the straight problem, and $`\|\mathcal Dx\|_m`$ is equivalent to $`\|x\|_{m+1}`$. Consider the vector field

```math
\mathcal Y=d(r)\,\partial_r+z\,d'(r)\,\partial_z .
```

It is tangent to the surface and to the seabed, and it does not depend on $`j`$. On the sea floor it is $`D\partial_r`$. For constant $`c_j`$

```math
[\partial_r^2-c_j^{-2}\partial_z^2,\,\mathcal Y]=2d'\,(\partial_r^2-c_j^{-2}\partial_z^2)+2z\,d''\,\partial_r\partial_z+d''\,\partial_r+z\,d'''\,\partial_z .
```

Outside the rings $`d''=O(L^{-2})`$, and the length is $`O(L)`$. In the rings $`\gamma`$ is small. For the seabed condition put $`\mathcal B=c_j^{-2}\partial_z-d'\partial_r`$. On the seabed $`[\mathcal B,\mathcal Y]=d'\mathcal B+d\,d''\,\partial_r-z\,d'd''\,\partial_z`$, and the last two terms have the same size $`O(L^{-2})`$. So the commutators with $`\mathcal Y`$ are small, and with Lemma 6

```math
\mathcal T^*(D\mathcal Da)=d\,\partial_r(\mathcal T^*a)+R_1a,\qquad\mathcal T(d\,\partial_rh)=D\mathcal D\,\mathcal Th+R_2h,\qquad\mathrm{(33a)}
```

where $`R_1,R_2`$ are of the same order as $`\mathcal T^*\mathcal D`$ and $`\mathcal T\partial_r`$ but with a coefficient $`O(\vartheta)`$, plus terms of one order less. (The factor $`d`$ is necessary: on a terrace with the depth $`d_i`$ the wavenumbers are larger than on the sea floor by the factor $`D/d_i`$.) Use (33) for $`D\mathcal Da`$, and use (33a) to move the derivative:

```math
c_0\|a\|_1^2\le C\left(\|\mathcal Ha\|_0+\vartheta\|a\|_1+\|a\|_0\right)\|a\|_1 .
```

So $`\|a\|_1\leq C(\|\mathcal Ha\|_0+\|a\|_0)`$ for small $`\vartheta`$. (Use difference quotients to justify this for $`a\in X^0`$.) With $`m`$ derivatives the same calculation gives

```math
c_0\|a\|_{m}\le C\|\mathcal Ha\|_{m-1}+C\,m\,\vartheta\,\|a\|_m+C_m\left(1+\|\gamma\|_{C^{m+\mu}}\right)\|a\|_{0}.
```

The middle term has the same order as the left-hand side. The reason is that $`\mathcal H`$ connects the two frequencies. This part of $`\mathcal H`$ contains the bounce map of the first frequency together with the inverse of the bounce map of the second one, and the derivative of this composition is $`1+O(\vartheta)`$ and not 1. So the estimate is useful only for $`C\,m\,\vartheta< \frac12c_0`$. For each number $`M`$ it holds for all $`m\le M`$ if $`L\geq L_1(M)`$ and $`\|\gamma\|_{C^\mu}\le\delta_1(M)`$. Then $`V=L^{-1}\chi^2\mathcal T^*\mathcal H^{-1}`$ is a right inverse of $`\Phi'(\gamma)`$ with tame estimates for all norms with $`m\leq M`$, uniformly in $`L`$, and $`Vy`$ has its support in the rings.

*Step 7.* The loss $`\mu`$ in the estimates of step 6 does not depend on $`M`$. For given $`k`$ take first $`M=M(k,\mu)`$ in (NM2), then $`\delta_1(M)`$ and $`L_1(M)`$ from step 6. By Lemma 7, $`\|\Phi(0)\|_M=O(L^{-m})`$ for all $`m`$. So (NM2) gives $`\gamma_L`$ for $`L\geq L_0(k)`$. The coefficients $`\alpha`$ of the four solutions are near the numbers $`\alpha_\sigma\ne0`$ of Lemma 8. $`\square`$

**Remark (size and smoothness).** (a) The proof gives no useful size. The condition (32) is satisfied with a very small margin when $`F_1`$ and $`F_2`$ are close, as for M$`_2`$ and S$`_2`$: in a search over 300 random profiles (`check_control.py tides`) the smallest singular value of the matrix of the six products in (32) was at most $`7\cdot10^{-7}`$, where $`A=1-\sigma`$ on the flat top. The width $`W`$ of the rings must be larger than the inverse of this margin. The computed seamounts in section 10 are not of this size. They show what is possible when a finite number of modes is cancelled. (b) The number $`L_0(k)`$ can grow with $`k`$. We do not know whether $`\gamma_L\in C^\infty`$ is possible for a fixed $`L`$. In Theorem 7 for constant $`N`$ this question does not occur, because there is only one bounce map.

**Remark (more frequencies, and no rotation).** Step 5 compares two moduli. It does not apply to three frequencies or more, and for $`f=0`$ the condition (32) fails. For these cases we have only a weaker result.

**Proposition 1.** Let $`N\in C^\infty`$, let $`\omega_1,\dots,\omega_J\in(|f|,\min N)`$, and let $`\bar D`$ be as in (27). Let $`n_*`$ be a number such that the wavenumbers $`k_n^{j}`$, $`n\leq n_*`$, $`j\le J`$, of the flat sea floor are all different. Then for large $`L`$ there is a correction $`\gamma_L`$ of the sea floor around the seamount as in Theorem 7 such that, for all tidal ellipses of all $`J`$ frequencies, the modes $`1,\dots,n_*`$ are exactly zero. The power in all other modes is $`O(L^{-m})`$ for all $`m`$.

*Proof.* This is a finite number of real equations $`\Phi_{n_*}(\gamma)=0`$. By (30) and (31) the derivative at $`\gamma=0`$ is, up to small terms, $`h\mapsto\int h\,r^{1/2}A_{js}(r)k_n^je^{\pm ik_n^jr}dr`$. In the limit $`L\to\infty`$ and on two rings as in section 6, the functions $`A^i_{js}e^{\pm ik_n^jr}`$ are linearly independent: for different pairs $`(j,n)`$ and signs the exponentials are different, and for the same $`(j,n)`$ and $`s=\pm1`$ use Lemma 8 (if $`f=0`$ the two conditions are the same). So the derivative is surjective with a uniform right inverse on a finite-dimensional space of smooth functions, and the implicit function theorem applies. The second part follows from Lemmas 6 and 7. $`\square`$

## 8. Small seamounts on a rotating Earth

Theorem 1 says that a silent topography must contain a disc of radius $`H`$. Without rotation, and for one circular tide, there are silent topographies with each radius larger than $`H`$ (Theorems 2 and 5). The next theorem shows that with rotation and for all tides this is not possible for smooth families of round seamounts that start from the flat sea floor.

**Theorem 9.** Let $`N`$ be constant and $`0<|F|<1`$. Let $`\tau_\eta(r)`$, $`0\leq\eta< \eta_0`$, be a family of axisymmetric seabeds that is a smooth function of $`(r,\eta)`$, with $`\tau_0=-H`$ and $`\tau_\eta=-H`$ for $`r\geq r_1`$. Let $`\tau_\eta`$ be silent for every tide, and let the silent solutions $`P_\pm^\eta`$ (with the coefficient 1 of $`r`$ at infinity) be smooth functions of $`\eta`$ too, as functions on a fixed neighbourhood of $`-H\le t\le0`$. If $`r_1<2H`$, then all derivatives of $`\tau_\eta`$ with respect to $`\eta`$ are zero at $`\eta=0`$. So a family that is analytic in $`\eta`$ is flat.

**Proof.** Suppose that this is not true. Let $`k\ge1`$ be the first order with $`\tau_\eta=-H+\eta^k\tau_1+\dots`$, $`\tau_1\neq0`$.

*Step 1: orders below $`2k`$.* Write $`P_\pm=r+\sum_l\eta^lq_\pm^{(l)}`$. For $`l< k`$ we have $`\tau^{(l)}=0`$, and by induction on $`l`$ the order $`\eta^l`$ of the seabed condition is $`\partial_tq_\pm^{(l)}=0`$ at $`t=-H`$. So $`q_\pm^{(l)}`$ has zero normal derivatives at $`t=0`$ and $`t=-H`$, it is regular at $`r=0`$, it does not depend on $`t`$ for $`r>r_1`$, and it decays. So its modes are zero, and $`q_\pm^{(l)}=0`$. Hence products of two small terms start at the order $`\eta^{2k}`$. For $`k\leq l<2k`$ the order $`\eta^l`$ of the seabed condition is $`\partial_tq_\pm^{(l)}+(1\mp F)\tau^{(l)\prime}=0`$ at $`t=-H`$. So $`q_+^{(l)}/(1-F)`$ and $`q_-^{(l)}/(1+F)`$ solve the same linear problem. Their difference is zero for the same reason. Hence $`q_\pm^{(l)}=(1\mp F)q^{(l)}`$. Put $`q=q^{(k)}`$; then $`q_t=-\tau_1'`$ at $`t=-H`$.

*Step 2: order $`2k`$.* The products come only from $`k+k`$. With $`v_\pm=q_\pm^{(2k)}/(1\mp F)`$,

```math
\partial_tv_\pm+q_{tt}\tau_1+\Big(q_r\mp F\frac qr\Big)\tau_1'+\tau^{(2k)\prime}=0\quad(t=-H).
```

So $`V=v_+-v_-`$ solves the wave equation in (4) with $`V_t=0`$ at $`t=0`$, $`V=c'/r`$ for $`r>r_1`$, and

```math
V_t=2F\,\frac qr\,\tau_1'=-\frac{2F}r\,q\,q_t\qquad(t=-H).\qquad\mathrm{(36)}
```

*Step 3: formulas.* Let $`a=r_1-H`$. By unique continuation (step 2 of the proof of Theorem 1), $`q=c/r`$ for $`r>a+|t|`$, and $`V=c'/r`$ there. If $`a\leq0`$ then $`q=c/r`$ up to $`r=0`$ at $`t=0`$, so $`q=0`$ there and everywhere, and $`\tau_1'=0`$. So let $`0< a< H`$. The function $`g=q(r,0)e^{i\theta}`$ has $`\Delta g=\psi`$ with a function $`\psi=\psi_0(r)e^{i\theta}`$ with a support in $`|x|\leq a`$, and $`g=\frac1{2\pi}\log|x|*\psi`$. The solution of the wave equation with the data $`\frac1{2\pi}\log|x|`$ and 0 at $`T=0`$ is $`\frac1{2\pi}\log(T+\sqrt{T^2-|x|^2})`$ for $`|x|< T`$ and $`\frac1{2\pi}\log|x|`$ for $`|x|>T`$. So for $`r< H-a`$, $`x=(r,0)`$, and at $`T=|t|=H`$

```math
q=\frac1{2\pi}\int\psi(y)\log\left(H+\sqrt{H^2-|x-y|^2}\right)dy,\qquad q_T=\frac1{2\pi}\int\frac{\psi(y)\,dy}{\sqrt{H^2-|x-y|^2}} .\qquad\mathrm{(37)}
```

*Step 4: analytic continuation in $`r`$.* In (37) replace $`|x-y|^2`$ by $`\xi^2=(r-y_1)^2+y_2^2`$ with a complex number $`r`$. For $`|y|\le a`$ the number $`H^2-\xi^2`$ is in $`(-\infty,0]`$ only if $`r`$ is real with $`H-a\leq|r|`$. (For $`r=y_1+i\lambda`$ with real $`\lambda`$, $`\xi^2=y_2^2-\lambda^2< H^2`$. For all other non-real $`r`$, $`\xi^2`$ is not real.) So (37) with the principal root defines functions that are analytic in the upper and in the lower half-plane and on the interval $`(-(H-a),H-a)`$. The real part of the root is positive, so the logarithm is analytic. Now let $`r`$ tend to a real point $`r>H+a`$. From the upper half-plane, $`H^2-\xi^2`$ tends to a negative number from below, so the root tends to $`-i\sqrt{\xi^2-H^2}`$. From the lower half-plane it tends to $`+i\sqrt{\xi^2-H^2}`$. Because $`H\mp i\sqrt{\xi^2-H^2}=\xi e^{\mp i\arccos(H/\xi)}`$, the limits are

```math
q\to\frac cr\mp i\,\Theta(r),\quad q_T\to\pm i\,m(r),\qquad\Theta=\frac1{2\pi}\int\psi\arccos\frac H{|x-y|}dy,\quad m=\frac1{2\pi}\int\frac{\psi\,dy}{\sqrt{|x-y|^2-H^2}},
```

with the upper sign for the upper half-plane. In the same way $`V_T\to\pm i\,m_V(r)`$.

*Step 5: contradiction.* Equation (36) is $`rV_T=-2Fq\,q_T`$ on the interval $`0< r< H-a`$. Both sides are analytic, so the equation holds for both continuations. For $`r>H+a`$ this gives

```math
r\,m_V=-2F\Big(\frac cr-i\Theta\Big)m\quad\text{and}\quad r\,m_V=-2F\Big(\frac cr+i\Theta\Big)m .
```

So $`\Theta\,m=0`$ for $`r>H+a`$. Both functions are real analytic in $`r`$ there. So one of them is zero for all $`r>H+a`$. We expand them for large $`r`$. For a radial function $`\kappa(|x|)`$ and $`|x|>a`$, Taylor's formula gives $`(\kappa*\psi)(x)=\sum_{l\ge0}c_l\mu_l\,\partial_r\Delta^l\kappa\;e^{i\theta}`$ with numbers $`c_l\neq0`$ of the same sign for all $`l`$ and the moments $`\mu_l=\int_0^a\psi_0(\varrho)\varrho^{2l+2}d\varrho`$. The function $`\kappa=(r^2-H^2)^{-1/2}`$ is a sum of powers $`r^{-1-2l}`$, and $`\Delta r^{-p}=p^2r^{-p-2}`$. The coefficient of $`r^{-2}`$ in $`\kappa*\psi`$ is a nonzero multiple of $`\mu_0`$. So $`\mu_0=0`$. If $`\mu_0=\dots=\mu_{l-1}=0`$, the coefficient of $`r^{-2l-2}`$ is a nonzero multiple of $`\mu_l`$. So all $`\mu_l`$ are zero, and $`\psi_0=0`$ by the theorem of Weierstrass. For $`\Theta`$ use $`\kappa=\arccos(H/r)=\frac\pi2-Hr^{-1}-\frac{H^3}6r^{-3}-\dots`$; the constant has no contribution, and the same argument applies. Hence $`\psi=0`$, $`q=0`$ and $`\tau_1'=0`$. This contradicts $`\tau_1\ne0`$. $`\square`$

*What this says and what it does not say.* For $`a\geq H`$ the interval $`0< r< H-a`$ is empty and the argument stops. So $`2H`$ is the natural limit of this method. The theorem is about axisymmetric families that start from the flat seabed. It gives no lower bound for the height of a silent seamount with a radius between $`H`$ and $`2H`$. It does not exclude a single high seamount with a radius between $`H`$ and $`2H`$ that is silent for all tides. We do not know such an example.

## 9. What is still open

1. A seabed in $`C^\infty`$ in Theorem 8, and in Theorem 7 when $`N`$ changes with depth. The theorem gives $`C^k`$ for each $`k`$, for $`L\geq L_0(k)`$.
2. For constant $`N`$: three or more frequencies together, or two without rotation, with *all* modes exactly zero. (When $`N`$ is analytic and increases towards the surface, this is solved by Theorem 10 in `PROOF-THIRD.md`.) Proposition 1 gives a finite number of modes, if the wavenumbers of these modes are different.
3. Two frequencies together when $`N`$ changes with depth but does not increase towards the surface or is not analytic. (For the other $`N`$ see Theorem 10 in `PROOF-THIRD.md`.) The computed example has 8 modes at zero (section 10).
4. Steep seabeds that are silent for all tides with rotation when $`N`$ changes with depth. (For constant $`N`$ see Theorem 11 in `PROOF-THIRD.md`.) Theorem 5 (c) covers one circular tide.
5. The best possible radius for all tides with rotation. It is at least $`H`$ (Theorem 4), and at least $`2H`$ for axisymmetric families as in Theorem 9, which start from the flat sea floor.
6. In Theorem 4 (ii), tides with a current on one line over steep seabeds.

## 10. Numerical checks

The examples below use a tide model on a computer. They are not a part of the proofs. All programs print PASS or FAIL. `sh verify_general.sh python3` runs all of them.

| program | what it tests |
|---|---|
| `check_control.py response` | formula (30), (31) for the waves of a small ripple, for constant $`N`$ and for $`N=3\cdot10^{-3}e^{z/2\,\mathrm{km}}\,\mathrm s^{-1}`$: relative error below $`10^{-5}`$ |
| `check_control.py gentle` | Lemma 7: the waves of a wide smooth seamount fall faster and faster with $`L`$ |
| `check_control.py tides` | Lemmas 8 and 9 |
| `check_shapes.py steep` | Theorem 5 (c): seabeds with a steepness of 1.4 and 2.6 times the slope of the rays |
| `check_shapes.py hill` | Theorem 5 (b): hills with a radius of $`1.5H`$ and a height of 0.2 to 0.3 of the depth |
| `check_shapes.py small` | the continuation formulas in the proof of Theorem 9 |
| `check_friction.py` | Theorem 6 (c) |
| `check_two_tides.py`, `check_two_tides_galerkin.py` | one seabed for M$`_2`$ and S$`_2`$ and all tidal ellipses, two solvers |

**One seabed for M$`_2`$ and S$`_2`$.** Common data: $`f=7.03\cdot10^{-5}\,\mathrm s^{-1}`$ (latitude 29°), depth of the sea floor 4.5 km, depth of the flat top 1.5 km, radius of the flat top 20 km. Newton's method makes the first 8 modes zero for both frequencies and for both circular tides at the same time. These are 64 real equations. The ordinary flank for the comparison is a smooth step with the same height and width. "Power" is the sum over the modes 1 to 20.

| case | $`N(z)`$ | radius of the foot | largest slope | power silent / ordinary, M$`_2`$ | power silent / ordinary, S$`_2`$ |
|---|---|---|---|---|---|
| c | $`10^{-3}\,\mathrm s^{-1}`$ | 310 km | 1.3° | $`1.5\cdot10^{-6}`$ and $`1.7\cdot10^{-6}`$ | $`8.0\cdot10^{-7}`$ and $`8.4\cdot10^{-7}`$ |
| e | $`3\cdot10^{-3}e^{z/2\,\mathrm{km}}\,\mathrm s^{-1}`$ | 340 km | 1.2° | $`7.9\cdot10^{-7}`$ and $`9.8\cdot10^{-7}`$ | $`7.1\cdot10^{-7}`$ and $`6.6\cdot10^{-7}`$ |

The two numbers in each cell are for $`s=+1`$ and $`s=-1`$. In the 8 cancelled modes the ratio is below $`10^{-12}`$. The second solver (`galerkin.py`) gives $`2\cdot10^{-6}`$ to $`5\cdot10^{-6}`$ for case c, with all its modes. The tables are `seabed_M2_S2_c.csv` and `seabed_M2_S2_e.csv`. These seamounts are not wide enough for the proofs above, and only a finite number of modes was cancelled. They show that the effect does not need extremely wide seamounts.

## References

* E. Zehnder, Generalized implicit function theorems with applications to some small divisor problems, I, *Comm. Pure Appl. Math.* 28 (1975), 91–140.
* I. Ekeland, É. Séré, A surjection theorem for maps with singular perturbation and loss of derivatives, *J. Eur. Math. Soc.* 23 (2021), 3323–3349.
* R. S. Hamilton, The inverse function theorem of Nash and Moser, *Bull. Amer. Math. Soc.* 7 (1982), 65–222.
* The references in `README.md` and `PROOF.md`.
