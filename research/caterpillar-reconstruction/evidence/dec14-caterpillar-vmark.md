# Isolated missing or extra leaves in arbitrary order

Partial theorem for Bingham et al., arXiv:2610.31785v1, Conjecture 6.1.
Use the canonical nonleaf path $0,\ldots,M$ and let $\ell_i$ count the
leaf neighbors of site i.

**Theorem.** Suppose $\ell_i=1$ except at r internal sites, at each of
which $\ell_i$ may independently be **0 or 2**. If the distances between
successive sites in the list (left end, exceptions, right end) exceed
$\exp(C(r+1)^2)$ for a sufficiently large absolute C, then $P(q,1)$
distinguishes this caterpillar among **all** caterpillars. No restriction
on the rival, no order or parity assumption on the two kinds of exceptions,
and no bound on r are imposed. In particular the tree can have unboundedly
many vertices of degree four, not just degree three.

Dependencies, all with the prefix dec14-caterpillar-: dark.md §§1–4
(Perron isolation and pole estimates), oddamp.md (orders at the negative
palette), duophase.md §4 (grouping), returnasym.md §§1–2 (switch normal
form), returnmix.md and returnequal.md (two orientation tests). The
companion vmark.py verifies the gap and local tables by exact arithmetic.

## 1. Isolate and identify the entire rival inventory

Write $e_i=\ell_i-1$, with $e_i\ge-1$ and $e_0,e_M\ge0$,
$t=-1/3$ and $R_{ij}=t^{|i-j|}$. For a vector e on the path write
\[
    \Phi(e)=e^\top R e-\sum_{i=0}^M e_i(t^i+t^{M-i}).
\]
By dark.md §1, equality of $F=P(q,1)$ gives the same M, the same
$\sum e_i$ and the same $\Phi$. Since the target has only r unit
marks, $\Phi\le2r+3$; the proof there gives
$\sum|e_i|\le\sum e_i^2\le8r+48$ on the unrestricted rival.

Use dark.md §2 to isolate the product of projected cluster amplitudes,
starting the folding budget at $\exp(C_0(r+1)^2)$ for use in §2 below.
All marks on the target are isolated singleton clusters and neither
target end has a mark. The only change to that proof is that the
one-site multiplication can be by B itself as well as $B^{-1}$,
still in the same fixed family of algebraic functions. The absolute
C can absorb all the $O(r+1)$ budget multipliers and leave at least
one long spacing on the rival. Thus the product of normalized amplitudes
(2) of dark.md, including both end amplitudes, agrees exactly as a
function of $q,\lambda$ on all branches. In particular the two products
agree on the positive branch, on the small branch
$\lambda\sim-3q^3/2$ at zero, and near $q=-1$ on the branch
$\lambda(-1)=-3$ of oddamp.md. The last assertion uses the same
irreducibility, since this is a simple branch of the same quartic.

