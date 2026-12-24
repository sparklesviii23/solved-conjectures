# Proofs

## 1. The model

The ocean is divided into $`n`$ cells with the masses $`V_1,\dots,V_n`$. Some cells are surface cells. The state is the dissolved inorganic carbon $`C`$ (DIC) and the total alkalinity $`A`$ in each cell. The equations are

```math
\dot A=-L\,A+b+\sum_i a_i,\qquad \dot C=-L\,C+\beta+\sum_i c_i+\kappa\,\bigl(P-p(C,A)\bigr).\qquad\mathrm{(1)}
```

- $`L(t)`$ is the transport by currents and mixing. Its elements outside the diagonal are not positive, and $`V^{T}L=0`$ (the transport conserves mass). It can change in time in any way.
- $`b,\beta`$ are natural sources (rivers, biology). They are the same in all runs.
- $`a_i\ge0`$ is the alkalinity that project $`i`$ adds. $`c_i\le0`$ is the DIC that project $`i`$ removes from the water. A project can do one of the two or both.
- The last term of the second equation is the gas exchange. It is present only in surface cells. $`\kappa(t)\ge0`$ contains wind and sea ice. $`P(t)`$ is the CO₂ partial pressure of the air. In sections 1 to 7 it is prescribed, with any dependence on time.
- $`p(C,A)`$ is the CO₂ partial pressure of the water. It also depends on the temperature and the salinity of the cell, and these can change in time.

**Runs.** The run with no project has the solution $`(C_0,A_0)`$. The run with project $`i`$ alone has the solution $`(C_0+C_i,\;A_0+A_i)`$. All runs start from the same state. The combined run with all $`N`$ projects has the solution $`(C_0+C_{\rm com},\;A_0+\sum_iA_i)`$. The alkalinity is additive because its equation is linear. The additional uptake of CO₂ from the air up to the time $`t`$ is

```math
U_i(t)=V\!\cdot C_i(t)-\int_0^tV\!\cdot c_i ,
```

because $`V^TL=0`$. This is the quantity for which a credit is given. The **over-count** is $`\sum_iU_i-U_{\rm com}`$.

**Assumption.** All solutions exist, and $`C>0`$ in all states that are used.

**Comparison principle.** Let $`\dot W=-LW-DW+q`$ with a diagonal matrix $`D(t)`$ that is bounded, $`q\ge0`$ and $`W(0)\ge0`$. Then $`W(t)\ge0`$. This is true because the elements of $`-L-D`$ outside the diagonal are not negative. The same principle holds for the advection-diffusion equation, so all results are also true for a continuous ocean with smooth data.

## 2. Chemistry

Let $`h=[\mathrm H^+]`$ and $`a=[\mathrm{CO_2}]`$, so that $`p=a/K_0`$. With the constants $`K_1,K_2`$ of carbonic acid,

```math
C=a\,\alpha(h),\quad A=a\,\beta(h)+g(h),\qquad \alpha=1+\frac{K_1}h+\frac{K_1K_2}{h^2},\quad \beta=\frac{K_1}h+\frac{2K_1K_2}{h^2}.\qquad\mathrm{(2)}
```

The function $`g`$ is the alkalinity that is not carbonate alkalinity. For seawater

```math
g(h)=\frac{BK_B}{K_B+h}+\frac{K_w}h-h .
```

The proofs use only $`g'<0`$ and $`g''\ge0`$. This is also true with the terms of other weak acids with one step (for example silicate). Write $`G=-g'>0`$. For $`C>0`$ equation (2) has one solution $`h>0`$, because $`A`$ decreases in $`h`$ from $`+\infty`$ to $`-\infty`$ at constant $`C`$. The carbonate alkalinity $`A-g(h)=a\beta`$ is positive.

**Theorem 1.**

(a) For each state, $`p_C>0`$, $`p_A<0`$ and $`p_{CC}>0`$. So $`p`$ is a strictly convex function of DIC at constant alkalinity.

