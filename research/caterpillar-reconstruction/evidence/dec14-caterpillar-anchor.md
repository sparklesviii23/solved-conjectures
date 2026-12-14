# An isolated direct change determines two completely arbitrary wings

Partial theorem on Bingham et al., arXiv:2610.31785v1, Conjecture 6.1. Uses just the four-color scalar at \(t=1\). Dependencies: duophase.md §§2–4, duoends.md §1, duobudget.md and root.md §2. This result is independent of the angular inverse for neutral markers.

## 1. Statement

Write any caterpillar by its pendant counts along the nonleaf spine, with positive end letters and arbitrary nonnegative internal letters. Select \(r\ge2\) maximal runs of either 0 or 1, in both phases. For the intervening and end words let k denote the total size \(m+L\) of **nonneutral** words as in duobudget.md (one can use all folded words instead). Put \(R=r+k\). Select one adjacent **direct change** among these runs, i.e. after reversal if necessary
\[
                     U\;0^a\,1^b\;V,
\]
where the two displayed runs are maximal, both selected, and U and V are completely arbitrary. There is a sufficiently large absolute constant C with the following property.

* All selected lengths are greater than \(\exp(CR^2)\).
* Within **each phase separately**, for the selected lengths \(d_j\) of that phase, every integral combination with
\[
             \max_j |m_j|\le\exp(CR\log(2R)),\qquad
             \left|\sum_j m_j d_j\right|\le\exp(CR\log(2R))
\]
has zero coefficient at the displayed run of that phase.

Then the scalar distinguishes this caterpillar among **all** caterpillars. No separation or binary restriction is imposed on the rival. There is no requirement on the ratio of a and b; the other selected lengths may satisfy arbitrary relations among themselves.

In particular for just the two displayed runs the arithmetic condition is redundant after increasing the absolute constant. This distinguishes the word with any two finite wings U,V, including arbitrary intervening clusters, once a and b are independently large enough relative to their total complexity. Another sufficient case is that each displayed run dominates the sum of the other selected lengths in its own phase by a factor \(\exp(2CR\log(2R))\). The proof gives an alternative with no prescribed arithmetic test but a linear-algebraic condition on the grouping: each marked direction must be outside the span of the other directions in the same phase.

## 2. Vector grouping and the exposed directions

By duobudget.md the rival has \(O(R)\) surviving maximal 0/1 runs and total folded complexity \(O(R)\), with all lengths sufficient for duophase §4. Use the linear system there, with the bounded corrections of duobudget.md. Recall that:

1. All constraints are within one phase, expressing comparisons of exponent totals at a fixed mode within a minimal dependence, or the common phase total with its folded-word correction. Every matrix entry has absolute value at most one. Right sides have absolute value at most \(\exp(O(R))\).
2. The homogeneous kernel has a strictly positive integral vector by the Cramer and cone argument. Terms with the same mass list on **every vector in the kernel** can be grouped together: each minimal dependence has identical such mass lists.
3. Any choice of one mode on each surviving run has a nonzero amplitude. For an end this follows by transitivity of the four roots from the positive projection; for a join between different phases use independent transitivity, both by duophase §2. For a same-phase join its diagonal entries are similarly nonzero. If an off-diagonal entry vanished, double transitivity would make all off-diagonal entries vanish. Its folded transfer \(T_W\) would commute with \(T_s\) of the neighboring phase. But \(T_e=A B^e\) in the notation of root.md. Apply the commutator equality to \(T_1{\bf1}\); both words end in B. Projective rooted injectivity (root.md §2) gives the word equality \(sW=Ws\), so W consists only of s, contrary to maximality. The folded join matrices, in their left and right orthonormal bases, are invertible because each \(T_e\) is.

Take the dual space of the rational homogeneous kernel; each length coordinate gives a vector v in this dual by evaluation, with the two phase spaces separate. All v lie in a common open half-space by positivity. Neither marked v is in the span of the other **target** vectors of its own phase. Otherwise there is a linear combination of system rows vanishing on the rival columns and nonzero on the marked column. Choose independent columns spanning the rival columns and append the marked column. A nonsingular square minor of these columns and its cofactors produce such a row combination with integral coefficients bounded by \(\exp(O(R\log(2R)))\), since there are \(O(R)\) columns and entries have size at most one. Its target coefficients and right side have this same bound, contradicting the hypothesis with C large enough. If there are no rival columns, just take one nonzero marked-column entry.

The target and rival generate the same zonotope
\[
                          \sum_v [0,v] .
\]
Indeed consider the grouped identity using only two fixed modes. The convex hull of first-mode masses with nonzero coefficient is this zonotope: maximizing any generic functional assigns every vector uniquely to one of the modes according to the sign of that functional on it; the resulting coefficient cannot cancel by item 3. The allowed two-mode restriction is legitimate because the positive direction detects unused modes. Equality of masses gives equality of these convex hulls.

The unoriented generator lines and the total vector along each such line are thus identical. For example a generic functional perpendicular to one generator line maximizes exactly on an edge parallel to that line, of length given by the sum of parallel generators. No other generator can be perpendicular for a generic choice on that hyperplane. All parallel generators point the same way by the positive direction; the one-dimensional case is immediate.

