# Arbitrary strengths and all spectra at a near-design optimum

**Theorem, exact and computer-assisted.** Let $W_i\succeq0$ be a nonempty finite family of qutrit scores of rank at most one. Let $Y$ minimize $\operatorname{tr}Y$ subject to $Y\succeq W_i$ for all $i$. Suppose an optimal **unnoised** measurement can be refined into at most nine positive slots $3p_iP_i$, with unit-ray projectors $P_i$ satisfying
$$
 \sum_i p_i P_i=I/3,\qquad
 \nu=\sum_{ij}p_i p_j(\operatorname{tr}P_iP_j)^2-1/6\le 1/10000 .
$$
Then for $v_H=(1+4\cos(\pi/9))/6$,
$$
 \max_{\text{labelled bases}}\sum_i\operatorname{tr}W_i R_i
 \ge \max_{\text{POVMs}}\sum_i\operatorname{tr}W_i\big(v_HE_i+(1-v_H)\operatorname{tr}(E_i)I/3\big).
$$
A common Hermitian shift of the scores makes no difference to the comparison. The conclusion is strict for nonscalar $Y$ of rank at least two.

For example, start with any qutrit SIC, or any of the resolving frames above, and any $Y\succ0$. Take
$$
 W_i=\frac{Y P_i Y}{\operatorname{tr}(Y P_i)} .\tag{1}
$$
Arbitrary additional positive rank-one scores below $Y$ are allowed. Conversely, when $Y$ is invertible the active scores have form (1) by complementary slackness. The theorem leaves unrestricted qutrit N22 open.

## Exact checks

Run from this directory. The standard library suffices. The first two commands check the previously proved edge cases.

~~~sh
python3 -IS ../qutrit-adjugate-prices/verify.py
python3 -IS ../qutrit-ellipsoid/verify.py
python3 -IS verify.py
python3 -IS audit.py
~~~

[The main log](proof.log) checks 4,225 noisy majorants and 4,672 terminal rectangles including the edge cases. [The independent quadratic check](audit.log) tests the same majorants and rejects all 4,225 scaled-down versions in both implementations. The table [mesh64.txt](mesh64.txt) has integer entries. Floating calculations have no role in accepting it.

## 1. Spectral normalization and the noisy upper bound

The zero family is immediate. The [near-scalar theorem](../qutrit-adjugate-prices/Result.md) covers $\|3Y/\operatorname{tr}Y-I\|_F\le1/5$. The [plane theorem](../qutrit-ellipsoid/Result.md) covers the last eigenvalue at most $217/2500$ times the second, including singular matrices. In the latter region with second eigenvalue positive, (1) of the plane theorem gives a basis score strictly above the largest possible individual trace, which is at most the top eigenvalue. Convexity of the optimum in visibility then gives strict comparison at the smaller $v_H$. The rank-one case can have equality.

In the rest of the proof take $v=793129/1000000>v_H$, $\alpha=(1-v)/3$, $q=v+\alpha$. The optimal noisy score is nondecreasing in visibility by composing depolarizing maps. Write the eigenvalues as $(1,t,tr)$ up to scale, $0<t,r\le1$. With $\sigma=Y/\operatorname{tr}Y$ put
$$
 f=\operatorname{tr}\sigma^2,\quad e=(1-f)/2,\quad H=\operatorname{adj}\sigma/e,\quad n=\operatorname{tr}H^2 .
$$
In the eigenbasis,
$$
 \sigma=\operatorname{diag}(1,t,tr)/(1+t+tr),\qquad
 H=\operatorname{diag}(tr,r,1)/(1+r+tr).
$$
Here $tr=t\cdot r$. Both matrices have trace one, $\operatorname{adj}H=(1-n)\sigma/2$ and $\det\sigma=e^2(1-n)/2$.

