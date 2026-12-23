# Nonlinear effects at a silent seamount

The results of this file have the numbers N1, N2 and so on. Theorems without the letter N are in `../PROOF.md`.

Status: not peer reviewed. Sections 2 to 7 are proofs for the formal expansion in the tidal amplitude. Section 8 is numerical.

## 1. Results in short

A seabed is *silent* if it makes no internal tide in the linear model of [PROOF.md](../PROOF.md). Let $`\varepsilon=U/(\omega L)`$ be the tidal excursion divided by a length $`L`$ of the seabed.

1. At a silent seabed the waves start at the order $`\varepsilon^2`$. They have the frequency $`2\omega`$. Their power starts at the order $`\varepsilon^4`$. At an ordinary seabed the waves start at the order $`\varepsilon`$ and the power at $`\varepsilon^2`$. If $`2\omega>N`$, there are no waves at the order $`\varepsilon^2`$ either. For $`2\omega< N`$ the solution at the order $`\varepsilon^2`$ exists under a condition (E), which was checked with the computer for the computed seamounts (Theorem N3).
2. The waves of the order $`\varepsilon^2`$ are not zero in general. This is proved for a family of low seabeds that are exactly silent for one circular tide (Theorem N6). It is numerical for the computed seamounts 0, 1, 2 and 4. There the $`2\omega`$ power is *larger* than at the ordinary seamount of the same size.
3. The total is still small. Example: case 4, M$`_2`$, $`N=10^{-3}\,\mathrm{s^{-1}}`$, depth 4.5 km, a straight tidal current of 5 cm/s. The ordinary seamount radiates 4.7 MW at $`\omega`$. The silent one radiates 3.2 kW at $`2\omega`$. The ratio is $`6.9\cdot10^{-4}`$ and it grows as $`U^2`$.
4. For low seabeds the $`2\omega`$ part, and all higher harmonics, can be cancelled by design, to the first order in the height (Theorem N7).

## 2. The expansion

The full equations are the inviscid Boussinesq equations with constant $`N`$ and $`f`$, a rigid lid at $`z=0`$ and a fixed seabed $`z=-d(x)`$. Here $`\mathbf u=(\mathbf u_h,w)`$, $`b`$ is the buoyancy without the background, and $`p`$ is the pressure divided by the density:

```math
D_T\mathbf u+f\hat z\times\mathbf u+\nabla p=b\hat z,\qquad D_Tb+N^2w=0,\qquad \nabla\cdot\mathbf u=0,\qquad D_T=\partial_T+\mathbf u\cdot\nabla,\qquad\mathrm{(1)}
```

with $`\mathbf u\cdot\mathbf n=0`$ on the lid and on the seabed. Assume $`|f|< \omega< N`$ and $`2\omega\ne N`$. Put $`\mathbf u=\varepsilon\mathbf u_1+\varepsilon^2\mathbf u_2+\dots`$, and the same for $`b`$ and $`p`$. The boundary does not move. So the boundary condition is $`\mathbf u_k\cdot\mathbf n=0`$ on the same surface at each order. The tide at infinity is of the order $`\varepsilon`$ only.

The first order is the linear problem. Write $`\mathbf u_1=\mathrm{Re}(\hat{\mathbf u}_1e^{-i\omega T})`$. At a silent seabed, $`\hat p_1`$ is the silent solution.

**Proposition N1 (order $`\varepsilon^2`$).** The sources contain only the frequencies $`2\omega`$ and $`0`$. Let $`\sigma=2\omega`$, $`F_2=f/\sigma`$ and

```math
\mathbf M=\tfrac12(\hat{\mathbf u}_1\cdot\nabla)\hat{\mathbf u}_1,\qquad B=\tfrac12\hat{\mathbf u}_1\cdot\nabla\hat b_1,\qquad \mathbf G=\nabla_hp_2+\mathbf M_h,\qquad S=M_z+\frac{iB}{\sigma},\qquad \mu_2^2=\frac{\sigma^2-f^2}{N^2-\sigma^2}.
```

The amplitudes at $`2\omega`$ satisfy

```math
\mathbf u_{2h}=-\frac{i\sigma}{\sigma^2-f^2}\left(\mathbf G-iF_2\hat z\times\mathbf G\right),\qquad w_2=\frac{i\sigma}{N^2-\sigma^2}\left(\partial_zp_2+S\right),\qquad\mathrm{(2)}
```

```math
\Delta p_2-\mu_2^2\,\partial_z^2p_2=-\nabla_h\cdot\mathbf M_h-iF_2\,\hat z\cdot\nabla\times\mathbf M_h+\mu_2^2\,\partial_zS,\qquad\mathrm{(3)}
```

```math
\partial_zp_2=0\ \ (z=0),\qquad \mu_2^2(\partial_zp_2+S)=(\mathbf G-iF_2\hat z\times\mathbf G)\cdot\nabla d\ \ (z=-d).\qquad\mathrm{(4)}
```

The steady part has the sources $`\mathbf M^0=\frac12\mathrm{Re}(\hat{\mathbf u}_1^*\cdot\nabla)\hat{\mathbf u}_1`$ and $`B^0=\frac12\mathrm{Re}(\hat{\mathbf u}_1^*\cdot\nabla\hat b_1)`$ and satisfies

