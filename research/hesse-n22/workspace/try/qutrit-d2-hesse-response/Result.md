# Quadratic compensation for the determinant sum near Hesse

**Exact computer-assisted theorem.** This is a result for the [unnormalized determinant sum E](../qutrit-d2-biased-master/Result.md), a sufficient condition for qutrit N22. The law of the triple is prescribed. A single basis per triple works simultaneously for every choice of prices and complementary costs. The result is local. It gives no new unrestricted visibility.

Let \(P_i=[v_i]\) be the nine standard Hesse projectors. Write \(X_i\) for nine rank-one qutrit projectors with \(\sum u_i X_i=I\) and \(u_i>0\). Set
\[
 t^2=\min_{V,\pi}\sum_i\arccos^2\sqrt{\operatorname{tr}(X_{\pi(i)}VP_iV^*)},
 \quad v_H=(1+4\cos(\pi/9))/6,\qquad \alpha=(1-v_H)/3.
\]
Here V is unitary and \(\pi\) permutes the labels. For each unordered triple J write \(D_J=\det(\sum_{i\in J}X_i)\). Give J probability proportional to \(D_J^p\prod_{i\in J}u_i\). Assume
\[
 1<p\le4,\qquad t\le10^{-8},\qquad (9t^2)^{p-1}\le10^{-4}.
\]
The last restriction holds automatically for \(3/2\le p\le4\) in this ball. There are ordered orthonormal bases with projectors \(R_{Ji}\), one choice for each triple, satisfying
\[
 (I-X_i)\,\mathbb E[R_{Ji}\mid i\in J]\,(I-X_i)
 \preceq (\alpha-t^2/2000)(I-X_i) .                                      \tag{1}
\]
Thus for any \(A_i\succeq0,\ A_iX_i=0,\ s_i=\operatorname{tr}A_i\), the expected minimum over assigned bases of \(\sum_{i\in J}(\operatorname{tr}A_iR_{Ji}-\alpha s_i)\) is at most \(-t^2\mathbb E[\sum_{i\in J}s_i]/2000\). These bases can depend on the whole frame. The construction respects the [obstruction to geometry-only rules](../qutrit-d2-local-majorant/Result.md).

The lower endpoint is sharp locally. For each \(0<p\le1\) even the scalar sum with equal isotropic costs fails arbitrarily close to Hesse. This distinction concerns the prescribed probabilities. The [unweighted existence theorem](../qutrit-hesse-cone/Result.md) covers a larger neighborhood for the original N22 question.

## Coordinates

Use a minimizing alignment. Let \(v_i\) be the cyclic right shifts of \((0,1,-\omega^j)/\sqrt2\), shift first, then \(j=0,1,2\), where \(\omega=e^{2\pi i/3}\). Choose the phase of each perturbed vector to give positive real overlap. For \(t>0\) the geodesic coordinates are
\[
 r_i(t)=e^{tL_i}v_i,\quad L_i=x_i v_i^*-v_i x_i^*,\quad v_i^*x_i=0,\quad
 \sum_i\|x_i\|^2=1,\quad \sum_i L_i=0.
\]
The last identity follows by differentiating the sum of squared angles against every common skew-Hermitian generator B. Its derivative is \(-2t\sum_i\operatorname{Re}(x_i^*Bv_i)\), including the continuous value at angle zero. Use the two plane vectors in the function **make** of [verify.py](verify.py). The four real coordinates at i are the real parts followed by the imaginary parts in that plane. Transport the plane by \(e^{tL_i}\).

At zero \(u_i=1/3\). Twelve triples are singular, and 72 have determinant \(D_0=3/8\). Indeed three from one coordinate plane give three singular triples. Two from one plane and one from a different plane give 54 triples of determinant 3/8 by the two-vector area. One from each plane gives determinant \(|1-\omega^{j+k+l}|^2/8\). Each mark belongs to 24 positive triples and four singular ones. On the 72 take \(U_J\) to be the unitary polar factor of the matrix of the three Hesse columns in label order. Each column has squared fidelity \(1-2\alpha\), and each conditional mean projector is \(v_HP_i+\alpha I\). For the symmetry and fidelity calculation see the [phased SIC proof](../qutrit-sharp-volume-exponent/Result.md). This proves (1) at zero.

For these 72 triples use
\[
 w_J(t)=27\prod_{i\in J}u_i(t)(D_J(t)/D_0)^p .
\]
This notation means the product of the three weights times a single determinant power. Write \(K(k)\) for the skew-Hermitian matrix with zero diagonal and upper triangle represented by six real components, real then imaginary for each pair. A vector k contains one six-vector per positive triple. For bases \(U_J e^{K(k_J)}\) define the four coordinates at i of \(b(t,k)\) by compressing
\[
 \frac1{24}\sum_{J\ni i}w_J(t)(R_{Ji}-\alpha I)
\]
to the moving plane and taking half the traces against \(I,\sigma_x,\sigma_y,\sigma_z\). Here and below this sum uses the 72 triples only until the singular triples are restored. With \(e=(1,0,0,0)^{\oplus9}\) put \(\Pi=I-ee^\top/9\). The scalar mean is \(e^\top b/9\).

