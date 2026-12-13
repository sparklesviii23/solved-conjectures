# A determinant-squared polar bound with a design-defect gain

## Theorem

Let $P_i=v_i v_i^*$ for unit vectors in $\mathbb C^3$. Let at most nine positive probabilities resolve $\sum_i p_i P_i=I/3$. Draw three labels independently. Write $G$ for their Gram matrix, $D=\det G$, $U=(\operatorname{tr}\sqrt G)^2$ and
$$
 \nu=\sum_{i,j}p_i p_j\operatorname{tr}(P_iP_j)^2-1/6,\qquad
 v_H=(1+4\cos(\pi/9))/6,\qquad T=3+6v_H .
$$
Then
$$
 \boxed{\quad \mathbb E[D^2(U-T)]\ \ge\ 3\nu\,\mathbb E D^2.\quad}        \tag{1}
$$
This inequality is strict unless the frame is Hesse up to phases, relabeling and a unitary. Sampling triples in proportion to $p_i p_j p_k D^2$ thus gives the improved score **in expectation**. The earlier [sharp polar theorem](../qutrit-sharp-polar/Result.md) guarantees the existence of an independent triple with $U\ge T+\nu$.

For an invertible triple, assign the three polar columns of the ket matrix to the respective labels. Their fidelities sum to the sum of squares of the three diagonal entries of $\sqrt G$, at least $U/3$. For common costs $A_i=s(I-P_i)/2$, the expected contact inequality therefore holds at visibility
$$
 v_H+\nu/2 .
$$
The following criterion includes unequal prices and directional costs. Put $\alpha=(1-v_H)/3$. Write $s_i=\operatorname{tr} A_i$ and $b_i$ for the difference between the two eigenvalues on the complementary plane, in decreasing order. Assume $A_i\succeq0$, $A_iP_i=0$. If some $s>0$ satisfies
$$
 \boxed{\quad \sum_i p_i
 \left(\frac{(s_i-s)_+}{30}+2\alpha(s-s_i)_++\frac7{90}b_i\right)
 \le \frac32 s\nu (1/12+5\nu^2),\quad}                                \tag{2}
$$
then some orthonormal basis with labels satisfies $\sum_j\operatorname{tr} A_{i_j}R_j\le\alpha\sum_j s_{i_j}$. For equal positive prices this permits mean relative bias $\sum_i p_i b_i/s\le(135/7)\nu(1/12+5\nu^2)$. Only the upper price tail is charged if $s$ is the smallest positive price and all prices are positive. A zero cost wins by a constant assignment. The criterion is sufficient. The unrestricted Hesse theorem remains open.

The proof uses moment identities, a scalar inequality in the singular values and explicit bounds on single columns. The accompanying rational checks verify the finite polynomial signs.

## 1. Two nonnegative spectral quantities

Use the notation of the [earlier moment calculation](../qutrit-sharp-polar/Result.md). On the symmetric tensor square and the real Hilbert space of Hermitian matrices, respectively, set
$$
 M=\mathbb E(P_i\otimes P_i),\qquad N(H)=\mathbb E[P_i\operatorname{tr}(P_iH)] .
$$
Both operators are positive semidefinite, of trace one and second moment $1/6+\nu$. In particular $0\le\nu\le1/6$ by the dimension of the symmetric square and the first moment of the squared overlap. Restrict $N$ to the traceless matrices to obtain $N'$, dropping the identity eigenvalue $1/3$. Set
$$
 B_M=\operatorname{tr} M(M-I/6)^2,\quad
 B_N=\operatorname{tr} N'(N'-I/12)^2 .
$$
Both centered matrices have squared Hilbert–Schmidt norm $\nu$. Cauchy–Schwarz with weights the eigenvalues gives
$$
 B_M\ge \nu^2,\qquad B_N\ge \tfrac32\nu^2.
$$
For example $\operatorname{tr}N'(N'-I/12)=\nu$ and $\operatorname{tr}N'=2/3$.

There is a second bound $B_M\ge \nu(1/6-4\sqrt{\nu/30})$. To see this for $\nu>0$, subtract $1/6$ from the six eigenvalues and divide by $\sqrt\nu$. The resulting real numbers have sum zero and squared sum one. At the minimum of their sum of cubes, Lagrange multipliers give a common quadratic equation, so there are two distinct values. If the smaller has multiplicity $k$, the two values are $-\sqrt{(6-k)/(6k)}$ and $\sqrt{k/(6(6-k))}$. The least cubic sum is $-4/\sqrt{30}$, at $k=1$. Expanding $B_M$ gives the bound.

Write $x,y,z$ for the three squared pairwise overlaps and $s_0=x+y+z-3/4$. The determinant identities are
$$
 \mathbb E D=2/9,\qquad \mathbb E(D s_0)=-\nu,\qquad
 L:=\mathbb E D^2=1/12+2(B_M+B_N)\ge 1/12+5\nu^2.                 \tag{3}
