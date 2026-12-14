# Endpoint recovery in arbitrary corridors; full recovery with at most one large letter

A further transfer inverse for Bingham et al., arXiv:2610.31785v1,
Conjecture 6.1. This uses only $P(q,1)$. Dependencies (prefix
dec14-caterpillar-): corridor.md, rays.md, duoinverse.md §1.

Consider the spectral matrix of a word W in corridor.md, with phases
$h,t\in\{0,1\}$ at its two sides. Every letter is a nonnegative integer,
the first differs from h, and the last differs from t. Identify matrices
up to invertible diagonal row and column scalings, with labels fixed.
The empty case uses corridor.md. Here are the results for nonempty W.

* The first and last letters are separately determined, with **no**
  bounds on the intervening word, length, or exponents.
* The gauge class determines the ordered reduced matrix product in §1
  up to scalar, the number of letters at least three, and
  $\sum_{f\in W}\max(0,f-3)$. This sum counts multiplicity.
* If all letters are at most three, or at most one letter is at least
  three, the **entire word is determined**, against unrestricted rivals.
  In particular arbitrarily many 2's are allowed amongst any arrangement
  of 0's and 1's, with an optional single arbitrary large letter.

Consequently in rays.md §6 the binary interior hypothesis on one join
can be replaced by either condition in the third bullet, without any
restriction on the other joins or wings. The hypotheses of rays.md on
the selected runs still apply. No unrestricted scalar result is claimed.

The length m is already determined by corridor.md (4). If m=1, use
the centered complex jets of duoinverse.md §1 at $q=\exp(z)$, dividing
the leaf matrix by 3. With 0 denoting **the positive mode just here**
and i a common negative label, the leading coefficient of
$Z_{0i}Z_{i0}/(Z_{00}Z_{ii})$ at degree two is a fixed nonzero factor
times
\[
                        (4f-h-3t)(4f-t-3h).
\]
Indeed the eigenvector of phase h at the positive mode is proportional
to $\mathbf1-(1-h/3)\gamma z/4+O(z^2)$, where the palette is centered
at its mean. The normalized negative vector of phase t starts with
$w=(1/(\gamma_c-\alpha_i))_c$ of sum zero, $\gamma^\top w=4$,
and the sum of its linear term is $-3(1-t/3)$. The comparison matrix
uses the diagonal $I+(1-f/3)\operatorname{diag}(\gamma)z+O(z^2)$
between these vectors. This proves the formula, strictly increasing
for integers $f\ge2$. A binary letter on either side is already settled
by corridor.md. Assume $m\ge2$ in the remaining proof.

## 1. Unscaled reduction in characteristic three

Here q remains transcendental, not $1+3z$. Use Gauss 3-adic valuation
and take residues over the rational function field $k=\mathbb F_3(q)$
or its algebraic closure. Write
\[
 D_f=\operatorname{diag}(x_c B_c^f),\quad x_c=q^c,\quad
 B_c=\sum_{j\ne c}x_j,\quad N=I-\mathbf1\mathbf1^\top,\quad
 L=\mathbf1^{\perp}.
\]
In k the matrix N projects onto L. Put
\[
 A_f=ND_f N|_L,\quad s_f=D_f^{-1}\mathbf1,\quad
 \omega_f=\mathbf1^\top s_f,\quad u_f=s_f/\omega_f.
\]
Every $\omega_f$ has order $-\max(f,3)$ at q=0: the extreme
coordinates have orders $-f,-3$ and when tied the leading constants
are both one. In particular $A_f$ is invertible with inverse
\[
                  A_f^{-1}v=D_f^{-1}(v-\theta\mathbf1),
                 \qquad \theta=u_f^\top v,\quad v\in L.          \tag{1}
\]

Let $K=\mathbf1\mathbf1^\top-I$, and take right eigenbases $P_h$ for
$K D_h$ at the integral lifts before reduction. On reduction the
zero eigenvector is $s_h$, and the other three eigenvectors $p_i$
are an orthonormal basis of L, diagonalizing $-A_h$. These lifts
exist because the roots are simple. For verification the characteristic
polynomial on L is $X^3-a_hX+b_h$, where
\[
\begin{array}{ll}
 a_0=q(q-1)^2(q^2+1),& b_0=q^3(q+1)(q^2+1),\\
 a_1=q^2(q-1)^2(q+1)^2(q^2-q-1)(q^2+q-1),&
 b_1=q^4(q-1)^4(q^2+1)(q^4+q^3+q^2+q+1).
\end{array}
\]
These follow by expanding $\det(XI-KD_h)$ and dividing by X. The
cubic at 0 is Eisenstein at $q^2+1$; the cubic at 1 has one rational
root $q(q-1)^2(q^2+1)$ and the other two are quadratic conjugates
since the root differences are $\pm\sqrt{a_1}\notin k$.

