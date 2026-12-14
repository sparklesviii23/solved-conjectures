# Complete recovery of the intervening word from its four-color spectral matrix

For Bingham et al., arXiv:2610.31785v1, Conjecture 6.1. Continue the
four-color comparison in dec14-caterpillar-fast.md, with that file's
notation and dependencies, plus twoprime.md, twohead.md and lowslope.md.

**Theorem.** Let $h,t\in\{0,1\}$. Consider any nonempty word W of
nonnegative integers starting differently from h and ending differently
from t, and $T_W=T_{f_1}\cdots T_{f_n}$ with
$T_f=(J-I)\operatorname{diag}(q^i B_i^f)_{0\le i\le3}$,
$B_i=\sum_{j\ne i}q^j$, $J$ all ones. Let $P_h,P_t$ be fixed labeled
right eigenbases of $T_h,T_t$. Then
\[
                              P_h^{-1}T_W P_t
\]
up to arbitrary invertible diagonal row and column scalings determines
the **entire ordered word W**, with no restrictions on its length,
letters or multiplicities. For empty words use corridor.md. Thus one
can drop the binary hypothesis on a join in rays.md §6. This does
**not** assert recovery from a scalar without the hypotheses used to
extract a spectral matrix.

Here is the new idea. At q=0, letters 2 give nonintegral coefficients
in the fast graph of fast.md. Two transported rows resolve the ambiguity. If the leading
discrepancy of the graph can suffer a cancellation at a change of
chart, the second row is in a different state and cannot suffer that
cancellation. Its determinant against the graph discrepancy supplies
the missing divisibility test.

## 1. The initial signal

Suppose two unequal words as in the theorem compare, interchanging
them to write the first disagreement as $UaV$ against $UbV'$, $a<b$.
Use the prime to denote the rival and $\Delta$ for rival minus original.
By gauge.md, inventory.md, dif.md, adic.md and twoprime.md,
\[
  U=f_1\ldots f_p,\quad p\ge1,\quad 3\mid f_i\;(2\le i\le p),
  \quad 3\mid a,b,\quad 3^{\nu_3(b-a)}\ge a\ge9 .
\]
The inventories are equal, and both tails are nonempty (strip from the
opposite end). In particular the smaller side has a later occurrence
of b. By dif.md if V starts low (0 or 1) then it starts with two zeroes,
and if not, its first letter is at least three. The unscaled
characteristic-three comparison in fast.md §5 gives agreement of the
normalized suffix vectors for $V,V'$ modulo $q^{a-3}$. By gauge.md
(7) and inventory.md §2, these distinguish initial letters
$0,1,2,3,\ge4$. Stripping an initial 0 or 3 costs two or three orders,
respectively; even after that the same distinction still holds by the
linear/quadratic tests there. Thus $V,V'$ either both start 00, both
start 3 with the same following letter class, or both start at least
four. For the 3 case the smaller side still has the b. If the other
side has no further letter, the terminal vector equals that of its
own phase letter t (applying its transfer to its eigenvector has no
effect projectively), so use t as the following class in this test
and the expansions below.

From now on work in characteristic zero at q=0. Use the natural
graph charts $G=(\begin{smallmatrix}x&y\\z&w\end{smallmatrix})$ in
fast.md §§1–2, with high chart (columns 1,2 and rows 0,3) and low
chart (columns 1,0 and rows 2,3), and assign the tie 2 to the low
chart. The chart conversion (3) and update (4) of that file apply
without change. Use its $P=D_L G D_J^{-1}$ for the graph input,
and write the entries of P as $a_1,b_1,c_1,d_1$ in row order.
For clarity, the output of (4) is
\[
 \frac{1}{1+a_1+b_1+c_1+d_1}
 \begin{pmatrix}
  1+a_1-b_1+c_1+E &1-a_1+b_1+d_1-E\\
  1+a_1+c_1-d_1-E &1+b_1-c_1+d_1+E
 \end{pmatrix},\qquad E=a_1d_1-b_1c_1.                          \tag{1}
\]
All graphs are regular at zero. In either chart $y(0)=w(0)=1$.
For the tie, $b_1(0)=1$ with the other three inputs zero, giving
$x(0)=0,z(0)=1/2$ in either chart. Otherwise the natural graph
has constant entries 1 as before. This proves the assertions by
induction.

