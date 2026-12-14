# The location of the first mismatch: an exact two-ended congruence

An additional inverse for the 4-color diagonal-gauge problem in Bingham
et al. Conjecture 6.1, using dec14-caterpillar-gomega.md and adic.md.
All hypotheses on the two words and gauge are those of gomega.md.
The conclusion strengthens the single-join applications in rays.md;
it is not an unconditional scalar inverse.

**Proposition.** Suppose two unequal words have a common prefix of
length p, then a first different pair a,b. Count indices starting at 1.
Take the phase h at the left. If i is the first index in the common
prefix with $f_i\not\equiv h\pmod3$, then
\[
                    f_j\equiv0\pmod3\qquad(i<j\le p).           \tag{1}
\]
Apply the same rule independently from the right with the right phase.
In particular for a bare phase, at most one nonmultiple of three may
precede the first discrepancy. Assume throughout that $a<b$ by
interchanging words; the earlier results gauge.md, inventory.md,
dif.md and adic.md give $a\ge9$, $3\mid a,b$. The case when no i
exists imposes no assertion.

## 1. The two valuations

Use the parameter $H=(1+q+q^2)/(q-1)$ and the primitive cube root
$\omega=q(0)$ as in adic.md. Work first in characteristic zero in H;
on the leading coefficients use the valuation v at $\pi=\omega-1$,
$v(\pi)=1$, $v(3)=2$. Write $S=\sum_{j\le p}f_j+a$ and
$d=\#\{\text{leading zeroes}\}$. For the normalized terminal
inverse covector $\rho(W)=\mathbf1^\top-3x(W)^\top$ from adic.md §2
put
\[
                        R(W)=(\rho_0-\rho_3)/(\rho_0+\rho_3).
\]
The denominator is a unit in that note's integral ring. Each common
letter contracts differences of x by 3 in this ring. Thus
\[
                        R(W')-R(W)\in3^{p+1}\mathcal R.         \tag{2}
\]
Any first nonzero H coefficient of the difference has v at least
$2p+2$, by freeness of $\mathcal R$ and the H-order observation
in adic.md §1.

At H=0 every such R has v at least three: the two extreme entries
of $s_f$ agree modulo $\pi$ in (2) of adic.md, and this is also true
of the terminal eigenrow after subtracting 1 and dividing by 3.
For a positive f the projective update at H=0 is exactly
\[
                  R\longmapsto 3\frac{(1-\omega^f)+(1+\omega^f)R}
                                        {(1+\omega^f)+(1-\omega^f)R}.
\]
It increases the valuation of differences by exactly two. A zero
letter increases the valuation of R by exactly two, since the two
extreme weights in $s_0$ coincide and both normalizations are units.
For $h=0$ put $R_*=0$; for $h=1$ take the fixed point of the update
for 1 with $v(R_*)=3$. Then
\[
                   v(R(W)|_{H=0}-R_*)=3+2(i-1).               \tag{3}
\]
Indeed at letter i the two leading terms of the update indexed by
residues 1 and 2 are opposite, of valuation three; residue 0 gives
strictly higher valuation. Apply the preceding contractions at the
earlier indices.

## 2. The discrepancy of image planes

Argue by contradiction and let j be the greatest index in the common
prefix with $3\nmid f_j$. Suppose $j>i$. Use the two fixed incoming
spectral columns of gomega.md §1, representing the image as a graph
G from coordinates P (1,2) to Q (0,3). For h=0 remove the first
A by row scaling; for h=1 with $d=0$ remove $T_1$, reducing the
first exponent by one; for h=1 with $d>0$ keep the external
$A^{d+1}$ separate. Put $N=S-[h=1,\ d=0]$. Immediately before this
external matrix, i.e. just after applying the first positive power
of B in the right-to-left evaluation, the difference of graphs is
\[
                   G'-G=H^N u r+O(H^{N+1}),                    \tag{4}
\]
where u is a 2-vector and r a row of length two. They obey
\[
          v(r_1)=v(r_2)=0,\qquad v(u_0-u_3)=1+2(p+1-j).          \tag{5}
\]
Here is the proof with normalization. At $\omega$ in the even
space of gomega.md, $A_e^l\equiv(-1)^{l-1} A_e\bmod\pi$, since
$A\equiv\mathbf1\mathbf1^\top-I$ and $4\equiv1\bmod3$.
Thus $V_l$ reduces to a signed swap, and $r_l\equiv(1,1)$.
The mismatch at a,b starts (4) at order a with column $(1,1)^\top$
up to sign, since $\omega^a=1$. Its row is $r_l$ at the following
positive letter (which exists by the reversed mismatch and equal
inventory) times $\operatorname{diag}(-1,\omega^2)^{-a}$: at the
root $B_P/(q-1)=\operatorname{diag}(-1,\omega^2)$.

The differential of the graph update by $A^l$ at zero multiplies
on the right by $V_l^{-1}$ and on the left by the Schur complement
of $V_l$ in $A^l$. Its even and odd Q eigenvalues are
$3^l/\det V_l,(-1)^l$ respectively, by the even determinant and the
odd invariant line. Every intervening positive letter f adds f to
the H-order, multiplies r by the same unit diagonal at exponent
$-f$, and multiplies u by $\operatorname{diag}(\omega^f,1)$.
This gives the assertions on r. The even column is suppressed by
v equal to twice each distance traversed until the rightmost
nonmultiple j. The total distance at that point is $p+1-j$.
The multiplication at j creates an odd coordinate of v precisely
$1+2(p+1-j)$. There is a positive distance before the next
multiplication, so its even coordinate then has strictly higher v.
All subsequent multiplications preserve that odd valuation: their
odd-to-odd factor $(1+\omega^f)/2$ is a unit, and the intervening
Schur step again suppresses the even component. The possible
reduction of the first exponent does not affect j since $j>1$.
This proves (4),(5).

We use the following simple implication of the gauge. If $Y,Y'$
are the two-column graph matrices after the external matrix and
after applying the left spectral rows, then
\[
                           Y'=C Y E                             \tag{6}
\]
for an invertible two-by-two basis change E. All fixed row scalings
commute with C. In each case below, normalize C by one scalar to
$C=I+H^k C^{(k)}+O(H^{k+1})$ at the specified k (gomega.md).
Then $E=I+O(H^k)$ by taking two independent limiting rows in (6).
In particular, two rows with the same limiting restriction have
at order k a difference of variations equal to the difference of
their diagonal coefficients times the common limiting row.

## 3. Bare phase

Here $d=0$ and $N=S$. The three ordinary rows vary only at order S
by (4); their three distinct projective limits force their C ratios
to be one modulo $H^S$ (compare their minors). Normalize to make
one ordinary coefficient 1, so also $E=I+O(H^S)$. For the dark row
use the normalization of gomega.md §2 and then divide by H. Its
limiting projection is a nonzero row w with minimum v at least
one: the coefficient there is calculated in $\beta=(q-1)H$,
all its entries before multiplying by $\pi$ being integral at
$\pi$ by $V_l$ invertible modulo $\pi$ and 2 a unit.
The variation at $k=S-1$ is exactly $(u_0-u_3)r$. By (6) this equals
$c w$, where c is the order k coefficient of the relative dark
scaling. In particular $c\ne0$ and
\[
                           v(c)\le 2(p+1-j).
\]
The inverse covector changes projectively by the inverse of the
left physical gauge; its terminal right factor is scalar. At
$H=0$ only the dark eigenrow has a nonzero odd Q component, and
that row is itself purely odd. Hence at order k the change of R is
$-c R(W)|_{H=0}$. By (3) its valuation is at most
\[
                  2(p+1-j)+3+2(i-1)=2p+3+2(i-j)<2p+2,
\]
contradicting (2).

## 4. Occupied phase

Here $k=N$. The two big rows have zero Q part at $H=0$ before any
external multiplication. The two small rows at the same point have
P part $(1,1)$, Q sum $-1$, and Q ratios $R_*,R_\circ$ with
$v(R_*)=3$, $v(R_\circ)=-1$. Indeed these ratios are the fixed
points of the update for 1: their rows are projectively invariant
under the inverse step, or substitute the expressions in
gomega.md §2. The two valuations follow from the fixed-point
quadratic. These rows have identical limiting projections w in (6),
namely $(1,1)$ when $d=0$ and $3(A_e^d)_{eP}$ when $d>0$.
Thus the minimum valuation of w is $2[d>0]$.

In (4) the external matrix when present acts on the odd direction
by $(-1)^{d+1}$. Consequently the difference of the two small-row
variations at order k is, up to sign,
\[
                        (R_*-R_\circ)(u_0-u_3) r/2.
\]
By (6) it equals c w for c the difference of the small-row scaling
coefficients. Thus
\[
                        v(c)=2(p+1-j)-2[d>0].
\]
The limiting Q projection of the inverse covector is obtained solely
from those two small rows. In projective coordinates
$(R-R_*)/(R-R_\circ)$ a relative change in their scalings acts
multiplicatively. Equivalently, the order k change of R itself,
up to sign, is
\[
                     c\frac{(R-R_*)(R-R_\circ)}{R_*-R_\circ}
                                   \quad\text{at }H=0 .
\]
Higher-order variation of the eigenbasis does not affect this
coefficient because the normalized physical gauge starts at order k
and the eigenbasis is regular and invertible. By (3) its valuation
is $2(p+1-j)-2[d>0]+3+2(i-1)<2p+2$, again impossible. This proves
the proposition.

In this argument projective order-k variation refers to equality
of the two original rows up to an overall scalar, followed by taking
a ratio with unit denominator. Thus common low-order terms in the
original rows do not enter the order-k calculation. All k used
above are positive.
