# Five questions about accelerating a warp drive

Units: $`G=c=1`$ unless shown. Signature $`(-,+,+,+)`$. DEC and SEC are the dominant and strong energy conditions. A *warp shell* is a body with an exactly flat cavity (the cabin), a wall of matter, and an outside region. The *passenger* is a test particle in the cabin.

## 0. The questions and where they come from

- **Q1. Must the cabin shrink when the ship gains speed?** Bolívar, Abellán and Vasilev, arXiv:2612.29547 (2026). Their cabin shrinks as $`e^{-6\Xi}`$. They ask if several layers could separate the size of the cabin from the size of the radiating boundary.
- **Q2. Can the ship turn while the engine runs, with a weightless passenger?** Le, arXiv:2606.22531v4 (2026), after Theorem 3.3: "Axis changes during nonzero thrust are not covered."
- **Q3. What is the least fuel when gravity is fully included?** Le reaches $`e^{-3L}`$ for exact shells, and $`e^{-L}`$ only without gravity.
- **Q4. How strongly can the ship accelerate with a weightless passenger?** Bolívar et al. say that their amplitude is not an estimate of the largest admissible acceleration. Fuchs et al., arXiv:2405.02709 (2024), say that the necessary mass can become untenable.
- **Q5. Can the passenger steer in real time from the cabin?** Le remarks that later commands need causal communication. This is a remark there, not a posed problem. In faster-than-light bubbles the passenger cannot steer (Krasnikov 1998; Everett and Roman 1997).

**Short answers.** Q1: no. Q2: yes. Q3: the ideal rocket limit $`e^{-L}`$, which can be approached and not reached. Q4: $`GM/(3R^2)`$ in Newtonian gravity, and also at leading order for light relativistic ships that satisfy SEC; exact relativistic ships come as near to it as desired. Q5: yes.

## 1. The metric

Let $`n=x/|x|`$ on the unit sphere $`S^2`$ with round metric $`\gamma`$, connection $`D`$ and Laplacian $`\Delta`$. Let $`a(u)\in\mathbb R^3`$, $`m(u)>0`$ and $`f(u,n)`$ be smooth. Put $`V=D(a\cdot n)=a-n(a\cdot n)`$, a tangent field of $`S^2`$. Let $`K_f=e^{2f}(1+\Delta f)`$ be the Gauss curvature of $`e^{-2f}\gamma`$, and $`\Delta_f=e^{2f}\Delta`$.

**Lemma 1 (outside region).** For $`r>0`$ the metric

```math
g_{\rm out}=-\Big[K_f-\frac{2m}{r}-2r\,(f_u-V\cdot Df-a\cdot n)\Big]du^2-2\,du\,dr+r^2e^{-2f}\,\gamma(dn+V\,du,\;dn+V\,du)
```

has the Einstein tensor $`G=8\pi T`$ with $`T=\dfrac{F}{4\pi r^2}\,du\otimes du`$ and

```math
F=-m'+3m\,(f_u-V\cdot Df-a\cdot n)+\tfrac14\Delta_fK_f.\qquad\mathrm{(1)}
```

*Proof.* Let $`\Phi_u`$ be the flow on $`S^2`$ with $`\partial_u\Phi_u(\omega)=-V(u,\Phi_u(\omega))`$. With $`n=\Phi_u(\omega)`$ we get $`dn+V\,du=d\Phi_u(d\omega)`$. $`V`$ is a conformal Killing field of $`\gamma`$, so $`\Phi_u`$ is a conformal map and $`\Phi_u^*(e^{-2f}\gamma)=P^{-2}\gamma`$ for a function $`P(u,\omega)`$. The Lie derivative gives $`\partial_u\ln P=f_u-V\cdot Df+\tfrac12\operatorname{div}V=f_u-V\cdot Df-a\cdot n`$, because $`\operatorname{div}V=\Delta(a\cdot n)=-2a\cdot n`$. Thus $`g_{\rm out}`$ is the Robinson–Trautman metric with pure radiation in its standard form, and (1) is its known field equation (Stephani et al., *Exact Solutions*, chapter 28; for photon rockets of this type see Dain, Moreschi and Gleiser). The program `test_exterior.py` confirms all components by computer algebra in the axisymmetric case for arbitrary $`m`$, $`a`$, $`f`$. The program `test_wall.py` confirms them numerically without symmetry. ∎