(b) For a change $`\xi=(C',A')`$ of the state let $`\sigma(\xi)`$ be the first-order change of $`[\mathrm{CO_2}]`$ and $`\tau(\xi)`$ the first-order *decrease* of $`[\mathrm H^+]`$. The second derivative of $`p`$ is

```math
K_0\,D^2p\,(\xi_1,\xi_2)=-k_1(\sigma_1\tau_2+\sigma_2\tau_1)+k_2\,\tau_1\tau_2,\qquad k_1>0.\qquad\mathrm{(3)}
```

$`k_2`$ is positive if and only if the concentration of carbonate ions is larger than

```math
c^*(h)=\frac{BK_B\,(K_Bh+3K_BK_2+hK_2)}{(K_B+h)^3}+\frac{K_wK_2}{h^2}+h+3K_2.\qquad\mathrm{(4)}
```

(c) Let $`[\mathrm{CO_3^{2-}}]>c^*`$, and let $`\eta=-p_A/p_C`$. There is a number $`m>\eta`$, given by (6), such that $`D^2p(\xi_1,\xi_2)\ge0`$ for all pairs of changes with

```math
A'_j\ge0,\qquad C'_j\le m\,A'_j\qquad(j=1,2).\qquad\mathrm{(5)}
```

*Proof of (a).* At constant $`C`$, $`A`$ decreases in $`h`$ and $`a=C/\alpha(h)`$ increases in $`h`$. So $`p_A<0`$. Now let $`A`$ be constant and use $`h`$ as a parameter. Let $`A_c(h)=A-g(h)>0`$. Then $`A_c'=G>0`$ and $`A_c''=-g''\le0`$. From (2),

```math
a=A_c\,s,\quad C-a=A_c\,r,\qquad s=\frac{h^2}{K_1(h+2K_2)},\quad r=\frac{h+K_2}{h+2K_2}.
```

One finds $`s'>0`$, $`s''=\frac{8K_2^2}{K_1(h+2K_2)^3}>0`$, $`r'=\frac{K_2}{(h+2K_2)^2}>0`$ and $`r''<0`$. Also $`w:=rs'-r's>0`$, because $`s/r=h^2/(K_1(h+K_2))`$ increases, and $`w'=rs''-r''s>0`$. With $`y=C-a`$, a direct calculation gives

```math
y''a'-y'a''=A_cA_c''\,w-2A_c'^2\,w-A_cA_c'\,w'+A_c^2\,(r''s'-r's'')<0 .
```

Each term is not positive, and the last one is negative. Since $`a'>0`$ and $`y'>0`$, $`C=a+y`$ is an increasing and strictly concave function of $`a`$. So $`a`$ is an increasing and strictly convex function of $`C`$. $`\square`$

*Proof of (b).* Let $`X(a,h)=(C,A)`$ be the map (2). Its derivatives are $`X_a=(\alpha,\beta)`$ and $`X_h=(a\alpha',a\beta'+g')`$. The first derivatives of $`a(C,A)`$ satisfy $`Da\,X_a=1`$, $`Da\,X_h=0`$. A second differentiation of $`a(X(a,h))=a`$ gives $`D^2a(X_i,X_j)=-Da\,X_{ij}`$. Since $`X_{aa}=0`$, the direction $`X_a`$ has no curvature. Let $`J=\det(X_a,X_h)`$. From (2),

```math
J=-\frac{Gh^2(h^2+K_1h+K_1K_2)+K_1a(h^2+4K_2h+K_1K_2)}{h^4}<0,
```

```math
k_1:=D^2a(X_a,X_h)=-\frac{\alpha'g'}J>0,
```

```math
k_2:=D^2a(X_h,X_h)=\frac{K_1a\,\bigl[2K_1K_2a-2Gh^2(h+3K_2)+g''h^3(h+2K_2)\bigr]}{h^6\,|J|}.
```

