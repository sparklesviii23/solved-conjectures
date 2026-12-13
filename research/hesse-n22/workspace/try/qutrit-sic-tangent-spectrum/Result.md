# A uniform transverse gap and quantitative qutrit SIC stability

**Exact computer-assisted theorem.** Let at most nine positive probabilities resolve
\(\sum p_iP_i=I/3\), where \(P_i=v_iv_i^*\) are rank-one qutrit projectors. If
\[
  \nu=\sum_{i,j}p_ip_j(\operatorname{tr}P_iP_j)^2-1/6
  \ \le\ (1/25000)^2=1.6\cdot10^{-9},
\]
there are exactly nine labels. After relabeling and a common unitary, a single phased qutrit SIC \(Y_i\) satisfies
\[
                \max_i\|P_i-Y_i\|_{\rm op}<67/5000<7/400 .
\]

**N22 consequence.** At \(v_H=(1+4\cos(\pi/9))/6\) all these contact systems admit a labelled basis of nonpositive loss for arbitrary \(A_i\succeq0,\ A_iP_i=0\). Apply [Theorem 3](../qutrit-hesse-cone/Result.md). The defect threshold improves the [previous quantitative theorem](../qutrit-sic-alignment/Result.md) by a factor of 40,000. The unrestricted theorem remains open.

The key is to retain the whole four-real-dimensional space of Weyl–Heisenberg (WH) fiducial variations at first. The remaining singular values stay separated from zero even where the tangent dimension jumps. A separate four-overlap argument controls the fiducial at the end.

## Replay

Run the following commands in this directory with standard-library Python 3.10+ and assertions enabled.

~~~sh
python3 -IS ../qutrit-sic-alignment/identities.py
python3 -IS laurent.py
python3 -IS bounds.py
python3 -IS rough.py
python3 -IS audit.py
python3 -IS ../qutrit-hesse-cone/check.py
python3 -IS ../qutrit-hesse-cone/phase.py
~~~

The [Laurent certificate](laurent.log) checks the spectrum, [bounds](bounds.log) checks the scalar estimates, and [interval coverage](rough.log) treats the continuous range with 41 boxes. The [audit](audit.log) tests the directed operations against fractions and independently subdivides into 50 boxes. See the [earlier exact phase algebra](../qutrit-sic-alignment/Classification.md) and the [application checks](local.log). Only printed endpoints use floating point in the geometric checks. The optional [NumPy exploration](spectrum.log) from running python3 spectrum.py and the [1,200 independent numerical checks](diagnostic.log) from python3 diagnostic.py are diagnostic. All decimal constants in inequalities below are rational.

## 1. Moment estimates

Pad to nine positions. Write \(h=1/25000,\ e_i=9p_i-1,\ x_{ij}=\operatorname{tr}P_iP_j\). Write \(F_{ij}=x_{ij}-1/4\) off the diagonal, with diagonal zero. By the resolution,
\[
 \nu=\|e\|_2^2/144+\sum_{i\ne j}p_i p_jF_{ij}^2.
\]
Set \(u=\|e\|_2/(12h),\ v=\sqrt{1-u^2}\). All weights are positive. We have
\[
 \|F\|_F\le9.01hv,\quad |F_{ij}|\le6.4h,\quad
 \|S_1-3I\|_F\le10.4hu,\quad \|D_2-3\Pi_{\rm sym}/2\|_F\le9.01h
\]
for \(S_1=\sum P_i,\ D_2=\sum P_i^{\otimes2}\). Indeed \(9p_i\ge1-12h\), the off-diagonal entries occur twice, and \(S_1-3I=-\sum e_iP_i\) with \(\sum e_i=0\). The Gram of the projectors is \((3I+\mathbf1\mathbf1^\top)/4+F\). By expansion the last squared norm equals \(\frac12\|S_1-3I\|_F^2+\|F\|_F^2\).

