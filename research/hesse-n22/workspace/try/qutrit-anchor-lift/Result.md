# A distinguished minimum trace and an interval at three quarters

**Exact computer-assisted result.** Consider \(n\le9\) rank-one contacts on complex three-space, with \(\sum p_iP_i=I/3\), \(p_i>0\), \(A_i\succeq0,\ A_iP_i=0,\ s_i=\operatorname{tr}A_i\). Mark any one minimum trace, with index 0. If
\[
 17/100\le p_0\le37/200,\qquad 3s_0\le\sum_i p_i s_i ,
\]
then some orthonormal basis with projectors \(R_b\) and labels \(j_b\), allowing repeats, has
\[
 \sum_b(\alpha s_{j_b}-\operatorname{tr}(A_{j_b}R_b))\ge0,\qquad
 \alpha=(1-V)/3,\quad V=3/4 .
\]
This excludes a region for strict dual separators in the [contact reduction](../qutrit-joint-envelope/Result.md). Other weights and trace ranges are unrestricted within this region. A second fixed-parameter result replaces the two assumptions with \(p_0=17/100,\ \sum_i p_i s_i=5s_0/2\) and uses \(V=37/50\). A simpler version gives \(73/100\) at that same point. The scope of each result depends on the dual costs.

## Replay

Keep the sibling experiments in place. From this directory use Python 3.13 or a compatible interpreter, with the standard library only.

~~~sh
D="$PWD"
cd "$(mktemp -d)"
python3 -IS "$D/liftcheck.py" "$D/av3.gz"
python3 -IS "$D/region.py" "$D/av3.gz" "$D/band3.json"
python3 -IS "$D/audit2.py" "$D/av3.gz"
python3 -IS "$D/audit_region.py" "$D/av3.gz"
python3 -IS "$D/liftcheck.py" "$D/v74.gz"
python3 -IS "$D/audit2.py" "$D/v74.gz"
E="$D/../qutrit-anchor-weights"
python3 -IS "$E/theorem.py" "$E/check73.gz"
python3 -IS "$E/audit.py" "$E/check73.gz"
~~~

The [fixed](av3replay.log) and [interval](replay3.log) checks use [integer data](av3.gz) and [rational lower bounds](band3.json). The latter checks 960 inequalities with net margin \(819036173610127046961921/3078632557772800000000000\) in certificate units. [Moment and corruption tests](av3audit.log) and [independent transport computations](audit_region.log) are additional diagnostics. The negative net in a mutation test belongs to a deliberately corrupted file. See also the [37/50 replay](v74.log), [73/100 replay](../qutrit-anchor-weights/replay.log) and [numerical experiments](Search.md). The proof below supplies the mathematical reduction for the finite arithmetic checks.

## 1. Two sums of local inequalities

A zero trace wins immediately with a constant assignment. Assume strict loss on every labelled basis, set \(s_0=1\) by scaling, write \(a=p_0,\ Z=P_0,\ \rho=1-a,\ M=\sum_{i>0}p_i s_i,\ T=M+a\), and pad the remaining list to eight labels with copies of a contact at probability zero. Here \(p_i\le1/3\). Assigning a ray to its own label and its complement to another gives \(s_i\le R s_j\) with \(R=1/\alpha-2\). Thus \(1\le s_i\le R\) and \(1\le T\le R\).

Use \(X=P_i,\ Y=P_j,\ x=\operatorname{tr}(XY),\ r=2x-1\), and \(\mathrm{Herm}(B)=(B+B^*)/2\). For any Hermitian L let
\[
 l=(\operatorname{tr}XL,\operatorname{tr}YL,\operatorname{Re}\operatorname{tr}XYL).
\]
Write \(\mathcal L_{ij}(L)\) for the contractions with \(A_i\) of the nine operators
\[
 (I l,Y l,L,\mathrm{Herm}(YL),\mathrm{Herm}(YXL))
\]
multiplied by \(r^h\), concatenated for \(h=0,1,2\). Let \(b_{ij}\) be the contractions of \((I,Y)r^h\) for \(h=0,1,2,3\). Compression to the complement of X throughout is permitted. With a vector t and polynomial \(U(x)=u_2r^2+u_3r^3\), put
\[
 \Phi_{ijk}=t\cdot(\mathcal L_{ij}(P_k-I/3),b_{ij})+s_k U(x).
\]
The six orders sum to \(F_{ijk}\). Section 2 gives \(F_{ijk}\le e_o(s_i+s_j+s_k)\) on **every** triple, including triples containing the mark.

