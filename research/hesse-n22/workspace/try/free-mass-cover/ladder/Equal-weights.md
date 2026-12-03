# Four-ray mixtures cover low-coherence tight frames with seven to nine rays

Let \(\sum_{i=1}^nP_i=\gamma I_3\) where \(\gamma=n/3\) and the \(P_i\) are unit rays. For **every** choice of complementary positive costs on these rays a labeled basis passes at visibility \(7/10\) under the following sufficient bounds on \(\mu=\max_{i\ne j}\operatorname{tr}(P_iP_j)\).

| Rays | Sufficient squared coherence |
|---|---:|
| 6 | 0.27, by the [two-omission formula](Six-ray-coherence.md) |
| 7 | 0.236 |
| 8 | 0.24 |
| 9 | 0.2505 |

Any larger configuration containing such a subset inherits the conclusion. Arbitrary complex phases are allowed. The proof uses only the verified rank-one four-POVM visibility \(b=41/50\), the tight-frame identities and scalar moment bounds. Remaining frames can have unequal canonical weights or larger squared coherence.

## Weights from the exact whitening polynomial

For each four-subset \(T\) put \(S=\sum_{j\in T}P_j\) and whiten its four priors to \(S^{-1/2}P_jS^{-1/2}\). On the indicated domains all such \(S\) are positive definite, as follows below. Let \(s=\operatorname{tr}\sqrt S\), \(p=e_2(\sqrt S)\), \(d=\sqrt{\det S}\), \(\zeta=d/s\). Cayley–Hamilton gives \(S^{-1/2}=(S+pI)(sS+dI)^{-1}=aI-hS+cS^2\) with
\[
 h/c=4+\zeta,\qquad c^{-1}=d(p-\zeta).
\]
Indeed the linear relation derives the \(S^2\) coefficient using \(\operatorname{tr}S=4\). The second divided difference of \(x^{-1/2}\) at eigenvalues \(h_r^2\) of \(S\) is \(s/[d\prod_{r<t}(h_r+h_t)]\), with coincident arguments by continuity. The product equals \(sp-d\). Mix the depolarized four-ray POVMs at masses proportional to \(w_T=c^{-2}=\det S\,(p-\zeta)^2\).

For a fixed \(i\), a unit generator \(u\) on \(P_i\), and a unit \(y\perp u\), write \(m=n-1\), \(v_j=\langle y,P_j u\rangle\) and \(r_{jk}=\langle y,(P_jP_k+P_kP_j)u\rangle\). Indices here exclude \(i\). For each three-subset \(J=T\setminus\{i\}\) write \(V_J=\sum_{j\in J}v_j\), \(R_J=\sum_{j<k\in J}r_{jk}\). The numerator of the normalized directional leakage is exactly \(\sum_J|(2+\zeta_T)V_J-R_J|^2\) after weighting. The denominator is \(\sum_T H_T (p-\zeta)^2\), where \(H_T=\langle u,\operatorname{adj}(S)u\rangle\).

## Numerator contractions

Put \(K=\sum|v_j|^2\le\gamma\mu\) and \(R=\sum_{j<k}|r_{jk}|^2\). With \(C={m-2\choose2}\), exact subset counting gives
\[
 \sum_J|V_J|^2=CK,\quad
 \sum_J\overline{V_J}R_J=(m-3)(2\gamma-3)K,\quad
 \sum_J|R_J|^2=(m-4)R+(2\gamma-3)^2K.
\]
For the first equality use \(\sum_jv_j=0\). For the second, inner pairs containing the named index occur \(m-2\) times, and other pairs once. Also \(\sum_{k\ne i,j}r_{jk}=(2\gamma-3)v_j\) follows by taking the matrix element of the anticommutator with \(\gamma I-P_i-P_j\). For the third, distinct pairs in a three-set meet once. Summing the squared row sums of \(r_{jk}\) accounts for every such cross term.

There are two general bounds
\[
 R\le 2\mu\{(\gamma-1)\gamma-K\},\qquad
 R\le \mu(\gamma-1)\gamma+(L_2-1-\mu)K,
\]
where \(L_2=\|\sum_i P_i^{\otimes2}\|\). To see them, set \(b_j=\langle y,p_j\rangle\), \(z_j=\langle p_j,u\rangle\), \(g_{jk}=\langle p_j,p_k\rangle\). The term \(r_{jk}\) is \(b_jg_{jk}z_k+b_kg_{kj}z_j\). The ordered sum of squares of its first term is at most \(\mu\sum_j|b_j|^2(\gamma-1-|z_j|^2)\) by tightness. The cross term with both orders, plus its diagonal \(K\), is a quadratic form of the Gram matrix \((g_{jk}^2)\) at a vector of squared norm \(K\). This Gram matrix has operator norm at most \(L_2\). Finally \(\sum_i P_i^{\otimes2}\) lives on a space of dimension six, has trace \(n\) and squared Hilbert–Schmidt norm \(\operatorname{tr}[(\sum_i P_i^{\otimes2})^2]\le n+n\mu(\gamma-1)\). Bounding its largest eigenvalue using the other five gives
\[
 L_2\le n/6+\sqrt{\tfrac56[n+n\mu(\gamma-1)-n^2/6]}.
\]