$$
Indeed, condition on the first two labels to get $\mathbb E[D\mid i,j]=(1-x)/3$. For the last identity put $W=\operatorname{tr}(P_i P_j P_k)$, so $D=1-x-y-z+W+\bar W$. The mean of $(1-x-y-z)^2$ is $1/6+3\nu$, that of $(1-x-y-z)W$ is $1/9-(1/6+\nu)$, and $\mathbb E W^2=\operatorname{tr}M^3$, $\mathbb E|W|^2=\operatorname{tr}N^3$. Expand the square and then the definitions of $B_M,B_N$.

## 2. A refined bound on overlap fluctuations

We claim
$$
 \mathbb E[D s_0^2]\ \le\ \nu-\tfrac92\nu^2+3B_M .                \tag{4}
$$
The three squared terms in the expansion contribute $\mathbb E[(1-x)(x-1/4)^2]$. Put $h=\sum p_i^2\ge1/9$. The equal labels contribute $9h/16$ to $\mathbb E[x(x-1/4)^2]$. Cauchy–Schwarz on the other labels contributes at least $(\nu+1/12-3h/4)^2/(1/3-h)$ when $h<1/3$. The sum of the two lower bounds is increasing in $h$, since its derivative is
$$
 \left(\tfrac34-\frac{\nu+1/12-3h/4}{1/3-h}\right)^2 .
$$
Its value at $1/9$ is $1/16+9\nu^2/2$. When $h=1/3$ all distinct labels are orthogonal, so the same bound follows directly. Subtract this lower bound from $\mathbb E(x-1/4)^2=1/16+\nu$.

For a cross term, condition on the shared label $i$. Use $x=\operatorname{tr}(P_iP_j)$ and $y=\operatorname{tr}(P_iP_k)$. In the two-dimensional plane $Q_i=I-P_i$ form
$$
 H_i=\sum_j p_j(x-1/4) Q_iP_jQ_i .
$$
The determinant $D$ equals the squared area of the two projections of $v_j,v_k$ into this plane. Independence gives
$$
 \mathbb E[D(x-1/4)(y-1/4)\mid i]=(\operatorname{tr}H_i)^2-\operatorname{tr}H_i^2
 \le(\operatorname{tr}H_i)^2/2 .
$$
This holds also for indefinite $H_i$. Now $\operatorname{tr}H_i=1/6-\sum_j p_j x^2=-\operatorname{tr}[(P_i\otimes P_i)(M-I/6)]$. The squared expectation of a Hermitian observable in a unit state is at most the expectation of its square. Averaging over $i$ bounds the mean square of $\operatorname{tr}H_i$ by $B_M$. There are six ordered cross terms, proving (4).

## 3. A pointwise inequality for the polar score

Set $m=1/(T-2)$, $a=T(T-6)m/3$, $c=1/25$. For each triple, including singular ones,
$$
 D(U-T)\ \ge\ a(D-3/8)-m s_0-c s_0^2.                         \tag{5}
$$
Equality requires $U=T$ and $D=3/8$.

Let $\rho_i$ be the singular values of the matrix of three unit columns. Their squared sum is 3, their sum is $\sqrt U$ and their product is $\sqrt D$. In particular $3\le U\le9$. Squaring their second elementary symmetric function gives
$$
 ((U-3)/2)^2=3-(x+y+z)+2\sqrt{UD}.
$$
With $w=\sqrt{D/U}$ and $H=U(U-6)/4$, we have $s_0=2Uw-H$. Also
$$
 0\le w\le w_0=\frac{(U-3)^2}{12U},
$$
because $(\sum_{i<j}\rho_i\rho_j)^2\ge 3(\sum_i\rho_i)\rho_1\rho_2\rho_3$ by the sum of squared differences of the three pairwise products.

The difference in (5) equals $U(Aw^2+2Bw)+C_0$ where
$$
 A=(1+4c)U-T-a,\qquad B=m-2cH,\qquad C_0=3a/8-mH+cH^2 .
$$
Here $C_0\ge3a/8-m^2/(4c)>0$. The following three polynomial signs are verified exactly in [verify.py](verify.py). The intervals have rational endpoints.

* On $[7.6,9]$, $A>0$ and $A C_0-U B^2=(U-T)^2 G(U)$ with $G>0$. This gives nonnegativity by completing the square. Equality requires $U=T$ and $w=-B/A=(T-6)/8$, hence $D=3/8$ by $T(T-6)^2=24$.
* On $[3,7.6]$ the value at $w_0$ is strictly positive. After multiplying by $144U$ the expression is $A(U-3)^4+24UB(U-3)^2+144U C_0$.
* When $A\le0$, a minimum over $[0,w_0]$ occurs at an endpoint. If $A>0$ in this lower range then $U>7.36$. On $[7.36,7.6]$, $A(U-3)^2+12U B<0$, so the derivative at $w_0$ is negative. The minimum again occurs at an endpoint.