```math
f\hat z\times\bar{\mathbf u}_{2h}+\nabla_h\bar p_2=-\mathbf M_h^0,\qquad \partial_z\bar p_2-\bar b_2=-M_z^0,\qquad N^2\bar w_2=-B^0,\qquad\nabla\cdot\bar{\mathbf u}_2=0.\qquad\mathrm{(5)}
```

For an axisymmetric seabed and the tide $`\alpha_+re^{i\theta}+\alpha_-re^{-i\theta}`$ the $`2\omega`$ part contains $`e^{im\theta}`$ with $`m=2,0,-2`$. The factors are $`\alpha_+^2`$, $`\alpha_+\alpha_-`$ and $`\alpha_-^2`$. The steady part contains $`m=0`$ with the factors $`|\alpha_+|^2,|\alpha_-|^2`$, and $`m=\pm2`$ with $`\alpha_+\bar\alpha_-`$ and its conjugate. A circular tide gives only $`m=2s`$ at $`2\omega`$ and $`m=0`$ in the steady part.

*Proof.* The product of $`\mathrm{Re}(ae^{-i\omega T})`$ and $`\mathrm{Re}(be^{-i\omega T})`$ is $`\frac12\mathrm{Re}(ab\,e^{-2i\omega T})+\frac12\mathrm{Re}(a^*b)`$. This gives the frequencies and the sources. At $`2\omega`$ the equations are $`-i\sigma\mathbf u_{2h}+f\hat z\times\mathbf u_{2h}=-\mathbf G`$, $`-i\sigma w_2+\partial_zp_2-b_2=-M_z`$ and $`-i\sigma b_2+N^2w_2=-B`$. Solve the first one for $`\mathbf u_{2h}`$. Eliminate $`b_2`$ from the other two. This is (2). Put (2) in $`\nabla\cdot\mathbf u_2=0`$ and use $`\nabla\cdot(\hat z\times\mathbf M_h)=-\hat z\cdot\nabla\times\mathbf M_h`$. This is (3). On $`z=0`$ one has $`\hat w_1=\hat b_1=0`$ for all $`x`$, so $`M_z=B=0`$ and $`S=0`$. So (4) is $`w_2=0`$ on $`z=0`$ and $`w_2+\mathbf u_{2h}\cdot\nabla d=0`$ on $`z=-d`$. The first-order field is a sum of the parts with $`e^{i\theta}`$ and $`e^{-i\theta}`$, and the operators have coefficients that do not depend on $`\theta`$. This gives the numbers $`m`$. $`\square`$

**Bernoulli form.** Let $`\boldsymbol\zeta=\nabla\times\hat{\mathbf u}_1`$. Then $`\mathbf M=\nabla(\frac14\hat{\mathbf u}_1\cdot\hat{\mathbf u}_1)+\frac12\boldsymbol\zeta\times\hat{\mathbf u}_1`$. So (2)–(4) also hold for $`\Pi=p_2+\frac14\hat{\mathbf u}_1\cdot\hat{\mathbf u}_1`$ in place of $`p_2`$ and $`\frac12\boldsymbol\zeta\times\hat{\mathbf u}_1`$ in place of $`\mathbf M`$. The fields $`\mathbf u_2`$ and $`b_2`$ do not change.

## 3. Outside the seamount the sources make no waves

**Proposition N2.** Let the seabed be silent and flat outside a disc, with the depth $`D`$. Outside the disc $`B=0`$ and $`\boldsymbol\zeta=0`$. There $`\Pi`$ satisfies the linear equations at $`2\omega`$ without sources. So $`\Pi`$ is a sum of free modes $`\cos(n\pi z/D)`$. The parts of $`p_2`$ and $`\Pi`$ in the modes $`n\ge1`$ are equal.

*Proof.* Outside the disc $`\hat p_1`$ does not depend on $`z`$ and $`\Delta\hat p_1=0`$. So $`\hat w_1=\hat b_1=0`$ and $`\hat{\mathbf u}_{1h}\propto\nabla\hat p_1-iF\hat z\times\nabla\hat p_1`$ does not depend on $`z`$. Its horizontal divergence and its curl are multiples of $`\Delta\hat p_1=0`$. So $`\boldsymbol\zeta=0`$, $`B=0`$, and the sources of $`\Pi`$ vanish. The difference $`\Pi-p_2=\frac14\hat{\mathbf u}_1\cdot\hat{\mathbf u}_1`$ does not depend on $`z`$, so it is in mode 0. $`\square`$

**Radiation condition.** The modes $`n\ge1`$ of $`\Pi`$ are outgoing waves if $`2\omega< N`$, with $`K_n=n\pi\mu_2/D`$. They decay if $`2\omega>N`$. Mode 0 of $`\Pi`$ is harmonic in $`x`$ and its gradient tends to zero.

*Ordinary seabeds.* There the first-order waves reach infinity, and the tide moves them to and fro. The sources do not vanish outside. The field $`-\frac12\hat{\mathbf X}\cdot\nabla`$(first-order field without the uniform tide), with $`\hat{\mathbf X}=i\hat{\mathbf U}/\omega`$, solves the equations with the sources that contain the uniform tide $`\hat{\mathbf U}`$. It is the first-order field seen from a frame that moves with the tide. The remaining sources decay as $`1/r`$. "Power at $`2\omega`$" of an ordinary seabed means here the power of the free outgoing modes at $`2\omega`$ in the moving frame.

