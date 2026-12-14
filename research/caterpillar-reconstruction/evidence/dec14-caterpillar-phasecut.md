# A single phase change between arbitrary clusters

Partial theorem for Bingham et al., arXiv:2610.31785v1, Conjecture 6.1.
Use the scalar $F=P(q,1)$ only. Dependencies have the prefix
dec14-caterpillar-: duobudget.md, anchor.md §2, duoinverse.md §1,
complete.md, root.md §2.

## 1. The result

In the positive-ended pendant-count word select $r\ge2$ maximal
stretches of 0's or of 1's of lengths $d_i$. Require **both** phases
to occur, and after reversing the word if necessary, all selected
0 stretches precede all selected 1 stretches. The folded words
before, after or between selected stretches may be arbitrary,
including arbitrarily high letters and arbitrary short stretches
of either phase. Let $k$ be the sum of folded-word costs as in
duobudget.md, or simply total sites plus pendant counts over all
folded words. For sufficiently large absolute $C$, suppose
\[
                           \min_i d_i>\exp(C(r+k)^2).
\]
Then the scalar distinguishes this caterpillar from **all**
caterpillars. The lengths are independent and may be equal; there
are no Diophantine or nonparallel restrictions. The argument also
identifies the number of changes of phase of the selected list
without assuming one change.

## 2. Counting changes

Use duobudget.md and anchor.md §2 to supply the rival selection and
grouped identity. Recall that $K=J-I$, $T_f=K\operatorname{diag}
(x_c B_c^f)$ where $x_c=q^c,\ B_c=\sum_{j\ne c}x_j$. Each selected
stretch, of phase $s\in\{0,1\}$ and actual length d, receives one of
the four labels i, with factor $\lambda_{s,i}^d$ of the corresponding
eigenvalue. At its adjacencies the matching label selects the
corresponding index in spectral coordinates. Write $P_s$ for the
right eigenbasis orthonormal in the bilinear form $K^{-1}$, with the
normalizations of duoinverse.md §1. A transition between two stretches
with folded word W has matrix $M=P_s^{-1}T_WP_t$. The two end factors
use the all-ones vector in this bilinear form. By anchor.md §2 all
end factors and all entries of all joins are nonzero.

Each stretch has a positive integer weight a on a common positive
kernel direction, not necessarily its actual length d. The weighted
totals over stretches of each phase agree separately. The identities
give equality of the two polynomials in $Y_i,Z_i$ obtained by
augmenting each selected phase-0 stretch in label i by $Y_i^a$ and
each selected phase-1 stretch in label i by $Z_i^a$. This uses the
separate summands of the two phases in the homogeneous kernel, so
each phase may be weighted independently on the same grouped
identity. In particular both phases occur in the rival.

Let $C_{ij}$ be the coefficient with all Y mass in i and all Z mass
in j. This uses one assignment, since all weights are positive.
Fix label + of the positive branch, and any common negative label
l indexed by its limiting eigenvector. At $q=\exp z$, write
$\operatorname{ord}$ for order at zero. We claim
\[
                 \operatorname{ord}
                \frac{C_{+l}C_{l+}}{C_{++}C_{ll}}=2b,          \tag{1}
\]
where b counts the changes in the **selected** phase sequence.
All end factors, powers and joins between like phases cancel.
It suffices that a join from phase s to a different phase t have
diagonal entries of order zero and mixed $+,l$ and $l,+$ entries of
order exactly one.

Indeed use the centered $x_c=\exp(\gamma_c z),\ \gamma_c=c-3/2$,
and divide each leaf factor by three; overall scalar units have
no effect. At zero all $T_e=K$ and the limiting bases of both phases
coincide. Thus a join of m folded letters $e_1,\ldots,e_m$ has the
asserted nonzero diagonal limits $3^m,(-1)^m$. Put
$c_l=\mathrm i\sqrt{C_l/12}$ as in duoinverse.md §1, with $C_l$
the eigenvector weight there, not the coefficient matrix. The
linear coefficient of its $+,l$ entry divided by $c_l$ is
\[
                 3^m(t-s)+4\sum_{j=1}^m
                       (s-e_j)3^{j-1}(-1)^{m-j}.                \tag{2}
\]
To see this, first replace every folded transfer by $T_s$; the
coefficient is $3^m(t-s)$ by (2) of duoinverse.md. Each first-order
correction uses $K\operatorname{diag}(\gamma)(s-e_j)/3$ between
the limiting eigenvectors. Its coefficient after division by $c_l$
is $4(s-e_j)$ because $\sum_c\gamma_c/(\gamma_c-\alpha_l)=4$.
The intervening limiting transfers give the remaining powers in
(2). The first term of (2) is odd, and the others divisible by four,
so the coefficient is nonzero. Read the word backwards for the
other mixed entry by self-adjointness. This proves (1).

## 3. Exact identification

Now $b=1$ in both words. Orient alike, and let W be the single
folded word going from phase 0 to phase 1. In these terms
\[
               C_{ij}=a_i M_{ij} b_j,\qquad
                     M=P_0^{-1}T_WP_1 ,
\]
with nonzero scalars $a_i,b_j$ from the monochrome left and right
limbs. The projective matrix comparison in complete.md (including
the empty word via corridor.md) determines W with this orientation.
Its boundary letters satisfy the required exclusions by maximality
of the selected stretches.

Use the now identical M in both words. Every $a'_i/a_i$ is the
same constant and every $b'_j/b_j$ its inverse, since $M_{ij}\ne0$
for all i,j. Let $A(Y)$ be the full row vector contributed by the
left limb in the phase-0 basis, and $B(Z)$ the full column from
the right in phase 1. The polynomial is $A(Y)M B(Z)$. The pure
monomial containing all Z mass in label j selects $b_j$ times
the j-th unit column, since the right limb begins at a selected
stretch of phase 1. Thus $A'(Y)$ agrees with $A(Y)$ up to the
same common scalar by invertibility of M. Likewise for $B'(Z)$.

At $Y_i=Z_i=1$ we therefore recover both projective ordinary rooted
vectors separately, reading the left limb backwards and the right
forwards. This follows by reversing the spectral coordinate changes
and using the common self-adjoint bilinear form on the left.
Each vector is $T_U{\bf1}$ for an actual limb U ending in a positive
letter. Projective rooted injectivity in root.md §2 recovers these
two limb words with all actual lengths. Inserting W between them
proves the result.
