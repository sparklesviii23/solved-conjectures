# Recovering the order of nonparallel run directions

Partial theorem for Bingham et al., arXiv:2610.31785v1, Conjecture 6.1. This uses only the scalar \(P(q,1)\). Dependencies with prefix dec14-caterpillar-: anchor.md §§1–2, duobudget.md, corridor.md, root.md §2. The point is to handle arbitrary binary short clusters even in the presence of many arithmetic relations between the long stretches. No grouped inverse via Taylor jets is needed.

## 1. The theorem

Use a canonical word of pendant counts. Select \(r\ge2\) maximal runs of letters 0 or 1 of lengths \(d_i\). All folded words **between** the selected runs must be binary but may have any shapes, lengths, or internal spacings (subject only to the cost below). The two exterior wings may be completely arbitrary, including unbounded degrees. As in duobudget.md, let k count the total size (sites plus pendant counts) of nonneutral folded motifs; using the size of all folded words instead is also valid. Set \(R=r+k\).

For a sufficiently large absolute C, impose the bounds
\[
 \min d_i>\exp(CR^2),\qquad B=\exp(CR\log(2R)).
\]
For each **pair in the same phase** require
\[
 |m_i d_i+m_j d_j|>B
 \quad\text{if}\quad
 0<\max(|m_i|,|m_j|)\le B,\qquad m_i,m_j\in\mathbb Z.       \tag{1}
\]
Then the tree is distinguished by this scalar among **all** caterpillars. There are no restrictions on relations involving three or more lengths. For example, there may be relations \(d_i+d_j=d_l\) in each phase, and any coincidences between different phases.

The proof gives an algebraic criterion instead of (1): the target run directions must be pairwise nonparallel. They need not be independent. In particular the procedure below works even if a two-dimensional space of directions contains arbitrarily many of the rays. The four available modes are used to expose two interacting labels while all other rays retain unique maximizers.

## 2. Grouping and individual rays

Use duobudget.md followed by anchor.md §2. We recall the resulting setting. Each run on either side of the comparison carries its phase s, an actual length d, and a direction vector v (evaluation on the homogeneous kernel). There is a common functional positive on all these vectors. The two phases lie in separate summands. We have equality of the coefficient sums **at every fixed mass list**
\[
                       \left(\sum_{\xi_l=i}v_l\right)_{i=1}^4 .
\]
A term assigns run l a label \(\xi_l\) among the four eigenmodes of its phase. Its coefficient comprises the actual powers \(\lambda_{s,i}^d\), the two end vectors, and the matrix entries
\[
                   M_{ij}(W)=\langle\psi_{s,i},T_W\psi_{t,j}\rangle
\]
at successive joins. Every coefficient is nonzero, and every matrix M invertible, as verified in anchor §2. The same is true of **each entry of its inverse**: for different phases use independent transitivity; in the same phase the off-diagonals form one orbit, so if one vanished M would be diagonal. For a diagonal entry use first the positive-positive entry. At \(q=1\), \(T_W\) is a nonzero scalar times \(K^{|W|}\), \(K=J-I\), acting by a nonzero scalar on the simple limiting positive eigenspace. The same holds for its inverse. Hence the positive-positive entry of the inverse is not identically zero, and use transitivity. In particular **any two rows with any three columns** give rank two: otherwise a linear combination of those two rows of M would be supported on the single remaining column, contradicting the nonzero entries of the corresponding row of its inverse.

By the zonotope argument in anchor §2 both words have exactly the same rays, with equal total vectors along each ray. The nonparallel hypothesis indeed follows from (1). Otherwise the grouping system has a row combination nonzero and supported on just two target columns, since proportional evaluation vectors yield such a dependence in the annihilator of the homogeneous kernel. Choose independent columns spanning all columns except those two and append one of the two increasing the rank. A nonsingular minor and its cofactors then yield such a combination with integer coefficients bounded by \(\exp(O(R\log(2R)))\); the matrix has \(O(R)\) columns, entries of absolute value at most one, and right sides at most \(\exp(O(R))\). The resulting right side and surviving two coefficients satisfy the same larger bound, contradicting (1).

Choose four linear functionals \(f_1,\ldots,f_4\), and retain only terms maximizing \(\sum_l f_{\xi_l}(v_l)\). This is legitimate on the grouped identity. Each occurrence on a ray v can independently take just its maximizing labels. If we prescribe ties among some labels on v and only on v, all other rays may be taken to have unique maxima: outside the prescribed equalities, generic choices suffice since no other ray is parallel to v. One can perturb within any prescribed nonempty open set of strict inequalities on that subspace. We will use ties on two rays also. Vector-space calculations may be done over the reals and these choices approximated by rational choices preserving the equalities.

