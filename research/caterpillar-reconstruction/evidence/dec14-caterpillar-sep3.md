# The 013 gauge and corridors with isolated positive letters

A further inverse for Bingham et al., arXiv:2610.31785v1,
Conjecture 6.1. Use the naming prefix dec14-caterpillar- for the other
notes. The full polynomial including the color-count variable is used.
This result is not a claim for arbitrary scalar comparisons.

**Theorem.** In rays.md §6, replace the one binary interior by a
single interior with **no two adjacent positive letters**. The positive
letters may have arbitrary values, including unbounded values, and
the intervening zero runs may have arbitrary positive lengths. This
condition is on the target only. Both exterior wings and every other
joining word remain unrestricted. The long-run bounds and pairwise
nonparallel requirement of rays.md remain in force.

More precisely, for such an interior, a nonnegative word is determined
by its four-color and 013 spectral matrices up to independent row and
column scalings. We first justify that these two gauges really are
supplied in the application, then prove the assertion concerning
corridors. Depend on duobudget.md, duotriple.md §1, rays.md §§1–6,
gauge.md, inventory.md and dif.md. The stronger congruence in adic.md
is **not** needed here.

## 1. The three-color comparisons are available

Use the simultaneous grouping construction of duotriple.md §1. The
number and size of all folded words here are $O(R)$ on both sides by
duobudget.md, with $R=r+k$ as in rays.md. Accordingly use R instead
of r in the estimates of duotriple.md. The extra linear equations for
the three palettes still have bounded entries and right sides
$\exp(O(R))$, so rays.md §2 still gives pairwise nonparallel target
rays. The four-color extraction and identification of the individual
rays and adjacency path in rays.md §§2–4 work without change, before
any assumption about a particular join. The directions are common
to the three-color comparisons. Orient both paths alike.

The proof of duotriple.md §1 gives a little more than its two-label
formulation. On any fixed three-palette the grouped identity is valid
separately for every prescribed mass list **except possibly when the
three masses are equal in each phase**. Indeed any minimal dependence
crossing to a different palette gives equality of the three masses in
each phase, by the separate $S_3$ actions used there. The identity for
013 in particular is separated from the other triples in the sum.

Use the exposing functionals of rays.md §4 with three labels, tying
distinct unordered pairs on any two adjacent rays and using unique
maxima on all other rays. The same genericity proof works: on a third
ray in the span no tie is forced because the tied pairs are different.
No maximizing assignment can have all three masses equal in each
phase. Its objective strictly exceeds the average of the objectives
of the three constant-label assignments, since each ray has some
strictly losing label. Balanced masses would give exactly that average.
The four combinations of labels on the two rays have distinct lists,
and no other assignment has one of these lists: it too would maximize.
Consequently every two-by-two cross-ratio on distinct unordered pairs
of labels is recovered on 013; those using the same unordered pair are
recovered by inserting the third label and multiplying. Provided
the coefficients are nonzero, this gives precisely independent row
and column scalings on the join. Nonzero entries for 013 are proved
in §3 below. Once this one intervening word has been recovered,
rays.md §6 propagates from it using only four-color data.

## 2. The inverse at minus one

Use colors $0,1,3$, $X=\operatorname{diag}(1,q,q^3)$,
$K=\mathbf1\mathbf1^\top-I$, $A=KX$, and
$B=(\operatorname{tr}X)I-X$. Set $T_f=A B^f$ and
$T_W=\prod T_f$ in word order. At $\eta=q+1=0$,
\[
  B=(q+q^3)\operatorname{diag}(1,\tau H,H),\quad
  H=(1+q)/(q+q^3),\quad \tau=1-q+q^2,\quad \tau(-1)=3 .
\]
Matrices displayed with q as a variable are taken before setting
$\eta=0$. In particular H has a simple zero. At $\eta=0$, A acts by
1 on $(0,1,-1)$ and by
\[
                   J=\begin{pmatrix}0&-2\\1&-1\end{pmatrix}
\]
on coordinates $(p,c,c)$. Put $(P_l,Q_l)^\top=J^l(1,0)^\top$.
Then $Q_l$ is odd and $P_l$ is even for $l\ge1$,
$P_l\ne0$ for $l\ge2$, and
\[
                   P_l^2-P_l Q_l+2Q_l^2=2^l,\quad
                   \gcd(P_l,Q_l)=1.                            \tag{1}
\]
These follow immediately by induction and the norm identity.

