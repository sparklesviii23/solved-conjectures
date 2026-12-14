# One exposed end suffices, with arbitrary repeated interior lengths

A scoped theorem for Bingham et al., arXiv:2610.31785v1, Conjecture 6.1, using only $P(q,1)$. Prefix all note references by dec14-caterpillar-. Dependencies: duobudget.md, anchor.md §2, rays.md §2, corridor.md §§2–3, complete.md, duoinverse.md §1 and root.md §2.

## 1. Statement

In the canonical positive-ended word of pendant counts select $r\ge2$ maximal runs of 0 or 1, in any order, lengths $d_j$. Every folded word may be arbitrary, including both exterior wings. Write $k$ for the cost in duobudget.md (or the total sites and leaves in all folded words), $R=r+k$. Mark the first or last **selected** run, index 1 after reversal. There is a sufficiently large absolute C for which the following conditions imply uniqueness among all caterpillars up to reversal:
\[
       \min_j d_j>\exp(CR^2),\qquad B=\exp(CR\log(2R)).
\]
Only within the phase h of the marked run exclude the following two kinds of relations:
\[
 \left|m d_1-\sum_{j\ne1}a_j d_j\right|\le B,
 \qquad 1\le m\le B,\quad m,a_j\in\mathbb Z ,
\]
where either

* exactly one $a_j$ is nonzero, with $1\le a_j\le B$, or
* all $a_j$ satisfy $0\le a_j\le m$.

There are no restrictions on relations between unmarked runs; for example all their lengths can be equal in each phase. Relations involving the marked length with both signs among the unmarked lengths are also allowed, subject to the two tests above. A unique selected run of its phase at the marked end always suffices.

More intrinsically, pass to the grouped identity of duobudget.md and anchor.md §2. Each selected run gives a direction v, the evaluation of its coordinate on the rational homogeneous kernel; the phases are in separate summands. It suffices that the marked direction v be alone on its ray on the target and satisfy
\[
                            v\notin\sum_{u\ne v}[0,u] .        \tag{1}
\]
Here the sum is over other target occurrences. A unique extreme ray of the positive cone qualifies. The arithmetic conditions imply these requirements. Indeed parallelism gives a relation $mv=a_j u$ with bounded positive integer coefficients as in rays.md §2. For failure of (1) write $v-\sum t_j u_j=0$, $0\le t_j\le1$, as an equation saying the corresponding coefficient vector, extended by zero on the rival columns, belongs to the row span of the grouping system. Take a basis of rows and variables for its coefficients, then a vertex of the resulting bounded polytope: the coefficients are bounded because the rows are independent and the combination is bounded entrywise. There are $O(R)$ variables and all matrix entries have absolute value at most one. Cramer minors, including those clearing the row combination, are $\exp(O(R\log(2R)))$; the true-length right sides of the grouping rows are $\exp(O(R))$. Clearing denominators gives exactly a relation in the second test. Separate phases can be projected away. Increasing C covers all these absolute bounds.

## 2. A valuation distinguishing one join from two on one phase

A nonempty same-phase join has matrix $M=P_h^{-1}T_U P_h$ in a labeled eigenbasis, in which we may change row and column scalings. We claim it cannot be diagonally equivalent to an entrywise product of two such joins.

Use the integral chart of corridor.md §2, $q=1+3z$ with z transcendental and Gauss 3-adic valuation $\nu$. Normalize each join individually as Z in (1) of that note, retaining labels $*,0,+,-$; label 0 here is the silent label, not the positive real branch. Put $I=\{*,+,-\}$ and $c=\nu(v_0)>0$, finite by (2) there. For each join
\[
 \begin{split}
 &\nu Z_{ii}=0\quad(\text{every }i),\qquad
        \nu Z_{i*}=\nu Z_{*i}=0\quad (i\in I),\\
 & \min_{j\in I}\nu Z_{0j}=\min_{j\in I}\nu Z_{j0}=c .       \tag{2}
 \end{split}
\]
The star diagonal is covered by (4) there. The three other diagonal residues are nonzero by taking their constant terms at $z=0$: there the internal R's act as identity on the sum-zero space, B is identity, and the two exterior nonsmall vectors coincide and have squared norm one. To check the star-to-active entries directly, in the original color coordinates after reduction the star vector is proportional by a unit to $D^{-h}{\bf1}$, $D=\operatorname{diag}(1,1-z,1+z,1)$. The outer effective letter adjacent to it is $e=\ell-h\ne0$. The sum-zero projection of $D^e{\bf1}$ has leading z-term of degree $3^{\nu_3(e)}$ proportional to $(0,-1,1,0)$, also for negative e. All intervening projected powers act as the identity to leading order. In the one-letter case take this projection directly against the opposite active vector. Its pairing is nonzero since the active vectors have middle coordinates $(p,\pm\mathrm i p)$, $\mathrm i^2=-1$, with constant p nonzero in the residue field. This proves both directions of the first line.