For $`f=0`$ this is the Kinnersley photon rocket with $`F=-m'-3m\,a\cdot n`$. When $`a=0`$ and $`f=0`$ on an interval, the outside is a Schwarzschild metric of mass $`m`$. The rest frames at different times are related by $`\Lambda'=\Lambda B(a)`$, where $`B(a)`$ is the boost generator. Thus the four-velocity $`v(u)`$ of the rest frame moves in the hyperbolic space $`H^3`$ with speed $`|a|`$ and without rotation of the axes. Each smooth curve in $`H^3`$ occurs for some $`a(u)`$. When $`f=0`$, the Bondi four-momentum is $`m\,v`$.

If $`F\ge0`$, then $`T`$ is a null dust with nonnegative density. It satisfies DEC and SEC.

**Lemma 2 (static wall).** Let $`0< R_0< R_1`$ and $`2m/R_1<4/5`$. Put $`\mu(r)=m\,(r^3-R_0^3)/(R_1^3-R_0^3)`$ on $`[R_0,R_1]`$, $`\mu=0`$ for $`r< R_0`$, $`\mu=m`$ for $`r>R_1`$. Let $`\psi=0`$ for $`r\ge R_1`$ and $`\psi_r=\mu_r/(r-2\mu)`$. The metric

```math
g_s=-A\,du^2-2e^{\psi}\,du\,dr+r^2\gamma,\qquad A=e^{2\psi}\Big(1-\frac{2\mu}{r}\Big),
```

is a static solution with density $`\rho=3m/(4\pi(R_1^3-R_0^3))`$, radial pressure $`0`$ and tangential pressure $`p=\rho\mu/(2(r-2\mu))`$ in the wall. In the wall $`0\le p< \rho`$. Thus DEC and SEC hold strictly there, up to and including both faces. $`A`$ is a $`C^1`$ function of $`r`$.

*Proof.* The field equations are $`\mu_r=4\pi r^2\rho`$ and $`\psi_r=4\pi r(\rho+p_r)/(1-2\mu/r)`$. The given $`\psi`$ is the case $`p_r=0`$. Conservation then gives $`2p/r=\rho\mu/(r(r-2\mu))`$. The function $`\mu/r`$ increases in the wall, so $`2\mu/r<4/5`$, which is the same as $`p< \rho`$. Finally $`A_r=e^{2\psi}\big(2\psi_r(1-2\mu/r)-2\mu_r/r+2\mu/r^2\big)=2e^{2\psi}\mu/r^2`$, and this is continuous. ∎

**The ship.** Let $`\eta(r)`$ be smooth, $`0`$ near $`r\le R_0`$ and $`1`$ near $`r\ge R_1`$. Let $`m`$, $`a`$, $`f`$ depend on $`u`$ as above. Define on $`\mathbb R\times\mathbb R^3`$

```math
g=-\big[A+\eta(K_f-1)-2r\eta(f_u-V\cdot Df-a\cdot n)\big]du^2-2e^{\psi}du\,dr+r^2e^{-2\eta f}\gamma(dn+\eta V\,du,\;dn+\eta V\,du)\qquad\mathrm{(2)}
```

with $`A`$ and $`\psi`$ of Lemma 2 for the mass $`m(u)`$.

**Lemma 3.**

(a) For $`r\ge R_1`$, $`g=g_{\rm out}`$.

