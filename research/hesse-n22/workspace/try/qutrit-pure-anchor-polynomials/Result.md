# One rank-one cost suffices at visibility 0.79313

Let \([v]=vv^*\) for a unit vector. Set
\[
 V=\frac{79313}{100000},\qquad \alpha=\frac{1-V}{3}=\frac{20687}{300000},\qquad
 v_H=\frac{1+4\cos(\pi/9)}6.
\]
Then \(V>v_H\). Indeed \(T=3+6v_H\) is the root of \(T(T-6)^2=24\) in \(T>6\), and the polynomial increases there.

**Theorem (exact, computer-assisted).** Let \(E_i\succeq0\) be any finite qutrit resolution of \(I\) and let \(A_i\succeq0\) satisfy \(A_i E_i=0\). Suppose there is one available rank-one cost \(A_0=t[e_0]\), \(t>0\). This cost may be one of the \(A_i\), or an additional label with zero effect. Write \(s_i=\operatorname{tr}A_i\). There is an orthonormal basis \(u_1,u_2,u_3\) and a labeling using at most two ordinary labels in addition to label 0 with
\[
 \sum_{j=1}^3 \bigl(\langle u_j,A_{\ell(j)}u_j\rangle-\alpha s_{\ell(j)}\bigr)<0.
\]
Labels may repeat and label 0 may be omitted. There is no bound on the number of effects, and the other costs can be arbitrary on their permitted subspaces.

**Application to N22.** At any visibility \(0<v\le V\), a strictly separating contact game cannot have a zero or rank-one active cost. Consequently every nonzero effect of any optimizing resolution for such a separator has rank one. This excludes every higher-rank active effect, including a rank-two effect of arbitrarily small trace. The case in which every active cost has rank two remains open at \(v_H\).

For clarity, let \(G_i\) be an arbitrary tuple of Hermitian separating matrices with the projective side minimizing the functional. Write \(\alpha_v=(1-v)/3\). Minimizing the noisy functional over all resolutions is the semidefinite program with costs \(vG_i+\alpha_v\operatorname{tr}(G_i)I\). Its dual maximizes \(\operatorname{tr}Y\) subject to \(Y\preceq vG_i+\alpha_v\operatorname{tr}(G_i)I\). The identity resolution with equal shares is strictly feasible. Complementarity gives \(A_i=vG_i+\alpha_v\operatorname{tr}(G_i)I-Y\succeq0\) and \(A_iE_i=0\). On a labeled basis the sum of shifted losses at \(v\) equals \(v\) times the excess of the projective functional above \(\operatorname{tr}Y\). Strict separation makes every such sum positive. Zero cost allows a constant assignment of loss zero, and rank-one cost contradicts the theorem since \(\alpha_v\ge\alpha\). An effect of rank at least two would force one of these two cases. This assertion concerns the optimizer of a separating functional. It does not assert simulability from the mere presence of a higher-rank effect in an arbitrary input resolution.

There is also a quantitative exclusion. Let the two positive eigenvalues of an active cost be \(s(1-\delta),s\delta\), in descending order. Replace that cost by \(s(1-2\delta)[e]\), where \(e\) is the upper eigenvector. The shifted replacement at \(V\) dominates the original shifted cost at \(v\) whenever
\[
 \delta\le\frac{V-v}{1+2V}.
\]
Indeed on both positive eigenvectors the difference divided by \(s\) is \(\alpha_v-\alpha-(1-2\alpha)\delta\), and on the kernel it is \(\alpha_v-\alpha+2\alpha\delta\). Thus a strict separator must violate this bound for every active cost.

## Proof of the theorem

### 1. Independent draws

Keep the marked cost available. Split every nonzero ordinary effect spectrally, including the marked effect if present, with the original cost on each piece. Write the resulting effects as \(3p_i[q_i]\). Then \(\sum p_i=1\) and \(\sum p_i[q_i]=I/3\). Every assignment pulls back to the original labeling. A zero ordinary cost wins by using it along \(e_0\) and assigning the other columns to the anchor. Hence assume positive prices.

