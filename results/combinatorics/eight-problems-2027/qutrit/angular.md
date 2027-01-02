# Completing the four-outcome contact inequality

**Theorem (computer-assisted proof draft).** The universal four-outcome projective simulation visibility for qutrits equals $V_*$, the algebraic number specified in [the merged-flag theorem](four.md). Its value starts $0.83079597291900137315043436900531726268$. See also the [separate equality argument](equality.md).

The merged-flag witness proves the upper bound. For the lower bound follow [the reduction](reduction.md), including its four-ray input. The argument below certifies every remaining geometry using just two ordinary labels and the distinguished label $f$. It has three parts.

1. For each geometry there is a pair whose radii, real angle and imaginary part belong to one of 26 specified regions.
2. On these regions except a small patch, matrices interpolated from rational data give nonpositive shifted loss for **all** compatible prices and complementary cost matrices.
3. At the critical patch an analytic deformation of the [planar construction](planar.md) supplies the matrix inequality with no rounding of $V_*$.

Only the arithmetic checks use a computer in this argument. Both the mathematical reductions and the verifier code warrant independent review.

## Which pairs suffice

Use the notation of the reduction. For two ordinary labels $i,j$ write $d=-\Re(e_i^*e_j)$ and $k=|\Im(e_i^*e_j)|/\sqrt{1-d^2}$. The case of a zero denominator is absent because $T$ has full rank and the three transverse directions have a positive real linear dependence. To see that $k$ is the same on all three pairs, take a real orthonormal basis of their real span, using the real part of the Hermitian product as the scalar product. The imaginary part on this plane is a fixed multiple of its oriented area form.

Each row of `bands.txt`, divided by 1000, gives $(d_0,P,K,L,H)$. A row covers a pair when
$$
d\ge d_0,\qquad k\le K,\qquad r_i r_j\le P,\qquad
\min(r_i,r_j)\le L,\qquad \max(r_i,r_j)\ge H .
$$
We record the exact geometry test to make the finite coverage independently auditable.

Parameterize $z=1+st$, with $s,t\in[0,1]$, possible by the triangle inequality for the lengths $z,1,t$. Put $x=r_1,y=r_2,w=1/r_3$. The starting box for $(s,t,k,x,y,w)$ is
$$
[0,1]^3\times[.658,6.1]^2\times[0,1.52].
$$
Zero $w$ is a bounding endpoint only. From the cosine law the three negative cosines are respectively
$$
1-\frac{(1-s^2)t^2}{2z},\qquad
\frac{s+(1+s^2)t/2}{z},\qquad
-s+(1-s^2)t/2 .
$$
The first is at least $1/2$. For a box, use interval bounds on these expressions and $N=z/x+1/y+tw$. The single terms of $T\preceq I_2$ imply $x\le N/z$, $y\le N$ and $w\ge t/N$. Tighten the box by these bounds. Test the first pair and, if a positive lower bound for $w$ is available, the other two against every row. Each successful test uses simultaneous conservative bounds throughout the box.

For an additional exclusion, fix $s,t,k$. The matrix $T$ increases in the positive semidefinite order when any radius increases. The numerator is a positive sum increasing in each radius, while the denominator $N$ decreases. Hence use **lower** endpoints for $x,y$ and the reciprocal of the **upper** endpoint for $w$ as the third radius. Only $s,t,k$ remain interval variables for this test. At these radii bound the trace $B$ and determinant $D$ of the reduction. To avoid a zero denominator at an endpoint use
$$
D=\frac{(1-k^2)(1-s^2)zt}{N^2}
\frac{(2+st)^2-t^2}{4z^2}
\big(txy+(x+zy)r_3\big).
$$
Any of the following strict comparisons excludes the box.

* $B>1.381$.
* $B>1+D$, implying the largest eigenvalue exceeds one.
* $B>.762$ and $D+.381^2>.381 B$, implying the smaller eigenvalue exceeds $.381$.

The last two tests follow from the characteristic polynomial.

The checker `angular_geometry.cpp` uses nonnegative fixed-point products and quotients rounded outwards at scale $10^9$ with 128-bit intermediates. Each right-hand side and left-hand side is rounded in the unfavorable direction. It bisects remaining boxes through both closed halves. All 8,180,735 nodes passed. Stopping cutoffs in the code are failures, so they cannot certify a box.

