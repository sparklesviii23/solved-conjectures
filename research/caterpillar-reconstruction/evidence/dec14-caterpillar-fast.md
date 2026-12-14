# A fast-plane inverse at zero for corridors without 2

For Bingham et al. Conjecture 6.1, in the four-color notation and
setting of dec14-caterpillar-gauge.md. This is a conditional transfer
theorem as used in rays.md §6, not the unrestricted scalar conjecture.
Dependencies: gauge.md, inventory.md, dif.md, adic.md.
The three-color comparisons are not required.

**Proposition.** Suppose the target word W has no letter 2. Compare
the spectral matrices up to independent label-preserving row and
column scalings as in gauge.md. Then W is recovered uniquely against unrestricted rivals. Arbitrary
zeroes, ones and letters of any size at least three are allowed.

## 1. Conventions, the small branch, and the fast plane

Use colors $0,1,2,3$, $X=\operatorname{diag}(q^i)_i$,
$K=\mathbf1\mathbf1^\top-I$, $A=K X$, $B=(\operatorname{tr}X)I-X$,
$T_f=A B^f$; take products $T_W$ in word order. Write the first
discrepancy as $UaV,UbV'$ after $U=f_1\ldots f_p$, $a<b$. From
gauge.md, inventory.md, dif.md and adic.md both inventories are equal,
$p\ge1$, $a\ge9$, $b-a\ge9$, and $3\mid a,b$. In particular neither
candidate uses 2. The words start with letters different from h.

Use the ordinary order in q at zero in characteristic zero. A right
eigenvector $p_j$ of $T_h$ at $\lambda_j$ has coordinates
$\lambda_j/(\lambda_j+d_i)$ with $d_i=q^i B_i^h$; the corresponding
left row $L_j$ has entries $d_i/(\lambda_j+d_i)$ of sum one.
These formulas and the following leading terms follow from
$\sum_i d_i/(\lambda+d_i)=1$. For both phases the slowest root is
$\lambda_3\sim-3q^3/2$, and the second slowest is
$\lambda_2\sim-2q^2$. The two fast roots are asymptotic to
$\pm\sqrt q$ for $h=0$ and $\pm q$ for $h=1$. In the latter case
use the characteristic polynomial or clear the two leading
denominators before taking limits. All four are simple. The
eigenvectors have the following projective limits:
\[
\begin{array}{c|c|c}
j& p_j & L_j\\ \hline
3&(0,0,0,1)& (1,1,1,-2)\\
2&(0,0,2,1)& (1,1,-1,0)\\
\pm,\ h=0&(0,1,1,1)&(1,0,0,0)\\
+,\ h=1&(1/2,1/2,1,1)&(1,1,0,0)\\
-,\ h=1&(1,-1,0,0)&(1,-1,0,0)
\end{array}                                                     \tag{1}
\]
For instance the last pair has opposite leading values at 0,1
since the denominator of each is $o(q)$ and the secular sum is
constant. Throughout, fixed eigenvector normalizations may be changed.

Start on the right with the fast eigenplane of $T_t$, t the right
phase, and with the normalized slowest left eigenrow of $T_t$.
For a word R let $\Gamma_R$ be the image of that plane by $T_R$,
and $\rho_R$ the inverse image row, that is the terminal row times
$T_R^{-1}$, normalized to sum one. They annihilate each other.
The gauge comparison gives, in physical coordinates, a matrix C
diagonal in the left phase eigenbasis with
\[
         \Gamma_{W'}=C\Gamma_W,\qquad \rho_{W'}\sim\rho_W C^{-1}.
                                                                   \tag{2}
\]
The right diagonal scaling preserves the chosen eigenplane and
acts by a scalar on the terminal row. Because C commutes with
$T_h$, after applying $T_h^{-1}$ to both planes their comparison
still uses C. Thus for $W=fR$ we may use the plane
$B^{f-h}\Gamma_R$ in (2). The corresponding row is
$\rho_R B^{h-f}$ up to scale, since $\rho_W T_h\sim\rho_R B^{h-f}$.