Suppose all permitted bases have nonnegative loss. For one ordinary label set \(s=s_i/t\) and \(x=|\langle e_0,q_i\rangle|^2\). The binary assignment with that label once and the anchor twice gives
\[
 \frac{1+s-\sqrt{(1-s)^2+4sx}}{2}\ \ge\ \alpha(2+s).
\]
To see this, increase \(A_i/t\) to \(s(I-[q_i])\) and minimize over its column using the smallest eigenvalue of \(s(I-[q_i])-[e_0]\). Squaring and using the arithmetic-geometric mean inequality yields
\[
 x\le 1-\alpha(3-4\alpha)-\alpha(1-\alpha)s-2\alpha(1-2\alpha)/s
 \le 1-\alpha(3-4\alpha)-2\alpha\sqrt{2(1-\alpha)(1-2\alpha)}
 < 637415/10^6 <16/25.
\]
The two strict numerical comparisons are rational checks in [algebra.py](algebra.py).

Choose phases once and write \(q_i=\sqrt{x_i}e_0+\sqrt{1-x_i}\,w_i\) with \(w_i\) unit in the horizontal plane \(e_0^\perp\). If \(x_i=0\) fix any representative. Set \(h_i=\sqrt{1-x_i}e_0-\sqrt{x_i}\,w_i\) and let \(\eta_i\) be a unit horizontal vector perpendicular to \(w_i\). Represent \(A_i\) in \((h_i,\eta_i)\) by
\[
 D_i=\begin{pmatrix}a_i&c_i\\\overline{c_i}&b_i\end{pmatrix}\succeq0,\qquad s_i=a_i+b_i.
\]
For a random label with distribution \(p\),
\[
 \mathbb E x_i=1/3,\quad \mathbb E\sqrt{x_i(1-x_i)}w_i=0,\quad
 \mathbb E(1-x_i)[w_i]=I_2/3.                                      \tag{1}
\]
Use two independent draws \(i,j\), allowing equality.

### 2. A score of nonpositive mean

Define \(r=\langle w_i,w_j\rangle,\ p(x)=2x/(637415/10^6)-1\), and \(k_i=(t,a_i,b_i)\). The baseline score \(H_0\) uses the [435 integers](../qutrit-pure-symmetric-cone/coeff.json) in units of \(10^{-10}\). The following specifies the order of its terms. The [tensor construction](algebra.py) and the [expanded formula](ring.py) are checked for exact equality.

For each Chebyshev polynomial \(T_0,\ldots,T_4\), multiply the following list by \(T_m(p(x_i))\). Add the reversed list with \(i,j\) interchanged. Use the first 135 coefficients on these sums.

* Form the products of \((t^2,ta_i,tb_i,a_i^2,a_i b_i,b_i^2,|c_i|^2)\) with
  \((x_j-1/3,\sqrt{x_j(1-x_j)}\Re r,(1-x_j)(|r|^2-1/2))\), varying the second index fastest.
* Append products of \((\sqrt{x_j(1-x_j)}\Re(c_i\eta_i^*w_j),(1-x_j)\Re(c_i\eta_i^*w_j\bar r))\) with \(k_i\), varying the price index fastest.

Each term has zero expectation by (1), conditioning on its first label. For the last contraction use \(\eta_i^*w_i=0\).

Subtract the remaining 300 coefficients, all nonnegative, times real Gram entries between the two independent draws. For a list of vectors use the list itself, then for each pair of indices \(m>n\) in lexicographic order append \(u_m-u_n,u_m+u_n\). Write \(C=\bar c_i\eta_i,\ w=w_i,\ M=[w]-I_2/2\). Form the three lists
\[
 (k_i w,C),\qquad (k_i M,Cw^*+wC^*),\qquad
 (k_i(w\otimes w), C\otimes w+w\otimes C).
\]
Here \(k_i\) generates three entries by scalar multiplication. Append a copy scaled by \(p(x_i)\) to each four-entry list **before** forming differences and sums. This gives \(3\cdot64=192\) Gram entries. These vectors do not depend on the phase of \(\eta_i\).