A change is $`\xi=\sigma X_a-\tau X_h`$ with $`\sigma`$ and $`\tau`$ as in the statement. This gives (3). Put $`[\mathrm{CO_3^{2-}}]=aK_1K_2/h^2`$ and the formula of $`g`$ in the bracket. The bracket is positive if and only if $`[\mathrm{CO_3^{2-}}]>c^*`$. $`\square`$

*Proof of (c).* Let $`\rho=k_2/(2k_1)>0`$. If $`\tau_j\ge0`$ and $`\sigma_j\le\rho\tau_j`$, then (3) is at least $`-2k_1\rho\,\tau_1\tau_2+k_2\tau_1\tau_2=0`$. These changes are a convex cone. It contains $`(-1,0)`$ (removal of DIC): there $`\sigma<0`$ because $`p_C>0`$, and $`\tau>0`$ because $`h`$ increases with $`C`$. It also contains the vector $`\rho X_a-X_h`$. Both components of this vector are positive, and their ratio is

```math
m=\frac{\rho\,\alpha-a\alpha'}{\rho\,\beta-a\beta'-g'} .\qquad\mathrm{(6)}
```

So the cone contains all changes with (5). The value for $`\rho=0`$ is $`\eta`$, the ratio at constant $`a`$. Because $`J<0`$, $`\alpha/\beta>\eta`$, and thus $`m>\eta`$. $`\square`$

**Meaning.** A project that lowers the CO₂ pressure and raises the pH of the surface water has $`\sigma\le0`$ and $`\tau\ge0`$. If $`[\mathrm{CO_3^{2-}}]>c^*`$, the form (3) is not negative for two such changes: the second project finds water in which the same action lowers the CO₂ pressure less.

**Two remarks.** (i) $`\eta`$ is the ratio $`C_i/A_i`$ at which the water with the project is again in equilibrium with the air (first order). So (5) permits complete equilibrium and a small excess above it. (ii) If only carbonate alkalinity is present ($`g=0`$), then $`k_1=0`$ and $`k_2>0`$ in (3). So $`p`$ is a convex function of $`(C,A)`$ in all directions. Borate and water make the determinant of $`D^2p`$ negative, so $`p`$ is then not convex in all directions. This is the reason for the condition (5).

**Numbers.** For salinity 25 to 42, temperature −1.8 to 35 °C, alkalinity 1600 to 2800 µmol/kg and CO₂ pressure 50 to 2000 µatm, a dense grid (`scan_states.py`) gives $`[\mathrm{CO_3^{2-}}]\ge1.4\,c^*`$ and $`m-\eta\ge0.019`$. This statement is numerical. The formula (4) is for borate and water. In general $`c^*=G\,(h+3K_2)-\frac12g''h\,(h+2K_2)`$.

## 3. Separate runs over-count

From the separate runs only, compute at each surface cell

```math
\Theta=p\Bigl(C_0+\sum_iC_i,\;A_0+\sum_iA_i\Bigr)-p(C_0,A_0)-\sum_i\bigl[p(C_0+C_i,A_0+A_i)-p(C_0,A_0)\bigr].\qquad\mathrm{(7)}
```

**Theorem 2.** Let $`W=\sum_iC_i-C_{\rm com}`$.

(a) $`\dot W=-LW+\kappa\,(\Theta-\pi W)`$, where $`\pi>0`$ is a mean value of $`p_C`$.

(b) If $`\Theta\ge0`$ at all surface cells up to the time $`t`$, then $`W\ge0`$ in each cell up to the time $`t`$. So the over-count is not negative, and

```math
0\le\sum_iU_i-U_{\rm com}=V\!\cdot W\le\int_0^t\sum_{\rm surface}V\kappa\,\Theta\,dt'.
```

(c) If all projects remove DIC only ($`a_i=0`$, $`c_i\le0`$), then $`\Theta\ge0`$ always. No condition on the ocean is necessary.