For a row vector y use the two projected coordinates y1 and y3.
Write $R=(y_1+y_3)/(y_1-y_3)$, $w=-y_1/y_3=(1+R)/(1-R)$.
If the zeroth coordinate is zero, right multiplication by $A^{-l}$
sends the projected R to $c_l R$, where
\[
                  c_l=(J^{-l})_{22}=P_l/2^l
                 \qquad\text{(indices 1,2 on J).}
\]
The difference coordinate is unchanged; the new zeroth coordinate
will be discarded at the next positive letter. Here $c_1=0$,
$0<|c_l|\le1/2$ for $l\ge2$, by (1) and the recurrence
$c_{l+2}=-(c_{l+1}+c_l)/2$.

For phase $t=0$ on the right take the eigenrow $\rho$ of $T_t$
on the simple branch tending to eigenvalue 1, normalized to
$(0,1,-1)$ at the limit. For $t=1$ take the eigenrow tending to
$(1,2,-2)$ as derived in §4. To evaluate $\rho T_W^{-1}$, starting
at the right, pass first through the trailing zeroes, say k. The
limiting R on $\rho A^{-k}$ is zero for $t=0$ and
$(J^{-k})_{12}/4$ for $t=1$, of absolute value at most $1/4$ by
the same recurrence with initial values 0,1 in the numerator. In
particular the difference is nonzero. Each positive f next contributes
$B^{-f}$ before the following inverse A steps. Remove the harmless
scalar by multiplying $B^{-f}$ by $(1+q)^f$. Its limit is exactly
$\operatorname{diag}(0,3^{-f},1)$. Thus
\[
     1/3\le w_{\rm in}\le3,\qquad
     w_{\rm out}=3^{-f}w_{\rm in}\in
                    [3^{-f-1},3^{1-f}].                       \tag{2}
\]
In fact the inequalities on the input are strict, since the
preceding output has $|R|<1$. Between two positive letters at distance
l, the inverse $A^{-l}$ gives the above contraction by $c_l$.
These formulas prove by induction that the normalized limiting row
is nonzero throughout, and that each step is invertible on its
projective direction when $l\ge2$ (for the projection just retain R).
They apply even when some distances equal one, though such a step
then collapses the incoming R.

## 3. No vanished three-color coefficients

On 013 the two cubics of the phases have joint group
$S_3\times S_3$ by duotriple.md §1. A nonzero end vector therefore
has all eigencomponents nonzero by transitivity; these vectors are
nonzero by invertibility over the function field. The same argument
applies to all entries at a join between unlike phases. For equal
phases, the diagonal entries are nonzero by the positive-positive
entry at $q=1$ and transitivity. At that specialization the transfer
is a nonzero scalar times $K^m$ with a simple nonzero positive branch.
The off-diagonal entries are one orbit; simultaneous vanishing would
make $T_W$ commute with its neighboring $T_h$.

For $h=0$, the join starts and ends positive, so commutation would
leave the eigenrow $\rho$ of §2 projectively fixed. Just after the
leftmost $B^{-f}$ the row would be proportional to $\rho A$ at the
limit, requiring $w=1$ contrary to (2) with strict inputs. For $h=1$
and a positive letter somewhere, if there are j initial zeroes then
the row just after the leftmost $B^{-f}$ would have to be proportional
to $(1,2,-2) A^{j+1}$. For $j\ge1$ its zeroth component is
$P_{j+1}\ne0$, impossible. For $j=0$ its projected value is
$w=1/3$, impossible by (2) since $f\ge2$ by the neighboring-phase
condition. Finally, an all-zero nonempty join at $h=1$ cannot commute:
$(1,2,-2)$ has a nonzero even part as well as an anti-part, whereas
the two eigenvalues on the even part have modulus $\sqrt2$, different
from the anti-eigenvalue 1, also after any positive power. This
proves the nonvanishing used in §1.

## 4. Endpoint observations, including the dark cancellation