At each vertex of the spectral mesh we upper bound the noisy optimum by $\sum d_j$ in units where the top eigenvalue of $Y$ is one. Let $y_j$ denote the entries of $(1,t,tr)$ and put $p_j'=|u_j|^2$ for a unit vector $u$. For the probe $P=uu^*$, $D_v(P)=vP+\alpha I$, the score on any label is bounded by the top eigenvalue of $D_v(P)^{1/2}Y D_v(P)^{1/2}$ since $W_i\preceq Y$ and its rank is at most one. This eigenvalue equals that of $\alpha Y+vY^{1/2}PY^{1/2}$. To bound it by $l=\sum p'_j d_j$ with all $d_j>\alpha\max y_j$, it suffices to show
$$
 v\sum_j p'_j\frac{y_j}{l-\alpha y_j}\le1 .
$$
For fixed $l$ this is linear on the probability simplex cut by one affine equation, so it suffices to test the three edges. On edge $i,j$, $d_i\ge qy_i,d_j\ge qy_j$ and the strict $\alpha\max y_j$ bound ensure $l$ is at least half the trace of the two-dimensional block, by checking its two endpoints. Its characteristic polynomial at $l$ is
$$
 l^2-l[\alpha(y_i+y_j)+v(p'_i y_i+p'_j y_j)]+\alpha qy_i y_j .
$$
With $s_i=d_i-qy_i$ the coefficients in $(p'_i)^2,p'_i p'_j,(p'_j)^2$ are
$$
 a=s_i(d_i-\alpha y_j),\quad
 m=s_i(d_j-\alpha y_i)+s_j(d_i-\alpha y_j)-\alpha q(y_i-y_j)^2,\quad
 c=s_j(d_j-\alpha y_i).
$$
They satisfy $a,c\ge0$. Nonnegativity on the edge is equivalent to $m\ge0$ or $m^2\le4ac$. This is [the vertex check](vertices.py). Summing the affine bound over a resolving measurement gives $\sum d_j$.

The maximum noise bound obtained by summing the original probe eigenvalues over any resolving family is convex in $Y$ by its first matrix formula. Thus the saved amount $G=1+t+tr-\sum d_j$ may be bilinearly interpolated in $(t,r)$ to lower bound the saving, because the matrix itself varies bilinearly. At $t=0$ set the saving to zero using the trace bound on each probe. Normalize the resulting noisy upper bound by $\operatorname{tr}Y$, writing
$$
 R=1-b(1-f),\qquad b=\frac{G(1+t+tr)}{2t(1+r+tr)}. \tag{2}
$$

## 2. Selecting a triple

Use three independent draws from the given $p_i$, allowing repeats. Let $S$ sum their projectors, $D=\det S$, $L=\operatorname{tr}(\sigma S)$ and $F=\operatorname{tr}(H^2\operatorname{adj}S)$. Use $\operatorname{tf}$ for the traceless part and put
$$
 \Delta=\operatorname{tf}(H/2+b\sigma),\quad u=\operatorname{tr}(\Delta S),\quad
 A=(1-b-u)^2-F,\qquad K=(1-n)\sqrt R .
$$
If no independent triple gives score strictly above $R\operatorname{tr}Y$, then
$$
 A\ge K\sqrt{LD}\qquad (D>0). \tag{3}