For a pair of ordinary labels write \(p=p_i,q=p_j,u=9p,w=9q\). Put
\[
 D_{ij}=(p+q)I/3-pX-qY,\qquad
 D_{i0}(a)=(p+a)I/3-pX-aZ .
\]
By completeness, the sum of \(p_k\Phi_{ijk}\) over the remaining six ordinary labels is
\[
 G_{ij}=t\cdot(\mathcal L_{ij}(D_{ij}-a(Z-I/3)),(\rho-p-q)b_{ij})
 +(M-ps_i-qs_j)U(x).
\]
Use \(W_{ij}\) for the sum of **both** orientations of the following expression. It has ordered leading term \(-uw G_{ij}\). Add free linear combinations of the following four lists, with the same coefficients across labels.

1. For each of \(d=(i,0),(0,i)\), use
\[
 \big(uw[(\rho-p)\mathcal L_d(P_j-I/3)-\mathcal L_d(D_{i0}(a))],
      u[7w-9(\rho-p)]b_d/10\big).
\]
2. With \(x_i=\operatorname{tr}(XZ)\), use \(uw[(\rho-p)s_j-(M-p s_i)](2x_i-1)^h\) for \(0\le h\le3\).
3. Use coefficients \(\gamma_1,\ldots,\gamma_4\) on
\[
 9(p-\rho/8,\ p x_i-(1/3-a)/8,\ p\operatorname{tr}(A_0X)-1/24,\ p s_i-M/8).
\]
4. For each d in the first list use \(u[w\mathcal L_d(P_j-I/3)-(9/7)\mathcal L_d(D_{i0}(a))]\). Add \(u[ws_j-(9/7)(M-p s_i)](2x_i-1)^h\) for the four powers.

Finally add \(\delta u s_i\) to the ordered term. Constants independent of local costs stand for multiples of \(s_0\). The [base arrays](../qutrit-anchor-weights/forms.py) omit list 4 and U. The [additional arrays](lift.py) insert the coefficients of U and list 4 immediately before delta.

Lists 1, 2 and 4 sum to zero over the seven choices of j for each i, since \(\sum_{j\ne0,i}p_j(P_j-I/3)=D_{i0}(a)\). List 3 sums to zero over i, using \(\sum_{i>0}p_i\operatorname{tr}(A_0 P_i)=1/3\). Hence for \(S=\sum_{0<i<j<k}p_i p_j p_k F_{ijk}\),
\[
 \sum_{0<i<j} W_{ij}=-81 S+63M\delta. \tag{1}
\]
The independent rational tests verify this cancellation directly on two frames.

## 2. Local verification with variable weights

The [Gram checker](../qutrit-anchor-weights/theorem.py) uses the [operator algebra](../qutrit-trace-sos/algebra.py) of the [projected Gram proof](../qutrit-projected-sos/Result.md). Integer entries are divided by a common positive scale. Each lower triangle is checked by fraction-free elimination with positive pivots. A Gram block uses monomials in inner products times columns, conjugate cross products, or scalars times I, with nonnegative multipliers from Gram minors. Products are represented as a scalar times I plus a linear combination of unit-vector outer products. The adjugate identity for the three columns eliminates multiples of the determinant, even for dependent columns. Then the sum of absolute coefficients bounds the norm. For compression to the complement of a ray discard outer products with this ray on either side. The geometry powers in these files fit below the packed base 16. The degree parameter is at most ten and traces, projection by a ray in the capacity term and adjugate reductions keep degrees at most twelve.

