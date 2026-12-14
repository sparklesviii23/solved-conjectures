# The mixed orientation classes for equal ends

This note finishes the case A=B=1 for a palindrome of directions in
dec14-caterpillar-returnasym.md. Use the notation and grouped hypotheses
there, together with duoinverse.md §§1,5, returns.md §1 and the two-label
three-palette grouping in duotriple.md. In particular the latter grouping
uses the **full** polynomial. Both ends have the same type, H or V. The
allowed short returns are 11 on phase 0, and 00,22 on phase 1.

## 1. The first two relative orders

Work first with four colors. Let $d=\alpha_i-\alpha_j$,
$c=C_i-C_j$ for distinct negative modes $i,j$; use $c'$ instead of $c$
for the motif letter in a return. The direct turn signs agree on the
two readings and the two rivals, $s_u^+=s_u^-=s_u$.
Write
\[
        y_u=s_u(X_u^+-X_u^-)+\rho_u^+-\rho_u^-.
\]
At noncuts set the products involving $X,Y$ or a local weight to zero.
As in returnasym (2), since $A=B=1$,
\[
 \Delta(F^+_{ij}(u)+F^-_{ij}(u))=O(z^3).
\]
At a direct turn the first two relative orders therefore determine
the sum of $X$ and, using a pair of modes with $c=0$ and then one with
$c\ne0$, the sum of $X^2$ and the sum of $Y$ over the two readings.
At any other u the sum of $\rho$ determines the unordered pair of types
(absence included): the permitted entries are $0,-2$ on phase 0 and
$0,4/3,-28/9$ on phase 1, with distinct sums of unordered pairs in
each phase. Order two at such a location gives
$\Delta\sum_\pm\rho_u^\pm X_u^\pm=0$.