## 4. The problem at $`2\omega`$ has a solution

**Theorem N3.** Let the first-order field be of class $`C^3`$ up to the boundary, and let the seabed be silent.

(a) If $`2\omega>N`$, the problem at $`2\omega`$ has a solution with finite energy for every bounded Lipschitz seabed that is flat outside a disc. It is unique up to a constant pressure. It has no waves.

(b) Let $`2\omega< N`$. Let the seabed be axisymmetric, of class $`C^{1,1}`$, subcritical for $`\omega`$, and flat for $`r\le r_0`$ and for $`r\ge r_1`$. For $`m=0`$ the problem has exactly one radiating solution, up to a constant pressure. For $`m=\pm2`$ it has exactly one, if the following condition holds (solutions with states in the space $`Y`$ of step 3 below):

(E) the problem without sources has no solution that is equal to a non-zero multiple of $`r^{-|m|}e^{im\theta}`$ for $`r\geq r_1`$.

The outgoing amplitudes $`a_n`$ satisfy $`\sum_n|a_n|^2< \infty`$.

The seamounts of Theorem 3 in PROOF.md with $`k\ge3`$ satisfy the assumptions on the smoothness and the shape. For all sufficiently wide seamounts of Theorems 3 and 7, (E) is proved (Theorem 12 in `../PROOF-THIRD.md`). For the computed seamounts it was checked only numerically (section 8).

*Proof of (a).* Use $`\Pi`$. The sources have bounded support. The weak form contains $`\int[(\nabla\Pi-iF_2\hat z\times\nabla\Pi)\cdot\nabla\bar\varphi+|\mu_2^2|\,\Pi_z\bar\varphi_z]`$. For $`\varphi=\Pi`$ its real part is at least $`(1-|F_2|)\|\nabla_h\Pi\|^2+|\mu_2^2|\|\Pi_z\|^2`$, because $`-i(\hat z\times v)\cdot\bar v`$ is real and its absolute value is at most $`|v|^2`$. The sources give a bounded functional of $`\nabla\varphi`$. The theorem of Lax and Milgram applies in the space of functions with square integrable gradient, modulo constants. Outside, each mode $`n\ge1`$ decays exponentially.

*Proof of (b).* Step 1, *setting.* The number $`(\sigma^2-f^2)/(N^2-\sigma^2)`$ increases with $`\sigma`$. So a seabed that is subcritical for $`\omega`$ is subcritical for $`2\omega`$. Use $`t=z/\mu_2`$, let the seabed be $`t=\tau(r)`$ with $`|\tau'|\le\kappa<1`$, and write $`\Pi=P(r,t)e^{im\theta}`$. Let $`\mathbf M`$ be the source in the Bernoulli form, $`\mathcal N=M_r+iF_2M_\theta`$ and $`a=P_r-mF_2P/r+\mathcal N`$. By (2), $`a`$ is the radial velocity without a constant factor. Then

```math
P_r=a+\frac{mF_2P}r-\mathcal N,\qquad a_r=-\frac{(1+mF_2)a}r+\frac{m^2(1-F_2^2)P}{r^2}-\frac{im(1-F_2^2)M_\theta}r+\partial_t(P_t+\mu_2S),\qquad\mathrm{(6)}
```

with $`P_t=0`$ at $`t=0`$ and $`P_t+\mu_2S=-a\tau'`$ at $`t=\tau`$. The radius $`r`$ has the role of time.

Step 2, *evolution in $`r`$.* Without sources let $`\beta=\tau'(r)\,t/\tau(r)`$ and

```math
E=\int_\tau^0\left[\tfrac12|a|^2+\tfrac12|P_t|^2+\beta\,\mathrm{Re}(\bar aP_t)+\tfrac12|P|^2\right]dt .
```

Because $`|\beta|\le\kappa<1`$, $`E`$ is equivalent to the squared norm of $`(P,a)`$ in $`H^1\times L^2`$. In $`E'`$ the terms with second derivatives are a $`t`$-derivative. At $`t=0`$ their boundary value is zero. At $`t=\tau`$, with $`P_t=-a\tau'`$, the boundary terms are $`\tau'|a|^2-\tau'(1+\tau'^2)|a|^2+\tau'^3|a|^2=0`$. So $`|E'|\le CE`$. Hence the evolution from $`r_0`$ to $`r_1`$ is a bounded map with a bounded inverse in $`H^1\times L^2`$. Sources: put $`P=\tilde P+Q`$ with $`Q=\int_t^0\mu_2S\,dt'`$. Then $`\tilde P`$ satisfies the boundary conditions without $`S`$, and the remaining sources are bounded in $`H^1\times L^2`$, because $`\mathbf M,S\in C^1`$. So (6) has a solution for each value at $`r_0`$. Over the flat top the vertical modes separate, and variation of constants gives a solution that is regular at $`r=0`$. So there is one solution with sources that is regular at the axis.