In particular each marked target direction, unique on its own line, corresponds to a nonempty family of parallel rival vectors totaling that direction. Every other vector on either word lies in the common complementary span of the unmarked target vectors. Choose rational functionals on the dual extracting the two marked directions separately and vanishing on this span. After clearing denominators each gives positive integer weights on its associated family, zero elsewhere. A third functional, obtained by removing the two marked components of a strictly positive direction, gives positive integral weights on all other runs and zero on the two marked families. These three groupings may be used simultaneously by item 2.

## 3. A pure-power obstruction to extra occurrences

Introduce four indeterminates \(Y_i\) for the first marked family and four \(Z_i\) for the second. For a run of marked weight t in mode i multiply its amplitude by \(Y_i^t\) or \(Z_i^t\) as appropriate; use the third set of weights to fix all other runs to one prescribed mode. We have equality of these polynomials over an algebraic extension of \(\mathbb Q(q)\), with true lengths still in the eigenvalue powers. We may also fix either marked family to a prescribed mode, by taking the coefficient with its entire weight in that mode.

Fix all runs except the first family. The target polynomial has the form
\[
                     \sum_{i=1}^4 c_i Y_i^m,\qquad c_i\ne0,
\]
where m is the total marked weight. This is irreducible even over the algebraic closure: view it as a polynomial in the first variable, and apply Eisenstein at any prime factor of the remaining sum, which is squarefree by the gcd of its partial derivatives. But on the rival, any intervening run with fixed mode between two first-family runs separates independent factors. Each factor is a nonzero homogeneous polynomial of positive degree, since its single-mode extreme terms are nonzero. Thus all first-family occurrences form a consecutive block of surviving runs, with possible folded words inside. Similarly the second family forms a consecutive block.

Taking each family monochrome, in modes i and j, gives a matrix of coefficients
\[
                            a_i H_{ij} b_j
\]
on the target, with nonzero factors and H the change of orthonormal eigenbases from phase 0 to phase 1. It has rank four. Nonadjacent rival blocks among the surviving runs would give rank one, since the intervening modes are fixed. Thus the blocks are adjacent. Reverse the rival so that the 0 block comes first.

In fact neither block has more than one surviving run. Fix the second block monochrome j and vary j. The first block on the rival gives a row vector
\[
 R(Y)=u^\top D_1(Y)W_1D_2(Y)\cdots W_{m'-1}D_{m'}(Y),
 \qquad D_\nu(Y)_{ii}=\lambda_{0,i}^{d_\nu}Y_i^{t_\nu},
\]
with positive \(t_\nu\) summing to m. All unmarked modes remain fixed. The four scalar outcomes multiply this row on the right by an invertible matrix (the join to the second block times a nonsingular diagonal of the remaining amplitudes). On the target each such outcome is a linear combination of the four pure powers \(Y_i^m\). Therefore each component of \(R(Y)\) involves only these powers. The last diagonal forces component i to be a nonzero scalar times \(Y_i^m\), since it is divisible by \(Y_i^{t_{m'}}\); nonvanishing follows from invertibility and from all components of u being nonzero.

If \(m'>1\), undo the last diagonal and the preceding \(W_{m'-1}\). Before this join each component i must still be divisible by a positive power of \(Y_i\). But the four pure powers of degree \(m-t_{m'}>0\) have nonzero coefficients before multiplying by the inverse join. This would require that inverse to be diagonal, contrary to item 3. The second block is handled by the reverse argument. Thus each marked run has a single counterpart.

## 4. Recognizing the direct change

Let W be the remaining folded word between marked runs on the rival. The preceding coefficient matrix implies that
\[
 H_{ij}\quad\text{and}\quad
              H'_{ij}=\langle\psi_{0,i},T_W\psi_{1,j}\rangle
\]
differ only by left and right diagonal factors. Consequently their PP,DD,PD,DP cross-ratio
\(H_{PP} H_{DD}/(H_{PD}H_{DP})\) agrees. Here choose the positive and dark (D, leading \(-3q^3/2\) at zero) branches of each phase exactly as in duophase §2; these choices can be made simultaneously. Charge normalization has no effect.

The order at zero of the target ratio is \(-4\), from the four orders \(-1/4,0,7/4,2\) of duophase §3. No nonempty W gives this.

* For a singleton the ratio order is \(-3\), from the four raw orders \(-1/2,-3,-1/2,0\) in that section.
* For two letters the order is \(m_0-1/2+[b=-1]\ge0\), where \(m_0=\min(a,b+1/2,3/2)\) and the letters are \(a,1+b\), \(a\ge1,\ b=-1\) or \(b\ge1\).
* For at least three letters the order is at least \(-2\), by the oscillation bound of duoends §1.

Thus W is empty.

## 5. Recovering both actual wings

Now sum over **all** unmarked modes, still fixing the two marked runs to modes i,j. On each word the resulting four-by-four array is
\[
 \langle\psi_{0,i},T_0^a T_{U^{\rm rev}}{\bf1}\rangle\,
 H_{ij}\,
 \langle\psi_{1,j},T_1^b T_V{\bf1}\rangle
\]
with its own actual lengths and wings. This uses self-adjointness and the fact that the joining word is empty. Cancel the common nonzero H entries. Equality of nonzero outer products gives equality of each vector up to a global scalar, since the eigenbases are orthonormal in the nondegenerate transfer form. Each of the corresponding \(A,B\) words ends in B by positivity of the actual extremal letter. Projective rooted injectivity gives the complete two limb words, and hence the tree, up to reversal. This proves the theorem.
