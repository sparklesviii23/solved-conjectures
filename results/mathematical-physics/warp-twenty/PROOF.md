# Twenty open questions about warp drives

Units: $`G=c=1`$, signature $`(-,+,+,+)`$, $`G_{ab}=8\pi T_{ab}`$. NEC, WEC, DEC, SEC are the null, weak, dominant and strong energy conditions. ANEC is the averaged null energy condition. Not peer reviewed.

**Class N (Natário class).** The metric is $`ds^2=-dt^2+|dx-\beta\,dt|^2`$ with a shift $`\beta(t,x)\in\mathbb R^3`$. It contains the drives of Alcubierre, Natário, Lentz (smoothed) and Rodal. The Eulerian observers $`n=\partial_t+\beta\cdot\nabla`$ are geodesic. Notation: $`K_{ij}=\tfrac12(\partial_i\beta_j+\partial_j\beta_i)`$, $`\theta=\mathrm{tr}\,K`$, $`\sigma^2=K_{ij}K_{ij}-\tfrac13\theta^2`$, $`\omega=\nabla\times\beta`$, $`\rho=T(n,n)`$, $`\bar p`$ = mean of the three pressures that the Eulerian observer sees. *Localized* means: for all $`t`$ in a neighbourhood of each time, uniformly, $`\beta=O(r^{-1-\epsilon})`$, $`\partial\beta=O(r^{-2-\epsilon})`$, $`\partial_t\beta=o(r^{-2})`$ for $`r\to\infty`$, or $`\beta=0`$ outside one ball. The usual profiles (tanh, $`e^{-r^4}`$) are localized.

**Class F (flat outside).** A globally hyperbolic, connected space-time $`M`$ with Cauchy surfaces that are compact inside the tube, that is exactly Minkowski space outside a tube $`\mathbb R\times B`$, where $`B`$ is a closed ball of radius $`R`$. Inside the tube the metric is any smooth metric: any lapse, any shift, curved space, any speed, any change in time. A compact drive of class N whose whole trip stays in one ball is of class F (see Result 7). A bubble that cruises for ever is not of class F; for it use Theorem 1.

## Part I. Energy conditions

### Result 1. Can any drive of the standard class obey the energy conditions?

**Source.** Celmaster and Rubin, arXiv:2511.18251 (2025): there "has continued to be murkiness about whether a WEC-compliant Natario warp drive can be constructed", and it is still a question whether one can create such a drive "by relaxing any of the conditions of the no-go theorems". Santiago, Schuster, Visser, arXiv:2105.03079, prove WEC violation, and NEC violation "under plausible subsidiary conditions". Barzegar, Buchert, Vigneron, arXiv:2602.16495, Theorem IV.34, prove NEC violation with conditions at infinity. Equation (1) below is also in the paper of Santiago et al., Section 7. New here, as far as known: the exact integral of $`\rho+\bar p`$ and the violation of the NEC at each separate instant, without a condition on the time before and after.

**Theorem 1.** For each localized drive of class N and each time $`t`$

```math
\int\rho\,d^3x=-\frac1{32\pi}\int|\omega|^2d^3x,\qquad \int(\rho+\bar p)\,d^3x=-\frac1{16\pi}\int|\omega|^2d^3x .
```

If $`\beta(t,\cdot)\ne0`$, then at this time $`t`$ there are points with $`\rho<0`$ for the Eulerian observers, and points where the NEC is violated. No condition on speed or on the past or future is necessary. The first formula and the statement on $`\rho`$ remain true for Lipschitz continuous $`\beta`$ with compact support (shifts with kinks, but without jumps); then $`\rho<0`$ on a set of positive measure.

*Proof.* The Hamiltonian constraint is $`16\pi\rho=\theta^2-K_{ij}K_{ij}`$. The Raychaudhuri equation is $`n(\theta)=-K_{ij}K_{ij}-4\pi(\rho+3\bar p)`$. Eliminating $`\rho`$ gives

```math
12\pi(\rho+\bar p)=-(\partial_t+\beta\cdot\nabla)\theta-\tfrac32\sigma^2 .\qquad\mathrm{(1)}
```

Integration by parts, without terms at infinity because $`\beta`$ is localized, gives $`\int K_{ij}K_{ij}=\int\theta^2+\tfrac12\int|\omega|^2`$, $`\int\partial_t\theta=0`$ and $`\int\beta\cdot\nabla\theta=-\int\theta^2`$. This gives both formulas. Let $`\rho\ge0`$ everywhere at the time $`t`$. Then $`\omega=0`$ and $`\rho=0`$. So $`\beta=\nabla\varphi`$, and $`\varphi`$ can be chosen with $`\varphi\to0`$ at infinity. Write $`\sigma_2`$ for the sum of the three products of pairs of eigenvalues of $`D^2\varphi`$. Then $`8\pi\rho=\sigma_2(D^2\varphi)`$. If $`\varphi\ne0`$, let $`\max\varphi>0`$ (otherwise use $`-\varphi`$, which has the same $`\sigma_2`$). Choose a ball outside which $`\varphi< \frac12\max\varphi`$, and then $`\epsilon>0`$ so small that $`\varphi+\epsilon|x|^2`$ has an interior maximum in this ball. There $`D^2\varphi\le-2\epsilon I`$, so $`\sigma_2\ge12\epsilon^2>0`$, a contradiction. So $`\varphi=0`$. For Lipschitz $`\beta`$ the estimate of Aleksandrov, Bakelman and Pucci gives a set of positive measure on which $`D^2\varphi\le0`$ and $`\det D^2\varphi\neq0`$, so $`\sigma_2>0`$ there. Now let the NEC be true at the time $`t`$. The mean of $`T(n+s,n+s)`$ over all unit vectors $`s`$ is $`\rho+\bar p\ge0`$. So $`\omega=0`$ and $`\rho+\bar p=0`$. The momentum density is zero, because $`8\pi j_i=\partial_i\theta-\partial_jK_{ij}=0`$ up to sign for $`\omega=0`$. The NEC then gives $`S_{ss}\ge-\rho`$ for each $`s`$ with mean value zero, so $`S_{ij}=-\rho\delta_{ij}`$ and $`T=-\rho g`$ on the slice. By (1) at each point $`n(\theta)=-\tfrac32\sigma^2`$. For $`\omega=0`$ the spatial Einstein equations and momentum conservation give $`\nabla\rho=0`$, see the note below. So $`\rho=0`$, and $`\varphi=0`$ as before. ∎