Tie all four labels on a fixed target ray v, with one label at each other ray. The occurrences of v on the rival have positive rational weights along v, cleared to integers of sum m (the target has one occurrence of weight m). Give a label-i occurrence of weight t the variable factor \(Y_i^t\). With the other labels fixed the mass list determines these powers, so we obtain an equality of polynomials. On the target this is \(\sum c_iY_i^m\) with each \(c_i\ne0\), irreducible even over the algebraic closure of the coefficient field: apply Eisenstein in the first variable at a prime factor of the remaining squarefree sum. Any fixed occurrence between two occurrences of the ray v on the rival splits the latter polynomial into a product of positive-degree homogeneous polynomials. Each has nonzero pure powers by the single-mode choices. This is impossible. Thus **each ray occupies a consecutive block on the rival**, and these blocks are all distinct.

## 3. A block cannot have multiple occurrences

Fix one putative repeated block on the rival. Restrict the labels on its ray v to a maximizing pair \(I=\{i,j\}\), keeping all other rays single-mode. The corresponding two-variable target has only the two pure powers. In the block, after deleting exterior factors, write its product as
\[
       H(Y)=D_1(Y)M_1D_2(Y)\cdots M_{l-1}D_l(Y),\qquad
       (D_a)_{ii}=\lambda_{s,i}^{d_a}Y_i^{t_a},                  \tag{2}
\]
using only rows and columns in I throughout. All \(t_a>0,\ \sum t_a=m\). The internal two-by-two joins have all entries nonzero, but we do not need to assume these submatrices invertible.

We first show that for one fixed row u with both entries nonzero, **both components of \(u H(Y)\) contain only pure powers**, allowing reversal of the reading direction. Indeed the actual outcome for fixed exterior labels is a nonzero scalar times \(u H(Y) w\), with u the row of the preceding join and w the column of the following join, restricted to I. At a physical end use the corresponding fixed end vector. We can fix u and vary w over a spanning set as follows.

* If the block is at an end, read it from that end and give the other neighboring ray any desired single maximizing label. The four columns of its join span by invertibility. There is such a neighbor since \(r\ge2\).
* With two neighbors of rays x and y, if \(x,v,y\) are linearly independent, the same independent variation is available.
* Otherwise write \(y=a v+b x\) with both scalars nonzero, since all three rays are distinct. If \(b<0\), fix the maximizing label p on x. For any \(q\ne p\), choose \(f_q(x)\) sufficiently negative relative to all others; this makes q the unique maximum on y. These three columns span by §2.
* If \(b>0\), reverse the reading direction when necessary so that \(a>0\): the coefficient of v in the inverse relation is \(-a/b\). Fix the maximum p on x **outside I**. We can make the maximum on y equal to p by taking \(f_p(x)\) sufficiently large, or to either label of I by prescribing a large advantage to the pair on v and making the desired label of I second on x. Again there are three spanning columns.

In each argument, perturbations remove all unintended ties without changing the prescribed winners or ties. All powers and nonlocal factors from exterior runs are independent of Y, so varying them does not change the absence of mixed coefficients. This proves the claimed pure-power restriction on \(u H(Y)\).

Its last diagonal forces component i to be \(c_iY_i^m\), and likewise for j, with nonzero constants by the unique monochrome terms. Suppose \(l>1\). Undo the last diagonal. The resulting two components are nonzero multiples of the two distinct pure powers of degree \(m-t_l>0\), so the preceding join \(M_{l-1}\) in (2) must have rank two. Undo it too. Both components of the resulting row must be divisible by their respective variables by the preceding diagonal, forcing the inverse of that join to be diagonal. This contradicts its nonzero off-diagonal entries. Hence \(l=1\) on every ray. In particular every run has recovered its exact direction, not yet its actual length.

## 4. The adjacency graph and all joins

Fix any two rays v and w. Give v a tied maximizing pair I, and w a **different unordered** tied pair J. These two rays are linearly independent, so these assignments can be made. All other rays can simultaneously have unique maxima. Indeed, if some ray u is outside their span, no tie there is forced. If \(u=a v+b w\), both coefficients are nonzero. For a tie between labels p,q to be forced on u, it would have to be forced on both v and w, i.e. \(\{p,q\}=I=J\), which was excluded. Thus generic choices work. On the exposed identity the four combinations of labels of v and w have distinct mass lists by independence. Their coefficients agree individually.

For nonadjacent runs this two-by-two coefficient array has rank one, since their two labels affect disjoint joins. For adjacent ones it is the corresponding submatrix of the intervening M up to nonzero row and column factors. In particular the multiplicative cross-ratio on I and J is known. This holds for all \(I\ne J\), in either order within each pair. It also determines those with \(I=J\): split the second ordered pair via a third label and multiply the two cross-ratios. All cross-ratios can equal one only for a rank-one matrix, whereas every join is invertible. The run adjacency path therefore agrees, and we can orient the two readings alike.

