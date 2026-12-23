# Silent seamounts: an explicit radius

Status: not peer reviewed. The proof is computer-assisted. Section 6 says exactly what the computer proves. The symbols of PROOF.md are used where it is possible.

## 1. Results

$`H`$ is the depth of the ocean floor, $`h`$ is the depth of the flat top, both in the scaled coordinate. $`F=f/\omega`$. The *foot radius* $`R_f`$ is the radius at which the flank meets the flat ocean floor.

**Theorem A.** Let $`|F|<1`$ and $`1< H/h\le10`$. For every $`R_f\ge 11H`$ there is an axisymmetric seabed of class $`C^{1,1}`$ with these properties:
(i) it is the flat ocean floor $`\tau=-H`$ for $`r\ge R_f`$, and it is a flat top $`\tau=-h`$ for $`r\le R_f-w`$, with a flank width $`2.3H\le w\le4.1H`$;
(ii) it is subcritical: $`|\tau'|\le0.97`$;
(iii) it is silent for every tide $`a\in\mathbb C^2`$ at once.

**Theorem B.** Let $`|F|=\frac12`$ and $`H/h=3`$. Then such a seabed exists for every $`R_f\ge7H=21h`$. For $`7H\le R_f\le11H`$ it has $`2.73H\le w\le2.77H`$ and $`|\tau'|\le0.53`$.

So in Theorem B the flat top has a radius of $`4.2H=12.7h`$ or more. The radius $`R`$ of PROOF.md, Theorem 3, is $`R_f-w+h`$.

**Difference from Theorem 3 of PROOF.md.** The seabed is $`C^{1,1}`$, not $`C^k`$. When $`R_f\to\infty`$ it tends to the explicit flank (2), (3) of PROOF.md, not to a smoothed one (section 5, last paragraph). All other claims of Theorem 3 stay. The number does not depend on $`F`$ and it is uniform for $`H/h\le10`$.

**Not proved.** Nothing is proved for smaller radii. The programs in the parent folder find seabeds that are silent to rounding accuracy at much smaller radii, for example with a top of radius $`R=1.2h`$, $`H=3h`$. There is no indication that $`7H`$ or $`11H`$ is a real limit. They are the limits of this method.

## 2. Equations

**Units and parameters.** The unit of length is $`H`$, so $`H=1`$ and $`h=\lambda<1`$. Put

```math
R=R_f-1,\qquad \varepsilon=1/R,\qquad r=R+x,\qquad \varpi=(1+\varepsilon x)^{1/2},\qquad m=\tfrac12(1-\lambda).
```

So $`H/h\le10`$ is $`0< m\le0.45`$, and $`H/h=3`$ is $`m=\frac13`$.

**Two fields without $`F`$ in the sign.** As in PROOF.md 6.1, $`P_s=r+(1-sF)\varpi^{-1}v_s`$ for $`s=\pm1`$, and $`v_s`$ solves (10) and (11). Write

```math
v_s=-m\,\alpha-s\,\varepsilon F m^2\,\gamma .
```

Then $`\alpha`$ and $`\gamma`$ are even in $`t`$ and solve (10): $`v_{tt}=v_{xx}-cv`$, $`c=\frac34\varepsilon^2\varpi^{-4}`$. The half sum and the half difference of (11) for $`s=1`$ and $`s=-1`$ are, at $`t=\tau`$,

```math
-m(\alpha_t+\tau'\alpha_x)+E\,\tau'=0,\qquad E=\varpi+\varepsilon m\varpi^{-2}\left(\tfrac12\alpha+\varepsilon F^2m\,\gamma\right),\qquad\mathrm{(a)}
```

```math
-m(\gamma_t+\tau'\gamma_x)+n\,\tau'=0,\qquad n=\varpi^{-2}\left(\alpha+\tfrac12\varepsilon m\,\gamma\right).\qquad\mathrm{(b)}
```

(For $`F\ne0`$ the half difference is divided by $`\varepsilon Fm`$. For $`F=0`$ equation (b) is not necessary, and it does no harm.) Only $`F^2`$ occurs. This is the reason why the number is uniform in $`F`$.

**Characteristic form.** Put $`p=x+t`$, $`q=x-t`$. A solution of (10) that is even in $`t`$, with the value $`2G(x)`$ at $`t=0`$, is

```math
v=G(p)+G(q)+w,\qquad w_p=\tfrac14\int_p^q(cv)(p,q')\,dq',\qquad w_q=-\tfrac14\int_p^q(cv)(p',q)\,dp',\qquad w=0\text{ at }p=q.\qquad\mathrm{(c)}
```

Let a part of the seabed be given by $`p(y),q(y)`$, so $`x=\frac12(p+q)`$, $`\tau=\frac12(p-q)`$. Multiply by $`x'(y)`$. With $`\kappa=p'w_p-q'w_q`$ and $`\psi=n/E`$, (a) and (b) become

