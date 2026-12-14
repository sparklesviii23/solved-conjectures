# Vanishing order of the diagonal gauge at a cube root

This additional lemma for Bingham et al. arXiv:2610.31785v1,
Conjecture 6.1 uses the unscaled characteristic-zero notation of
dec14-caterpillar-gauge.md. It concerns a transfer matrix up to
diagonal gauges, not unrestricted scalar inversion.

Write $X=\operatorname{diag}(1,q,q^2,q^3)$, $A=KX$,
$K=\mathbf1\mathbf1^\top-I$, and $B=(\operatorname{tr}X)I-X$.
Use $T_j=AB^j$ and $T_W=\prod T_j$ for a word W of nonnegative
integers. Suppose
\[
              P_h^{-1}T_{W'} P_t
                 =C (P_h^{-1}T_W P_t) D,                       \tag{1}
\]
with $P_h,P_t$ right eigenbases of $T_h,T_t$ respectively,
$h,t\in\{0,1\}$, and C,D nonsingular diagonal. This is the gauge in
gauge.md: the change from the bilinear form to the inverse basis
only multiplies rows by fixed nonzero factors. Each word starts
with a letter different from h and ends with a letter different
from t. Assume the words have a common nonempty prefix U, followed by different positive letters a,b,
and a common number of trailing zeroes. These assumptions hold at a
putative first mismatch (U can consist solely of zeroes if h=1) by gauge.md and inventory.md §§1–2:
oriented stripping from either end detects 0 and 1. Write
\[
                     S=\sum_{j\in U}j+\min(a,b).
\]
Assume $S\ge2$; in the intended application $\min(a,b)\ge6$. At
either primitive cube root $\omega$, for $\beta=1+q+q^2$,
\[
                C_i/C_j=1+O(\beta^{S-1})\quad\text{for all }i,j.
                                                                  \tag{2}
\]
The same holds for the physical change-of-basis matrix
$P_h C P_h^{-1}/C_j$ relative to the identity. The right version
uses reversed words and the corresponding reversed S.

## 1. Two-dimensional image graph

Call coordinates 1,2 the P coordinates and 0,3 the Q coordinates.
At $\omega$, $B_Q=\beta\operatorname{diag}(q,1)$ vanishes while
$B_P$ specializes to $\operatorname{diag}(1-\omega,1-\omega^2)$.
The anti-line $(1,0,0,-1)$ for A has eigenvalue $-1$ there. In
the even space with coordinates $(e,x,y,e)$ the matrix is
\[
       A_e=\begin{pmatrix}
          1&\omega&\omega^2\\2&0&\omega^2\\2&\omega&0
          \end{pmatrix}.
\]
For each $l\ge1$ let $V_l=(A_e^l)_{PP}$ and
$r_l=(A_e^l)_{eP} V_l^{-1}$. Then $V_l$ has odd determinant
(modulo two it is a power of an invertible weighted swap).
In particular both entries of $r_l$ have odd denominators.

Use right eigenbases regular and invertible at $\omega$; the
existence of such choices is checked below. If the common trailing
zero count is d, choose two columns of $P_t$ whose P projection
after multiplication by $A^d$ is invertible at $\omega$. This is
possible by rank. Track their image plane from right to left,
representing it by the graph $G:\mathrm P\to\mathrm Q$. Initially
G is regular. A positive letter f with $l-1$ zeroes immediately
before it acts by $A^l B^f$: first modify the graph to
\[
        \beta^f\operatorname{diag}(q^f,1)G B_P^{-f},              \tag{3}
\]
then apply $A^l$. The latter is regular on graphs near zero
because its denominator there is $V_l$, and its output at
$\omega$ has both rows $r_l$. In particular this operation
increases the order of agreement of two graphs by at least f.
At the first mismatch itself both graphs after (3) vanish
to order at least $\min(a,b)$. Working through the common
prefix to the left, the graphs immediately before the final
$A^l$, for the first positive letter, agree modulo $\beta^S$.

If $L_i$ are left eigenrows of $T_h$, apply them to any
representative two-column basis Y of this plane (including the
outer $A^l$), and write $m_{ij}=\det\binom{L_iY}{L_jY}$.
The ratios $(m'_{ik}/m_{ik})/(m'_{jk}/m_{jk})$ equal $C_i/C_j$
by (1), whenever the two minors are nonzero. A simultaneous
change of basis on the two columns for either candidate cancels.
Fixed, possibly meromorphic, row normalizations also cancel.
Thus to prove (2) it suffices to expose a connected comparison
graph on the four row indices where each comparison has two such
minors agreeing to the prescribed relative precision.

## 2. Verification at the two phases

Let $d_c=q^c B_c^h$ (here $B_c$ is the c-th diagonal of B).
The left eigenrow at $\lambda$ has entries
$d_c/(\lambda+d_c)$, with sum one. For $h=0$ the characteristic
polynomial at $\omega$ is
\[
            (\lambda+1)(\lambda^3-\lambda^2+\lambda-3),
\]
with four distinct roots. After removing the common $A^l$ by row
scaling ($l=1$ in the canonical case), the three roots other than
$-1$ have nonzero leading P rows, any two independent by the
displayed formula and $\omega\ne\omega^2$. For the root near $-1$
normalize the row by multiplying by $\lambda+1$. In the secular
equation $\sum d_c/(\lambda+d_c)=1$, the two Q denominators
vanish at the limiting root; clearing them gives
\[
         \lambda+1=(1-q^3)/2+O(\beta^2)
                     =(1-\omega)\beta/2+O(\beta^2).
\]
Thus the normalized Q row starts with $(1,-1)$ and the P row
starts at order one in $\beta$, with coefficient
$(-\omega/2,1/2)$. This normalized row together with the other
three forms an invertible limiting eigenbasis, and so also gives
the claimed regular right basis by duality.

If the first letter is $f\ge2$, the correction from (3) cannot
affect that P coefficient. For $f=1$ the incoming graph at
$\omega$ has both rows $r_l$ for the next positive letter and
its preceding zeroes. Formula (3) contributes in addition
$(-(r_l)_1,\omega(r_l)_2)$. The sum cannot vanish, since
$(r_l)_1=-\omega/2$ is impossible by odd denominator. Thus this
fourth row after restriction to the graph has exact order one,
with nonzero first coefficient. Its determinant with at least
one other row therefore has exact order one. The three ordinary
rows compare pairwise via the remaining ordinary row, and the
fourth compares to any ordinary row other than this determinant
partner via that partner. All required minors agree to absolute
precision $\beta^S$, proving (2).

For $h=1$, $d_Q=\beta(q,q^3)$ and the P weights at $\omega$ are
$x=\omega-\omega^2$ and $-x$ respectively. The characteristic
polynomial is
$\lambda^4-e_2(d)\lambda^2-2e_3(d)\lambda-3e_4(d)$.
Two roots tend to $\pm\sqrt3$, the other two are
$\lambda=s\beta+O(\beta^2)$ where
\[
                       s^2+2(\omega+1)s+3\omega=0 .
\]
These roots are distinct, and neither limiting slope is
$-\omega$ or $-1$. The two big left rows are supported in P
at the limit, independent and neither parallel to $(1,1)$.
The two small rows have limiting P part $(1,1)$ and Q part
$(\omega/(s+\omega),1/(s+1))$, the latter parts independent by
the two distinct slopes. This gives a regular invertible basis.

If the first letter is positive it is at least two. Remove
$T_1$ by row scaling at the outside, using
$A B^f=T_1 B^{f-1}$. The graphs (3) with $f-1$ now agree modulo
$\beta^{S-1}$, both vanishing at the limit. Every minor involving
a big and a small row, and also the one between the two big rows,
is a unit. They suffice for the required comparisons.

Finally suppose the first positive letter occurs after j initial
zeroes, $j\ge1$. Use $Y=A^{j+1}\binom{I}{G}$ in P,Q ordering,
where the displayed G already includes (3). The two big
limiting rows are independent since $V_{j+1}$ is invertible.
The small limiting rows restrict on the even space to
$(-1,1,1)$ by the secular equation; their limiting rows on Y
are therefore both
\[
                      3 (A_e^j)_{eP}.
\]
These are nonzero. Otherwise the first coordinate row would be
an eigenrow of $A_e^j$. It is cyclic for $A_e$ (the 2-by-2
determinant of the P portions of its first two positive iterates
is $\omega-\omega^2\ne0$). This would make $A_e^j$ scalar, so
all three roots of $\lambda^3-\lambda^2+\lambda-3$ would have
the same modulus. The polynomial has just one real root by its
positive derivative, and this positive root r would have to meet
$r^3=3$ and $r-r^2=0$, impossible.

If each small row were parallel to the same one of the two big
rows, the limiting minors alone would compare the two small rows
and that big row, but not necessarily the remaining big row. In
fact this cannot happen: $3(A_e^j)_{eP}$ is a nonzero row over
$\mathbb Q(\omega)$, and the two big rows on Y have distinct lines
exchanged by conjugation of $\sqrt3$ over that field. Neither line
can equal this rational one. Hence again all the needed mixed
minors are units, this time giving even absolute precision
$\beta^S$. This completes (2).