The rounding functions use floor for a lower bound and ceiling for an upper bound. Inputs to the product or scaled quotient are signed 64-bit integers. Their product plus a positive divisor minus one fits signed 128-bit arithmetic, and each cast back to 64 bits is range checked. For clarity, in real units the endpoints satisfy $z\le 2$, $.32<N<6.1$, $x,y\le 6.1$. The upper endpoint $W$ of $w$ is checked to be at least $.0001$ when used as a reciprocal, so both approximations to $1/W$ are below $10001$. A positive lower endpoint when used is at least $10^{-8}$, so the third radius in the pair tests is bounded by $10^8+1$. The largest pair product is then below $7\cdot10^8$. In the determinant upper bound the factor $((2+st)^2-t^2)/(4z^2)$ is at most $9/4$, and even using $.1$ as a lower bound for $N$ gives $D<10^8$ from $2(9/4)(6.1^2+18.3\cdot10001)/.1^2$ with room for rounding. Other additions, small constant multiples and differences of scaled endpoints stay below $10^{18}$ in absolute value, including intermediate bounds in the trace and the bisection. The signed lower bound for the third cosine is used only in comparisons.

## Parametrization and local matrix inequality

Order a qualifying pair by increasing radius. By the Gram matrix of its two unit transverse directions, a unitary on the transverse plane and possibly simultaneous complex conjugation permit writing the contact rays as
$$
\psi_s=(1,q_s(u+si),q_s v(u-si))^T,\qquad s\in\{+1,-1\},
$$
where $i$ denotes the imaginary unit,
$$
u=\sqrt{\frac{1-d}{1+d}},\quad v=\sqrt{\frac{1-k}{1+k}},\quad
q_s=\frac{r_s^{\rm orig}}{\sqrt{(1+u^2)(1+v^2)}}.
$$
Here $r_s^{\rm orig}$ means the original radius before this change of coordinates. The negative real part of the normalized transverse inner product is $d$, and the absolute imaginary part is $k\sqrt{1-d^2}$. The bands imply
$$
3/8\le q_+\le 13/8,\quad q_+\le q_-\le4,\quad 0\le u\le23/32,\quad 0\le v\le1.
$$
These bounds follow from $d_0\ge.33$, $P\le2.5$ and $r_s^{\rm orig}\ge.658$.

Choose two positive semidefinite matrices $C_s$ of trace $t_s$ and two positive semidefinite matrices $T_s$ of common trace $e$, with $e+t_++t_-=1$. Require
$$
T_f=eI-T_+-T_-\succeq0.
$$
By the trace-one observation in [the cyclic argument](cyclic.md), the triple $T_+,T_-,T_f$ realizes the three distinct labels with total probability $e$. A spectral decomposition of $C_s$ gives a binary experiment using one ordinary column and two copies of $f$, with probability $t_s$. If $A\le\alpha$, it suffices to check
$$
(T_f)_{11}-Ae+\sum_s((1-2A)t_s-(C_s)_{11})\le0,
$$
$$
B_s^*F_sB_s\succeq0,\qquad F_s=A(e+t_s)I-T_s-C_s,\quad
B_s=\begin{pmatrix}
-q_s(u-si)&-q_s v(u+si)\\
1&0\\
0&1
\end{pmatrix}.
$$
Indeed $B_s$ spans $\psi_s^\perp$, so these are precisely the tests of the complementary cost coefficients. The flag price is normalized to one. The inequalities are homogeneous, allowing unnormalized experiments of positive total mass as well.

## Bernstein atlas

Use $A=16920402707/300000000000<\alpha$ outside the critical patch. To verify a box in $(q_+,q_-,u,v)$, take one rational record at each of its 16 corners. Interpolate the matrices by the product of the four linear endpoint weights. Positivity, all trace equalities and the flag test pass to the interior by convexity. For the remaining tests fix $s$ and one endpoint of the opposite radius. Then $B_s$ and $F_s$ are each affine separately in all three remaining variables. The matrix polynomial $B_s^*F_s B_s$ has degree at most three in each.

