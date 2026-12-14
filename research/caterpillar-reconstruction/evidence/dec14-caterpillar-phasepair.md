# Two changes of phase, and recovery of both ends for any number

A partial theorem for Bingham et al., arXiv:2610.31785v1,
Conjecture 6.1, using only the four-color scalar $P(q,1)$.
Use dec14-caterpillar-phasecut.md, sym.md and their dependencies.

**Theorem.** In the setting of phasecut.md §1, the result holds also
when the selected list of long stretches makes exactly **two**
changes of phase. Thus the selected phase pattern may be
$0\cdots0,1\cdots1,0\cdots0$, or with 0 and 1 interchanged. Each
of the three parts may contain arbitrarily many stretches with
arbitrary weights or length coincidences. All folded words are
unrestricted. There is no hypothesis on the rival.

For **any positive number of changes**, one recovers the actual
outer blocks together with their incident folded joins to the
next block. This identifies the two limbs up to simultaneous
exchange, not their order in the internal word. Here a block is
a maximal consecutive sublist with constant selected phase; all
folded words internal to it are included. An outer block includes
its external wing.

## 1. Irreducible blocks

Apply phasecut.md §2. For a chosen phase h use Y for its four label
variables and Z for the other phase t. Fix all the selected t
stretches in a common label j by taking the coefficient at the pure
power of $Z_j$. This coefficient, as a polynomial in the Y's, is
a nonzero scalar times the product of one polynomial for each
h-block. Each h-block factor includes all the incident folded
joins to the fixed adjacent t labels, and the actual end wing if
there is one. Each has degree D, the sum of the positive integer
weights on that block. Its four pure-power coefficients are nonzero.

Each such factor is **absolutely irreducible**. By Galois
transitivity take $j=+$, the positive label, without changing the
h labels. Indeed by duophase.md §2 the actions are independent
with each containing $A_4$; signs of normalized eigenvectors cancel
or affect only a common scalar. At $q=\exp z$ as in phasecut.md §2,
a positive exterior t-label couples to every negative h-label at
order exactly one, and to the positive at order zero. This holds
also for the actual open end. In fact for an external word
$e_1,\ldots,e_m$ read from the outside, the linear coefficient of
$\langle\mathbf1,T_{e_1}\cdots T_{e_m}\psi_{h,l}\rangle$,
for a negative l, divided by $2c_l/\sqrt3$ in the notation of
phasecut.md, is
\[
            3^m(h-3)+4\sum_{j=1}^m(h-e_j)3^{j-1}(-1)^{m-j}.
\]
This is nonzero modulo four. The calculation is the same as (2)
there with limiting outside vector $\mathbf1$; its direct projection
onto the negative vector has derivative
$-\mathrm i(1-h/3)\sqrt{C_l}$ by duoinverse.md §1.
The formula includes the empty end.

Now scale $Y_+$ by $z^{2/D}$ and divide by $z^2$. The result at
$z=0$ is a diagonal form $\sum_i a_iY_i^D$ with all $a_i\ne0$.
Indeed the pure negative monomials initially have order two and
the pure positive order zero. A mixed negative-only monomial costs
an additional switch, of order at least one since all folded
matrices are diagonal at zero in these coordinates. A monomial
containing both signs has original order at least two by counting
positive/negative switches with positive exterior states at both
ends, and its positive power costs extra. The diagonal form is
absolutely irreducible: view it as a polynomial in one variable
and apply Eisenstein at a prime divisor of the squarefree sum in
the other three variables. This proves irreducibility before
specialization too, by taking primitive homogeneous factors in an
algebraic Puiseux series extension. Their nonzero initial forms would
give a factorization in positive degrees.

## 2. Endpoint reconstruction

In a scalar comparison, unique factorization at one fixed j now
matches the h-block factors up to scalars. Apply the independent
Galois action on the t labels to this **same matching**: each paired
factor remains proportional for every j, allowing a different
scalar in each j column. Use the four pure Y powers to form the
array indexed by $(i,j)$ for each matched block. The order of its
mixed-to-diagonal cross-ratio as in (1) of phasecut.md is twice
the number of t-neighbors, since the h-block powers, end, and
internal factors cancel. Thus internal and outer blocks are
distinguished; in particular one knows the phase of each end up
to simultaneous exchange.

For an outer h-block read the corresponding limb outwards from
the nearest t-block. Let $A(Y)$ be its column of four h-coordinates
before applying the incident folded join; let M be the spectral
matrix of that join **from h to t**. Thus the factor is
$A(Y)^\top M e_j$. A pure Y-power i selects $a_i e_i$ in A, with
$a_i\ne0$. Hence the matched pure arrays give M up to diagonal
gauge. By complete.md, the join is recovered, including the empty
case. Now M agrees exactly; the proportionality scalars must be
the same for all j by the nonzero entries in every row. Since M is
invertible, $A'(Y)$ agrees with $A(Y)$ up to that scalar. Evaluate
the Y's at one to get the exact projective physical rooted vector,
which by root.md §2 identifies the whole outer word read outwards,
including its actual stretch lengths. In particular the scalar is
now one. Repeat for both ends.