```math
\tau'E=m\left[(\alpha(p)-\alpha(q))'+\kappa^\alpha\right],\qquad (\gamma(p)-\gamma(q))'+\kappa^\gamma=\psi\left[(\alpha(p)-\alpha(q))'+\kappa^\alpha\right].\qquad\mathrm{(1)}
```

Here $`\alpha(\cdot),\gamma(\cdot)`$ are the functions $`G`$ of the two fields, and $`\tau',x'`$ are derivatives in $`y`$.

**Static fields.** The solutions of (10) that do not depend on $`t`$ are $`v=2G(x)`$ with $`G`$ in the span of $`\varpi^3,\varpi^{-1}`$. Let $`A,B`$ be the ones with $`A(0)=0,A'(0)=1`$ and $`B(0)=1,B'(0)=0`$. So $`A=(\varpi^3-\varpi^{-1})/(2\varepsilon)`$ and $`B=(\varpi^3+3\varpi^{-1})/4`$.

## 3. The flank as a problem on one interval

The flank has two parts. Both have the parameter $`y\in[0,2]`$. There are two unknown functions $`\sigma_-,\sigma_0`$ on $`[0,2]`$, and

```math
\text{part }-:\ (p,q)=(\sigma_-(y),\sigma_0(y)),\qquad\text{part }0:\ (p,q)=(\sigma_0(y),y).
```

The field data are $`G=0`$ for arguments below $`\sigma_0(0)`$, $`G_\alpha(\sigma_0(y))=\alpha_0(y)`$ and $`G_\gamma(\sigma_0(y))=\gamma_0(y)`$, and static for arguments $`y\ge0`$:

```math
\alpha_1(y)=P_0B+P_1A,\qquad\gamma_1(y)=Q_0B+Q_1A,\qquad Q_1=P_0P_1+\mathsf q .
```

The boundary conditions are

```math
\begin{aligned}&\alpha_0(0)=\gamma_0(0)=0,\quad\alpha_0(2)=P_0,\quad\gamma_0(2)=Q_0,\quad\sigma_0(2)=0,\quad\sigma_-(2)=\sigma_0(0),\\&\sigma_0(0)-\sigma_-(0)=2\lambda,\quad\alpha_0'(0)=0.\end{aligned}\qquad\mathrm{(2)}
```

The index of $`E,\psi,\kappa`$ is the part of the flank. Put $`r_-=\psi_--\alpha_0`$, $`r_0=\psi_0-\alpha_0-\alpha_1`$, $`D=\psi_0-\psi_-=\alpha_1+r_0-r_-`$ and $`\Sigma=\psi_-\kappa_-^\alpha+\psi_0\kappa_0^\alpha-\kappa_-^\gamma-\kappa_0^\gamma`$. The sum of the second equation (1) for the two parts eliminates $`\gamma_0`$. So (1) for both parts is equivalent to

```math
\begin{aligned}&\alpha_0'=\frac{\psi_0\alpha_1'-\gamma_1'-\Sigma}{D},\quad \sigma_0'=1+\frac{2m}{E_0}(\alpha_0'-\alpha_1'+\kappa_0^\alpha),\\&\sigma_-'=\sigma_0'+\frac{2m}{E_-}(\kappa_-^\alpha-\alpha_0'),\quad\gamma_0'=\gamma_1'+\psi_0(\alpha_0'-\alpha_1'+\kappa_0^\alpha)-\kappa_0^\gamma.\end{aligned}\qquad\mathrm{(3)}
```

The terms $`\kappa`$ contain $`\sigma_0',\sigma_-'`$ linearly, with factors $`O(\varepsilon^2)`$.

**The case $`\varepsilon=0`$.** Then $`E=1`$, $`\psi=\alpha`$, $`\kappa=0`$. With $`s_1=2/(\mathrm e-1)`$ the solution is $`P_0=s_1`$, $`P_1=1`$, $`\mathsf q=0`$, $`\alpha_0=(y+s_1)\ln(1+y/s_1)-y`$, $`\sigma_-'=\lambda`$, $`\sigma_0'=\lambda+2m\ln(1+y/s_1)`$. This is the flank (2), (3) of PROOF.md.

**Rates and state.** The unknown is a vector $`\mathbf r`$ of five bounded functions on $`[0,2]`$ and one number:

```math
\mathbf r=(\mathsf s,\ \mathsf d,\ \mathsf e,\ \mathsf g,\ \mathsf f;\ \mathsf q),\qquad \mathsf d=\sigma_0',\quad\mathsf e=\sigma_0'+\sigma_-',\quad\mathsf g=\gamma_0' .
```

The *state* that belongs to $`\mathbf r`$ is defined by integrals. With $`I(y)=\int_0^y\mathsf s`$, $`\hat B=B-1`$:

```math
V=\frac{A(2)}{\mathrm e^{1+I(2)}-1-\hat B(2)},\quad P_1=\frac{2-\int_0^2\mathsf f}{A(2)+\hat B(2)V},\quad P_0=P_1V,\quad \alpha_0=\alpha_1\left[\ln\frac{\alpha_1}{P_0}-1+\frac{P_0}{\alpha_1}-I\right],
```