For a word with positive letters $f_1,\ldots,f_s$, at positions with
successive distances $l_i$, write
\[
       Y(W)=K^{-1}T_W
          =(A^j)^\top X B^{f_1} A^{l_1} B^{f_2}\cdots
                                  A^{l_{s-1}} B^{f_s} A^k ,     \tag{3}
\]
where j,k count leading and trailing zeroes.
This follows from $A^\top X=XA$. The spectral comparison uses
$Z=P_h^\top Y(W)P_t$, with $P_h,P_t$ right eigenbases.
For any phase take weights $d_c=q^c B_c^h$. The secular eigenrows
have entries $d_c/(\lambda+d_c)$ and right eigenvectors may be
scaled versions of $1/(\lambda+d_c)$. The characteristic polynomial
is $\lambda^3-e_2(d)\lambda-2e_3(d)$.

Suppose for now that the positive letters are isolated and that
there are at least two distinct letters at least nine. We assign an
order $\alpha_i$ at the left to each label. We also describe the
nonzero leading coefficient on its first surviving central-color
projection (color 0). The same rules apply at the right.

* For $h=1$ the roots consist of two fast branches with
  $\lambda\sim\pm\sqrt{8\eta}$ and a slow one with
  $\lambda\sim3\eta/2$. This follows from
  $d_0\sim-2,d_1\sim-3\eta,d_3\sim-\eta$.
  The slow eigenrow has limit $(1,2,-2)$ as used in §2. Normalize
  right eigenvectors by $\lambda/(\lambda+d_c)$. They tend to
  $(0,1,1)$ and $(0,-1,3)$ respectively. If $j\ge1$ their zeroth
  components after $A^j$ all tend to $P_{j+1}\ne0$, so
  $\alpha_i=0$. If $j=0$ the first letter is at least two. The
  zeroth components have orders $\alpha_i=1/2$ (fast), 1 (slow),
  with nonzero leading coefficients. After multiplication by
  $X B^{f_1}$ and division by $\eta^{\alpha_i}$ the other two
  coordinates vanish to order at least one in every case.
* For $h=0$, $j=0$. The two branches tending to roots of
  $\lambda^2+\lambda+2$ have nonzero zeroth coordinates in a
  regular normalization; assign $\alpha_i=0$. The third branch,
  called dark here, tends to 1. Normalize its right eigenvector p
  by $p_c=(\lambda+q)/(\lambda+q^c)$. Its limit is $(0,1,-1)$
  and $p_0\sim-\eta/2$. Hence it has order $\alpha_i=1$ at any
  first letter $f_1\ge2$.
* For this dark branch only, initial letters equal to one require
  a short check. Denote $e_0=(1,0,0)^\top$. After any number of
  initial cancellations, consider the row
  \[
              r=p^\top X (B A^{l_1})\cdots(B A^{l_d}).
  \]
  The possibilities for d are 0,1,2. If $f_{d+1}\ge2$, the
  surviving zeroth term has exact order $d+1$ with both other
  terms of higher order after $B^{f_{d+1}}$. If $f_{d+1}=1$,
  a further cancellation requires that the coefficient of
  $\eta^{d+1}$ in $r B A^{l_{d+1}}e_0$ vanish. In each row of
  the following table, write $P=P_{l_{d+1}}$, $Q=Q_{l_{d+1}}$.
  Prior cancellations fix the earlier distances.
  \[
  \begin{array}{c|c|c|c}
   d&\text{prior distances}&[\eta^{d+1}]\,r_0&
                      [\eta^{d+1}]\,r B A^{l_{d+1}}e_0\\\hline
   0&-&-1/2&P-2Q\\
   1&2&-5&10P+4Q\\
   2&2,6&-297&594P+252Q
  \end{array}
  \]
  In each case the other coordinates of r are $O(\eta^d)$.
  For verification substitute $\lambda=1-2\eta+3\eta^2/4+
  9\eta^4/64+O(\eta^5)$ into p and multiply the displayed
  matrices; the accompanying script checks the table. By (1)
  the required ratios $2,-2/5,-14/33$ have primitive squared
  norms $4,64,2836$. Thus the first two cancellations require
  distances 2 and 6 respectively (and these attain them);
  the third is impossible. Take $\alpha_i=d+1$ at the first
  surviving step, at most three.