(d) For all types of project, $`\Theta\ge0`$ if at each surface cell $`[\mathrm{CO_3^{2-}}]>c^*`$ and $`C_i\le m\,A_i`$ for each $`i`$, for the values of $`c^*`$ and $`m`$ at all states $`z_0+\sum_is_i(C_i,A_i)`$ with $`0\le s_i\le1`$.

*Proof.* (a) Subtract the equations of the runs. The gas exchange terms give $`\kappa\,[p_{\rm com}-p_0-\sum_i(p_i-p_0)]`$, where $`p_{\rm com}`$ is the value at $`C_0+\sum C_i-W`$. The mean value theorem gives $`p_{\rm com}=p(C_0+\sum C_i,A_0+\sum A_i)-\pi W`$.

(b) The comparison principle gives $`W\ge0`$. Multiply (a) by $`V^T`$ and use $`V^TL=0`$, $`\pi W\ge0`$.

For (c) and (d), put $`\xi_i=(C_i,A_i)`$. Then

```math
\Theta=\sum_{i< j}\int_0^1\!\!\int_0^1D^2p(z_{ij})(\xi_i,\xi_j)\,ds\,dt',\qquad\mathrm{(8)}
```

where the points $`z_{ij}`$ are states of the form $`z_0+\sum s_i\xi_i`$, $`0\le s_i\le1`$. To see this, add the projects one after the other and use the identity $`f(x+y)-f(x)-f(y)+f(0)=\iint D^2f(sx+t'y)(x,y)`$.

(c) $`\dot C_i=-LC_i+c_i-\kappa\pi_iC_i`$, so $`C_i\le0`$. Then $`D^2p(\xi_i,\xi_j)=p_{CC}C_iC_j\ge0`$ by Theorem 1(a). (d) is Theorem 1(c). $`\square`$

**Use.** $`\Theta`$ needs no new simulation. It uses the fields that each separate run has already produced. If $`\Theta\ge0`$, the direction of the error is certain, and (b) gives its largest size. This direct test is weaker, and thus more useful, than the condition in (d).

**Theorem 3 (linear methods over-count more).** Let $`C_i^{\rm lin}`$ be the response of the equation that is linearised at the run with no project, for the same project $`i`$. Let $`p_C`$, $`p_A`$ at the baseline be its coefficients. If the condition of Theorem 2(c) or 2(d) is true for project $`i`$, then $`C_i^{\rm lin}\ge C_i`$ in each cell. So

```math
\sum_iU_i^{\rm lin}\ \ge\ \sum_iU_i\ \ge\ U_{\rm com}.
```

*Proof.* The difference $`X=C_i^{\rm lin}-C_i`$ satisfies $`\dot X=-LX-\kappa p_CX+\kappa\,[p(z_0+\xi_i)-p(z_0)-Dp(z_0)\xi_i]`$. The bracket is $`\int_0^1(1-s)D^2p(z_0+s\xi_i)(\xi_i,\xi_i)ds\ge0`$. $`\square`$

The response to a small pulse (impulse response function) gives this linear response if it is calculated for each place and time of release and with the same baseline. If one response is used for other times or places, there is an additional error with any sign. The linear response is also the limit of a project that is divided into more and more parts, with a separate run for each part. By Theorem 2, a division of one project into parts cannot reduce its credit, if $`\Theta\ge0`$ for the parts.

**Theorem 4 (explicit bound).** Let all projects add alkalinity only, and let the condition of Theorem 2(d) be true. Let $`\bar A`$ be the largest value of $`\sum_iA_i`$ in the surface cells up to the time $`t`$, and let $`\mu=\sup p_{AA}/\inf p_C`$ over all states between $`z_0`$ and $`z_0+\sum_is_i(C_i,A_i)`$, $`0\le s_i\le1`$, and between $`C_0+C_{\rm com}`$ and $`C_0+\sum C_i`$. Then

```math
\sum_iU_i-U_{\rm com}\ \le\ \tfrac12\,\mu\,\bar A\;\times\;(\text{amount of alkalinity added}).
```

