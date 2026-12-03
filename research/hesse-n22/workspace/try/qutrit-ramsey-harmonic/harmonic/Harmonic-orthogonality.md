# Harmonic analysis on the orthogonality graph of CP²

**Verdict.** The harmonic route gives exact spectra and one fully proved universal bound with no dependence on the number of labels, \(v=3/10\). It cannot reach \(3/4\) in any form that this note could make provable. Haar averaging, and every basis measure with uniform one-point marginals, is capped at \(2/3\) on isotropic Hesse (proved). Reweighting Haar by a polynomial density of flag degree at most 3 is capped below \(3/4\) on Hesse (float, \(0.7345\)). Explicit sum-of-squares densities up to flag degree 12 reach only \(0.699\) on Hesse (float), and coherent densities centred on the optimal basis need flag degree about 78. Set-measure (double-cap) arguments are capped at \(0.6274\) on Hesse (proved). The archived unrestricted bound \(177/250\) is not improved.

Status labels used below: **proved** (argument in this note, arithmetic replayed in exact rationals by `verify_harmonic.py`), **exact-checked** (identity verified in exact rationals for the stated range), **float** (floating-point quadrature, Monte Carlo or local optimisation only).

## Conventions

Dimension 3, \(t=(1-v)/3\). A contact tuple has unit rays \(\psi_a\), projectors \(P_a\), weights \(c_a>0\) with \(\sum_a c_aP_a=I\), and costs \(A_a\succeq0\), \(A_a\psi_a=0\), \(s_a=\operatorname{tr}A_a\). Put

\[
\varphi_a(u)=t\,s_a-\langle u,A_au\rangle,\qquad \varphi=\max_a\varphi_a .
\]

This agrees with the archive: with \(W_i=I-A_i+t\operatorname{tr}(A_i)I\) from `global-door/Global-strategy.md`, a basis with labels scores \(3+\sum_r\varphi_{i_r}(u_r)\) against the contact value 3, so the selection assertion at \(v\) is \(\max_U\sum_i\varphi(u_i)\ge0\). No disagreement with the archive was found. Isotropic Hesse is \(A_a=(I-P_a)/2\), \(c_a=1/3\); there \(\sum_i\varphi(u_i)=\tfrac12\bigl(\sum_i g(u_i)-(1+2v)\bigr)\) with \(g=\max_a x_a\), \(x_a(u)=|\langle u,\psi_a\rangle|^2\). The "m = 63/100 tuple" is rebuilt as vectors in `common.py` from `qutrit-moment-profile/moments/shared_tuple.py`; tightness and \(A_a\psi_a=0\) are asserted numerically.

All measures on CP² are the invariant probability measure. For a fixed ray \(e\), \(x=|\langle u,e\rangle|^2\) has density \(2(1-x)\) on \([0,1]\), so the cap \(\{x\ge r\}\) has measure \((1-r)^2\).

## 1. Exact spectra

Write \(p_k(x)=P_k^{(1,0)}(2x-1)=\sum_s\binom{k+1}{k-s}\binom ks(x-1)^sx^{k-s}\). The space \(H_k\) of degree-\(k\) harmonics (the irreducible \((k,0,-k)\)) has dimension \((k+1)^3\) and zonal function \(p_k(x_e)\). The orthogonality averaging operator is

\[
(Tf)(u)=\text{average of }f\text{ over the projective line }\mathbb{CP}^1(u^\perp).
\]

**Theorem 1 (proved; identity exact-checked for \(k\le12\)).** \(T=\lambda_k\) on \(H_k\) with

\[
\lambda_k=\frac{p_k(0)}{p_k(1)}=\frac{(-1)^k}{k+1}:\qquad 1,\ -\tfrac12,\ \tfrac13,\ -\tfrac14,\ \tfrac15,\ -\tfrac16,\ \tfrac17,\dots
\]

