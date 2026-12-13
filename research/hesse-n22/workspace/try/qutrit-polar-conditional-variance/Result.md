# A global root-mean-square bound for biased qutrit costs

**Exact computer-assisted theorem.** Let at most nine positive $p_i$ resolve $\sum_i p_i P_i=I/3$ with unit rays $P_i=[r_i]$ in complex dimension three. Write $Q_i=I-P_i$. For positive semidefinite costs $A_i=Q_i A_i Q_i$, let $s_i=\operatorname{tr}A_i$ and let $b_i$ be the gap between the two eigenvalues on the plane. For any common reference $s_*>0$ put
\[
 \sigma^2=\sum_i p_i\big[(s_i/s_*-1)^2+(b_i/s_*)^2\big],\qquad
 \nu=\sum_{i,j}p_ip_j\operatorname{tr}(P_iP_j)^2-1/6.
\]
Use the Hesse visibility $v_H=(1+4\cos(\pi/9))/6$, $\alpha=(1-v_H)/3$, $T=3+6v_H$.

For three independent samples with Gram matrix $G$, put $D=\det G$, $U=(\operatorname{tr}\sqrt G)^2$. Write $x,y,z$ for the three squared pair overlaps and $s=x+y+z-3/4$. Define
\[
 R_0=D(U-T)-\frac{T(T-6)}{3(T-2)}(D-3/8)+\frac{s}{T-2}+\frac{s^2}{25},
 \qquad R=\mathbb E[D R_0]\ge0 .
\]
Then the following condition suffices for the qutrit contact inequality at $v_H$.
\[
 \boxed{\quad 9\sigma^2\le\nu+R.\quad}                                      \tag{1}
\]
In particular $\sigma\le\sqrt{\nu}/3$ suffices. For each independent triple take the ordinary polar basis, in the sampled order, and assign each column its corresponding label. If $R_i$ denotes the projector on that column, then
\[
 \mathbb E D^2\sum_{\text{three slots }i}
 \left(\operatorname{tr}(A_iR_i)-\alpha s_i\right)\le0 .
\]
Singular triples contribute zero. Since $\mathbb E D=2/9$, some independent triple wins. No cost-adapted rotations are required here.

This is a sufficient condition for arbitrary geometry with a restriction on costs. The unrestricted Hesse theorem remains open. The [earlier mean absolute bound](../qutrit-volume-coercivity/Result.md) has linear dependence on $\nu$ for equal prices. It may do better for concentrated errors. The new estimate gives square-root dependence and also uses $R$, which can be positive at zero design defect. In checking (1) one can minimize $\sigma^2$ over $s_*$ by setting $s_*=\mathbb E(s_i^2+b_i^2)/\mathbb E s_i$ when $\mathbb E s_i>0$.

## Replay

The proof uses the [two-variable sign check](Signs.md), the elementary arithmetic below and the earlier [polar estimate](../qutrit-volume-coercivity/Result.md). Python 3.10+ suffices with assertions enabled.

~~~sh
python3 -IS ../qutrit-volume-coercivity/verify.py
python3 -IS verify.py
python3 -IS constants.py
~~~

[Sign log](proof.log) · [arithmetic](constants.log). The optional [direct numerical audit](audit.log) uses NumPy and SciPy via `python3 audit.py`. It compares the scalar expansion with 80,000 direct polar computations including near-singular matrices. The exploratory fits in sample.py, mean.py and reduce.py play no role in the sign proof.

## 1. Conditional cancellation

Rescale costs so $s_*=1$. For a marked first ray $i$, denote the other two draws by $j,k$. All two-dimensional matrices below act on $Q_i$. Put
\[
 Y_j=Q_iP_jQ_i,\quad z_j=Q_iP_j r_i,\quad
 B=Y_j+Y_k,\quad C=z_jz_k^*+z_kz_j^*,\qquad L_i=Q_i R_i Q_i .
\]
Write $\operatorname{tf}$ for removing half the plane trace times its identity. On traceless Hermitian two by two matrices use the norm $|M|=\sqrt{2\operatorname{tr}(M^2)}$, equal to the eigenvalue gap. Use the fixed constants $a,c$ from [Signs.md](Signs.md), with $0<a<.162$ and $-.018<c<0$.

The conditional reference matrix has the bound
\[
 \left|\mathbb E_{j,k}D\operatorname{tf}(aC+cB)\right|
 \le t\,d(t),\qquad t=\sqrt\nu,\qquad
 d(t)=\begin{cases}.01&t\le .075,\\ .081t+.000224/t&t>.075.\end{cases}       \tag{2}
\]
In particular $d(t)\le .034$ for $0\le t\le\sqrt{1/6}$.

To see this, condition on $i,j$ and use $\mathbb E_k D=(1-x)/3$ with $x=\operatorname{tr}P_iP_j$. Thus $\mathbb E_{j,k}D\operatorname{tf} B=-\tfrac23\operatorname{tf}H$ with $H=\mathbb E_j(x-1/4)Y_j$. Put $h=4\|H\|_F^2$. The contribution from $cB$ is bounded by $.0085\sqrt h$ since $|\operatorname{tf}H|\le\sqrt2\|H\|_F$.