*Note.* Here $`T=-\rho g`$ is known only on one slice, so $`\nabla\rho=0`$ needs a reason. The momentum conservation law for $`n`$ geodesic is $`\partial_jS_{ij}+(\mathcal L_nj)_i+\theta j_i=0`$. For $`\omega=0`$ at the time $`t`$ only, $`\mathcal L_nj`$ contains $`\partial_t\omega`$: $`8\pi\,j=-\tfrac12\nabla\times\omega`$ up to sign. So $`\nabla\rho=\nabla\times a`$ and $`\Delta\rho=0`$. A harmonic function that goes to zero at infinity is zero.

*The uniform condition is necessary.* If the support of $`\beta(t,\cdot)`$ is a ball for each $`t`$, but is not bounded for $`t`$ near $`t_0`$, one can choose $`\partial_t\beta=-cx`$ at $`t_0`$. This adds $`c/4\pi`$ to $`T(n+s,n+s)`$ everywhere, and the NEC holds at $`t_0`$ for large $`c`$.

### Result 2. Does an expanding or closed universe open a loophole?

**Source.** Garattini and Zatrimaylov, arXiv:2502.13153: a bubble in de Sitter space with positive energy density, "NEC and WEC satisfied up to a total divergence". Barzegar et al., conclusion: the violation of the NEC might be avoided in a cosmological setting, for example with closed space.

**Theorem 2.** Let $`\beta=H(t)x+b`$ with $`b`$ compact, or let space be a flat torus and $`b`$ periodic (then $`\beta=Hx+b`$ describes an expanding torus). Let $`\rho_0,p_0`$ be the values for $`b=0`$. Then

```math
\int(\rho-\rho_0)=-\frac1{32\pi}\int|\nabla\times b|^2,\qquad \int\big[(\rho+\bar p)-(\rho_0+p_0)\big]=-\frac1{16\pi}\int|\nabla\times b|^2 .
```

(a) In de Sitter space ($`\rho_0+p_0=0`$, $`H\ge0`$), each bubble $`b\neq0`$ that is zero outside a ball has points where the NEC is violated, and points where $`\rho< \rho_0`$. (b) In a universe with matter, $`\rho_0+p_0>0`$, each sufficiently slow and smooth bubble obeys the NEC. If the DEC is strict in the background, it obeys the DEC also. A bubble that obeys the NEC satisfies $`\frac1{16\pi}\int|\nabla\times b|^2\le(\rho_0+p_0)\,\mathrm{Vol}(\mathrm{supp}\,b)`$.

*Proof.* With $`k_{ij}=\partial_{(i}b_{j)}`$, $`\vartheta=\nabla\cdot b`$: $`16\pi(\rho-\rho_0)=4H\vartheta+\vartheta^2-k_{ij}k_{ij}`$. In (1) the shear contains only $`b`$, and $`\int(Hx+b)\cdot\nabla\vartheta=-\int(3H+\vartheta)\vartheta=-\int\vartheta^2`$, because $`\int\vartheta=0`$. On the torus use the derivative $`\partial_t+Hx\cdot\nabla`$ in comoving coordinates; the result is the same. The rest is as in Theorem 1. (a) If the NEC is true, then $`\nabla\times b=0`$, $`\rho+\bar p=0`$ and, as before, $`S_{ij}=-\rho\delta_{ij}`$ with $`\rho`$ constant in space, so $`\rho=\rho_0`$. So $`4H\Delta\varphi+2\sigma_2(D^2\varphi)=0`$ with $`b=\nabla\varphi`$, $`\varphi`$ compact. For $`H=0`$ this is Theorem 1. For $`H>0`$ write it as $`\sigma_2(A)=3H^2`$ with $`A=HI+D^2\varphi`$. Outside the ball $`A=HI`$. Since $`\sigma_2(A)>0`$ everywhere and $`\sigma_2(A)>0`$ excludes $`\mathrm{tr}\,A=0`$, the trace stays positive, so $`A`$ is everywhere in the cone $`\Gamma_2=\{\sigma_1>0,\sigma_2>0\}`$. There the equation is elliptic, and $`\sigma_2(HI+D^2\varphi)-\sigma_2(HI)=0`$ is a linear elliptic equation for $`\varphi`$ without a term of order zero (the segment between two matrices of the convex cone $`\Gamma_2`$ stays in it). The maximum principle gives $`\varphi=0`$. The proof for $`\rho\ge\rho_0`$ everywhere is the same, because then $`\int(\rho-\rho_0)\le0`$ gives $`\rho=\rho_0`$ and $`\nabla\times b=0`$. (b) $`T(k,k)`$ for $`k=n+s`$ depends continuously on $`b`$, its first two space derivatives and $`\partial_t\nabla b`$ (small on a bounded time interval), and is $`\rho_0+p_0>0`$ for $`b=0`$. ∎

**Meaning.** The positive energy density of the de Sitter bubble is only a part of the dark energy that was there before. Matter in the background can help in principle, but very little: with today's density the inequality limits the rotational part of a bubble of 100 m to speeds of the order $`H\cdot`$(size), about $`10^{-16}`$ m/s. The inequality does not limit curl-free bubbles.

### Result 3. Do other geometries help: lapse, curved space, any shape?

**Source.** Schuster, Santiago, Visser, arXiv:2205.15950, conclusion: for the future, relax the unit lapse, or allow curved spatial slices.

**Theorem 3.** A space-time of class F that obeys the NEC is Minkowski space.

So each drive with an exactly flat outside whose trip stays in a bounded region needs matter that violates the NEC, for any internal design and any speed.

**What was known.** Chruściel, gr-qc/0406077, Theorem 1.3, proves this if the space-time also has a smooth conformal completion and satisfies a condition on complete null geodesics ("weakly asymptotically regular"). That result was not used in the literature on drives that was examined. New here is only that the additional condition is not necessary, and a proof with areas.

*Proof.* **Step 1: fronts.** Choose a direction, say $`x`$, and $`a>R`$, $`\tau\in\mathbb R`$. Let $`\Pi`$ be the plane $`\{x=-a,\ t=\tau-a\}`$, with points $`y\in\mathbb R^2`$. Put $`u=t-x-\tau`$. For $`L>R`$ let $`w_L(y)`$ be the smallest $`u`$ of all points $`(x=L,y)`$ in $`J^+(\Pi)`$. A curve that leaves the tube much earlier than it enters it could be closed through the flat outside to a causal loop, so $`w_L`$ is bounded below and only a bounded part of $`\Pi`$ matters. By global hyperbolicity this minimum is attained on a null geodesic that starts at $`\Pi`$ at a right angle to $`\Pi`$, moves to the right, and has no focal point of $`\Pi`$ before its end. If such a geodesic starts at $`|y_-|>R`$, it never meets the tube, and arrives with $`y=y_-`$, $`u=0`$. Let $`G_L\subset\{|y_-|\le R\}`$ be the set of starting points of the other minimizing geodesics.