Below all tail coefficients are in the **high chart**. In the 00
case, (1) here with the change (3) of fast.md
give
\[
                z=-q+q^2+O(q^3),\qquad w=1+q+O(q^3).            \tag{2}
\]
For example the first zero receives low-chart $x=1+O(q^2)$ because
the next letter is also zero. Its $a_1,b_1,c_1,d_1$ are $q,q^2,q^2,0$
modulo $q^3$. For a high leading F put $x_0,z_0,y_1,w_1$ for the
constant coefficients of x,z and linear coefficients of y,w of the
**input tail** in high coordinates. Directly from (1),
\[
\begin{aligned}
 z&=1-(2+[F=3])q+
 \big((1+[F=3])(2+[F=3])-[F=4]-[F=3]y_1-2w_1\big)q^2+O(q^3),\\
 w&=1+\big(-[F=3]x_0-2z_0\big)q^2+O(q^3).
\end{aligned}                                                    \tag{3}
\]
Indeed $(B_0/q)/B_2=B_3/B_2=1+q^2+O(q^3)$. The possible input data are
\[
\begin{array}{c|rrrr}
   \text{input}&x_0&z_0&y_1&w_1\\\hline
   \ge3&1&1&0&0\\
   0,1&-1&0&2v&v\\
   2&0&1/2&v&v/2
\end{array}
\]
where $v=0,\pm1$ is the constant input x at that low or tie step
in its own chart. In the tie row apply (1) with $a_1=qv+O(q^2)$,
$b_1=1+O(q)$, $c_1=O(q^2)$ and $d_1=q+O(q^2)$, then change chart.
The low row follows similarly. For the empty word use the fixed
graph of phase t, as in fast.md.

Put $\delta=b-a$. In the 00 case, initially
\[
           \Delta P_{3,2}=\delta q^3+O(q^4),\quad
           \Delta P_{3,1}=-\delta q^4+O(q^5)
\]
by (2) and $B_3/B_1=1+q+O(q^2)$. In the high case (3) gives
\[
           \Delta P_{3,2}=(\delta+\alpha)q^3+O(q^4),\quad
           \Delta P_{3,1}=\delta q^3+O(q^4),\qquad
           \alpha=[q^2]\Delta w\in[-2,2]\cap\mathbb Z .
\]
Indeed if both first letters are three, the input classes agree
and $\alpha=0$; otherwise the coefficient $-2z_0$ gives that
range. Here row and column indices such as 3,2 are color indices.
In both cases $\Delta P_{0,*}=O(q^{a-2})$, the first coordinate
being $O(q^{a-1})$.