Step 3, *flux form.* For solutions without sources the form $`[1,2]=\int_\tau^0r(\bar P_1a_2-\bar a_1P_2)\,dt`$ does not depend on $`r`$: the terms with $`F_2`$ cancel, and the boundary terms cancel because of $`P_t=-a\tau'`$. By duality the evolution is bounded and invertible in $`L^2\times(H^1)^*`$ too. By interpolation it is so in $`Y=H^{1/2}\times(H^{1/2})^*`$. On $`Y`$ the Hermitian form $`-i[\cdot,\cdot]`$ is bounded and not degenerate, so $`Y`$ is a Krein space, and the evolution preserves the form.

Step 4, *regular solutions.* At $`r_0`$ each vertical mode has a plane of states. The regular solution ($`J_m(k_nr)`$, or $`r^{|m|}`$ for $`n=0`$) is a neutral line in this plane. In the normalised coordinates $`(n^{1/2}P_n,n^{-1/2}ra_n)`$ the forms are the same for all $`n`$. So the closed span $`\mathcal L(r_0)`$ of these lines is equal to its own orthogonal complement in the form. The same holds for its image $`\mathcal L`$ at $`r_1`$.

Step 5, *matching.* At $`r_1`$ the outgoing states ($`H^{(1)}_m(K_nr)`$, $`n\ge1`$) span a subspace $`Y_+`$ on which the form is positive. The incoming states span $`Y_-`$, where it is negative. After the normalisation of step 4 both are bounded away from zero for all $`n`$. Let $`m=0`$. Then $`\int ra\,dt`$ is constant in $`r`$ (mass) and zero at the axis, with sources too. Remove this component and the constants. What remains is $`Y_+\oplus Y_-`$. A subspace that is equal to its own complement is the graph of a unitary map $`V:Y_-\to Y_+`$. Let $`y=y_++y_-`$ be the state of the solution with sources. The states $`l\in\mathcal L`$ for which $`y+l`$ is outgoing are exactly $`l=-(y_-+Vy_-)`$. This is existence and uniqueness. Let $`m=\pm2`$. Mode 0 adds the plane of $`u=r^{-|m|}`$ and $`v=r^{|m|}`$, where $`u`$ is neutral. The condition is $`y+l\in Y_{\rm out}=Y_+\oplus\mathrm{span}(u)`$. An element $`h+\gamma u`$ of $`\mathcal L\cap Y_{\rm out}`$ has the form value of $`h`$, which must be zero, so $`h=0`$. Then (E) gives $`\gamma=0`$. So the map $`\mathcal L\to Y/Y_{\rm out}`$ is injective. It differs by an operator of finite rank from the isomorphism of $`\mathcal L`$ to a maximal negative subspace, so its index is zero. Hence it is bijective. This is existence and uniqueness. The form of the outgoing part is a constant times $`\sum|a_n|^2`$, so the sum is finite. $`\square`$

If (E) fails, a solution exists only if the sources satisfy one linear condition. In that case the expansion can fail. No example is known.

## 5. Order of the radiated power

*Radiated power* means the mean energy flux of the modes $`n\ge1`$ through a large vertical cylinder. The part of $`p_2`$ at $`2\omega`$ is $`\sum a^{(m)}_nH^{(1)}_m(K_nr)\cos(n\pi z/D)e^{im\theta}`$ there, plus mode 0.

**Theorem N4.** Let the seabed be silent, and let the problem at $`2\omega`$ have a radiating solution (Theorem N3). In the formal expansion:

(a) The waves of the order $`\varepsilon`$ are zero. The waves of the order $`\varepsilon^2`$ have the frequency $`2\omega`$. The radiated power is

```math
\mathcal P=\varepsilon^4\,\rho D\,\frac{2\omega}{4\omega^2-f^2}\sum_{m,\,n\ge1}|a_n^{(m)}|^2+O(\varepsilon^6).
```

The remainder $`O(\varepsilon^6)`$ needs that the expansion exists up to the order $`\varepsilon^4`$. Theorem N3 gives this only for the order $`\varepsilon^2`$. Without this assumption the formula gives the leading term.

For $`2\omega>N`$ the term with $`\varepsilon^4`$ is zero.

(b) For an axisymmetric seabed $`\sum_n|a^{(m)}_n|^2`$ is $`|\alpha_+|^4A_2`$, $`|\alpha_+\alpha_-|^2A_0`$ and $`|\alpha_-|^4A_{-2}`$ for $`m=2,0,-2`$. The numbers $`A_m`$ do not depend on the tide.

(c) Let a seabed be not silent for the tide, and let the linear problem have a radiating solution. Then the waves are of the order $`\varepsilon`$ and the power is $`\varepsilon^2\rho D\frac{\omega}{\omega^2-f^2}\sum|a_n|^2>0`$ to leading order.

*Proof.* Over the flat floor the first-order field of a silent seabed has no modes $`n\ge1`$. So the part with $`n\ge1`$ starts at $`\varepsilon^2`$. Proposition N2 and the radiation condition give the form of $`p_2`$. The steady part carries no waves (section 6). The flux of the modes $`n\ge1`$ is quadratic in them, so it starts at $`\varepsilon^4`$. For $`p=aH^{(1)}_m(Kr)\cos(n\pi z/D)e^{im\theta}`$ the flux is $`\frac12\int\mathrm{Re}(\bar p\,u_r)\,r\,d\theta\,dz`$, with $`\mathrm{Im}(\bar H^{(1)}_mH^{(1)\prime}_m)(Kr)=2/(\pi Kr)`$. The term with $`F_2`$ has no real part. This gives $`\sigma D|a|^2/(\sigma^2-f^2)`$ for each pair $`(m,n)`$. Different pairs are orthogonal. The fields of the order $`\varepsilon^k`$ contain only the frequencies $`j\omega`$ with $`j\equiv k`$ mod 2. So terms of the order $`\varepsilon^5`$ have the mean zero. The advective flux $`\mathbf u|\mathbf u|^2/2`$ is included in this count: its terms that are linear in the modes $`n\ge1`$ vanish after the integration in $`z`$, because $`\mathbf u_1`$ does not depend on $`z`$. (b) follows from Proposition N1. (c) The sum is not zero, because a solution with all $`a_n=0`$ is a silent solution. $`\square`$