**Step 2: area.** Let $`J`$ be the area factor of the null congruence from $`\Pi`$. $`J=1`$, $`J'=0`$ at the start, and by the Raychaudhuri equation and the NEC $`(\sqrt J)''\le0`$. So $`0\le J\le1`$ up to the end. So the arrival points of the geodesics of $`G_L`$ form a set of area at most $`|G_L|\le\pi R^2`$. The area here is the area of the front $`\{t=L+\tau+w_L(y)\}`$, which is $`\int\sqrt{1-|\nabla w_L|^2}\,dy`$. The geodesics of $`G_L`$ leave the tube at some $`x\le R`$, $`|y|\le R`$ and are then straight, so $`|\nabla w_L(y)|\le(|y|+R)/(L-R)`$.

**Step 3: no advance.** Let $`-\delta=\inf_{L,y}w_L<0`$. The infimum is finite, because a curve that arrives with $`u<0`$ enters the tube and leaves it in a bounded time interval. Choose a point with $`w<-\delta/2`$. From this point light goes through the flat outside to $`(L,y)`$ and arrives with $`u\le-\delta/2+|y-y_*|^2/(2(L-L_*))`$. For fixed $`\rho>R`$ and large $`L`$ this is negative for all $`|y|< \rho`$. So all these points are reached by geodesics of $`G_L`$. By Step 2, $`\pi\rho^2(1-o(1))\le\pi R^2`$ for $`L\to\infty`$. This is false. So $`w_L\ge0`$.

**Step 4: no delay.** Points with $`|y|< R`$ are reached by geodesics of $`G_L`$, since all others arrive with $`|y|>R`$ (or $`=R`$). For $`|y|< R`$ light that passes outside the tube gives $`w_L(y)\le2R^2/(L-R)`$. By Step 2, $`|G_L|\ge\pi R^2-o(1)`$. The sets $`G_L`$ are closed (limit of minimizing geodesics with bounded end points) and decrease with $`L`$. So their intersection has full measure in the disc, and it is closed, so it is the full disc. So each geodesic from $`\Pi`$ is minimizing for ever. Then $`\sqrt J`$ is concave and positive on $`[0,\infty)`$ with slope zero at the start, so $`J\equiv1`$. Raychaudhuri gives zero shear and $`R_{kk}=0`$, and the shear equation gives $`R(X,k,k,Y)=0`$ for all $`X,Y\perp k`$ along the geodesic. The null second fundamental form is zero, so the direction of $`k`$ is constant on the part of the front behind the tube, and the geodesics leave the tube with $`w_L=0`$ and $`y=y_-`$.

**Step 5: all points and all directions.** For the direction $`e`$ let $`F_e(\tau,y,s)`$ be the point with parameter $`s`$ on the geodesic from $`y\in\Pi_\tau`$. $`F_e`$ is continuous and, by the entry and exit argument of Step 1, proper. Outside the tube the rays are the rays of Minkowski space (only the affine parameter can be different). It is injective: if geodesics of $`\Pi_\tau`$ and $`\Pi_{\tau'}`$, $`\tau< \tau'`$, meet, then one can go from $`\Pi_{\tau'}`$ to the front $`u=0`$ of $`\Pi_\tau`$, an advance. If two geodesics of the same $`\Pi_\tau`$ meet, they do not minimize after this point. So $`F_e`$ is a homeomorphism onto $`M`$ (invariance of domain), and $`M`$ is contractible. At each point $`p`$ this gives a null direction $`k_e(p)`$, continuous in $`e`$ and $`p`$. The map $`e\mapsto k_e(p)`$ from the sphere to the sphere of null directions has degree 1, because this is so outside the tube. So it is onto. So $`R(X,k,k,Y)=0`$ for all null $`k`$ and $`X,Y\perp k`$. This is true only for constant curvature. The curvature is zero outside, so $`M`$ is flat. $`M`$ is simply connected, so there is a local isometry to Minkowski space that is the identity outside the tube. It maps the rays of $`F_e`$ to the same rays of Minkowski space, so it is one to one and onto. ∎

*Related results.* With the DEC in place of the NEC the statement follows from the positive mass theorem. The idea to use light fronts goes back to Penrose, Sorkin and Woolgar. Gao and Wald, gr-qc/0007021, discuss the same setting with the generic condition. See also Paternain and Woolgar, arXiv:2606.28689.

### Result 4. Does travel ahead of light always need negative energy?

**Source.** Olum (1998) proved this with the *generic condition*. According to arXiv:2602.18023 and the papers cited there, this condition fails for a wide class of drives, also for the drive of Alcubierre. For the special metrics of Alcubierre and Natário the violation is known from direct calculation; a general theorem without the condition was not found.

**Theorem 4.** Let $`M`$ be of class F and let a causal curve go from the plane $`\{x=-a\}`$ to a plane $`\{x=L\}`$ and arrive earlier than all light outside the tube: $`\Delta t< L+a`$. Then the NEC is violated. The generic condition is not necessary.

*Proof.* Here $`a,L>R`$. This is Step 3 of the proof of Theorem 3. Steps 1 to 3 use only the NEC, global hyperbolicity and the flat outside. ∎

**Meaning.** For a drive of Alcubierre this is true also below the speed of light: light inside the bubble moves with $`1+v`$.

### Result 5. Can modified gravity replace exotic matter?

**Source.** Manish, Umar, Sharma, arXiv:2612.23057 (December 2026), study $`f(R)=R+\alpha R^2`$ for given shapes of the bubble, and exotic matter remains. Is this general?

**Theorem 5.** (a) Let $`M`$ be of class F and let it solve the field equations of metric $`f(R)`$ gravity, $`f'(R)R_{ab}-\tfrac12fg_{ab}-\nabla_a\nabla_bf'+g_{ab}\Box f'=8\pi T_{ab}`$, with $`f'(R)>0`$. If the matter obeys the NEC, then $`M`$ is Minkowski space. (b) The same is true for scalar–tensor gravity with the field $`\phi>0`$, constant outside the tube, and $`\omega(\phi)>-\tfrac32`$.