```math
\sigma_0=-\int_y^2\mathsf d,\qquad\sigma_-=-\int_0^y\mathsf d-\int_y^2\mathsf e,\qquad\gamma_0=\int_0^y\mathsf g,\qquad Q_0=\int_0^2\mathsf g .
```

The map $`\mathcal F`$ gives new rates. Compute $`\psi,E,\kappa`$ and $`D`$ from the state and from $`\mathsf d,\mathsf e`$. Then compute the right sides of (3) and

```math
\mathsf s^{new}=\frac{\alpha_1'\left[r_0(\alpha_0-P_0)-r_-(\alpha_0+\alpha_1-P_0)\right]+\alpha_1(\gamma_1'-P_0\alpha_1'+\Sigma)}{\alpha_1^2D},
```

```math
\mathsf f^{new}=\alpha_0'\left(\tfrac1{E_-}-1\right)+(\alpha_1'-\alpha_0')\left(\tfrac1{E_0}-1\right)-\frac{\kappa_0^\alpha}{E_0}-\frac{\kappa_-^\alpha}{E_-},\qquad \mathsf q^{new}=\left[r_0P_1-\psi_0\kappa_0^\alpha+\kappa_0^\gamma\right]_{y=0}.
```

In $`\mathsf q^{new}`$ the number $`\sigma_0'(0)`$ is the solution of the second equation (3) at $`y=0`$ with $`\alpha_0'=0`$.

**Lemma 1.** Let $`\mathbf r=\mathcal F(\mathbf r)`$ almost everywhere. Let $`1+\varepsilon x>0`$, $`D>0`$, $`E_-,E_0>0`$, $`P_0,P_1>0`$, $`\sigma_0'>0`$, $`\sigma_-'>0`$. Let the matrix $`N(y)`$ of the linear dependence of $`(\mathsf d,\mathsf e)^{new}`$ on $`(\mathsf d,\mathsf e)`$ have a row-sum norm smaller than 1. Then (2) and (3) hold, and the seabed is $`C^{1,1}`$, subcritical and flat outside the flank. If also

```math
c_1^s=1-(1-sF)\,m\left[P_1+\tfrac12\varepsilon P_0+sF\varepsilon m\left(Q_1+\tfrac12\varepsilon Q_0\right)\right]\ne0\quad(s=\pm1),\qquad\mathrm{(4)}
```

then the seabed is silent for every tide.

*Proof.* *Boundary conditions.* $`\alpha_1(0)=P_0`$ gives $`\alpha_0(0)=0`$. By the definition of $`V`$, $`\alpha_1(2)/P_0=1+\hat B(2)+A(2)/V=\mathrm e^{1+I(2)}`$. Insert this in $`\alpha_0(2)`$: the result is $`P_0`$. The conditions for $`\gamma_0,\sigma_0,\sigma_-(2)`$ are clear.

*Derivative of $`\alpha_0`$.* From the definition, $`(\alpha_0/\alpha_1)'=\alpha_1'/\alpha_1-P_0\alpha_1'/\alpha_1^2-\mathsf s`$. With $`\mathsf s=\mathsf s^{new}`$ this is an algebraic identity with the first equation (3). So (3) holds.

*Depth of the top.* By (3), $`\sigma_-'=1-2m(\alpha_1'+\mathsf f)`$. By the definition of $`P_1`$, $`\int_0^2\alpha_1'=P_0\hat B(2)+P_1A(2)=2-\int_0^2\mathsf f`$. So $`\sigma_-(2)-\sigma_-(0)=2-4m=2\lambda`$, and $`\sigma_-(2)=\sigma_0(0)`$.

*Regularity in $`y`$.* $`(\mathsf d,\mathsf e)=N(\mathsf d,\mathsf e)+b`$, where $`N`$ and $`b`$ are Lipschitz functions of $`y`$. The reason is that they contain only the state, the static functions, and integrals over $`[p(y),q(y)]`$ of functions that are bounded. Because $`\|N\|<1`$, $`\mathsf d`$ and $`\mathsf e`$ are Lipschitz. Then all rates are Lipschitz, and $`\alpha_0,\gamma_0,\sigma_0,\sigma_-`$ are $`C^{1,1}`$ on $`[0,2]`$.

*The start $`y=0`$.* On the part $`-`$ at $`y=0`$ the interval $`[p,q]`$ is outside the support of $`G`$. So $`\alpha=\gamma=0`$, $`r_-=0`$ and $`\kappa_-=0`$ there. The numerator of $`\alpha_0'(0)`$ is $`r_0P_1-\mathsf q-\psi_0\kappa_0^\alpha+\kappa_0^\gamma`$, because $`\alpha_1'(0)=P_1`$ and $`\gamma_1'(0)=Q_1`$. The equation for $`\mathsf q`$ says that $`\alpha_0'=0`$ is consistent, and the solution of (3) at $`y=0`$ is unique. So $`\alpha_0'(0)=0`$. Then $`\sigma_-'(0)=\sigma_0'(0)`$, so the slope of the seabed is zero, and $`\gamma_0'(0)=0`$ by (1) for the part $`-`$.

