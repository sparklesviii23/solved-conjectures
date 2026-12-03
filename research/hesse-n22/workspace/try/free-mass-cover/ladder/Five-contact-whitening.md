# A leave-one-out bound for arbitrary complementary costs

Every scalable complex qutrit kernel frame with at most five rays passes the free-mass compression test at \(v=14557/20000=0.72785\), for arbitrary complementary cost matrices. Consequently **every qutrit POVM with at most four reported outcomes, of arbitrary ranks, is projectively simulable at this visibility**.

The input is the certified qutrit visibility \(b=41/50\) for four-label rank-one POVMs. A projective simulator for one such POVM has the prescribed effects \(D_b(E_i)=bE_i+(1-b)\operatorname{tr}(E_i)I/3\). The argument below uses the actual depolarized effects of that simulator. [Project certificate for the four-label input](../../Five-outcome-global.md)

## Four-ray core with free weights

For any four chosen rays with positive weights \(a_i\), let \(S=\sum a_iP_i\succ0\). The whitened effects \(a_i S^{-1/2}P_iS^{-1/2}\) sum to \(I\). For every normalized generating vector \(p_i\) the sine of the angle between \(p_i\) and \(S^{-1/2}p_i\) is at most \((\sqrt{\kappa(S)}-1)/(\sqrt{\kappa(S)}+1)\). Indeed for any positive transformation with endpoint eigenvalues \(m,M\), its squared operator is bounded above by \((m+M)A-mMI\). Minimizing the resulting normalized squared overlap over the mean eigenvalue gives \(4mM/(m+M)^2\). The whitened four-label simulator therefore passes on the original rays at visibility \(v\) whenever
\[
 \kappa(S)\le ((1+r)/(1-r))^2,\qquad r^2=(b-v)/(3b).
\]
Every other ray may be arbitrary. This also supplies a single four-ray test at the exact Hesse threshold. The positive weights in this test can be optimized independently of those in the physical frame.

## Five-ray theorem

Write \(\sum c_iP_i=I\), \(u_i=1-c_i\), so \(\sum u_i=2\). Set \(\eta=(b-v)/(3b)\), \(M=456546/10^6\), \(m=2-4M\). If \(u_j\ge M\) for some label, omit it and apply the four-ray test with \(S_j=I-c_jP_j\) and condition number \(1/u_j\). The verified inequality \(((1-\sqrt M)/(1+\sqrt M))^2<\eta\) suffices. Subframes with fewer than five nonzero effects directly use the four-outcome rank-one theorem, including its limits.

Otherwise every \(u_i\in[m,M]\). For each \(j\), whiten the four other rays by \(S_j^{-1/2}=I+h_jP_j\), with \(h_j=1/\sqrt{u_j}-1\), then apply the four-outcome simulator at \(b\). Mix these genuine simulators with masses proportional to
\[
 w_j=c_j/h_j^2=B(u_j),\qquad B(s)=s(1+\sqrt s)/(1-\sqrt s).
\]
For \(i\ne j\) put \(x_{ij}=\operatorname{tr}(P_iP_j)\). The new unnormalized trace divided by \(c_i\) is \(d_{ij}=1+(1/u_j-1)x_{ij}\). The old complement sees the pure part of its new effect as \(c_i h_j^2 x_{ij}Q_iP_jQ_i\). Thus a sufficient and, for this prescribed mixture, exact condition is
\[
 \sum_{j\ne i}c_jx_{ij}Q_iP_jQ_i\preceq
 \eta\sum_{j\ne i}w_jd_{ij}\,Q_i .
\]
For any unit vector \(y\perp p_i\), write \(z_j=|\langle y,p_j\rangle|^2\). Then \(x_{ij}+z_j\le1\), \(\sum_{j\ne i}c_j x_{ij}=u_i\), and \(\sum_{j\ne i}c_jz_j=1\). The function \(xz/(x+z)\) is homogeneous and concave on the nonnegative quadrant, as follows from its Hessian or weighted Cauchy–Schwarz. Since \(xz\le xz/(x+z)\) when \(x+z\le1\), the left side has operator norm at most \(u_i/(1+u_i)\). This operator inequality holds for any number of qutrit contact rays.