For a nonnegative block H the four uses are as follows.

* T contributes a ternary effect H at its label i and the loss operator \(H-\alpha\operatorname{tr}(H)I\).
* B contributes \((1-2\alpha)\operatorname{tr}(H)I-H\) at i and \(H-\alpha\operatorname{tr}(H)I\) at j. Each spectral component assigns the singleton to j and its complement to i.
* S contributes H at i, a nonnegative cost.
* For a scalar block times I, R contributes the scalar times \(s_i-\kappa_{ij}s_j\), with \(\kappa_{ij}=1/R\) except when j is the distinguished minimum in W, where it is one.

The ordinary check symmetrizes over all three slots. In W the two ordinary slots can be exchanged together with u,w. The [families](../qutrit-anchor-weights/theorem.py) use factors \(uw,u,uw(3-u),u(3-u),u^2,1,3-u\) with Gram rows additionally multiplied by 1, u or w as indicated there. These factors are nonnegative on the whole square. The [lifted checker](liftcheck.py) also uses nonnegative monomials times scalar blocks multiplying
\[
 (M-\rho)-p(s_i-1)-q(s_j-1),\qquad
 R\rho-M+p(s_i-R)+q(s_j-R).
\]
These are nonnegative by summing the six omitted traces. Another allowed term is \(s_c\operatorname{tr}(H(I-3aZ-3pX-3qY))\) for any of the three slots c. It is nonnegative by completeness. The interval check **drops both omitted-trace terms** and recomputes the residuals. It keeps the capacity term only for actual anchor weight at least the reference value.

Write \(T_i\) for the raw ternary effects and \(Y_i\) for the sum of the target operator (F or W), loss operators and slacks. Work separately on each weight monomial, or just the constant for F. Let
\[
 V_0=\sum_i T_i,\quad K_i=(2\operatorname{tr}V_0-3\operatorname{tr}T_i)I-3V_0,\quad
 h=\max_i\|K_i\|_{\rm bd}/9 .
\]
Add \(K_i/9+hI\) to each effect coefficient. These increments are positive semidefinite. The original effect polynomial is positive semidefinite after evaluation, as is the corrected one because all monomials used are nonnegative. The corrected effects have equal traces and sum to this trace times I. Thus they form a nonnegative mixture of bases. Indeed, after normalization an extreme trace-one triple must have a rank-one effect since otherwise the supported traceless perturbations have at least nine real dimensions against eight sum constraints. A rank-one effect is a projector, leaving complementary diagonalizable effects on its plane. Zero common trace contributes zero.

Consequently the corrected loss and slacks have nonnegative total contraction. With \(Q_i=I-P_i\) the upper error for slot i and this monomial is
\[
 e_i=\|Q_i(Y_i+(K_i-\alpha\operatorname{tr}(K_i)I)/9)Q_i\|_{\rm bd}+Vh .
\]
This proves the F bound using the largest slot error, and the W bound using separate errors \(e_{jk,c}\) on \(u^j w^k s_c\). Keep \( (j,k)=(0,0),(1,0),(2,0),(1,1),(2,1)\) plus reflected terms for unequal powers.

Write \(N_0=8,\ B_0=8R\) and for \(h>0\) use \(N_h=9\cdot3^{h-1}\rho,\ B_h=9\cdot3^{h-1}M\). These bound the ordinary sums of \(u^h\) and \(u^h s_i\). An upper bound D on the sum of all W is the sum over retained powers of the dot product of their three errors with
\((B_jN_k,N_jB_k,N_jN_k)\), halved for equal powers by symmetry. Also \(S\le e_o \rho^2M/2\). Thus the fixed point is proved whenever
\[
 63M\delta-81e_o\rho^2 M/2-D>0 .
\]

## 3. Transport across an interval