*The other joints.* At $`y=2`$ the vector $`(\alpha_0',\gamma_0',\sigma_0',\sigma_-')`$ is the unique solution of (1) for both parts. The vector $`(P_1,\ Q_1,\ 1,\ \sigma_0'(0))`$ is a solution too, for these reasons. For the part 0 it describes a flat seabed below the static field, and (1) holds there. For the part $`-`$ the point $`(p,q)=(\sigma_0(0),0)`$ is the start of the part 0. The equations (1) for the part 0 at $`y=0`$ contain exactly the derivatives $`\sigma_0'(0)`$, $`1`$, $`\alpha_0'(0)=0`$, $`P_1`$, $`\gamma_0'(0)=0`$, $`Q_1`$. So the two vectors are equal. Hence $`G_\alpha'`$ and $`G_\gamma'`$ are continuous at $`\sigma_0(0)`$ and at $`0`$, the slope of the seabed is continuous where the two parts meet, and it is zero at the foot. So $`G_\alpha,G_\gamma`$ and the seabed are $`C^{1,1}`$. The slope of the seabed is $`(p'-q')/(p'+q')`$, and $`p',q'>0`$. So the seabed is a subcritical graph.

*Flat parts.* The first point has $`\tau=\frac12(\sigma_--\sigma_0)(0)=-\lambda`$, and the last point is $`p=0`$, $`q=2`$, so $`x=1`$, $`\tau=-1`$, $`r=R+1=R_f`$. To the left $`G=0`$ on $`[p,q]`$, so $`v_s=0`$ and $`P_s=r`$, also at $`r\to0`$. For $`x\ge1`$ and $`\tau=-1`$ we have $`p\ge0`$, where $`G`$ is static. So $`v_s`$ does not depend on $`t`$ there, and the flat seabed satisfies (a) and (b).

*Silence.* $`\varpi^{-1}A`$ and $`\varpi^{-1}B`$ are combinations of $`r`$ and $`1/r`$ with the factors $`\frac1{2}`$ and $`\frac{\varepsilon}4`$ of $`r`$, because $`\varpi^2=\varepsilon r`$. So for $`r\ge R_f`$, $`P_s=c_1^sr+c_2^s/r`$ with (4). As in PROOF.md 6.7 the function $`\alpha_+P_+e^{i\theta}/c_1^++\alpha_-P_-e^{-i\theta}/c_1^-`$ is a silent solution for the tide $`\alpha_+re^{i\theta}+\alpha_-re^{-i\theta}`$. $`\square`$

## 4. The kernel terms

Put $`\kappa_0=\frac3{16}\varepsilon^2`$, $`l=q-p`$, $`o_p=1+\varepsilon p`$, $`o_x=1+\varepsilon\frac{p+q}2`$, $`o_q=1+\varepsilon q`$, all positive. Let $`I=\int_p^qG`$, $`M=\int_p^q(t-x)G(t)\,dt`$ with $`x=\frac12(p+q)`$, and $`u=(\varepsilon l/2o_x)^2`$. Let $`J\ge\int_p^q|G|`$, let $`\omega`$ be the oscillation of $`G`$ on $`[p,q]`$, $`c_m=\kappa_0/o_p^2`$ and $`a=\frac12c_ml^2< \frac12`$.

**Lemma 2.**

```math
w_p=\frac{\kappa_0}{o_po_x}\left[lG(p)+I-\frac\varepsilon2\left(\frac1{o_p}+\frac1{o_x}\right)M\right]+e_p,\qquad |e_p|\le\frac{\kappa_0^2l^3\omega}{4\,o_p^4}+\frac{c_m^2Jl^2}{2(1-a)},
```

```math
-w_q=\frac{\kappa_0}{o_qo_x}\left[lG(q)+I-\frac\varepsilon2\left(\frac1{o_q}+\frac1{o_x}\right)M\right]+e_q,\qquad |e_q|\le\frac{\kappa_0^2l^3\omega}{4\,o_x^4}+\frac{c_m^2Jl^2}{2(1-a)},
```

```math
w=-\kappa_0l\left[\frac{1+u/2}{o_x^2}I-\frac{\varepsilon}{o_po_xo_q}M\right]+e_w,\qquad |e_w|\le\kappa_0l\left[\frac{\theta|I|}{o_x^2}+\frac{\kappa_0l^3\omega}{4\,o_p^3o_x}\right]+\frac{c_m^2Jl^3}{6(1-a)},
```

*with $`\theta=\frac16\left[\frac{1+u}{(1-u)^2}-1-3u\right]`$.*

