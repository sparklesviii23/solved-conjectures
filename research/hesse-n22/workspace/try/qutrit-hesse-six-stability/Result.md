# One six-label choice for all costs near Hesse

**Exact theorem.** Let \(X_0,\ldots,X_8\) be any nine rank-one qutrit projectors. For the standard Hesse projectors \(P_i\) define
\[
 d^2=\min_{U,\pi}\sum_{i=0}^8\left(1-\operatorname{tr}(X_{\pi(i)}UP_iU^*)\right),
\]
where \(U\) is unitary and \(\pi\) is a permutation. If \(d\le1/350\), there is a subset of six labels, chosen from the projectors alone, sufficient for every choice \(A_i\succeq0,\ A_iX_i=0\) at visibility
\[
        v_H+d/2000,\qquad v_H=(1+4\cos(\pi/9))/6.
\]
One can always choose a basis using three distinct labels within this subset. The sum of the three shifted losses is strictly negative when \(d>0\) and at least one cost on the subset is nonzero. No resolution of identity or prices are prescribed.

This strengthens the [six-label classification](../qutrit-hesse-six-labels/Result.md) by allowing the rays to vary, and adds a linear gain. The [nine-label local result](../qutrit-hesse-cone/Result.md) covers a larger neighborhood when the subset restriction is dropped. Neither theorem gives the unrestricted global result.

## 1. Selecting the subset

By compactness the minimum is attained. Work in a minimizing alignment. Let \(P_i=[p_i]\), \(Q_i=I-P_i\) and \(d_i^2=1-\operatorname{tr}(P_iX_i)\). Define \(Z_i=P_iX_iQ_i+Q_iX_iP_i\). The tuple \(Z\) lies in the real 36-dimensional space of Hermitian off-diagonal blocks relative to the \(P_i\). It is orthogonal to the common unitary orbit by first variation of the alignment. This orbit has dimension eight. Indeed a skew-Hermitian generator commuting with all the \(P_i\) has all nine rays as eigenvectors, necessarily with the same eigenvalue because every two overlap. They span the space.

For each of the 72 sufficient six-sets \(S\) use the positive distribution \(\lambda_{S,J}\) on its 17 polar bases. Set
\[
 M_{S,i}=\sum_{J\ni i}\lambda_{S,J}R_{J,i},\quad
 m_{S,i}=\operatorname{tr} M_{S,i},\quad
 G_{S,i}=Q_iM_{S,i}P_i+P_iM_{S,i}Q_i,
\]
with zero blocks outside \(S\). Write \(\alpha=(1-v_H)/3\). The compressed identities and the polar column fidelities give
\[
 M_{S,i}-\alpha m_{S,i}I=v_H m_{S,i}P_i+G_{S,i}.
\]
The following finite facts are checked exactly in [spectrum.py](spectrum.py) and [dual.py](dual.py).

1. The 72 tuples \(G_S\) sum to zero. They are orthogonal to the unitary orbit and have rank 28. Each \(m_{S,i}<3/5\) and \(\|G_{S,i}\|_F^2<1/50\).
2. Let \(L\) map a tuple \(Z\) to \(y_S=\langle G_S,Z\rangle\) with the real Hilbert–Schmidt inner product summed over labels. For \(K=LL^*\) there is a symmetric entrywise nonnegative matrix \(D\) with constant row sum \(3747/50<75\) and \(-KDK\succeq K\).

The rank shows that \(Z\) is in the range of \(L^*\). Writing \(Z=L^*q\) gives \(\|Z\|_F^2\le-y^TDy\). With \(m=\max y_S\), \(m\mathbf1-y\) is entrywise nonnegative. Expanding its quadratic form against \(D\) and using \(\sum y_S=0\) gives
\[
 \|Z\|_F^2\le-y^TDy\le5400m^2.
\]
Also \(\|Z\|_F^2=2\sum d_i^2(1-d_i^2)\ge 2(1-d^2)d^2\). Choose \(S\) attaining the maximum. Then
\[
 \langle G_S,Z\rangle\ge c d,\qquad c=0.0192.
\]
This choice does not use any of the costs.

## 2. First variations and an exact two-column improvement

Suppress \(S\) in the subscripts. For Hermitian tuples \(B\) on the six labels put
\[
 \mathcal L(B)^2=\sum_J\lambda_J\sum_{\{i,j\}\subset J}
 |\langle u_{J,i},(B_i-B_j)u_{J,j}\rangle|^2
\]
where \(u_{J,i}\) are the unit polar columns. This is the square of a seminorm. The common tuple \(Q\) is in its kernel. [station.py](station.py) verifies the two bounds
\[
 \mathcal L(B)\ge (7/80)\|B\|_F,\qquad
 \left(\sum_i\|B_iG_i\|_F^2\right)^{1/2}\le(7/10)\mathcal L(B)
 \tag{1}
\]
whenever \(B_i=Q_i B_i Q_i\) and \(\sum_i\operatorname{tr} B_i=0\).

For any given \(J\), one may rotate just two columns \(u_i,u_j\). Write \(h\) for their off-diagonal entry of \(A_i-A_j\). The exact decrease possible is the first diagonal entry of the compression of \(A_i-A_j\) minus its lesser eigenvalue. The product of this decrease and the distance to the greater eigenvalue is \(|h|^2\). Hence if every \(\|A_i\|\le M\) with \(M>0\), the decrease is at least \(|h|^2/(2M)\) by positivity of the costs. Choose the best pair, using that the maximum of three numbers dominates their mean. Averaging over \(J\), the total decrease is at least \(\mathcal L(A)^2/(6M)\). The labels and their shifts are unchanged.


