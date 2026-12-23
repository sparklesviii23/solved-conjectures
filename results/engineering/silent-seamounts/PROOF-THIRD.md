# Silent seamounts: many tides, steep seabeds on a rotating Earth, and condition (E)

Status: not peer reviewed.

This file continues `PROOF.md` and `PROOF-GENERAL.md`. The numbers of the theorems, lemmas and equations continue. It closes three points that were open there.

| question | answer | where |
|---|---|---|
| Can one seamount be silent for any finite number of tidal frequencies, with all modes exactly zero, with or without rotation? | Yes, if $`N`$ is analytic and increases towards the surface | Theorem 10 |
| Are there steep seabeds that are silent for all tides of one frequency on a rotating Earth? | Yes, with slopes that are larger than the slope of the rays by any factor (constant $`N`$) | Theorem 11 |
| Condition (E) of Theorem N3 was checked only with the computer. Can it be proved? | Yes, for the wide seamounts of Theorems 3 and 7 | Theorem 12 |

Section 4 says what stays open.

## 1. Any finite number of frequencies

**Assumption (A).** $`N`$ is real analytic on $`[-D,0]`$, $`N'>0`$ on $`[-D,0]`$, and $`0\le|f|< \omega_1< \dots< \omega_J< N(-D)`$.

So $`N`$ increases towards the surface, as in most of the real ocean. The increase can be as small as desired. The case $`f=0`$ is included.

**Theorem 10.** Let (A) hold and let $`0< D_0< D`$. There is a profile $`\bar D`$ as in (27), with a flat top at the depth $`D_0`$ and a finite number of flat terraces, with this property: for each $`k\ge2`$ there is $`L_0(k)`$ such that for each $`L\ge L_0(k)`$ there is a function $`\gamma_L\in C_c^k`$ with

* the seabed $`d_L+\gamma_L`$ is silent for every tidal ellipse of each of the frequencies $`\omega_1,\dots,\omega_J`$;
* $`\gamma_L`$ is zero outside a finite number of rings, with a number and a width that do not depend on $`L`$;
* $`\|\gamma_L\|_{C^k}\le C_{k,m}L^{-m}`$ for all $`m`$.

*Idea.* A ripple that removes a wave of one frequency makes waves of the other frequencies. If the other wave has the same wavenumber, this cannot be avoided in one place. But the wavenumbers change with the depth of the floor. For high modes they are proportional to $`1/H_j(d)`$, with $`H_j(d)=\int_{-d}^0c_j\,dz`$. When $`N`$ depends on depth, the functions $`H_j(d)`$ are not proportional. So there is a depth at which a ripple for the frequency $`j`$ is, after the way to the sea floor, very smooth for all other frequencies in comparison with the frequency $`j`$. In a norm with many derivatives the unwanted waves are then small. Each frequency gets its own terrace.

**Notation.** $`j,k`$ are frequencies. $`c_j`$, $`H_j`$, and the wavenumbers $`\kappa_n^j(d)`$, $`n\ge1`$, of the modes over a flat floor of the depth $`d`$. $`\|\cdot\|_m`$ are the norms of section 5, with the wavenumbers of the frequency and of the local flat floor. So $`\|x\|_m`$ is the energy norm of $`\partial_r^mx`$ for a solution $`x`$ of the straight problem on a flat floor.

**Lemma 10 (depths).** There are depths $`D>d_1>d_2>\dots>d_J>D_0`$, numbers $`s_j>0`$ and $`q<1`$ with

```math
s_kH_k(d_j)\le q\,s_jH_j(d_j)\qquad\text{for all }k\neq j .\qquad\mathrm{(38)}
```

*Proof.* Let $`j< k`$. The quotient $`c_j^2/c_k^2`$ is a positive constant times $`(N^2-\omega_j^2)/(N^2-\omega_k^2)`$. It decreases when $`N`$ increases. So $`c_j/c_k`$ increases strictly with the depth. $`H_j(d)=\int_{-d}^0(c_j/c_k)c_k\,dz<(c_j/c_k)(-d)\,H_k(d)`$, so $`(H_j/H_k)'=(c_j(-d)H_k-c_k(-d)H_j)/H_k^2>0`$. Choose $`D>d_1>e_1>d_2>e_2>\dots>e_{J-1}>d_J>D_0`$, $`s_1=1`$, and $`s_{j+1}/s_j=H_j(e_j)/H_{j+1}(e_j)`$. Then $`g_i=s_iH_i/(s_{i+1}H_{i+1})`$ increases with $`d`$ and is 1 at $`e_i`$. For $`k>j`$, $`s_jH_j/(s_kH_k)`$ at $`d_j`$ is the product of $`g_j,\dots,g_{k-1}`$. All are larger than 1, because $`d_j>e_j>\dots>e_{k-1}`$. For $`k< j`$, $`s_kH_k/(s_jH_j)`$ at $`d_j`$ is the product of $`g_k,\dots,g_{j-1}`$. All are smaller than 1, because $`d_j< e_{j-1}< \dots< e_k`$. $`\square`$

**Lemma 11 (different wavenumbers).** For all $`d\in(0,D]`$ except a countable set, all the numbers $`\kappa_n^j(d)`$, $`n\geq1`$, $`1\le j\le J`$, are different.

*Proof.* The eigenvalues $`\kappa_n^j(d)^2`$ of $`-(c_j^{-2}\varphi')'=\kappa^2\varphi`$ with $`\varphi'=0`$ at $`0`$ and $`-d`$ are simple, and with $`z=-dx`$ the coefficients are analytic in $`d`$. So $`\kappa_n^j`$ is analytic on $`(0,D]`$. For the same $`j`$ different $`n`$ give different numbers. Let $`j\neq k`$ and suppose that $`\kappa_n^j=\kappa_m^k`$ on a set with an accumulation point in $`(0,D]`$. Then they are equal on $`(0,D]`$. (If the zeros of $`\kappa_n^j-\kappa_m^k`$ accumulate only at $`0`$, they are countable.) For $`d\to0`$ perturbation theory gives

```math
\kappa_n^j(d)^2d^2=\Big(\frac{n\pi}{c_j(0)}\Big)^2\Big(1+\frac{(N^2)'(0)}{N(0)^2-\omega_j^2}\,d\int_0^12x\sin^2(n\pi x)\,dx+O(d^2)\Big),
```