*Proof.* Let $`T`$ be the triangle $`p\le p'\le q'\le q`$, and $`\mathcal Av=\int_T\frac c4v`$. Then $`w=-\mathcal Av`$ by (c), and the same holds for each smaller triangle. Put $`v_0=G(p)+G(q)`$. $`\int_T(|G(p')|+|G(q')|)=l\int|G|`$. So $`\mathcal A|v_0|\le c_mlJ`$. If $`f(p',q')`$ does not decrease when the interval grows, $`\mathcal Af\le af`$. So the series for $`v`$ gives $`|w(p',q')|\le c_m(q'-p')J/(1-a)`$. This gives the terms with $`J`$: replace $`v`$ by $`v_0`$ in $`w_p`$ and $`w_q`$, with the error $`c_m\int|w|\le c_m^2Jl^2/(2(1-a))`$, and in $`w`$, with the error $`c_m\int_T|w|`$ and $`\int_T(q'-p')=l^3/6`$.

In $`w_p`$ the weight of $`G(t)`$ is $`\kappa_0\varphi(t)`$ with $`\varphi=(1+\frac\varepsilon2(p+t))^{-2}`$. Its mean is $`1/(o_po_x)`$. The chord of $`\varphi`$ has the slope $`-\frac\varepsilon2(o_p+o_x)/(o_p^2o_x^2)`$. $`\varphi`$ is convex with $`\varphi''\le\frac32\varepsilon^2o_p^{-4}`$. So $`\varphi`$ is its mean, plus the slope times $`t-x`$, plus a remainder with mean zero and an oscillation of at most $`\frac{l^2}8\cdot\frac32\varepsilon^2o_p^{-4}=\kappa_0l^2o_p^{-4}`$. Grüss' inequality bounds the integral of the remainder times $`G`$ by $`\frac l4`$ times the two oscillations. The case $`w_q`$ is the same with $`o_x`$ in the place of $`o_p`$ in the bound.

For $`w`$, $`\int_T(G(p')+G(q'))\frac c4`$ is one integral over the square $`[p,q]^2`$. So it is $`\kappa_0l\int_p^qk(t)G(t)dt`$ with $`k=[(1+\frac\varepsilon2(t+p))(1+\frac\varepsilon2(t+q))]^{-1}`$. The slope of the chord is $`-\varepsilon/(o_po_xo_q)`$, and $`0\le k''\le\frac32\varepsilon^2o_p^{-3}o_x^{-1}`$. The mean of $`k`$ is $`o_x^{-2}\,\mathbb E(1+\xi)^{-2}`$, where $`\xi`$ has the symmetric triangular distribution on $`[-\sqrt u,\sqrt u]`$. $`\mathbb E(1+\xi)^{-2}=\sum(2j+1)\mathbb E\xi^{2j}`$ and $`\mathbb E\xi^{2j}=u^j/((j+1)(2j+1))`$. So the mean is between $`1+u/2`$ and $`1+u/2+\theta`$ (times $`o_x^{-2}`$). $`\square`$

The main parts contain only the state and the integrals $`\int_0^y\alpha_0\,d\sigma_0`$, $`\int_0^y\alpha_0\sigma_0\,d\sigma_0`$ and the same for $`\gamma_0`$. The integrals of $`A,B,yA,yB`$ are explicit. The twelve remainders $`e`$ (three terms, two parts, two fields) are treated as additional variables with the bounds of Lemma 2.

## 5. The self-map

**Tiles.** The parameter set is cut into boxes $`\{|\varepsilon-\varepsilon_c|\le\varepsilon_r,\ |m-m_c|\le m_r,\ |F^2-F_c|\le F_r\}`$. For each box there are $`n`$ cells ($`n=64,128,256`$) of the width $`\Delta=2/n`$, with the midpoints $`y_i`$. The program gives floating-point numbers $`c_i,c_i'`$, $`\partial_\varepsilon c_i,\partial_mc_i,\partial_{F^2}c_i`$, positive radii $`\varrho_i`$ for each of the five rates, the same for $`\mathsf q`$ (without $`c'`$), and a square matrix $`\Gamma`$ of the size $`5n+1`$. Their origin has no importance for the proof.

For fixed parameters $`(\varepsilon,m,F^2)`$ in the box the *center* is

```math
\bar{\mathbf r}(y)=c_i+c_i'(y-y_i)+\partial_\varepsilon c_i(\varepsilon-\varepsilon_c)+\partial_mc_i(m-m_c)+\partial_{F^2}c_i(F^2-F_c)\quad\text{in cell }i,
```

and $`\mathcal B`$ is the set of all $`\delta\in L^\infty([0,2];\mathbb R^5)\times\mathbb R`$ with $`|\delta|\le\varrho_i`$ in cell $`i`$. Put $`F(\delta)=\mathcal F(\bar{\mathbf r}+\delta)-\bar{\mathbf r}`$. Let $`\mathcal P`$ be the mean value over each cell, and

```math
S(\delta)=F(\delta)+\Gamma\,\mathcal P\,(F(\delta)-\delta).
```

**Lemma 3 (bound).** *There are a matrix $`M`$ and computable numbers $`\beta_i>0`$ such that for all $`\delta\in\mathcal B`$ and all parameters in the box*