The exact difference formula
used here and below is
\[
 \Delta G_{\rm out}=(S_2-G'_{\rm out}\mathcal J)
                     \Delta P (S_2+\mathcal J P)^{-1}.           \tag{4}
\]
The first factor reduces to $S_2-2\mathcal J$, and the second
(rightmost) factor is
\[
 \frac1{1+l+r}
           \begin{pmatrix}-r&1+r\\1+l&-l\end{pmatrix},
      \qquad l=a_1+c_1,\quad r=b_1+d_1 .                          \tag{5}
\]
At the mismatch $l=O(q^2)$. Hence $\Delta G$ has order three;
after removing $q^3$ its leading column factor is $(1,2)^\top$,
up to overall sign. Its row factor is $(\delta,-\delta q)$ in the
00 case and $(\delta+\alpha,\delta)$ in the high case, with each
entry given up to errors of strictly higher order than indicated.
With d the minimum order of the entries of $\Delta G$, let
\[
                     e=\operatorname{ord}\det(\Delta G)-2d .
\]
Infinite e is allowed. In the 00 case $e\ge a+2-6\ge5$ initially.
In the high case, the determinant has exact order $a+1$, with
leading coefficient of absolute value $3\delta$, by the nonzero
product of the upper-right and lower-left entries in $\Delta P$
and (4). Here $a\equiv3\bmod9$ by dif.md, so $a\ge12$ and
$e\ge7$.

## 2. Exact leading propagation

Apply the common letters $f_p,\ldots,f_2$, never $f_1$ in this
section. They are either high ($3,6,9,\ldots$) or zero. The slow
inverse calculations (7)–(10) in fast.md still apply. At a tie 2
in the unexamined tail, (8) simply uses the low rule $r=1$ since
3 is the unique highest order among $2,1,2,3$. The other steps
and the initial $\lambda=Y_V/X_V$ are unchanged.

The first method tracks the natural-chart graph variation. It will
only be used where the transitions below remain valid. Its leading
matrix, at order d, is up to sign a positive integer times
\[
             \binom{Y}{-X} R(0)\quad\text{in the high chart},
       \qquad\binom{Y}{-1} R(0)\quad\text{in the low chart},          \tag{6}
\]
where X,Y are the current word's $X_R,Y_R$ of fast.md (the
subscript for the word is omitted here). The integer multiplier
has absolute value D in (10) there, taken over just these common
steps. The right row R has one of the types below, with parameters
$u>0$ and v integral:
\[
\begin{array}{c|c|c}
 \text{type}& R &\text{constraint}\\\hline
 A &(u+O(q),v q+O(q^2)) &v<u\\
 B &(v+O(q),u+O(q)) &v<u\\
 C &(v q+O(q^2),u+O(q)) &v<0\\
 D_0 &(u+O(q),v+O(q)) &v<0\\
 E &(v q^2+O(q^3),u+O(q))&v<0\\
 F &(u+O(q),v q+O(q^2))&v<0
\end{array}                                                        \tag{7}
\]
Types A,B are high; C through F are low. In the 00 case start at $A(\delta,-\delta)$.
The high case starts in $B(\delta,\delta+\alpha)$, subject to
these precise exceptions to the constraints:

* As long as all steps are high, $A\leftrightarrow B$ remains
  valid even for $v\ge u$, as is immediate from (5).
* If the first zero step occurs out of A, enter $E(u,v-u)$
  even if $0\le v-u<u$. Both exits from E are valid in this
  enlarged range, and their parameters again obey (7).
* If the first zero step in the high case occurs out of B, **do not**
  apply the $B\to C$ formula; use instead the determinant method
  of §§4–5 below.
 The auxiliary higher entries in (7) are
legitimate in a single row: at every step $e\ge4$, as proved
simultaneously below. Thus $q^{-d}\Delta G$ is rank one modulo
$q^4$ (choose a unit entry as pivot), and one may track the row
up to a scalar unit. Only its leading coefficients in (7) are used.
In particular a component designated $v q^2+O(q^3)$ has both
earlier coefficients zero.

Here is the transition table. Each entry gives the new state and
parameters $(u',v')$, and the increment in d.
\[
\begin{array}{c|cc}
       &\text{high step}&\text{zero step}\\\hline
 A &B(u,v);2&E(u,v-u);1\\
 B &A(u,v);1&C(u-v,-u);1\\
 C &A(u,-u);1&D_0(u,v);2\\
 D_0 &A(-v,v-u);1&C(u,v);1\\
 E &A(u,-u);1&F(u,v-u);2\\
 F &B(u,v);2&E(u,v-u);1
\end{array}                                                       \tag{8}
\]
All inequalities on the parameters are preserved.