(b) For $`r\le R_0`$, $`g=-dU^2-2\,dU\,dr+r^2\gamma`$ with $`dU=e^{\psi(R_0;m(u))}du`$. This is exactly flat. With $`T=U+r`$ the cabin is the ball $`r\le R_0`$ at rest in an inertial frame. The curve $`r=0`$ is a geodesic with proper time $`T`$. The distance from the passenger to each point of the cabin wall is $`R_0`$ at all times.

(c) The faces $`r=R_0`$ and $`r=R_1`$ carry no surface layer.

(d) The level sets of $`u`$ are the future light cones of the passenger's events, and $`J^+(\text{passenger at }u_0)=\{u\ge u_0\}`$. The spacetime is stably causal.

*Proof.* (a) and (b) are direct. The shift is zero in the cabin.

(c) The faces are hypersurfaces $`r=\text{const}`$. The only first $`r`$-derivatives in the second fundamental form $`K_{ab}=-N\,\Gamma^r_{ab}`$ ($`a`$, $`b`$ tangential) are those of $`g_{uu}`$, $`g_{uA}`$ and $`g_{AB}`$, because $`g_{rr}=g_{rA}=0`$ and $`g_{ur}`$ enters only through tangential derivatives. The $`r`$-derivatives of $`g_{uA}`$ and $`g_{AB}`$ are continuous. That of $`g_{uu}`$ is continuous by Lemma 2, for each value of $`m(u)`$. So $`K_{ab}`$ is continuous.

(d) $`g_{rr}=g_{rA}=0`$ gives $`g^{uu}=0`$. So $`du`$ is null, $`u`$ does not decrease along future causal curves, and the radial null geodesics from $`r=0`$ generate $`\{u=u_0\}`$. A point with $`u>u_0`$ can be reached from the passenger at $`u_0`$: go along $`r=0`$ and then along a cone. For stable causality use $`t=u+h(r)`$ with $`h'>0`$. Away from $`r=0`$, $`g(\nabla t,\nabla t)=-2h'e^{-\psi}+h'^2g^{rr}`$. The functions $`a`$, $`f`$ and their derivatives are bounded, so $`g^{rr}\le C(1+r^2)`$, and $`h'=\varepsilon_0/(1+r^2)`$ with small $`\varepsilon_0`$ makes this negative. At $`r=0`$ the function $`t`$ is only continuous. Near $`r=0`$ the metric is flat and $`t`$ still increases strictly along each future causal curve, because $`u=\text{const}`$ is a light cone and $`h`$ increases along it. A continuous function that increases strictly along all future causal curves gives stable causality (Hawking). ∎

**Lemma 4 (slow maneuvers keep the energy conditions).** Fix $`R_0`$, $`R_1`$, $`\eta`$ and a compact interval of masses $`[m_1,m_2]`$ with $`2m_2/R_1<4/5`$. There is $`\varepsilon>0`$ such that the wall satisfies DEC and SEC strictly at all times when $`m\in[m_1,m_2]`$ and $`a`$, $`m'`$, $`f`$ and the derivatives of these that occur in the curvature are smaller than $`\varepsilon`$.

*Proof.* In the wall, up to both faces, $`T`$ is a continuous function of these quantities and of $`(m,r,n)`$. It is the static $`T`$ of Lemma 2 when they are zero. Strict DEC says that $`-T^a{}_bv^b`$ is future timelike for all future causal $`v\ne0`$. Strict SEC says that $`(T_{ab}-\tfrac12Tg_{ab})v^av^b>0`$ for these $`v`$. Both are open conditions, and $`(m,r,n)`$ and the normalized $`v`$ range over a compact set. ∎

## 2. Theorem 1 (Q1 and Q2)

**Theorem 1.** Let $`0< R_0< R_1`$ and $`2m_i/R_1<4/5`$. Let $`v`$ be a curve of finite length $`L`$ in $`H^3`$ that consists of finitely many smooth regular arcs. There is a spacetime of the form (2) such that:

1. before and after the trip the ship is static with masses $`m_i`$ and $`m_f`$, and the exterior rest frame follows the whole curve $`v`$, also through its bends, while the engine runs;
2. the cabin is exactly flat and is a ball of the same radius $`R_0`$ at all times, and the passenger at its center is in free fall during the whole trip;
3. the wall satisfies DEC and SEC strictly, the outside contains only nonnegative null dust, and there is no surface layer;
4. $`m_f=m_ie^{-3L}`$.

*Proof.* Take $`f=0`$. Parametrize each arc by a smooth function $`\ell(u/\tau)`$ of rapidity with all derivatives zero at its ends. Then $`a=O(1/\tau)`$, and all $`u`$-derivatives of $`a`$ are $`O(1/\tau^2)`$. Set $`m'=-3m|a|`$. Here $`|a|`$ is the derivative of the arc length, which is smooth. Then $`F=3m(|a|-a\cdot n)\ge0`$. The mass stays in $`[m_ie^{-3L},m_i]`$. For large $`\tau`$, Lemma 4 applies. The other claims are Lemma 3. ∎

*Remarks.* (i) The answer to Q1 is no: one layer of constant size is sufficient. Le's thin shells already return to the same radius between burns, but there the passenger at the center is supported and not in free fall. The earlier shrinking kept the compactness constant for convenience of the estimates; it is not a physical necessity. The price is time. If $`a=\kappa m/R_0^2`$ and the exhaust has focus $`c`$ (section 3), the time to reach rapidity $`\Xi`$ is $`\frac{cR_0^2}{\kappa m_i}(e^{\Xi/c}-1)`$. (ii) A trip from rest to rest with cruise rapidity $`\Xi`$ and a coast of any duration moves the passenger any distance that is larger than the distance of the start and stop phases. Its curve has length $`2\Xi`$. (iii) A flat cabin always has coordinates with zero shift. Fuchs et al. left open if a freely falling passenger can be carried through an acceleration without a nonzero shift in the cabin. Metric (2) is an exact example.

## 3. Theorem 2 (Q3)

**Theorem 2.** (a) (Le, Lemma 2.1.) If the Bondi four-momentum $`P=Mv`$ of an isolated system changes only by an outgoing flux whose four-momentum is future causal or zero (matter that obeys DEC, and gravitational waves), then $`M_f\le M_ie^{-L}`$, where $`L`$ is the length of the curve $`v`$ in $`H^3`$. Equality is impossible for a nonzero smooth flux.

(b) For each curve $`v`$ as in Theorem 1 with $`L>0`$ and each $`\delta>0`$ there is a spacetime (2) with properties 1–3 of Theorem 1 and $`m_f\ge m_ie^{-(1+\delta)L}`$.

In (b) the curve $`v`$ is that of the rest frame of the Robinson–Trautman metric. When $`f\ne0`$ the Bondi momentum is $`\frac{m}{4\pi}\int e^{3f}(1,n)\,d\Omega`$ in this frame. Because $`f`$ has only parts with $`l\ge2`$, its direction differs from $`v`$ by $`O(f^2)=O(\tau^{-2})`$. The two curves have the same ends, and their lengths differ by a term that vanishes as $`\tau\to\infty`$.

Thus the least fuel of a self-gravitating warp shell with a weightless passenger is the ideal rocket value. The factor 3 in the exponent of the earlier exact solutions belongs to the dipole exhaust, not to gravity.

*Proof of (b).* Le used the Poisson kernel for the same limit without gravity (Corollary 6.4 there). Here it is built into the exact metric. Let $`0< c<1`$ and let $`b(u)=-a/|a|`$ be the exhaust direction. The Poisson kernel $`A_c(q)=(1-c^2)(1-2cq+c^2)^{-3/2}=\sum(2l+1)c^lP_l(q)`$ has mean $`1`$ on $`S^2`$, first moment $`c\,b`$, and minimum $`(1-c)/(1+c)^2>0`$. Let