### Integral fast graphs

Call $f=0,1$ low, and $f\ge3$ high. A graph in natural coordinates
for a high first letter uses columns 1,2 and rows 0,3; for a low
one use columns 1,0 and rows 2,3. That is, the two-column frame is
the identity on the two column indices, and the indicated submatrix
G on the two row indices. Write
$G=\left(\begin{smallmatrix}x&y\\z&w\end{smallmatrix}\right)$.
Each $\Gamma_R$ in these natural coordinates has all four entries
in $1+q\mathbb Z[[q]]$. For the empty word use low coordinates.
Changing to the opposite type replaces G by
\[
            \begin{pmatrix}-x/y&1/y\\z-wx/y&w/y\end{pmatrix}.   \tag{3}
\]
Both charts therefore always have integral entries and $y,w$
have constant term one.

Here are details. In the coordinates for f, with s the first
row index and k the second column index, put $d_i=q^i B_i^f$,
$D_L=\operatorname{diag}(d_s,d_3)$, $D_J=\operatorname{diag}(d_1,d_k)$,
$P=D_L G D_J^{-1}$, where G is the input in these coordinates.
With $\mathcal J$ the two-by-two all-ones matrix and $S_2$ the
two-by-two swap, the graph update is
\[
      G_{\rm out}=(\mathcal J+S_2P)(S_2+\mathcal J P)^{-1}.      \tag{4}
\]
Every entry of P is divisible by q: the two selected column
weights have strictly lower orders than the two discarded ones,
using $f\ne2$. Hence (4) has constant entries one. For the
terminal plane iterate (4) for $f=t$ from the all-ones graph
to its unique fixed point by q-adic contraction. It is the fast
plane: the two-by-two action there is
$(S_2+\mathcal J P)D_J$, with determinant of order $1+t$ and
trace of order at least one for $t=0$ and at least two for $t=1$,
hence both roots fast. This proves the assertion, including
integrality without a bounded-degree hypothesis.