*Proof.* Put $`F=f'(R)`$. Outside the tube $`R=0`$, so $`F=f'(0)`$ is constant. For null $`k`$ the field equations give $`F R_{kk}-(\nabla\nabla F)_{kk}=8\pi T_{kk}`$. For the metric $`\tilde g=Fg`$

```math
\tilde R_{kk}=R_{kk}-\frac{(\nabla\nabla F)_{kk}}F+\frac32\Big(\frac{k(F)}F\Big)^2=\frac{8\pi T_{kk}}F+\frac32\Big(\frac{k(F)}F\Big)^2\ge0 .
```

$`\tilde g`$ has the same light cones, so it is globally hyperbolic. It is flat outside the tube. By Theorem 3 $`\tilde g`$ is flat, so $`\tilde R_{kk}=0`$ and $`k(F)=0`$ for all null $`k`$. So $`F`$ is constant and $`g`$ is flat. For (b) the factor is $`\phi`$ and $`\tfrac32`$ becomes $`\omega+\tfrac32`$. ∎

*The limit case.* For $`\omega\equiv-\frac32`$ the theorem is false: $`g=\eta/\phi`$ with any $`\phi>0`$ that is constant outside the tube solves the equations with $`T_{ab}=0`$ and is not flat. Its light cones are those of Minkowski space, so it gives no gain in travel time.

*Known method.* The change to the conformal metric is standard; Bronnikov and Starobinsky, gr-qc/0612032, use it to exclude wormholes.

### Result 6. Is the averaged null energy condition violated on complete light rays?

**Source.** Le, arXiv:2602.18023: the integrals there are on finite segments; "they supply no complete-geodesic ANEC conclusion".

**Theorem 6.** Let $`M`$ be of class F and let some signal from the plane $`\Pi`$ (Theorem 3, Step 1) arrive earlier than light outside. Then the fastest light ray from this plane is a complete null geodesic with

```math
\int_{-\infty}^\infty R_{kk}\,d\lambda\le-\int_{-\infty}^\infty\big(\tfrac12\hat\theta^2+\hat\sigma^2\big)d\lambda\le0 ,
```

where $`\hat\theta,\hat\sigma`$ are the expansion and shear of the front that starts as a plane. The integral is negative, except if $`R(X,k,k,Y)=0`$ along the full ray. In this exceptional case it is zero, and the theorem gives no violation on this ray.

*Proof.* For fixed $`L`$ the points with $`w_L<0`$ are bounded, so the minimum of $`w_L`$ over $`y`$ is attained. There $`\nabla w_L=0`$, so the ray arrives parallel to $`x`$, and the minimum does not depend on $`L`$. So the same ray is minimizing for all $`L`$ and has no focal point. The smooth front near the ray lies above $`w_L`$ and touches it at the minimum, so $`\hat\theta\ge0`$ there for all $`L`$. Integrate $`\hat\theta'=-\tfrac12\hat\theta^2-\hat\sigma^2-R_{kk}`$ from the plane, where $`\hat\theta=0`$. If the integral is zero, then $`\hat\theta=\hat\sigma=0`$ along the ray, and the shear equation gives the exception. ∎

**Computed.** These numbers are illustrations for bubbles that cruise for ever, which are not of class F. On the axis, for the profile $`e^{-r^4/R^4}`$, the integral is $`-0.48`$ and $`-2.50`$ (Alcubierre, $`v=0.1`$ and $`0.6`$) and $`-0.97`$ and $`-5.38`$ (zero expansion), in units $`1/R`$ with $`k=n+\partial_x`$ at the start. For a curl-free drive with the same profile light on the axis is *delayed*, and the theorem does not apply to this ray.

### Result 7. Can a faster-than-light drive have a well-defined future?

**Source.** Two published statements contradict each other. Natário includes global hyperbolicity in his definition. Barzegar et al., Theorem IV.7: "It is impossible to construct a superluminal R-Warp model that is globally hyperbolic."

**Theorem 7.** Each metric of class N on $`\mathbb R\times\mathbb R^3`$ with a continuous shift that is bounded on each time interval is globally hyperbolic, for each speed. So Theorem IV.7 of the source does not hold with the usual definition of global hyperbolicity.

*Proof.* A causal curve satisfies $`|\dot x-\beta|\le1`$ with $`t`$ as the parameter, because $`t`$ increases strictly along it: $`g^{tt}=-1`$. So $`|\dot x|\le1+\sup|\beta|`$ on each bounded time interval. If an inextendible causal curve existed only for $`t< t_1< \infty`$, it would have a limit point at $`t_1`$ and could be extended. So each inextendible causal curve meets each slice $`t=`$ const exactly once. ∎

**Meaning.** The source quotes a theorem of Choquet-Bruhat and Cotsakis whose conditions (bounded lapse and shift) a superluminal bubble with bounded speed satisfies. The false step is the inference from "there are horizons" to "not globally hyperbolic". Horizons of a superluminal bubble are real, but they do not destroy predictability at any finite time. A limit remains: a bubble that stays superluminal for ever is geodesically incomplete, and a Cauchy horizon can appear in an extension beyond $`t=\infty`$ (arXiv:0904.0141).

### Result 8. Can a drive with positive mass cruise faster than light?

**Source.** Huey, arXiv:2311.07193, proposes superluminal membranes that obey the WEC. Bobrick and Martire, arXiv:2102.06824, ask for the general limits of positive-energy shells.

This is a corollary of two known theorems.

**Theorem 8.** Let an asymptotically flat space-time obey the DEC and satisfy the assumptions of the positive mass theorem and of the theorem of Beig and Chruściel (1996) on Killing vectors. Let the drive cruise steadily: there is a Killing vector that tends to $`\partial_t+V\partial_x`$ at infinity. If the space-time is not flat, then $`|V|<1`$, and $`V`$ is the velocity $`P/E`$ of the ADM four-momentum.

*Proof.* The theorem of Beig and Chruściel states that a Killing vector that is asymptotic to a translation is parallel to the ADM four-momentum, if this is not zero. By the positive mass theorem the four-momentum is future timelike if the space-time is not flat. ∎

**Meaning.** A steady superluminal drive must violate the DEC or must not be isolated. Huey states that the superluminal membranes violate the DEC and are not compact; the theorem shows that one of these is unavoidable.

## Part II. Positive-energy shells

### Result 9. How much mass does speed cost?