There is a second, additive invariant of these clusters. Write
\[
 W(A)=A^\top R A,\qquad
 W_{\rm end}(A)=W(A)-\sum_{i=0}^D A_i t^i
\]
for a cluster containing its vector of exponents $A=(e_0,\ldots,e_D)$
with local indexing from the outside for an end cluster. An unmarked end
has weight zero. Then
\[
          \sum_{\rm interior} W+\sum_{\rm ends} W_{\rm end}=r. \tag{1}
\]
Here is why the interaction between separated clusters drops out
**exactly**. Pad every unprojected long spacing by an arbitrarily large
number of ordinary sites, with equal total padding on the two trees
(e.g. split a common multiple equally over each list's long spacings).
Normalize each resulting F by $\lambda^{M_{\rm new}}$. On a fixed
complex disk about $q=1$ on the Perron branch these normalized functions
converge to the projected expressions, locally uniformly. Indeed the
remaining spectral part contracts geometrically there by continuity of
the separated simple dominant root; this also follows by integrating
the resolvent on a circle strictly between the normalized moduli 1/3
and 1 at $q=1$. These limits agree and are nonzero at 1. The difference
of second logarithmic derivatives with respect to $\log q$ at 1
therefore tends to zero. The powers used in normalization cancel as
the two path lengths are equal. The remaining difference is a fixed
nonzero multiple of the difference of the two $\Phi$ values by the
variance calculation in dark.md §1 (specifically the one-color variance
times $t^2$), since all charges agree. As the spacings tend to infinity
each cross term and all remote boundary terms vanish. This proves (1),
with one unit on each target singleton.

Let $\nu$ denote each cluster amplitude's order at $q=-1$. By oddamp.md
the interior order is zero for even total exponent, one for total
$-1\bmod4$, and either one or three for total $1\bmod4$. It is one
for a singleton unit or for three unit marks. End order equals the
parity of the total exponent. Thus
\[
 \sum\nu=r,\qquad \sum\big(W_{\rm appropriate}-\nu\big)=0.      \tag{2}
\]
Each interior gap $W-\nu$ is nonnegative, and vanishes only for an
isolated unit mark by oddamp.md (7). We detail the possible end
compensations, which cannot be dropped from this argument.

On the small branch each target mark has order zero. By dark.md §§3–4,
only a marked singleton at an end has positive order: two for exponent
1 and one for larger exponents. Hence total pole budget is at most four.
An interior with $D\ge2$ has pole order at least
\[
        3D-3-\lfloor3(D-1)/2\rfloor+
                            [e_0=-1]+[e_D=-1].
\]
In particular $D\le3$. An end with $D\ge1$ has pole order at least
$3D-\lfloor3D/2\rfloor+[e_D=-1]$ and can use only the opposite
singleton end's budget. Therefore only $D=1$ is possible at a
nontrivial end, with $e_1>0$.

* A singleton end with positive exponent a has gap
$a^2-a-[a\text{ odd}]$. The only negative case is a=1, of gap $-1$;
the others have gap at least two.
* For the two-site end $(a,b)$ with $a\ge0,b\ge1$ the gap is
$a^2+b^2-2ab/3-a+b/3-[(a+b)\text{ odd}]$.
For $b\ge2$ this exceeds one by completing the square
($W_{\rm end}\ge8b^2/9-1/4$). For $b=1$ only $a=0,1,2$ have gap
at most one, respectively $1/3,2/3,1$. In particular the gap is
positive throughout.
* An interior of gap at most two has $\sum e_i^2<10$, since
$W>\frac12\sum e_i^2$ by dark.md and $\nu\le3$. Thus if it has
at least two marks every exponent lies in $\{-1,0,1,2\}$.
Singleton 3 has gap greater than two and singleton 2 does also.
For the remaining $D\le3$ the possible nonzero interior gaps at most
two, multiplied by 27, are contained in
\[
                 24,32,34,36,40,42,48,50,52 .
\]
For reproduction enumerate the at most $4^{D+1}$ tuples above, with
nonzero extreme entries, apply the pole budget and the stated options
for $\nu$, and compute the displayed quadratic form exactly. For
$\sum e_i^2\le3$ and odd total use $\nu=1$, since all nonzero entries
are then unit signs. See vmark.py for the complete short enumeration.

The only budgets for positive gaps are thus one or two, supplied by
one or two marked singleton ends of exponent 1. One or two positive
interior gaps cannot sum to one or two by the displayed list; three
already exceed two. With a nontrivial end the budget is only one, and
the sole remaining possibility is the two-site end $(2,1)$, a
singleton end of exponent 1 and only isolated internal units.

This case too is impossible. On the positive branch at zero, each
internal singleton of exponent $\pm1$ has leading coefficient $1/2$
(order $0,-1$ respectively), by dark.md §3. The singleton end 1
also has leading coefficient $1/2$. The two-site end $(2,1)$ has
amplitude $\lambda^{-1}\sum_i(Ku_1)_i x_i B_i^3$ in the notation
there. Its leading term is $2q$, since $(Ku_1)_1\sim3q/2$ and
$(Ku_1)_2\sim1/2$ and only colors 1 and 2 minimize. Both ends have
$\nu=1$, hence (2) leaves $r-2$ internal marks. The total positive
leading coefficient would be $2^{-(r-2)}$ instead of $2^{-r}$.

This proves that neither end is marked and every rival cluster is a
single internal unit. The counts of each sign now agree by (2) and
$\sum e_i$. No spacing has been folded.

## 2. Grouping and local jets

The two trees both consist of $r+1$ very long ordinary (letter 1)
runs separated by r isolated letters 0 or 2. Their total ordinary
lengths agree. Apply the single-phase instance of duophase.md §4;
the spectral orbit of $(1,1,2,3)$ for the ordinary matrix is
doubly transitive there, and all mark coefficients have degree $O(r)$.
The chosen initial budget with sufficiently large $C_0$ absorbs the
vertex estimate (passing from spacings to run lengths loses at most
one). We obtain common total positive integral direction T, with the
grouped sums agreeing at every prescribed mass of each mode. The
case $r=0$ is immediate already from §1.

Use the centered, scaled normalization of duoinverse.md and
returnasym.md, with the phase always 1, ordinary transfer $T_1$,
and the two endpoints both of type V. For a letter $t=0,2$ replace
the local matrix by $W=-T_t$, absorbing the common sign $(-1)^r$
once. Thus the diagonal W entries between negative modes start at
one. Write $d=\alpha_i-\alpha_j$, $c=C_i-C_j$ for distinct negative
labels; define $F_{ij}(u)$ and $L_{ij}(u)$ exactly as in returnasym §1,
using the present W. The entries for a marker of letter t satisfy
\[
 \begin{split}
 \log(W_{ii}/W_{jj})&=d a_t z+c\,b_t z^2+O(z^3),\\
 W_{ij}/(z h_{ij}\sqrt{W_{ii}W_{jj}})
         &= d\rho_t z+c\kappa_t z^2+O(z^3),\\
 \begin{array}{c|rrrr}
 t&a_t&b_t&\rho_t&\kappa_t\\\hline
 0&1&-2/3&4/3&-988/9\\
 1&2/3&188/9&0&0\\
 2&1/3&386/9&-8/9&2276/27
 \end{array}
 \end{split}                                                       \tag{3}
\]
The t=1 row just records ordinary propagation, not an extra marker.
These coefficients follow by the simple-root lift in returnasym §2:
the companion vmark.py runs all entries over $\mathbb Q(\sqrt5)$,
applying $-T_t$ **once** rather than applying $T_t$ twice.
Here $X,Y$ denote the accumulated $a_t,b_t$, including **half** of
the current marker. At noncuts set terms multiplied by local marker
weights to zero. Within every phase interval $Y-(94/3)X$ is constant;
a complete marker adds $C_t=b_t-(94/3)a_t$, equal to $-32,292/9$ at
0,2 respectively.

## 3. Application of the orientation tests

For clarity the changes needed in returnasym, returnequal and
returnmix are spelled out. All direction steps are identical.
The products $G_i$ are fixed and the normal-form polarization (2)
of returnasym applies on the negative modes; A,B there are at least
one. The leading coefficient of F determines the marker type,
since $\rho$ has the three possibilities $0,4/3,-8/9$ including
absence. The next coefficient gives X at every marker, which recovers
all the ordinary lengths by successive differences and the total.
Thus unless the words agree up to reversal, $A,B\in\{1,2\}$.
The unordered type pairs at each mass are fixed since the pair
sums of the three $\rho$ values are all distinct.

For $A+B\ge3$ use the proof of returnequal.md. The order-three
comparison at a marker still determines
$\sum\rho X^2,\sum(\rho Y+\kappa X)$, and the unequal values
$\kappa_0/\rho_0,\kappa_2/\rho_2$ ensure that a position change
requires two equal types and a genuine X swap. Thus $A=B=2$ is
impossible by the same disjoint triple argument. If $A=1,B=2$
after orienting the rival, the period argument and order-four
comparison in returnequal §§2–3 give (2) there. Its left side
divided by the nonzero $y_a$ is the ratio
\[
 K_a=\frac{C_t-C_{t'}}{\rho_t-\rho_{t'}}=
    \begin{cases}-24&0\text{ versus absent},\\
             -73/2&2\text{ versus absent},\\
             -29&0\text{ versus }2,\end{cases}
\]
where absence contributes zero. None equals 1.

Finally suppose $A=B=1$. Here $y_u=\rho_u^+-\rho_u^-$, and the
cyclic and interference calculations of returnmix §§1–2 give a,b,e
with $e=a+b$, $y_e=y_a$, where b is the only index through e
changing ordered types, and give
$\Delta\sum_\pm(\rho Y+\kappa X)=y_a y_b$ at e.
As in returnmix §3 this means
\[
         \Delta\sum_\pm\kappa X=(1-K_b)y_a y_b,
         \qquad \Delta\sum_\pm\rho X=0 .                       \tag{4}
\]
Indeed the change of $Y-(94/3)X$ in the positive reading at e equals
$K_b y_b$, entirely due to b, with opposite change in reverse.
One absent marker at e would make the first left side zero, impossible.
The readings must therefore show 0 and 2; put 0 on the positive
side. Then $y_a=20/9$, $\xi=\Delta X_e^+$ and
$\Delta X_e^-=(3/2)\xi$. By (3)–(4)
\[
  \tfrac{50}3\xi=\tfrac{20}9(1-K_b)y_b,\qquad
    |\xi|=\begin{cases}40/9&\text{one marker at b},\\
                        80/9&\text{two types at b}.\end{cases}
\]
This is impossible, since equal marker types in order at e give
$\xi\in\frac13\mathbb Z$, also with the half-marker convention.
This closes all cases and proves the theorem with four colors alone.