For later use the row 3, column 2 entry w in **high coordinates**
has
\[
             [q^2]w\in\{-3,-2,0,1,2,4\}.                      \tag{5}
\]
To check, let $(v,u)$ be the constant first column of the input
in the chart for its new leading letter: $(1,1)$ or $(-1,0)$ by
(3). If f is high, (4) gives $[q^2]w=-[f=3]v-2u$.
If low, write $P=(\begin{smallmatrix}p_1&p_2\\r_1&r_2\end{smallmatrix})$.
In either low case $p_1=qv+q^2 v_1+O(q^3)$,
$r_1=q^2u+O(q^3)$, $p_2=O(q)$, $r_2=O(q^2)$, where $v_1$
is the first-order term of the input x plus $f v$. The output
w in high coordinates is $w_{\rm out}/y_{\rm out}$, thus
\[
       \frac{1-r_1+p_2+r_2+p_1r_2-p_2r_1}
            {1-p_1+p_2+r_2-p_1r_2+p_2r_1}.
\]
Its quadratic coefficient is $v^2+v_1-u-fv=1+[q]x-u$. If the input
is itself low then $[q]x=-2[f'=1]$ from (4), with $f'$ its leading
letter (use t for the empty input); if high then $[q]x=1+2[f'=3]$
by (3),(4). This proves (5). Also in high coordinates, when a word starts with two zeroes,
\[
                   z=-q+O(q^2),\qquad w=1+q+O(q^3).                 \tag{6}
\]
For the linear terms apply (3) to the low output of (4), which
has entries $1,1-2q;1,1-q$ modulo $q^2$ in row order.

## 2. The slow inverse forces a dyadic test

Write $\rho_R^\top=\mathbf1-3\chi(R)$, with $\chi(R)$ of sum one.
Then
\[
       \chi(fR)_i=\frac{\rho_{R,i}/d_i}
                            {\sum_j\rho_{R,j}/d_j}.             \tag{7}
\]
The terminal value is $\chi(\varnothing)(0)=e_3$ by (1).
Inductively at q=0 the vector $\chi(R)$ equals $(1-r,0,0,r)$ with
$r=r_R$ an integer. Put
\[
               X_R=3r_R-2,\qquad Y_R=1-3r_R;
\]
these are the respective values of $\rho_0,\rho_3$, both prime to
three. Formula (7) yields
\[
 r_{fR}=
       \begin{cases}1& f=0,1,\\3r_R-1& f=3,\\0& f\ge4.\end{cases}       \tag{8}
\]
Indeed after clearing the leading power the denominator is $Y_R$,
$X_R+Y_R=-1$, or $X_R$, respectively. Thus
$r_R=(1\pm3^\ell)/2$, with $\ell$ the initial number of threes.

For a suffix pair after removal of part of the common prefix, write
$\Delta$ for the rival value minus the original. Start with the suffixes
$aV,bV'$. At these the difference $\Delta\chi$ has exact order
$m=a-3\ge6$ in q; its coefficient is $c(e_3-e_0)$, where
$c=-Y_V/X_V$ by (7). For later use let $\lambda=Y_V/X_V$: it is
a rational 3-adic unit of absolute value at most 2, and it is an
integer only for $r_V=1$, when $\lambda=-2$. This uses $X_V+Y_V=-1$
and $X_V\equiv1\bmod 3$.

Prepend the common letters, right to left. Use H for the direction
$e_3-e_0$, Z for $e_3-e_2$. At each step the new leading direction
and the change of order and absolute coefficient are
\[
\begin{array}{c|c|c|c}
 f & \text{new direction}&m_{\rm new}-m&|c_{\rm new}/c|\\ \hline
 0,1& Z&1&3/Y_R^2\\
 3&H&0&3\\
 \ge4&H&f-3&3/X_R^2 .
\end{array}                                                     \tag{9}
\]
Here R is the input suffix. For a high output use coordinate 3 of
(7); the other two nondominant coordinates 1,2 have higher difference
order, by their extra powers of q. If the input direction is H, use
$X_R+Y_R=-1$ and $\Delta X=-\Delta Y$ at leading order, where
$\Delta X,\Delta Y$ denote variations of coordinates 0,3 of the row
$\rho_R$. For input Z use $X_R=1,\Delta X=0$ there. For low output
use coordinate 2, whose leading ratio is $q\rho_2/\rho_3$; coordinates
0,1 cost at least $q^2$. For H input $\Delta\rho_2$ vanishes to
leading order, and for Z use $Y_R=-2,\Delta\rho_2=-\Delta Y$. This
proves (9). In particular at any step with j prepended letters
\[
                |c|=|\lambda|3^j/D^2,                         \tag{10}
\]
where D is a positive integer prime to 3, the product of all the
absolute reset denominators $|Y_R|$ or $|X_R|$ in (9).

An observation used twice below: if (10) is at a high-leading word,
$r$ its value in (8), $Y=1-3r$, and
\[
                        \frac{|c|}{|Y(1-r)|}\in\mathbb Z,       \tag{11}
\]
then $\lambda=-2$, $D=1$, and this word has an alternating prefix
of high letters at least four and low letters, up to and including
the mismatch, which is high. Indeed the rational denominator of
$\lambda$ is prime to three, and $Y$ and $1-r$ are also prime to
three for a high word by (8). Hence (11) forces $\lambda=-2$ and
$D^2|Y(1-r)|\le2$. An initial 3 violates the latter because then
$r\le-1$ or $r\ge2$ with $|Y|\ge4$. A block of threes further in
would create a reset of absolute denominator at least four. Finally,
two consecutive lows or two consecutive highs at least four create
a reset of absolute denominator two, also excluded.

## 3. The spectral test when the first letter is high

Let $W=fR$ with $f\ge3$; here and below the notation includes the
rival pair. Write m,c for the order and coefficient at W, $m_R,c_R$
for those at R, so $m=m_R+f-3$. Compare the two planes
$B^{f-h}\Gamma_R$ in the high chart. Write $d=\operatorname{ord}
\Delta G_3$ at R for the order of the row 3 variation in that
chart, allowing infinity. Row 0 varies at order at least
$\min(d,m_R)$: use $\rho_R\Gamma_R=0$ and $X_R\ne0$. In the stripped
plane row 0 is multiplied by $q^{f-h}$ times units, and row 3 by
units with constant term one.

Take the left eigenrows on this plane, normalizing the fast ones
to have 1 at color 1. For the fast labels and for labels 2,3 the
respective limiting rows in the two-column frame are
\[
                  (1,0),\quad (1,-1),\quad(1-2z(0),-1),         \tag{12}
\]
where z is from R in high coordinates. The first two limits are
independent. At order $k=\min(d,m)$ the only possible variation is
on row 3 and is $-2\Delta G_3$ at that order. Indeed a possible
$q^{-1/2}$ on color 0 for the fast rows is harmless since
$f-h-1/2>f-3$, and the fast rows and row 2 vanish on color 3 in
the limit.

To compare with C, put $a_j=\rho_W p_j$, so the eigenvalues of C
are proportional to $a_j/a'_j$ by (2). Use the normalization (1).
For h zero the limits on the fast pair and 2 are all
$2+Y_W=3(1-r_W)$; for h one the fast positive limit is
$(2+Y_W)/2$, the fast negative limit its opposite up to a nonzero
constant, and the limit at 2 is $2+Y_W$. More explicitly at the
negative fast label the limit is $X_W-1=-(2+Y_W)$. In both phases
the limit at 3 is $Y_W$. All are nonzero. The leading variations of
these limits at order m follow by varying r by c, since the direction
is H. Thus after normalizing C the first three eigenvalues equal
one through order m, while the fourth differs at order m by a
coefficient of absolute value
\[
               \left|c\,\frac{d}{dr}
                          \log\frac{1-3r}{1-r}\right|_{r=r_W}
                         =\frac{2|c|}{|Y_W(1-r_W)|}.           \tag{13}
\]

In detail, if F denotes the spectral frame of four rows, (2) says
$F'=C_{\rm diag} F E$ for a single two-by-two change E of frame.
Since two independent limiting rows have zero variation and zero
scaling change through order k, $E=I+o(q^k)$. Hence the variation
at row 3 forces $d=m$ (neither strictly smaller nor strictly larger
is possible). Its second component, by (12),(13), is precisely
(11) in absolute value for the integral coefficient $[q^m]\Delta w$.
Thus the necessary alternation of §2 holds. We contradict $d=m$
in §5.

## 4. A low first letter

Here $(h,f)=(1,0)$ or $(0,1)$. Use the stripped comparison (2),
at $B^{f-h}\Gamma_R$, with $a_j=\rho_R B^{h-f}p_j$. In this
section only, m,c are measured at R, $X=X_R,Y=Y_R$ and
$\Delta Y=-3c$ denotes the order-m variation at $\rho_{R,3}$.
If R starts high, the variation of $\rho_{R,0}$ at this order is
$-\Delta Y$ and that of $\rho_{R,2}$ is zero. If R starts low, the
roles of these two coordinates are interchanged; then $Y=-2$.
In the low case denote the suffix after this first low of R by N.
From (7), $\rho_{R,2}=1-3q/Y_N+O(q^2)$,
$\rho_{R,3}=-2+3q/Y_N+O(q^2)$ and $\rho_{R,0},\rho_{R,1}=1+O(q^2)$.
Define $k=m$ in the high case and $k=m-1$ in the low case.

For both comparisons, $a_2$ tends to $2+Y$ and $a_3$ to Y.
In the low case $a_2$ has exact order one:
\[
             [q]a_2=
           \begin{cases}\tfrac12-3/Y_N&h=1,\\
                         -\tfrac72-3/Y_N&h=0 .\end{cases}      \tag{14}
\]
For verification the secular equation gives
$\lambda_2=-2q^2+\tfrac32 q^3+O(q^4)$ for either phase. The first
coordinate of $p_2$ is $-2q^{2-h}(1+O(q))$, the others are
$-2q,2+(\tfrac32+2h)q,1+q/2$ up to $O(q^2)$. Substitute to get
(14), whose entries cannot vanish for these integer values of $Y_N$.
The variation of $a_2$ at order m is $-\Delta Y$ in the low case.
Thus in that case the only change in $C_{\rm diag}$ through order k
is $c_2=\Delta Y/([q]a_2)$ at label 2. The fast entries are checked
below.

### $h=1,f=0$

Use low coordinates at R. For the stripped graph the first column
of its variable rows is multiplied by units with leading term one,
the second by q times such units. With the fast rows of (1) the
four limiting rows of the spectral frame are
\[
              (1,1),\ (1,-1),\ (1-x(0),1),\
                                 (1+x(0)-2z(0),1).              \tag{15}
\]
The fast $a_j$ tend to $3/2+Y$ and $-1$, both nonzero. Thus the
scaling variations start at order at least k. No graph variation
can occur in the stripped graph before k: at its first such order
the two fast rows do not vary, forcing zero basis change there,
and the small rows detect both variable graph rows via the invertible
matrix with rows $(-1,0),(1,-2)$. These statements follow immediately
by expanding the frame comparison in §3.

If R starts high, the scaling coefficients at order k are
\[
       c_+=-2\Delta Y/(3+2Y),\qquad c_-=0,\qquad
       c_2=-\Delta Y/(2+Y),\qquad c_3=-\Delta Y/Y.
\]
The basis change there is $-c_+\mathcal J/2$ by (15). Use
the first components only, since the second column was scaled
by q.
Since $x(0)=-1,z(0)=0$, those components give
\[
      -\Delta x=2c_2-3c_+/2,\qquad \Delta x-2\Delta z=-c_+/2.
\]
Here $\Delta x,\Delta z$ are the order-m coefficients. Hence
\[
                 \Delta z=-\Delta Y/((Y+2)(2Y+3)).
\]
This is not integral: $Y+2=3(1-r_R)$ with $1-r_R$ prime to three,
$2Y+3$ prime to three, and for $r_R=0,-1,2,-4,5,\dots$ one has
$|2Y+3|\ge5$, whereas $|\lambda|\le2$. Use (10).

If R starts low, the frame change at k is zero, and the second
component at label 2 gives
\[
                 \left|[q^{m-2}]\Delta y\right|
                   =\left|\frac{2Y_N\Delta Y}{Y_N-6}\right| .
\]
By (9),(10) the denominator $D^2$ in c includes $Y_N^2$.
But $Y_N$ and $Y_N-6$ are prime to three, and
$|Y_N(Y_N-6)|\ge5$ for nonzero integers $Y_N\ne6$.
The numerator can supply at most $2|\lambda|\le4$ away from
powers of three. This again contradicts integrality.

### $h=0,f=1$

Use high coordinates at R. The limiting spectral rows are (12),
since row 0 acquires a factor q and the order $-1/2$ in the fast
normalization is harmless. The fast $a_j$ have leading terms
$\pm q^{-1/2}X$ and undergo relative variations only from order m.
As in §3, the unstripped row 0 variation is of order at least the
minimum of the row 3 variation order and m. Thus row 3 cannot
vary before k, by the independent fast and label-2 frames. At k
the only spectral-frame variation is $-2\Delta G_3$ at label 3.
Normalize $C_{\rm diag}$ by the common relative change of the two
fast scalings through this order. Denote the other two coefficients
at k by $c_2,c_3$. Then the frame change has first row zero and
second row $(c_2,-c_2)$, by (12). Consequently
\[
                   |[q^k]\Delta w|=|c_3-c_2|/2 .
\]
For R low this equals $|Y_N\Delta Y/(7Y_N+6)|$, impossible as
$Y_N,7Y_N+6$ are prime to three and $|Y_N(7Y_N+6)|>2$ for every
$Y_N\equiv1\bmod3$ integer. Here use $D$ divisible by $|Y_N|$ as
before. For R high it equals $|\Delta Y/(Y(Y+2))|$, since the
coefficient difference is unaffected by common normalization.
This is (11) at R. Thus R alternates through the mismatch, and
its row 3 must not vary before m.

## 5. The two remaining alternating cases

At the mismatch $aV,bV'$ in either remaining case,
$\lambda=-2$ implies $r_V=1$. Therefore V starts low:
it is not empty by equal inventories, and (8) excludes a high
start. By dif.md the first positive of V is at least three, and
the number of leading zeroes is 0 or 2 modulo three. Hence V starts
with two zeroes. So does $V'$, by the following short check on the
unscaled chart of gauge.md §2 **in characteristic three**.

Take the right projective vector there with initial branch
$\sim q^2$. For its normalized images $L,L'$ from V and $V'$ the
stripped comparison gives
\[
             L'\sim N_0\operatorname{diag}(B_i^{b-a})
                             (L-\theta\mathbf1),\qquad
             \theta=L_0+O(q^{a-3}),\quad N_0=I-\mathbf1\mathbf1^\top.
\]
Indeed use (1) there at a and then the forward step at b.
By adic.md the power $3^{\nu_3(b-a)}$ is at least a. Thus at
coordinates 1,2,3 the diagonal is one modulo $q^a$, and at 0
the variation costs $O(q^{a-3})$. Since $N_0$ removes constants
and L has sum zero, the two normalized images agree modulo
$q^{a-3}$, of order at least six. Rule (7) there and the coordinate
ratio of order $2-f$ detect the initial zero. Stripping it costs
at most two orders by the same rule (the forward step has integral
entries and output minimum order two on this normalized input).
Hence the second zero is detected as well.

Return to characteristic zero. By (6) on both tails, at the mismatch
the graph input P of (4) in high coordinates has first row
$O(q^{a-2})$, lower-left entry $-q^3+O(q^4)$, and lower-right entry
\[
        q(B_3/B_2)^a w=q+q^2+a q^3+O(q^4)
\]
or the same expression with b. Thus the graph variation has exact
order three with leading matrix of rank one and row direction
$(1,0)$: the differential of (4) at zero multiplies on the left by
$S_2-2\mathcal J$ and on the right by $S_2$. The slow inverse
variation order is at least six here.

We track the graph variation while prepending the alternating
letters of §2. Suppose at some stage its order d is strictly below
the slow inverse order. In either chart both variable rows of the
leading change are nonzero and proportional: the limiting inverse
annihilates this change since $d<m$, and both its coefficients on
the variable rows are nonzero by (8). Changing charts is an integral
isomorphism (3) and multiplies the leading row direction on the right
by the matrix with rows $(1,0),(-1,1)$, since we change out of a
natural chart, with $x(0)=y(0)=1$.

From high to low the row direction $(1,0)$ is unchanged on
conversion. In $\Delta P$ the unique leading entry then comes from
row 2, column 1, increasing d by one (the possible equal column
weight at $f=1$ has zero leading variation). The differential (4)
turns this into direction $(0,1)$. From low to high, conversion
changes that direction to $(-1,1)$; in $\Delta P$ the unique
leading entry comes from row 3, column 2, increasing d by one
since $f\ge4$. Thus (4) restores direction $(1,0)$. In both cases
the slow inverse order increases by at least one by (9), preserving
strict inequality.

In §3 this reaches R (possibly just the mismatched suffix), where
the order of the row 3 variation is strictly less than $m_R\le m$,
contrary to the spectral calculation. In the last case of §4 it
reaches R with row 3 variation strictly before the order there,
again impossible. This proves the proposition.