*Proof.* The comparison principle gives $`C_i\ge0`$, because $`p_A<0`$. For $`0\le C'_j\le mA'_j`$ the form $`D^2p(\xi_1,\xi_2)`$ is not larger than $`p_{AA}A'_1A'_2`$. Indeed, Theorem 1(c) for the pair $`(-1,0),(m,1)`$ gives $`m\,p_{CC}+p_{CA}\le0`$. So $`C'_1(p_{CC}C'_2+p_{CA}A'_2)\le0`$, and $`p_{CA}C'_2A'_1\le0`$. By (8), $`\Theta\le\sup p_{AA}\sum_{i< j}A_iA_j\le\frac12\sup p_{AA}\,\bar A\sum_iA_i`$. Let $`Z=\frac12\mu\bar A\sum_iA_i`$. Then $`\dot Z+LZ\ge0`$, and $`\Theta\le\inf p_C\,Z\le\pi Z`$. So $`Z-W`$ satisfies the comparison principle, and $`W\le Z`$. $`\square`$

## 4. How to share the credit

For a set $`S`$ of projects let $`U(S)`$ be the uptake of the run with these projects.

**Theorem 5.** Let one of the following conditions be true.

(i) All projects remove DIC only.

(ii) For each set $`S`$ as the baseline, and for each two disjoint sets of projects outside $`S`$ as the two "projects", $`\Theta\ge0`$.

(iii) All surface states of all runs are in a set in which $`[\mathrm{CO_3^{2-}}]>c^*`$ and $`\sup\eta\le\inf m`$. The states $`z+s_1\xi_1+s_2\xi_2`$, $`0\le s_1,s_2\le1`$, that occur in (8) are also in this set.

Then for $`S\subset T`$ and a project $`i`$ that is not in $`T`$,

```math
U(S\cup i)-U(S)\ \ge\ U(T\cup i)-U(T).\qquad\mathrm{(9)}
```

*Proof.* Use the run with the projects $`S`$ as the baseline. Let $`\xi_i`$ be the effect of project $`i`$ on it and $`\xi_R`$ the effect of $`R=T\setminus S`$. In the case (i) both are removals and Theorem 2(c) applies. In the case (ii) Theorem 2(b) applies to $`i`$ and $`R`$. In the case (iii) let $`M=\sup\eta`$ and $`D=MA_i-C_i`$. Then

```math
\dot D=-LD+(Ma_i-c_i)-\kappa\pi D+\kappa A_i\!\int_0^1\!p_C\,(M-\eta)\,ds,
```

where the integral is on the segment between the two states. The last two sources are not negative, so $`D\ge0`$, that is $`C_i\le MA_i\le mA_i`$. The same is true for $`R`$. Theorem 2(d) with the two "projects" $`i`$ and $`R`$ gives (9). $`\square`$

**Remark.** The condition (iii) is simple, but it is true only for a region with similar surface waters, for example 15 to 28 °C. It is false for the complete ocean, because $`\eta`$ in cold water (up to about 0.91) is larger than $`m`$ in warm water (from about 0.86). For alkalinity projects in the complete ocean, use (ii). It can be tested with model runs, but it is not proved here.

**Consequences.** Let $`f_i=U(\{i\})`$ be the credit from a separate run, and let $`l_i=U(\text{all})-U(\text{all without }i)`$ be the credit that a project gets if it is added last. The following sums are exact without any condition:

- Put the projects in the order of their start. Each project gets the increase that it causes. The sum is $`U(\text{all})`$. The Shapley value also has this property.
- Multiply each credit $`f_i`$ by the factor $`U(\text{all})/\sum_jf_j`$. The sum is $`U(\text{all})`$. This needs only one additional run. By Theorem 2 the factor is not larger than 1 if $`\Theta\ge0`$.

Under one of the conditions of Theorem 5, $`\sum_il_i\le U(\text{all})\le\sum_if_i`$, and the credits of the start order and the Shapley value are between $`l_i`$ and $`f_i`$. So the sum of the values $`l_i`$ is never too large. The sum of the values $`f_i`$ is too large if the effects of two projects occur in the same surface cell with gas exchange, at a state with a positive value of the form (3).