```math
G_c(q)=\sum_{l\ge2}\frac{4(2l+1)c^l}{(l-1)l(l+1)(l+2)}P_l(q).
```

Then $`\tfrac14\Delta(\Delta+2)G_c=A_c-1-3cq`$. $`G_c`$ is smooth. Let $`\lambda=|a|/c`$, $`f=m\lambda G_c(b\cdot n)`$ and $`-m'=m(\lambda+\nu)`$, with $`\nu\ge0`$ given below. The linear part of $`\tfrac14\Delta_fK_f`$ in $`f`$ is $`\tfrac14\Delta(\Delta+2)f=m\lambda(A_c-1-3c\,b\cdot n)`$, and $`-3m\,a\cdot n=3m\lambda c\,b\cdot n`$. So (1) gives

```math
F=m\lambda A_c(b\cdot n)+m\nu+E,\qquad E=3m(f_u-V\cdot Df)+\big[\tfrac14\Delta_fK_f-\tfrac14\Delta(\Delta+2)f\big].
```

Use the parametrization of Theorem 1. On each arc $`b`$ is a smooth function of the arc length, so $`b'=O(\lambda)`$ in the frame that is transported without rotation. Hence $`f_u`$, $`V\cdot Df`$ and the bracket are $`O(\tau^{-2})`$, uniformly in $`n`$, also at the ends of the arcs. Take $`\nu=C\tau^{-2}\zeta(u/\tau)`$ with a fixed smooth $`\zeta\ge0`$ that is $`1`$ on the burn and has compact support. For large $`C`$, $`F\ge0`$. All perturbations in the wall are $`O(1/\tau)`$, so Lemma 4 applies for large $`\tau`$. The mass law is $`m_f=m_i\exp(-L/c-O(1/\tau))`$. Choose $`c`$ near $`1`$ and then $`\tau`$ large. ∎

*Numbers.* Mass left after start, cruise and stop: at $`0.1c`$ (one tenth of the speed of light) the limit is 82% (dipole exhaust: 55%); at one half of the speed of light it is 33% (dipole: 3.7%).

*Gravitational waves.* With $`f\ne0`$ the outside also contains gravitational waves with a flux of order $`f^2=O(\tau^{-2})`$. They are included in (a) and are exact in (2). For an engine that uses only gravitational waves, the best efficiency per multipole order is known (Fell, arXiv:2612.13617, 2026).

## 4. Theorem 3 (Q4)

A weightless passenger moves with the ship only if the gravity of the wall pulls the passenger with the acceleration of the ship. A cabin without tides needs a uniform field.

**Theorem 3.** (a) (Newtonian gravity.) Let a mass distribution $`\rho\ge0`$ of total mass $`M`$ lie outside an open ball of radius $`R`$. If its field is uniform in the ball with strength $`g`$, then $`g\le GM/(3R^2)`$. Equality holds exactly when all mass lies on the sphere with a surface density proportional to $`1+\cos\theta`$.

(b) (General relativity.) For each $`\kappa<1/3`$ there are numbers $`R_1/R_0`$ and $`m_*>0`$ such that for each $`m_i< m_*R_0`$ there is an exact spacetime with a flat cavity, a wall in the region $`R_0< r< R_1`$ that satisfies DEC and SEC strictly, and an exact Kinnersley outside with nonnegative flux, whose acceleration is $`a=\kappa m/R_0^2`$ for as long as desired. The cavity contains a ball about the passenger with radius $`R_0(1+O(m_*))`$ in its inertial frame, and the passenger is in free fall.

(c) (Light relativistic ships.) Consider ships with mass $`m\to0`$ and fixed size whose metric in the comoving frame is flat space plus a stationary term of order $`m`$ plus $`o(m)`$, with two derivatives, and whose matter obeys SEC. If the cavity is flat, contains a ball of radius $`R_0`$ about the passenger, and the passenger is in free fall at rest in this frame, then $`a\le(\tfrac13+o(1))\,m/R_0^2`$.