Let \(G_{ij}=v_i^*v_j,\ W=2G,\ Z_{ii}=2,\ Z_{ij}=W_{ij}/|W_{ij}|\) off the diagonal. By \(\sqrt{x_{ij}}+1/2>.9997\), \(\|G-Z/2\|_F\le9.02hv\). On unordered pairs the vectors \(|W_{ij}|-1,\ |W_{ij}|^2-1\) thus have norms at most \(12.76hv,\ 25.49hv\) respectively, the latter by \(4F_{ij}\). Write \(M=1+12.8h\) for an upper bound on the off-diagonal moduli.

For distinct indices let \(\zeta(i,j,k)=Z_{ij}Z_{jk}Z_{ki}\). For each pair, excluding the two endpoints,
\[
 \left|\sum_k\zeta(i,j,k)-2\right|\le71h,\qquad
 \left|\sum_k\zeta(i,j,k)^2+2\right|\le255h . \tag{1}
\]
Indeed the entries of \(W^2-6W\) and \((W^{\circ2})^2-6W^{\circ2}\) are bounded by \(4(10.4hu)\) and \(16(9.01h)\), using the two moments. The circles mean entrywise squares. After removing the two endpoints, the right sides in the product sums are \(2W_{ij}\) and \(-2W_{ij}^2\), up to these errors. Replace off-diagonal moduli by 1. The error coefficients on unordered pairs are 2 at the base edge and at most \(M\) or \(M^2\) at the fourteen other edges. Apply Cauchy–Schwarz, using \(u^2+v^2=1\) for the first estimate. Multiplication by the opposite unit phase gives (1).

## 2. Initial alignment if all real parts are at most .575

At each pair put \(a_k=1-2\operatorname{Re}\zeta(i,j,k)\). The seven values are in \([-q,3]\), \(q=.15\), with sum within \(E_0=142h\) of 3 and sum of squares within \(V_0=794h\) of 9 by (1). For their maximum \(3-y\), summing \((3-y-a_k)(a_k+q)\ge0\) gives
\[
 y\le Y=3-(9-V_0+q(3-E_0))/(3+E_0+7q).
\]
The remaining six have square sum at most \((y+b)^2+5q^2\) with \(b=5q+E_0\). Shift by q and use concentration at one coordinate for fixed sum, checking both sum endpoints. Hence update
\[
 Y\gets (V_0+b^2+5q^2)/(6-2Y-2b).
\]
After ten steps \(Y<.18,\ Y+b<.94\). Round the maximal term's phase to \(-1\), and all other phases to \(e^{\pm i\pi/3}\) on the same semicircle. This rule depends only on the triple, since the two ranges for a are disjoint. The latter six split three and three by the imaginary part of (1). An imbalance would give magnitude at least \(4(.81)-2-\sqrt{Y}>71h\).

Let \(b_{ijk}\) be the signed principal angle from rounded to true phase, alternating and zero on repetitions. The sum of its squares at each pair is at most
\[
 \phi=1.03Y+\frac{(Y+b)^2+5q^2}{4(1-.575^2)}<.542 .
\]
For the exceptional term the squared chord is y, so the absolute angle is below .43 and its square is at most \(1.03y\) by \(\sin w\ge w-w^3/6\) for \(0\le w\le.215\). For the others use the derivative of arccosine on \([.03,.575]\).

On four distinct indices the alternating product of the true triangle phases is 1. The corresponding rounded product is a cube root of 1. The alternating sum of the four angle errors is therefore a multiple of \(2\pi/3\). Group the four triangles into two pairs, each sharing an edge. Cauchy gives magnitude at most \(2\sqrt{2\phi}<2\pi/3\) using \(\pi>3.14\). Thus the sum vanishes. Put
\[
 \theta_{ij}=\tfrac19\sum_k b_{ijk}.
\]
It follows by summing the four-index identity that \(\theta_{ij}+\theta_{jk}+\theta_{ki}=b_{ijk}\). Substitution into the sum of squared triangle errors gives \(9\sum_{i<j}\theta_{ij}^2=\sum_{i<j<k}b_{ijk}^2\le12\phi\).