If \(\zeta\in[z_l,z_h]\), set \(b_0=2+(z_l+z_h)/2\), \(e_0=(z_h-z_l)/2\). The numerator is bounded by
\[
 \left(\sqrt{[b_0^2 C-2b_0(m-3)(2\gamma-3)+(2\gamma-3)^2]K+(m-4)R}
       + e_0\sqrt{CK}\right)^2.
\]
This follows by the triangle inequality in the Euclidean space of three-subsets. Inserting either bound on \(R\) leaves a positive linear coefficient of \(K\), checked separately for both choices, so \(K\le\gamma\mu\) may be used.

## Denominator and spectral intervals

Every squared pair overlap is at least \(l=\max(0,\gamma-1-(n-2)\mu)\) by the fixed row sum. Write \(e=e_2(S)\). Then \(e_l=6(1-\mu)\le e\le e_h=\min(16/3,6(1-l))\). For three nonnegative eigenvalues with sum 4 and given \(e\), the endpoint determinants occur at a repeated eigenvalue or a zero eigenvalue. In our ranges the smallest possible eigenvalue is positive. Indeed it is at least \(4/3-2\sqrt{16-3e_l}/3>0\) by Cauchy–Schwarz. With \(b_l=\sqrt{16-3e_l}/3\), \(b_h=\sqrt{16-3e_h}/3\), determinant lies between
\[
 D_l=(4/3-2b_l)(4/3+b_l)^2,\qquad D_h=(4/3+2b_h)(4/3-b_h)^2.
\]
These use the monotonic endpoint products as the variance changes. Since \(p^2=e+2ds\) and \(s^2=4+2p\), one substitution starting with \(s\ge\sqrt{4+2\sqrt{e_l}}\) gives an improved lower bound \(s_l\). Also \(s\le\sqrt{12}\) and \(d/s\le4/9\) by the arithmetic-geometric mean inequality on the three square-root eigenvalues. Thus one may take \(z_l=\sqrt{D_l/12}\) and \(z_h=\min(4/9,\sqrt{D_h}/s_l)\).

Cauchy–Binet gives \(H_T=\sum_{j<k\in T\setminus i}D_{ijk}\), where \(D_{abc}\) is the squared volume of three ray columns. Summing those three-ray volumes at a fixed \(i\) gives \(\gamma^2\) since the frame restricted to \(u^\perp\) has frame operator \(\gamma I_2\). Consequently \(H=\sum H_T=(m-2)\gamma^2\). Also \(\det S=H_T+D_J\), where \(D_J\) is the squared volume of the three rays excluding \(i\). Its sum over the \(N={m\choose3}\) subsets is \(\det(\gamma I-P_i)=\gamma^2(\gamma-1)\). Each triple determinant lies between \(d_l=\max(0,1-3\mu-2\mu^{3/2})\) and \(d_h=\min(1,1-3l+2\mu^{3/2})\), by expansion of the three-ray Gram.

For the uniform measure over \(N\) subsets, \(\operatorname{Cov}(H_T,\det S)=\operatorname{Var}(H_T)+\operatorname{Cov}(H_T,D_J)\ge-\operatorname{Var}(D_J)/4\). Therefore the mean determinant under weights \(H_T/H\) is at least
\[
 E=\frac{H+\gamma^2(\gamma-1)}N - \frac{(d_h-d_l)^2}{16H/N}.
\]
The chord for \(\sqrt{\det S}\) on \([D_l,D_h]\), together with \(s\le\sqrt{12}\), yields a lower bound on the weighted mean of \(\zeta\),
\[
 Z=\max\left(z_l,\frac{\sqrt{D_l}+(E-D_l)/(\sqrt{D_l}+\sqrt{D_h})}{\sqrt{12}}\right).
\]
Finally \(p-\zeta=\zeta+\sqrt{e+8\zeta+4\zeta^2}\). By Jensen for \(\zeta^2\), the denominator is at least
\[
 H[e_l+8Z+5Z^2+2Z\sqrt{e_l+8z_l+4z_l^2}].
\]
The [verifier](verify_equal_weights.py) uses standard-library rational intervals for every radical and operation, then checks \(b(1-3\,\mathrm{numerator}/\mathrm{denominator})>7/10\) at each stated bound. The same estimates bound every smaller coherence by using the fixed cutoff as an upper bound throughout.

The [global qutrit certificate](../fixedframe/paircover/Pair-cover.md) also covers unequal weights and higher coherences at 0.70.