## 3. Peeling from two-label restrictions

Here is an elementary lemma used below. For a single phase s write
\[
   D_\nu(U)=\operatorname{diag}(\lambda_{s,i}^{d_\nu} U_i^{w_\nu}),
       \qquad w_\nu,d_\nu>0 .
\]
Consider a product
\[
                   H(U)=D_1 J_1 D_2\cdots J_{n-1}D_n,
\]
where each J is a same-phase folded join as above. Knowledge of H
on every coordinate pair, with all other U's zero, determines its
ordered physical word; likewise for $H(U)u$ up to one overall scalar
when u is the outside wing vector (all entries nonzero). Indeed,
on a pair I the expression restricts to a two-by-two product on I
using the principal submatrices. All these submatrices are
invertible by their nonzero diagonal limits at $q=1$.

For the matrix case use the j-th column on a pair $I=\{i,j\}$,
and for the vector case use the vector itself. If $n=1$ there is
no term in component i involving a positive power of $U_j$. For
$n>1$ the least i-exponent in the i-component is $w_1<D$ with
$D=\sum w_\nu$: it is attained uniquely by giving every other
stretch label j. Divide its coefficient by the pure j-coefficient
in component j. This gives, for every ordered pair,
\[
                 (\lambda_{s,i}/\lambda_{s,j})^{d_1}
                         (J_1)_{ij}/(J_1)_{jj}.
\]
With ones on the diagonal this displays $J_1$ up to gauge, recovering
the actual folded word by complete.md. Then $d_1$ follows from the
positive/negative eigenvalue modulus ratio tending to three. Strip
the first diagonal and join separately on each pair and repeat.
A last single diagonal is recovered directly for matrices. For
vectors the final four pure coefficients recover the terminal
limb projectively, hence exactly by root.md §2. This proves the
lemma, also when comparing two vector products whose proportionality
constant is already known to be the same on all pairs.

## 4. Two changes: reduction to a symmetric transfer

Suppose now there are two switches. Orient the outer h-blocks alike
in the two words according to §2. With A and B the two columns read
outwards, M and N the corresponding joins from h to t, write the
scalar polynomial
\[
                       A(Y)^\top M H(Z) N^\top B(Y).
\]
Here H is the middle t-block as in §3, and every other displayed
factor is common to the two words. Put $Q=M(H'-H)N^\top$. Then
$A^\top Q B=0$. In particular $Q_{ii}=0$ by the pure Y coefficients.
On each Y-pair $\{i,j\}$ we have
\[
                A_i B_j Q_{ij}+A_j B_i Q_{ji}=0.                \tag{3}
\]

If every two-label restriction of $H'-H$ vanishes, the matrix
lemma of §3 proves equality. Otherwise Q is nonzero. By double
transitivity on h labels all off-diagonal entries of Q are
nonzero polynomials (a relabeling or sign of a Z coordinate also
preserves nonvanishing). Formula (3) shows that on each pair
the two nonzero vectors $(A_i,A_j)$ and $(B_i,B_j)$ are projectively
equal after separate constant component scalings. For clarity,
the ratio $Q_{ij}/Q_{ji}$ is constant in Z by (3), since the Y
and Z variables are independent.

The components of A on any coordinate pair have no common
nonconstant factor: when both variables are nonzero the restricted
diagonals and joins are invertible and the outside vector is
nonzero; when only one is nonzero its pure coefficient remains.
This works over the algebraic closure. The same holds for B.
Thus the pairwise proportionality after component scaling is by a
constant, not a rational function of Y. Comparing the pure end
coefficients $a_i,b_i$ shows, on each pair, exactly
\[
                         A_i/a_i=B_i/b_i
\]
for both indices of that pair. In particular
$Q_*=\operatorname{diag}(a)Q\operatorname{diag}(b)$
is skew-symmetric by (3).

Restrict Z to a pair $I=\{j,k\}$ on which $H'-H$ is nonzero.
Then $Q_*$ is nonzero skew of rank at most two, hence exactly two.
Its column and row spaces therefore identify the same plane:
\[
 \operatorname{span}(\operatorname{diag}(a)M_{*,I})
    =\operatorname{span}(\operatorname{diag}(b)N_{*,I}).
\]
By double transitivity this holds on every pair. Intersect the
planes through each index to get equality of each column line.
Thus M,N are diagonally gauge equivalent. By complete.md their
actual folded words are equal and $M=N$. Since every entry of M
is nonzero, $a_i/b_i$ is constant over the four labels. Now
A and B agree up to that common scalar on every coordinate pair.
By §3 their actual physical words are identical.

Finally $Q_*$ skew now says $H'-H$ is skew. Evaluating all Z's
at one yields equality of the symmetric parts of the physical
middle transfers in the bilinear form $K^{-1}$, since the spectral
basis is orthonormal. Equivalently
$Z(W)=K^{-1}T_W$ of sym.md has the same quadratic form for both
middle words. That theorem gives equality up to reversal, and
the two already identical exteriors make this a reversal of the
entire tree. This completes the proof.