Set \(H_{ij}=Z_{ij}e^{-i\theta_{ij}}/2\). The rounded sums at all pairs are exactly 2, so \(H^2=3H\), including the diagonal by the moduli. This is a rank-three SIC Gram matrix of Hesse type by the [elementary equality argument](../qutrit-sharp-polar/Result.md#4-equality-classification). Also
\(\|G-H\|_F\le9.02h+\sqrt{2\phi/3}=g\).
For column matrices V and Y with Grams G and H let \(C=VY^*/3\). Expansion gives
\(0\le3-\|C\|_F^2\le g^2/18\), since \(I-H/3\) is a projection and \(\operatorname{tr}S_1^2\ge27\). As
\(CC^*=S_1/3-V(I-H/3)V^*/3\), the last subtracted term is positive with trace \(3-\|C\|_F^2\). Thus \(\|CC^*-I\|_F\le r=10.4h/3+g^2/18\) and the least singular value exceeds .98. Align by the unitary polar factor of C. The squared sum of the nine projector operator distances is bounded by the squared sum of column distances, equal to
\[
 18-6\operatorname{tr}|C|
 =3(3-\|C\|_F^2)+3\||C|-I\|_F^2
 \le g^2/6+3(r/1.98)^2<.25^2 .
\]
In this case use the Hesse reference, \(x=1/2\), in Sections 4–6.

## 3. Initial alignment if the largest real part x exceeds .575

Use the notation and identities of [the exact classification](../qutrit-sic-alignment/Classification.md) and the perturbation argument in [Sections 3 and 4 of the earlier estimate](../qutrit-sic-alignment/Result.md). Here are all changes and the resulting bounds.

Select an ordered maximizing triple \(i,j,k\), with \(z=\overline{\zeta(i,j,k)}=x+is,\ s\ge0\). For each remaining l put
\[
 (z_1,z_2,z_3)=(\zeta(j,k,l),\zeta(k,i,l),\zeta(i,j,l)),\qquad
 u_l=z_1+z_2+z_3=w(p_l+it_l),\quad w=2-\bar z,\quad A=5-4x.
\]
The real coordinate \(p_l\) here is local to this calculation. The determinant of the corresponding four-column block of \(Z/2\) is \(A(p_l-1/2)/8\). The true Gram has least eigenvalue zero on the four slots. For any unit vector in four dimensions the off-diagonal part of its projector has Frobenius norm at most \(\sqrt{3}/2\). The perturbation is zero on the diagonal, so the least eigenvalue \(\lambda\) of the modified block has modulus at most \(7.82h\). The other three eigenvalues have sum \(m=4-\lambda\) and centered sum of squares \(v=7-\lambda^2-m^2/3<m^2/6\). They are positive, since a nonpositive entry would force at least \(m^2/6\). Their product is at most
\[
 (m/3)^3-mv/6+v^{3/2}/(3\sqrt6)<1.57 .
\]
Indeed the centered product P satisfies \(27P^2\le v^3/2\) by the discriminant of the cubic with the three real centered roots. Thus \(|p_l-1/2|\le E=99h/A\).

By (1), \(|\sum_lu_l-3w|\le213h\). For the second moment use
\[
 \sum_{l\notin\{i,j,k\}}W_{kl}^2 W_{lj}W_{li}
 =2W_{kj}W_{ki}-2W_{ki}^2W_{ij}-2W_{kj}^2W_{ji}+\epsilon_k,\qquad
 |\epsilon_k|\le16(9.01h)
\]
by the \(D_2\) bound. With unit phases, multiplication by \(Z_{jk}\overline{Z_{ki}}\) gives \(\sum_lz_1\bar z_2\) on the left and \(2-4x\) on the right, up to errors. Sum over the three cyclic orders. When replacing moduli by 1, each base edge has coefficient at most \((6+6+4)M^3\), and each of the eighteen cross edges at most \((2+1+1)M^3\), by telescoping the products. Cauchy and twice the real part now give
\[
 \left|\sum_l |u_l|^2-6A\right|
 \le 2h(3\cdot16\cdot9.01+12.76M^3\sqrt{3\cdot16^2+18\cdot4^2})<1720h.
\]
Consequently
\[
 \left|\sum t_l\right|\le W_0=213h/\sqrt A,\qquad
 \left|\sum t_l^2-9/2\right|\le U_0=1720h/A+6E(1+E).
\]

For clarity, the following lists the full iteration in [rough.py](rough.py). All interval tests require strict bounds. Write \(c=\sqrt3/2,\ e=x-1/2\). The maximum-x product identity (3) of the exact classification gives \(|t_l|\ge s(1-E/e)\), as \(E<e\). Hence start with \(T=\sqrt{9/2-5s^2(1-E/e)^2+U_0}\) as a common upper bound for \(|t_l|\).

* Treat each sign separately, on \(c\le |t|\le T\). Write \(C=14x-2x^2-11,\ D=2(1+x)s,\ K=46x-4x^2-43/4\). Bound the absolute derivative of the discriminant in p by the interval absolute value of
\[
 -36Ap-4A^2p(p^2+t^2)+24C(p^2-t^2)-48Dpt
\]
on \(|p-1/2|\le E\). Let this bound be M' and take a positive lower bound q for \(Q(t)=K+A^2t^2-8Dt\) at its constrained minimum. Use the vertex clipped to the positive interval or the endpoint \(-c\) on the negative one. Equation (4) of the exact classification and nonnegativity of the discriminant justify \(T\gets\min(T,\sqrt{3/4+M'E/q})\) up to twelve times. This gives bounds \(a,b\) for the positive- and negative-group excess \(|t|-c\), respectively.
* With \(g=\max(a,b)\), start both bounds on the deficit \(c-|t|\) at \(L=c-\sqrt{3/4-5(2c+g)g-U_0}\). This uses the other five completions. Check \(W_0+6\max(L,g)<2c\), forcing three of each sign and no zero. For current deficit bounds \(l,m\) put \(\delta_+=\max(l,a),\ \delta_-=\max(m,b)\). For \(e_j=|t_j|-c\) both group sums have magnitude at most
\[
 J=\tfrac12\left(W_0+\frac{U_0+3(\delta_+^2+\delta_-^2)}{2c}\right)
\]
by adding and subtracting the two sums and expanding \(t_j^2\). Update \(l\gets\min(l,J+2a),\ m\gets\min(m,J+2b)\) eight times. Recompute J.
* Within one sign group put \(\delta=\delta_\pm,\ a_s=a\) or b. The sum of absolute deviations is at most \(L_1=\min(3\delta,J+4a_s)\), since if any entry is negative there are at most two positive entries. Their square sum is at most \(L_2=\min(3\delta^2,\delta L_1)\).
* For a completion in this group take \(\tau=1/2\pm ic,\ \sigma=-\tau\bar z\). The reference phases are \(\tau,\tau,\sigma\). The cubic \(P(y)=y^3-u_ly^2+\bar z\bar u_l y-\bar z\) has the actual three unit phases as roots. Define
\[
 d_u=\sqrt A\sqrt{E^2+\delta^2},\qquad H=\sqrt3|z-\tau|,\qquad f=2\sqrt A E+H\delta,\qquad g_0=\sqrt{2+2x}.
\]
Then \(|u_l-w\tau|\le d_u,\ |P(\tau)|\le f\) by the coefficient identity in the earlier estimate. The farthest root from \(\tau\) is at distance at least \(d_0=\sqrt{(g_0^2-2d_u)/3}\) by summing the three squared chord distances. Its distance to \(\sigma\) is at most \(f_0=2d_u/d_0^2\) by comparing the cubic to \((y-\tau)^2(y-\sigma)\). Update \(d_0\gets\max(d_0,g_0-f_0)\) six times, retaining the last bound on \(f_0\).
* The sum of the two remaining deviations from \(\tau\) has modulus at most \(d_u+f_0\). Their product has modulus at most \(f/d_0\) by evaluating the cubic at \(\tau\). Thus the sum of all three squared errors is bounded by \(J_0=(d_u+f_0)^2+2f/d_0+f_0^2\). For an aggregate bound set \(m_0=2/d_0^2\), using the final d after all updates. For each completion the same estimate holds with its own \(|e_j|\) in place of \(\delta\) and with \(f_0=m_0d_u\), by applying the root bound once more. Hence a bound for the sum over the group is
\[
 B_s=(1+2m_0+2m_0^2)A(3E^2+L_2)+\frac{2}{d_0}(6\sqrt A E+HL_1).
\]

