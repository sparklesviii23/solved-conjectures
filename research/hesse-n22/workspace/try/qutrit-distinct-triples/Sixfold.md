# A sixfold trace gap suffices at 601/800

**Exact, restricted dual exclusion.** Consider any qutrit contact system of at most nine labels. Write
\(P_i=|u_i\rangle\langle u_i|,\ \sum_i w_i P_i=I/3,\ w_i\ge0,\ Y_i\succeq0,\ Y_iP_i=0,\ s_i=\operatorname{tr}Y_i\).
For \(v=601/800=0.75125\), put \(a=(1-v)/3\).
If consecutive sorted traces have ratio at least six, a labelled orthonormal basis has
\[
  \sum_k (a s_{i_k}-\langle e_k,Y_{i_k}e_k\rangle)\ge0.
\]
The ratio concerns **dual cost traces**, distinct from the measurement weights. This rules out a class of separating witnesses. The unrestricted target remains open.

The proof refines the [fivefold projection argument](../qutrit-star-joint-0715/obstruction/Fivefold.md) by retaining the correlation between the projected mass and the cost of the default label. A separate pair estimate handles high total weight. All constants are checked in [verify_gap6.py](verify_gap6.py), using rational arithmetic. The matrix reductions below are analytic.

A zero trace wins by a constant assignment. Otherwise partition into nonempty low and high sets \(A,B\), let \(L=\max_A s_i,\ m=\min_i s_i,\ b=\sum_B w_j\), and assume \(\min_B s_j\ge6L\). If any binary assignment wins we are done. Otherwise assigning \(P_j\) to \(j\in B\) and the complementary plane to \(i\in A\) gives
\[
 z_{ij}=\operatorname{tr}(Y_iP_j)\le (1-2a)s_i-a s_j\le gL,\qquad g=1-8a.
\]

## High mass at most 159/200

If \(b=0\), plant any high ray and use the same low-label calculation below with the high plane absent. For \(b>0\), choose \(j\in B\) with probability \(w_j/b\) and plant its own ray. Write
\[
 \rho=b^{-1}\sum_B w_j P_j,\quad x=\lambda_{\max}(\rho),\quad
 e=\operatorname{tr}\rho^2,\quad t_j=\operatorname{tr}(P_j\rho),\quad Q_j=I-P_j.
\]
Here \(3bx\le1,\ \mathbb E t_j=e,\ e\ge x^2+(1-x)^2/2\).
The planted score is at least \(6aL\). In its plane use a qubit projective simulator at \(q=81649/100000<\sqrt{2/3}\), writing \(\beta=(1-q)/2\). Apply it to the compressed POVM with effects \(3w_i Q_j P_i Q_j\). The simulated effects are
\[
 3w_i[q Q_jP_iQ_j+\beta(1-u)Q_j],\qquad u=\operatorname{tr}(P_iP_j).
\]
A proof of the qubit input is included below.

Keep each low report. Its score divided by \(3w_i\) is
\[
 (a-\beta)(1-u)s_i+[\beta-(q+\beta)u]z_{ij}.
\]
This follows from \(Y_iP_i=0\). Since \(0\le z_{ij}/L\le\min(g,1-u)\), the second term is at least \(-fuL\), where
\[
 f=g(q-\beta g/(1-g)).
\]
Indeed the positive part of \((q+\beta-\beta/u)\min(g,1-u)\) increases up to \(1-g\) and then decreases since \(\beta/(1-g)^2<q+\beta\). At zero the bound holds directly. Parseval gives \(\mathbb E\sum_A w_i u=1/3-be\).