Fix the coefficients of the certificate at \(A=17/100,\ B=283/100,\ C=A+B\), using reference A and B in place of a and M in W. The local upper bound stays valid for \(a\ge A\) after removing the two trace slacks as above, since \(I-3AZ-3pX-3qY\succeq0\). The actual frame still determines the sum.

Define \(G_i^*\) to be the sum of \(\Phi_{i0j}+\Phi_{0ij}\) over the other ordinary j with weights \(p_j\). It uses \(D_{i0}(a),\ \rho-p,\ M-p s_i\) for the centered ray, total mass and total third trace. Define \(H_i\) by starting with \((a-A)G_i^*\) and adding the reference lists 1, 2 and 4 summed over j and divided by \(81p\), extending polynomially at zero. Explicitly for each d the two parts of list 1 become
\[
 (1-A-p)\mathcal L_d(D_{i0}(a))-(\rho-p)\mathcal L_d(D_{i0}(A)),\qquad
 7(A-a)b_d/10.
\]
List 2 becomes \(((1-A-p)(M-p s_i)-(\rho-p)(B-p s_i))(2x_i-1)^h\). List 4 becomes the difference of the two centered-ray vectors at a and A and the powers times \(M-B\). Use their respective coefficients as before.

Write \(C_0=63[M\delta+(A-a)(\gamma_1+\gamma_2)+(M-B)\gamma_4]\). Now
\[
 \sum_{0<i<j} W_{ij}^{A,B}
 =-81S+C_0+81\left[\sum_{i>0}p_i H_i+
 (A-a)\sum_{0<i<j}p_ip_j F_{ij0}+
 (T-C)\sum_{i\ne j>0}p_ip_j U(x_{ij})\right]. \tag{2}
\]
Indeed \(G^{A,B}_{ij}-G^{a,M}_{ij}=(a-A)\Phi_{ij0}+(C-T)U(x_{ij})\). Completing the two orders involving the marked third to all six introduces the term \((a-A)G_i^*\). The remaining constants follow by summing list 3. This proves (2).

In a rectangle use \(\bar\rho=1-a_{\min},\bar M=T_{\max}-a_{\min}\) for the two upper bounds in Section 2. Add \(81(a_{\max}-A)e_o\bar\rho(\bar M+\bar\rho/2)\) to the error budget for the term in \(F_{ij0}\). This uses the upper bound on F because \(A-a\le0\). Absorb the U term into the rows by subtracting
\[
 |T-C|(|u_2|+|u_3|)(\bar\rho-p)
\]
from each \(H_i\).

Here are the exact lower checks in [region.py](region.py). In \(H_i\) put \(s=s_i,\ x=x_i,\ y=\operatorname{tr}(A_iZ)/s,\ z=\operatorname{tr}(A_0X)\). These rows are affine in each of \(p,s,y,z\) individually. Check the endpoints of \([0,1/3],[1,R],[0,1-x],[0,1-x]\) respectively. What remains has degree at most four in x and bidegree at most (2,1) in a,T, except for the absolute value, for which the endpoint chord is an upper bound. These degree claims follow directly by substitution. For example, with \(h=(p+a)/3\) the nine normalized entries on ordering \(i,0\) are
\[
 (l',y l',h-ay,(h-a)y,-axy),\quad l'=(h-p-ax,h-px-a,-2hx).
\]
For each of the six Bernstein coefficients in a,T the table supplies an affine lower bound \(L_0+L_1 s+L_2x+L_3 z\) for the penalized row. Check the five Bernstein coefficients on each half of the unit x interval by exact interpolation. All Bernstein basis functions are nonnegative and sum to one. The weighted sum of the lower bound is
\[
 L_0\rho+L_1M+L_2(1/3-a)+L_3/3 .
\]
It is affine, so use its minimum at the rectangle corners. Multiply by 81, add the corresponding coefficient of \(C_0\), and subtract the error budget. The positive minimum in the replay contradicts (2) and the upper bound on the sum of W. No discretization of the contact frame is required.