Set \(u=u_i\), \(s_j=u_j\), \(a_j=c_j x_{ij}\) for \(j\ne i\), and \(g(s)=(1+\sqrt s)/(1-\sqrt s)\). The denominator on the right is \(\sum_{j\ne i}(s_j+a_j)g(s_j)\), with \(\sum(s_j+a_j)=2\). Use the Parseval Gram projection \(G\). Its complementary projection \(I-G\) gives \(c_i c_j x_{ij}\le u_i u_j\) by its principal two-row minors. Hence \(y_j=(1-u)a_j/(us_j)\in[0,1]\) and \(\sum s_j y_j=1-u\), \(\sum s_j(1-y_j)=1\). Write \(Y=\sum y_j\), so \(0<Y<4\). Weighted Cauchy–Schwarz twice gives
\[
 \sum (s_j+a_j)s_j
 =\frac1{1-u}\sum s_j^2y_j+\sum s_j^2(1-y_j)
 \ge \frac{1-u}{Y}+\frac{1}{4-Y}
 \ge \frac{(1+\sqrt{1-u})^2}{4}.
\]
For \(s\le1/4\) use the affine minorant \(1+8s\) of \(g\), valid because \(\sqrt s(1-\sqrt s)\le1/4\). This line meets \(g\) with the same derivative at \(1/4\), and \(g\) is increasing and convex above \(1/4\). Their piecewise union is thus a convex minorant \(g_0\) on \([0,1)\). Jensen with weights \((s_j+a_j)/2\) bounds the denominator below by
\[
 2g_0\!\left(\frac{(1+\sqrt{1-u})^2}{8}\right).
\]
For every \(u\le M\) the argument exceeds \(1/4\). The left-side bound \(u/(1+u)\) increases with \(u\) and this last lower bound decreases. At \(u=M\) the checker verifies \(2\eta g_0((1+\sqrt{1-M})^2/8)-M/(1+M)>8/10^6\) using rational lower square roots. This proves the five-ray theorem. [Exact arithmetic verifier](verify_whitening.py)

## Consequence for four reported labels and the remaining general case

For a witness on at most four labels, its noisy POVM support has an extremal maximizer. The ranges of two distinct effects of an extremal POVM have trivial intersection. A line in their intersection would permit a small opposite perturbation \(\pm\epsilon P\) of the two effects. In dimension three an extremal POVM with several positive effects therefore has at most one rank-two effect and the others have rank one. A rank-three effect in an extremal measurement is the sole effect. A nontrivial four-label maximizer splits into at most five rank-one contact rays. Apply the five-ray theorem to the complementary Helstrom costs and merge the reports. Duality now yields inclusion for **every** input of at most four reported outcomes.

For a larger physical frame, one can still accept any four rays satisfying the displayed condition-number test, or any five containing a scalable five-ray subframe. The direct extension considers every four-element subset \(T\) with \(S_T=\sum_{j\in T}c_jP_j\succ0\). With \(p_i\) a normalized vector on ray \(i\), the exact unresolved sufficient condition for this selector is existence of nonnegative masses summing to one such that, for all \(i\),
\[
 \sum_{T\ni i}w_T Q_i S_T^{-1/2}P_i S_T^{-1/2} Q_i
 \preceq \eta\sum_{T\ni i}w_T\langle p_i,S_T^{-1}p_i\rangle Q_i .
\]
The five-ray proof controls this inequality using the rank-one form of the omitted effect. That form changes when at least two labels are omitted.

## An exact ceiling on this extension at nine labels

On the Hesse frame, every mixture of **arbitrary four-label POVMs depolarized at 0.82** has effective isotropic visibility strictly below 0.72963. This includes every choice of positive weights used to whiten four columns and every choice of a common rotation of an individual branch. Indeed for both affine orbits of four rays the verifier supplies a rational Eisenstein Hermitian matrix \(Y_T\) with \(Y_T\succ P_i\) for each selected label and \(0.82(\operatorname{tr}Y_T-1)/2<0.72963\). For any POVM \(B\) on these labels the total projector fidelity of \(D_b(B)\) is at most \(b\operatorname{tr}Y_T+(1-b)\). Convex mixtures preserve this bound, whereas passing the free-mass inequalities at \(v\) requires total fidelity at least \(1+2v\). The argument also applies when the generator inside each four-label branch has arbitrary ranks. A 0.75 proof on this frame needs some branches with a better simulator than this four-label 0.82 guarantee. [Exact matrix checks](verify_ladder.py)