**Source.** Fuchs et al., arXiv:2405.02709: a shell of 2.4 Jupiter masses with a shift of $`0.02`$ in the cabin. "Areas of optimization to improve the mass-to-velocity ratio."

**Theorem 9.** (a) In this shell the shift in the cabin is not a speed. If the metric in the cabin is $`-N^2dt^2+(dx-b\,dt)^2+dy^2+dz^2`$ with constant $`N`$, $`b`$, $`|b|< N`$, then the cabin is flat, the lines $`x=`$ const are geodesics, and coordinates exist in the cabin in which the shift is zero. If the shift is zero outside and the metric is stationary, the shell and a passenger at $`x=`$ const are at rest relative to infinity. (b) For each mass $`M>0`$, each $`|v|<1`$ and each cabin radius $`R_0`$ there is a shell that obeys all four energy conditions, moves with the speed $`v`$ relative to infinity, and carries freely falling passengers. So the mass-to-velocity ratio has no positive lower limit (the value zero is not reached).

*Proof.* (a) All Christoffel symbols of the cabin metric are zero. The new coordinates are $`T=\sqrt{N^2-b^2}\,t+bx/\sqrt{N^2-b^2}`$ and $`\xi=Nx/\sqrt{N^2-b^2}`$. The vector $`\partial_t`$ is a Killing vector that is at rest at infinity, and the passenger moves along it. (b) Take a static thin or thick shell with a flat cabin that obeys the energy conditions; this exists for each $`M`$ if the radius is large compared with $`M`$. Then describe it in a frame that moves with $`-v`$. ∎

**Meaning.** Constant speed costs nothing, as for each body. The cost is in the change of speed. The hard problem is acceleration, not the mass for cruising. This does not contradict the light-time difference of the source (Result 10): the shift can be removed in the cabin, but not in the full space-time. (Barzegar et al. note that a global timelike Killing vector means rest.)

### Result 10. Can the test signal of such a shell be had for much less mass?

**Source.** Same paper, Section 5.1: light that goes with and against the shift has a time difference of 7.6 ns. Conclusion: optimization can reduce the mass "possibly by orders of magnitude".

**Theorem 10.** At leading order in $`M/R`$, let a stationary shell have the spherical density $`\rho`$ and a momentum density with $`|j|\le\rho`$ (DEC). Compare light along a line through the centre in both directions, with a return far outside. The time difference satisfies

```math
|\delta t|\le16\,\min_c\int\rho\,|\ln s-c|\,d^3x ,
```

where $`s`$ is the distance from the line. For a thin shell this is $`|\delta t|\le4.19\,GM/c^3`$, for each radius. For each spherical density between the radii $`R_1`$ and $`2R_1`$ it is at most $`6.89\,GM/c^3`$.

*Proof.* At this order $`\delta t=2\int h_{tx}dx`$ along the line, and $`h_{ti}(x)=\pm4\int j_i(x')/|x-x'|\,d^3x'`$. The momentum is conserved and stationary, $`\nabla\cdot j=0`$, so $`\int j_x=0`$. The integral of $`1/|x-x'|`$ along the line is $`-2\ln s'`$ plus a constant that drops out. So $`|\delta t|=16\,|\int j_x\ln s|=16\,|\int j_x(\ln s-c)|`$. For the thin shell $`s=R\sin\vartheta`$, and $`c=\ln(R\sqrt3/2)`$ is the best value. The mean value of $`|\ln(2\sin\vartheta/\sqrt3)|`$ is $`0.2616`$. For a mixture of shells the bound is at most $`16\min_c\max_r F(c-\ln r)`$, where $`F(c)`$ is the mean of $`|\ln\sin\vartheta-c|`$. $`F`$ is convex, so the maximum is at $`r=R_1`$ or $`r=2R_1`$; the numerical value is $`6.882`$. ∎

**Meaning.** For the shell of the source (10 to 20 m) with uniform density the factor is 5.05, and 7.6 ns needs at least 0.45 m, that is $`6\times10^{26}`$ kg. For the best spherical density it needs at least 0.33 m, $`4.5\times10^{26}`$ kg. So for spherical shells of this size the mass can be reduced by about one order of magnitude at most. This does not include nonspherical shells: a current near the light path has a larger effect, and no limit is given for it.

## Part III. Stability, quantum effects, collapse

### Result 11. Is a warp field stable without support?

**Source.** Buchert and Frackowiak, arXiv:2605.03653: caustics develop generically; "a criterion for the stability of a warp field" is wanted.

**Theorem 11.** (a) Let the elements of a warp field move freely, $`\partial_tV+V\cdot\nabla V=0`$, from smooth data $`V_0\ne0`$ that are zero outside a ball of radius $`R`$. Then a caustic forms not later than $`t=2R/\max|V_0|`$. (b) In general relativity let the elements of the field be the normal observers $`n`$ of a foliation, with acceleration $`a`$. If the field remains regular for all time and $`\theta`$ returns to its value at the start, then along each world line

```math
\int\nabla\!\cdot a\,d\tau=\int\Big(\tfrac13\theta^2+\sigma^2+4\pi(\rho+3\bar p)\Big)d\tau .
```

The volume of an element stays constant exactly if $`\nabla\cdot a=\sigma^2+4\pi(\rho+3\bar p)`$ and $`\theta=0`$ at the start.

*Proof.* (a) Without a caustic until $`t`$ the map $`x\mapsto x+tV_0(x)`$ is a diffeomorphism of $`\mathbb R^3`$. It is the identity outside the ball, so it maps the ball to itself. The point with $`|V_0|`$ maximal moves by $`t\max|V_0|`$ and stays in the ball. So $`t\max|V_0|\le2R`$. (b) This is the integral of the Raychaudhuri equation $`\dot\theta=-\tfrac13\theta^2-\sigma^2-4\pi(\rho+3\bar p)+\nabla\cdot a`$. ∎

**Meaning.** No choice of initial data helps: each warp field that obeys the free equation in (a) destroys itself in about the time in which it crosses its own size. Drives of class N also have geodesic observers ($`a=0`$) and can last for ever, but only because the right side of (b) is then kept at zero by negative energy. With the SEC the right side is $`\ge0`$, so a lasting field with shear needs outward forces of exactly this size.

### Result 12. Can a better wall remove the instability at the front?

**Source.** Finazzi, Liberati, Barceló, arXiv:0904.0141: the energy at the front wall of a superluminal bubble grows as $`e^{2\kappa t}`$, with the surface gravity $`\kappa`$.