## 5. More CO₂ in the air makes each project more efficient

**Theorem 6.** Let $`P^+(t)\ge P(t)`$ be two paths of the CO₂ pressure of the air, with the same initial state of the ocean. Let $`C_i^+`$ and $`C_i`$ be the effects of the same project $`i`$ for these two paths. If the project removes DIC only, then $`C_i^+\ge C_i`$ and $`U_i^+\ge U_i`$. The same is true for a project that adds alkalinity, if $`C_i\le-(p_{CA}/p_{CC})A_i`$ at the surface, for the values at the states between the runs. The condition (5) is sufficient for this.

*Proof.* The baselines satisfy $`C_0^+-C_0=:C_E\ge0`$ (comparison principle). $`X=C_i^+-C_i`$ satisfies $`\dot X=-LX-\kappa(\Phi+\pi X)`$ with $`\Phi=\iint C_E\,(p_{CC}C_i+p_{CA}A_i)\,ds\,dt'\le0`$. So $`X\ge0`$. The condition (5) is sufficient because $`m\le-p_{CA}/p_{CC}`$ (see the proof of Theorem 4). $`\square`$

So a credit that is calculated with an emission path that is too high is also too large.

## 6. The condition on alkalinity projects cannot be removed

**Proposition 7.** There are oceans in which the sum of the separate runs is *smaller* than the combined run.

*Example* (`counter.py`, 40 digits). A warm surface cell (28 °C) receives 10 % water from a cold region (0 °C), in which project 1 has added alkalinity and the water is again in equilibrium with the air. The other 90 % is warm water in equilibrium. Project 2 adds alkalinity in the warm cell. In the cold water $`C_1/A_1=0.912`$. In the warm mixture $`C/A`$ is about 0.873, so that $`C_1/A_1`$ is larger than $`m`$. For a weak gas exchange in the warm cell the over-count is negative ($`-2.5\cdot10^{-10}`$ mol/kg). It is only about $`10^{-4}`$ of the effect of project 1. For a stronger gas exchange it is positive again.

The reason is that the water of project 1 has too much DIC for the warm region and loses CO₂. The alkalinity of project 2 helps to keep it. In 3000 random oceans (`test_random.py`) no such case was found by chance. 1200 of them had alkalinity projects and very different surface waters.

## 7. An atmosphere that responds

Let the air be one well-mixed box with $`M`$ moles per unit of pressure, so that $`M\dot P=-\sum V\kappa(P-p)+E(t)`$. Credits are usually calculated with a prescribed $`P`$. The following statement is for the other case. Theorem 2(c) is also true here: for a DIC removal, the pair of the changes of $`C`$ and $`P`$ is a cooperative linear system with a source that is not positive. So $`C_i\le0`$ and $`\Theta\ge0`$.

**Theorem 8.** (a) Let $`\Pi=\sum_i(P_i-P_0)-(P_{\rm com}-P_0)`$. The pair $`(W,\Pi)`$ is the response of a linear air-sea system to the transfer $`V\kappa\Theta`$ from the air to the sea. In other words, the error of the separate accounting is equal to the effect of a CO₂ removal that did not occur.

(b) If the ocean is one column (one surface cell above a chain of cells, with exchange between neighbours only) and $`\Theta\ge0`$, then $`\Pi\le0`$ at all times. The sum of the separate runs never gives too little removal from the air.

(c) With two or more surface regions the sign can change after some years.

*Proof.* (a) $`\dot W=-LW+\kappa(\Pi-\pi W)+\kappa\Theta`$ and $`M\dot\Pi=-\sum V\kappa(\Pi-\pi W)-\sum V\kappa\Theta`$, as in Theorem 2(a).