## 6. The steady part

The problem (5) is degenerate. It has solutions, but the periodic expansion does not select one.

**Proposition N5.** Let $`\boldsymbol\xi_1`$ be the periodic particle displacement, $`\partial_T\boldsymbol\xi_1=\mathbf u_1`$, with mean zero. Let $`\mathbf u_S=\overline{(\boldsymbol\xi_1\cdot\nabla)\mathbf u_1}`$ be the Stokes drift. This holds for each seabed and each periodic first-order field that is smooth.

(a) $`\bar{\mathbf u}_2=-\mathbf u_S`$, with a suitable $`\bar p_2`$ and $`\bar b_2`$, solves (5) and the boundary conditions. Then the mean drift of the particles is zero at the order $`\varepsilon^2`$.

(b) If $`f\ne0`$, all solutions are $`-\mathbf u_S+\mathbf u_g`$ with $`f\hat z\times\mathbf u_g=-\nabla_hp_g`$ and $`\mathbf u_g\cdot\nabla d=0`$ on the seabed. This is any steady geostrophic flow along the depth contours at the seabed. If $`f=0`$, $`\mathbf u_g`$ is any steady horizontal flow with $`\nabla_h\cdot\mathbf u_g=0`$ and $`\mathbf u_g\cdot\nabla d=0`$ on the seabed.

(c) The steady part contains no internal waves. At a silent seabed, if $`f\neq0`$, it gives no net energy flux through a vertical cylinder outside the seamount.

*Proof.* Linear theory gives $`b_1=-N^2\xi_{1z}`$. So $`\overline{\mathbf u_1\cdot\nabla b_1}=-N^2\overline{\mathbf u_1\cdot\nabla\xi_{1z}}=N^2u_{Sz}`$, because the mean of $`\partial_T(\boldsymbol\xi_1\cdot\nabla\xi_{1z})`$ is zero. So $`\bar w_2=-u_{Sz}`$ solves the third equation in (5). The matrix $`\overline{\xi_ju_i}`$ is antisymmetric, so $`\mathbf u_S`$ is the curl of a multiple of $`\overline{\mathbf u_1\times\boldsymbol\xi_1}`$. Its divergence is zero. On the lid and on the seabed $`\mathbf u_1`$ and $`\boldsymbol\xi_1`$ are tangential. So $`\mathbf u_1\times\boldsymbol\xi_1`$ is normal there, and the normal component of its curl is zero. So $`\mathbf u_S\cdot\mathbf n=0`$.

It remains to show that $`\mathbf M_h^0-f\hat z\times\mathbf u_S`$ is a horizontal gradient at each level $`z`$. The slice of the fluid at this level can have a hole. So it is necessary to show that the integral over each closed horizontal curve $`C`$ in the closed fluid is zero. Let $`\varphi_T`$ be the flow map of $`\varepsilon\mathbf u_1`$. It keeps the boundary. For each velocity field $`\mathbf u`$ the circulation $`\Gamma=\oint_{\varphi_T(C)}(\mathbf u+\frac12f\hat z\times\mathbf x)\cdot dl`$ has the derivative $`\oint(D_T\mathbf u+f\hat z\times\mathbf u)\cdot dl`$. For $`\mathbf u=\varepsilon\mathbf u_1`$ this is $`\oint[\varepsilon b_1\hat z+\varepsilon^2(\mathbf u_1\cdot\nabla)\mathbf u_1]\cdot dl`$. Take the mean over one period at the order $`\varepsilon^2`$. The first term gives the mean of $`\oint_Cb_1\,d(\xi_{1z}-\xi_{1z}|_{T=0})`$, because $`dz=0`$ on $`C`$. It is zero, because $`b_1=-N^2\xi_{1z}`$ and the mean of $`b_1`$ is zero. The second term gives $`\oint_C\mathbf M^0\cdot dl`$. On the left side, after one period each particle is displaced by $`\varepsilon^2\mathbf u_S`$ times the period, and $`\mathbf u_1`$ has its first value again. So the left side is $`\oint_Cf\hat z\times\mathbf u_S\cdot dl`$. This proves the claim. The second equation in (5) defines $`\bar b_2`$. This is (a). The difference of two solutions satisfies (5) without sources. This is (b). For (c), a steady flow has no part at a wave frequency. Outside a silent seabed $`B^0=0`$ and $`\mathbf M^0`$ is a gradient. So $`\bar{\mathbf u}_2`$ is geostrophic for the pressure $`\bar\Pi=\bar p_2+\frac14|\hat{\mathbf u}_1|^2`$, and $`\oint\bar\Pi\,\bar u_{2r}r\,d\theta=-\frac1f\oint\bar\Pi\,\partial_\theta\bar\Pi\,d\theta=0`$. $`\square`$