For $f\ne h$ the three numbers
\[
                         c_i(f,h)=p_i^\top(u_f-u_h)              \tag{2}
\]
are all nonzero. For $h=0$ this follows by transitivity, since
$u_f-u_0$ is nonzero and in L. For $h=1$, an eigenvector at a root
$\lambda$ is proportional to $(1/(\lambda+x_c B_c))_c$, whose
entries sum to zero. A left eigenvector for the full
matrix $K D_1$ is its product by $D_1$; it annihilates $s_1$ and
on L acts by $-\lambda$ times the right eigenvector. Thus it suffices
that
\[
                  \sum_c\frac{B_c^{1-f}}{\lambda+x_c B_c}\ne0 .
\]
Check the rational root $\lambda\sim q$ and the conjugate branch
$\lambda\sim q^2$ (substitute $X=q^2Y$ in the cubic). At $f=0$
replace the numerator by $-x_c$ using the zero sum; the term at c=0
has order $-1$ and all others are bounded. At $f\ge2$ the c=0 term
of order $-f$ dominates, except for $f=2,\lambda\sim q^2$ where
the leading c=2,3 terms of order $-2$ cancel. This proves (2).

Now write the comparison matrix as
\[
                 Z=P_h^\top D_{f_1}K D_{f_2}\cdots K D_{f_m}P_t
\]
and put $M=A_{f_1}\cdots A_{f_m}$. Its three-by-three block on the
nonzero modes reduces to $(-1)^{m-1}M$ in the corresponding two
orthonormal bases. The inverse after multiplication by $3^{m-1}$
reduces to the outer product
\[
       (P_t^{-1}s_{f_m})(P_h^{-1}s_{f_1})^\top
                                  \prod_{1<j<m}\omega_{f_j},    \tag{3}
\]
since $3K^{-1}\equiv\mathbf1\mathbf1^\top$. The components of $P_h^{-1}s_f$
are $\omega_f/\omega_h$ and $\omega_f c_i(f,h)$. They are all nonzero.