(b) Let $`x_0=M\Pi`$ and $`x_j=V_jW_j`$. Then $`\sum_{j\ge0}x_j=0`$. Let $`S_j=\sum_{i\ge j}x_i`$ for $`j\ge1`$. The flux from cell $`j-1`$ to cell $`j`$ is $`u_jx_{j-1}-d_jx_j`$ with $`u_j,d_j\ge0`$. So

```math
\dot S_j=u_jS_{j-1}+d_jS_{j+1}-(u_j+d_j)S_j+\delta_{j1}V\kappa\Theta,\qquad S_0=S_{n+1}=0.
```

The comparison principle gives $`S_j\ge0`$. In particular $`S_1=-M\Pi\ge0`$.

(c) Example in `atmosphere.py`: two surface regions, and only one of them has exchange with the deep ocean. The project is in the other one. $`\Theta\ge0`$ at all times. The over-count is positive for the first 4.5 years, then slightly negative (at most 6 % of its largest positive value), and positive again after about 28 years. The reason is that uptake which occurs later has had less time to be compensated by the rest of the ocean. $`\square`$

## 8. The size of the effect in an idealised ocean

`ocean.py` is a simple global ocean: the area of the world ocean, cells of 10° × 5°, 12 levels, gyres, two overturning cells, mixing, a biological pump, and the complete chemistry of section 2. The run is for 50 years after 2025. There are 24 projects at the coasts. The CO₂ pressure of the air goes from 425 to 550 µatm.

| method | removal planned | error of separate runs, year 5 | year 20 | year 50 | error of linear method, year 5 | year 20 | year 50 |
|---|---|---|---|---|---|---|---|
| alkalinity | 1 Gt CO₂ per year | +0.33 % | +0.25 % | +0.16 % | +1.4 % | +0.7 % | +0.4 % |
| alkalinity | 5 | +1.8 % | +1.3 % | +0.9 % | +7.5 % | +3.6 % | +1.9 % |
| alkalinity | 10 | +3.7 % | +3.0 % | +1.9 % | +15.6 % | +7.6 % | +4.1 % |
| DIC removal | 5 | +1.5 % | +0.7 % | +0.3 % | +6.6 % | +2.5 % | +1.1 % |
| DIC removal | 10 | +3.3 % | +1.9 % | +0.8 % | +14.4 % | +5.8 % | +2.5 % |

- In all runs $`\Theta\ge0`$ in each surface cell at each time step, up to rounding ($`-2\cdot10^{-10}`$ µatm). So Theorem 2(b) applies, and the error is not negative in any cell at the times that were saved. The simple condition (5) is stricter. With $`m`$ at the state of the combined run it is false in up to 20 of 1080 surface cells at 10 Gt per year, and in 2 cells in year 30 at 5 Gt per year.
- Sharing rules, 10 Gt per year, year 50: the sum of the values $`l_i`$ is 445.8 Gt, the combined uptake is 454.6 Gt, and the sum of the values $`f_i`$ is 463.1 Gt. For each project $`l_i\le f_i`$.
- The error increases about in proportion to the total removal. It decreases with time, because most of the water has time to reach equilibrium.
- With a path of the air to 380 µatm in place of 550 µatm, the uptake after 50 years is 6 % smaller (218 in place of 232 Gt), as in Theorem 6.
- These numbers are from a coarse model with a simple circulation. The high concentrations near an outfall are not resolved. For DIC removal the sign does not depend on the model. For alkalinity it depends on it only by the condition $`\Theta\ge0`$. The size depends on the model.

## 9. Limits

- The projects do not change the currents, the temperature, or the biology. Precipitation of carbonate minerals, and less natural dissolution because of the added alkalinity, are not included. These effects are different from the one in this text.
- The transport in the model must be linear and must not make new maxima or minima. Many ocean models use advection schemes that do not have this property exactly. In such a model the inequality can be false by the size of the numerical error.
- For projects that add alkalinity the sign needs a condition at the sea surface. It can be tested with $`\Theta`$. It was true in the global runs of section 8. It is not proved for the real ocean.
- The numbers for the chemistry in section 2 and all of section 8 are numerical results.