*Proof.* \(T\) commutes with U(3) and \(L^2(\mathbb{CP}^2)\) is multiplicity-free, so \(T\) is a scalar on \(H_k\). Evaluate on the zonal function at its pole: \((Tp_k(x_e))(e)=p_k(0)\), while \(p_k(1)=k+1\) and \(p_k(0)=(-1)^k\). Independent check: if \(w\) is uniform on \(\mathbb{CP}^1(u^\perp)\) then \(|\langle w,e\rangle|^2=(1-x)y\) with \(y\) uniform on \([0,1]\) (project \(e\) to the plane; overlaps on CP¹ are uniform). The verifier confirms the polynomial identity \(\int_0^1p_k((1-x)y)\,dy=\lambda_kp_k(x)\), together with \(p_k(1)=k+1\), \(p_k(0)=(-1)^k\), orthogonality and \(\int p_k^2\,2(1-x)dx=1/(k+1)\), in exact rationals for \(k\le12\). ∎

Consequences, all for Haar-distributed orthonormal bases \((u_1,u_2,u_3)\) and real \(f,g\) with harmonic components \(f_k,g_k\):

* One point: \(\mathbb E f(u_i)=f_0\), so \(\mathbb E\sum_if(u_i)=3f_0\).
* Two points: \((u_1,u_2)\) is a Haar ray followed by a uniform ray in its orthogonal line, hence \(\mathbb E f(u_1)g(u_2)=\langle f,Tg\rangle=\sum_k\lambda_k\langle f_k,g_k\rangle\).
* Basis sums: with \(F=\sum_if(u_i)\), \(\mathbb E F^2=3\sum_k(1+2\lambda_k)\|f_k\|^2\). The multipliers \(1+2\lambda_k\) are \(3,0,\tfrac53,\tfrac12,\tfrac75,\tfrac23,\dots\). The zero at \(k=1\) is the identity \(\sum_i\langle u_i,Xu_i\rangle=\operatorname{tr}X\): **degree-1 harmonics sum to zero on every basis.**
* Three points: \(u_3\) is the antipode of \(u_2\) on the Bloch sphere of \(u_1^\perp\). Hence \(\mathbb E f(u_1)g(u_2)h(u_3)=\int f(u)\,B_u(g,h)\,du\), where \(B_u(g,h)=\int_{S^2}g(n)h(-n)\,dn=\sum_l(-1)^l\langle g|_l,h|_l\rangle\) is the antipodally twisted pairing of the restrictions to \(\mathbb{CP}^1(u^\perp)\), expanded in spherical harmonics of degree \(l\). Taking \(h\equiv1\) keeps only \(l=0\) and returns the two-point formula. No single multiplier sequence governs the three-point term.
* Zonal case (exact-checked): for a fixed pole, \((x_1,x_2,x_3)\) is uniform on the simplex, \(\mathbb E x_1^ax_2^bx_3^c=2\,a!\,b!\,c!/(a+b+c+2)!\). This reproduces \(\mathbb E p_j(x_1)p_k(x_2)=\delta_{jk}\lambda_k/(k+1)\) and gives triple coefficients \(\mathbb E p_jp_kp_l\): \((1,1,1)=\tfrac15\), \((1,1,2)=\tfrac1{20}\), \((1,2,2)=-\tfrac{32}{315}\), \((1,2,3)=-\tfrac1{56}\), \((1,3,3)=\tfrac5{84}\), \((2,2,2)=\tfrac{17}{315}\), \((2,2,3)=\tfrac8{189}\), \((2,3,3)=-\tfrac5{112}\), \((3,3,3)=\tfrac2{231}\).

Structural remark. For a probability measure \(\mu\) on bases let \(\nu_\mu\) be the sum of its three one-point marginals. Then \(\max_U\sum_i\varphi(u_i)=\sup_\mu\int\varphi\,d\nu_\mu\). The degree-1 condition on \(\nu_\mu\) is exactly tightness \(\int P_u\,d\nu=I\); relaxing to all tight measures returns the POVM value (take the contact frame itself). Projective simulability is therefore encoded only in the higher constraints: the conditional law of \(u_2\) given \(u_1\) must be antipodally paired on the Bloch sphere of \(u_1^\perp\).

