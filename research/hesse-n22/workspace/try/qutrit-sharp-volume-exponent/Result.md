# Sharp determinant powers for polar bases on phased qutrit SICs

## Results

Let $[q]=qq^*$ for unit $q$. Put $\omega=e^{2\pi i/3}$ and take the nine rays
$$
 q_{ij}=\frac{e_i+z_j e_{i+1}}{\sqrt2},\qquad z_j=-e^{it}\omega^j,\qquad i,j\in\mathbb Z/3.
$$
Write $P_a=[q_a]$, $E_a=P_a/3$. These give a resolution of the identity and all distinct squared overlaps are $1/4$. Define
$$
 C=\cos(\pi/9),\quad v_H=(1+4C)/6,\quad \alpha=(1-v_H)/3,\quad
 \beta=1/9-\alpha,\quad \sigma=\sin^2(9t/2).
$$
For a triple $J$ of distinct labels let $D_J$ be its Gram determinant. Sample $J$ with probability proportional to $D_J^\gamma$, $\gamma>0$. Singular triples receive zero probability. For the **polar rule**, form the matrix $L$ of the three ket columns, use the basis $L(L^*L)^{-1/2}$ and retain the three labels. Denote the basis projectors by $R_{a,J}$.

**Theorem 1.** The conditional matrix inequality
$$
 Q_a\,\mathbb E[R_{a,J}\mid a\in J]\,Q_a\preceq \alpha Q_a,\qquad Q_a=I-P_a
$$
holds for all nine labels and all phases $t$ if and only if
$$
 \gamma_*\le\gamma\le 2.
$$
Here $1.318447404698<\gamma_*<1.318447404699$. It is the unique root in $(1,2)$ of
$$
 2\big(\alpha-\tfrac49(1-\cos(2\pi/9))\big)3^{-\gamma}
     +\alpha(4/3)^\gamma=2\beta .
$$
For $\gamma=3/2$, the right side in the matrix bound can be reduced to $(\alpha-39\sigma/100000)Q_a$. This controls every family of complementary PSD costs, with arbitrary prices and directions. For any one such family the expected sum of shifted losses is nonpositive, so at least one sampled basis meets the summed target.

**Theorem 2.** Keep the probabilities proportional to $D_J^2$. There are explicit mixtures of bases for each triple that simulate the whole POVM
$$
 v E_a+(1-v)\operatorname{tr}(E_a)I/3,\qquad v=v_H+3\sigma/2000.
$$
In particular this gives a quantitative gain whenever $\sigma>0$. The labels of the three columns are still exactly the three sampled labels. A modification of the bases is needed for the gain. At power two the fixed polar rule saturates one of the two conditional eigenvalues at every phase.

**Obstruction at power one.** At $t=\pi/9$, even allowing the best basis for each triple, the determinant probabilities with $\gamma=1$ cannot reach visibility $0.790183$ in the contact test. The obstruction uses the equal costs $Q_a/2$ and any assignment that uses each selected label once. It does not bound protocols with different probabilities.

These are results for the stated SIC family, including its unitary images and relabelings. The [cycle theorem](../qutrit-cycle-measurements/Result.md) also covers this family at $v_H$ with different sampling freedom. Nothing here proves that a prescribed power works for general qutrit measurements.

## Conditional calculation

The triples fall into three types.

* Three labels on a single edge have determinant zero.
* Two labels on one edge and one on a different edge give 54 triples with $D_0=3/8$. The two labels on the same edge have squared overlap $1/4$. The third column has squared component $1/2$ perpendicular to that plane.
* One label on each edge gives 27 triples. For $s$ the sum of the three phase indices modulo three, set
$$
 3\delta_s=\arg(-e^{-3it}\omega^{-s}),\qquad
 x_s=\tfrac23(1+\cos 3\delta_s),\qquad r_s=\cos\delta_s .
$$
Use arguments in $[-\pi,\pi]$. Direct expansion gives $D_J=D_0 x_s$. Each $s$ occurs nine times. At a fixed label there are 18 triples of the second type and 3 of the third type for each $s$.