For \(m+n=3,\dots,6\) in this order, and \(n=0,\dots,\lfloor(m+n)/2\rfloor\) in increasing order, take the normalized symmetric tensor of \(m\) copies of \(w\) and \(n\) copies of \(\widetilde w=(-\bar w_2,\bar w_1)\). Multiply this unit tensor by the three entries of \(k_i\) and form the nine profiles including sums and differences. This gives another 108 Gram entries. The tensor inner product is
\[
 \sum_{\ell=0}^n {m\choose\ell}{n\choose\ell}
 r^{m-\ell}\bar r^{n-\ell}(|r|^2-1)^\ell .
\]
Indeed, sum the distinct placements of the \(n\) perpendicular factors and divide by the square root of the number of placements. For any one placement on the left, the terms with \(\ell\) exchanged positions give the stated coefficient. The product of the two cross inner products is \(|r|^2-1\). This formula also shows horizontal unitary invariance.

**Necessary correction.** The baseline score is negative on a feasible local tuple. See [the exact obstruction](obstruction.py) and [its log](obstruction.log). Use the unique \(z=z(x)\in[0,1/2]\) with \(\sqrt x=2z/(1+z^2)\). Define
\[
 \chi(z)=
 \begin{cases}
 0&z<7/16,\\
 3/4&7/16\le z<57/128,\\
 1&57/128\le z\le1/2.
 \end{cases}
\]
The corrected score is
\[
 H=H_0-\tfrac15 \chi(z(x_i))\chi(z(x_j))\,b_i b_j\,\Re(r+r^2).       \tag{2}
\]
This subtracts squared means of two more vectors, \(\chi(z(x_i))b_i w_i\) and \(\chi(z(x_i))b_i w_i\otimes w_i\), with coefficient \(1/5\). Independence gives \(\mathbb E\Re\langle U_i,U_j\rangle=\|\mathbb E U_i\|^2\) for each Gram term, so
\[
                         \mathbb E H\le0.                            \tag{3}
\]
No continuity at the two cut points is required. Both adjacent formulas are certified there.

### 3. Necessary local matrices

Relabel the two ordinary slots 1 and 2. In this section \(C_i=A_i-\alpha s_i I\) for slots 0,1,2. A binary assignment using \(i\) once and \(j\) twice gives
\[
 B_{ij}=C_i-C_j+Vs_j I\succeq0,\qquad i\ne j.
\]
There are a traceless Hermitian matrix \(Y\) and three real \(g_i\) summing to zero such that
\[
 L_i=C_i-Y-g_i I\succeq0.
\]
Indeed minimize \(\sum_i\operatorname{tr}(C_iF_i)\) over positive semidefinite \(F_i\) of trace one summing to \(I\). Its extreme points are projective. If one effect has rank one, the other two act on its orthogonal plane, sum to the identity there and commute. Their simultaneous diagonalization gives a mixture of projective bases. If all three ranks are at least two, the real dimension of the supported traceless perturbations is at least nine and the sum constraint has dimension at most eight. Both signs of a sufficiently small nonzero kernel perturbation preserve positivity. This rules out extremality. Compactness and the hypothesis on bases imply a nonnegative optimum. Strict primal feasibility at \(I/3\) in each slot gives an attained dual certificate \(C_i\succeq Y+g_i I\) with \(\operatorname{tr}Y+\sum_i g_i\ge0\). Move the scalar part of \(Y\) into the \(g_i\), then decrease a \(g_i\) if necessary. This argument also applies if two slots carry the same label.

Write the nineteen real coordinates as
\[
 X=(t,a_1,b_1,\Re c_1,\Im c_1,a_2,b_2,\Re c_2,\Im c_2,
 k,l,m,n,o,p,r_0,s,g_0,g_1),\qquad
 Y=\begin{pmatrix}
 k&m+in&o+ip\\
 m-in&l&r_0+is\\
 o-ip&r_0-is&-k-l
 \end{pmatrix}.
\]
The following 63 matrix-valued homogeneous quadratic forms \(T_j(X)\) are positive semidefinite under the hypothesis.

* Use \(\det D_1,\det D_2,D_1\otimes D_2,D_1\otimes\bar D_2,tD_1,tD_2\).
* For each ordered \(B_{ij}\), use its second exterior power and its multiples by \(t,a_1,b_1,a_2,b_2\).
* For each \(L_i\), use its second exterior power, \(tL_i\), and its tensor products with \(D_1,D_2\).
* Use the three unordered products \(\operatorname{tr}L_i\operatorname{tr}L_j\) and six ordered matrices \((\operatorname{tr}L_i)L_j\), \(i\ne j\).