Relabel every high plane report to a fixed low label \(d\) with \(s_d=L\). Put \(G=Y_d/L,\ h_j=\operatorname{tr}(GP_j),\ z=\operatorname{tr}(G\rho),\ H=\mathbb E(t_jh_j)\). Then
\[
 H\le\min(xz,ge),\qquad
 \mathbb E\operatorname{tr}(GQ_j\rho Q_j)
 =z-2\operatorname{tr}(G\rho^2)+H\le z-2z^2+H.
\]
The first bound uses both \(h_j\le g\) and \(t_j\le x\). The last uses nonnegative variance in the state \(G\).
The high plane effect is \(3b[qQ_j\rho Q_j+\beta(1-t_j)Q_j]\). Its expected score divided by \(L\) is at least
\[
 3b[(a-\beta)(1-e)-q(z-2z^2+H)+\beta(z-H)].
\]
The constant part combines with the low reports to give \(2(a-\beta)\), since \(a<\beta\) and \(s_i\le L\) there. Hence the total expected score divided by \(L\) is at least
\[
 C-3bW,\quad C=6a+2(a-\beta)-f,\quad
 W=(q-\beta)z-2qz^2+(q+\beta)H-fe.
\]
For \(b=0\) the lower bound is \(C\).
Use \(H\le\lambda xz+(1-\lambda)ge\) with \(\lambda=47/100\). Set \(D=f-(1-\lambda)(q+\beta)g>0\) and \(k=93/1000\). For \(p=(x,z)^T\),
\[
 W-kx\le -D/2+(D-k,q-\beta)p-\tfrac12 p^T
 \begin{pmatrix}3D&-\lambda(q+\beta)\\-\lambda(q+\beta)&4q\end{pmatrix}p.
\]
The matrix is positive definite. The checker maximizes the right side over the whole plane by completing the square, obtaining \(U\). Since \(3bx\le1\), the score ratio is at least \(C-k-3(159/200)\max(U,0)>1/500\).

## High mass at least 159/200

Rescale costs so \(m=1\). Put \(T=\sum w_i s_i\), \(S=\sum w_i^2s_i\). Then
\[
 T\ge1+5b,\qquad S\ge (\sum w_i\sqrt{s_i})^2/9\ge(1+(2.449-1)b)^2/9.
\]
Sample an ordered pair with probability \((3/2)w_iw_j(1-u)\). Its marginals are \(w_i\). Use the two polar columns in their plane, assigning the normal to a minimum-trace label. Given the first ray, the mean normal projector is \((I-P_i)/2\), since the projected second ray has that mean after normalization by the pair law. Thus the unconditional normal mean is \(I/3\), giving score \(-v/3\).

In the plane each polar column makes half the discrepancy angle \(\arcsin\sqrt u\) with its ray, by symmetric orthogonalization. The cost for the first label is therefore \(\ell(u) z_{ij}/(1-u)\), with \(\ell(u)=(1-\sqrt{1-u})/2\) and now \(z_{ij}=\operatorname{tr}(Y_i P_j)\) for all pairs. The expected plane cost is
\(3\sum_{i\ne j} w_iw_j\ell(u)z_{ij}\), including zero contributions at coincident rays.
Take the tangent \(Bt+J\) of the concave function \((1-1/\sqrt{1+t})/2\) at \(t=1/(0.769)^2-1\). Substituting \(t=u/(1-u)\) gives
\(\ell(u)z_{ij}\le B u s_i+J z_{ij}\) since \(z_{ij}\le(1-u)s_i\).
Summing and excluding the diagonal, the score is at least
\[
 (2a-B-J)T+3BS-v/3.
\]
Both coefficients are positive. Substitution at \(b=159/200\) gives a lower bound greater than \(1/2000\).

## Qubit input

For completeness, write any qubit witness matrices as \(d_i I+r_i\cdot\sigma\) with real three-vectors. Shift them by a common scalar so the maximum projective value is zero. Then \(R_i=-d_i\ge0\) and \(|r_i-r_j|\le R_i+R_j\) by the optimal choice of measurement axis. The balls centered at \(qr_i\) of radii \(R_i\) have a common point. If one radius is zero this is immediate. Otherwise minimize \(\max_i |y-qr_i|^2/R_i^2\), with optimum \(t^2\). At the minimizer the active gradients have zero in their convex hull. Rescale their coefficients by \(1/R_i^2\) and normalize, retaining at most four active centers by Carathéodory. Thus \(y=\sum p_i qr_i\). The variance identity gives
\[
 t^2\sum p_i R_i^2\le q^2\sum_{i<j}p_ip_j(R_i+R_j)^2
 =q^2[\sum p_i R_i^2+(\sum p_iR_i)^2-2\sum p_i^2R_i^2]
 \le (3q^2/2)\sum p_iR_i^2.
\]
The last step uses Cauchy twice and at most four centers. Hence \(t\le1\), and the traceless matrix \(y\cdot\sigma\) dominates all depolarized witnesses. Pairing with any POVM gives value at most zero. Separation proves the required simulability.