Put $S=\sum_s x_s^\gamma$. All labels have inclusion probability $1/3$. Conditional on a label, the second type has total probability $6/(6+S)$ and the third type has probability $x_s^\gamma/(6+S)$ for each $s$. The numbers $x_s$ are the roots, with multiplicity, of
$$
 x(x-1)^2=4\sigma/27 .
$$
Indeed $x_s=2(1-\cos(3t+2\pi s/3))/3$ and the triple-angle identity gives the equation. They sum to 2 and their squares also sum to 2. The endpoint triples of roots are $(0,1,1)$ and $(1/3,1/3,4/3)$.

On a triple of the third type write $L=(I+W)/\sqrt2$ in cyclic edge order with $We_i=z_{j_i}e_{i+1}$. Then $X=e^{i\delta_s}W$ satisfies $X^3=I$. Up to a common phase the polar basis is $(2I+2X-X^2)/3$. This follows by testing the three eigenvalues $1,\omega,\omega^2$ of $X$ on $I+e^{-i\delta_s}X$ and using $|\delta_s|<\pi/3$. A singular endpoint needs no basis. On column $i$, the squared mass in the missing coordinate $i+2$ is $1/9$. The other perpendicular direction $(e_i-z_{j_i}e_{i+1})/\sqrt2$ has mass $4(1-r_s)/9$. The matrix entry in position $(i+1,i)$ is $4 z_{j_i} e^{i\delta_s}/9$.

Conjugation by a cube root on the missing coordinate permutes the triples through a fixed label and preserves its plane. Thus the conditional matrices have no cross entries between that coordinate and the plane. For triples of the second type a diagonal unitary maps both occupied edges of the Hesse family at $t=0$ to their positions at $t$. The two phase ratios are independent because two edges form a path. Thus each contribution on the marked plane and its missing diagonal entry transfer unchanged in the coordinates of the marked ray.

At $t=0$ every nonsingular triple has determinant $D_0$ and all three pairwise squared overlaps $1/4$. After rephasing the three vectors to put two prescribed inner products on the positive real axis, their Gram matrix is fixed up to conjugation by these data. Indeed its determinant specifies the real part of the cyclic product and the absolute value is fixed. So the polar fidelity on each column is the value $4(1+C)/9$ from the third type. At each mark the conditional average is scalar on the complementary plane, with no cross term with the marked ray. To see this at $(0,1,-1)/\sqrt2$, use the diagonal symmetry just given and the normalized Fourier matrix $(\omega^{jk}/\sqrt3)_{j,k=0}^2$. The Fourier matrix permutes the Hesse rays, fixes the marked ray projectively and mixes its missing coordinate with $(0,1,1)/\sqrt2$. A Hermitian matrix commuting with both unitaries must act by the same scalar on these latter two directions and preserve their span. The other marks follow by permutations and cube-root phases. The two perpendicular eigenvalues are therefore $\alpha$. The full conditional average is $v_H P_a+\alpha I$.

Let $r(x)$ be the unique root in $[1/2,1]$ of $x=2(4r^3-3r+1)/3$, and set
$$
 p(x)=\alpha-\tfrac49(1-r(x)),\qquad H=\sum_s x_s^\gamma p(x_s).
$$
In particular $r(1)=C$ and $p(1)=\beta$. Subtract the third-type terms at $t=0$ from the Hesse conditional calculation, then add the third-type terms at $t$. The two eigenvalues of the compressed conditional average minus $\alpha Q_a$, in the order missing coordinate and perpendicular direction in the marked plane, are
$$
 \boxed{\quad \frac{\beta(S-2)}{6+S},\qquad \frac{2\beta-H}{6+S} .\quad}             \tag{1}
$$

## A scalar inequality on the three roots

For $0<\sigma\le1$, the function $S$ of the exponent is strictly convex, with $S=2$ at exponents 1 and 2. Hence $S\le2$ precisely on $[1,2]$. At $\sigma=1$ the value of $H$ is
$$
 2p(1/3)3^{-\gamma}+\alpha(4/3)^\gamma.