Thus $`1/3`$ is the exact limit for light ships that obey SEC. With DEC alone it is not a limit at this order (see the remarks).

*Proof of (a).* Let $`W(x)=\int G\,dM(y)/|x-y|`$. For $`|x|=R<|y|`$ a direct calculation gives

```math
\frac1{|x-y|}+2x\cdot\nabla_x\frac1{|x-y|}=\frac{|y|^2-R^2}{|x-y|^3}>0.\qquad\mathrm{(3)}
```

Suppose first that the mass keeps a positive distance from the ball. Then $`W+2x\cdot\nabla W\ge0`$ on $`|x|=R`$. Uniformity means $`W=W_0+gz`$ in the ball, so $`W_0+3gz\ge0`$ at $`z=-R`$, that is $`3gR\le W_0`$. Also $`W_0=\int G\,dM(y)/|y|\le GM/R`$. For mass on the sphere, apply this to smaller balls and take the limit. Equality needs $`|y|=R`$ for all mass. A surface layer on the sphere is determined by the potential $`W_0+gz`$ inside; its density is $`(W_0/R+3g\cos\theta)/(4\pi G)`$, and $`3gR=W_0`$ gives $`1+\cos\theta`$. ∎

*Proof of (b).* Step 1 (Newtonian model of mass $`1`$, $`R_0=1`$). Take a layer in $`1< r<1+w`$ with density $`\rho_1(r)(1+k\cos\theta)`$, $`0< k<1`$, and mass $`1-\sigma`$, and a filler with positive density and mass $`\sigma`$ in $`1< r< R_1`$. The field in the cabin is uniform with strength $`\gamma\to k/3`$ when $`w,\sigma\to0`$. The outer dipole moment is $`\delta`$, with $`\delta\to k/3`$. For $`l\ge2`$ add densities $`\rho_l(r)P_l(\cos\theta)`$ in $`R_1/2< r< R_1`$ with

```math
\int\rho_l\,r^{1-l}dr=0,\qquad \frac{4\pi}{2l+1}\int\rho_l\,r^{l+2}dr=\delta^l.
```

The first keeps the field in the cabin uniform. The second makes the outside potential exactly $`1/|x-\delta e_z|`$. These are two linear conditions, and two radial functions solve them with $`|\rho_l|\le C\,l^2(2\delta/R_1)^lR_1^{-3}`$. The sum for $`l\ge2`$ is $`O(R_1^{-5})`$, and the filler density can be taken $`\ge c\,\sigma R_1^{-3}`$. So for large $`R_1`$ the total density $`\rho_N`$ has a positive lower bound in the wall. Choose $`k`$, $`w`$, $`\sigma`$, $`R_1`$ with $`\gamma=\kappa`$.

Step 2 (metric). Let $`w_N`$ be the potential of $`\rho_N`$, positive sign, and $`x=(x,y,z)`$. In coordinates that move with the ship take, for slowly variable $`m=m(t)`$,

```math
g_N=-\big(1-2m(w_N-\gamma z)\big)dt^2+(1+2m\,w_N)\,dx^2.
```