because the relative change of $`c_j^{-2}`$ at $`z=-dx`$ is $`(N^2)'(0)\,dx/(N(0)^2-\omega_j^2)`$ to first order. The integral is $`\frac12`$ for each $`n`$. The leading terms must be equal, and then the terms with $`d`$ must be equal. This gives $`\omega_j=\omega_k`$, a contradiction. $`\square`$

**The profile.** Choose $`d_*\in(D_0,D)`$, different from all $`d_j`$, such that all wavenumbers over the depth $`d_*`$ are different (Lemma 11). Let $`\bar D`$ be as in (27), with flat terraces at the depths $`d_1,\dots,d_J,d_*`$. On each terrace choose two rings, at $`r\approx\rho L`$ and $`r\approx\rho'L`$, $`\rho< \rho'`$. The two values are on the same terrace. The calculation in the proof of Lemma 8 holds on each flat part that lies behind at least one slope. So for $`f\ne0`$ the matrix of the radial currents

```math
\begin{pmatrix}A_{j+}(\rho)&A_{j+}(\rho')\\A_{j-}(\rho)&A_{j-}(\rho')\end{pmatrix}\quad\text{is invertible on each terrace, for each }j.\qquad\mathrm{(39)}
```

For $`f=0`$ both signs give the same equation and one ring is sufficient. The width of the rings on the terraces $`d_j`$ is $`2H_j(D)+4`$. The width of the rings on the terrace $`d_*`$ is a number $`W_0`$, which is chosen below.

**Lemma 12 (transport of high derivatives).** Let $`M_j`$ be the map from the states at a flat terrace of the depth $`d`$ to the states at the sea floor for the straight problem of the frequency $`j`$ over the seabed $`d_L+\gamma`$. For each number $`M`$ there are $`L_1`$ and $`\delta`$, which depend on $`M`$ and on the number and the widths of the rings, such that for $`L\ge L_1`$, $`\|\gamma\|_{C^\mu}\le\delta`$ and $`0\le m\le M`$

```math
\|M_jx\|_m\le C_0\Big[\frac{H_j(d)}{H_j(D)}\Big]^{m}\|x\|_m+C_m\left(\|x\|_{m-1}+\|\gamma\|_{C^{m+\mu}}\|x\|_0\right).
```

The same holds for $`M_j^{-1}`$ with the inverse quotient. $`C_0`$ does not depend on $`m`$, $`M`$, $`L`$, $`\gamma`$, and $`C_m`$ does not depend on $`M`$, $`L`$, $`\gamma`$. ($`\|\cdot\|_{-1}`$ is defined by the same formula as the other norms.)

*Proof.* Outside the rings let $`Q`$ be a solution of the straight problem and $`Q_m=\partial_r^mQ`$. We write $`\tau,\beta`$ for the frequency $`j`$. $`Q_m`$ satisfies the equation $`\partial_t(\beta\partial_tQ_m)=\beta\,\partial_r^2Q_m`$ and the condition at the surface. The seabed condition is $`\beta(Q_t+\tau'Q_r)=0`$. Apply $`\partial_r+\tau'\partial_t`$ to it, and use the equation. This gives $`Q_{1,t}+2\tau'Q_{1,r}=O(\tau'^2)Q_{1,t}+O(|\tau''|+\tau'^2)Q_r`$. By induction,

```math
Q_{m,t}=-(m+1)\tau'Q_{m,r}+R_m\quad\text{at the seabed}.\qquad\mathrm{(40)}
```

$`R_m`$ has two parts. The part with derivatives of the order $`m+1`$ of $`Q`$ has a coefficient $`O(m^2L^{-2})`$ for $`m\leq L`$. The part with fewer derivatives has a coefficient $`C_mL^{-2}`$. Let $`E_m=\frac12\int_\tau^0\beta(Q_{m,r}^2+Q_{m,t}^2)\,dt`$. Then

```math
E_m'=-\beta Q_{m,r}Q_{m,t}|_\tau-\tfrac12\tau'\beta(Q_{m,r}^2+Q_{m,t}^2)|_\tau=(2m+1)\,\tfrac12\tau'\beta\,Q_{m,r}^2|_\tau+\dots\qquad\mathrm{(41)}
```

The dots are the terms with $`R_m`$ and with $`\tau'^3`$.

*The mean value of the boundary term.* Let $`K=\int_\tau^0\beta\,t\,Q_{m,r}Q_{m,t}\,dt`$. The equation gives

```math
K'=\tfrac12\beta|\tau|(Q_{m,r}^2+Q_{m,t}^2)|_\tau-E_m-\tfrac12\int_\tau^0t\beta'(Q_{m,r}^2-Q_{m,t}^2)\,dt+O(\tau')\,Q_{m,r}^2|_\tau .
```

In the last integral use $`Q_{m,r}^2=(Q_mQ_{m,r})_r-Q_mQ_{m,rr}`$ and integrate by parts in $`t`$. The integral is a derivative with respect to $`r`$ of a term $`O(\|Q_m\|_{L^2}E_m^{1/2})`$, plus a term $`O(\|Q_m\|_{L^2}(E_m^{1/2}+|Q_{m,r}|_\tau|))`$. Here $`\|Q_m\|_{L^2}\leq C E_{m-1}^{1/2}`$ up to the mean value of $`Q`$ for $`m=0`$. So over an interval $`I`$ of the length $`W`$ outside the rings

```math
\int_I\tfrac12\beta|\tau|\,Q_{m,r}^2|_\tau\,dr=\int_IE_m\,dr+O\Big(1+\frac WL\Big)\sup_IE_m+O(W)\sup_I(E_mE_{m-1})^{1/2} .\qquad\mathrm{(42)}
```

Use (41) and (42) on consecutive intervals of the length $`W`$. On one interval $`E_m`$ changes by a factor $`1+O(mW/L)`$. The total length is $`O(L)`$ and $`\tau'=O(1/L)`$. With $`\int\tau'/|\tau|\,dr=-\ln(H_j(D)/H_j(d))`$ one gets for $`m\leq L`$

```math
\ln\frac{E_m(\text{floor})}{E_m(\text{terrace})}=-(2m+1)\ln\frac{H_j(D)}{H_j(d)}+O\Big((m+1)\Big(\frac1W+\frac{(m+1)W}L\Big)\Big)+\dots\qquad\mathrm{(42a)}
```