## 3. Perturbing the costs

If all chosen costs vanish, every selected basis has zero loss. Otherwise let \(H_i=Q_i A_i Q_i\), and scale the costs to make \(\sum_i\operatorname{tr} H_i=12\). This normalization is possible because \(d_i<1\). Put \(B_i=H_i-Q_i,\ b=\|B\|_F,\ u=b/(1+b)\). Choose the phase of a vector on \(X_i\) so it is proportional to \(p_i+t_i\), where \(t_i\in Q_i\mathbb C^3\). Then
\[
 \|t_i\|=d_i/\sqrt{1-d_i^2},\qquad \sum_i\|t_i\|^2\le z^2 d^2,\quad z=1.001.
\]
Relative to \(p_i\) and its complement, the contact equation gives
\[
 A_i=\begin{pmatrix} t_i^*H_i t_i&-t_i^*H_i\\
                   -H_i t_i&H_i\end{pmatrix}.
\]
Thus \(\|A_i\|\le M=(1+b)/(1-d^2)\), and \(\operatorname{tr}A_i\le2M\).

For any Hermitian tuple \(E\), the inequality \(|s-t|^2\le2(|s|^2+|t|^2)\), summed in a polar basis, gives \(\mathcal L(E)^2\le\sum_i m_i\|E_i\|_F^2\). Indeed twice the sum of the off-diagonal moduli squared in one row is at most the squared Frobenius norm. Apply this to \(E=A-H\) to obtain
\[
 \mathcal L(A-H)^2\le(3/5)(1+b)^2(2z^2d^2+z^4d^4)
 \le(1.1)^2(1+b)^2d^2.
\]
With \(a=\mathcal L(A)/(1+b)\) and \(\kappa=7/80\), the triangle inequality and (1) now give
\[
 \kappa u\le\mathcal L(B)/(1+b)\le a+1.1d .             \tag{2}
\]

Let \(g_i=G_ip_i\), so \(\|g_i\|<1/10\). The weighted polar loss at \(v_H\) is the sum of \(v_Hm_i\,t_i^*H_it_i-2\Re(g_i^*H_it_i)\). The linear term from Section 1 is
\(-\langle G,Z\rangle=-2\sum_i(1-d_i^2)\Re(g_i^*t_i)\).
The remaining off-diagonal contributions have absolute sum bounded by
\[
 2zd\left(\sum_i\|B_i g_i\|^2\right)^{1/2}+zd^3/5
 \le (7/5)zd\,\mathcal L(B)+zd^3/5 .
\]
Here \(B_iG_i=(B_i g_i)p_i^*\). The diagonal contribution is at most \((3/5)(4/5)(1+b)z^2d^2\).

Now increase visibility by \(d/2000\). The added loss is at most \(2Md/2000\). Apply the two-column improvement and divide the resulting weighted loss by \(1+b\). Its upper bound is
\[
 -cd+cdu+0.49d^2+(7/5)zd(a+1.1d)+2.001d/2000-a^2/6.001.
\]
Use (2) to eliminate \(u\). Put \(L_0=(7/5)z+c/\kappa\). Completing a square in \(a\) gives the upper bound
\[
  -\bigl(c-2.001/2000\bigr)d+
    \bigl(0.49+1.1L_0+6.001 L_0^2/4\bigr)d^2
  \le -0.0004d .
\]
The scalar inequalities are verified by [constants.py](constants.py). At least one of the chosen bases therefore has the required loss.

## 4. Exact verification details

The construction uses the [cubic arithmetic and polar data](../qutrit-hesse-six-labels/Result.md). The Gram numerator \(N\) in spectrum.py has denominator \(16r^2D_0^2\), where \(r=6816\) is the weight denominator and \(D_0\) the squared norm of an unnormalized polar column in that calculation. Modular rank 28 gives 28 independent columns. The unitary-orbit constraint gives the matching upper bound. In [orbits.py](orbits.py) the twelve classes of ordered pairs of supports are obtained by affine permutations and swapping the supports. The three nonzero classes 1, 9 and 11 of the nonnegative matrix use row weights \(16.34,23.32,35.28\), spread uniformly over the class in each row. The rational checker verifies \(-KDK-K\) on the 28 selected columns. More precisely it tests the principal restriction to their indices. Since the selected columns of \(K\) span its image and both quadratic forms vanish on its kernel, that suffices.

In (1) the four coordinates per supported Hermitian block have diagonal Gram entries \(4,1,4,12\) and traces \(2,1,0,0\). To check the inequalities on the trace-zero space, a positive multiple of the square of the total trace is added to each test before elimination. For all 72 subsets the checker forms both \(24\times24\) matrices. Each entry is rounded using rational enclosures in the cubic field. A diagonal penalty of the matrix size times the entry error bounds the spectral norm of the rounding error. Fraction-free elimination certifies positive definiteness of the resulting lower matrices.

## Replay

Run from this directory, keeping the adjacent qutrit-hesse-local and qutrit-hesse-six-labels directories.

~~~sh
python3 -IS ../qutrit-hesse-six-labels/proof.py
python3 -IS spectrum.py
python3 -IS dual.py
python3 -IS station.py
python3 -IS constants.py
~~~

[Gram checks](spectrum.log) · [directional bound](dual.log) · [stationarity checks](station.log) · [scalar comparison](constants.log). The extra inverse trace in spectrum.py is diagnostic. Its decimal display is not used. [The floating search](bound.log) for orbit weights used NumPy and SciPy via python bound.py. The exact replay uses only the stored rational orbit weights.