The two potentials differ by the linear function $`\gamma z`$. The linear Einstein tensor is therefore $`G_{00}=8\pi m\rho_N`$, $`G_{ij}=(\delta_{ij}\Delta-\partial_i\partial_j)(m\gamma z)=0`$, and $`G_{0i}=O(m_t)`$. In the cabin $`w_N=w_0+\gamma z`$. There $`g_N`$ agrees up to $`O(m^2)`$ with the exact flat metric $`-(1-2mw_0)dt^2+|dy|^2`$, $`y=x(1+mw_0+m\gamma z)-\tfrac12m\gamma|x|^2e_z`$. In this flat metric $`x=0`$ is $`y=0`$, a geodesic. Outside, $`w_N=1/|x-\delta e_z|`$, and $`g_N`$ agrees up to $`O(m^2)`$ with the Kinnersley metric of mass $`m`$ and acceleration $`a=m\gamma`$ after an explicit change of coordinates: $`\int(1+m\gamma\delta)\,dt=u+r_*-a\,r\,z_K`$ and $`x-\delta e_z=x_K-\tfrac12a\,r^2e_z`$ to first order, with isotropic radius. The integral is necessary because $`m`$ changes by a finite factor during the trip. In the same way the cabin time is $`\int(1-2mw_0)^{1/2}dt`$, so $`dt^2`$ keeps the coefficient $`1-2m(t)w_0`$. Only $`m`$, $`a`$ and their derivatives enter the metric coefficients, so all estimates are local in time. The mass law is $`m'=-3ma=O(m^2)`$. Let $`\chi_{\rm in}`$ and $`\chi_{\rm out}`$ be cut-off functions whose transition is in the wall, and put

```math
g=g_N+\chi_{\rm in}(g_{\rm flat}-g_N^{\rm in})+\chi_{\rm out}(g_K-g_N^{\rm out}),
```

where the superscripts denote the smooth extensions of the inner and outer forms of $`g_N`$. The brackets are $`O(m^2)`$ with two derivatives. So $`g`$ is exactly flat in the cabin and exactly Kinnersley outside, and in the wall $`T=m\rho_N\,dt^2+O(m^2)`$. Because $`\rho_N`$ has a positive lower bound, DEC and SEC hold strictly for small $`m`$. The constants depend only on scaled quantities, and $`m`$ decreases with time, so the estimate holds for the whole trip. To start and stop, let $`k`$ and the densities $`\rho_l`$ change slowly with time; this adds terms $`O(m^2)`$ if the change takes a time of order $`R_0/m`$. The faces carry no surface layer because all three metrics are $`C^{1,1}`$ in these coordinates across the faces: $`w_N`$ is $`C^{1,1}`$. ∎

*Proof of (c).* At order $`m`$ let $`\varphi=-h_{00}/2`$. The $`00`$ component of the Ricci tensor gives $`\Delta\varphi=4\pi(\rho+\operatorname{tr}T)`$, and SEC makes the right side nonnegative. The force on the matter is $`O(m^2)`$, so $`\partial_jT_{ij}=0`$ at order $`m`$, and $`\int T_{ij}\,d^3x=\int\partial_k(x_jT_{ik})\,d^3x=0`$. So the total source is the mass $`m`$. In the comoving frame $`\varphi=-W+az`$, where $`W`$ is the potential of $`\rho+\operatorname{tr}T`$. In the flat cavity $`R_{0i0j}=\partial_i\partial_j\varphi=0`$, so $`W`$ is linear there. The passenger stays at rest, so $`\nabla W=a\,e_z`$. Part (a) for the source $`\rho+\operatorname{tr}T\ge0`$ gives the bound. ∎

*Remarks.* The bound says that the wall must have a mass of at least $`3g/(4\pi G)`$ per unit area of the cabin wall. For $`g=9.8`$ m/s² this is $`3.5\times10^{10}`$ kg/m², for each cabin size. A cabin with a radius of 10 m needs $`4.4\times10^{13}`$ kg, the mass of a rocky body with a radius of 1.6 km. The burnt fraction of the mass does not depend on this number.

If tides are permitted, the limit is weaker. The program `test_accel.py` gives 0.577 when only the quadrupole tide is removed. The exact value is $`1/\sqrt3`$: with $`R=1`$ and integrals over the mass, $`\int\cos\theta\,r^{-2}\le\big(\int\cos^2\theta\,r^{-3}\int r^{-1}\big)^{1/2}=\big(\tfrac13\int r^{-3}\int r^{-1}\big)^{1/2}\le1/\sqrt3`$. For a point mass in front of the passenger the value is 1.

