# Arbitrary isolated defects in the one-leaf phase: order reconstruction

An infinite-family result toward Bingham et al., arXiv:2610.31785v1,
Conjecture 6.1, using the **full** polynomial. Filenames cited below
have prefix dec14-caterpillar-. This is not the general conjecture.

**Theorem.** On the nonleaf path of the target caterpillar put
$e=\ell-1$ at a site with $\ell$ pendant leaves. Both ends are ordinary
($e=0$). The r exceptional sites can have arbitrary nonzero integral
exponents $e\ge-1$, without a bound on the degree, either sign allowed
and with repetitions allowed. Put $H=\sum e^2$. If successive members of
the list (left end, exceptions, right end) are at distances greater than
$\exp(C(1+H+r^2))$, for a sufficiently large absolute constant C, then
the polynomial determines the tree among **all caterpillars**.

By vinventory.md the rival has the same inventory, the same ordinary
length in total and all gaps large enough to apply duophase.md §4 and
duotriple.md §1 simultaneously. Thus each ordinary run has a positive
integral direction, with common total T. The sums for prescribed
direction masses of the labels agree, with all four labels for palette
0123 and also for any two labels on palette 013. No relation between
direction and true length is assumed. It suffices to prove an inverse
at this grouped level. The case of no exceptions is immediate.

## 1. Setup and jets

Use returnasym.md §1, duoinverse.md §1, duotriple.md §2. Take p=3 on
0123 and p=2 on 013. Center the palette by its mean and write $q=e^z$;
divide each leaf factor by p. Both ends are of type V. Ordinary runs
use $T_1$; at each singleton marker use $W=-T_{1+e}$, accounting for
the common overall sign separately. W has diagonal constant one on
negative modes. At mass $u=1,\ldots,T-1$ use the two readings $+,-$,
with a marker at the cut after total direction u, or absence denoted
by exponent 0. The minus array is the plus array read at $T-u$.
Use primes for the rival and $\Delta$ for original minus rival.

For distinct negative modes i,j let $d=\alpha_i-\alpha_j$,
$c=C_i-C_j$, $m=4-p$, $h_{ij}=m\sqrt{C_i C_j}/d$.
Let $G_i$ be the product of run eigenvalue powers at i times all
marker diagonals at i. It is fixed by inventory. Define $L_{ij}(u)$
by the same product of ratios i over j up to the cut, including half
the current marker (square roots with constant one). Set
\[
 F_{ij}(u)=L_{ij}(u)
 \frac{W_{ij}}{z h_{ij}\sqrt{W_{ii}W_{jj}}},
\]
zero at noncuts. A reading starting at i and ending at k has amplitude
$E_i E_k G_k\prod z h_{jl}F_{jl}(u)$, the product over all its switches
from j to l. Here E are endpoint projections, of order one and leading
coefficients proportional to $\sqrt{C_i}$ on negative modes. We use this
identity only for assignments in the allowed groupings.

The local coefficients are
\[
 \log(W_{ii}/W_{jj})=d a_p(e)z+c b_p(e)z^2+O(z^3),\qquad
 \frac{W_{ij}}{z h_{ij}\sqrt{W_{ii}W_{jj}}}
        =d\rho_p(e)z+c\kappa_p(e)z^2+O(z^3),
\]
where $a_p=(p-1-e)/p$ and
\[
\begin{array}{ll}
 \rho=\rho_3=2e(e-5)/9,&\kappa=\kappa_3=-4e(25e^2+258e-1990)/81,\\
 b_3=2(e^2+98e+94)/9,&b_3-(94/3)a_3=\rho+100e/3,\\
 \sigma=\rho_2=e(3e-17)/16,&\kappa_2=(5/2)\sigma,\\
 b_2=(e+1)(3e-10)/8,&b_2+(5/2)a_2=2\sigma .
\end{array}                                                     \tag{1}
\]
For an ordinary site use the same diagonal log with e=0. For p=3,
$\alpha=0,\pm\sqrt5/2$, $C=9/80,1/10,1/10$ respectively,
$c=-d(\alpha_i+\alpha_j)/100$, and
\[
 E_i=\mathrm i\sqrt{C_i}(-2/3)z(1-(32/75)\alpha_i z+O(z^2)).
\]
For p=2, $\alpha=\pm\sqrt7/3$, $C_i=7/27+20/(162\alpha_i)$,
$c\ne0$ and $d^2=6(C_i+C_j)$. These Taylor identities are checked
by simple-root lifting in vinverse.py. Testing $e=-1,0,1,2$ suffices:
the fixed ordinary eigenbasis does not depend on e, and each coefficient
at degree k before division by z is polynomial in e of degree at most k
by the binomial formula and the unit constant diagonals.