The dots are the contributions of the terms with $`E_{m-1}`$. As in Gronwall's lemma they give at most $`C_m\sup E_{m-1}^{1/2}\sup E_m^{1/2}`$. The constant does not depend on $`L`$, because each of them has a factor $`\tau'=O(1/L)`$ or $`L^{-2}`$, and the length is $`O(L)`$. In the rings there is a fixed number of bounces on the seabed. The derivative of the bounce map is $`1+O(\|\gamma\|_{C^1})`$, so the part of highest order changes by at most a factor $`(1+C\|\gamma\|_{C^\mu})^{m+1}`$. The other terms are of lower order and tame. For each $`m`$ take $`W=m+1`$, and let $`L_1\geq(M+1)^3`$. Then the error in (42a) is $`O(1)`$ for all $`m\le M`$, with a bound that does not depend on $`m`$ and $`M`$. $`W`$ does not depend on $`M`$, so $`C_m`$ does not depend on $`M`$. Choose $`\delta`$ with $`(1+C\delta)^{M+1}\le2`$. This gives the lemma. $`\square`$

*Remark.* So for a fixed finite number of norms the product of the bounds for $`M_j`$ and for $`M_j^{-1}`$ is at most $`C_0^2`$, uniformly in $`L`$. We do not have such a bound for all $`m`$ with one $`L_1`$. This is the reason why Theorem 10 gives $`C^k`$ and not $`C^\infty`$.

**Proof of Theorem 10.** Let $`\Phi(\gamma)=(w^{j,\sigma})`$ be the wave states behind all topography, for all $`j`$ and for $`\sigma=\pm f/\omega_j`$, where $`\gamma`$ has its support in the rings. As in section 6, $`\Phi`$ is smooth and tame, uniformly in $`L`$. By Lemma 7 for each $`j`$, $`\|\Phi(0)\|_m=O(L^{-m'})`$ for all $`m,m'`$. We use (NM2). So let $`M`$ be given. We construct a right inverse of $`\Phi'(\gamma)`$ with tame estimates in the norms $`m_0\le m\le M`$, for all $`\gamma`$ in a neighbourhood $`\|\gamma\|_{C^{\mu}}\le\delta`$ and all $`L\ge L_1`$. The numbers $`m_0`$ and $`\mu`$ do not depend on $`M`$. The numbers $`\delta`$ and $`L_1`$ and the constants can depend on $`M`$, but not on $`L`$. All norms below have $`m_0\le m\le M`$. We use

```math
|||y|||_m=\max_{j,\sigma}\,(s_jH_j(D))^m\,\|y^{j,\sigma}\|_m .
```

*Step 1: high modes.* For the frequency $`j`$ use the two rings on the terrace $`d_j`$ and the construction of section 6, steps 1 and 2. It works on a flat part of each depth. For a target $`y^{j,\pm}`$ at the sea floor it gives $`h_j=V_jy^j`$, with

```math
\|h_j\|_{H^{m+1}}\leq C_0\|M_j^{-1}y^j\|_m+\text{lower terms}\le C_0^2\Big[\frac{H_j(D)}{H_j(d_j)}\Big]^m\|y^j\|_m+\text{lower terms}.
```

In a ring the seabed is flat up to $`\gamma`$, and $`(1+C\delta)^{M+1}\le2`$. So the constant $`C_0`$ of the part of highest order does not depend on $`m`$ and $`M`$.

"Lower terms" always means $`C_m(\|y\|_{m-1}+\|\gamma\|_{C^{m+\mu}}\|y\|_{m_0})`$. The response of the frequency $`j`$ itself is $`y^j`$, up to an error. By section 6, step 3, it is $`M_j\mathcal AM_j^{-1}y^j`$, where $`\mathcal A`$ is an operator on the states behind the ring with $`\|\mathcal Ax\|_m\le C_0\theta\|x\|_m+`$ lower terms, $`\theta=C_M(L^{-1}+\|\gamma\|_{C^\mu})`$. By Lemma 12, for $`M_j`$ and for $`M_j^{-1}`$, the powers of $`H_j(d_j)/H_j(D)`$ cancel, and the error is at most $`C_0^3\theta\|y^j\|_m`$ plus lower terms. $`\theta`$ is as small as we want, for large $`L_1`$ and small $`\delta`$.

$`M_j`$ belongs to the straight problem. The true field is $`r^{-1/2}`$ times a solution of the straight problem, up to terms $`\frac34r^{-2}`$ in the equation and $`d'(\frac12+\sigma)r^{-1}`$ in the seabed condition. These terms are $`O(L^{-2})`$ on a length $`O(L)`$ and of lower order (`PROOF-GENERAL.md`, proof of Theorem 8, step 4). So they add $`O(L^{-1})`$ times lower terms, and this is the only difference between the two circular tides on the way to the sea floor. The factor $`r^{-1/2}`$ gives a factor $`(r_{\rm ring}/r_{\rm floor})^{1/2}`$ in the response of each ring. It is between two positive constants. It multiplies the columns of (39), so the matrix stays invertible, and it is included in the choice of the ripples in the two rings, also in step 2.
 For $`k\ne j`$ the ripple $`h_j`$ makes in its ring a wave state of the frequency $`k`$ with the norm $`\le C_0\|h_j\|_{H^{m+1}}+`$ lower terms. By Lemma 12 its norm at the sea floor has the additional factor $`C_0[H_k(d_j)/H_k(D)]^m`$. So the cross response $`C_{kj}y^j`$ satisfies

```math
(s_kH_k(D))^m\|C_{kj}y^j\|_m\le C_0''\Big[\frac{s_kH_k(d_j)}{s_jH_j(d_j)}\Big]^m(s_jH_j(D))^m\|y^j\|_m+\dots\le C_0''\,q^m\,|||y|||_m+\text{lower terms}.\qquad\mathrm{(43)}
```

$`C_0''`$ does not depend on $`m`$ and $`M`$. Choose $`m_0`$ such that $`2JC_0''q^{m_0}\le\frac1{16}`$. This inequality is then true for all $`m\ge m_0`$. Also let $`C_0^3\theta\le\frac1{16}`$. So for $`V_0y=\sum_jV_jy^j`$

```math
|||\Phi'(\gamma)V_0y-y|||_m\le\tfrac18|||y|||_m+\text{lower terms}\qquad(m_0\le m\le M).\qquad\mathrm{(44)}
```

*Step 2: low modes.* The lower terms in (44) for $`m=m_0`$ are at most $`C_{m_0}(|||y|||_{m_0-1}+\|\gamma\|_{C^{m_0+\mu}}|||y|||_{m_0})`$. From now on let $`\mu`$ be so large that the neighbourhood $`\|\gamma\|_{C^\mu}\le\delta`$ controls the norm $`C^{m_0+\mu_0}`$, where $`\mu_0`$ is the first value of $`\mu`$. For small $`\delta`$ the second part is then at most $`\frac1{16}|||y|||_{m_0}`$. Let $`\Pi`$ be the projection to the modes $`n< n_0`$ of the sea floor. If $`\Pi y=0`$, then $`\|y\|_{m_0-1}\leq Cn_0^{-1}\|y\|_{m_0}`$. Choose $`n_0`$ such that (44) gives $`|||\Phi'V_0y-y|||_{m_0}\le\frac14|||y|||_{m_0}`$ for these $`y`$.

For $`y=\Pi y`$ use the terrace $`d_*`$. A fixed mode $`n`$ of the straight problem follows the slow change of the depth: the state in the mode $`n`$ on the terrace goes to a state in the mode $`n`$ on the sea floor, with an invertible $`2\times2`$ matrix, bounded with its inverse, up to an error $`O_{n_0}(L^{-1}+\|\gamma\|_{C^{\mu}})`$ in the norm $`\|\cdot\|_{m_0}`$. (For $`\gamma=0`$ this is the expansion of Lemma 7 with the phase $`\int\kappa_n\,dr`$: the first term is $`\kappa_n(d)^{-1/2}\varphi_n(z;d)\,e^{\pm i\int\kappa_n(d)dr}`$. The error of the expansion with a sufficient number of terms is estimated with Lemma 6.) On a flat ring the linear response of the frequency $`k`$ to $`h`$ in the mode $`n'`$ is, by (30), a multiple of $`\int h\,e^{\pm i\kappa_{n'}^kr}dr`$ and of the radial current. Take

```math
h=\chi(r/W_0)\sum_{j}\sum_{n< n_0}\mathrm{Re}\left(b_{jn}e^{i\kappa_n^j(d_*)r}\right)
```

in each of the two rings, with $`\chi\in C_c^\infty`$. All wavenumbers over $`d_*`$ are different, and $`\kappa_{n'}^k\to\infty`$ for $`n'\to\infty`$. So the distances $`|\kappa^j_n-\kappa_{n'}^k|`$ and $`\kappa_n^j+\kappa^k_{n'}`$, $`n< n_0`$, $`(k,n')\ne(j,n)`$, have a positive minimum. The response in the pair $`(k,n')\neq(j,n)`$ is $`O((W_0(1+\kappa_{n'}^k))^{-l})`$ for all $`l`$ relative to the one in $`(j,n)`$. For large $`W_0`$ the response to $`h`$ is, up to small terms in the norm $`|||\cdot|||_{m_0}`$, only in the modes that are wanted. With (39) one can choose the $`b_{jn}`$ in the two rings so that both circular tides get their target. This gives a linear map $`V_1`$ on the low modes with $`|||\Phi'(\gamma)V_1\Pi y-\Pi y|||_{m_0}\le\frac14|||\Pi y|||_{m_0}`$, if first $`W_0`$ and then $`L`$ is large and $`\delta`$ is small. $`V_1\Pi`$ has a finite rank, and $`\|V_1\Pi y\|_{H^m}\le C_m\|y\|_{m_0}`$ for all $`m`$.

*Step 3: all modes.* Put $`V_ay=V_0(1-\Pi)y+V_1\Pi y`$ and $`S=\Phi'(\gamma)V_a-1`$. The modes are orthogonal in the norms, so $`|||Sy|||_{m_0}\le\frac12|||y|||_{m_0}`$. For $`m_0< m\le M`$, (44) and the smoothness of $`V_1\Pi`$ give $`|||Sy|||_m\leq\frac18|||y|||_m+\text{lower terms}`$. By interpolation $`C_m\|y\|_{m-1}\le\frac18\|y\|_m+C_m'\|y\|_{m_0}`$. So the Neumann series converges in each of these norms, and

```math
|||(1+S)^{-1}y|||_m\le2\,|||y|||_m+C_m(1+\|\gamma\|_{C^{m+\mu}})|||y|||_{m_0}.
```

$`V=V_a(1+S)^{-1}`$ is a right inverse of $`\Phi'(\gamma)`$, with tame estimates in the norms $`m_0\le m\le M`$ and with constants that do not depend on $`L`$.

*Step 4: end.* The loss of derivatives $`\mu`$ does not depend on $`M`$. The norms start at $`m_0`$, which is only a shift of the numbering. The numbers are chosen in the order $`q,C_0,m_0,\mu,n_0,W_0`$, then for a given $`k`$ (with $`k\ge\mu`$; for smaller $`k`$ take $`k=\mu`$) the number $`M=M(k,\mu,m_0)`$ of (NM2), then $`\delta`$ and $`L_1`$, then $`L_0(k)`$. The constants in step 1 for $`\gamma=0`$ do not depend on $`W_0`$, because the seabed in the rings is flat then. The wide rings enter only together with $`\|\gamma\|`$, and $`\delta`$ is chosen after $`W_0`$. By Lemma 7, $`\|\Phi(0)\|_M=O(L^{-m'})`$ for all $`m'`$. So (NM2) gives $`\gamma_L`$. The profile and the rings do not depend on $`k`$. The coefficients of $`r`$ behind all topography are near the numbers $`\alpha_\sigma\neq0`$ of Lemma 8. $`\square`$

**Remarks.** (a) *Why more derivatives help.* In Theorem 8 one correction had to control two frequencies in the same place, and the proof compared two moduli. This is not possible for three frequencies. Here a high norm makes the cross responses small, by (43). (b) *Size.* The proof gives no useful size. For the four tides K$`_1`$, N$`_2`$, M$`_2`$, S$`_2`$ with $`N=3\cdot10^{-3}e^{z/2\,\mathrm{km}}\,\mathrm s^{-1}`$ and the depths in `check_third.py`, $`1-q=3.4\cdot10^{-5}`$. So $`m_0`$ is very large. (c) *What is used of (A).* Only (38) and one depth $`d_*`$ with different wavenumbers. (d) *Constant $`N`$* is an exceptional case. There all quotients $`H_j/H_k`$ are constant and (38) is false for each choice of the depths.

## 2. Steep seabeds that are silent for all tides on a rotating Earth

**Theorem 11.** Let $`N`$ be constant, $`0<|F|<1`$, $`S>0`$, $`\epsilon>0`$ and $`k\ge2`$. There is $`R_0`$ such that for each $`R\geq R_0`$ there is an axisymmetric seabed $`\tau(r)`$ of class $`C^k`$ with $`\tau=-H`$ outside the ring $`R-H\le r\le R+C`$ ($`C`$ does not depend on $`R`$), $`|\tau+H|< \epsilon`$ and $`\max|\tau'|>S`$, that is silent for every tide $`a\in\mathbb C^2`$.

So steepness is not an obstacle for the silence for all tides together, also with rotation. The proof is the one of Theorem 3 with two changes. The straight ridge in the limit is a different one, and the label $`\vartheta`$ of the points of the seabed is not monotone.

**2.1 The straight profile.** Use a parameter $`u\in\mathbb R`$ and a number $`U>0`$. Let $`\theta(u)`$ be a smooth function with $`\theta(u+U)=\theta(u)+2H`$. A prime is $`d/du`$ in this section. Let $`\rho(u)`$ be a smooth function with support in $`[0,4U]`$. For $`u\in[0,U]`$ let $`\rho_j(u)=\rho(u+jU)`$, $`j=0,\dots,3`$, and $`\varrho=(\rho_0,\dots,\rho_3)\in\mathbb R^4`$. Put $`\sigma=\theta-2\rho`$ and let the seabed be the curve

```math
x=\tfrac12(\sigma+\sigma^+),\qquad\tau=\tfrac12(\sigma-\sigma^+),\qquad\sigma^+(u)=\sigma(u+U).\qquad\mathrm{(45)}
```

With $`\vartheta=\theta(u)`$ this is (6) with $`h=H`$. In the form (7), $`W[\rho]\,d\vartheta`$ does not depend on the parameter. For $`\rho`$ with support in $`[0,4U]`$ the squares cancel in (7), and

```math
W\,d\vartheta=\Lambda(\varrho,d\varrho),\qquad\Lambda(a,b)=\sum_{j=0}^{2}(a_jb_{j+1}-a_{j+1}b_j).\qquad\mathrm{(46)}
```

**Lemma 13.** For each $`S>0`$ and $`\epsilon>0`$ there are $`\theta`$ and $`\rho`$ as above with these properties:

(i) $`\Lambda(\varrho,\varrho')=0`$ on $`[0,U]`$, and $`\varrho\neq0`$ there. $`\varrho`$ is constant and $`\theta'=1`$ near $`u=0`$ and near $`u=U`$.
(ii) $`\sigma'>0`$ on $`[0,4U]`$, and $`x'>0`$ for $`u\in[-U,4U]`$.
(iii) $`|\tau+H|< \epsilon`$, and $`\max|d\tau/dx|>S`$.

*Proof.* Let

```math
A=(0,1,1,1),\quad C=(1,1,-1,2),\quad B=(1,1,1,0),\quad v=(-1,-2,-1,-2).
```

Direct calculation gives $`\Lambda(A,C)=\Lambda(C,B)=\Lambda(C,v)=0`$. $`\Lambda`$ is bilinear and antisymmetric. So $`\Lambda(\varrho,\varrho')=0`$ along the segment from $`A`$ to $`C`$, along the one from $`C`$ to $`B`$, and along the line $`C+sv`$. Fix the lengths of all intervals of $`u`$ first. Then, for small $`\eta>0`$, let $`\varrho`$ go from $`\eta A`$ to $`\eta C`$, stay at $`\eta C`$ for some time, and then go to $`\eta B`$. Let the speed be zero with all derivatives at the ends of each segment, and let $`\varrho`$ be constant near $`u=0`$ and $`u=U`$. The first two components of the points on the segments are not negative and not both zero, so $`\varrho\ne0`$. The function $`\rho`$ with the parts $`\rho_j`$ is smooth: $`B_j=A_{j+1}`$ for $`j=0,1,2`$, $`A_0=0`$ and $`B_3=0`$. For $`\theta'=1`$ we have $`\sigma'=1-O(\eta)`$.

*The fold.* During the stay at $`\eta C`$ let $`\psi\in C_c^\infty`$, $`0\le\psi\leq1`$, be a function with $`\max\psi=1`$ on a short interval of the length $`w`$. On this interval put

```math
\theta'=1-2\psi,\qquad\varrho'=s'v,\quad s'=(1+1/S)\,\psi .
```

After this interval let $`\theta'=1`$, and let $`\varrho`$ go back to $`\eta C`$ on the same line, with $`|s'|\le\frac18`$. The displacement is $`O(w)`$. For small $`w`$, $`\varrho\ne0`$ stays true. (i) holds. On the fold, $`\sigma_j'=\theta'+2|v_j|s'\ge1-2\psi+2(1+1/S)\psi\geq1`$. On the way back $`\sigma_j'\ge1-4|s'|\ge\frac12`$. For $`x'`$: between two of the four parts $`x'=\frac12(\sigma_j'+\sigma_{j+1}')>0`$. For $`u\in[-U,0]`$, $`x'=\frac12(\theta'+\sigma_0')=\theta'+s'=1-(1-1/S)\psi\ge\min(1,1/S)`$. For $`u\in[3U,4U]`$, $`x'=\frac12(\sigma_3'+\theta')=\theta'+2s'\ge1`$. So (ii) holds. At the point with $`\psi=1`$ and $`u\in[-U,0]`$, $`\tau'=\frac12(\theta'-\sigma_0')=-s'=-(1+1/S)`$ and $`x'=1/S`$. So $`d\tau/dx=-(S+1)`$. The depth differs from $`H`$ by $`|\rho^+-\rho|=O(\eta+w)`$. $`\square`$

The surface points $`\sigma`$ are in order, but the labels $`\theta`$ are not. At the fold the point $`x-|\tau|`$ of the inner steep part goes back while $`x+|\tau|`$ goes forward.

**Lemma 14 (right inverse).** Let $`\theta,\rho`$ be as in Lemma 13, and let $`\delta`$ have its support in $`[0,4U]`$. The derivative of $`\Lambda(\varrho,\varrho')`$ in the direction $`\delta`$ is

```math
\Lambda_1\delta=\sum_{j=0}^3(\mu_j\delta_j'-\mu_j'\delta_j),\qquad\mu=(-\rho_1,\ \rho_0-\rho_2,\ \rho_1-\rho_3,\ \rho_2).
```

There is a bounded linear map $`\mathcal R`$ from $`C^{k-1,1}(\mathbb R/U\mathbb Z)`$ to the functions in $`C^{k,1}(\mathbb R)`$ with support in $`[0,4U]`$, and a bounded functional $`c`$, such that $`\Lambda_1\mathcal Rg=g-c(g)\,\theta'`$. $`\mathcal R\theta'=0`$.

*Proof.* The formula for $`\Lambda_1`$ follows from (46). The function $`\mu(u)=\rho(u-U)-\rho(u+U)`$, $`u\in\mathbb R`$, is smooth, and $`\mu_j(u)=\mu(u+jU)`$. The linear map $`\varrho\mapsto\mu`$ is invertible on $`\mathbb R^4`$, so $`(\mu_0,\dots,\mu_3)\neq0`$. Near $`u=0`$ we have $`\mu=\eta(-1,-1,0,1)`$, and near $`u=U`$, $`\mu=\eta(-1,0,1,1)`$. So there is $`\chi_0\in C_c^\infty((0,4U))`$, $`0\le\chi_0\leq1`$, with $`\Sigma(u)=\sum_j\chi_0(u+jU)\mu_j(u)^4>0`$ on $`[0,U]`$. ($`\chi_0`$ is 1 except near $`0`$ and $`4U`$. Near $`u=0`$ the part $`j=1`$ gives a positive number, near $`u=U`$ the part $`j=2`$.) $`\Sigma`$ is a smooth periodic function. Put $`n=\chi_0\mu^2/\Sigma`$ and

```math
\mathcal Rg=\mu\,y,\qquad y(u)=\int_0^un\,(g-c(g)\theta')\,du',\qquad c(g)=\frac{\int ng}{\int n\theta'} .
```

$`\int n\theta'>0`$ if the fold is short: $`n\ge0`$ is bounded by a number that does not depend on $`w`$, and $`\theta'=1`$ outside a set of the length $`O(w)`$. $`y=0`$ for $`u\le0`$ and for $`u\ge4U`$. $`\Lambda_1(\mu y)=\sum_j\mu_j^2y_j'=\sum_j\chi_{0,j}\mu_j^4\Sigma^{-1}(g-c(g)\theta')=g-c(g)\theta'`$. $`\square`$

**2.2 Proof of Theorem 11.** Follow `PROOF.md`, section 6, with $`h=H`$, with the parameter $`u`$ in the place of $`\vartheta`$, and with these changes. Let $`\rho_0`$ now denote the function $`\rho`$ of Lemma 13.

*Equations.* (10), (11) and (12) do not change. Describe the seabed by $`\sigma(u)`$ and (45), and the fields by $`\rho_s(u)`$. Along the curve, (11) times $`x'`$ is (13), with $`\tau_\vartheta,x_\vartheta`$ replaced by $`\tau',x'`$ and with $`\sigma'\,d\vartheta'`$ in the integrals replaced by $`\sigma'\,du`$. We use (13), (14) as equations for functions of $`u`$. Only at the end we must know that $`\rho_s`$ is a function $`G_s`$ of the surface point $`\sigma`$. Because $`\sigma=\theta`$, $`\rho_s=0`$ for $`u\leq0`$, (15) becomes $`\sigma'+2\rho_s'=\theta'-2\varepsilon\,\mathcal Sb_s`$.

*First circular tide.* Put $`\rho=\rho_0-\kappa\zeta+\delta`$. Here $`\zeta`$ is a fixed smooth function of $`u`$ with $`\zeta=0`$ for $`u\le3U`$ and $`\zeta=\theta-\vartheta_0`$ for $`u\geq4U`$, $`\vartheta_0=\theta(4U)`$. $`\kappa`$ is a number near $`0`$, and $`\delta=\mathcal Rg`$. Define $`\mathrm{St}`$ as in 6.3, and (16), (17) with $`\theta(u)`$ on the right side of (17). The cutoff $`\chi`$ goes from 0 to 1 in an interval $`(4U,4U+u_1)`$ in which $`\theta'=1`$. This is before the next fold. First $`u_1`$ is chosen, and then $`w`$ is small in comparison with the distance from $`4U+u_1`$ to the next fold. All functions are considered on the interval $`[-2U,10U]`$. At $`\varepsilon=0`$, $`\delta=0`$, $`\kappa=0`$ the solution is $`\sigma=\theta-2\rho_0`$. The derivative of (17) with respect to $`\sigma`$ is the multiplication by $`1-2\chi\kappa\lambda=1`$ there. So (17) has a unique solution near it, as before. For $`u\ge4U+u_1`$ the field $`s=+1`$ is static. Hence, as in 6.3, $`\tau'=0`$ for $`u\ge4U+u_1`$. The curve can go to and fro there, but on the flat floor. The depth there is $`H'[\delta,\kappa,\varepsilon]`$ with $`H'[\delta,\kappa,0]=H(1+2\kappa)`$.

*Second circular tide.* (19) and (20) do not change. At $`\varepsilon=0`$, $`e'=2F\,\Omega[\rho]`$ for $`u\ge5U`$, where $`\Omega[\rho]=W[\rho]\,\theta'`$ is the periodic function $`\sum_i(\rho_i+\rho_{i+1})(\rho_{i+1}-\rho_i)'`$. At $`\kappa=0`$ it is $`\Lambda(\varrho,\varrho')`$. For $`\rho_0`$ it is zero.

*The conditions.* Use (22) with $`u`$: $`z=D'`$ on $`[5U,9U]`$, the periodic function $`\mathcal Z`$, $`D(6U)=0`$, $`H'=H`$. The unknowns are $`g\in C^{k-1,1}(\mathbb R/U\mathbb Z)`$ with $`c(g)=0`$, $`c_1`$, $`c_2`$ and $`\kappa`$. At $`\varepsilon=0`$ the first component is $`2F\Omega[\rho_0-\kappa\zeta+\mathcal Rg]-c_2(1+2\kappa)\theta'`$. So $`g=0,\kappa=0,c_2=0`$ and $`c_1=e(6U)`$ is a solution. The derivative there is

```math
\left(2F\,\dot g-\dot c_2\theta'+\dot\kappa\,C_1(u),\quad-\dot c_1+\ell(\dot g,\dot c_2,\dot\kappa),\quad2H\dot\kappa\right),
```

with a fixed function $`C_1`$, because $`\Lambda_1\mathcal R\dot g=\dot g-c(\dot g)\theta'=\dot g`$. It is an isomorphism onto $`C^{k-1,1}(\mathbb R/U\mathbb Z)\times\mathbb R^2`$. The third component gives $`\dot\kappa`$. The space of periodic functions is the direct sum of the kernel of $`c`$ and the multiples of $`\theta'`$, because $`c(\theta')=1`$. So the first component gives $`\dot g`$ (here $`F\ne0`$ is used) and $`\dot c_2`$. The second gives $`\dot c_1`$. By the implicit function theorem there is a solution for $`0\leq\varepsilon\le\varepsilon_1`$, and $`g,\kappa\to0`$ for $`\varepsilon\to0`$.

*Silence.* Section 6.6 applies with one small change. As there, $`|z(u+U)-z(u)|\le C\varepsilon^2\sup|z|`$. The interval $`[5U,9U]`$ contains four periods. With $`\sum_i\chi_1(u+iU)=1`$, $`\mathcal Z=0`$ gives $`z(u)=\sum_i\chi_1(u+iU)\,(z(u)-z(u+iU))`$, and each difference is a sum of at most three differences of neighbours. So $`\sup|z|\leq C\varepsilon^2\sup|z|`$, and $`z=0`$ for small $`\varepsilon`$. A static field is a function of $`\sigma`$, and the integral $`\int K\,\mathrm{St}(\sigma)\,\sigma'du`$ depends only on the end points. So the static fields solve (13) on the flat floor also where $`\sigma`$ is not monotone. Hence $`D=0`$ on $`[5U,9U]`$, and $`\rho_-`$ is static there.

*The fields are functions of the surface point.* For $`u\le0`$, $`\rho_\pm=0`$. On $`[0,4U+u_1]`$, $`\sigma'>0`$ for small $`\varepsilon`$, because this is true for $`\varepsilon=0`$, and $`\sigma\to\theta-2\rho_0`$ in $`C^{k,1}`$. For $`u\ge4U+u_1`$, $`\rho_+=\mathrm{St}(\sigma)`$. For $`\rho_-=\rho_++\varepsilon e`$ we must show that $`e`$ is a static function of $`\sigma`$ on $`[4U+u_1,5U]`$ too. For $`u\ge4U+u_1`$ the floor is flat, so (13) for the difference of $`\rho_-`$ and a static field holds there as in 6.6. This connects $`u`$ and $`u+U`$ for $`u\in[4U+u_1,5U]`$: $`D'(u)=D'(u+U)+O(\varepsilon^2)\sup_{[u,u+U]}|D|`$. With $`D=0`$ on $`[5U,9U]`$ and Gronwall's lemma from $`u=5U`$ to smaller $`u`$, $`D=0`$. So $`\rho_-`$ is a static function of $`\sigma`$ for $`u\ge4U+u_1`$. Different $`u`$ with the same $`\sigma`$ then give the same value. A point with $`u\ge4U+u_1`$ and a point with $`u<4U+u_1`$ do not have the same $`\sigma`$ except near $`u=4U+u_1`$, where $`\sigma'>0`$, if the fold does not go back so far; this is true for small $`w`$. In the same way for $`u\le0`$. So $`\rho_\pm=G_\pm(\sigma)`$ with functions $`G_\pm\in C^{k,1}`$, and (12) defines $`v_\pm`$ in the whole fluid as classical solutions of (10). The seabed condition (11) holds because (13) holds and $`x'>0`$ on $`[-U,4U]`$.

*End.* As in 6.7. Now $`\kappa\to0`$, so $`c_1^s\to1`$ and it is not zero. $`P_\pm=r`$ for $`r\le R-H`$. The slope of the seabed tends to the one in Lemma 13 uniformly, so it is larger than $`S`$ for large $`R`$. $`\square`$

*Remark.* The solutions here are classical, but over a steep seabed we do not know that the radiating solution is unique. By Lemma 1 every solution of finite energy with outgoing waves has no internal tide.

## 3. Condition (E)

Theorem N3 (b) in `nonlinear/NONLINEAR.md` gives the waves of the double frequency under the condition

> (E) the problem at the frequency $`2\omega`$ without sources has no solution that is equal to a non-zero multiple of $`r^{-|m|}e^{im\theta}`$ for $`r\ge r_1`$ ($`m=\pm2`$).

**Theorem 12.** Let $`N`$ be constant and $`2\omega< N`$. (E) holds for the seamounts of Theorem 7 for all large $`L`$, and for the seamounts of Theorem 3 (with $`k\geq3`$ and $`F,H,h`$, $`\zeta`$ fixed) for all large $`R`$. So for these seamounts the problem at $`2\omega`$ has exactly one radiating solution for each tide (up to a constant pressure for $`m=0`$).

**Lemma 15.** Let the seabed be as in Theorem N3 (b). Let $`Q`$ be the solution without sources that is equal to $`r^{|m|}`$ over the flat top. For $`r\geq r_1`$ its mode-0 part is $`\alpha r^{|m|}+\alpha'r^{-|m|}`$. If $`\alpha\neq0`$, then (E) holds.

*Proof.* Let $`P`$ be a solution without sources and equal to $`\gamma r^{-|m|}`$ for $`r\ge r_1`$. The coefficients of (6) are real. As in step 3 of the proof of Theorem N3, $`\int_\tau^0r(Pa_Q-a_PQ)\,dt=\int_\tau^0r(PQ_r-P_rQ)\,dt`$ does not depend on $`r`$. $`P`$ and $`Q`$ are regular at the axis, so it is zero. For $`r\geq r_1`$, $`P`$ does not depend on $`t`$, so only the mode-0 part of $`Q`$ gives a contribution, and the value is $`2|m|H\alpha\gamma`$. So $`\gamma=0`$. $`\square`$

**Proof of Theorem 12.** It remains to show $`\alpha\neq0`$. Let $`F_2=f/2\omega`$, so $`|F_2|<1`$.

*Seamounts of Theorem 7.* Lemmas 6 and 7 and their proofs hold for the angular number $`m`$ and the frequency $`2\omega`$ too. The leading term of $`Q`$ is $`L^{|m|}A(\rho)`$, where $`A`$ solves the barotropic equation

```math
\frac1\rho(\rho\bar DA')'-\frac{m^2\bar DA}{\rho^2}-mF_2\frac{\bar D'A}\rho=0,\qquad A=\rho^{|m|}\ (\rho\leq\rho_0).
```

Let $`x=\ln\rho`$, $`g=A_x/A`$ and $`\delta=\bar D_x/\bar D\geq0`$. Then

```math
g_x=m^2-g^2-\delta\,(g-mF_2),\qquad g=|m|\text{ on the flat top}.
```

At $`g=|m|`$ the right side is $`-\delta(|m|-mF_2)\le0`$. At $`g=-|m|`$ it is $`\delta(|m|+mF_2)\ge0`$. So $`-|m|\leq g\le|m|`$. The value $`-|m|`$ is not reached, because $`h=g+|m|`$ satisfies $`h_x\geq-Ch`$ with a constant $`C`$, and $`h>0`$ at the start. Hence $`A>0`$, and $`\alpha`$ is, up to a positive factor, $`A\,(1+g/|m|)/2>0`$. The correction $`\gamma_L`$ is $`O(L^{-m'})`$ for all $`m'`$. So $`\alpha\ne0`$ for large $`L`$.

*Seamounts of Theorem 3.* The flank has a bounded width and $`r=R+x`$. Let $`\tilde Q=R^{-|m|}Q`$. Over the flank, $`\tilde Q=1+O(1/R)`$ and $`a=O(1/R)`$ in the norm of $`H^1\times L^2`$, by the evolution in step 2 of Theorem N3. The bounds are uniform, because the seabeds converge in $`C^{k,1}`$ for $`R\to\infty`$. Over the flat top at the flank $`a=(|m|-mF_2)/R+O(R^{-2})`$. From (6) and the seabed condition, $`\frac{d}{dr}\int_\tau^0a\,dt=O(R^{-2})`$. So behind the flank the mean value of $`a`$ over the depth is $`\frac hH(|m|-mF_2)/R+O(R^{-2})`$. With $`\partial_r\tilde Q=a+mF_2\tilde Q/r`$ for the mode-0 part $`\tilde Q_0`$,

```math
1+\frac{R\,\partial_r\tilde Q_0}{|m|\,\tilde Q_0}\to1+\frac{mF_2}{|m|}+\frac hH\Big(1-\frac{mF_2}{|m|}\Big)>0 .
```

The left side is $`2\alpha r^{|m|}`$ divided by the mode-0 part of $`Q`$, in the limit. So $`\alpha\neq0`$ for large $`R`$. $`\square`$

## 4. What stays open

1. **Constant $`N`$.** All modes zero for three or more frequencies, and for two frequencies without rotation. For constant $`N`$ the wavenumbers of all frequencies depend on the depth in the same way, and the proof of Theorem 10 fails.
2. **The smallest radius** for all tides on a rotating Earth, and explicit radii below $`7H`$ and $`11H`$. Theorems 10 and 11 need large radii and give no numbers.
3. **Convergence of the nonlinear expansion.**
4. Steep seabeds for all tides with rotation when $`N`$ changes with depth.
5. Condition (E) for seamounts that are not wide.
6. A seabed in $`C^\infty`$ in Theorem 10. The theorem gives $`C^k`$ for each $`k`$, for $`L\ge L_0(k)`$. The same is open in Theorem 7 when $`N`$ changes with depth.
7. The rigid surface and the constant Coriolis parameter are assumptions of the model. They are not touched here.

## 5. Checks

The checks are not a part of the proofs.

| program | what it tests |
|---|---|
| `check_third.py` | Lemmas 10, 11 and 13; for Theorem 11 the order $`R^{-2}`$ of the wave of the second circular tide, and a control with $`W\ne0`$ that gives $`R^{-1}`$ (the test uses the equations (13), so it is not independent of the proof); the bounds of $`g`$ in Theorem 12 |
| `check_three_tides.py` | one computed seabed for K$`_1`$, M$`_2`$ and S$`_2`$ |

There is no test of Theorem 10 itself, because its seamounts are too wide.

**One seabed for K$`_1`$, M$`_2`$ and S$`_2`$.** $`f=5\cdot10^{-5}\,\mathrm s^{-1}`$ (latitude 20°), $`N=3\cdot10^{-3}e^{z/2\,\mathrm{km}}\,\mathrm s^{-1}`$, depth of the sea floor 4.5 km, depth of the flat top 1.5 km, radius of the flat top 20 km, radius of the foot 600 km, largest slope 0.012. Newton's method makes the first 9 modes zero for the three frequencies and both circular tides. The ordinary flank is a smooth step with the same height and width. The numbers are the power in the modes 1 to 20, silent / ordinary, for $`s=+1`$ and $`s=-1`$.

| tide | ratio | ordinary power (unit tide) |
|---|---|---|
| K$`_1`$ | $`2.6\cdot10^{-7}`$, $`2.5\cdot10^{-7}`$ | $`2.7\cdot10^{-1}`$, $`1.1\cdot10^{1}`$ |
| M$`_2`$ | $`7.4\cdot10^{-7}`$, $`6.9\cdot10^{-7}`$ | $`2.6\cdot10^{-4}`$, $`1.4\cdot10^{-3}`$ |
| S$`_2`$ | $`2.3\cdot10^{-4}`$, $`5.4\cdot10^{-4}`$ | $`6.0\cdot10^{-7}`$, $`1.2\cdot10^{-6}`$ |

In the 9 cancelled modes the ratio is below $`2\cdot10^{-10}`$. For S$`_2`$ the ordinary flank of this width is already almost silent, so the gain is smaller. Two grids (45 and 57 nodes) agree. The second solver of the folder is only for constant $`N`$, so there is no check with a second method. Two designs with a foot radius of 500 km (5 and 9 cancelled modes) were not good: the modes that were not cancelled had 2 % to 140 % of the ordinary power. The seamount is not wide enough for Theorem 10, and only a finite number of modes was cancelled.

## References

The references in `PROOF-GENERAL.md`, section "References".