Use the three base rays in (1) of the exact classification with parameter \(-z\). After rephasing they match the actual base in overlap phases. Bound their least singular value below by \(\eta\) by bisection on \([0,.5]\) for the smallest eigenvalue \(y\) solving \(y(3/2-y)^2=(1+x)/4\), then taking a square root. Both actual and ideal least singular values exceed .48. In aligned polar coordinates the Frobenius difference between the bases is at most \(9.02h/(2\cdot.48)<10h\) by the Sylvester equation for the square roots.

Match each completion to the ideal column specified by its sign and simple-root position. For its three overlaps with the base the actual-to-ideal phase ratios \(r_i\) satisfy \(9-|\sum r_i|^2=\sum_{i<j}|r_i-r_j|^2\le J_0\). After rephasing the column this gives a sum of squared phase errors at most \(2J_0/(3+\sqrt{9-J_0})\). The vector of overlap errors is bounded by half the square root of that number plus \(6.38h\) for the moduli. Changing the base costs another \(10h\). Divide by \(\eta\) to bound the column error. The checker gives less than .4 per completion. Since actual projectors have pair distances above .86, all six matches are distinct.

The sum of squared phase errors over both groups is at most \(B=\sum_s 2B_s/(3+\sqrt{9-J_{0,s}})\). Use the Euclidean triangle inequality on all six overlap vectors. The root sum of squared projector operator distances is therefore bounded by
\[
                 d_*=\sqrt{100h^2+\big((\sqrt B/2+49h)/\eta\big)^2}.
\]
The checker uses this bound separately for each closed box in x.