*What cannot be said.* The flow $`\mathbf u_g`$ depends on how the tide started, on friction and on higher orders. An inviscid periodic theory does not give it. It has no influence on the waves at the orders $`\varepsilon`$ and $`\varepsilon^2`$. It changes the field at the frequency $`\omega`$ at the order $`\varepsilon^3`$.

## 7. Low seabeds

Let the depth be $`D-\eta h(x)`$ with a small number $`\eta`$, and let $`h`$ be smooth with bounded support. To the first order in $`\eta`$ the problem can be solved for all orders in $`\varepsilon`$. This is the idea of Bell (1975) for an ocean of infinite depth and of Khatiwala (2003) for a finite depth. Let $`\mathbf X(T)`$ be the displacement of the water in the uniform tide. In the frame $`x=x'+\mathbf X(T)`$ the tide disappears from (1), and the linear seabed condition is $`w=\eta\,\partial_T[h(x'+\mathbf X(T))]`$ at $`z=-D`$.

For the harmonic $`j\omega`$ let $`H_j=D\sqrt{(N^2-j^2\omega^2)/(j^2\omega^2-f^2)}`$. The horizontal wavenumbers of its modes are $`n\pi/H_j`$. Let $`\hat h(k)=\int h\,e^{-ik\cdot x}dx`$. The Fourier coefficient of $`e^{ik\cdot\mathbf X(T)}`$ at $`e^{-ij\omega T}`$ has the absolute value $`|J_j(\Lambda)|`$, where $`\Lambda`$ is the amplitude of $`k\cdot\mathbf X`$. So the harmonic $`j`$ radiates in the mode $`n`$ if and only if $`\hat h(k)J_j(\Lambda)`$ does not vanish identically on the circle $`|k|=n\pi/H_j`$.

*Closed form at $`2\omega`$.* Let $`h`$ be radial and $`h_0(K)=\int_0^\infty hJ_0(Kr)r\,dr`$. Use the units $`\omega=1`$ and the scaled vertical coordinate for $`\omega`$ (also for the height $`\eta h`$), $`H=H_1`$, $`c=H_1/H_2`$, $`K=n\pi c/H`$. For the tides $`re^{\pm i\theta}`$ of unit amplitude

```math
a_n^{(m)}=\eta\,\frac{\pi(4-F^2)(-1)^n}{iH}K^2h_0(K)\,q_m+O(\eta^2),\qquad q_{\pm2}=\frac1{4(1\pm F)^2},\quad q_0=-\frac1{2(1-F^2)} .\qquad\mathrm{(7)}
```

*Proof of (7), first order in $`\eta`$.* The part of $`h(x'+\mathbf X)`$ of second order in $`\mathbf X`$ at $`2\omega`$ is $`\frac14(\hat{\mathbf X}\cdot\nabla)^2h`$. For the circular tide $`s`$, $`\hat{\mathbf X}`$ has the components $`(1,is)/(1+sF)`$ times $`e^{is\theta}`$. So $`(\hat{\mathbf X}\cdot\nabla)^2h`$ is $`(h''-h'/r)e^{2is\theta}/(1+sF)^2`$, and the mixed term is $`2(h''+h'/r)/(1-F^2)`$. Their Hankel transforms of the orders 2 and 0 are $`K^2h_0`$ and $`-K^2h_0`$ with these factors. The projection of (3) on $`\cos(n\pi z/D)`$ is a Helmholtz equation, and its outgoing solution gives (7). The fields in the two frames differ by terms with $`\hat{\mathbf X}\cdot\nabla`$ of the first-order field. These are not free waves at $`2\omega`$. $`\square`$

**Theorem N6 (silence at $`\omega`$ does not give silence at $`2\omega`$).** Let $`2\omega< N`$ and $`s=\pm1`$. Let $`g`$ be a radial function as in Theorem 2 of PROOF.md, with support in a ring $`\varrho_1\le r\le\varrho_2`$, $`\varrho_1>H`$. Suppose that for some $`n`$ the number $`cn`$ is not an integer and that $`g_0(n\pi c/H)\neq0`$. Then for all small $`\eta\ne0`$ the seabed of that theorem is exactly silent for the circular tide $`s`$ in the linear model, and for this tide its waves of the order $`\varepsilon^2`$ at $`2\omega`$ are not zero.

*Proof.* The silent field is $`P=r+\eta q`$ with $`q=\partial_rG`$, where $`G`$ solves the wave equation with the data $`G=g`$, $`G_t=0`$. By equation (5) of PROOF.md the scaled depth is $`H-\eta h+O(\eta^2)`$ with $`h=-G_t(r,-H)/(1-sF)`$. So $`h_0(k)=-k\sin(kH)g_0(k)/(1-sF)`$. This is zero for $`k=n\pi/H`$, and it is not zero for $`k=n\pi c/H`$. So (7) is not zero at the first order in $`\eta`$. The finite speed of propagation gives $`q(r,t)=0`$ for $`r< \varrho_1-|t|`$. Because $`\varrho_1>H`$, the seabed is flat near the axis for small $`\eta`$, and Theorem N3 applies.