$$
Indeed, the polar basis on the columns $\sigma u_i$, $P_i=u_i u_i^*$, has score divided by $\operatorname{tr}Y$ at least $(\operatorname{tr}\sqrt{\sigma S\sigma})^2/L$ by Cauchy. The [singular value identity](../qutrit-adjugate-prices/Result.md#2-a-squared-test-for-the-unnoised-score) gives
$$
 (R L-\operatorname{tr}(\sigma^2 S))^2/4
 \ge e^2 F+2\det\sigma\sqrt{R L D}.
$$
Use $\sigma^2=\sigma+e(H-I)$ to obtain (3).

Angle brackets denote expectation with density $D/\mathbb E D$, where $\mathbb E D=2/9$. Then $\langle S\rangle=I$ and the marginal on any one label is unchanged. We rule out (3) by one of two tests, averaging either side directly or first squaring both sides. Retaining $L$ when squaring allows a common treatment of nearly singular and nearly scalar filters.

## 3. Conditional square-volume identity

Write $x_{ij}=\operatorname{tr}P_iP_j$, $\epsilon=1/100$ and $o=\sqrt{27/40}\epsilon$. The moment operators are $M=\mathbb E(P_i\otimes P_i)$ on the symmetric square and $\mathcal C(X)=\mathbb E(P_i-I/3)\operatorname{tr}(P_iX)$ on traceless Hermitians. Write $\|\cdot\|$ for the Frobenius norm unless marked otherwise. From the [moment and covariance calculations, Sections 3 and 4](../qutrit-adjugate-prices/Result.md),
$$
 \|M-I/6\|^2=\|\mathcal C-I/12\|^2=\nu,\qquad
 \|\mathcal C-I/12\|_{\rm op}\le o .
$$
Set $c_\pm=1/12\pm o,\ M_*=3/16+3o/2$. For any traceless $X$, conditioning on one and two slots gives
$$
 \langle(\operatorname{tr}XS)^2\rangle
 =3\operatorname{tr}(X\mathcal C X)-9\|\mathcal C X\|^2\le M_*\|X\|^2,
$$
where $\operatorname{tr}(X\mathcal C X)$ denotes the inner product of $X$ and $\mathcal C(X)$. The bound expands $3c-9c^2$ at $c=1/12$. The [average adjugate formula](../qutrit-adjugate-general/Result.md#3-two-lower-bounds-on-the-adjugate) gives
$$
 \langle F\rangle\ge 3n/4-3n\epsilon^2/2 .\tag{4}
$$
Indeed the correction matrix is $(9/2)(\nu I-2W)$, where $W$ is a sum of squares of unit traceless Hermitians with weights summing to $\nu$. Each square is at most $2I/3$.

Let $z_i=\langle D\mid i\rangle$ for a fixed first slot $i$. We need both
$$
 \sum p_i z_i\ge3/8,\qquad
 |z_i-3/8|\le z_*:=o+9\epsilon^2/2. \tag{5}
$$
The first is the [squared volume bound](../qutrit-sharp-polar/Result.md#1-two-moment-operators). For the second, project to $Q_i=I-P_i$ and let $E$ be the compression of $M-I/6$ to the symmetric square of this plane. In orthonormal coordinates on the plane, the antiunitary $J(a,b)=(-\bar b,\bar a)$ turns the squared absolute value of a plane determinant into a squared overlap with the transformed second vector. Denote conjugation by $J^{\otimes2}$ by a tilde. Then
$$
 \mathbb E[D^2\mid i]=\operatorname{tr}((I_3/6+E)(I_3/6+\widetilde E))
 =1/12+\operatorname{tr}E/3+\operatorname{tr}(E\widetilde E).
$$
This follows by taking the squared determinant of the projected two columns twice, then averaging the two independent tensor-square projectors. We have $\|E\|^2\le\nu$. The partial traces of $M-I/6$ vanish, so
$$
 \operatorname{tr}E=\mathbb E_j x_{ij}^2-1/6
 =\langle P_i-I/3,(\mathcal C-I/12)(P_i-I/3)\rangle_{\rm HS}.
$$
Its absolute value is at most $2o/3$. Multiplication by $9/2$ proves (5). In particular, with $a_0=\sqrt{f-1/3}$,
$$
 \langle LD\rangle\ge Z_*:=3/8-3a_0\sqrt{c_+}\,z_* . \tag{6}
$$
This uses $\langle LD\rangle=3\sum p_i\operatorname{tr}(\sigma P_i)z_i$, centering the last trace at $1/3$ and Cauchy.

## 4. A lower bound on the tilted square root

Pad to nine weights. Since $\mathbb E(x_{ij}-1/4)^2=1/16+\nu$, the equal indices imply $\sum(p_i-1/9)^2\le16\nu/9$, and the unequal indices contribute at most $\nu$. Thus all nine probabilities are at least $p_*=1/9-4\epsilon/3$. For distinct indices $x_{ij}\ge x_*=1/4-\epsilon/(\sqrt2 p_*)$. By the Gram determinant expansion and the arithmetic-geometric mean inequality on the three squared overlaps,
$$
 \sqrt D\le H_*=\sqrt{1-3x_*+2x_*^{3/2}},
$$
using that $1-3x+2x^{3/2}$ decreases on $[0,1]$. Repeated slots have $D=0$.

Set $t_0=47434/100000$, $\gamma=(H_*+t_0/2)/(H_*+t_0)^2$, $\eta=\gamma t_0^4-t_0^3/2<0$. Subtracting the tangent at $t_0^2$ gives
$$
 D^{3/2}\ge (3t_0/2-2\gamma t_0^2)D+\gamma D^2+\eta .
$$
The exact quadratic remainder coefficient before lower bounding it by $\gamma$ is $(\sqrt D+t_0/2)/(\sqrt D+t_0)^2$. Apply the inequality only on distinct labels. The conditional probability of these given slot $i$ is $1-2p_i+2p_i^2-\sum p_j^2$, at most $1-2p_i+2p_i^2-1/9$. Consequently
$$
 \langle\sqrt D\mid i\rangle\ge m+e_i,\quad
 m=3t_0/2+\gamma(3/8-2t_0^2)+(28/9)\eta ,
$$
$$
 e_i=\gamma(z_i-3/8)+9\eta(p_i-1/9)(p_i+1/9-1).
$$
The weighted mean of $e_i$ is nonnegative. For the second part use
$\sum p_i(p_i-1/9)(p_i+1/9-1)=\sum(p_i-1/9)^2(p_i-7/9)\le0$.
Also $|e_i|\le e_*=\gamma z_*+9|\eta|(7/9+4\epsilon/3)4\epsilon/3$.

For $h=\sqrt L$ one has $\sqrt D\le h(3-h^2)/2$. Indeed $L$ is a Rayleigh quotient of $S$ since it lies between the extreme eigenvalues. Apply Hadamard in a basis starting with such a vector. It follows that
$$
 \frac{\sqrt D}{2(1+\sqrt L)^2}\le\frac{h(3-h^2)}{4(1+h)^2}<0.155,
$$
by maximizing at $h=\sqrt[3]{4}-1$. Expand $\sqrt L=1+(L-1)/2-(L-1)^2/[2(1+\sqrt L)^2]$. Applying the conditional estimate with the **nonnegative** weights $1$ and $L$ gives
$$
 \langle\sqrt{LD}\rangle\ge U_*:=m-\tfrac32 a_0\sqrt{c_+}\,e_*-0.155 M_*a_0^2 . \tag{7}
$$
In detail $\langle L\sqrt D\rangle\ge3\sum p_i\operatorname{tr}(\sigma P_i)(m+e_i)\ge m-3a_0\sqrt{c_+}\,e_*$. This avoids a large loss from applying Cauchy directly to two varying square roots.

## 5. The two contradictions

Set $c=(1-b)^2-3n/4$ and $d_2=M_*\|\Delta\|^2$. By (4), $\langle A\rangle\le c+d_2+3n\epsilon^2/2$. So the first sufficient test against (3) is
$$
 K U_*> c+d_2+3n\epsilon^2/2 .\tag{8}
$$

For the squared test put $V=\operatorname{tf}(H^2)$, $W=(1-b)\Delta$, $J=\operatorname{tr}(V\operatorname{adj}S)+2\operatorname{tr}(WS)$, and $s_0$ equal to the sum of the three pair overlaps minus $3/4$. Then
$$
 A=c+u^2-J+(n/3)s_0.
$$
Here $\langle s_0^2\rangle\le14\epsilon^2$ by (4) of [the sharp polar proof](../qutrit-sharp-polar/Result.md), multiplying by $9/2$ to normalize. Also $\langle u^4\rangle\le6\|\Delta\|^2d_2$ by the trace bound on each ray.

Use the [pair kernel calculation, Sections 4 and 5](../qutrit-adjugate-prices/Result.md) with these $V,W$. For clarity the precise upper bound used here is as follows. Put
$$
 X=\|V\|,\quad w=\|W\|,\quad M_0=\|V-W\|,\quad T_0=\|V-3W\|,\quad H_0=\|3V-7W\|,
$$
$$
 E_2=(1/3+c_+)(M_0^2+2w^2),\quad
 g_2=(E_2+c_+T_0^2)/12+o(T_0^2/9+X^2/18)+2\epsilon^2 X^2/3.
$$
The pair kernel $g_{ij}=\operatorname{tr}(V\operatorname{adj}(P_i+P_j))+\operatorname{tr}(W(P_i+P_j))$ satisfies $\mathbb E g_{ij}^2\le g_2$ and $|g_{ij}|\le g_*=\sqrt{2/3}(X+2w)$. For unequal indices use $(1-x_{ij})=3/4-(x_{ij}-1/4)$ and Cauchy. On equal indices $g_{ii}=2\operatorname{tr}(W P_i)$, so $\sum p_i^2g_{ii}^2\ge4p_* c_- w^2$. This gives the improved term
$$
 \mathbb E(1-x_{ij})g_{ij}^2\le s_2=3(g_2-4p_* c_- w^2)/4+g_*\sqrt{g_2}\epsilon .
$$
For the cross terms retain the trace and plane-traceless estimates of the same pair kernel calculation. Thus
$$
 \langle J^2\rangle\le\Sigma=\frac92s_2+
 \frac{27}{2}\left(H_0\sqrt{c_+}/12+\sqrt{2/3}\,o\sqrt{E_2}\right)^2
 -27\left(M_0\sqrt{1/3+c_-/2}/12-o\sqrt{E_2}\right)_+^2 .
$$
The mean-square triangle inequality bounds $\langle(A-c)^2\rangle$. For $c\ge0$, (6) and (3) are contradicted by
$$
 K^2 Z_*-c^2>2c(d_2+3n\epsilon^2/2)
 +\left(\sqrt\Sigma+\sqrt{6\|\Delta\|^2d_2}+\sqrt{14}\epsilon n/3\right)^2 .\tag{9}
$$

## 6. Continuous coverage and dependencies

The [verifier](verify.py) uses a grid $t_i=\min(i/64,4(i/64)^2)$, $r_j=j/64$, and subdivides if necessary. At a new corner it evaluates the bilinear interpolant for $G$ from (2). The numerator and denominator for $b$ have bidegree $(2,2)$. Each is a product of two bilinear polynomials. Group products of vertex coefficients by the sums of their two indices to form unnormalized Bernstein coefficients. The common binomial factors cancel in the ratios. A zero denominator coefficient has zero numerator coefficient. Thus the smallest and largest remaining ratios enclose $b$ everywhere with $t>0$.

Both $f$ and $n$ are decreasing in each spectral coordinate by differentiation of their displayed diagonal formulas. In particular $9f-3$ is the squared norm used by the near-scalar theorem. To compute the traceless norms use $V=\operatorname{tf}(H+(1-n)\sigma/2)$ and the sum of the three squared diagonal differences divided by three. For (8) the explicit dependence of the difference on $n$ in $K U_*+3n/4$ is increasing when the other factors are held fixed. For (9) the left side is concave in $n$ at fixed $R,Z_*,(1-b)^2$ since $RZ_*<9/16$. It is also concave in $(1-b)^2$ with the other quantities fixed. Lower bounds from endpoint pairs therefore suffice. All interval operations use outward integer rounding, including square roots.

The computation invokes the edge theorems when applicable, otherwise proving (8) or (9). Under strict failure of the claimed score comparison, (3) would hold for every independent triple. The bounds exclude this. In the interior computation a triple strictly beats the noisy upper bound.

## Discovery and checks outside the proof

[The 32-subdivision attempt](ref.01.log) failed to cover a thin region where the two smaller eigenvalues approach zero at different rates. A smaller defect allowance passed on that mesh at [0.0095](ref.0095.log), measured in $\sqrt\nu$. Refining to 64 and retaining the denser spacing near zero gave the full claimed cover. A missed box shows a limitation of that calculation.

A [floating regression](moments.log) checks the conditional square-volume formula and scans actual polar scores on 500 distorted frames. It uses NumPy. [The mesh generator](make.py) uses NumPy and SciPy to propose bounds and then tests every proposal rationally. The exact verifier only uses the saved integers. Replay the diagnostics from this directory, preserving the released mesh, with

~~~sh
python3 -IS verify.py 32 6 .0095
python3 -IS verify.py 32 6 .01  # expected to reject
python moments.py
python make.py 64 fresh.txt
~~~