Compare a rival using primes. If $Z'=D Z E$ with D,E diagonal,
(3) implies that all products $D_i E_j$ are units, so both diagonal
matrices can be taken to be units by a common compensating scalar.
For a first letter f, on the nonzero modes
\[
                \frac{D_i}{D_j}\equiv
              \frac{c_i(f,h)c_j(f',h)}{c_j(f,h)c_i(f',h)} .      \tag{4}
\]
The right end has the corresponding relation. In particular fix any
one right eigenvector p on L and consider
\[
                           Y=M^{-{\top}} p .
\]
In the left eigenbasis the vector with entries
\[
                           \frac{p_i^\top Y}{c_i(f,h)}            \tag{5}
\]
is projectively invariant: $M'^{-{\top}}=D^{-1} M^{-{\top}} E^{-1}$
in the two labeled bases after reduction. Eigenvectors on L need not
be normalized when taking (5), since the normalizations cancel.
If both endpoint letters have been recovered, (4) gives equality
of M up to scalar. Moreover (3) and the active block imply
\[
                \Big(\prod_{j=1}^m\omega_{f_j}\Big)\, M
                  =\Big(\prod_{j=1}^m\omega_{f'_j}\Big)\, M'.    \tag{6}
\]

## 2. Low letters and a stripping rule at q=0

Take p on the right to be the branch with $\lambda\sim q^2$, for
either phase. Up to scaling it reduces at q=0 to
$(0,0,1,-1)$. Indeed an eigenvector has entries
$1/(\lambda+x_cB_c^t)$ and the last two denominators have leading
coefficients $2,1$ at order two. Apply (1) from right to left.
At each step v is normalized by a scalar so its minimum coordinate
order is zero. The leading vector is always proportional to one of
\[
 D=(0,0,1,-1),\qquad F=(-1,0,1,0),\qquad H=(1,0,0,-1).
\]
In fact the leading vector of $A_f^{-1}v$ and its minimum order
before renormalizing are
\[
 \begin{array}{c|c|c}
 f&\text{leading line}&\text{order}\\\hline
 0,1&D&-2\\
 2&F&-2\\
 \ge3&H&-3 .
 \end{array}                                                     \tag{7}
\]
For $f<3$, $\theta$ starts with $v_3$; the nonzero differences
$v_2-v_3,v_0-v_3$ have opposite leading values on all three lines.
These give the entries at c=2,0 and the last entry is fixed by
coordinate sum. For $f=3$ the two dominant terms at c=0,3 give
$\theta$ starting with $(v_0+v_3)/2$; for $f>3$ it starts with
$v_0$, and the c=3 term gives order $-3$. This proves (7).
In the first row, the ratio of output coordinates 0 and 2 has order
$2-f$. Thus once M is known projectively, the left letter is
determined exactly for $0,1,2$, and is detected as at least three
otherwise. Any recovered letter can be stripped from the left and
the test repeated. Also the order of the minimum coordinate of
$M^{-{\top}}p$ with this normalization of p is
$-2m-\#\{f_j\ge3\}$.

Here is the test **before** M is recovered. Take two labels on the
left, the small branch $\lambda_s\sim q^2$ and the large branch
$\lambda_b\sim\sqrt q$ at $h=0$ or the rational root
$\lambda_b\sim q$ at $h=1$. Use the unnormalized eigenvectors above.
The ratio of entries b and s in (5) has strictly positive order for
$f<2$, and order zero for $f\ge2$. To check this for Y normalized as
above, $p_s^\top Y$ has order $-2$ on each of the lines in (7).
The leading vector of $p_b$ after multiplication by $q^{1/2}$ or q
is respectively $(0,1,1,1)$ or $(-1,-1,1,1)$. Thus $p_b^\top Y$
has higher order than $-1/2$ or $-1$ on D, and exact order $-1/2$ or
$-1$ on the other two lines. For the divisors (2), $u_f-u_h$ always
has leading line H: for $f\ge3$ use the dominant coordinates 0,3;
for $f=2$ the difference starts at q in those coordinates; and
$u_1-u_0$ starts at $q^2$ there. In the last case the normalized
coordinate 2 changes only at order at least three, since $B_2/B_3$
is one to linear order. This proves the claimed ratio test. A low
first letter is therefore determined since it cannot equal h.

## 3. A boundary invariant on the scaled chart

We next use corridor.md §2 with $q=1+3z$. This is a separate
reduction, in $\overline{\mathbb F}_3(z)$. Recall its basis: R has
a small mode $*$ and three unit modes $0,+,-$. The mode 0 is silent,
with coupling $v_0$ nonzero before reduction but zero after reduction.
The other two are active. The reduced leaf matrix in the original
coordinates is $\operatorname{diag}(1,v,u,1)$ with $u=1+z,v=1-z$;
write B for the scaled leaf matrix before reduction. On the bright
plane $(p+r,p,r,p+r)$ use coordinates p,r. The active eigenvectors
have $(p,r)=(p,\tau p)$ with $\tau=\pm\mathrm i$, $\mathrm i^2=-1$,
$p r=1$, and weights $w_\tau=1-\tau z$. Write $l=(1,1)$,
$a=(1/z,-1/z)$ for rows in these plane coordinates.

For a letter f the reduced active block and the row from 0 to active
**after dividing by $v_0$** are
\[
 Q_f=\begin{pmatrix}1&1-u^f\\1-v^f&1\end{pmatrix},
 \qquad \theta_f=a(Q_f-I)+ f l.                                \tag{8}
\]
Indeed the block is compression of the diagonal powers by N. To check
the row, write $B^f-I=(B-I)G(B)$ with $G(X)=(X^f-1)/(X-1)$.
In the row from 0 the first step to $*$ has coefficient $-1$ after
division and reduction; the 0 diagonal of $B-I$ is zero after
reduction and the other two entries cost 3 even after division.
In the diagonal term the factor from G to either active index is
divisible by $v_0$, as follows from (2) of corridor.md or by the
block inverse for negative powers. Consequently the row on a plane
vector equals minus the scalar product of $\mathbf1$ with G applied
to that vector, evaluated at the reduced leaf matrix. This gives
$((v^f-1)/z+f,(1-u^f)/z+f)$ as asserted. The same divided-difference
calculation works for negative f.

Take the Z of corridor.md (1). Its reduced active block is
$Q=Q_{f_1}\cdots Q_{f_m}$, the reduced 00 entry is one, and its
divided row from 0 to active is
\[
                      \Theta=\sum_j \theta_{f_j} Q_{f_{j+1}}
                                             \cdots Q_{f_m}.
\]
Indeed every internal R suppresses the small mode, the exterior
columns have no active corrections at this precision by corridor.md
(3), and a second crossing to 0 costs an extra $v_0$.
Define the row $H=\Theta Q^{-1}$, so recursively
\[
 H_{\varnothing}=0,\qquad
 H_{f\,{\rm tail}}=a+(f l+H_{\rm tail}-a)Q_f^{-1}.              \tag{9}
\]
For all words $H=O(1/z)$ at infinity: a zero leaves it unchanged and
the leading matrix of $Q_f$ for $f\ge1$ is invertible of degree f.

Now set $g=f-h$ for the **first** letter, so $g=-1$ or $g\ge1$.
In the normalized inverse of Z the left boundary factor is
$P_h^{-1}B^{-f}e_*$ by retaining the small term in every $R^{-1}$.
Here $P_h$ is as in corridor.md and $e_*$ is the small coordinate
vector. Its active coordinates reduce to $p L_g^\tau/w_\tau^h$ and
its 0 coordinate divided by $v_0$ reduces to $J_g$, where
\[
 L_g^\tau=(v^{-g}-1)+\tau(u^{-g}-1),\qquad
 J_g=2g-(u^{-g}-v^{-g})/z .
\]
For h=0 this is the direct active projection, and the same
divided-difference calculation as in (8) for the silent projection.
For h=1 the inverse of $P_1$ subtracts $(v_i/w_i)$ times the small
coordinate $2+u^{-f}+v^{-f}$ in each nonsmall coordinate i, also
when $i=0$ before dividing by $v_0$. Substitution of
$v_i=zp(1-\tau)$ on the two active coordinates gives the formulas.
All displayed leading factors are nonzero (for $J_g$ see below).
When forming the inverse row with terminal silent coordinate, all
paths that did not retain the small mode throughout cost 3 even
after division by $v_0$: any path starting at $*$ and ending at 0
must supply this coupling. Thus the ratios of the divided inverse
entries really have the stated reductions.

Write $H^\tau=H(1,\tau)^\top$, $K_g^\tau=J_g/L_g^\tau$. As in
(3),(4), with the silent coordinate now divided out, the left
scaling on active coordinate $\tau$ relative to 0 reduces to
$K_{g'}^\tau/K_g^\tau$. The right scalings cancel in $\Theta Q^{-1}$;
the row from 0 scales by the left factor at 0. Hence
\[
                         K_g^\tau H^\tau                         \tag{10}
\]
is invariant, separately for each $\tau$. When the first and last
letters agree in the two words, all the active scalings agree with
their own silent scalings after reduction. Since the reduced 00
entry is one, the reduced matrices Q are then **equal**, in particular
$\sum_j f_j$ agrees by the degree and leading invertibility in (8).

## 4. Recover all first letters at least two

By §2 it suffices to consider $f,f'\ge2$. At infinity
$H^\tau=(1-\tau)/z+O(z^{-f})$ by (9); $L_g^\tau$ tends to $-(1+\tau)$.
Thus the order d of $J_g$ at infinity agrees. It is zero for
$3\nmid g$. Otherwise, for $\ell=3^{\nu_3(g)}$,
\[
              d=1+g+[g\text{ even}]\,\ell .                    \tag{11}
\]
This follows by expanding $u^{-g},v^{-g}$ at infinity; their difference
starts at degree $-g$ if g is odd and at degree $-g-\ell$ if g is even.

When d=0 the first relative correction to the leading term of (10)
determines f exactly. In fact
\[
 \frac{K_g^\tau}{g/(1+\tau)}
 =1+\frac{(-1)^g+\tau}{1+\tau} z^{-g}+O(z^{-g-1}),\qquad
 H^\tau=\frac{1-\tau}{z}
       - f(1+(-1)^f\tau)z^{-f}+O(z^{-f-1}).
\]
If h=0 the first relative correction has order $f-1$ with nonzero
coefficient since $3\nmid f$. If h=1 then $g=f-1$, and combining
coefficients gives $-g$ or $-g\tau$ according as g is even or odd.
These too are nonzero. Thus the order is always $f-1$ here.

Suppose d is positive and $g<g'$ after possibly interchanging words.
Then (11) forces g even, $g\ge6$, and
\[
              b=3^{\nu_3(g'-g)}\le\ell\le g/2.                 \tag{12}
\]
Indeed $0<g'-g\le\ell$. We exclude this by returning to §1 with
the **unscaled** chart and writing $\epsilon=q-1$ there.

Decompose L into the dark line of $d_0=(1,0,0,-1)$ and the bright
plane of (8). For the h=0 basis use $(A_0-I)/\epsilon$ and for the
h=1 basis use $A_1/\epsilon$. Their reductions have dark eigenvalue
zero and on the bright coordinates the matrix
$\left(\begin{smallmatrix}0&-1\\1&0\end{smallmatrix}\right)$ or
its negative. In either case the bright eigenvectors have leading
coordinates $(p,\pm\mathrm i p)$, with nonzero sum and difference.
All these roots are simple. The dark-bright coupling in each
normalized operator has exact order two on either bright eigenvector:
up to the factor $p+r$ it is
$(1-q^3)/\epsilon$ or $\epsilon(q-q^3)$, respectively. Consequently
we can normalize the left dark eigenvector as
$p_d=d_0+O(\epsilon^2)$, and for a normalized bright eigenvector
$p_b$ the quantity $p_b^\top d_0$ has **exact** order two by the
dark-coordinate eigenvector equation. The right basis has the same
properties.

Choose p in (5) to be the right dark vector. Through any suffix,
the inverses (1) preserve $d_0+O(\epsilon)$ projectively: for zero
use $A_0\equiv I$; for a positive letter j note
\[
 B_0=q\epsilon^2,\quad B_3=\epsilon^2,\quad
 B_1=-\epsilon+O(\epsilon^2),\quad B_2=\epsilon+O(\epsilon^2).
\]
The normalized $u_j$ starts with
$(1,0,0,1)/2$, so $\theta=O(\epsilon)$, and the bright coordinates
1,2 of the normalized output are $O(\epsilon^{j+1})$.
Taking the dark component equal to $d_0$, the first f therefore gives
\[
           Y=d_0+O(\epsilon^{f+1}),\qquad
           Y'=d_0+O(\epsilon^{f'+1}).                           \tag{13}
\]

For $f<f'$ as above, the vector $u_f-u_{f'}$ has leading term a
nonzero multiple of $d_0\epsilon^b$: modulo $O(\epsilon^f)$ the two
extreme coordinates have sum one and ratio $q^{3-f}$ for $u_f$,
and similarly for $f'$. This gives exact order b by Frobenius and
(12). The bright component has order at least f. Thus
$c_d(f,h)-c_d(f',h)$ has order b, while
$c_b(f,h)-c_b(f',h)$ has order at least $b+2$. Here the subscript b
means the bright **label**, separately from the integer b in (12).
Each $c_b(f,h)$ has exact order h: for h=0 use the bright projection
of $(1,0,0,1)/2-\mathbf1$; for h=1 use the opposite nonzero leading
coefficients at order one of coordinates 1 and 2 of $u_1$.
The dark projections are integral. It follows that the difference of
$c_d/c_b$ between the two words has exact order $b-h$.

But the ratio of bright to dark entries of (5) is
\[
              (p_b^\top Y/p_d^\top Y)\,(c_d/c_b).
\]
Its first factor has exact order two and changes by
$O(\epsilon^{f+1})$ by (13). The product therefore changes at order
$2+b-h<f+1-h$, a contradiction. This proves the first letter is
fixed. Reversing the comparison gives the last letter as well.

## 5. Counting large letters and concluding

By (10) we now have the same total F of all the letters. In (6)
the determinant of $A_j$ equals $\det(D_j)\omega_j$ by the
codimension-one compression formula ($\mathbf1^\top\mathbf1=1$ in k).
The determinant of the entire left side of (6) is
\[
          q^{6m}\Big(\prod_c B_c\Big)^F
                         \Big(\prod_j\omega_{f_j}\Big)^4.
\]
Hence the products of the $\omega$'s have equal q=0 order. This
recovers $\sum_j(f_j-3)_+$, and (6) shows that the projective matrices
M differ only by a scalar of order zero. Applying (7) recovers the
number of letters at least three. If the excess is zero, each such
letter is three. If at most one such letter exists, its value is
fixed by the excess. In either case (7) determines a letter, it can
be stripped, and this process recovers the entire ordered word.
This completes the claimed inverse.