For verification, on changing chart first multiply the row by
$\left(\begin{smallmatrix}1&0\\-x/y&1/y\end{smallmatrix}\right)$
from the old chart; this is the inverse of the new pivot submatrix.
It has $x(0)=y(0)=1$. At the left the corresponding limiting
factor is $\left(\begin{smallmatrix}-1&0\\-1&1\end{smallmatrix}\right)$
by the exact fractional-linear difference formula, sending the
column in (6) to the column in the new chart (using the current
X,Y), up to sign. Such a conversion preserves d and e. In the step
itself use (4) with $\Delta P=D_L\Delta G D_J^{-1}$. On the left
remove $q^3$ in a high step and $q^2$ in a zero step. The limiting
column changes by $S_2-2\mathcal J$ applied, respectively, to
\[
     (0,-X)^\top\;(f\ge6),\qquad (Y,-X)^\top\;(f=3),\qquad
     (Y,0)^\top\;(f=0).
\]
The result is the next column in (6) times, up to sign, X, 1 or Y
by (8) of fast.md. This proves the D rule.

The right operation is now to multiply the two row entries by
$q^2,q$ in a high step or by $q,q^2$ in a zero step (each times
a unit of constant term one), then multiply by (5). In a high step
$l=O(q^2),r=O(q)$; in a zero step $l=q x(0)+O(q^2)$ in the chart
after any conversion and $r=q^2+O(q^3)$. These formulas give (8)
by substitution. For instance $A\to E$ or $F\to E$ yields first
entry $(v-u)q^2$ after removing the common q, and $E\to F$ yields
second entry $(v-u)q$ after removing $q^2$, since the E input is
already low with $x(0)=1$. The row signs for transitions $B\to C$
and $D_0\to A$ are absorbed in (6). The discarded $O(q^4)$ errors
after the rank-one approximation stay $O(q^3)$ or better relative
to the next leading term, since even the larger of the two possible
increments is two and the minimal entry cost is one.

Finally e changes by $f-2\Delta d$ for high f and by
$4-2\Delta d$ for a zero. This follows from (4) by determinants
using the two weight ratios, since both outside factors have unit
determinants over the q-adic field. The only possible decrease is
one at $f=3,\Delta d=2$, and such a step has output B. The next
step out of B in this method increases e by at least one. Starting at $e\ge5$
therefore guarantees $e\ge4$ throughout. This closes the simultaneous
induction. Conversion to the other chart preserves the integrality
and nonvanishing of both leading rows, by (6) and $X+Y=-1$.

## 3. Applying the boundary tests in the first method

Put $W=f_1 R$; after §2 we are precisely at R. Use the spectral
tests of fast.md §§3–4 and twohead.md. Their scalar computations
only use the limiting rows at R and the variation of the slow inverse.
Those ingredients are unchanged, since R starts high or with zero,
and (7)–(10) in fast.md remain true for these common letters. Here
are details of why knowing the integral **leading** coefficient
suffices at every occurrence.

* If $f_1\ge3$, §3 of fast.md gives $d=m_W$, where d there is
  the order of the row 3 variation in the high chart at R. This
  is the leading graph order by §2 here. Hence (11) there applies.
* If $f_1=1,h=0$, §4 of fast.md shows the row 3 variation at R
  cannot occur before $k=m_R-[R\text{ starts low}]$; the second
  component at order k is nonzero by the formulas there. Thus it
  is integral. This excludes a low R and gives (11) at a high R.
* If $f_1=0,h=1$, the stripped graph in §4 of fast.md has no
  variation before k. Its second column was scaled by q times
  units, so at R the variation cannot begin before $k-1$.
  For low R the nonzero coefficient of $\Delta y$ at $k-1=m_R-2$
  is therefore integral and gives the contradiction in that file.
  For high R we use instead the second component at label 2 in (15)
  there. At order $k=m_R$ its limiting row is $(2,1)$ and the frame
  correction is $-c_+\mathcal J/2$. Thus
  \[
      -[q^{m_R-1}]\Delta y=c_2-3c_+/2
                =\frac{(Y+3)\Delta Y}{(Y+2)(2Y+3)}.
  \]
  This is nonzero and hence integral by the same leading argument.
  Therefore $D_R^2|(1-r_R)(2Y+3)|\le|\lambda(Y+3)|$: indeed
  after cancelling powers of three, the ratio of these integers
  (including the prime-to-three numerator and denominator of
  $\lambda$) has to be an integer. If $r_R=-1,2,-4,5,\ldots$,
  $|(1-r_R)(2Y+3)|>2|Y+3|$, by substitution. If $r_R=0$ the
  inequality forces $D_R=1$. Thus R alternates through the
  mismatch by the reset argument; this requires a comment when
  V starts high, given just below.