For the last case if the step with $f_{d+1}=1$ survives, it is the
next positive site's color-0 projection that realizes the nonzero
coefficient in the table. Before taking that projection all three
entries of $r B$ have order at least $d+1$; after taking it the
noncentral entries vanish to at least one order higher. There is
a next positive in these uses of the table because of the two large
letters. This proves the assigned orders, with nonzero constants
depending only on the endpoint data up to and including the first
subsequent positive after the last tested 1. No large letter's
precise value beyond it being at least two is needed here if one
first divides every $B^f$ by its scalar factor $(q+q^3)^f$.

## 5. Recovering isolation and the physical gauge

By the four-color results gauge.md, inventory.md and dif.md we know
the inventory and can assume for contradiction that there is a
first disagreement $a<b$ with $a\ge9,\ b-a\ge3$ after the common
prefix. The same applies from the other end (possibly interchanging
the words). Hence both words have at least two different letters
at least nine. All the endpoint tests just described, including
leading zeroes, any required distances and tests $f=1$ versus
$f\ge2$, are identical on the rival, independent of its interior:
they do not reach beyond the first large letter from the relevant end.
The tests at the two ends can be made on disjoint portions because
there are at least two large letters. Denote the right orders by
$\alpha'_j$ (the prime here denotes the right endpoint, not a rival).

Divide by the same nonzero common leaf scalar $(q+q^3)^{\sum f}$.
On the target, independently for every i,j, we have
\[
        Z_{ij}=\eta^{\alpha_i+\alpha'_j}
                      (u_i v_j c+\text{higher orders}),        \tag{4}
\]
with $u_i,v_j,c$ nonzero. Indeed after the endpoint restrictions
the leading terms transmit by color 0 across each positive, and
the factors $P_l$ for $l\ge2$ are nonzero. To see the factorization
even with differing endpoint tests, stop each side at the first
positive at least nine from that end. Up to that point every
surviving endpoint coefficient is nonzero, with the corresponding
orders; at those two sites only the zeroth components survive.
Everything between contributes the same nonzero scalar c.
The normalized endpoint coefficients $u_i,v_j$ coincide on the
two candidates, since the endpoint portions are identical up to
possible values of these large letters. For a rival without isolated
positives the orders in (4) are still lower bounds, but if there is
any distance one in the middle then the leading coefficients vanish,
since $P_1=0$. All powers here can be taken in the parameter
$\eta^{1/2}$.

For the diagonal comparison $\widetilde Z=C Z D$, the determinant
ratio is one: the length and total pendant mass are fixed. Every
product $C_iD_j$ has nonnegative order by (4) and the lower bounds.
Their product has order zero by the determinant identity, so every
order is zero. Therefore a rival distance one is impossible.
Moreover $\widetilde Z$ has (4) with the same endpoint factors and
possibly another middle scalar. The relative ratio of any two
$C_i$ tends to one, and in fact is $1+O(\eta)$, including when $h=1$.
For the latter precision use the exact endpoint expressions up to
relative order strictly less than one: any half-order term arises
only in the fixed eigenvectors, while noncentral coordinates at the
first large sites, or at an ordinary positive in the middle, have
relative order at least one. Hence the two endpoint expansions to
this precision are the same on both words.

Thus the physical left gauge $P_h C P_h^{-1}$, divided by any
$C_i$, tends to identity. For $h=0$ the basis is regular and
invertible. For $h=1$ its inverse is $O(\eta^{-1/2})$: subtract the
two fast columns and divide their difference by $\sqrt\eta$ to
obtain a regular invertible basis (the new column has nonzero zeroth
component while the other two limiting columns on the remaining
coordinates are independent). The stated physical gauge is indeed
the one in the transfer $T_W$: self-adjointness of $T_h$ for
$K^{-1}$ makes $P_h^\top K^{-1}$ equal to $P_h^{-1}$ times
diagonal row factors, which commute with C.

## 6. The contradiction

Take the terminal eigenrow of §2, so the right gauge contributes
only a scalar to the inverse-row comparison. By §5 the projective
limits of $\rho T_W^{-1}$ agree. These limits are nonzero after
the scalar normalizations in §2. Cancel the common leading $A$ powers
and positive letters projectively in the limiting calculation.
This is legitimate through each known positive and each known
zero gap because $c_l\ne0$ for $l\ge2$; the leading $A^{-(j+1)}$
itself is invertible. At the first discrepancy the two outgoing
values in (2) must therefore be equal. Their possible intervals
are disjoint since $b-a\ge3$. This is the desired contradiction,
proving the gauge inverse and the stated application.