```math
F(\delta)=M\mathcal P\delta+g,\qquad|g|\le\beta_i\text{ in cell }i .
```

*Proof and formula.* The rates at $`y`$ are one explicit function $`\Phi`$ of the finite vector $`u(y)`$: the state at $`y`$, the integrals of section 4, the constants $`P_0,P_1,Q_0,\mathsf q`$, the parameters, $`y`$, and the 12 remainders. Let $`u_c`$ be the vector for the center rates at $`y=y_i`$, with the parameters $`\varepsilon_c,m_c,F_c`$ and zero remainders. The program encloses the set of all possible $`u(y)`$ in a box $`X_i`$, which contains $`u_c`$. By the mean value theorem $`\Phi(u)-\Phi(u_c)=\tilde G\,(u-u_c)`$, where $`\tilde G`$ is in the interval gradient of $`\Phi`$ over $`X_i`$. The difference $`u-u_c`$ has four parts.

1. From $`y_i`$ to $`y`$: the derivatives of the state in $`y`$ are explicit, for example $`\alpha_0'=\alpha_1'(\ln(\alpha_1/P_0)-I)-\alpha_1\mathsf s`$ (for arbitrary rates).
2. From the center parameters to the actual ones. The change of the center rates is included.
3. From $`\delta`$. The state is a function of the integrals of the rates. Its derivative is again enclosed over the box. For example

```math
\delta\alpha_0(y_i)=a_f\!\int_0^2\!\delta\mathsf f+(a_s-\alpha_1)\!\int_0^{y_i}\!\delta\mathsf s+a_s\!\int_{y_i}^2\!\delta\mathsf s .
```

So the contribution of $`\delta`$ to rate $`j`$ is $`\sum_k\left(K^<_{jk}\int_0^{y_i}\delta_k+K^>_{jk}\int_{y_i}^2\delta_k\right)`$ plus small local terms. The products $`\tilde G\cdot(\text{derivative of the state})`$ are added before absolute values are taken.
4. The remainders and the errors of the integrals of section 4.

$`M`$ contains the midpoints of $`K^<,K^>`$ times $`\Delta`$ (in the diagonal cell the mean of the two). $`\beta`$ is the sum of: $`|\Phi(u_c)-c_i|`$; $`\frac\Delta2|\text{part 1}-c_i'|`$; $`\varepsilon_r|\text{part 2 for }\varepsilon-\partial_\varepsilon c_i|`$ and the same for $`m`$ and $`F^2`$; the radii of $`K^<,K^>`$ times the integrals of $`\varrho`$; $`\frac\Delta2|K^<-K^>|\varrho_i`$; the local terms times $`\varrho`$; part 4. The row for $`\mathsf q`$ is the same at $`y=0`$. $`\square`$

**Lemma 4 (fixed point).** *Let $`\beta>0`$ and*

```math
\beta+|\Gamma|\beta+|M+\Gamma M-\Gamma|\,\varrho\le\varrho\qquad\mathrm{(5)}
```

*for each component, where $`|\cdot|`$ of a matrix is taken entry by entry. Let $`1+\varepsilon x>0`$, $`\sigma_0'>0`$, $`\sigma_-'>0`$, $`D>0`$, $`E>0`$, $`P_0,P_1,\alpha_1>0`$ in the box. Then $`\mathcal F`$ has a fixed point in $`\bar{\mathbf r}+\mathcal B`$ for each parameter in the box.*

*Proof.* $`S(\delta)=g+\Gamma\mathcal Pg+(M+\Gamma M-\Gamma)\mathcal P\delta`$. So (5) says $`S(\mathcal B)\subset\mathcal B`$. $`\mathcal B`$ is convex and compact in the weak-$`*`$ topology. This topology is metrizable on $`\mathcal B`$, because $`L^1`$ is separable. So sequences are sufficient. $`S`$ is continuous on $`\mathcal B`$ in this topology: if $`\delta_\nu\to\delta`$ weakly-$`*`$, the integrals of the rates converge uniformly in $`y`$, so the state, the functions $`G`$ (because $`\sigma_0'`$ is bounded from below) and the terms $`w,w_p,w_q`$ converge uniformly. The products such as $`\alpha_0\,d\sigma_0`$ have one factor that converges uniformly and one that converges weakly-$`*`$. $`\mathcal F`$ contains the rates $`\mathsf d,\mathsf e`$ directly only as an affine function with factors that converge uniformly, and $`\mathsf q^{new}`$ does not contain them. By the theorem of Schauder and Tychonoff $`S`$ has a fixed point $`\delta`$. So $`(1+\Gamma\mathcal P)(F(\delta)-\delta)=0`$. Let $`x+\Gamma\mathcal Px=0`$. Then $`x`$ is constant on each cell and $`(1+\Gamma)x=0`$. Because $`\beta>0`$, (5) gives $`|Z|\varrho< \varrho`$ for $`Z=M+\Gamma M-\Gamma`$, so $`1-Z`$ is invertible. $`(1+\Gamma)(1-M)=1-Z`$, so $`1+\Gamma`$ is invertible and $`x=0`$. Hence $`F(\delta)=\delta`$. $`\square`$