The first check divides in $\mathbb Q[T]/(T^3-12T^2+36T-24)$ with zero remainders. The isolated root is between $7.75877048314363$ and $7.75877048314364$. For a polynomial $\sum_j c_j t^j$ scaled to $[0,1]$, the degree-$n$ Bernstein coefficients are $\sum_{j\le i} c_j\binom ij/\binom nj$. Strictly positive coefficients give strict positivity. This proves (5).

## 4. Averaging and equality

Multiply (5) by $D$ and average. Equations (3) and (4) give
$$
 \mathbb E[D^2(U-T)]
 \ge (m-c)\nu+\tfrac92 c\nu^2+(2a-3c)B_M+2a B_N .
$$
Subtract $3\nu L$. The remaining coefficients of $B_M,B_N$ are positive since $6\nu\le1$ and $a>0.78985$. For $\nu>0$ divide by $\nu$. Bound $B_N/\nu$ below by $3\nu/2$. For $B_M/\nu$ use $b=(5-4r)/30$, $r=\sqrt{30\nu}$ when $\nu\le1/30$, and $b=\nu$ otherwise. It remains to check positivity of
$$
 m-c-1/4+\tfrac92 c\nu+(2a-3c-6\nu)b+(2a-6\nu)3\nu/2 .
$$
With $m$ replaced by $0.17364$ and $a$ by $0.78985$, the two polynomials on $0\le r\le1$ and $1/30\le\nu\le1/6$ have Bernstein coefficients larger than $0.0006$. See [exact output](exact.log). This proves strictness when $\nu>0$.

At $\nu=0$, (4) forces $s_0=0$ on every independent triple. Equality in (1) requires equality in (5) there, hence every independent triple has $U=T$. The [equality classification](../qutrit-sharp-polar/Result.md) gives Hesse. Conversely all independent Hesse triples have $U=T$.

## 5. Unequal prices and bias

For the polar projector $R_i$ in a nonsingular triple write $\ell_i=1-\operatorname{tr}(P_iR_i)$. Two useful column bounds are
$$
 D\ell_i\le7/90,\qquad D(\ell_i-2\alpha)\le1/30 .                \tag{6}
$$
Let $\lambda\le1\le\Lambda$ be the extreme eigenvalues of $G$. On their interval the chord bound $\sqrt x\ge (x+\sqrt{\lambda\Lambda})/(\sqrt\lambda+\sqrt\Lambda)$ applies. Since $G_{ii}=1$, with $t=\sqrt{\lambda\Lambda}$ and $b=\lambda+\Lambda-1$ it gives
$$
 \ell_i\le1-\frac{(1+t)^2}{1+b+2t},\qquad D=t^2(2-b).
$$
For $q=1$ or $q=1-2\alpha$, let $Q$ be its upper bound $1$ or $0.8621$, respectively. Set $y=1+b+2t$ and $B=3+2t\ge y$. If $D(\ell_i-1+q)>0$, then
$$
 D(\ell_i-1+q)\le t^2(B-y)(Q-(1+t)^2/y)
 \le t^2(\sqrt{QB}-1-t)^2.
$$
The second step is the arithmetic-geometric mean inequality. The square root exceeds $1+t$ in this case. Bound it above by $(QB+k^2)/(2k)$ at $k=2.11$ or $1.89$, respectively. The maximum over $t$ of the resulting concave quadratic $t((QB+k^2)/(2k)-1-t)$ is $((3Q+k^2)/(2k)-1)^2/(4(1-Q/k))$. Its square gives (6).

For a general complementary cost,
$$
 2\operatorname{tr} A_i(R_i-\alpha I)
 \le s(\ell_i-2\alpha)+(s_i-s)(\ell_i-2\alpha)+b_i\ell_i .
$$
The first term summed and averaged with weight $D^2$ is at most $-s\nu L$ by (1) and the polar fidelity bound. For the other two use (6), $0\le D\le1$, and $\mathbb E[D\mid i]=2/9$. The sum of their weighted expectations is at most $2/3$ times the left side of (2). This proves the criterion.

## Replay

Both rational checks require only the Python 3.10+ standard library with assertions enabled.

~~~sh
python3 -IS verify.py
python3 -IS audit.py
~~~

[Primary checks](exact.log) · [independent rational checks](audit.log). The latter evaluate the endpoint and derivative polynomials directly, interpolate their Bernstein coefficients, bound the shifted cubic quotient and check the two column bounds by a separate quartic argument. The exact double-root identity is checked by the primary program.

A [separate numerical test](direct.py) with NumPy and the [stored corpus](../qutrit-interpolation-stress/corpus.npz) evaluates ordered triples directly. It includes 880 frames and 2,640 price references. The smallest sampled ratio $\mathbb E[D^2(U-T)]/(\nu L)$ above $\nu=10^{-6}$ was approximately 6.205. This value is not a certified improvement of (1). See [numerical output](direct.log).

~~~sh
python direct.py
~~~