## 2. What averaging arguments can certify

### 2a. A proved universal bound: \(v=3/10\)

**Theorem 2 (proved; no dependence on the number of labels).** For every contact tuple, \(\int\varphi\,du\ge0\) at \(v=3/10\). Hence a Haar-random basis has \(\mathbb E\sum_i\varphi(u_i)\ge0\) and some basis passes.

*Proof.* Put \(h(u)=\sum_bc_bx_b(u)^2\) and \(q_a(u)=c_ax_a(u)\,(1+x_a(u)-h(u))\). Tightness gives \(\sum_ac_ax_a=1\), so \(\sum_aq_a=1+h-h=1\). Since \(x_b\le1\), \(h\le\sum_bc_bx_b=1\), so \(q_a\ge0\). Therefore \(\varphi\ge\sum_aq_a\varphi_a\) pointwise. With \(y_a=\langle u,A_au\rangle\), \(x=x_{ab}=\operatorname{tr}P_aP_b\), \(p=p_{ab}=\langle\psi_b,A_a\psi_b\rangle\), the Haar moments are

\[
\mathbb Ex_a=\tfrac13,\quad \mathbb Ex_a^2=\tfrac16,\quad \mathbb Ex_ay_a=\tfrac{s_a}{12},\quad \mathbb Ex_a^2y_a=\tfrac{s_a}{30},\quad
\mathbb Ex_ax_b^2=\tfrac{2+4x}{60},\quad \mathbb Ex_ax_b^2y_a=\tfrac{2s_a+4xs_a+4p+4xp}{360}.
\]

Summing over \(b\) with \(\sum_bc_b=3\), \(\sum_bc_bx_{ab}=1\), \(\sum_bc_bp_{ab}=s_a\) gives \(\sum_bc_b\mathbb Ex_ax_b^2=\tfrac16\) and

\[
\int\sum_aq_a\varphi_a=\sum_ac_a\Bigl[s_a\Bigl(\tfrac t3-\tfrac1{12}+\tfrac1{180}\Bigr)+\tfrac1{90}\sum_bc_bx_{ab}p_{ab}\Bigr].
\]

The last sum is nonnegative, and the bracket coefficient vanishes at \(t=7/30\), i.e. \(v=1-3t=3/10\). ∎

The verifier evaluates every moment by exact Haar integration (monomial formula on the unit sphere of \(\mathbb C^3\), Gaussian rationals) on a six-label rational tuple with generic complex costs, and asserts the displayed closed form as an exact equality at three values of \(t\).

Remarks. The square law \(q_a=c_ax_a\) gives \(v=1/4\). Replacing \(x_a^2\) by \(x_a^k\) in the tilt changes the gain \(1/180\) to \(2(k-1)/((k+1)(k+2)(k+3)(k+4))\), which is maximal at \(k=2\) (exact-checked for \(k<200\)); the tilt strength cannot exceed 1 because \(h\) reaches 1 on basis frames. On 2-designs the dropped term equals \(s_a/4\) and the same weights give \(13/40\). This theorem is far below the archived \(177/250\); it is recorded only as the best zero-\(n\)-dependence statement this route proves.

### 2b. Haar and marginal-uniform measures are dead (proved cap)

**Theorem 3 (proved).** Let a tuple have \(n\) labels with isotropic equal-trace costs \(A_a=(I-P_a)/2\). For any probability measure on orthonormal bases whose three one-point marginals are uniform, and any labelling rule, the certified visibility is at most \(1-1/\sqrt n\). For Hesse this is \(2/3<3/4\).