For the second line, all listed entries are divisible by $v_0$ by (2),(3) in corridor.md. If the folded word is binary, the normalized entry to or from $*$ is a unit by §3 there. Otherwise the divided silent row to the two active columns is nonzero modulo 3: the earliest letter at least two has the unique highest-degree contribution in the sum following (6) there. Reverse the join for the column statement. This proves (2).

For two purportedly equivalent arrays, each either one join or an entrywise product of two, let the row and column factors have valuations $r_i,s_j$. The first line forces $s_j=-r_j$ and all $r_i$ for $i\in I$ equal. Hence
\[
              \min_{j\in I}\nu Z_{0j}+\min_{j\in I}\nu Z_{j0}
\]
is invariant between the arrays. This sum is $2c$ on one join and at least $4c$ on two. This proves the claim. Scalar and diagonal normalizations between the integral chart and orthonormal frames do not affect the argument.

## 3. Finding the marked endpoint and its neighbor

For the grouped identity use orthonormal eigenbases $P_s$ and the form $K^{-1}$ of duophase.md. The two words have equal total vector on each ray by the zonotope argument of anchor.md §2. In particular the marked ray has one or more occurrences on the rival totaling v, and the sum in (1) is the **same** for its unmarked runs, since intervals on each ray add.

The marked occurrences on the rival form a block. Indeed tie all four modes on the marked ray and select one unique maximizing mode per other ray by generic functionals as in rays.md §2. The resulting polynomial on the target, after clearing positive weights on this ray, is a sum of four nonzero pure powers, absolutely irreducible by the argument there. Any unmarked occurrence between marked ones splits the polynomial on the rival into positive-degree factors, impossible.

Here is how to recognize an endpoint **before** needing singleton occurrence on the rival. This part does not require (1). Work modulo the line of v, and denote the image of the next direction on the target by x, which is nonzero. When the four labels are tied on v, choose their generic maximizing values on the quotient elsewhere. Read the coefficient vector for the four monochrome choices on the marked ray (one choice throughout its block). Those four terms are identified by their masses: all unmarked assignments have been fixed by unique winners, and splitting the marked weight among more than one color cannot be monochrome. The vector on the target, up to overall scalar, has form
\[
                           (a_i M_{i,j(x)})_i ,
\]
where $a_i$ is fixed, nonzero and independent of this generic choice, M is the first join, and $j(x)$ is the winner at x. On the rival the analogous vector has its own nonzero $a'_i$ times a product of one or two entries $M^{(l)}_{i,j(y_l)}$ over the neighbors of the block, writing each join outwards by self-adjointness and $y_l$ for their images. The factors inside a repeated marked block with its single fixed mode are absorbed in $a'_i$.

All $y_l$ must be proportional to x. Indeed if there is a separate nonproportional line, vary the winner on that line while holding all the other winners at the listed neighbors fixed. This is done by giving the chosen line a tie at the top between any given pair, with a unique minimum, and then crossing the tie, keeping all other nonproportional lines generic. Oppositely directed images select the unique minimum, so this changes only the winner at the positive orientation of the chosen line. The two varying columns of the corresponding product cannot be proportional. For one factor this follows by invertibility; for two note that an entrywise product of the joins still has nonzero diagonal and zero off-diagonal in the limit at $q=1$, since each $T_e$ is a scalar multiple of $K$ there and the limiting bases coincide by duoinverse.md §1. In either case use a fixed nonzero diagonal row scaling for the other factors. This contradicts the fixed projective vector on the target. The same variation fixing the maximum and changing the minimum at x excludes any negative multiples of x. Generic perturbations in this argument do not change the displayed winners. In the one-dimensional quotient there are only the two orientations and the same maximum/minimum argument applies.

Thus the block's neighbor or neighbors have the same phase t as the target neighbor, since the phase spaces remain separate modulo the marked line. They all select the same label j as x. Vary j: the foregoing equalities show that M is diagonally equivalent to the entrywise product of the one or two rival joins. Two factors are impossible. For $h=t$ this is §2, since all these joins are nonempty by maximality. For $h\ne t$, use phasecut.md §2: the order of the mixed positive/negative cross-ratio is two per join, so it cannot agree for one and two.

The rival marked block is therefore at an end. It has only one occurrence. Indeed retain all four label variables $Y_i$ on this exposed ray, with the unmarked maximizers still fixed. The target polynomial has only pure powers. In the block, before the outgoing join, the row is an end row multiplied by successive mode diagonals $\lambda_{h,i}^{d_l}Y_i^{t_l}$ with positive integer weights $t_l$ (powers understood entrywise) alternating with invertible internal joins. Vary the outgoing label j through all four choices. The four columns span, so each component of this row has only pure powers; its final diagonal forces component i to be a nonzero multiple of $Y_i^{\sum_l t_l}$. If there were at least two occurrences, invert the last diagonal and the preceding join. Both before and after this join each component must be divisible by the variable of its own label. The distinct pure powers of positive degree force this inverse join to be diagonal, impossible. This is the end argument of rays.md §3.