**Theorem 12.** On the axis let $`c(\xi)=1+\beta-v`$ be the speed of forward light relative to the bubble, steady, with $`c>0`$ in the cabin and $`c<0`$ ahead. A light packet that is near the front horizon $`\xi_h`$ ($`c(\xi_h)=0`$) has the energy $`E(t)=E_0\,c(\xi_0)/c(\xi(t))`$ for Eulerian observers. (a) For each wall and each packet that converges to the horizon, $`\int_0^\infty dt/E=|\xi_h-\xi_0|/(E_0|c(\xi_0)|)< \infty`$. So $`E`$ is not bounded, and it cannot stay below a constant times $`t`$. (b) If $`c'(\xi_h)=-\kappa<0`$, then $`E\sim e^{\kappa t}`$. (c) If $`c\approx-A(\xi-\xi_h)^m`$ with $`m=3,5,\dots`$, then $`E\sim t^{m/(m-1)}`$. The temperature $`\kappa/2\pi`$ of a horizon of this type is zero.

*Proof.* The metric is steady in $`\xi=x-vt`$. The conserved frequency is $`E\,c(\xi)`$ for forward light. This gives the formula. (a) $`dt/E=d\xi/(E_0c(\xi_0))`$. (b), (c) Solve $`\dot\xi=c(\xi)`$. ∎

**Meaning.** The answer is no: the wall can slow the growth down, but growth faster than linear is unavoidable. A flat wall changes $`e^{\kappa t}`$ to a power law. This is a statement on classical light packets. For a wall of 1 m the time $`1/\kappa`$ is about 3 ns, so the gain is large. The terms of the quantum stress that the source finds contain the same stretching factor squared. A full calculation of the quantum stress for flat walls is not given here.

### Result 13. What remains after a drive collapses?

**Source.** Clough, Dietrich, Khan, arXiv:2406.02466: a bubble with zero ADM mass collapses and sends out gravitational waves. they ask if the space-time actually radiates energy and, if so, if the final space-time has a negative mass.

**Theorem 13.** Let an asymptotically flat space-time with ADM mass zero have a Bondi mass $`M(u)`$ with $`M\to0`$ for $`u\to-\infty`$ and a finite limit $`M_{\rm final}`$ for $`u\to+\infty`$. Let $`E_{GW}`$ and $`E_m`$ be the energies of gravitational waves and of massless matter that go to null infinity. Massive matter that flies away never reaches null infinity and is counted in $`M_{\rm final}`$. Then $`M_{\rm final}=-E_{GW}-E_m`$. So, if waves are sent out, at least one of two statements is true: the rest has negative mass, and then it violates the DEC or has no regular initial surface; or the massless matter that escapes carries negative total energy, $`E_m\le-E_{GW}`$. If only flat space remains, then $`E_m=-E_{GW}`$ exactly.

*Proof.* The first formula is the Bondi mass-loss law. $`E_{GW}>0`$ if the news function is not zero. If $`M_{\rm final}\ge0`$, then $`E_m\le-E_{GW}`$. If $`M_{\rm final}<0`$, the positive mass theorem for the Bondi mass excludes regular matter that obeys the DEC. ∎

**Meaning.** The waves are real and carry positive energy. The bill is paid with negative energy, either in what remains (with slow matter that flies away) or in the outgoing massless matter. This gives an exact test for simulations.

## Part IV. Matter, light and momentum

### Result 14. Does a drive glow in thin gas?

**Source.** Fell and Loeb, arXiv:2608.10800: in air a fast bubble shines with more than a terawatt. The signatures of the regime that is "set by kinetic rather than hydrodynamic physics remain to be computed".

**Theorem 14.** Let a drive of class N, with any shape, speed and time dependence, move through a test gas at rest, at zero temperature and without collisions. The gas is so thin that its gravity is not important. Then each particle has zero momentum relative to the Eulerian observers at all times. It is at rest again when the drive has passed or is switched off. No two particles collide, the drive loses no energy or momentum to the gas, and the gas does not radiate. For the shift $`\beta=v f(x-vt,y,z)e_x`$ with $`f<1`$, the density is $`n_0/(1-f)`$.

*Proof.* The momentum obeys $`\dot p_i=-p_j\partial_i\beta_j`$, a linear equation, so $`p=0`$ is preserved. The particles follow $`\dot x=\beta`$, a smooth flow, so their paths do not cross. The steady continuity equation $`\partial_x[n(f-1)]=0`$ gives the density. ∎

**Warm gas.** In a steady bubble the energy in the cabin is $`E-v\,p_x`$ (see Result 15). So a particle with the small momentum $`p_0`$ has the kinetic energy of at most about $`v p_0c`$ in the cabin. For hydrogen at 100 K and $`v\approx c`$ this is about 3 keV, at $`10^4`$ K about 30 keV. (Pfenning and Ford, and McMonigal et al., already found that particles at rest pass through the drive of Alcubierre and are at rest again.)

**Meaning.** In cold thin gas a drive is dark. The light in air comes from collisions and pressure after compression. In interstellar gas the thermal motion gives soft X-ray energies inside the bubble. A drive with a shift only along $`x`$ and $`f=1`$ in the cabin collects exactly cold gas at its front side: for a radius of 100 m and one hydrogen atom per cm³ about 0.5 kg per light year. For a zero-expansion drive the density stays $`n_0`$, and nothing collects.

### Result 15. Does a drive burn its destination and its crew?

**Source.** McMonigal, Lewis, O'Byrne, arXiv:1202.5708: particles gain very high energies in the bubble; the region in front of a ship that slows down from superluminal speed is "blasted with a concentrated beam" of high-energy particles, and the ship needs shielding.

**Theorem 15.** Let a bubble of class N be steady with speed $`v`$, and let light of energy $`E`$ come from outside. (a) In the cabin its energy is $`E(1-v\cos\alpha)\le(1+v)E`$, for **each** speed, also for $`v>1`$. (b) For $`v<1`$ light that leaves the bubble in any direction has at most the energy $`\frac{1+v}{1-v}E`$. (c) For $`v>1`$ there is no limit in the front wall or after the exit (Result 12). (d) The same is true for massive particles with their total energy. Cold matter at rest is never accelerated (Theorem 14).