Let Z be the cumulative true site count, L the cumulative sum of
exponents, and $Y_p$ the cumulative sum of $b_p$, all counted through
half the present marker. Then with $X_p=((p-1)Z-L)/p$,
\[
 \log L_{ij}=d X_p z+cY_p z^2+O(z^3),\qquad X_2=(3X_3-L)/4.
\]
Drop subscripts at p=3. Absent markers always give zero for expressions
multiplied by local weights; such positions need no physical coordinates.

## 2. Pairing and local rigidity

For each palette take $A=\operatorname{ord}(F^+-F'^{-})$ and
$B=\operatorname{ord}(F^+-F'^{+})$, minimum over masses and ordered
negative label pairs. Both are at least one. As in returnasym.md (2),
\[
                  \Delta(F^++F^-)=O(z^{A+B+1}).                \tag{2}
\]
This uses only two labels: average the amplitude over readings and
polarize the terms with an even number of antisymmetric factors.
A vanishing difference identically can be handled by arbitrarily high
finite order bounds. Thus $\sum_\pm\rho$ and $\sum_\pm\sigma$ agree
at each mass. The two quadratics give the sum and sum of squares of
the two exponents, so their unordered pair is fixed. At the next
order $\Delta\sum_\pm\rho X=\Delta\sum_\pm\sigma X_2=0$.

At each unequal exponent pair put the index in class I if the two
rival exponents occur in the same order, II if swapped. Write r,s
locally for its plus and minus exponents (including possible absence),
$\delta=r-s,\ n=r+s-5$, and
\[
 y=\rho(r)-\rho(s)=2\delta n/9,\qquad
 y_2=\sigma(r)-\sigma(s)=\delta(3n-2)/16 .
\]
For equal pairs use zero differences. All these difference arrays
are antisymmetric under reflection. Call unequal pairs visible for
$n\ne0$ and hidden otherwise. Let U,V be y restricted to I,II; use
$U_2,V_2$ for the corresponding restrictions of $y_2$. Denote their
ordinary positive-index convolutions by $C(v)=(U*V)(v)$ and
$C_2(v)=(U_2*V_2)(v)$, distinct from the mode constants $C_i$.

With p=3 the leading three-negative comparison at order six gives
\[
     \Delta(y_u y_v+y_v y_w+y_w y_u)=0,\qquad u+v+w=T.          \tag{3}
\]
Indeed two switches are needed and a third costs two further orders.
The leading switch factor is proportional to
$\sqrt{C_i C_j}\rho$, and summing opposite orders gives (3) since
the symmetric parts agree. Summing over positive pairs of sum v
with third mass $T-v$, then reflecting, yields
\[
 C(v)=U_v\sum_{j<v}V_j+V_v\sum_{j<v}U_j,\qquad C(T-v)=-C(v).
                                                                    \tag{4}
\]
The disjoint supports remove the boundary terms.

For either palette compare two labels i,j with masses v and $T-v$
after dividing by $E_i E_j G_j z h_{ij}$. At relative order three,
\[
 \tfrac12 d^2\Delta\sum_\pm\rho_p X_p^2
   +c\Delta\sum_\pm(\rho_pY_p+\kappa_p X_p)
       =m\big(C_j C_p(T-v)+C_i C_p(v)\big),                     \tag{5}
\]
where $C_3=C$. To check the signs, for separation v the change in
the autocorrelation of $y_p$ is $-4C_p(T-v)$ by reflection. In the
$j,i,j$ order, the averaged two-F product changes at order two by
$-d^2/4$ times this autocorrelation change. Its prefactor starts at
$-m C_j z/d$. The $i,j,i$ order has complementary separation and
constant $C_i$ instead. Longer orders do not contribute. Expanding
the one-switch sum by (1) and dividing by d gives (5); pure local
terms cancel by the unordered type pairs. Using both orders of i,j,
and (4) at p=3, yields
\[
\begin{split}
 \Delta\sum_\pm\rho X^2&=0,\qquad
 \Delta\sum_\pm(\rho Y+\kappa X)=C(v),\\
 2C_2(v)&=3\Delta\sum_\pm\sigma X_2^2+
              \Delta\sum_\pm(\sigma Y_2+\kappa_2 X_2).
\end{split}                                                       \tag{6}
\]

At a fixed unequal pair v, compare with the **aligned** rival, reversing
it if v is II. Let $D=\sum_{u<v}\delta_u$ over the class opposite v,
including hidden indices. Then $\Delta L^+=D,\Delta L^-=-D$ when
the corresponding marker exists. Put $\xi=\Delta X^+$,
$\eta=\Delta X^-$ (zero for absent entries). Equations (1),(4),(6)
imply
\[
\begin{split}
 \rho_r\xi+\rho_s\eta&=0,\\
 \sigma_r(3\xi-D)+\sigma_s(3\eta+D)&=0,\\
 \kappa_r\xi+\kappa_s\eta+(100/3)(\rho_r-\rho_s)D&=0 .
\end{split}                                                       \tag{7}
\]
Here subscripts on Greek weights denote evaluation at r,s. In fact
the cumulative $\rho$ part of $Y-(94/3)X$ contributes precisely (4),
so cancels. If one marker is absent, (7) forces $\xi=\eta=D=0$ since
$\sigma$ is nonzero and $\rho,\kappa$ do not both vanish on nonzero
integer exponents. For two present markers the determinant equals
\[
 \tfrac{25}{1458}rs(r-s)^2
 \big(3ab(a+b)+13ab-27(a+b)-141\big),\qquad a=r-5,\ b=s-5.
\]
The bracket is positive and increasing in both coordinates for
$a,b\ge5$. For smaller exponent $-1,1,\ldots,9$, taking integral
roots in the other leaves only $\{-1,4\}$, as checked in vinverse.py.
Thus all three unknowns are zero except possibly there, and then
for $r=-1,s=4$ one has
\[
                       \xi=-4D/3,\quad\eta=-2D.                \tag{8}
\]

## 3. A higher triple law; removing hidden ambiguities

Use p=3. For a reading-dependent quantity f at a mass write
$\mathcal A(f)=(f^+-f'^{-},f^+-f'^{+})$. Define vectors
\[
 P=\mathcal A(\rho)=(U,V),\qquad Z'_{\!a}=\mathcal A(\rho X),\qquad
 W'_{\!a}=\mathcal A(-\kappa/100).
\]
For this section and §4 abbreviate the latter two vectors by R and W
respectively, not transfer matrices. Put
$x\circ y=x_1y_2+x_2y_1$. Each R coordinate is even in the ring
$\mathbb Z_{(2)}$ of rational numbers with odd denominator:
$\rho\in(4/9)\mathbb Z$ and $X\in(1/6)\mathbb Z$.
The W coordinate in the index's class has parity $\delta$, and the
other is zero, since $-\kappa(e)/100=e(25e^2+258e-1990)/2025$.
Let $\beta=X_{\rm total}+32/75\in\mathbb Z_{(2)}$, using the full
slope sum over the word.

At order seven for the same triple as in (3) we get
\[
\begin{split}
 &(R_u+W_u+R_w-W_w)\circ P_v-(R_v+W_v+R_w-W_w)\circ P_u\\
 &\hspace{8mm}+2(R_u-R_v)\circ P_w
        +\beta(P_v-P_u)\circ P_w=0.                            \tag{9}
\end{split}
\]
To verify, attach distinct negative labels i,j,k to u,v,w. For v
as the middle mass use the two opposite orders and amplitude
$E_i E_k G_j z^2 h_{ij}h_{kj} F^+_{ij}(u) F^-_{kj}(w)$ and its
reverse. Four powers of z are outside the F product. By (2) the
symmetric parts in the product do not change through order three.
Polarizing the two antisymmetric parts gives, up to a common nonzero
factor independent of label order,
\[
 \big((\alpha_i-\alpha_j)R_u+(\alpha_i+\alpha_j)W_u\big)\circ P_w+
 P_u\circ\big((\alpha_k-\alpha_j)R_w+(\alpha_k+\alpha_j)W_w\big)
 +\beta\alpha_j P_u\circ P_w.
\]
The last term is the endpoint and $G_j$ correction, using
$\alpha_i+\alpha_k=-\alpha_j$. Sum over the three possible middle
masses. Permuting the labels makes the coefficients of their three
$\alpha$'s equal; subtracting those at i and j gives (9).

Suppose there is a hidden II index u and a visible I index v, with
$u+v<T$, and put $w=T-u-v$. By (3) any visible w belongs to I.
If w is visible, interchange v,w to have
$\nu_2(y_v)\le\nu_2(y_w)$. Then (9) reads
\[
 (R_u^{II}+W_u^{II}+R_w^{II})y_v+
                      2(R_u^{II}-R_v^{II})y_w=0,
\]
impossible since the first coefficient is odd and the second even.
Thus $P_w=0$. Applying (9) with u,w first and then with u,v first
gives
\[
 R_u^{II}=R_w^{II},\qquad
 2R_u^{II}=W_w^{II}-W_u^{II}.                                 \tag{10}
\]
So w is also hidden II by parity. For hidden pairs the coordinates
in their own class have the following possible sizes:
\[
\begin{array}{c|rrrr}
 \{r,s\}&\{-1,6\}&\{0,5\}&\{1,4\}&\{2,3\}\\\hline
 |27W^{\rm own}|&7&5&7&3\\
 |27R^{\rm own}|&6\,{\rm odd}&0&4\,{\rm odd}&6\,{\rm odd}
\end{array}
\]
Indeed both present exponents give an X difference of odd numerator
over 6 by the half-site convention and odd $\delta$. The aligned
differences vanish by (7), so the R difference is just this difference
times their common $\rho$. If R in (10) is nonzero, the possible
absolute differences of the W numerators are $0,4,6,10,14$, whereas
twice the R numerator is an odd multiple of 8 or 12. Thus only the
$\{0,5\}$ pair is possible at both u,w and their W signs agree.

By reflection this applies also to $u+v>T$; equality is impossible.
Consequently if visible I and hidden II both occur, **every** hidden
II index has type $\{0,5\}$, and translation modulo T by each visible
I index preserves that support and negates its signed $\delta$.
Indeed w reflects to $u+v$ and the support is finite. Write
$g=\gcd(T,\{\text{visible I indices}\})$. All translations in the
generated subgroup act by a well-defined sign, since the signed
array is nonzero. The translation by g therefore has sign minus,
$T/g$ is even, and all visible I indices are odd multiples of g.
The restriction of $\delta$ to hidden II has period $2g$ and
anti-period g.

Between consecutive translates by g of any hidden II index the sum
of I charges is zero by $D=0$ in (7) at both endpoints. This includes
the wrap since total I charge is zero. Each such interval contains
at most one visible I; taking one containing such an index shows a
hidden I must occur. If also visible II occurs, interchanging the
classes gives the counterpart $g'$ and a hidden I array of period
$2g'$. For any visible I,II pair of indices i,j their sum modulo T is
visible by (3) and reflection. If it is I then j is an even multiple
of g; if II then i is an even multiple of $g'$. Since all visible I
have the same 2-adic order and likewise II, after possibly swapping
names we must have $2g\mid g'$. A length-$g'$ interval between
translates of a hidden I index containing a visible II now has nonzero
total II charge: just one visible index, and the hidden II contribution
is zero by its period and sign. This is impossible.

It remains to exclude the case of both classes with hidden indices
and at most one visible class, which also includes the all-hidden
case. Let I be the only possibly visible class. Take hidden I and
hidden II indices u,v with $u+v<T$, possible by reflecting separately,
and $w=T-u-v$. Then w is not visible: otherwise translation by w
carries v to the reflection of u, contradicting hidden II invariance.
All ordered $\rho$'s agree globally, so (2) gives symmetric-part
difference $O(z^4)$. At the three selected masses the two readings'
$\rho$ values also coincide. Thus in the order-eight triple comparison,
three switches have identical leading terms, and for two switches the
only surviving discrepancy is the product of the two second-order
antisymmetric terms. This is the sum over choices of the middle mass
of
\[
 \big((\alpha_i-\alpha_j)R_u+(\alpha_i+\alpha_j)W_u\big)\circ
 \big((\alpha_k-\alpha_j)R_w+(\alpha_k+\alpha_j)W_w\big),
\]
with v shown as middle. Scale the three $\alpha$'s to $0,\pm1$ and
reduce modulo 2. Since R is even, only the middle label 0 contributes.
Place that label at w; the result is $W_u\circ W_v$, odd. This final
contradiction rules out hidden indices whenever both classes occur.

## 4. Excluding two entirely visible classes

Suppose now that both classes occur, with no hidden unequal pair.
The combinatorial consequence (10) of duoinverse.md §5 applies to (3).
Namely orient the rival so a is the first nonzero index and lies in I,
b is the first II, and put $e=a+b$. Then
\[
 0<a<b<T/2,\qquad e<T,\qquad e\in I,\quad y_e=y_a,\quad
                       II\cap[1,e]=\{b\}.
\]
Since $D=\delta_b\ne0$ at e, (7) forces the exception (8); reverse
both words if needed to have $r=-1,s=4$ at e. In particular
\[
 y_a=y_e=20/9,\quad \delta_e=-5,\quad
 y_{2,e}=5/2,\qquad \rho_r\xi=-16D/9.
\]
At e the two readings have equal **means** of X, where the mean is
over original and rival: this follows from the vanishing weighted
second moment difference in (6) and $\rho_r\xi=-\rho_s\eta\ne0$.
Both $X_2$ changes equal $-5D/4$ by (8). Let J be the mean over the
two candidates of $L^+-L^-$ at e. This is a half-odd integer: all
earlier differences agree except at b, whose contributions cancel in
the mean, and the current marker contributes $\delta_e/2$. Thus
\[
 \Delta\sum_\pm\sigma X_2^2=25DJ/32,\qquad
 \Delta\sum_\pm(\sigma Y_2+\kappa_2 X_2)=2y_{2,e} y_{2,b}.
\]
The first uses the difference $-J/4$ of the two mean $X_2$ values,
and $\sigma_r=-\sigma_s=5/4$. The second follows from (1), since
the sole preceding swap is at b. As $C_2(e)=y_{2,a}y_{2,b}$, (6)
now gives
\[
                (\delta_e-\delta_a)(3n_b-2)=150J.              \tag{11}
\]
The right side is odd and divisible by three. Thus $n_b$ is odd and
$\delta_e-\delta_a$ an odd multiple of three. The integer possibilities
from $\delta_a n_a=10$ and exponents at least $-1$ give
$\delta_a\in\{-2,-5,5,2,1\}$. Hence $\delta_a=-2$.

Finally set $c_0=T-e$ and write $y=20/9,\ Y=2D n_b/9$. At a,b,$c_0$
the P vectors are $(y,0),(0,Y),(-y,0)$. Here $R_a^{II}=0$ by (7),
and $R_{c_0}^{II}=R_e^{II}=-16D/9$ by reflection, the fixed total
slope and $\rho_r\xi=-\rho_s\eta$. Write (9) for $(a,b,c_0)$ and
$(a,c_0,b)$, dividing the latter by two and adding. This gives
\[
 2R_a^I+W_a^I-W_{c_0}^I-2\beta y
       =\frac{3 y R_{c_0}^{II}}{2Y}=-12y/n_b .
\]
The left side is odd because $\delta_a$ is even and $\delta_e$ odd.
The right side is even. Thus the marker exponents must agree **in
order**, after at most one global reversal.

## 5. Recover the physical positions

Use the consistent orientation just obtained, so all prefix L's agree
on each reading. In particular $D=0$ and (7),(8) fix every occupied
position at an unequal pair. At equal present pairs the two $X_2$
values agree unordered: (6) gives their weighted squares since
$C_2=0$, $\kappa_2$ is proportional to $\sigma$ and the ordered
cumulative $\sigma$'s are fixed in (1). Their sum is known and
$\sigma\ne0$. The same reasoning for X via (6) gives the unordered
X pair whenever $\rho\ne0$.

Here is the remaining check when both exponents are 5. Then
$\rho=0,\ \kappa\ne0$. At p=3 the oriented agreement gives $B\ge2$.
At order four of the one-switch sum we have
\[
 [z^4]\Delta(F^+_{ij}+F^-_{ij})
                 =c\kappa(5)\,\tfrac12 d^2\Delta\sum_\pm X^2 . \tag{12}
\]
Indeed the ordered L exponents and known $X_2$ sum give the X sum,
so the Y sum is fixed by (1), and purely local terms agree. When
$A+B\ge4$ (2) makes (12) zero. Otherwise $A=1,B=2$.
Put $\zeta_u=\rho_u^+\Delta X_u^+$. By the sum law and reflection
it is symmetric, supported only on equal types by (7),(8), and
$y_u\zeta_u=0$. The leading ordered and opposite differences are
$d^2\zeta z^2$ and $dyz$ respectively. The triple argument of
returnequal.md §2 yields
\[
 y_u(\zeta_w-\zeta_v)=y_v(\zeta_u-\zeta_w)=y_w(\zeta_v-\zeta_u),
                         \qquad u+v+w=T.
\]
Indeed these are the coefficients obtained from returnasym.md (2)
by permuting the three labels. The common value vanishes by disjoint
supports. Thus every nonzero y index is a period of $\zeta$ modulo T,
using reflection also for wrapped sums and setting $\zeta_0=0$.
As in returnequal.md §3, with
$N_v=\sum_{l-k=v}(y_k\zeta_l-\zeta_k y_l)$, one gets
$N_{T-v}=N_v=2\zeta_v\sum_{k<v}y_k$. The two-switch contributions
at relative order four are $d^2(C_j N_v-C_i N_{T-v})/2$ by multiplying
the two leading differences above. More switches begin at relative
order five. At the present 5-pair $\zeta_v=0$, so (12) vanishes
again. Taking $c\ne0$ gives the unordered X pair also here.

Since $4X_2=3X-L$, the two unordered pairs and fixed ordered L's
imply that any genuine swap of X requires $L^+=L^-$: this follows
by subtracting the sums of squares before and after a swap. Thus
the true Z positions agree unordered, with any swaps confined to
two identical marked types.

For completeness use the physical convolution at both palettes, as
in duotriple.md §2. In the formal direction variable t set
\[
 \Pi_0=\Theta_0=-(p-1),\quad
 \Pi_u=(p+1)e_u^+(-p)^{x_u^+},\quad
 \Theta_u=(p+1)e_u^-(-p)^{x_u^-},\qquad x=Z-\tfrac12 ,
\]
with zero at noncuts. Here x is the number of sites strictly before
the marker in that reading. Then
\[
                 \Pi\Theta=\Pi'\Theta'\pmod {t^T}.             \tag{13}
\]
To see this, prescribe positive-mode mass u and complementary mass
on one negative mode i, and divide by the all-positive amplitude.
At order two only a single negative interval contributes. A negative
site has leading ratio $-1/p$. Relative to the factor
$\mathrm i\sqrt{C_i/(p(p+1))}z$, an end of the interval at a word
endpoint has coefficient $-(p-1)$, and a switch at a marker e has
coefficient $-(p+1)e/p$. For the latter, use the negative and
positive zeroth eigenvectors of duotriple.md §2 and the change
$-e\gamma/p$ of the site's diagonal first derivative relative to an
ordinary site; the mixed matrix entry is $(p+1)e$ times the displayed
factor, and the ordinary comparison entry is $-p$. Factoring out
$(-1/p)^{M+1}$ from every interval therefore leaves a marker factor
$(-(p+1)e/p)(-p)^{x+1}$, exactly as claimed. Summing over the two
outside masses of total u gives (13).

The sums $\Pi+\Theta$ now agree with the rival. Thus for each p,
with $D_p=\Pi-\Theta$,
\[
                   (D_p-D'_p)(D_p+D'_p)=0\pmod {t^T}.
\]
Any swapped genuine position at $b\le T/2$ makes the first factor
nonzero by b for **both** palettes. If an unequal type pair occurs at
$a<T/2$, the second factor is nonzero by a for at least one palette:
two different exponents times their respective integral powers of
$-2$ and $-3$ cannot agree simultaneously. This contradicts the
orders of the factors. When every type pair is equal, a genuine
swap at b and a genuine nonswap of two different positions at a
are likewise impossible, since they can be reflected to distinct
indices at most $T/2$, and even one palette then suffices. Only a
global reversal remains possible. The ordered marked positions and
total length determine all ordinary runs by differences. This proves
the theorem.