*Proof.* The expected score is \(\tfrac12(3\int g-(1+2v))\) with \(g=\max_ax_a\). Split CP² into the cells \(V_a\) where label \(a\) attains the maximum, of measures \(\mu_a\), \(\sum\mu_a=1\). By the bathtub principle \(\int_{V_a}x_a\le F(\mu_a)\), where \(F(\mu)=\int_r^1x\,2(1-x)dx=\mu-\tfrac23\mu^{3/2}\) is the integral over the cap of measure \(\mu=(1-r)^2\). \(F\) is concave, so \(\int g\le nF(1/n)=1-\tfrac23n^{-1/2}\). For \(n=9\): \(\int g\le7/9\), \(v\le2/3\). ∎

Float values (4·10⁶ Haar samples; quadrature agrees to 3·10⁻⁴): \(\int g=0.77213\pm0.00004\) on Hesse, so the Haar hard-max threshold is **0.6582**. On the m = 63/100 tuple the Haar hard-max threshold is **0.6567**, while its true projective threshold is about 0.838 (local optimisation). This is the limit of every Haar-basis labelling rule, including all the power laws with a Haar basis. **Corollary 3′ (proved).** On the three-label orthonormal-basis frame with isotropic costs the Haar hard-max threshold is exactly \(5/12\): the overlaps are uniform on the simplex, \(\mathbb E\max_jr_j=11/18\), and \(v=1-\tfrac32(1-\tfrac{11}{18})\). That tuple is trivially simulable at \(v=1\). So the worst-case visibility certified by Haar averaging with any labelling rule lies in \([3/10,\,5/12]\): **no Haar-basis argument can prove a universal bound above \(5/12\).** A crude adversarial search over small frames with general costs (`haar_search.py`, float) found nothing lower (0.417 at three labels, 0.423 at four, 0.427 at six; `haar_search.log`), so \(5/12\) may be the exact Haar worst case, but this is not proved.

### 2c. Reweighting Haar by a low-degree polynomial density

Call a function on bases a flag polynomial of degree \(\le D\) if it is a polynomial of degree \(\le D\) in the entries of the three projectors \(u_iu_i^*\).

**Proposition 4 (proved).** Let \(\mu=w\,d\mathrm{Haar}\) with \(w\ge0\) a flag polynomial of degree \(\le D\). Then for every tuple and every labelling rule

\[
\mathbb E_\mu\sum_i\varphi_{\text{labels}}(u_i)\le\mathbb E_\mu\sum_i\varphi(u_i)=\mathbb E_\mu\sum_i\varphi_{\le D}(u_i)\le\max_U\sum_i\varphi_{\le D}(u_i),
\]

where \(\varphi_{\le D}=\sum_{k\le D}\varphi_k\) is the harmonic truncation on CP². For \(D=1\) the right side is \(3\varphi_0\), the Haar value, for every tuple.

*Proof.* Flag polynomials of degree \(\le D\) are the torus-invariant polynomials of bidegree \((D,D)\) in \((U,\bar U)\). By Peter–Weyl they are the full isotypic components of the irreducibles \(\lambda\) occurring in \(V^{\otimes D}\otimes V^{*\otimes D}\). The pull-back of \(H_k\) lies in the isotypic component of \((k,0,-k)\), which occurs if and only if \(k\le D\). So the \(L^2\) projection of \(f(u_i)\) onto degree \(\le D\) is \(f_{\le D}(u_i)\), and \(\int w\,f(u_i)=\int w\,f_{\le D}(u_i)\). The case \(D=1\) uses \(\sum_i\varphi_1(u_i)=0\). ∎

The truncations were computed by a Berezin–Toeplitz inversion on \(\mathrm{Sym}^D\mathbb C^3\) (`common.py`; Berezin eigenvalues \(D!(D+2)!/((D-k)!(D+k+2)!)\) reproduced to 10⁻⁸) and maximised over U(3) by multistart BFGS. All numbers in this subsection are **float**; quadrature changes move them by about 4·10⁻⁴, and a missed global maximum would make a cap too small.