## 4. The transverse spectrum

Let \(D_{ab}=X^a Z^b\) for the cyclic shift X and clock \(Z=\operatorname{diag}(1,\omega,\omega^2)\), with \(\omega=e^{2\pi i/3}\). Use \(g=(a,b)\in\mathbb F_3^2\). The reference SIC takes the form
\[
 S_g=D_g S D_g^*,\qquad S=[(1,-e^{it},0)/\sqrt2],\qquad
 3t=\pi/3-\arccos x\in[0,\pi/3],
\]
where brackets denote the projector. Indeed the three oriented edge phases can be redistributed by diagonal unitaries, keeping their product. Cyclic relabeling within an edge multiplies this product by a cube root of unity. Reversing the three axes inverts it. Thus the product \(-z\) in Section 3 can be taken to \(e^{3it}\). Hesse uses \(t=0\).

For a list of Hermitian variations let
\[
 \mathcal L(E)_{gh}=\operatorname{tr}(E_gS_h+S_gE_h).
\]
Call a variation covariant when the matrices \(D_g^*E_gD_g\) are constant. On the tangent space to the nine rank-one projectors, orthogonal both to the covariant variations and to common infinitesimal unitaries, we claim
\[
 \|\mathcal L(E)\|_F\ge\gamma\|E\|,\qquad
 \gamma=\sqrt{(3-1.5x+1.5\sqrt3\sqrt{1-x^2})/2},                 \tag{2}
\]
where \(\|E\|^2=\sum_g\|E_g\|_F^2\).