*Proof.* In the coordinates of the bubble the metric is steady, so $`H=E'+p\cdot(\beta-ve_x)`$ is conserved, where $`E'`$ is the energy for Eulerian observers. Outside $`H=E(1-v\cos\alpha)`$, and in the cabin $`H=E'`$. After the exit $`E'=H/(1-v\cos\alpha')`$. The limits follow from $`|\cos\alpha|\le1`$. ∎

McMonigal et al. already give the factor $`1-v\cos\alpha`$ at the ship for motion along the axis. New here are all directions, all shapes, and the limit after the exit.

**Meaning.** In steady flight the crew is not burned, also not at superluminal speed: starlight at $`v=2`$ is at most 3 times more energetic. A rocket passenger at $`v=0.9`$ sees a factor 4.4, the passenger of a drive 1.9. The danger is in the front wall and behind the exit. There the factor is at most 19 for $`v=0.9`$, it grows without limit for $`v\to1`$, and for $`v>1`$ it has no limit. The phase of braking is not steady and is not treated.

### Result 16. What is the energy of a drive, and can it move without exhaust?

**Source.** Barzegar et al.: a rigorous investigation of a proper definition of the energy of these models "is beyond the scope of the present paper". They already find that the ADM energy is zero and that the matter energy is $`-\frac1{32\pi}\int|\omega|^2`$; part (a) only collects this. Part (b) is the answer on propulsion.

**Theorem 16.** (a) A drive of class N with $`\beta=O(r^{-1/2-\epsilon})`$ and derivatives $`O(r^{-3/2-\epsilon})`$ has ADM energy zero at each time. If $`\partial\beta=o(r^{-2})`$, the ADM momentum is also zero. So the negative matter energy $`-\frac1{32\pi}\int|\omega|^2`$ is balanced by $`+\frac1{32\pi}\int|\omega|^2`$ of gravitational field energy, if this energy is defined as the difference. (b) Let an isolated system without radiation or exhaust and with negligible binding energy start at rest with a passenger mass $`m`$, and later consist of the mass $`m`$ with the speed $`v`$ and a separate rest (the drive). Then the four-momentum of the drive has changed by $`-m(\gamma-1,\gamma v)`$. Its energy has decreased by the full kinetic energy of the passenger, and the change is spacelike.

*Proof.* (a) The ADM energy depends only on the metric of space, which is flat. With the sign of $`K`$ used here the momentum is the limit of $`-\frac1{8\pi}\oint(K_{ij}-\theta\delta_{ij})dS_j`$. (b) The ADM four-momentum is constant. $`|\Delta E|^2-|\Delta P|^2=m^2[(\gamma-1)^2-\gamma^2v^2]=-2m^2(\gamma-1)<0`$. ∎

**Meaning.** A drive without exhaust is possible only if it can store momentum $`\gamma mv`$ backward together with *less* energy than before. For 1000 kg at $`v=0.1`$ the energy is $`4.5\times10^{17}`$ J. Matter that obeys the DEC and starts with the energy $`E_d`$ can do this only if $`\gamma mv\le E_d-m(\gamma-1)`$. Then it is an ordinary recoil body.

## Part V. Design limits

### Result 17. Is there a simple test for exotic matter that needs no search?

**Source.** Le, arXiv:2602.18023: the usual test with Eulerian observers misses about 73% of the sampled violations of the WEC in the wall of the drive of Rodal. The complete test needs a search over all observers.

**Theorem 17.** Put $`C=-\frac1{12\pi}\big[(\partial_t+\beta\cdot\nabla)\theta+\tfrac32\sigma^2\big]`$. If $`C<0`$ at a point, the NEC is violated there. For each localized drive $`\beta(t,\cdot)\ne0`$ with $`C\not\equiv0`$ at this time there are points with $`C<0`$. Along each Eulerian world line that comes from the outside and returns to the outside

```math
\int C\,d\tau=-\frac1{8\pi}\int\sigma^2d\tau .
```

*Proof.* $`C=\rho+\bar p`$ by (1), the mean of $`T(n+s,n+s)`$ over all directions. $`\int C\,d^3x\le0`$ by Theorem 1. On the world line $`\theta`$ is zero at both ends. ∎

**Meaning.** The test needs only derivatives of the shift. It is sufficient, not necessary: it finds each localized drive (with $`C\not\equiv0`$) at some points, but not at all points. In a steady bubble of Alcubierre $`C\ge0`$ in about half of the volume with $`\rho<0`$. So it does not replace the complete test. Each grain of dust that goes through a drive and is sheared sees exotic matter on average.

### Result 18. What is the cheapest zero-expansion bubble if the field may extend outside?

**Source.** Bolívar, Vasilev, Abellán, arXiv:2609.36211, find the exact minimum for bubbles with an outer wall. "Natural extensions are matching with controlled noncompact tails."

**Theorem 18.** Let $`\nabla\cdot\beta=0`$, $`\beta=ve`$ in a cabin $`\mathcal C`$, and let $`\beta\to0`$ at infinity with $`\int|\nabla\beta|^2< \infty`$. The negative Eulerian energy is at least $`\frac{v}{16\pi}\cdot\frac{D}{2}`$, where $`D`$ is the Stokes drag of the body $`\mathcal C`$ at the speed $`v`$ in a fluid of viscosity 1. For a ball of radius $`R`$

```math
E_-\ge\frac3{16}\,v^2R\,\frac{c^2}{G}\qquad(v\text{ in m/s, }E_-\text{ in J}),
```

and this value is reached by the Stokes flow. A cabin that contains another cabin never costs less. (For a cabin that is not a ball, $`D`$ is the component of the drag along $`e`$. For smooth shifts the value is an infimum, because the Stokes flow has a kink at the cabin.) The value for the ball is the limit $`R_1\to\infty`$ of the formula of the source. New are only the class with tails and the general cabin.

*Proof.* $`\theta=0`$ gives $`\rho=-\frac1{16\pi}K_{ij}K_{ij}\le0`$. The minimum of $`\int K_{ij}K_{ij}`$ with these conditions is reached by the Stokes flow (Helmholtz). The dissipation $`2\int K_{ij}K_{ij}`$ is equal to $`Dv`$, and $`D=6\pi Rv`$ for the ball. For a larger cabin the class of admissible fields is smaller. ∎

**Meaning.** The wall thickness is no longer a cost factor. For $`R=100`$ m and $`v=c`$ the cost is $`2.3\times10^{45}`$ J, about 13 Jupiter masses of negative energy, against $`v^2R^4/4\Delta^3`$ for a thin wall $`\Delta`$. The best field decreases as $`1/r`$, so it has nonzero ADM momentum; a cut at a large radius $`R_1`$ costs the relative amount $`\frac{9R}{4R_1}`$ more.