No contraction is necessary: only sup bounds are used. The matrix $`\Gamma`$ (approximately $`(1-M)^{-1}-1`$) removes the linear part. What limits the radius is the quadratic part.

**Proof of Theorems A and B.** The program `check_radius.py` proves for each tile, with outward rounding: (5), $`\beta>0`$, $`1+\varepsilon x>0`$, $`D,E_\pm,P_0,P_1>0`$, $`\sigma_0',\sigma_-'>0`$, $`\|N\|<1`$, and (4) in the form

```math
2m\left(P_1+\tfrac12\varepsilon P_0\right)<1,\qquad m\left(P_1+\tfrac12\varepsilon P_0\right)+\tfrac14\varepsilon m^2\left(Q_1+\tfrac12\varepsilon Q_0\right)<1,\qquad Q_1+\tfrac12\varepsilon Q_0>0 .
```

(This is sufficient for $`\phi=sF\in[-1,1]`$: for $`\phi\le0`$ use the first inequality, and for $`\phi\ge0`$ use $`\phi(1-\phi)\le\frac14`$.) The tiles cover

```math
0\le\varepsilon\le\tfrac1{10},\ 0\le m\le0.45,\ 0\le F^2\le1\qquad\text{and}\qquad\tfrac1{10}\le\varepsilon\le\tfrac16,\ m=\tfrac13,\ F^2=\tfrac14 .
```

Lemmas 4 and 1 give the seabed for each $`\varepsilon>0`$ and $`m>0`$ in these sets. $`\varepsilon\le\frac1{10}`$ is $`R_f\ge11H`$ and $`\varepsilon\le\frac16`$ is $`R_f\ge7H`$. The bounds of $`w`$ and of the slope are in the table. $`\square`$

**The limit $`\varepsilon\to0`$.** Fix $`F`$ and $`m`$. For $`\varepsilon=0`$ the fixed point is unique: $`E=1`$, $`\psi=\alpha`$ and $`\kappa=0`$ give $`r_\pm=0`$, $`\Sigma=0`$, $`\mathsf f=0`$ and $`\mathsf q=0`$. Then $`Q_1=P_0P_1`$, so $`\gamma_1'=P_0\alpha_1'`$ and $`\mathsf s=0`$. This gives $`V=2/(\mathrm e-1)`$, $`P_1=1`$ and the explicit rates of section 2. Now let $`\varepsilon_\nu\to0`$ and take fixed points $`\mathbf r_\nu`$ in the box. The box is compact in the weak-$`*`$ topology, and $`\mathcal F`$ is continuous in $`(\varepsilon,\mathbf r)`$. So each limit of a subsequence is a fixed point for $`\varepsilon=0`$, and the whole sequence converges to the explicit solution. The integrals converge uniformly. So the state converges uniformly. The rates are functions of the state plus terms $`\kappa=O(\varepsilon^2)`$, so they converge uniformly too. Hence the flank converges to the explicit one in $`C^1`$.

## 6. Constants, and how each one was obtained

"I" is an enclosure with outward rounding over all tiles. "H" is a proof by hand in this file. The columns are the worst values over the tiles, rounded outward.

| Quantity | Theorem A | Theorem B, $`\frac1{10}\le\varepsilon\le\frac16`$ | How |
|---|---|---|---|
| largest $`\varepsilon=H/R`$ | $`1/10`$ | $`1/6`$ | choice |
| number of tiles | 271 | 22 | I |
| $`P_0`$ (at $`\varepsilon=0`$: $`2/(\mathrm e-1)=1.164`$) | 1.020 to 1.182 | 1.023 to 1.090 | I |
| $`P_1`$ (at $`\varepsilon=0`$: 1) | 0.945 to 1.004 | 0.978 to 0.988 | I |
| $`Q_0`$ | 0.471 to 0.883 | 0.643 to 0.716 | I |
| $`\mathsf q`$ (at $`\varepsilon=0`$: 0) | $`-0.004`$ to 0.164 | 0.106 to 0.178 | I |
| $`D`$ (divisor in (3)) | $`\ge1.116`$ | $`\ge1.178`$ | I |
| $`E_-,E_0`$ (at $`\varepsilon=0`$: 1) | 0.835 to 1.144 | 0.840 to 1.181 | I |
| kernel remainders $`e`$ | $`\le6.1\cdot10^{-5}`$ | $`\le4.4\cdot10^{-4}`$ | H (Lemma 2), values I |
| row-sum norm of $`\Gamma`$ | $`\le7.95`$ | $`\le8.36`$ | floating point; only its use in (5) is I |
| norm of $`N`$ (Lemma 1) | $`\le0.016`$ | $`\le0.028`$ | I |
| largest radius $`\varrho`$ for $`\mathsf s,\ \mathsf d,\ \mathsf e`$ | 0.020, 0.047, 0.060 | 0.0033, 0.0067, 0.0079 | I, by (5) |
| largest radius $`\varrho`$ for $`\mathsf g,\ \mathsf f,\ \mathsf q`$ | 0.261, 0.007, 0.008 | 0.054, 0.0037, 0.0031 | I, by (5) |
| smallest of $`\sigma_0',\sigma_-'`$ | $`\ge0.035`$ | $`\ge0.318`$ | I |
| largest slope $`\lvert\tau'\rvert`$ | $`\le0.961`$ | $`\le0.525`$ | I |
| flank width $`w/H`$ | 2.301 to 4.015 | 2.734 to 2.766 | I |
| smallest $`c_1^s`$ | $`\ge0.047`$ | $`\ge0.286`$ | I |
| weights, chords, Grüss bound, means | – | – | H (Lemma 2) |
| remainder of the series for $`\ln`$, $`\exp`$ | $`2\cdot10^{-18}`$, $`10^{-22}`$ | same | H |