$$
This is strictly increasing since $p(1/3)<0$. [Rational endpoint bounds](constants.log) put its crossing of $2\beta$ in the stated interval. Equation (1) now proves necessity.

Here is a useful scalar fact. Let $y=4\sigma/27$ and $P_y(X)=X(X-1)^2-y$. For a function $h$ continuous on $[0,4/3]$ and six times differentiable inside, the sum of $h$ on the three roots is concave in $y$ if $h^{(6)}\le0$, and convex if $h^{(6)}\ge0$. Work first at an interior $y$ and write $P=P_y$. Twice differentiating the sum gives
$$
 \sum_{P(x)=0}\left(\frac{h''(x)}{P'(x)^2}
             -\frac{h'(x)P''(x)}{P'(x)^3}\right).
$$
This is the leading degree-five coefficient of the Hermite interpolant to $h'$ with value and derivative at each of the three roots. Indeed with $\ell_x(X)=P(X)/((X-x)P'(x))$, the contribution is
$$
 [h'(x)(1-2\ell_x'(x)(X-x))+h''(x)(X-x)]\ell_x(X)^2.
$$
Rolle's theorem with multiplicities makes this coefficient $h^{(6)}(\xi)/5!$ at some interior $\xi$. Continuity gives the endpoint statement.

For $h=x^\gamma p(x)$ the sixth derivative is negative on $0<x<4/3$ for $1.318\le\gamma\le 2$. The following is the computer-assisted part of the proof. Let $w=2r+1$, $Z=(2r-1)(r+1)$, $T_0=\alpha-4(1-r)/9$. Since $x\partial_x=(Z/(3w))\partial_r$, generate
$$
 T_{k+1}=3(\gamma-k)w^2T_k+Z(w\partial_r T_k-4kT_k).
$$
Then $h^{(6)}=x^{\gamma-6}T_6/(3w^2)^6$. [signs.py](signs.py) checks every coefficient of $T_6$ in the degree $(13,6)$ Bernstein bases on $[1/2,1]$ times $[1.318,1.5]$ and $[1.5,2]$. It suffices to check $\alpha=68957/10^6,68958/10^6$ since the dependence is affine. All coefficients are strictly negative except for a zero at the corner $r=1/2,\gamma=2$ in each of the two alpha evaluations. [cross.py](cross.py) independently inverts the cubic in a formal series and reconstructs the coefficient arrays by grid interpolation. The [392 checks](cross.log) agree. This proves the claimed sign.

Thus $H$ lies above the chord between its values at $\sigma=0,1$. Both endpoints are at least $2\beta$ for $\gamma_*\le\gamma\le2$, proving sufficiency. At power $3/2$, the sixth derivative of $x^{3/2}$ is positive, so $S$ lies below its chord. At $\sigma=1$, both $\beta(2-S)$ and $H-2\beta$ exceed $8\cdot39/100000$ by [constants.py](constants.py). Since $6+S\le8$, this proves the conditional gain. At power two the same chord estimate gives
$$
 \tfrac98(H-2\beta)\ge \tfrac{171}{5000}\sigma .                              \tag{2}
$$

For the power-one obstruction use $\sigma=1$ and costs $Q_a/2$. Polar fidelity is optimal on each triple. In fact for a nonsingular triple with Gram matrix $G$ the diagonal of $\sqrt G$ is constant, say $q$, since the three off-diagonal magnitudes are equal and phases can make $G$ circulant. Put $B=(LL^*)^{1/2}$. The equality $\operatorname{tr}(B^{-1}P_a)=q$ for each assigned column gives $P_a\preceq q B$ by congruence. Any basis assigned to the three labels once each therefore has total fidelity at most $q\operatorname{tr} B=3q^2$, attained by the polar columns. By (1) the visibility ceiling for these costs is $v_H+3(H-2\beta)/16<0.790183$ when $\gamma=1$, $\sigma=1$.

## Exact simulation with squared determinants