Specifically, label the eight face corners by binary triples $a$. Denote their matrices by $B_a,F_a$. For each $j\in\{0,1,2,3\}^3$ compute
$$
H_j=\sum_{a+b+c=j} B_a^* F_b B_c
$$
with coordinatewise sums. On expanding the interpolants the polynomial is the sum of these matrices multiplied by $\prod_i x_i^{j_i}(1-x_i)^{3-j_i}$, with coordinates rescaled to the unit cube. These scalar weights are nonnegative. Thus positivity of all 64 matrices suffices. The polynomial is affine in the opposite radius, so the two faces suffice. The checker multiplies in two stages using 27 intermediate coefficients. Every matrix comparison uses integers, clearing common positive denominators.

The file `cells.bin` contains 79,307 rational vertex records obtained by numerical semidefinite optimization, rounded and tested independently. It includes a coverage tree with 16,224 interpolated boxes. To check skipped boxes the verifier substitutes lower and upper endpoints in the monotone expressions for the radius constraints, $d$, $k$, and the five inequalities for each band. A box can be discarded only when every band is excluded, or when it lies in the critical patch below and every band with $d_0<1/2$ is excluded.

The binary file uses little-endian integers. First comes a four-byte unsigned vertex count. Each vertex consists of 34 signed eight-byte entries, all divided by $10^{13}$. These give $T_+,T_-,C_+,C_-$ in this order. A Hermitian record stores the diagonal, the three upper off-diagonal real parts, and the three upper off-diagonal imaginary parts in lexicographic order. Omit the third diagonal for each $T_s$, since $e=1-t_+-t_-$ determines it. Four preorder trees follow for contiguous intervals of $u$ cut at $0,1/2,634803334274/2^{40},11/16,23/32$. A one-byte node reads as follows.

* 0 requests the skipped-box test.
* 1 through 4 bisect that coordinate at a common dyadic cut, rounded down on the $2^{-60}$ grid, then check both children.
* 5 requests interpolation using 16 zero-based four-byte unsigned vertex indices in lexicographic corner order.

The checker `angular_cells.cpp` requires completion of every tree and exact end of file. GMP handles the integer matrix products.

## The critical patch

The remaining 24 boxes require only
$$
.6264\le q_s\le .6272,\quad .57725\le u\le 1/\sqrt3,\quad 0\le v\le .001 .
$$
The angular upper bound follows from the exclusion of every band with $d_0<1/2$. Here $A=\alpha$ exactly. Put
$$
\chi=(u+i)/\sqrt{1+u^2},\quad r_s=q_s\sqrt{1+u^2},\quad \epsilon_s=r_s v .
$$
Thus the plus contact is $(1,r_+\chi,\epsilon_+\overline\chi)^T$, and the minus contact takes the conjugate phases. The planar radii $r_s$ lie in $[.72325,.72425]$. We start with the critical-patch construction of [the planar proof](planar.md), writing $r_s=R+h+s k'$ with $R=\sqrt{b_*}$. The symbol $k'$ here denotes a half-difference of radii, unrelated to the imaginary part parameter above. In particular $|h|\le.00055$, $|k'|\le.0005$.

For each sign work in coordinates conjugated for the minus sign. This convention is for the formulas only. Conjugate the minus data back before assembling an experiment. Let $(f_1,f_2,f_3)^T$ be that sign's ordinary column of the planar ternary basis **before** dephasing the line. In terms of the planar proof this is
$$
\operatorname{diag}(1,(1+5im)/(1-5im),1)
\frac{a+ij\overline a}{\sqrt{1+j^2}},\qquad m=sk',\quad j=21m/4 .
$$
Write $f=(f_1,f_2)^T$, $l=f_3$. The binary mass $t$ and error $e_s$ are exactly those of the planar proof at the worse phase $\pi/3$. Its unit binary column at the actual phase, and the orthogonal column, are
$$
b=(a_0,c_0\chi)^T,\qquad b'=(-c_0,a_0\chi)^T,\qquad
a_0=\frac{\sqrt{1-e_s}+r\sqrt{e_s}}{\sqrt{1+r^2}},\quad
c_0=\frac{r\sqrt{1-e_s}-\sqrt{e_s}}{\sqrt{1+r^2}},
$$
where $r=r_s$, $\epsilon=\epsilon_s$. To avoid conflict with the planar notation, $a_0,c_0$ here refer only to these binary amplitudes.