Let $m=\mathbb E_j(1-x)z_j$ and let $N$ have columns $\mathbb E_j z_j(Y_j)_{ab}$ for all ordered plane indices $a,b$. Since $D=(\operatorname{tr}Y_j)(\operatorname{tr}Y_k)-\operatorname{tr}(Y_jY_k)$,
\[
 \mathbb E_{j,k}DC=2(mm^*-NN^*).
\]
The gap of a positive matrix is at most its trace. Also
\[
 h+4\|m\|^2+4\|N\|_F^2\le\nu .
\]
Indeed $\mathbb E_j P_j^{\otimes 2}-I_{\rm sym}/6$ on the symmetric square has squared Frobenius norm $\nu$. Split the symmetric square by the number of plane factors, zero, one or two. The middle diagonal block is $2H$. The middle-to-first off-diagonal block has squared norm $2\|m\|^2$ since $\mathbb E_j z_j=0$. The middle-to-last block has squared norm $2\|N\|_F^2$ using ordered tensor coordinates on the two plane factors. Both off-diagonal blocks occur twice in the norm.

The left side of (2) is therefore at most $.0085\sqrt h+.081(t^2-h)$. For $t>0$ divide by $t$ and maximize $.0085u+.081t(1-u^2)$ on $0\le u\le1$. This maximum is nondecreasing in $t$, and completing the square bounds it by $.081t+.000224/t$. Evaluate the latter at $.075$ for the small interval and use convexity up to $.409$ for the remaining cap. At zero both contributions vanish.

## 2. Variance and the total loss

Use the following estimates proved in Sections 1–4 of the [determinant-squared calculation](../qutrit-volume-coercivity/Result.md).
\[
 \mathbb E D\sum_{\rm pairs}(x-1/4)^2\le\nu-\tfrac92\nu^2,\qquad
 \Lambda=\mathbb E D^2(U-T)\ge(\tfrac14+15\nu^2)\nu+R.
\]
The first follows from the diagonal and off-diagonal Cauchy estimate there. For the second, retaining the nonnegative remainder in its equation (5) adds exactly $R$ to the lower bound $3\nu\,\mathbb E D^2$, and $\mathbb E D^2\ge1/12+5\nu^2$.

Let $Z_i$ be the direct sum of a scalar and a traceless matrix,
\[
 Z_i=\left(D(\operatorname{tr}L_i-2\alpha),
 \operatorname{tf}(DL_i-aC-cB)\right).
\]
The [pointwise estimate](Signs.md) and exchangeability give
\[
 \mathbb E D\|Z_i\|^2\le .023(\nu-\tfrac92\nu^2)+.18R .
\]
Since $\mathbb E_{j,k}D=2/9$ at every mark, conditional Cauchy and (2) bound the root mean square over $i$ of
$\mathbb E_{j,k} D^2(\operatorname{tr}L_i-2\alpha,\operatorname{tf}L_i)$ by
\[
 C_*=\sqrt{\tfrac29(.023(\nu-\tfrac92\nu^2)+.18R)}+t\,d(t).
\]
In the normalized costs, $|\operatorname{tf} A_i|=b_i$. The trace pairing of two traceless parts is bounded above by half the product of their norms. For the reference costs $Q_i/2$, the three polar fidelities sum to at least $U/3$ by Cauchy on the diagonal of $\sqrt G$. Thus the full expected adjusted cost divided by three is at most
\[
 -\Lambda/18+\tfrac12\sigma C_* .                                          \tag{3}
\]
This also gives the stronger directly computable test $9\sigma C_*\le\Lambda$.

For (1), it remains to show $3\sqrt{\nu+R}C_*\le(\tfrac14+15\nu^2)\nu+R$. At $\nu=0$ this is $.6 R\le R$. Otherwise set $y=R/\nu$ and $k=.0715$, so $k^2>2(.023)/9$. After division by $\nu$, use
\[
 \sqrt{(1+y)\big(k^2(1-4.5t^2)+.04 y\big)}
 \le k(1-2.25t^2)+y(k/2+.04/(2k)).
\]
This is the arithmetic-geometric mean bound with scaling $k$. Also $\sqrt{1+y}\le1+y/2$. The resulting coefficient of $y$ is at most $3(k/2+.04/(2k)+.034/2)<1$. For $t\le.075$ use $3(k+.01)<1/4$. Otherwise replace $.000224/t$ by $.003$. The remaining inequality
\[
 3(k(1-2.25t^2)+.081t+.003)\le1/4+15t^4
\]
holds even after bounding $15t^4$ below by its tangent at $1/8$. The resulting quadratic difference has negative discriminant and positive leading coefficient. All these comparisons are in [constants.py](constants.py).