| \(D\) | Hesse cap \(v_D\) | m = 63/100 cap (zero of \(\max_U\sum\varphi_{\le D}\)) |
|---:|---:|---:|
| 0, 1 | 0.6582 (Haar) | 0.657 (Haar) |
| 2 | 0.6582 (Haar) | 0.692 |
| 3 | 0.7345 | 0.789 |
| 4 | 0.7614 | 0.854 |
| 5 | 0.7649 | 0.86 |
| 6 | 0.8313 | above true threshold |
| 7 | 0.8352 | above true threshold |
| 8 | 0.8187 | above true threshold |
| 10 | 0.7938 | not run |
| true | 0.7931 | 0.838 |

On Hesse the components \(g_1,g_2\) vanish (float: squared norms below 2·10⁻⁸ against 6.7·10⁻³ for \(g_3\)). This is expected: \(g\) is invariant under the qutrit Clifford group, which is a unitary 2-design, so it has no invariants in \(H_1\oplus H_2\). Consequently **degree \(\le2\) reweighting gives exactly the Haar value on Hesse, and degree \(\le3\) is dead for \(3/4\) on Hesse** (cap 0.7345). On the m = 63/100 tuple degree \(\le2\) is dead (cap 0.692). For \(D\ge4\) the caps exceed \(3/4\) (and from \(D=6\) exceed the true optimum), so this necessary test stops excluding; the caps are not attained because \(w\ge0\) is ignored.

Achievable values (float, lower bounds for the class). `sos_lower.py` optimises sum-of-squares densities \(w=|\langle\Psi,u_1^{\otimes m_1}\otimes u_2^{\otimes m_2}\otimes u_3^{\otimes m_3}\rangle|^2\) of flag degree \(m_1+m_2+m_3\) by a generalised eigenproblem on one Haar sample and evaluates on an independent sample.

| multidegree | flag degree | Hesse threshold | m = 63/100: \(\mathbb E\sum\varphi\) at \(v=3/4\) |
|---|---:|---:|---:|
| (1,1,0) | 2 | 0.6583 | −0.086 |
| (1,1,1) | 3 | 0.6663 | −0.072 |
| (2,1,1) | 4 | 0.6665 | −0.071 |
| (2,2,2) | 6 | 0.6821 | −0.055 |
| (4,4,0) | 8 | 0.6797 | −0.061 |
| (5,5,0) | 10 | 0.6871 | −0.054 |
| (6,6,0) | 12 | 0.6985 | −0.044 |

`coherent.py` evaluates \(w_m=\prod_i|\langle u_i,b_i\rangle|^{2m}\) (flag degree \(3m\)) centred on a best basis \(b\) by Metropolis sampling. On Hesse the threshold is 0.6965 at \(m=8\), 0.7393 at \(m=20\), 0.7471 at \(m=24\), 0.7577 at \(m=32\), 0.7809 at \(m=96\); it crosses \(3/4\) near \(m=26\), flag degree about 78. On the m = 63/100 tuple \(\mathbb E\sum\varphi\) at \(v=3/4\) is −0.032 at \(m=8\) and +0.009 at \(m=16\); the crossing is near flag degree 40.

Reading. A polynomial reweighting reaches \(3/4\) on Hesse only at a degree between 4 (cap) and about 78 (coherent construction), with the tested sum-of-squares classes still at 0.70 at degree 12. Weights of that degree are concentrated on a neighbourhood of an optimal basis and must be chosen from the tuple; no closed-form evaluation with the hard maximum is available, and replacing the maximum by polynomial label weights returns the archived power laws (\(<0.665\) for \(k\le8\)). A Delsarte-type certificate "one low-degree positive kernel or measure works for all tuples" does not exist at degree \(\le3\).

## 3. Double-cap and orthogonal-neighbourhood bounds

Exact constants for the orthogonality graph (all proved, arithmetic in the verifier):

