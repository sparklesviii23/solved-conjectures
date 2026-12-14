# Recovering arbitrary singleton exceptions against unrestricted rivals

Partial structural theorem for Bingham et al., arXiv:2610.31785v1,
Conjecture 6.1, at the four-color scalar $F=P(q,1)$. This uses the
small-eigenvalue idea of lane 06. Dependencies below take the prefix
dec14-caterpillar-.

Write a caterpillar by its pendant counts $\ell_i$ on its nonleaf path
$0,\ldots,M$. Set $e_i=\ell_i-1$. Assume the endpoints have $e=0$ and
the r exceptional internal sites may have **arbitrary** nonzero
$e\in\{-1,1,2,\ldots\}$. Set $H=\sum e_i^2$ on this target.

**Inventory theorem.** For any fixed sufficiently large absolute $C_0$
there is a larger absolute C such that if the distances between consecutive
members of the list (left end, exceptions, right end) are greater than
$\exp(C(1+H+r^2))$, then equality of F with any caterpillar forces:

* its ends also have one leaf each;
* it has exactly the same multiset of exceptional exponents e;
* its corresponding distances all exceed $\exp(C_0(1+H+r^2))$.

This statement is not yet an order-reconstruction theorem. Its last
conclusion is intended for the grouping and inverse steps. For the
inventory alone, replace both occurrences of $1+H+r^2$ by $1+H$.

## 1. Isolate the projected product

Use dark.md §§1–2, or vmark.md §1. The charges M and $\sum e_i$ agree.
The target variance statistic $\Phi$ is at most $2H+3\sqrt H$ by the
absolute row sums and Cauchy–Schwarz. The rival has
$\sum e_i^2=O(1+H)$ by the lower bound $A/2-3\sqrt A$ on its statistic
for $A=\sum e_i^2$. This also bounds the count of exceptional sites
and the sum of their absolute exponents. Start the folding budget a
constant factor above the desired lower spacing bound, using as many
of the $O(1+H)$ multiplicative increases in dark.md §2 as needed. All
target spacings exceed the final budget by choosing C large enough.

The resulting normalized projected products agree on all branches, by
that same norm argument and the irreducibility checked in dual.md §1.
The extra positive powers of B in the folded sites cost their exponents
against the budget as before. More explicitly let
\[
  x_i=q^i,\ S=\sum x_i,\ B_i=S-x_i,\quad
  G_a=\operatorname{diag}(x_i B_i^a),\quad K=J-I,\quad T_a=K G_a.
\]
Here J is the four by four all-ones matrix. Use the ordinary letter
$T_1$ with an eigenvalue $\lambda$, $g_i=x_iB_i$,
$v_i=1/(\lambda+g_i)$, $l_i=g_i v_i$. The projection is
$v l^\top/(l^\top v)$ and $l^\top K=\lambda v^\top$.
In every ordinary long run insert this projector and divide by
$\lambda^{M+1}$; the scalar before replacement is
$\mathbf1^\top K^{-1}T_{\ell_0}\cdots T_{\ell_M}\mathbf1$.
Equivalently, after canceling the common empty-end prefactor
$(\mathbf1^\top K^{-1}v)(l^\top\mathbf1)/(l^\top v)$, the factors for
a folded word $W=T_{\ell_1}\cdots T_{\ell_m}$ are respectively
\[
  \lambda^{-m}\frac{l^\top Wv}{l^\top v},\qquad
  \lambda^{-m}\frac{\mathbf1^\top Wv}{\mathbf1^\top v}             \tag{1}
\]
for an interior and an end, the latter read from outside inwards.
These are equivalent to the mark factors of dark.md. Survivors are
ordinary letters, interiors begin and end with a nonordinary
letter, and nonempty folded ends begin with a positive letter and
end with a nonordinary one. This holds also when a zero end spacing
is folded initially. Each nonfolded spacing can be shortened by at
most two to read it as an ordinary run, without changing the projected
normalization since $T_1 v=\lambda v$.

## 2. A valuation which forces singleton words

Substitute $q=1+3z$, with z indeterminate, and divide B by 3, i.e.
replace $T_a$ by $3^{-a}T_a$ everywhere, and adjust $g,\lambda,v,l$
accordingly. This changes the products by the same overall factor
by the common charges. Work in the completion of $\mathbb Q(z)$ at
the coefficientwise 3-adic Gauss valuation; the residue field is
$\mathbb F_3(z)$. The reduced diagonal of B after division is
\[
               D=(1,1-z,1+z,1)
\]
and the reduced ordinary g is also D. The secular equation
$1-\sum g_i/(\lambda+g_i)=0$ has value $-3$ at zero and derivative
$\sum g_i^{-1}$, a unit (its reduction at $z=0$ equals one).
By simple-root lifting there is a root of valuation exactly one.
Use that root in the product identity. Then v reduces to $D^{-1}$
entrywise, l to the all-ones vector, and both $l^\top v$ and
$\mathbf1^\top v$ are units.

**Claim.** Every nonempty folded word of length m in (1) contributes
valuation exactly $1-m$.