Now $\gamma=2$, $S=2$. Use the polar bases as a starting point. Each mark has conditional mass $1/4$ on triples of the third type, and conditional mass $3/4$ on triples of the second type. Divide the $(i+1,i)$ entry at mark $(i,j)$ by $z_j$. The two contributions to this normalized coherence are $Z_0/9$ and $v_H/2-C/9$, respectively, where
$$
 Z_0=\tfrac12\sum_s x_s^2 e^{i\delta_s}.
$$
The second contribution follows by subtraction at Hesse. The diagonal entries are independent of $t$ in these coordinates. For the third type each basis column has squared moduli $(4,4,1)/9$ in cyclic order. For the second type use the path rephasing already established. The missing entry of the total is $\alpha$.

The definitions and (2) give $\Re Z_0-C=9(H-2\beta)/8\ge171\sigma/5000$. For its imaginary part use $\sum_s x_s\sin(3\delta_s)=0$, which follows by summing the first two sine harmonics on three equally spaced phases. Thus
$$
 \Im Z_0=\tfrac12\sum_s x_s
    \left(x_s-\frac{4r_s^2-1}{4C^2-1}\right)\sin\delta_s .
$$
For $1/2\le r\le1$,
$$
 \left|x-\frac{4r^2-1}{4C^2-1}\right|\le \tfrac12|x-1| .
$$
Indeed $x/(4r^2-1)=2(2r-1)(1+r)/(3(2r+1))$ is increasing, with the endpoint taken by continuity. The expression inside absolute values has the sign of $x-1$. The upper bound follows from
$$
 (4C^2-1)\big(\tfrac83(r^2+rC+C^2)-2\big)\le8(r+C).
$$
Use $r^2\le r$ to bound the left side by $2.54(5.18r+0.36)$ and compare at the two ends of the interval. These inequalities are checked with rational bounds on $C$. Cauchy–Schwarz, $|\sin\delta_s|\le\sqrt3/2$, $\sum x_s=2$ and $\sum x_s(x_s-1)^2=4\sigma/9$ give
$$
 |\Im Z_0|^2\le\sigma/24.
$$

On a fraction $\mu=9\sigma/500$ of the third-type samples use the coordinate basis. Give the three labels either their first or their second coordinate, using the same choice for all three and the two choices with equal probabilities. This lowers the missing diagonal by $\mu/36=(v-v_H)/3$ and increases the other two equally, as required for visibility $v$.

For second-type samples it remains to multiply both normalized coherences on the occupied edges by
$$
 F=\frac{9v/2-(1-\mu) Z_0}{9v_H/2-C}.
$$
To check $|F|\le1$, set $B=9v_H/2-C$ and $d=(1-\mu)\Re Z_0-C-9(v-v_H)/2$. Then
$$
 (171/5000-9/500-27/4000)\sigma\le d\le 1-C,\qquad
 2B-d>5 .
$$
Hence $d(2B-d)\ge \sigma/24\ge(1-\mu)^2|\Im Z_0|^2$. The numerator of $F$ has real part $B-d$, proving the disk bound.

Mix unit phases with mean $F$. For each selected phase, apply a diagonal unitary with this same ratio on each of the two occupied edges. The third ratio is free to enforce product one. This preserves the probability of the triple and all diagonal entries. The recipe is invariant under the diagonal cube-root symmetries with the associated permutations of labels. Equivalently, average the resulting protocol over those symmetries. All unwanted off-plane entries then vanish. Each conditional mean is now $v P_a+(1-v)I/3$. Multiplication by the inclusion probability $1/3$ gives the asserted POVM.

## Replay

Python 3.10+ suffices for the three exact checks. Run with assertions enabled.

~~~sh
python3 -IS signs.py
python3 -IS cross.py
python3 -IS constants.py
~~~

The [Bernstein log](signs.log), [independent check](cross.log) and [endpoint bounds](constants.log) are exact. [audit.py](audit.py) is a separate NumPy calculation. It forms all 84 triples at each of 73 phases, checks both compressed eigenvalues at five exponents and assembles the proposed basis mixtures. The largest [full matrix error](audit.log) was below $3\cdot10^{-16}$. Run it with a NumPy environment.

~~~sh
python audit.py
~~~

For general frames see the [numerical experiments](../qutrit-volume-transport/Result.md).