* Independent sets (no two orthogonal rays). Hoffman's ratio bound with \(\lambda_{\min}=\lambda_1=-\tfrac12\) gives measure \(\le\frac{-\lambda_{\min}}{1-\lambda_{\min}}=\tfrac13\). The open cap \(\{x_e>\tfrac12\}\) is independent with measure \(\tfrac14\). The gap between \(\tfrac14\) and \(\tfrac13\) is the CP² double-cap question; it is not needed below.
* Basis-free sets. \(\{x_e<\tfrac13\}\) contains no orthonormal basis (the three overlaps with \(e\) sum to 1) and has measure \(\tfrac59\). The union bound shows every set of measure \(>\tfrac23\) contains a basis. So the sharp constant lies in \([\tfrac59,\tfrac23]\). Two-point (Funk) information cannot improve \(\tfrac23\) by itself: basis-freeness constrains only triples.

**Obstruction (proved).** Any argument of the form "\(\{\varphi\ge0\}\) (or any superlevel set) has measure above a universal constant, hence contains a basis" needs a constant \(\ge\tfrac59\). On isotropic Hesse \(\{\varphi\ge0\}\) is the union of nine caps \(\{x_a\ge1-2t\}\), of measure at most \(9(2t)^2=4(1-v)^2\). This exceeds \(\tfrac59\) only for \(v<1-\sqrt5/6<0.6274\). At \(v=3/4\) the nine caps \(\{x_a\ge5/6\}\) are disjoint (two Hesse rays admit \(\min(x_a,x_b)\le3/4\)) with total measure exactly \(\tfrac14\), yet they do contain a basis since the true threshold is 0.7931. The set of good rays is small and the winning bases are special; measure alone cannot find them.

**Universal bound from covering: \(v=0\).** Tightness gives \(\max_ax_a(u)\ge\tfrac13\) for every \(u\), sharp on a basis frame at the flat vector. With isotropic costs \(\varphi\ge0\) needs \(x_a\ge1-2t\ge\tfrac13\), so pointwise covering certifies only \(t=\tfrac13\), \(v=0\); with rank-one costs it certifies nothing. On the basis frame with cyclic rank-one costs \(\{\varphi\ge0\}=\{\min_jr_j\le t\}\) has measure \(1-(1-3t)^2\), which exceeds \(\tfrac59\) only for \(v\le\tfrac23\) and exceeds the provable \(\tfrac23\) only for \(v<0.578\). No positive universal \(v\) with zero \(n\)-dependence was obtained from set-measure arguments. The best universal statement of the whole route is Theorem 2, \(v=3/10\).

## Why the route stops

1. Uniform one-point marginals cost a factor: on Hesse the nine Voronoi cells have measure \(\tfrac19\) each and the average best overlap is 0.772, against 0.862 needed per column at the true threshold and 0.833 at \(3/4\).
2. Degree-1 information is the POVM relaxation and vanishes on basis sums (\(1+2\lambda_1=0\)); on 2-design tuples degree 2 vanishes as well.
3. The first degrees that carry signal (3 and above) need the three-point antipodal structure, which has no multiplier calculus, and the nonnegativity of the density keeps achievable values near the Haar value until the degree is large.
4. Set-measure bounds lose because admissible tuples have small good sets that nevertheless contain bases.

## Files

* `verify_harmonic.py` — exact rational checks: `python3 -IS verify_harmonic.py`.
* `common.py` — fixtures, CP² quadrature, harmonic truncation (float).
* `degree_caps.py` — Proposition 4 caps (float); logs `hesse_caps.log`, `hesse_caps_48_60.log`, `m63_caps.log`.
* `sos_lower.py`, `coherent.py` — achievable values (float, Monte Carlo); logs `sos_m63.log`, `coherent_m63.log` (Hesse runs print to stdout; values are in the tables above).
* `haar_search.py` — Haar hard-max thresholds and a crude adversarial search (float); log `haar_search.log`.

Float scripts run with `uv run --no-project --with numpy --with scipy python3 <script> <args>`.
