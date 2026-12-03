# Exact local clock simulators

A certificate record specifies an exact center, a retained set of clock triples, integer basis weights and column responses, reserve columns, and a radius in the metric \(\max_i\|P'_i-P_i\|_{\rm op}\). For every equal-weight Parseval frame in a restricted ball, the simulator uses the clock bases recomputed for that frame. The real-frame restricted ball uses real projectors in the displayed coordinates. Its separate unrestricted projective ball also covers complex projectors through binary correction. The records certify higher visibilities at the centers.

## Exact centers

The Hesse center consists of the cyclic shifts of \((0,1,-\omega^k)/\sqrt2\). The three phases cancel the off-diagonal entries of the projector sum within each plane, giving \(\sum_iP_i=3I\). The checker uses a rational enclosure of \(\sqrt3\) to compare the exact Hesse projectors with their nominal rational values.

The other centers start from nominal rational rays \(r_i\), whose projectors are \(P_i^0=r_i r_i^*/\|r_i\|^2\). For traceless Hermitian \(T\), let \(P_i(T)\) project onto \((I+T)r_i\) and set \(f(T)=\sum_iP_i(T)-3I\). The real case uses real symmetric \(T\). Use diagonal coordinates \(T_{00},T_{11}\), set \(T_{22}=-T_{00}-T_{11}\), and use the real and imaginary parts of the upper triangle. The norm of a matrix in this coordinate cube of radius \(r\) is at most \(\epsilon=6r\). The derivative \(L=f'(0)\) has summands
\[
 L_i(T)=TP_i^0+P_i^0T-2\operatorname{tr}(TP_i^0)P_i^0 .
\]
For \(\epsilon\le1/4\), the denominator \(\operatorname{tr}((I+T)P_i^0(I+T))\) is at least \((1-\epsilon)^2\). With \(t=2\operatorname{tr}(TP_i^0)+\operatorname{tr}(TP_i^0T)\), the remainder numerator after subtracting \(P_i^0+L_i(T)\) is \(TP_i^0T-\operatorname{tr}(TP_i^0T)P_i^0-tL_i(T)\), of norm at most \(11\epsilon^2\). The displacement numerator after subtracting \(P_i^0\) has norm at most \(4\epsilon+2\epsilon^2\). Therefore
\[
 \|P_i(T)-P_i^0\|_{\rm op}\le8\epsilon,\qquad
 \|P_i(T)-P_i^0-L_i(T)\|_{\rm op}\le20\epsilon^2 .
\]
The checker verifies that \(T\mapsto-L^{-1}(f(0)+[f(T)-f(0)-L(T)])\) maps the cube strictly into itself, using the remainder bound \(6480r^2\) for the sum. It also checks contraction. For a normalized ray write \(P_i(T)=N/s\), where \(N=qq^*\), \(s=q^*q\), and \(q=(I+T)r_i/\|r_i\|\). Differentiating the quotient twice bounds the second derivative in directions \(Y,Z\) by \(20\|Y\|\|Z\|/s\le36\|Y\|\|Z\|\). Integrating from zero and converting both directions to coordinate norms yields the checked Lipschitz constant \(11664r\|L^{-1}\|_\infty<1\). The iteration from zero defines the exact center at distance at most \(48r\) from the nominal projectors.

## Enclosures of the actual clock bases

Fix one retained triple. A rational complex Cayley transform \(Q=\eta(I+S)(I-S)^{-1}\) with \(S^*=-S\) approximates its polar unitary. The recorded phase \(\eta\) is one of \(1,-1,i,-i\). The transform is exactly unitary. For the nominal contrast \(C^0\), which uses a rational enclosure of \(\omega\), set
\[
 H=\tfrac12(Q^*C^0+(C^0)^*Q),\qquad K=Q^*C^0-H.
\]
The checker uses leading principal minors to prove \(H\succ\sigma I\). The Frobenius distance \(\|C-C^0\|_F\) is bounded by \(10^{-30}+6d\), where \(d\) includes the center error and the ball radius. This bound is below \(\sigma\), so \(Q^*C\) has a positive definite Hermitian part and \(C\) is invertible.

For the polar factor \(U\) of the actual \(C\), maximality of \(\operatorname{Re}\operatorname{tr}(U^*C)\) among unitaries gives
\[
 \frac{\sigma}{2}\|U-Q\|_F^2
 \le \operatorname{Re}\operatorname{tr}((I-U^*Q)H)
 \le \|U-Q\|_F\,(\|K\|_F+\|C-C^0\|_F).
\]
The first inequality expands \((I-Q^*U)^*(I-Q^*U)\) inside the trace. The second applies trace Cauchy–Schwarz to the polar maximization inequality.

The nominal rational basis \(B^0_j\) is formed by Gram–Schmidt on two rational vectors. Its third projector is the orthogonal complement. The checker sets \(N=\sum_j z_jB_j^0\), using rational approximations \(z_j\) to the eigenphases. It bounds \(\|U-N\|_{\rm op}\le \rho\) with a Frobenius bound and verifies \(2\rho<g\), where \(g\) is a lower bound for the distance between any two \(z_j\). Normality of \(N\) places every eigenvalue of \(N+t(U-N)\), \(0\le t\le1\), within \(\rho\) of some \(z_j\). Continuity gives one eigenvalue in each disk. Apply \(U-z_jI\) to the nominal \(j\)-th eigenvector and expand in the actual eigenbasis. The component orthogonal to the actual \(j\)-th eigenvector has norm at most \(\rho/(g-\rho)\), which also bounds the operator-norm distance between the two projectors.

For real rays, \(C\) is complex symmetric. Transposing its left polar decomposition yields \(U^T=U\) by uniqueness. The real and imaginary parts of \(U\) are real symmetric and commute, hence their common eigenprojectors are real on the certified simple spectrum. The correction uses the six-dimensional space of real symmetric matrices.

## Exact stochastic responses

Let \(F_i\) be the effect from the listed basis probabilities and responses using the actual enclosed basis projectors. Set \(a=v/h\), with \(h\) the rational scale recorded in the fit, and write
\[
 \Delta_i=D_v(E'_i)-aF_i-(1-a)I/9 .
\]
The checker bounds every coordinate of every \(\Delta_i\) by evaluating the nominal rational simulator and adding the basis-projector and target-ray errors. The residuals sum to zero.

Use probability \(1-a\) for uniform relabeling on the distinct reserve bases, with equal weight per basis. Write \(M\) for the actual square matrix of reserve projector coordinates and \(M_0\) for its nominal rational version. The checker establishes \(\|M_0^{-1}\|_\infty\|M-M_0\|_\infty<1\) and uses the Neumann bound on \(\|M^{-1}\|_\infty\). For each label \(i=0,\ldots,7\) add response mass \(M^{-1}\Delta_i\), expressed in coordinates, on the reserve columns. For label \(8\) subtract the sum of the other eight corrections column by column. All corrections are smaller than the available uniform mass \((1-a)/(9\,\#\text{reserve bases})\). The resulting responses are nonnegative, preserve column mass, and give the exact target effects. Stochastic responses are convex mixtures of deterministic relabelings.

For the unrestricted binary-correction ball, keep the center's clock bases fixed and combine the \(aF_i\) part with 36 binary measurements. For pair \(\{i,j\}\), use effects \((1-a)I/72\pm(\Delta_i-\Delta_j)/9\) assigned to \(i,j\). The checker verifies \(\max_i 2\|\Delta_i\|_{\rm op}<(1-a)/8\) throughout the ball from the nominal residual, the center clock error and the target displacement. Each pair diagonalizes in a projective basis, and summing over pairs restores the residual exactly.

The fitting code uses numerical linear programming to select rational records. All replay calculations use standard Python and exact fractions. The restricted simulators draw only retained invertible clock contrasts, so they apply under any choice of completions on omitted singular contrasts.