## Exact linear and quadratic tests

At zero let \(D=\partial_k b\), and let \(F_p x=\partial_t b(t,0)|_0\). Both have image in \(e^\perp\). For D this follows from stationarity of the sum of the three fidelities on each ordered basis. Indeed the three assigned polar amplitudes are the same real number and the polar factor maximizes their real sum. For F the weight derivative multiplies zero scalar error on each column, and the remaining derivative vanishes by the conditional mean projector identity. Also \(b(0,0)=0\).

For a real matrix Y taking 36 coordinates to 432 rotations define \(G_p(Y;x)\) as the negative quadratic coefficient of the scalar mean of \(b(t,tYx)\). The checker uses
\[
 u'_i=-\tfrac49\sum_j\operatorname{tr}(P_i [L_j,P_j]),\qquad
 w'_J=3\sum_{i\in J}u'_i+2p\operatorname{Re}\operatorname{tr}(V_J^{-1}\dot V_J).
\]
Here \(V_J\) has columns \(v_i\) and \(\dot V_J\) has columns \(x_i\). The first formula follows by inverting the Hesse projector Gram matrix \((3I+\mathbf1\mathbf1^\top)/4\) on the trace-zero subspace. The second follows from differentiating the determinant. At a slot b with label i put
\[
 a=v_i^*U_Je_b,\quad a'=x_i^*U_Je_b+v_i^*U_JK e_b,\quad
 a''=-\|x_i\|^2a+2x_i^*U_JK e_b+v_i^*U_JK^2 e_b .
\]
Then G is the sum over all 216 slots, divided by 216, of
\[
  (|a'|^2+\operatorname{Re}\bar a a'')/2+
 w'_J\operatorname{Re}(\bar a a').
\]
The rotation part of the last term cancels on each triple. Thus G is affine in p for fixed Y with its p-dependent term independent of Y. It is concave in Y because the initial basis maximizes the sum of fidelities. For the latter fact let \(B=(V_J V_J^*)^{1/2}\). Then \(v_i^*B^{-1}v_i=a\) for all three labels, so \(P_i\preceq aB\) and the upper bound \(a\operatorname{tr}B\) is attained.