The condition SEC in (c) is necessary for this value. Stresses as large as the density also attract. The program `test_stress.py` solves the linear problem with stresses: it gives the same maximum as without stress when SEC is required, and about $`0.415\,m/R_0^2`$ when only DEC is required. No exact ship above $`1/3`$ is constructed here. For ships that are not light no sharp bound is proved.

## 5. Theorem 4 (Q5)

**Theorem 4.** Fix $`R_0`$, $`R_1`$, $`m_i`$, a lower mass $`m_1>0`$, and $`\varepsilon`$ of Lemma 4. A *command* is a pair of smooth functions $`a(u)\in\mathbb R^3`$ and $`\sigma(u)\ge|a(u)|`$, with $`a`$, $`\sigma`$ and their derivatives in the sense of Lemma 4 smaller than a fixed bound. With $`f=0`$ and $`m'=-3m\sigma`$, each command gives a ship (2) that has properties 2 and 3 of Theorem 1 while $`m\ge m_1`$. If two commands agree for $`u\le u_0`$, then the two spacetimes are identical outside the causal future of the passenger's event at $`u_0`$.

*Proof.* Each metric coefficient in (2) at a point $`(u,r,n)`$ depends only on $`a(u)`$, $`m(u)`$, $`r`$ and $`n`$, and $`m(u)`$ depends only on the command up to $`u`$. By Lemma 3(d), the complement of $`J^+(\text{passenger at }u_0)`$ is $`\{u< u_0\}`$. ∎

So the geometry permits the passenger to decide at each moment on a new thrust and direction. The decision travels at the speed of light and arrives at the inner face of the wall after the time $`R_0/c`$. No schedule must be fixed before the flight, and no part of the ship must act before the signal arrives. The wall and the exhaust must react when the signal passes; the theorem does not give a machine that does this. In a faster-than-light bubble the front wall is outside the future of the passenger, so this is impossible there.

## 6. Limits

- The matter of the wall is described by its stress–energy tensor, which obeys the energy conditions. No equation of state is derived from known materials, and stability of the wall is not proved. Le's question about an elastic body that settles after a turn, and the elastic law requested by Bolívar et al., stay open.
- All ships here are slower than light. Nothing here makes travel faster than light possible.
- The passenger is a test particle.
- Theorem 3(a) is Newtonian. Theorem 3(b) and (c) apply to light ships, and (c) is a statement at leading order that needs SEC.
- The proofs use slow maneuvers. In the examples the burn lasts at least $`10^4`$ times the time that light needs to cross the cabin radius.
- Not peer reviewed.

## 7. Sources

- N. Bolívar, G. Abellán, I. Vasilev, *Accelerating thin shells with geodesic passengers*, arXiv:2612.29547 (2026).
- A. T. Le, *Radiative steering of warp shells*, arXiv:2606.22531v4 (2026).
- J. Fuchs et al., *Constant velocity physical warp drive solution*, arXiv:2405.02709 (2024).
- A. Bobrick, G. Martire, *Introducing physical warp drives*, arXiv:2102.06824 (2021).
- S. D. B. Fell, *The gravitational engine*, arXiv:2612.13617 (2026).
- W. Kinnersley, *Field of an arbitrarily accelerating point mass*, Phys. Rev. 186, 1335 (1969).
- S. Dain, O. M. Moreschi, R. J. Gleiser, *Photon rockets and the Robinson–Trautman geometries*, arXiv:gr-qc/0203064.
- H. Stephani et al., *Exact Solutions of Einstein's Field Equations*, 2nd ed., Cambridge (2003), chapter 28.
- S. V. Krasnikov, Phys. Rev. D 57, 4760 (1998). A. E. Everett, T. A. Roman, Phys. Rev. D 56, 2100 (1997).