For each join its full set of cross-ratios determines the matrix up to row and column scalings (divide out the first row and column). By corridor.md the intervening word is identical, including empty transitions, against arbitrary rival letters. This is where the binary assumption on target interiors is used.

## 5. The actual lengths and ends

Tie all four labels on one ray, keeping the others at generic unique maxima. With the path and joins known, the four coefficients agree separately and all neighboring matrix entries cancel. For an internal run this gives \(\lambda_{s,i}^{d-d'}\) constant in i, hence \(d=d'\) by comparing positive and negative eigenvalue moduli near \(q=1\). For an end run it gives projective equality of the vectors with components
\[
              \lambda_{s,i}^d\langle\psi_{s,i},T_U{\bf1}\rangle ,
\]
where U is the outer wing read outwards. Thus the rooted vectors \(T_s^d T_U{\bf1}\) agree projectively. Both actual outward words end in a positive letter, so their A,B words end in B. Rooted injectivity in root.md §2 gives equality of the entire limb, including that end length by maximality. This proves the theorem.

## 6. In fact, one binary join is enough

**Strengthening.** In the statement of §1 it suffices that **one** folded interior be binary; an empty change of phase also qualifies. Every other folded word, including both wings, may be arbitrary with the same cost bound and the same test (1). The path and all diagonal gauges are still recovered in §§2–4 before using any binary assumption. Use corridor.md on just one binary join and propagate as follows.

We need this oriented inverse. Let \(t=0\) or 1 and let \(\psi_t\) be a right eigenvector of \(T_t\) on the small eigenbranch in the 3-adic chart of corridor.md §2. Then
\[
                          [T_U\psi_t]                              \tag{3}
\]
determines any nonnegative word U not ending in t, including the empty word. Indeed put \(q=1+3z\), divide B by 3 in all transfers, and reduce as in root.md. Write \(D=\operatorname{diag}(1,1-z,1+z,1)\) for the reduction of that B. Then \(A=K\operatorname{diag}(x_c)\) reduces to K. Since \(K D^t\) has simple eigenvalue zero (the left kernel \({\bf1}\) pairs nontrivially with \(D^{-t}{\bf1}\)), the reduced \(\psi_t\) can be chosen as \(D^{-t}{\bf1}\). For a nonempty U, \(T_U\psi_t\) reduces to a nonzero vector with coordinate sum zero: the final exponent is shifted to \(f=\ell_{\rm last}-t\ne0\), and \(K D^f{\bf1}\) has leading nonzero z-term proportional to \((0,1,-1,0)\), unchanged up to sign through all remaining \(K D^a\). The empty word has nonzero coordinate sum. This detects termination projectively.

For a nonempty U strip the first A on the original vector before reducing. If U has one letter, the new reduction is \(D^f{\bf1}\). If U has more, it is \(D^{\ell_1}G\), G a nonzero coordinate-sum-zero vector with leading term proportional to \((0,1,-1,0)\) as above. Test multiplication by \(D^{-e}\) starting at \(e=-1\), seeking the first e for which either the sum is zero or the coordinates are all equal. In the one-letter case this is f and all coordinates agree: for any earlier e the sum at \(z=0\) is 1 and the powers are nonconstant. In the longer case this is \(\ell_1\) and the sum is zero: earlier e gives sum
\[
        \big((D^{\ell_1-e}-I){\bf1}\big)^\top G
\]
with nonzero leading coefficient by the same Frobenius calculation (the squared norm of the displayed contrast is 2). No diagonal multiplication by a power of D changes the unequal leading coordinates of G. All reductions used are nonzero, so proportionality over the original field indeed implies the reduced projective equalities. Strip the identified \(T_{\ell_1}\) over the original field and repeat. This proves (3).

Start from the now-known binary join and move outwards on each side. Orient the reading in the direction of travel. Suppose a known join reaches a run of phase s, length d followed by a further folded word W, then a run of phase t. Tie all four labels of the s run and choose unique labels elsewhere as in §5; in particular prescribe the small-branch label on the t run, possible because the two rays are independent. Cancel the known incoming matrix entries in the four coefficient identities. Since all other factors not at this run are common across the four choices up to one scalar per candidate, this gives projective equality of
\[
                  \big(\lambda_{s,i}^d
                     \langle\psi_{s,i},T_W\psi_t\rangle\big)_{i=1}^4 .
\]
This is (3) with \(U=s^d W\). By maximality it does not end in t: this is clear for nonempty W, and an empty W requires \(s\ne t\). We recover both the actual length d and the entire next join. Continue, using §5 for the final outer wing. This proves the strengthening.