**Ternary adjustment.** Use the same ternary basis, but replace the fair random sign on its third coordinate by a common random sign of mean $-2.65 R v$. This is in $[-1,1]$. Put $\tau=-2.65R/r$, so the mean is $\tau\epsilon$ for either label. The upper planar block of the ordinary contribution is unchanged, and its upper-right block is now $\tau\epsilon f\overline l$. The first diagonal entry at the label $f$ for the distinguished outcome is also unchanged.

**Binary adjustment.** Define
$$
w=(r,-\chi)^T,\qquad M=ff^*+tbb^*-\alpha(1+t)I_2,
\quad
G=\frac{\chi w^*M e_1-\tau w^* f\overline l}{t w^* b}
$$
where $e_1$ is the first coordinate vector. The denominator is positive since $w^*b=\sqrt{e_s(1+r^2)}$. Put $D_0=-5/2$, $L_0=.088$, $H=\epsilon^2$, $s_0=1+D_0 H$. Replace the old binary matrix by the rank-one matrix
$$
C'=t s_0\,P\left(\begin{pmatrix} b+L_0 H b'\\ \epsilon\overline G\end{pmatrix}\right).
$$
Here $P(x)=xx^*$ without normalization. Use its trace as the new mass. The absolute scale is immaterial as we can normalize the final positive mixture. The trace and the planar block change respectively by $H\Delta t$ and $H\Delta C$, with
$$
\begin{aligned}
\Delta t&=t[D_0+|G|^2+(L_0^2+D_0|G|^2)H+D_0L_0^2H^2],\\
\Delta C&=t[D_0bb^*+s_0 L_0(b b'^*+b'b^*+L_0 H b'b'^*)].
\end{aligned}
$$
The change of the flag cost per sign is $H((1-2\alpha)\Delta t-\Delta C_{11})$.

**Complementary matrix.** A basis for the orthogonal complement of the contact consists of $(w,0)$ and $(\epsilon,0,-\overline\chi)^T$. Compress the ordinary contribution minus $\alpha$ times its trace times the identity, so the goal is negative semidefiniteness. The original bottom-right entry of this shifted matrix was zero by $|l|^2=\alpha(1+t)$. In the new compression the coefficient of order one in $\epsilon$ in the off-diagonal entry cancels by the choice of $G$. More explicitly, define
$$
\begin{aligned}
K&=\Delta C-\alpha\Delta t I_2,\\
P_0&=\tau f\overline l+t s_0 G (b+L_0 H b'),\\
D_w&=w^* K w,\\
D_v&=M_{11}+t s_0 |G|^2-\alpha\Delta t
       -2\Re(\overline\chi (P_0)_1)+H K_{11},\\
O&=w^* K e_1-\overline\chi\,tG(D_0 w^*b+L_0s_0w^*b').
\end{aligned}
$$
Direct block multiplication gives the compression
$$
\begin{pmatrix}
w^*Mw+H D_w & \epsilon H O\\
\epsilon H \overline O & H D_v
\end{pmatrix}.
$$
By the planar proof $w^*Mw\le0$ at the actual phase. The checker `check_lift.py` proves
$$
(1-2\alpha)\Delta t-\Delta C_{11}<0,\qquad
D_w<0,\qquad D_v<0,\qquad D_w D_v>H|O|^2 .
$$
It uses the enlarged box $u\in[.57725,.57736]$, $H\in[0,10^{-6}]$ and subdivides $h,m,u$ into 1,243 cells with outward rounding. This proves both ordinary matrix conditions and the flag test, including $H=0$ without division by $H$. Thus every remaining pair has a nonpositive-loss experiment, completing the lower bound.

## Replay of the nonplanar part

Run from the qutrit folder on 64-bit Linux with Python 3.10+, GCC and the GMP C++ development library. The earlier merged-flag, planar and four-ray checks are separate.

~~~sh
python3 -IS check_lift.py
g++ -std=c++17 -O3 angular_geometry.cpp -o /tmp/qutrit-geometry
/tmp/qutrit-geometry
g++ -std=c++17 -O3 angular_cells.cpp -lgmpxx -lgmp -o /tmp/qutrit-cells
/tmp/qutrit-cells
~~~