It remains to control the error. All data are smooth. Let $`p^{(1)}`$ be the solution at the first order in $`\eta`$ over the flat floor. Put $`\eta p^{(1)}`$, continued smoothly across the floor, in the exact problem for $`\Pi`$. The remaining sources and boundary values are smooth and $`O(\eta^2)`$. The solution operator of Theorem N3 is bounded uniformly for small $`\eta`$: the constants in step 2 are uniform, $`V`$ is unitary, and only the coefficient of $`v=r^2`$ must be controlled. Take the regular solution that starts as $`r^2`$. Let $`y_-`$ be its incoming part at $`r_1`$. For $`\eta\to0`$ this solution tends to $`r^2`$ over the flat floor, so $`y_-\to0`$ in the norm. Subtract the regular solution without a part in $`v`$ whose incoming part is $`y_-`$. By step 3 it is $`y_-+V y_-`$ with a unitary $`V`$, so it tends to zero too. The result $`w_\eta`$ is regular, it has no incoming part, and it tends to $`r^2`$. So its coefficient of $`v`$ tends to 1. Each solution with sources is corrected in the same way: first the incoming part, and then the coefficient of $`v`$ with a multiple of $`w_\eta`$. So (E) holds for small $`\eta`$, with uniform bounds. (Norm convergence of the evolution for $`\eta\to0`$ is not necessary.) The amplitudes are $`\eta a^{(1)}_n+O(\eta^2)`$. $`\square`$

A function $`g\ge0`$ with a suitable narrow support satisfies the condition on $`g_0`$.

**Theorem N7 (cancellation of all harmonics for low seabeds).** Let $`j\omega\ne N`$ for all integers $`j`$, and let $`J`$ be the largest integer with $`J\omega< N`$. Let $`g\in C_c^\infty(\mathbb R^2)`$ be real and radial with support in the disc of radius $`\varrho`$, and let $`h`$ be given by

```math
\hat h(k)=\hat g(k)\prod_{j=1}^J\frac{\sin(H_j|k|)}{|k|} .
```

Then $`h`$ is real, smooth and radial, with support in the disc of radius $`\varrho+H_1+\dots+H_J`$. To the first order in the height $`\eta`$, the seabed $`D-\eta h`$ makes no internal waves at any harmonic, at all orders in $`\varepsilon`$ and for all tidal ellipses.

*Proof.* The function $`\sin(H|k|)/|k|`$ is the Fourier transform of a distribution with support in the disc of radius $`H`$: it is the solution operator of the wave equation at the time $`H`$. Supports add under convolution. For each $`j\le J`$ and $`n\ge1`$, $`\hat h=0`$ for $`|k|=n\pi/H_j`$. In the moving frame, mode $`n`$ of the harmonic $`j`$ solves $`(\Delta+k^2)p=q`$ with a smooth source $`q`$ of bounded support and $`\hat q=0`$ on $`|k|=n\pi/H_j`$. So $`p`$ has bounded support (theorem of Paley and Wiener). The harmonics $`j>J`$ decay exponentially. The harmonic $`j=0`$ is zero, because the seabed condition contains $`\partial_T`$. $`\square`$

For the M$`_2`$ example ($`N/\omega=7.12`$) $`J=7`$ and $`H_1+\dots+H_7=77`$ km. With the factors $`j=1,2`$ only, the seabed is silent at $`\omega`$ and $`2\omega`$.

*Remark.* For $`f=0`$ and $`N/\omega\to\infty`$ one has $`H_j\to H_1/j`$. In this limit a low seabed that is silent at $`\omega`$ is silent at all harmonics to the first order in $`\eta`$. So at this order the waves of Theorem N6 come from rotation and from the finite value of $`N/\omega`$.

## 8. Numbers (numerical, not a proof)

**Solvers.** Solver A (`harmonic.py`) marches the first-order and the second-order fields together in $`r`$. It uses Chebyshev points in the vertical and characteristics at the walls. Solver B (`weakform.py`) uses the weak form with spectral elements on the disc $`r< r_1`$. It computes the first-order field again. Both use the same function for the sources and the same integrals for the region outside an ordinary seabed. These parts are tested separately.

**Tests** (`check_nonlinear.py`, 19 lines, all pass, about one minute):

| test | relative error |
|---|---|
| elimination (2), (3); tide with a plane wave as an exact nonlinear solution (sympy) | $`10^{-16}`$ |
| sources against finite differences of the real Cartesian fields | $`3\cdot10^{-7}`$ |
| exact nonlinear flow $`(\alpha r,\Omega r,-2\alpha z)`$ over the sloping seabed $`d\propto r^{-2}`$ | $`5\cdot10^{-7}`$ |
| closed form (7), three modes, $`m=2,0,-2`$, with the phase | $`5\cdot10^{-4}`$ |
| energy: flux at $`r_1`$ against the work of the sources, silent case 4 | $`4\cdot10^{-4}`$ |
| other grid and other form of the source, silent case 4 | $`4\cdot10^{-4}`$ |
| solver A against solver B, $`2\omega`$, case 4: silent / ordinary | $`9\cdot10^{-4}`$ / $`7\cdot10^{-5}`$ |
| ordinary case 4 with a larger matching radius | $`5\cdot10^{-5}`$ |
| low seabed designed for $`\omega`$ and $`2\omega`$: amplitude divided by height goes to zero with the height | yes |

