# Diagonal probes distinguish every word up to reversal

A transfer theorem for Bingham et al., arXiv:2610.31785v1,
Conjecture 6.1. The required input is a **symmetric matrix**, not
just the one scalar evaluation supplied by the conjecture.

**Theorem.** Let $W=f_1\ldots f_m$ be a nonempty word of nonnegative
integers, with no restrictions on endpoints or multiplicities. Put
$K=J-I$, where J is the $4\times4$ all-ones matrix, and set
\[
 x_c=q^c,\quad B_c=\sum_{i\ne c}q^i,\quad
 D_f=\operatorname{diag}(x_c B_c^f)_{0\le c\le3},\qquad
 Z(W)=D_{f_1}K D_{f_2}K\cdots K D_{f_m}.
\]
The quadratic form $v^\top Z(W)v$, or equivalently
$Z(W)+Z(W)^\top$, determines W up to reversal. This holds even
when the form is specified only up to common nonzero scalar.

## 1. Reduction and the two endpoints

Substitute $q=1+3z$. In all matrices for the rest of the proof
divide each leaf factor B by three. Thus $D_f$ will now mean
$\operatorname{diag}(x_c(B_c/3)^f)$, also for negative integer f.
This only changes the forms by nonzero scalars. Work in the 3-adic
valuation ring of rational functions in z (Gauss valuation), with
residue field $\mathbb F_3(z)$. The diagonal matrices are units with
reductions $E_f=\operatorname{diag}(1,(1-z)^f,(1+z)^f,1)$.
Write $s_e=D_e^{-1}{\bf1}$.

For $m\ge2$, the reduction of $s_e^\top Z(W)s_e$ vanishes
**exactly** when $e=f_1$ or $e=f_m$. More generally, a product
\[
       {\bf1}^\top E_a K E_{h_1}\cdots K E_{h_j} K E_b{\bf1}
\]
is nonzero precisely for $ab\ne0$, allowing any integral exponents
and also j zero. Indeed an endpoint exponent zero gives zero since
$K{\bf1}=3{\bf1}$. Otherwise the vector $K E_b{\bf1}$ has
coordinate sum zero, and its first nonzero z-coefficient is a
nonzero multiple of $(0,1,-1,0)^\top$: use Frobenius at exponent
$3^{\nu_3(b)}$ in $(1\pm z)^b$, valid for negative b too.
Each intermediate $K E_h$ preserves these properties since
$E_h(0)=I$ and K acts by $-1$ on sum-zero vectors. At the left
subtract $\mathbf1^\top$ from $\mathbf1^\top E_a$. Its first nonzero
coefficient is a nonzero multiple of the same contrast, whose
squared norm is two. This proves the claim.

For $m=1$ no e gives zero: the constant term at $z=0$ is four.
For every word the form is thus integral with at least one unit
value. Consequently two proportional forms after normalization have
unit proportionality factor. The tests identify a singleton versus
a longer word, and in the latter case the unordered pair of
endpoint letters. Comparing singletons, the ratio of color-1
and color-0 coefficients identifies the letter since $B_1/B_0$
is nonconstant.

## 2. Removing ties and forcing the first differing site

If the endpoints coincide, say both f, the invertible congruence
$D_f K$ strips them both. When $m=2$ the inner matrix is $K^{-1}$;
otherwise it is the Z matrix of the remaining word. These
alternatives cannot compare projectively: for real $q>0$ the
symmetric part of an actual Z has nonnegative entries and is not
zero, whereas $K^{-1}=J/3-I$ has both positive and negative entries.
Choose q avoiding any poles or zeroes of the scalar. Iterate.

Now let the endpoints be distinct, and orient both words with
the same first letter f and last letter g. Suppose the first
disagreement is after p common letters $f_1,\ldots,f_p$, $p\ge1$.
Write $P=D_{f_1}K\cdots D_{f_p}K$. Suppose both words continue with
respective next letters a and b, different. Test the forms at
\[
                         v=3^p(P^\top)^{-1}s_a .
\]
It is integral and reduces to a nonzero multiple of $E_{-f}{\bf1}$:
each $3K^{-1}$ reduces to J, and the sums of entries of
$E_{-h}{\bf1}$ are units since their constant terms are four.
Exactly $v^\top P=3^p s_a^\top$.

If both words have further letters after a and b, divide their
compared values by $3^p$. The a-side now vanishes on reduction
because $s_a^\top D_a K=3{\bf1}^\top$, whereas the b-side has
nonzero reduction by §1 with exponents $b-a$ and $g-f$. This is
impossible. If one word ends at the mismatch, orient the comparison
so that **b ends it** and a continues (both cannot end at unequal
next letters). The b-side after division then reduces to a nonzero
multiple of $\mathbf1^\top E_{b-a-f}{\bf1}$, nonzero at $z=0$,
again impossible.

Finally suppose one word of length p is a strict prefix of the
other. Its Z matrix is $P K^{-1}$. Use the same test with $a=0$
in the definition of v, dividing the values this time by $3^{p-1}$.
The longer product reduces to zero and the shorter to
$\mathbf1^\top J\bar v\ne0$, since both sums are units. This final
contradiction proves the theorem.