To verify this, represent the tangent at a unit vector v by \(wv^*+vw^*\), \(w\perp v\). Use the translates of \((1,e^{it},0)/\sqrt2,\ (0,0,1)\) and their i multiples as a real orthonormal basis for w. The tangent Frobenius norm is \(\sqrt2\|w\|\). Write J for the \(81\)-by-\(36\) matrix of \(\mathcal L\) in these coordinates. Translation invariance makes \(J^\top J\) block circulant. Put \(r_j=3-3\cos(3t+2j\pi/3)\). The four eigenvalues for a character k are

| character | spectrum |
| --- | --- |
| \(k=0\) | \(0,0,r_0,r_0\) |
| \(k_2\ne0\) | \(0,9/2,9/2,9/2\) |
| \(k=(\pm1,0)\) | \(0,9/2,r_1,r_2\) |

[laurent.py](laurent.py) computes the derivatives as \(2\operatorname{Re}((w_g^*v_h)(v_h^*v_g))\), checks covariance of every row, forms the nine Fourier blocks from the first block row, and checks all four characteristic coefficients as sums of principal minors. The arithmetic is Laurent polynomial arithmetic in \(e^{it}\) over \(\mathbb Q(i,\omega,\sqrt2)\), using \(\omega^2=-1-\omega\). This verifies the table for the entire parameter interval.

There are exactly eight zero eigenvalues outside the constant block. Common infinitesimal unitaries have zero derivative and zero covariant component by the WH average \(9^{-1}\sum D_g^*HD_g=(\operatorname{tr}H)I/3\), which follows by summing the clock and shift. Their real dimension is eight since the SIC projectors span the Hermitian matrices by their nonsingular Gram. Hence they account for the entire nonconstant kernel. On the given range the least remaining eigenvalue is \(r_2=3-1.5x+1.5\sqrt3\sqrt{1-x^2}\). Dividing by 2 for the tangent norm gives (2).

## 5. Nonlinear control transverse to the orbit

Choose a common unitary alignment minimizing \(d^2=\sum_g(1-\operatorname{tr}P_g S_g)\) for these fixed labels and this fixed t. Compactness gives a minimizer, with \(d\le d_*\) from Section 3 or \(d\le.25\) from Section 2. First variation gives orthogonality of \(P_g-S_g\) to all common infinitesimal unitaries.