### Result 19. Which part of the motion is unavoidable if expansion is not?

**Source.** Barzegar et al., Remark IV.39: since the expansion can be zero, "what is driving the warp bubble?"

**Theorem 19.** Shear is the part that no drive of class N can avoid. If $`\beta=ve`$ in a ball of radius $`R`$ and $`\beta\to0`$ at infinity with $`\int|\nabla\beta|^2< \infty`$, then

```math
\int\sigma^2d^3x\ge\frac{24}{11}\,\pi v^2R ,
```

and this value is the best possible (an infimum for smooth shifts). Expansion can be zero, vorticity can be zero, shear cannot.

*Proof.* $`\mu\int\sigma^2`$ is the elastic energy of a displacement field $`\beta`$ in a solid with shear modulus $`\mu`$ and bulk modulus zero, Poisson ratio $`-1`$. The energy is strictly positive on the fields considered, because the conformal Killing fields do not decrease at infinity. The minimum is the energy $`\tfrac12Fv`$ of a rigid ball that is displaced by $`v`$, with the known force $`F=\frac{24\pi\mu(1-\nu)Rv}{5-6\nu}`$. For $`\nu=-1`$ this is $`\frac{48}{11}\pi\mu Rv`$. (For $`\nu=\tfrac12`$ the formula gives the Stokes value $`6\pi\mu Rv`$.) ∎

### Result 20. Can the negative energy of a curl-free drive be made as small as desired?

**Source.** Rodal, arXiv:2512.18008, and Lentz use curl-free shifts, for which the total energy is zero. The lower limit of arXiv:2609.36211 does not include them.

**Theorem 20.** (a) Let $`\beta=\nabla\varphi`$ be a smooth compact curl-free shift with $`\beta=ve`$ in a ball of radius $`R`$ and $`\beta=0`$ outside the concentric ball of radius $`R_1`$. Then the negative and the positive Eulerian energy are equal, and

```math
E_-=E_+\ge\frac{v^2R^2}{8(R+R_1)} .
```

(b) There is no limit that does not depend on $`R_1`$: for each $`v`$ and $`R`$ there are such shifts with $`E_-\le C\,v^2R/\ln(R_1/R)`$. So the infimum over all sizes is zero.

*Proof.* (a) $`E_+-E_-=0`$ by Theorem 1. Choose $`\varphi=0`$ outside. At the two poles of the cabin $`\varphi`$ has values that differ by $`2vR`$, so $`|\varphi|\ge vR`$ at one pole $`x_0`$. Change the sign if necessary, so that $`M=\varphi(x_0)\ge vR`$. Let $`B`$ be the ball around $`x_0`$ with the radius $`\rho=R+R_1`$; it contains the support. Let $`f>0`$ be smooth on $`B`$ with $`f>\max(\sigma_2(D^2\varphi),0)`$. Let $`w`$ be the solution of $`\sigma_2(D^2w)=f`$, $`w=0`$ on $`\partial B`$, with $`-D^2w`$ in the cone $`\Gamma_2`$ (Caffarelli, Nirenberg, Spruck). Then $`\varphi\le w`$: at a positive maximum of $`\varphi-w`$ one has $`-D^2\varphi\ge-D^2w`$, so $`\sigma_2(D^2\varphi)\ge\sigma_2(D^2w)=f`$, a contradiction. So $`w(x_0)\ge M`$. Compare $`w`$ with $`g=qM(1-\sqrt{|x-x_0|/\rho})`$, $`q<1`$, which has $`\sigma_2(D^2g)=0`$ except for a point mass $`\pi q^2M^2/\rho`$ at $`x_0`$. On the set $`\{w>g\}`$, which contains $`x_0`$, both functions agree on the boundary, so the comparison principle for Hessian measures (Trudinger, Wang) gives $`\int f\ge\int_{\{w>g\}}\sigma_2(D^2w)\ge\pi q^2M^2/\rho`$. With $`q\to1`$ and $`f\to\max(\sigma_2,0)`$ in $`L^1`$: $`8\pi E_+\ge\pi M^2/\rho`$.

(b) Let $`s^2=y^2+z^2`$ and $`\varphi=h(x)\chi(s)`$. Here $`h`$ is odd with compact support and $`h'=v`$ for $`|x|\le R`$. $`\chi=1`$ for $`s\le R`$ and $`\chi=1-S(\ln(s/R)/\ln L)`$ for $`s>R`$, with a smooth step $`S`$ from 0 to 1. Then $`\beta=ve_x`$ in the cabin, and

```math
\sigma_2(D^2\varphi)=hh''\,\chi\Delta\chi-h'^2|\nabla\chi|^2+h^2\det D^2\chi .
```

The second term is negative. The plane integrals of $`|\chi\Delta\chi|`$ and $`|\det D^2\chi|`$ are $`O(1/\ln L)`$ and $`O(1/\ln^2L)`$. So $`8\pi E_+=O(v^2R/\ln L)`$, and $`E_-=E_+`$. ∎

**Meaning.** The answer is yes, but the price is size, and the gain is slow. In the family of (b) with one profile that is not optimized the computed values of $`E_-/(v^2R)`$ are $`2.3`$, $`1.2`$, $`0.58`$ and $`0.29`$ for $`R_1/R=10^2,10^4,10^8,10^{16}`$. For a fixed size there is a positive limit: for $`R=100`$ m, $`R_1=200`$ m and $`v=c`$ at least $`5\times10^{44}`$ J. This is different from zero-expansion drives, for which the limit $`\frac3{16}v^2R`$ does not depend on the size (Result 18). The limit in (a) is probably not the best possible: the family $`\varphi=vxf(r)`$ needs about 60 times more at $`R_1=4R`$. By Theorem 1 the negative energy is never zero.

## What remains open

- Class F has an exactly flat outside. For drives with mass and a flat outside only at infinity, Theorem 8 needs steady motion.
- A material shell that turns, accelerates and settles (arXiv:2606.22531) is not treated.
- Theorem 12 does not contain the complete quantum stress, and Theorem 10 is a leading-order result.
- The true minimum in Theorem 20 for large $`R_1`$ is between $`1/R_1`$ and $`1/\ln R_1`$.
- Light and gas during acceleration and braking (Results 14 and 15), and nonspherical shells (Result 10), are not treated.
- Theorem 13 does not say which of its two cases occurs in the simulations.
