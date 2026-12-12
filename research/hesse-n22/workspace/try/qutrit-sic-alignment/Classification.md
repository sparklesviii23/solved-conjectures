# Classification from one extremal Bargmann phase

This gives a direct derivation of the exact classification in [Hughston and Salamon, Theorem 5.5](https://arxiv.org/abs/1410.5862). The argument is arranged to admit the [quantitative extension](Result.md). It uses the two moment identities, a four-column determinant and a one-variable polynomial inequality.

**Theorem.** Nine unit rays in complex dimension three with all off-diagonal squared overlaps \(1/4\) are a phased qutrit SIC. More explicitly, after a unitary, rephasing and a permutation, for some \(|b|=1\) their columns are
\[
 2^{-1/2}(0,1,-\omega^m),\quad
 2^{-1/2}(-\omega^m,0,1),\quad
 2^{-1/2}(1,-b\omega^m,0),\qquad m=0,1,2,\quad \omega=e^{2\pi i/3}.
 \tag{1}
\]

## 1. The six completions of one triple

Let \(P_i=v_iv_i^*\), \(G_{ij}=v_i^*v_j\), \(Z=2G\). The diagonal of Z is 2. At distinct indices use \(\zeta(i,j,k)=Z_{ij}Z_{jk}Z_{ki}\). The frame sums \(S=\sum P_i=3I,\ D_2=\sum P_i^{\otimes 2}=3\Pi_{\rm sym}/2\) follow by comparing the trace and squared trace norm of each operator with a scalar on its support space. The latter spaces have dimensions 3 and 6. Thus \(Z^2=6Z\) and \((Z^{\circ 2})^2=6Z^{\circ 2}\), where the circle denotes entrywise squaring. At each pair, excluding the two endpoints, this gives
\[
 \sum_k\zeta(i,j,k)=2,\qquad \sum_k\zeta(i,j,k)^2=-2.
\]
Consequently the seven real numbers \(a_k=1-2\operatorname{Re}\zeta(i,j,k)\) have sum 3 and sum of squares 9. If every phase has real part at most \(1/2\), the \(a_k\) are nonnegative and equal to 3 once and 0 six times. The phases are then \(-1\) or \(e^{\pm i\pi/3}\). This is Hesse by the [elementary equality argument](../qutrit-sharp-polar/Result.md#4-equality-classification).

Otherwise select the triple \(i,j,k\) for which the real part is largest, and order it so
\[
 z=\overline{\zeta(i,j,k)}=x+is,\qquad x>1/2,\quad s\ge0.
\]
In formulas involving complex numbers \(i=\sqrt{-1}\) when used as a scalar. At each of the six remaining labels l put
\[
 (z_1,z_2,z_3)=(\zeta(j,k,l),\zeta(k,i,l),\zeta(i,j,l)),\qquad u=z_1+z_2+z_3,\quad
 w=2-\bar z,\quad A=|w|^2=5-4x.
\]
The three phases multiply to \(\bar z\). Expanding the determinant of Z restricted to the four labels gives
\[
 0=-5+4\operatorname{Re}(z+u)-2\operatorname{Re}(zu)=2\operatorname{Re}(u\bar w)-A.
\]
Hence \(u=w(1/2+it_l)\) with \(t_l\) real. The first pair identity gives \(\sum_l u=3w\). Also
\[
 \sum_l z_1\bar z_2=2-4x.
\]
Indeed the full nine-term sum \(Z_{jk}\overline{Z_{ki}}\sum_l Z_{kl}^2 Z_{lj} Z_{li}\) is 6 by \(D_2\). The excluded terms are \(4,2z,2\bar z\). The same holds for cyclic permutations, so \(\sum_l|u|^2=18+6(2-4x)=6A\). Thus
\[
 \sum_l t_l=0,\qquad \sum_l t_l^2=9/2. \tag{2}
\]

## 2. Why only two values of t occur

At each completion suppress l and write \(u=w(p+it)\), initially allowing arbitrary real p in the identities below. The phases \(z_r\) are the roots of
\[
 P(y)=y^3-u y^2+\bar z\bar u\,y-\bar z.
\]
Evaluation at \(z,\bar z\) gives
\[
 \prod_{r=1}^3(2x-2\operatorname{Re}z_r)=
 4[(2x-1)(t-s)+2s(p-1/2)]\,[(2-x)t+(p+1)s]. \tag{3}
\]
The left side is nonnegative by the choice of x. At \(p=1/2\) this implies \(t\ge s\) or \(t\le-3s/(2(2-x))\), hence \(t^2\ge1-x^2\). Applying this to the other five completions and using (2) gives \(t^2\le H=5x^2-1/2\).

The product of the three squared root distances is
\[
 \mathcal D(p,t)=27-18|u|^2+8\operatorname{Re}(zu^3)-|u|^4\ge0.
\]
At \(p=1/2\) it factors as
\[
 \mathcal D(1/2,t)=(3/4-t^2)Q(t),\qquad
 Q(t)=A^2t^2-8Dt+K,\quad D=2(1+x)s,\quad K=46x-4x^2-43/4.
 \tag{4}
\]
All the identities are verified by [Laurent expansion](identities.py) with [log](identities.log).

**Scalar inequality.** For \(1/2\le x\le1,\ t^2\le H\), one has \(Q(t)\ge8(x-1/2)\). Put \(J=K-8(x-1/2)\). On \([1/2,9/10]\) the first inequality in the following table places the vertex at or beyond \(\sqrt H\), and the next two bound \(Q(\sqrt H)\). On \([9/10,1]\) the fourth bounds the unrestricted minimum. For each polynomial divide its stated interval into four equal parts. The table gives the least Bernstein coefficient over those parts, at the degrees indicated.

| Polynomial | Degree | Minimum |
|---|---:|---:|
| \(16D^2-A^4 H\) | 6 | \(378249/12500\) |
| \(A^2H+J\) | 4 | 18 |
| \((A^2H+J)^2-64D^2H\) | 8 | 0 |
| \(A^2J-16D^2\) | 4 | \(1777/500\) |

After rescaling a subinterval to \([0,1]\), the k-th coefficient of \(\sum a_j t^j\) in degree n is \(\sum_{j\le k}a_j\binom{k}{j}/\binom{n}{j}\). The Bernstein basis is nonnegative. See [sharp.py](sharp.py) and [the exact log](sharp.log).

As \(x>1/2\), (4) now gives \(t^2\le3/4\). By (2) all six squares equal \(3/4\), with three of each sign for t.

## 3. Recovering the frame

For \(\tau=1/2\pm i\sqrt3/2\) and \(u=w\tau\), the cubic is
\[
 P(y)=(y-\tau)^2(y+\tau\bar z).
\]
Thus a completion is specified by the sign and the position of the simple root. The selected triple has determinant \((1+x)/4>0\). Its Gram matrix, after rephasing, is that of the three \(m=0\) columns in (1) with \(b=-z\). Consequently it can be taken to those columns by a unitary. Each of the six remaining columns in (1) gives a different pattern. A column from the first group with \(m=1,2\) has \(z_2=z_3=1+\omega^m\) and \(z_1=-\bar z(1+\omega^m)\). The other groups give the cyclically permuted patterns, as follows directly by substitution. For a fixed pattern the three overlaps with the base are known up to a common phase because their moduli and relative phases are fixed. Invertibility of the base determines the ray. Distinct rays must use distinct patterns, so all six appear. This proves (1).

Run the two optional arithmetic checks with standard-library Python from this directory.

~~~sh
python3 -IS identities.py
python3 -IS sharp.py
~~~