* If $f_1=2$, §2 supplies the leading integrality for the calculation
  in twohead.md. A high R is impossible directly, and a low R forces
  $D_R=1,\lambda=-2$ there.

In the remaining cases with (11) or $D_R=1$ the reset argument
of fast.md §2 forces alternation of high letters at least four and
low letters through the mismatch. With (11) or the twohead.md
case, V and its rival also start 00. The alternating walk beginning
in A and proceeding to E then A repeatedly has increments one by
(8). Thus d stays strictly below $m_R$ and even below $m_R-1$,
since it starts at three instead of at least six. This contradicts
the required orders. In the third bullet with V high, alternation
would start by a zero out of B if there were any common step in R;
that is the other method. With no step we again have $d=3<m_R-1$.

## 4. The complementary row and determinant

It remains to treat a high V for which, in right-to-left order,
the first zero in $f_p,\ldots,f_2$ occurs after an even number of
steps. Write $j=p-1$, $f=f_1$, and at R use $m=m_R$,
$X=X_R,Y=Y_R,r=r_R,D=D_R$ as in fast.md. The same symbols with
suffix subscripts may be used before reaching R. We have
$a\ge12$ and $|\lambda|\le5/4$ since V starts high, by (8) of
fast.md.

Write $\Gamma$ also for the two-column frame with identity pivot
rows. Transport the auxiliary row
\[
                         L=\rho'\Gamma
\]
in the natural chart at each step. At the mismatch it has order
$a-2=m_{aV}+1$, and after removing $3q^{a-2}$ its row type is
$A(1,1)$ up to sign. To see this, put
$Z_b=\sum_i\rho_{V',i}/(q^i B_i^b)$, and write the graph of V in
high coordinates. Since $\rho_{bV'} T_b=(3/Z_b)\rho_{V'}$, we have
\[
      L=(3/Z_b)\rho_{V'}B^{a-b}\Gamma_V
                    D_J^{-1}(S_2+\mathcal J P)^{-1}
\]
with $D_J,P$ for a. The $0$ summand dominates by at least nine
powers before the right factors. Its normalized initial row is
$(1,1)$ since V starts high. The right factors apply respective
orders $-1,-2$ then (5) with $l=O(q^2)$, giving the claimed
$A(1,1)$ data.

During a common step g, after any chart conversion, write
$\tau_g=1$ for zero and $\tau_g=g-3$ otherwise. Exactly,
\[
       L_{\rm new}=(3/Z_g)L D_J^{-1}(S_2+\mathcal J P)^{-1},
             \qquad Z_g=\sum_i \rho'_i/(q^i B_i^g).
\]
Here $\rho'$ on the right denotes the current input row.
Thus, apart from a unit with leading coefficient of absolute value
$3/\mathrm{reset}$ and a factor $q^{\tau_g}$, this is precisely
the right-row dynamics (8). The reset is the corresponding factor
in D by (8),(9) in fast.md. A change of chart multiplies the row
on the right by the inverse pivot as before. Starting at $A(1,1)$
the first zero now occurs **out of A**, not B, and gives $E(1,0)$.
After that all transitions are valid, with $v<0$ after leaving
$E(1,0)$; every subsequent A and F has $v\le-u$, so every subsequent
E has $v\le-2u$. Consequently the transported row at R has order
\[
               \ell=m+1+j+s,
\]
where s counts increments two in (8). Its leading row, including
the extra specified coefficients in (7), is that of its final state
times $3^{j+1}/D$ up to a unit of leading coefficient $\pm1$.

Independently (4) yields at R, in either chart,
\[
        \operatorname{ord}\det\Delta G=m+4+3j,\qquad
        |\operatorname{lc}\det\Delta G|=3^{j+1}\delta .          \tag{9}
\]
Indeed the mismatch determinant was computed in §1; each common
step adds $3+\tau_g$ to the order and multiplies the absolute leading
coefficient by 3. A change of chart has determinant multiplier
of leading absolute value one. No leading-rank assumption on
$\Delta G$ is used in this second method.

For positive f take the graph discrepancy row $B_*=\Delta G_3$
in the high chart. For zero f take $B_*=\Delta G_2$ in the low
chart. Take L in the same chart. Since $\rho'\Gamma'=0$,
\[
         |\det(L,B_*)|=|\rho'_i\det\Delta G|,
            \quad i=0\ \text{for }f>0,\quad i=3\ \text{for }f=0,    \tag{10}
\]
where absolute values here denote equality up to sign. Multiply both
rows on the right by the change back to the natural chart at R
if necessary, preserving determinant order and absolute leading
coefficient. In particular when $R$ starts low and $f>0$, the second
row used is precisely that of lowslope.md §1. Let $d_*$ be its
order in the natural frame. Denote the leading coefficient of its
second entry by $b^*$, nonzero by the spectral tests below. Denote
by g the absolute leading determinant coefficient of these two
rows after **separately** dividing out their orders and leading
scalar factors $3^{j+1}/D$ and b*. The additional order of this
normalized determinant is denoted by w. Then
\[
          d_*=3+2j-s-w\le3+2j,\qquad
          \delta=\frac{g\,|b^*|}{D\,|\rho'_i(0)|}.                \tag{11}
\]
In particular g is evaluated on the small integer row data (7)
and the spectral direction; the cases of a vanishing initial
determinant are included via w.

Here are general bounds on the row data. Consider the sequence
starting at a and reading $f_p,\ldots,f_2$. Let $r_H$ and $r_Z$
count adjacent pairs both high or both zero, respectively, and
$T=r_H+r_Z$. After the first zero the following potential is
nonincreasing at a change of type (high versus zero), and increases
by a factor at most four otherwise, directly by (8):
\[
\begin{array}{c|rrrrrr}
 &A&B&C&D_0&E&F\\ \hline
 M&\max(u,(3u-v)/4)&u-v&\max(u,-v)&u-v&
                     \max(u,(2u-v)/4)&u-v .
\end{array}                                                      \tag{12}
\]
Its initial value at $E(1,0)$ is one. Hence $M\le4^T$.

For the resets split the sequence into blocks starting from the
last reset (or the initial a), through c letters 3, then the next
zero or high $\ge6$. At the start $r=0$ or 1. Immediately before
the reset $r=(1\pm3^c)/2$. For $c\ge1$ its absolute denominator
factor is therefore $(3^{c+1}\pm1)/2$. If $c=0$ it is 2 for a
repeat and 1 otherwise. Thus each complete block contributes at
least $2^{r_H+r_Z}$ with the counts taken within that block,
including the entering edge at the preceding reset. For clarity
a block of c threes has at most $c+1$ repeats, and
$(3^{c+1}-1)/2\ge2^{c+1}$ for $c\ge1$. If it ends with zero and
has $c\ge1$, it has at most c repeats, so its individual contribution
to $D^3/4^T$ is at least 16. For a terminal unfinished block of
l threes, omit its at most l repeats in this bound for D.

## 5. The determinant is incompatible with the spectral boundary

In all cases below, (11) writes $\delta$ as a power of three times
a rational expression whose denominator in lowest terms is prime to
three. That expression must thus be a positive integer, since
$\delta$ is. We exclude it by size, or by the first part of (11).
The exponent of three removed in each display is fixed by that
formula; g need not be prime to three.

### R starts high

Here $r=0,-1,2,-4,5,\ldots$ and $X=-1-Y$. The leading row
direction of $B_*$ in the natural chart is $(\eta,1)$ with
\[
      \eta=1\quad(f=0\text{ or }f\ge3),\qquad
      \eta=1/(Y+1)\quad(f=1),\qquad
      \eta=(2+Y)/(2(Y+1))\quad(f=2).                              \tag{13}
\]
For $f\ge3$ this follows from (12),(13) in fast.md at $z(0)=1$.
For $f=0$ the low-chart first row variation has leading direction
$(0,1)$ by §3 and order $m-1$. On right conversion to high
coordinates it becomes $(1,1)$ since $x^{\rm L}(0)=-1,y^{\rm L}(0)=1$.
For $f=1,2$ use the spectral rows of fast.md §4 and twohead.md:
the order-m scaling coefficients at fast, 2,3 are
\[
 c_F=\Delta Y/X,\qquad
 c_2=\begin{cases}-\Delta Y/(2+Y)&f=1,\\
                 -3\Delta Y/(4+3Y)&f=2,\end{cases}
 \qquad c_3=-\Delta Y/Y.
\]
The frame correction has rows $(-c_F,0),(c_2-c_F,-c_2)$, so
$\eta=(c_3+c_2-2c_F)/(c_3-c_2)$, as asserted.
Thus $w=0$ and $0<g\le M$: in state A the determinant gives u,
in B it gives $|v-\eta u|$ with $v\le-u$ and $-1<\eta\le1$.
Its denominator is prime to three.

Write $r_W=r_{fR}$, $Y_W=1-3r_W$, and let $d_f$ here denote
the absolute reset factor at f if $f\ge3$. Substitution of the
spectral coefficients from §3 or twohead.md into (11) gives
\[
\begin{array}{c|c}
 f &\delta\,/\,3^{\,p-[f\le1]}\\\hline
 \ge3&g|\lambda|/(D^3 |X|d_f^2|Y_W(1-r_W)|)\\
 2 &2g|\lambda|/(D^3|XY(4+3Y)|)\\
 1 &g|\lambda|/(D^3 |XY(1-r)|)\\
 0 &g|\lambda(Y+3)|/(D^3 |Y(1-r)(2Y+3)|).
\end{array}                                                       \tag{14}
\]
Recall $p=j+1$ and $|\Delta Y|=3^p|\lambda|/D^2$ at R.

If R starts with l threes for $l\ge1$, then
$|X|,|Y|\ge2^{l+1}$, $|1-r|\ge2^{l-1}$, and
$g/D^3\le4^l$. In the first row $d_f^2|Y_W(1-r_W)|$ is either
$X^2$ or $|X Y_W|$ (for $f=3$); in the latter case
$|Y_W|\ge2^{l+2}$. In the second row $|4+3Y|\ge|Y|$.
The first three rows of (14) are consequently strictly less than
one. In the last row $|Y+3|/|2Y+3|\le 7/11$ and
$|Y(1-r)|\ge4^l$. Since $|\lambda|\le5/4$ this also gives a strict
contradiction.

If $l=0$ then $r=0,X=-2,Y=1$, and $g/D^3\le2^{-T}$.
The first three rows of (14) are again less than one. In the last
row the bound is $2^{-T}$; equality could only occur with
$T=0,D=1$. In that case the steps alternate zero and high at least
six (a reset adjoining a three would violate $D=1$). There are
equally many of each since R starts high, so
$m\ge a-3+2j$. But $d_*=m-1>3+2j$, contrary to (11).
This finishes high R.

### R starts low

Thus $R=0N$, $Y=-2$, $X=1$. Put $Y_N=1-3r_N$ as before.
Use lowslope.md §§1,2. In the natural frame the leading row of
$B_*$ is proportional to $(0,1)$. Relative to its second coefficient
$b^*$, the first entry at the next order has coefficient
$k=f-h$ when $f\ge3$, $k=f$ when $f=1,2$. For $f=0$ it vanishes,
and the coefficient two orders later is $-1$.
Here no conversion of the entire graph variation is assumed:
for positive f the right factor is exactly the one in lowslope.md.
For $f=0$ use the first variable row in the low chart.

For $D_0,F$ this gives $g=u,w=0$. For C, $w=1$ and $g=|v-ku|$
with $k=0$ for $f=0$. For E we have $w=1,g=ku$ for positive f;
for zero f, $w=2,g=|v+u|>0$ since $v=0$ or $v\le-2u$.
Consequently $g\le(k+1)4^T$ for positive f and $g\le4\cdot4^T$
for zero f. Again substituting the spectral coefficients into (11),
now cancelling $|\rho'_3(0)|=2$ for $f=0$, gives
\[
\begin{array}{c|c}
 f& \delta/3^p\\\hline
 \ge3& g|\lambda|/(D^3 |Y_W(1-r_W)|)\\
 2&g|\lambda|/(2D^3)\\
 1&g|\lambda Y_N|/(D^3|7Y_N+6|)\\
 0&g|\lambda Y_N|/(D^3|Y_N-6|).
\end{array}                                                       \tag{15}
\]
All residual denominators are prime to three. We have $D^3/4^T\ge2^T$.

For $f=1$, $|Y_N/(7Y_N+6)|\le1/4$ and the expression is less
than one. For $f=2$ it is less than one whenever $T\ge1$, since
$3(5/4)/4<1$. For $f=0$, if N starts with a three the last block
of §4 gives $D^3/4^T\ge16$ and $|Y_N/(Y_N-6)|\le2$, sufficient.
Otherwise $Y_N=1$ or $-2$, so the ratio is at most $1/4$, sufficient
when $T\ge1$. The leftover cases $T=0$ can only require attention
when no three occurs: a complete block containing a three with
no repeats contributes at least $4^3$ to $D^3$, already sufficient
in either case. Then the steps alternate and end at a zero, so
$m\ge a-4+2j$. Even $d_*=m-2$ exceeds $3+2j$, contradicting (11).

Lastly let $f\ge3$ and let $C^*$ count common steps equal to three,
$Z^*$ the zero steps, $H^*$ the high steps (thus $j=Z^*+H^*$).
Since R starts low, $Z^*-H^*=1+r_Z-r_H$. We have
\[
   m\ge a-3+Z^*+3(H^*-C^*),\qquad
   m+f-3=d_*\le3+2j,
   \quad\text{so}\quad f\le-2+r_Z-r_H+3 C^* .
\]
The reset bound sharpens to
\[
                     D^3/4^T\ge2^{r_Z-r_H+3 C^*}.
\]
Indeed on a complete block with $c\ge1$ one needs
$D_{\rm block}\ge2^{c+r_{H,\rm block}/3}$, since there are no
zero repeats. This follows from $r_{H,\rm block}\le c+1$ and
$(3^{c+1}-1)/2\ge2^{(4c+1)/3}$ (check one then use growth by
more than three). A block with $c=0$ satisfies the same inequality
with the additional exponent $r_{Z,\rm block}$ by its exact reset
factor. There is no unfinished block in this case. Hence the first
row in (15) is at most $(5/4)(f+1)2^{-f-2}<1$.
This finishes the determinant method and proves the theorem.

## Independent regression

The companion complete.py works directly on two-by-two minors of the
physical transfers over a prime field and, in the second method, on
a separately transported covector. It checks 1,512 local synthetic
comparisons with arbitrary tails (including 2), covering all twelve
transitions of (8) in both methods. The terminal planes and rows are
truncated seeds sufficient for the local comparisons, not a search
for actual spectral collisions. The proof above does not depend on
a finite cutoff or on this regression.