Consequently $y_{T-u}=-y_u$ and $(y'_u)^2=y_u^2$. Also, at every turn
the summed counts of ordinary sites of each phase between the two
readings are determined. Indeed the summed return counts by type are
known throughout, and successive differences between the summed X
coordinates of the turns, adjusted for the returns, give the number of
ordinary sites times the slope of the common intervening phase.

The two nonzero classes $\mathrm I$ with $y'_u=y_u$ and $\mathrm{II}$
with $y'_u=-y_u$ both occur since $A=B=1$. The second part of
returnasym (2) reduces to
\[
    \Delta(y_u y_v+y_v y_w+y_w y_u)=0,\qquad u+v+w=T,\quad u,v,w>0.
\]
In fact $U_{ij},V_{ij}$ there are $d(y+y')/2,d(y-y')/2$, respectively.
Apply the entirely combinatorial deduction (10) of duoinverse §5:
orient the rival so the first nonzero y occurs at $a\in\mathrm I$,
let b be the first II, and set $e=a+b$. Then
\[
  0<a<b<T/2,\quad e<T,\quad e\in\mathrm I,\quad y_e=y_a,\qquad
       \mathrm{II}\cap[1,e]=\{b\}.
\]
Set $N_v=\Delta\sum_{j=1}^{T-v-1}y_j y_{j+v}$. Then
\[
             N_{T-e}=-4y_a y_b,\qquad N_e=4y_a y_b.             \tag{1}
\]
The first equality follows by reflecting $j+T-e$; the only mixed
products with indices adding to e come from $a,b$. For the second,
write $U,V$ for y restricted to I,II. Summing the cyclic law over
positive pairs of sum m with third mass $T-m$ gives
$\sum_{i+j=m}U_i V_j=U_m\sum_{j<m}V_j+V_m\sum_{i<m}U_i$.
Reflection and the disjoint supports negate this expression for
$T-m$, proving $N_m=-N_{T-m}$.

## 2. The interference at mass e

Compare two negative labels of masses $e,T-e$ assigned to $i,j$.
Divide by $E_i E_j G_j z h_{ij}$ as in returnasym §1. At relative order
three, only one or two switches can contribute a difference: in products
averaged over both orientations, any difference is of order at least
two, by polarization and the bound on the summed F. For the $j,i,j$
order the two-switch expression before averaging is
\[
 (E_j/E_i) z h_{ji}\sum_k F_{ji}^+(k)F_{ij}^+(k+e).
\]
Upon averaging, the difference at product order two is
$-d^2 N_e/4$, since in the two factors the leading antisymmetric terms
are $-d y/2, d y/2$ times z. The corresponding multiplier starts at
$-C_j z/d$. For $i,j,i$ the leading multiplier, including the ratio
$G_i/G_j$ with constant term 1, is $-C_i z/d$ and the separation is
$T-e$. Thus by (1) the total interference is
$d(C_j N_e+C_i N_{T-e})/4=-dc\,y_a y_b$. It follows that
\[
     [z^3]\Delta(F_{ij}^+(e)+F_{ij}^-(e))=dc\,y_a y_b.           \tag{2}
\]

If e is a turn the left side equals $dc\, s_e\Delta\sum_\pm X_e^\pm
Y_e^\pm$. To see this, the third coefficient of $\log L$ is additive
over the sites and join types, and its sum over readings agrees by
the count observation in §1. All terms from the fixed local turn
coefficient cancel by the lower-order equalities; so do the cubes of
X since the unordered pair of X values is fixed.

Otherwise e bears at least one return since $y_e\ne0$. In this case the
left side is
\[
 \tfrac12d^3\Delta\sum_\pm \rho X^2+
        dc\,\Delta\sum_\pm(\rho Y+\kappa X)
\]
at e by returnasym (3). Taking $c=0$ and then $c\ne0$ proves
\[
            \Delta\sum_\pm(\rho Y+\kappa X)=y_a y_b.            \tag{3}
\]
Only the midpoint convention for X and Y is used here.

## 3. What the sole change at b does to curvature

Let $R$ be the cumulative sum of $1-h$ over true sites of letter h,
counting one of the two sites at a return under consideration. For
the phase p just before e let $a_p$ be its slope, $k_p=b_p^*/a_p$
its curvature per unit slope and $l_p=(1-p)/a_p$. Thus
$k_0=-1,k_1=94/3,l_0=1,l_1=0$. At e, in each reading,
\[
 \Delta(Y-k_pX)^\pm=\pm K_b y_b,\qquad
 \Delta(R-l_pX)^\pm=\pm M_b y_b,
 \qquad
 \begin{array}{c|rr}
      b & K_b&M_b\\\hline
 \text{turn}&-97/3&1\\
 11\text{ versus absent}&-191/9&2/3\\
 00\text{ versus absent}&-49&3/2\\
 22\text{ versus absent}&-143/7&9/14\\
 00\text{ versus }22&-29&9/10
 \end{array}                                                   \tag{4}
\]
In particular $1-K_b=(100/3)M_b$.

Here is the verification. Within phase p each ordinary site contributes
zero to both adjusted coordinates. A direct turn of sign s contributes,
on changing from the preceding to the subsequent adjustment,
$(k_{\rm old}-k_{\rm new})X=-(97/3)sX$ and
$(l_{\rm old}-l_{\rm new})X=sX$ respectively, apart from fixed local
terms common to both candidates. An entire intervening return $c'c'$
contributes
\[
 2 b_{c'}^*-2/3-2 k_p a_{c'},\qquad 2(1-c')-2 l_p a_{c'}
\]
respectively; a return at e contributes half and agrees in type in
order. Every earlier ordered turn X or return type agrees with the rival
except at b, because the only II there is b and the corresponding
unordered pairs are fixed. A shift of a return of fixed type within its
phase does not affect these adjusted quantities at later cuts. At b,
$s_b\Delta X_b^+=y_b$ for a turn and $\Delta\rho_b^+=y_b$ for a return,
with opposite changes on the reverse reading. Substitution gives (4).

At a turn e the ordered X values are unchanged. Therefore
$s_e\Delta\sum_\pm XY=K_b y_e y_b$; by (2) with $c\ne0$ this would
require $K_b=1$, impossible. At a return location (3) gives
\[
                 \Delta\sum_\pm\kappa X=(1-K_b)y_a y_b,         \tag{5}
\]
because $\Delta\sum_\pm\rho X=0$ and $\rho_e^+-\rho_e^-=y_a$.
If only one marker is present the left side is zero by that same
weighted equality. The two types must differ, so only 00 versus 22
remains.

## 4. The two nonzero different return types

Interchange both readings simultaneously if needed so that 00 is on
the positive side at e; hence $y_a=40/9$. Put
$\xi=\Delta X_e^+$. From the weighted equality for $\rho$,
$\Delta X_e^-=(3/7)\xi$. Substituting
$\kappa_{00}=-1888/9,\ \kappa_{22}=6016/27$ in (5) gives
\[
              -\tfrac{800}7\xi=\tfrac{40}9(1-K_b)y_b,\qquad
                   \xi=-\tfrac{35}{27}M_b y_b.                  \tag{6}
\]
Use the 012 palette and the *same directions* from duotriple.md.
The two-label normal form gives $\Delta\sum_\pm\rho_2 X_2=0$
at e. Indeed at both readings the leading F, namely s, agrees on
both rivals; polarization with each antisymmetric part of order at
least one gives $\Delta(F^++F^-)=O(z^3)$ as in returnasym §1, requiring
only two labels. At e the second-order coefficients intrinsic to the
local weights agree since the types are fixed. The normalized
$\rho_2$ are $7/4,-5/2$ and $X_2$ uses slope $1-h/2$, hence
$X_2=(3X+R)/4$. Phase 1 has $l_1=0$, so by (4)
\[
 0=\tfrac74(3\xi+M_b y_b)-\tfrac52(9\xi/7-M_b y_b),
 \qquad \xi=-\tfrac{119}{57}M_b y_b .
\]
This contradicts (6), since $M_b y_b\ne0$. It excludes the final
mixed-class case. The argument needs only the four-color scalar
unless distinct return types 00 and 22 are present at the same
paired mass.