**Rounding.** Each interval operation rounds the IEEE result to the next number outward. Only $`+,-,\times,/,\sqrt{\ }`$ of double precision are used in the enclosures. $`\ln`$ and $`\exp`$ are computed with these. Sums have an additional bound $`8nu\sum|x|`$, with $`u=2^{-53}`$. In (5) the matrix products are ordinary floating-point products. Their error is bounded by $`4(n'+8)u`$ times the products of the absolute values, with $`n'=5n+1`$. This bound holds for every order of the summation in a conventional matrix product.

**What the proof depends on.** The correctness of IEEE arithmetic, of the numerical library for elementary array operations and conventional matrix products, and of the program. The proof was not checked with a proof assistant.

**What is not a proof.** The lines "TEST" of the program. They are floating-point or symbolic tests:

- the interval operations against 40-digit arithmetic;
- the identities (10), (11) → (a), (b), the identity for $`\alpha_0'`$, and the static fields (symbolic);
- Lemma 2 against a direct solution of (c) on a grid: the largest quotient of the error and the bound is 0.44;
- the bound $`M\mathcal P\varrho+\beta`$ against values of $`F(\delta)`$ at random points of the box: the largest quotient is 0.82. This test sees mainly the linear part $`M`$;
- the parts of the bound one by one (`check_parts.py`). A second implementation of the map $`\mathcal F`$ (`second_map.py`) was written separately, from the formulas in this file. The errors in the cells, the kernel remainders and the parameters are tested alone, each entry of the derivative matrices is tested, and the last step (5) is assembled again;
- the refined solution, with the kernel terms solved on a grid, is in the box, at 0.10 of the radius;
- the seabed in the independent wave solver `march.py` of the parent folder. At $`R=6H`$, $`H/h=3`$, $`F=\frac12`$ the largest wave amplitude is $`1.2\cdot10^{-7}`$. A smooth flank of the same height gives $`4.8\cdot10^{-2}`$.

Changes on purpose were made to find out if the tests can fail (a separate trial, not a part of the program). Eighteen single errors were put into the proof program: wrong coefficients, wrong signs, and missing terms in the map and in the bounds. `check_parts.py` found 17 of them, and the symbolic test found the last one. The wave test alone is not sufficient: it is almost blind to small errors in the coefficient $`\frac12\alpha`$ of $`E`$. With halved radii, or with a moved center, (5) failed. At $`\varepsilon=0.2`$ the search found no box.

## 7. Limits and next steps

1. The method stops near $`\varepsilon=0.17`$, because $`|\Gamma|`$ is approximately 8 and the quadratic part of $`\mathcal F`$ is bounded with absolute values. It is not known if a solution branch ends there. The numerical solutions continue to much smaller radii.
2. Smaller tiles, more cells, and a second-order expansion of $`\mathcal F`$ would probably decrease the number.
3. The theorem gives a seabed for each foot radius. It does not say that the seabed is unique or that it depends continuously on $`R_f`$. So the radius of the flat top is known only between $`R_f-4.1H`$ and $`R_f-2.3H`$.
4. Theorem A stops at $`H/h=10`$. For $`H/h\to\infty`$ the divisor $`c_1^s`$ and the derivative $`\sigma_-'\approx h/H`$ go to zero. Absolute error bounds are then not sufficient.
5. Higher regularity with an explicit radius is not proved. The solution above has in general a jump of the second derivative at the joints.

## 8. The two radii

The radius $`R`$ in Theorem 3 of PROOF.md is measured to the point $`x=0`$, which is $`h`$ outside the edge of the flat top. Here the foot radius $`R_f`$ is used, because $`R_f-H`$ is the parameter $`1/\varepsilon`$ of the equations. The kernel formula (12) of PROOF.md was compared with a direct solution of (10) there: the relative difference is $`10^{-5}`$ on a grid (floating point).

## 9. Replay

`python check_radius.py` (numpy, scipy, sympy, mpmath; 3 processes; about 70 seconds). The last line must be `ALL PASS`. A tile that fails is cut in two automatically, at most four times. `python check_parts.py` (3 seconds) must print three lines with PASS.