[The exact log](proof.log) certifies
\[
 DD^\top+ee^\top\succeq I/400,\quad
 \|Y\|_{\rm op}\le4,\quad\max_J\|Y_J\|_{\rm op}\le5/4,\quad
 \|F_p+DY\|_{\rm op}\le10^{-9},\quad
 G_p(Y;x)+\|\sum_i L_i\|_F^2\ge g_p\|x\|^2.
\]
The three rational response matrices are [power 1](response1.txt), [power 2](response2.txt), [power 4](response4.txt), with \(g_p=.003,.017,.046\), respectively. Linear interpolation proves the same bounds with linearly interpolated g on the two intervals, using the concavity just proved. In particular the derivative constraint has a right inverse R on \(e^\perp\) of norm at most 20. Replace \(Yx\) by \(y=Yx-R(F_p+DY)x\). Its change in norm is at most \(2\cdot10^{-8}\). The change in G is below \(10^{-6}\). Indeed each generator changes in operator norm by at most \(3\cdot10^{-8}\), the original and new generator norms are below 2, the amplitudes have modulus at most one, and \(|a'|\le3\). The change of \(a''\) is at most \(6\cdot3\cdot10^{-8}\). The weight term still cancels in the difference. Consequently on the aligned unit sphere the gain exceeds .00299.

## Uniform control of the remainder

All estimates here are for \(0<t\le10^{-8}\). On the 72 triples,
\[
 |w'_J|\le39,\quad |w_J-1-t w'_J|\le1000t^2,\quad |w_J-1|\le40t.          \tag{2}
\]
To see this, view the map with columns \(P_i\) as a real map to Hermitian matrices in Frobenius norm. Its inverse has norm \(2/\sqrt3\). The perturbed columns change that map by at most \(\sqrt2 t\), with linearization error at most \(\sqrt2 t^2\), by the geodesic formula. Inverting by the geometric series and using \(\|u(0)\|_2=1\) gives \(|3u_i-1|\le5t\) and \(|3u_i-1-3tu'_i|\le14t^2\). The product of the three factors therefore has slope bounded by 15 and quadratic remainder bounded by \(120t^2\). The absolute first and second derivatives of the ket determinant are at most \(\sqrt3,3\) by multilinearity and Hadamard's inequality. Its squared modulus has second derivative bounded by 12. On dividing by \(D_0\) the initial slope is at most 6 and the quadratic remainder at most \(16t^2\). Raising this ratio to p gives slope at most 24 and remainder at most \(300t^2\) by the scalar second derivative bound on the interval \(1\pm7t\). Multiplication gives (2).

Now take the basis \(U_J e^{tK(y_J)}\). For each column conjugate its projector by \(e^{-tL_i}\) to move the plane back. The two generators have total operator norm at most 3. The first three derivative norms are bounded by \(3,18,108\), respectively. Indeed a first commutator with a rank-one projector has norm at most the generator norm, and each further commutator costs at most twice the generator norm. Apply the product rule to the two conjugations. Plane coordinates have Euclidean norm equal to the compressed Frobenius norm divided by \(\sqrt2\), at most the operator norm. Thus the individual shifted column coordinate has norm at most 1, derivative at most 3, second-order coefficient at most 9, and error after degree two at most \(18t^3\). Applying (2), using the cancelled first variation, gives
\[
 \|b(t,ty)\|\le3600t^2,\qquad e^\top b(t,ty)/9\le-.00299t^2+4000t^3 .
\]
In the scalar estimate the constant column error is zero. The cubic error bound follows from \(1000\cdot3+39\cdot9+18(1+40t)<4000\).

Apply another right rotation \(e^{K(z_J)}\) after the first one, with \(\|z\|\le80000t^2\). Write the new vector as \(b(t,ty)+Dz+N(z)\). In each slot the linear term in z changes by at most \(50t\|z_J\|\) including the nonlinear remainder. In detail the conjugated linear term has norm at most \(\sqrt2\|z_J\|\) if using only the Frobenius bound. A sharper estimate for this commutator is \(\|[K(z_J),[e_b]]\|\le\|z_J\|\), by using just the off-diagonal entries in column b. The weight change costs \(40t\|z_J\|\), the conjugations cost at most \(6t(1+40t)\|z_J\|\), and the quadratic error costs at most \(2(1+40t)\|z_J\|^2\). Averaging by label and using Cauchy gives \(\|N(z)\|\le 50t\|z\|\) since each triple occurs three times with averaging denominator 24. In the scalar mean the weight change on the original linear term cancels triple by triple. Hence
\[
 |e^\top N(z)/9|\le 7t\|z\|/\sqrt{72}.
\]
The continuous map \(z\mapsto -R\Pi(b(t,ty)+N(z))\) maps the closed radius \(80000t^2\) ball into itself since \(20(3600+50t\cdot80000)<80000\). Brouwer gives a fixed point. All nine compressed errors are then the same scalar matrix and their scalar value is at most
\[
 -.00299t^2+(4000+7\cdot80000/\sqrt{72})t^3<-.0022t^2 .
\]

Restore the 12 initially singular triples with arbitrary bases. Each has \(D_J(t)\le3t^2\) by the determinant derivative bound, so \(w_J(t)\le10t^2(9t^2)^{p-1}\le .001t^2\). At most four such terms enter each mark with denominator 24. The final unnormalized error at each mark is below \(-.001t^2 I\), and its normalization \(\sum_{J\ni i}w_J/24\) is less than 2. This proves (1).

## Failure at and below power one

Use the phased SICs \(v_{ij}=(e_i-e^{ih}\omega^j e_{i+1})/\sqrt2\) with equal resolution weights and \(h\downarrow0\). For equal costs \((I-X_i)/2\) the polar fidelity sum is maximal on each nonsingular triple by the same \(aB\) argument. Here all pair overlaps have squared modulus 1/4, so the diagonals of the positive Gram square root agree by rephasing to circulant form. The two-plane triples have unchanged fidelity. By the [explicit phase formulas](../qutrit-sharp-volume-exponent/Result.md), the sign of the improvement in fidelity over Hesse for the remaining triples is the sign of
\[
 \sum_{s=0,\pm} x_s^p(r_s-C),\quad C=\cos(\pi/9),\quad
 x_0=2(1-\cos3h)/3,\quad x_\pm=2(1-\cos(3h\pm2\pi/3))/3,\quad
 r_0=\cos(\pi/3-h),\quad r_\pm=\cos(\pi/9\mp h).
\]
The zero branch contributes \(3^p(1/2-C)h^{2p}+o(h^{2p})\). The other two together are \(O(h^2)\), proving strict failure for \(0<p<1\). At one the combined quadratic coefficient is \(3/2-4C+2\sqrt3\sin(\pi/9)<0\) using \(C>.93,\ \sin(\pi/9)<.35\). These are resolving frames arbitrarily close to Hesse, and the minimum expected shifted loss is strictly positive.

## Replay

Run from this directory. The checker uses only standard Python integers. The three response files contain signed integers divided by \(10^{12}\). Numerical fitting in [model.py](model.py) has no role in the decision.

~~~sh
python3 -IS verify.py
~~~

The checker encloses complex quantities by Gaussian integer centers with an absolute real-plus-imaginary radius, all scaled by \(10^{36}\). Products allow two rounding units and propagate both input radii. The scalar \(T=3+6v_H\) is isolated on [7,8] by \(T(T-6)^2=24\). For a nonsingular Hesse triple with ket matrix V and Gram G the polar factor is
\(V(G+\eta I)(\sqrt T G+\sqrt{3/8}I)^{-1}\), \(\eta=(T-3)/2\), by Cayley–Hamilton on \(\sqrt G\). In the block tests the sum of interval radii in each row is subtracted from the diagonal. Each Schur complement rounds quotients upward and subtracts the new dimension on its diagonal, which bounds the operator norm of the rounding error. Zero enclosures are diagnostics only. The zero identities, the singular-triple classification and the removal of common rotations are justified in the proof above.
