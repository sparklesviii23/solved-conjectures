# A local obstruction from fourth moments: moving any pendant star across one edge

For Bingham et al., arXiv:2610.31785v1, Conjecture 6.1. This is a partial theorem. It includes unbounded orders and degrees; the bound concerns **differences between two outward profiles**, not their sizes. No computation is used in the proof.

## 1. Statement and encoding

Let \(U,V\) be rooted caterpillar fragments read outward along a specified path, each with a positive number of leaves at its last site. A path of length \(m\) **in sites** is encoded by the positive child counts \(a_1,\ldots,a_m\): site \(i<m\) has \(a_i-1\) ordinary leaves and a child on the path, the last has \(a_m\) leaves, and the root is site 1. Length 0 is a single vertex. Thus there are \(1+\sum a_i\) vertices; the numbers at positive distances from the root are exactly \(a_i\). Write \(a'_i\) for the second fragment and pad both lists by zeros. If the root has just one child and no leaves in this description, retain that site in the list.

Join the roots by an edge. Attach \(r\ge1\) new single leaves at the root of \(U\), or instead attach them at the root of \(V\). Let \(\Delta a_i=a'_i-a_i\), \(m\) the longer of the two path lengths.

**Theorem.** Assume at least one positive-length longest fragment has terminal child count prime to 3. Equality of the full principal specializations forces the two lengths equal, and either the rooted profiles agree or all of the following hold:

* the **first** nonzero \(\Delta a_i\) is divisible by 3, the **last** by 6;
* \(\max_i|\Delta a_i|\ge17\);
* there is a finite integer sequence \(z_0=0,z_1=z_2=0,z_3,\ldots,z_m\) with \(3\mid z_m\), such that
\[
  \Delta a_i=6z_{i-1}+23z_i+16z_{i+1}+3z_{i+2}
                 \quad(1\le i\le m-2),
\]
\[
  \Delta a_{m-1}=6z_{m-2}+23z_{m-1}+15z_m,\qquad
  \Delta a_m=6z_{m-1}+18z_m .
\]
In particular equality for two profiles differing by at most 16 coordinatewise implies an isomorphism by exchanging the two sides. Neither the transferred star size \(r\) nor the actual degrees need be small.

More generally, **without a terminal hypothesis**, let \(p\) be the reduced denominator exponent in base 3 of \(\sum_i a_i(-1/3)^i\). If \(p\ge2\), equality forces the first two ternary carry conditions below, including the reverse condition to precision \(2p-m\) when positive.

## 2. Two forward evaluations and a root ratio

Let \(F(U)\) be the ordinary four-color polynomial at \(t=1\), summing \(q^{\sum c_v}\) over proper colorings by \(0,1,2,3\). Let \(B^r U\) denote adding \(r\) leaves at the root. For a root color \(c\), put \(W_c=\sum_{d\ne c}q^d\), and write \(U_c\) for the contribution to \(F(U)\) with that root color, including its own weight. The comparison is precisely
\[
       \sum_{c\ne d} U_c V_d(W_c^r-W_d^r)=0 .
\]
Adding the zero diagonal terms proves the same as
\[
                  F(B^r U)/F(U)=F(B^r V)/F(V).                    \tag{1}
\]

For each \(t=-1/2,-1/3\), the unrooted distance evaluation \(\mathcal D(t)=\sum_{\{i,j\},i\ne j} t^{\mathrm{dist}(i,j)}\) is fixed by the full specialization, by dec14-caterpillar-binary.md §1. If \(R_U(t)=1+\sum a_i t^i\), the change of distance evaluation on moving the star is
\[
                  r t(1-t)(R_U(t)-R_V(t))
\]
up to sign, since only distances from the new leaves to the two fragments can change. Thus \(R_U=R_V\) at both points. For \(t=-1/3\), (1) alone also gives this equality by the variance of the total color sum as in §3.

For \(b=2,3\) set
\[
 x_{b,i}=\frac1b\sum_{j\ge i} a_j(-1/b)^{j-i},
 \qquad k_{b,i}=x'_{b,i}-x_{b,i}.
\]
The two evaluations give \(k_{b,1}=0\), and \(a_i=b x_{b,i}+x_{b,i+1}\) then gives integral carries. In particular the two initial ternary depths agree. Under the longest-terminal hypothesis \(p=m\); the other length must be \(m\) too and its terminal count prime to 3. If \(m=1\), the forward value already identifies the profile. We may assume \(p\ge2\) below.

## 3. A reverse evaluation from just the second and fourth centered coefficients

Write \(x_i=x_{3,i}\), \(k_i=k_{3,i}\), \(n=|U|\), \(q=1+3w\), and
\[
  f_U=\frac{q^{-3n/2}F(U)}{4\cdot3^{n-1}},\quad
  f_{U,c}=\frac{q^{-3n/2}U_c}{4\cdot3^{n-1}},\qquad
  T_c=\frac{q^{-3/2}W_c}{3},\qquad D_U=\frac{f_{B^r U}-f_U}{r}.
\]
All are formal series over the rationals; \(T_c\) and \(3^{m-1}f_{U,c}\) have coefficients integral at 3. For the latter, factor one 3 for each pendant leaf in the fragment description; there are at least \(n-m\) such leaves. Ordinary binomial powers with half-integer exponents here have denominators powers of two before the substitution, by the square-root recurrence. Write \(\gamma_c=3/2-c=[w]T_c\).

The constant of \(f_U\) is one, its linear coefficient zero, by color reflection. Its quadratic coefficient is \((9/2)\operatorname{Var}_U\), with variance taken for the sum of colors in a uniform proper four-coloring. This follows by expanding \(q^{\sum(c_v-3/2)}\). Adjacent colors transmit centered functions by \(t=-1/3\), so \(\operatorname{Var}_U=(5/4)(n+2\mathcal D_U(t))\). The variance change when adding the star gives
\[
 d_2=[w^2]D_U=\frac{45}{8}(1+2t R_U(t)+(r-1)t^2)
                 =\frac58(r+2+6x_1).
\]
Thus \(d_2\) is common to the two sides by (1), and \(v_3(d_2)=1-p\) since \(p\ge2\).

We claim that
\[
        3^{m-1}[w^4](D_U-D_V)
                   \ \text{is integral at 3}.                      \tag{2}
\]
For \(3\nmid r\) this is immediate. To include every \(r\), note
\[
 D_U=\sum_c f_{U,c}\frac{T_c^r-1}{r}.
\]
Through degree four, the only possibly nonintegral coefficient of \((T_c^r-1)/r\) is at degree three, and it equals \(\kappa\gamma_c\) modulo 3-integral numbers, \(\kappa=(r-1)(r-2)/6\). In fact the third binomial coefficient divided by \(r\) is \(\kappa\), the cubic of \(T_c-1\) contributes \(\gamma_c^3\) in degree three and a multiple of 3 in degree four, \(\gamma_c^3\equiv\gamma_c\bmod3\), and \(\binom r4/r\) is integral at 3. Therefore \(3^{m-1}[w^4]D_U\) agrees modulo 3-integral numbers with
\(\kappa3^{m-1}\sum_c\gamma_c[w] f_{U,c}\).
This equals \(\kappa3^{m-1}d_2\) modulo 3-integral numbers because \(f_{U,c}(0)=1/4\), \(m\ge2\), and the remaining quadratic terms in \((T_c^r-1)/r\) are integral. The same applies to \(V\), proving (2).

The ratio equality gives \(D_U f_V=D_V f_U\). In degree four,
\[
 [w^4](D_U-D_V)=d_2[w^2](f_U-f_V).
\]
Consequently \(v_3([w^2](f_U-f_V))\ge p-m\).

Express this last observation as a reverse congruence. The contribution of each centered child color minus \(t\) times its parent color is orthogonal to all earlier colors in a parent-before-child order, with variance \((5/4)(1-t^2)\). In the total sum its coefficient is the total transmission to its descendants, equal to 1 at leaves and \(1-x_i\) at the path site \(i\). The root itself has variance \(5/4\) with coefficient \(1-x_1\). Thus for a positive length \(j\le m\)
\[
 \operatorname{Var}_U=\tfrac54\big[(1-x_1)^2+
 (1-t^2)(n-j+\sum_{i=2}^j(1-x_i)^2)\big].
\]
Since \(x_1=x'_1\), multiplication by \(9/2\) shows
\[
 v_3\left(\sum_i((x'_i)^2-x_i^2)\right)\ge p-m.
\]
Here the omitted linear and count differences are integers, and \((9/2)(5/4)(1-t^2)=5\) is a unit. But the sum inside is congruent modulo integers to \(2x_1\sum_i k_i(-3)^{i-1}\), by the coordinate recurrence. This proves
\[
                 v_3\left(\sum_i k_i(-3)^{i-1}\right)\ge 2p-m .    \tag{3}
\]

## 4. Consequences of the three forced evaluations

Assume \(p=m\). Put \(l=k_2-k_3\) in vector notation, and let \(S\) denote forward shift of zero-padded sequences. From \((2+S)k_2=(3+S)k_3\) we get
\[
 k_3=(2+S)l,\qquad k_2=(3+S)l,\qquad
 \Delta a=(6+5S+S^2)l,\qquad l_1=l_2=0 .
\]
If \(L=\sum_i l_i(-3)^{i-1}\), then \(3\sum_i k_i(-3)^{i-1}=5L+l_1\). Thus \(3^{m+1}\mid L\) by (3). Write \(l_i=3z_i+z_{i-1}\) successively from \(z_0=0\). The divisibility gives integers \(z_1,\ldots,z_m\) and \(3\mid z_m\): by telescoping \(L=3z_m(-3)^{m-1}\), and the same computation modulo \(3^j\) on each prefix gives integrality inductively. Also \(z_1=z_2=0\). Direct substitution gives the stated stencil. The first nonzero \(\Delta a_i\) equals \(l_{i+2}=3z_{i+2}\), and the last is \(6l_j\) for the last nonzero \(l_j\).

Suppose that the profile differences have maximum absolute value at most 16. Back substitution in \(k_3\), then \(l\), gives \(\|k_3\|_\infty<8,\ \|l\|_\infty<8\), by summing finite geometric series at ratios \(1/3,1/2\), respectively. Forward substitution in \(z\) gives \(\|z\|_\infty<4\). Thus \(z_m=0\), since otherwise the last stencil coefficient has magnitude at least \(54-18>16\). Suppose \(j<m\) is the last nonzero \(z\) position. The equation \(|23z_j+6z_{j-1}|\le16\) forces \(|z_j|=1\) and \(|z_{j-1}|\ge2\) of opposite sign. If the latter were 3, the preceding coefficient would have magnitude at least \(69-16-18>16\). So \(|z_{j-1}|=2\), and \(|23z_{j-1}+16z_j+6z_{j-2}|\le16\) forces \(|z_{j-2}|=3\) of the same sign as \(z_j\). At \(j-2\) the magnitude is then at least \(69-32+3-18>16\), impossible. All preceded indices exist whenever needed because \(z_0=z_1=z_2=0\). This proves the theorem.

The bound 17 is sharp **for these three arithmetic tests**, not asserted sharp for the coloring invariant. For instance \(z=(0,0,-1,1,0)\) gives \(\Delta a=(-3,-13,-7,17,6)\), passing the two forward evaluations and (3). A companion script checks the fourth-coefficient calculation and the stencil identities, and directly verifies that this test obstruction is not itself a polynomial collision.