For the interior, remove the initial K by $l^\top K=\lambda v^\top$.
For the end use $\mathbf1^\top K=3\mathbf1^\top$. These supply
valuation one before the normalization by $\lambda^m$.
For $m=1$ the remaining reduction is a sum of four powers of D
with equal exponent, nonzero by setting $z=0$. For $m\ge2$ the
remaining reduction has form
\[
  \mathbf1^\top D^{a_1}K D^{a_2}\cdots K D^{a_m}\mathbf1
\]
with diagonal powers understood. The last exponent is $\ell_m-1$;
the first is $\ell_1-1$ for interiors and $\ell_1$ for ends.
Both are nonzero, possibly $-1$, and the internal exponents are
the original letters. This scalar is nonzero, as follows.

Numbering coordinates $0,1,2,3$, the vector $K D^{a_m}\mathbf1$ has
entries 1 and 2 equal to
$((1+z)^{a_m}-1,(1-z)^{a_m}-1)$; entries 0 and 3 both equal the
sum of those two. The pair begins with a nonzero multiple of
$(1,-1)z^{3^{v_3(a_m)}}$ by the Frobenius identity, also for exponent
$-1$. As in root.md §2 each further $K D^a$ preserves the invariant
and acts on the pair by
\[
 \begin{pmatrix}-1&(1+z)^a-1\\(1-z)^a-1&-1\end{pmatrix}.
\]
Its constant term is $-I$, so the leading pair is unchanged up to
sign. The final row on this pair is
$((1-z)^{a_1}-1,(1+z)^{a_1}-1)$, with leading coefficient a
nonzero multiple of $(-1,1)$. The dot product has nonzero leading
term since $2\ne0$. This proves the claim.

All target factors have valuation zero. All rival factors have
nonpositive valuation, so every nonempty rival factor has length one.
Return to the original palette. At the conjugate root
$\lambda\sim-3q^3/2$ as $q\to0$ every interior singleton is of order
zero whereas any nonordinary singleton at an end is of positive order
(see dark.md §3); there are no possible poles now. Thus both rival
ends are unmarked. No marked end or nontrivial gap could have been
folded, since any such fold would have given a nonordinary end word
or a folded interior containing at least two marks.

## 3. Recovering arbitrary multiplicities

The interior singleton factor at exponent $e\ne0$ now reads
\[
        H_e=\sum_i w_i B_i^e,\qquad
 w_i=\frac{g_i}{(\lambda+g_i)^2}\bigg/
                 \sum_j\frac{g_j}{(\lambda+g_j)^2}.
\]
On the positive branch $\lambda\sim q$ one has
$w_0,w_1\sim1/2,\ w_2=O(q),w_3=O(q^2)$. Hence $H_{-1}\sim1/(2q)$
and $H_e\sim1/2$ for every positive e. Equality of order and leading
coefficient gives the number of bare sites and the number of positive
exponents separately. Cancel the bare factors; the total of the
positive exponents agrees as well.

Here is a triangular two-branch argument for recovering all positive
counts without any bound on e. Suppose for $k\ge1$ that counts below k
and power sums of orders $0,\ldots,k-1$ agree. On the positive branch
divide $H_e$ by $w_1 B_1^e$ and take the formal logarithm at $q=0$.
Ignoring the color-zero term first gives
\[
 \log\left(1+\sum_{i=2,3}(w_i/w_1)(B_i/B_1)^e\right).
\]
Its coefficient of $q^k$ is a polynomial in e of degree at most $k-1$,
since each prefactor starts at positive order and each ratio of B's
has constant term one. The color-zero term inside the log begins with
$q^e$ with coefficient one. Thus at order k all terms agree in the
aggregate except possibly the count at e=k, which must therefore agree.

Next take $\lambda\sim-2q^2$. Here
$w_2\sim1,\ w_0\sim q,\ w_1\sim q,\ w_3\sim q/4$ by substitution.
Divide by $w_2 B_2^e$ instead. At order $k+1$ of the formal log the
color-zero contribution is fixed since it starts at order $e+1$.
Ignoring that contribution yields a polynomial in e of degree at most
k and leading coefficient $(-1)^k/k!$: only the linear term in
$(w_1/w_2)(B_1/B_2)^e$ attains it since $B_1/B_2=1-q+O(q^2)$
and $B_3/B_2=1+O(q^2)$. Both divisions preserve product equality
because the counts and exponent sums are fixed. Therefore the kth
power sums agree, completing the induction. This proves the full
inventory assertion.

For application of duophase.md §4 the coefficients multiplying the
eigenvalue powers have degree $O(r+H+1)$, the number of terms at most
$2\cdot4^{r+1}$. The linear equations have entries bounded by 1 and
right sides at most $\exp(O(r+\log(2+H)))$ by the same Wronskian
argument, so Cramer's rule costs at most $\exp(O(1+r^2+H))$. Thus
the first spacing bound of the theorem suffices for the grouped
identity without any cap on the individual exponents. The same
estimate applies if the additional two-mode triple groupings of
duotriple.md §1 are imposed.