The second exterior powers use the ordered pairs of coordinate indices \((1,2),(2,0),(0,1)\). Their positivity follows by diagonalizing the underlying matrix. The other tests use only products of nonnegative scalars and positive semidefinite matrices, tensor products and conjugation.

### 4. Four real parameters

Apply a common horizontal unitary, choose the phases of the complements and conjugate all coordinates if needed. The gauge is
\[
 w_1=(1,0),\quad\eta_1=(0,1),\quad
 w_2=(r,e),\quad\eta_2=(-e,\bar r),\quad
 r=h(\sigma v+iu),
\]
with \(h^2+e^2=v^2+u^2=1\), all four scalar components nonnegative and \(\sigma\in\{-1,1\}\). The parameterization includes \(h=0\) and \(e=0\). All costs remain free in their plane coordinates. Equations (1) were applied before fixing this gauge. Each real score term is invariant under the change. Interchanging the ordinary slots preserves the score, so it suffices to take \(x_1\le x_2\).

Let \(S(z)=2z/(1+z^2)\), \(C(z)=(1-z^2)/(1+z^2)\). Use \(z_1,z_2\in[0,1/2]\) and \(z_3,z_4\in[0,1]\) with
\[
 (\sqrt{x_i},\sqrt{1-x_i})=(S(z_i),C(z_i)),\quad
 (h,e)=(C(z_3),S(z_3)),\quad (v,u)=(C(z_4),S(z_4)).
\]
Then \(z_1\le z_2\). The coefficient \(\delta=\chi(z_1)\chi(z_2)/5\) in (2) is constant on each of four regions.

### 5. Certified local bound and contradiction

For every parameter tuple in this domain the [certificate](certificate) gives positive semidefinite matrices \(Z_j\) such that the following real symmetric matrix \(R\) is positive definite.
\[
 X^\top R X=H(X)-10^{-4}X^\top X-\sum_{j=1}^{63}\operatorname{tr}(Z_j T_j(X)).
\]
The matrices \(Z_j\) are multilinear interpolants on individual boxes. Neighboring boxes need not agree. The [verification details](Replay.md) derive the rational coefficient enclosures and the integer positivity tests. The proof checks all required root boxes and every leaf in their subdivision trees.

| Region | \(\delta\) | Root boxes | Vertex records | Leaves | Matrix controls |
|---|---|---:|---:|---:|---:|
| \(z_1\le7/16\) | 0 | 4,480 | 98,298 | 42,784 | 55,448,064 |
| both between \(7/16\) and \(57/128\) | \(9/80\) | 128 | 956 | 187 | 242,352 |
| \(7/16\le z_1\le57/128\le z_2\) | \(3/20\) | 128 | 2,046 | 497 | 644,112 |
| both at least \(57/128\) | \(1/5\) | 128 | 4,821 | 1,282 | 1,661,472 |
| Total | | 4,864 | 106,121 | 44,750 | 57,996,000 |

All products under the trace are between positive semidefinite factors, hence have nonnegative trace. For every pair this gives \(H(X)\ge10^{-4}t^2>0\). Taking expectations contradicts (3) and proves the theorem.

## Replay and status

Use Python 3.10 or later. Exact replay needs the adjacent directories [qutrit-pure-anchor-trace-witness](../qutrit-pure-anchor-trace-witness) and [qutrit-pure-symmetric-cone](../qutrit-pure-symmetric-cone) in the same checkout. No numerical solver is used. The fast replay and the separate arithmetic audit compile an integer backend using a C++20 compiler supporting signed 128-bit integers. Run from this directory.

~~~sh
python3 -IS algebra.py
python3 -IS obstruction.py
CHECK_WORKERS=6 python3 -IS replay.py
CHECK_WORKERS=4 python3 -IS audit.py
~~~

See the [algebra log](algebra.log), [obstruction log](obstruction.log), [complete fast replay](exact-all.log) and [independent arithmetic checks](audit.log). A slower alternative to the fast replay uses only the Python standard library and arbitrary-precision integers.

~~~sh
CHECK_WORKERS=6 python3 -IS standalone.py
~~~

The [numerical discovery](Replay.md) used local semidefinite programs to choose the multipliers. No floating-point positivity, mesh extrapolation or solver status enters the proof. This is a computer-assisted mathematical proof. It has not been formalized in Lean.
