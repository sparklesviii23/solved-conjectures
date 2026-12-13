# Cost terms in the projected kernels

Use the resolution, notation, strict-loss assumption and positive tests in the [preceding proof](../qutrit-six-pure-support/Proof.md). Thus $Z=zz^*$ has trace one, $H=I-Z$, $B+\sum u_iP_i=I$, $BZ=0$, $A_iP_i=0$, $s_i=\operatorname{tr} A_i$, $x_i=\operatorname{tr}(ZP_i)$ and $s=\sum u_i$. Write $\alpha=20687/300000$. The ordinary index has five values. The previous binary calculation, before the arithmetic-geometric mean inequality, gives
$$
 x_i < 1-\alpha(3-4\alpha)-\alpha(1-\alpha)s_i-2\alpha(1-2\alpha)/s_i.
$$
Since $\sum u_i x_i=1$, on $s\le b$ the ordinary weighted price satisfies
$$
 0<S=\sum_i u_i s_i\le M=\frac{(1-\alpha(3-4\alpha))b-1}{\alpha(1-\alpha)} .
$$

## The mixed inequality

Write $h_i$ for a feature with real Gram kernel $K_{ij}=\operatorname{Re}(h_j^* h_i)$ from the list of six in the [kernel proof](../qutrit-six-pure-support/Proof.md#positive-kernels-on-the-perpendicular-plane). Use a common real inner product on complex vectors by taking real parts. Take linear combinations of geometric vectors $G_f=\sum f(u_i,x_i)h_i$ and additional vectors
$$
 C_F=\left(\sum_i u_i\operatorname{tr}(A_i F_{i,l})\right)_l .
$$
For each kernel the first kind of additional vector uses $F_{i,l}=g(x_i)h_{i,l}L$, where $L=I$ or $Z$. Two kernels also use the extra features described below. Take any real combination of the geometric vectors, denoted by $G$, and any real combination of the additional vectors, denoted by $C_F$. Then
$$
 0\le \|G+C_F\|^2
 \le \|G\|^2+2\operatorname{Re}(G^* C_F)+
 M\sum_i u_i\operatorname{tr}\left(A_i\sum_l F_{i,l}F_{i,l}^*\right).
$$
The same inequality holds with $F_{i,l}^*F_{i,l}$ in the last term. For each coordinate use Cauchy–Schwarz in the direct sum of Hilbert–Schmidt spaces with first vector $(\sqrt{u_i}A_i^{1/2})_i$, of squared norm $S$. Use second vector $(\sqrt{u_i}A_i^{1/2}F_{i,l})_i$ or $(\sqrt{u_i}F_{i,l}A_i^{1/2})_i$. This proves both orders, including singular costs.

The right side is linear in the ordinary costs apart from its constant geometric term. Therefore sum over a real positive semidefinite coefficient matrix by factoring it into real squares. The checker uses strictly positive definite matrices. In the average over the 20 ordered pairs $i\ne j$, restore the omitted diagonal by adding one fourth of its value to each of the four pairs starting at $i$. Purely single-index terms also carry a factor $1/4$. The common denominator 20 and the exchange of two orientations are as in the preceding proof.

## Extra vector features

Put $\eta_i=HP_i z$, $r_i=\|\eta_i\|^2=x_i(1-x_i)$. For the fourth and sixth kernels use $h_i=\eta_i$ and $h_i=\eta_i\otimes\eta_i$, respectively. Both admit a cost feature obtained by replacing the last factor by $HA_i z$. Write $D_i=1$ or $r_i$ for the squared norm of the common prefix. For $X=P_i$, $Y=P_j$, the restored mixed term with the geometric vector is the real part of
$$
  (\eta_j^*\eta_i)^e z^*YH A_i z,\qquad
  e=0\text{ or }1,\quad \eta_j^*\eta_i=\operatorname{tr}(ZYX)-x_iy_j,\quad y_j=\operatorname{tr}(ZY).
$$
The operator against $A_i$ is $(\operatorname{tr}(ZYX)-x_i y_j)^e(ZY-y_j Z)$ before taking its Hermitian part. Its diagonal pairing is $-D_i x_i\operatorname{tr}(ZA_i)$ since $P_iA_i=0$.

For the last tensor coordinate take an orthonormal basis $e_l$ of $H$ and compare $(e_l^*\eta_i)L$ with $ze_l^*$. Their trace pairings give precisely the old and new features. In the order $FF^*$ the last diagonal is $2D_i Z$, and the real cross entry against $A_i$ is $-D_i x_i\operatorname{tr}(ZA_i)$ for $L=I$ and zero for $L=Z$. Indeed the unsymmetrized cross term is $D_i L\eta_i z^*$. In the order $F^*F$ the last diagonal is $D_i H$, and the cross entry is $-D_i x_i\operatorname{tr}(ZA_i)$ in both cases since the unsymmetrized term is $D_i Lz\eta_i^*$. These formulas include the tensor prefix. The remaining entries use $K_{ii}L_1L_2$ with the respective real factors $g$.

## Additional weight terms and verification

In the second calculation for the last band we allow each column, scalar or conjugate normal in a geometric Gram block to be multiplied by $1,u,v,uv$. This keeps the block positive because the new polynomial vectors are used on both sides of the same positive coefficient matrix. The last two exponents are real and are unchanged by conjugation. This amounts to including all squares on these four weight functions and their products with the base features. The two degree-twelve calculations have no cost features or mixed powers inside their Gram columns. They use the six ordinary positive kernels from the previous proof.

All changes to the earlier exact verifier are explicit in [replay.py](replay.py). The scalar equality and nonnegative tests use degree three or four in $x$ according to the file. The Bernstein products, matrix positivity check, ternary corrections and residual deductions are those of the [preceding proof](../qutrit-six-pure-support/Proof.md#bernstein-coefficients-and-residual). For each data file, check a strictly positive lower bound for the final gap. The cost harmonic expansion has a separate [audit](audit.py) with Gaussian rational vectors.