For the silent cases 0, 1 and 2 the two solvers agree within 0.6 %. For the ordinary cases 0 and 1 they agree within 0.2 %, and for case 2 within 0.5 %. The check program tests case 4 only. The numbers below are from solver A. The error is about 0.3 % for case 4 and below 1 % for the other cases. The smallest singular value of the matching matrix with normalised columns is larger than 0.69 in all cases. So there is no sign that (E) fails.

**Results.** $`N/\omega=7.1165`$. The sums are over the modes 1 to 10. $`A_m`$ is defined in Theorem N4, in the units of the seabed tables with $`\omega=1`$. $`C`$ is defined by

```math
\frac{\text{power at }2\omega}{\text{linear power of the ordinary seamount}}=C\,u^2,\qquad u=\frac U{\omega L},
```

where $`U`$ is the largest speed of the tidal current far away and $`L`$ is the unit of length of the table (top depth 1 in scaled units). $`s=1`$ is the counterclockwise circular tide for $`f>0`$. "Straight" is a tidal current along a line.

| case | seabed | $`A_2`$ | $`A_0`$ | $`A_{-2}`$ | $`C`$, $`s=1`$ | $`C`$, $`s=-1`$ | $`C`$, straight |
|---|---|---|---|---|---|---|---|
| 4 | silent | 0.00673 | 0.4855 | 2.642 | 0.557 | 1.96 | 0.811 |
| 4 | ordinary | 0.001395 | 0.05478 | 0.3020 | 0.116 | 0.223 | 0.0974 |
| 0 | silent | 0.01415 | 0.986 | 4.63 | 6.84 | 19.7 | 9.09 |
| 0 | ordinary | 0.001738 | 0.02554 | 0.6440 | 0.840 | 2.74 | 0.630 |
| 1 | silent | 0.000382 | 0.01736 | 0.0447 | 0.215 | 0.260 | 0.183 |
| 1 | ordinary | 0.0000136 | 0.000277 | 0.00256 | 0.0077 | 0.0149 | 0.0049 |
| 2 | silent | 0.0000153 | 0.0537 | 12.34 | 0.094 | 0.370 | 0.154 |
| 2 | ordinary | $`2.2\cdot10^{-8}`$ | $`4.7\cdot10^{-5}`$ | 0.00626 | 0.00013 | 0.00019 | 0.00012 |

Case 3 was not computed. The tables of the silent seabeds are approximations. Their linear power in the modes 1 to 10 is below $`10^{-7}`$ of the ordinary one here.

**Physical example.** Case 4, M$`_2`$, $`f=7.0263\cdot10^{-5}\,\mathrm{s^{-1}}`$, $`N=10^{-3}\,\mathrm{s^{-1}}`$, depth 4.5 km, density 1025 kg/m³. Then $`L=12.2`$ km and $`\omega L=1.715`$ m/s. The top is 1.5 km below the surface.

| tide | $`U`$ | ordinary, linear, $`\omega`$ | silent, $`2\omega`$ | ordinary, $`2\omega`$ | silent $`2\omega`$ / ordinary $`\omega`$ |
|---|---|---|---|---|---|
| straight | 2 cm/s | 0.750 MW | 0.083 kW | 0.010 kW | $`1.1\cdot10^{-4}`$ |
| straight | 5 cm/s | 4.69 MW | 3.23 kW | 0.39 kW | $`6.9\cdot10^{-4}`$ |
| straight | 10 cm/s | 18.7 MW | 51.7 kW | 6.2 kW | $`2.8\cdot10^{-3}`$ |
| $`s=1`$ | 5 cm/s | 7.87 MW | 3.72 kW | 0.77 kW | $`4.7\cdot10^{-4}`$ |
| $`s=-1`$ | 5 cm/s | 10.9 MW | 18.1 kW | 2.07 kW | $`1.7\cdot10^{-3}`$ |

So at 5 cm/s the silent seamount reduces the radiated power by a factor of about 600 to 2100, not to zero.

**Range of the expansion.** For silent case 4 the largest first-order horizontal current is $`1.8\,U`$ ($`s=1`$) and $`3.2\,U`$ ($`s=-1`$). The largest horizontal current at $`2\omega`$ is $`1.6\,uU`$ and $`3.7\,uU`$. So at 10 cm/s ($`u=0.058`$) it is below 7 % of the first-order one. The largest $`|\partial_zb_1|/N^2`$ is about $`4u`$, which is 0.23 at 10 cm/s. This number is known only within 30 %, because it depends on the high modes. It is a check of size, not an error bound.

## 9. Not settled

- Convergence of the expansion. All statements are about its coefficients.
- Condition (E) for a given seamount that is not wide, without numerics.
- It is not known if a seabed of finite height exists that is exactly silent at $`\omega`$ and $`2\omega`$, or in the full nonlinear equations.
- The steady flow $`\mathbf u_g`$.
- Friction, wave breaking, and a stratification that changes with depth.

## References

- T. H. Bell, Topographically generated internal waves in the open ocean, J. Geophys. Res. 80, 320–327 (1975).
- S. Khatiwala, Generation of internal tides in an ocean of finite depth: analytical and numerical calculations, Deep-Sea Res. I 50, 3–21 (2003).