Untwist by writing \(A_g=D_g^*P_gD_g,\ \Delta_g=A_g-S\). A bar denotes the nine-term mean and a prime denotes subtraction of this mean in the untwisted coordinates. Write
\[
 R^2=\sum_g\|\Delta'_g\|_F^2,\quad d_c^2=d^2-R^2/2,\quad
 d_g=\|\Delta_g\|_{\rm op}=\|\Delta_g\|_F/\sqrt2.
\]
We have \(\|\bar\Delta\|_F=\sqrt2d_c/3,\ \|\bar\Delta\|_{\rm op}\le2d_c/(3\sqrt3)\) by tracelessness. Since \(\|\Delta'_g\|_F\le\sqrt{8/9}R\) by centering,
\(d_g\le d_c/3+2R/3\).

Split each \(\Delta_g\) into the tangent and block-diagonal normal parts relative to S. The latter is exactly
\[
 N_g=(I-2S)\Delta_g^2=-d_g^2 S+T_g,\qquad T_g=(I-S)A_g(I-S).
\]
This follows from the projector equation. By comparison to the constant \((I-2S)\bar\Delta^2\), using \(\Delta_g^2-\bar\Delta^2=\Delta_g\Delta'_g+\Delta'_g\bar\Delta\), we have
\[
 \|N'\|\le nR,\qquad n=.72d_c+2R/3,\qquad n^2\le1.41d^2.             \tag{3}
\]
Here and below untwisted lists are conjugated back by \(D_g\) when applying \(\mathcal L\). The centered tangent component is orthogonal to common infinitesimal unitaries since they are tangent and centered. Thus (2) bounds its image below by \(\gamma\sqrt{1-n^2}\,R\).

The normal term needs an off-diagonal estimate. For traceless H the SIC identity gives \(\sum_h(\operatorname{tr}HS_h)^2=3\|H\|_F^2/4\). It follows by restricting the projector Gram to the sum-zero space. Therefore
\[
 \|\mathcal L(N')_{\rm off}\|_F^2
 \le 3\|N'\|^2-4\sum_g(d_g^2-d^2/9)^2
 =\|N'\|^2+36\det_{S^\perp}\bar T .                       \tag{4}
\]
For the inequality apply the triangle inequality to the one-sided evaluation matrix and its transpose, removing the diagonal first. For the equality use \(\|N_g\|_F^2=2d_g^4,\ \operatorname{tr}\bar T=d^2/9\) and the two-dimensional trace-determinant identity. In particular centering can add a nonzero determinant term. Put \(B=\bar A\). Since \(\operatorname{tr}B^2=1-R^2/9\), its largest eigenvalue is at least \(1-R^2/9\). The smaller eigenvalue of its compression \(\bar T\) is at most \(R^2/9\) by interlacing. Thus (4) is at most \((n^2+4d^2/9)R^2\).

Project the overlap error F onto the complement of the matrices invariant under simultaneous translation of both indices. This is subtraction of the group average, an orthogonal projection. It commutes with diagonal removal. It kills the covariant linear term and leaves the centered linear terms unchanged, by equivariance of \(\mathcal L\). For the quadratic term let C and U have columns \(D_g\bar\Delta D_g^*\) and \(D_g\Delta'_g D_g^*\) in a real orthonormal basis of Hermitian matrices. The covariant Gram \(C^\top C\) is translation invariant. Its trivial eigenvalue vanishes since \(\bar\Delta\) is traceless. The other eigenvalues occur in equal conjugate pairs because the Gram is real and the nontrivial characters are paired. As \(\|C\|_F^2=2d_c^2\), \(\|C\|_{\rm op}\le d_c\). The other quadratic terms therefore contribute at most \((2d_c+R)R\), since \(\|U\|_F=R\).

Together these estimates give
\[
 \left(\gamma\sqrt{1-n^2}-\sqrt{n^2+4d^2/9}-2d_c-R\right)R\le9.01h.
\]
Use \(2d_c+R\le\sqrt6 d\) and (3) first. Both branches check
\[
 \gamma\sqrt{1-1.41d_*^2}-3.82d_*>.03 .
\]
Thus \(R<.013\). With \(n_*=.72d_*+2(.013)/3\) the second check is
\[
 \gamma\sqrt{1-n_*^2}-\sqrt{n_*^2+4d_*^2/9}-2d_*-.013>.24 .
\]
Consequently \(R<.00151\) uniformly. Both checks use \(d_*=.25\) for Section 2.

## 6. Four overlaps of a single fiducial

Let \(Y=[y]\) be a leading eigenprojector of B and \(\delta=1-\lambda_{\max}(B)\le R^2/9\). The distance from \(P_g\) to \(D_g Y D_g^*\) is at most \(R+\delta\). For the four pairs \(\{\pm k\}\) of nonzero group elements put
\[
 e_k=|y^*D_ky|^2-1/4 .
\]
Then \(\sum e_k=0\) by the WH average, and
\[
 \|e\|_2\le E=9.01h/\sqrt{18}+2R^2/3<.000087 .                 \tag{5}
\]
Indeed average the entries \(F_{g,g+k}\) over g. The two orientations give the same average, yielding the divisor \(\sqrt{18}\) for the four-vector norm. Expansion of \(A_g=B+\Delta'_g\) cancels both linear terms, and the averaged quadratic term has magnitude at most \(R^2/9\) by Cauchy. Replacing both copies of B by Y adds at most \(2\delta\) to each entry, since \(\|B-Y\|_{\rm op}\le\delta\). This proves (5).

Take the smallest absolute coordinate c of y among the twelve eigenvectors of the four WH axes \(Z,X,XZ,XZ^2\). Choose its basis as computational and permute the coordinates to order their moduli \(a\ge b\ge c\). These operations preserve the collection of axes up to phases and inversion. Indeed the three-point Fourier transform exchanges clock and shift up to inversion. Diagonal matrices of cube roots of unity conjugate X to a phase times \(XZ^j\), since a triple of cube roots with product 1 has exponents affine in the index modulo 3. Every permutation of three coordinates is affine modulo 3 as well. These transformations relabel the WH orbit. With a global phase and independent cube roots we can now write
\[
                 y=(a,-b e^{iu},-c e^{iv}),\qquad |u|,|v|\le\pi/3.
\]
Let \(K=(a+b)^2-c^2=1+2ab-2c^2\ge1\). Direct expansion gives
\[
 ((a-b)^2-c^2)K=2(a^4+b^4+c^4)-1=4e_Z/3.                     \tag{6}
\]
In particular \(a^2\le.667\) by \(a^4+(1-a^2)^2/2\le1/2+2E/3\), and \(ab>.33\) since \(a^2\ge1/3,\ b^2\ge(1-a^2)/2\).

Set \(A=a-b e^{3iu}-c e^{3iv}\). We have \(\sqrt6abc|A|\le E\). In fact with \(q_j=\bar y_{j+1}y_j\), \(y^*XZ^r y=\sum_j q_j\omega^{rj}\). The squared moduli have nonconstant Fourier coefficients \(\sum_j q_j\overline{q_{j+1}}\) and its conjugate, of modulus \(abc|A|\) by multiplication. Parseval and (5) prove the bound.

Suppose first \(c>0\). Put \(d_0=a-b-c\). Equation (6) gives \(|d_0|\le4E/(3Kc)\). By minimality of c, the coordinate along the constant Fourier vector has modulus at least c. Hence
\[
 \sqrt3\,c\le |a-b e^{iu}-c e^{iv}|
 \le \tfrac56 |A|+\tfrac76 |d_0|.
\]
For the second inequality use
\[
 |(e^{iu}-1)-(e^{3iu}-1)/3|\le(1-\cos 3u)/2,
\]
by factoring out \((e^{iu}-1)^2\) and using \(1+2\cos u\ge2\). The same holds for v. The weighted sum of the two cosine deficits is \(\operatorname{Re}A-d_0\). It follows that
\[
 c^2\le \frac{E}{\sqrt3}\left(\frac{5}{6\sqrt6ab}+\frac{14}{9K}\right),\qquad
 (a-b)^2\le c^2+4E/(3K).
\]
These two bounds hold also at \(c=0\) by (6). First use \(ab\ge.33,\ K\ge1\). Then \(2ab=1-c^2-(a-b)^2\) improves the inputs to \(ab\ge.49,\ K\ge1.97\). A second pass gives \(c^2<.000075,\ (a-b)^2<.000133\).

Replace y by \((1,-e^{iu},0)/\sqrt2\) and take all WH translates. This is a single phased SIC by immediate substitution. Its fiducial projector is at distance \(\sqrt{c^2+(a-b)^2/2}\) from Y. Using the unrounded bounds in [bounds.py](bounds.py), the total distance satisfies
\[
              R+R^2/9+\sqrt{c^2+(a-b)^2/2}<67/5000 .
\]
Undoing the changes of coordinates proves the theorem.

## Arithmetic and limits

The interval steps use [directed integer arithmetic](../qutrit-sic-alignment/boxes.py) on the grid \(2^{-96}\mathbb Z\). The initial x interval contains \([23/40,1]\) and a split covers both closed halves. A failed bound leads to subdivision or a hard failure. Acceptance uses no numerical eigensolver. The [audit](audit.py) also checks rejection at the singular endpoint and for a deliberately larger perturbation. Those rejections concern this calculation only. They are not counterexamples to stability or to N22.