By complete.md with the empty-join case in corridor.md, the first folded join U is the same on the two sides. In particular the actual matrix M agrees, in fixed bases. For a single marked occurrence $a_i=\lambda_{h,i}^{d_1}\langle\psi_{h,i},T_E{\bf1}\rangle$, where E is the folded wing read outwards. Cancel M in any of the projective vector equalities to get all the $a_i$ up to common scalar. Hence the ordinary rooted vector $T_h^{d_1} T_E{\bf1}$ agrees projectively. By root.md §2 the full marked limb, including the actual run length by maximality, agrees. It ends in a positive letter because this is the physical endpoint. We may now use **exactly** the same $a_i$ in both polynomials.

## 4. Crossing the first join despite repeated directions

Fix a common strictly positive integral direction on the kernel; write $a>0$ for its evaluation at v. For each phase s use variables $Y_{s,i}$ and give each occurrence the corresponding monomial $Y_{s,i}^{a_l}$, where $a_l$ is its positive integer evaluation. For each phase select an arbitrary pair $K_s$ of allowed labels. Let $R_j(Y)$ be the contribution from the unmarked remainder in this palette, with its first run of phase t given label $j\in K_t$, including that run's own monomial and eigenvalue power. We show that both components agree **exactly**.

First fix the marked label $i\notin K_h$ and allow the unmarked runs only their indicated pairs. These restrictions can be imposed before applying the positive integral direction: require the h-phase mass in i to equal v, and no mass outside the indicated labels and i. By (1) and positivity, i must occur on the marked run and nowhere else on either side. Cancel the marked contribution. This gives the two identities
\[
                     \sum_{j\in K_t} M_{ij}(R_j-R'_j)=0
                         \qquad(i\notin K_h).
\]
Also use the original identity with **all** runs in the indicated pairs:
\[
                \sum_{i\in K_h} a_iY_{h,i}^{a}
                        \sum_{j\in K_t} M_{ij}(R_j-R'_j)=0.
\]
Together these rows span dimension two over the rational function field in Y. Indeed if the first two rows span only one dimension, invertibility of M supplies a row in $K_h$ independent of this line, and its coefficient in the last equation cannot cancel against the other distinct monomial. The first rows are nonzero by anchor.md §2. This extra equation is important: a two-by-two **disjoint** minor of a same-phase join need not be invertible.

## 5. Peeling from the oriented end

In general, suppose the two-component vectors from the remainder agree for all pairs of allowed labels, in both phases. Its first phase t is already known. In component j the lowest exponent of $Y_{t,j}$ is exactly its first run's weight b. Indeed all other t-runs may be assigned the other label of $K_t$ and all runs in the other phase one fixed label. That monomial has a unique nonzero contribution by positivity. Remove the known monomial $Y_{t,j}^b$ from the component. The homogeneous degrees of the remaining polynomials in the variables of each phase give the two remaining total weights, with zero total detecting termination.

If any runs remain after this one, take each remaining phase monochrome, of label $k_s$ for s. Every choice of j and both $k_s$ is accessible by choosing $K_t$ containing j and $k_t$, and the other pair containing its prescribed label. Again the chosen coefficient is unique. Its form as a vector in j is
\[
                     \big(\lambda_{t,j}^{d} M^{\rm next}_{j,k_u}
                                  c_{k_0,k_1}\big)_j,
\]
where u is the next phase and $c_{k_0,k_1}$ are nonzero, independent of j. The specific next phase is detected because varying just its label changes the projective vector by invertibility, while the other label has no such effect. The resulting comparison determines the next matrix up to diagonal scalings, hence its whole folded word by complete.md and corridor.md. Cancel its actual entries; $\lambda_{t,j}^{d-d'}$ must be independent of j, so $d=d'$ by comparing the positive and negative moduli near $q=1$.

Undo this diagonal and the two-by-two matrix with rows in $K_t$, columns in $K_u$. If $t=u$ it is a **principal** submatrix, invertible by the diagonal limits at $q=1$. If $t\ne u$, every such minor is nonzero by independent transitivity on unordered label pairs in duophase.md §2 and invertibility of the full matrix. Hence the exact component equalities hold one run further, for all palettes.

At termination the four components after deleting their monomials are those of $T_t^d T_F{\bf1}$ for the final outward folded wing F. The actual limb ending in a positive letter agrees by root.md §2. Assembling the identified pieces proves the assertion up to reversal.
