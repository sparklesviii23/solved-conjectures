---
title: "Vertex-switching reconstruction with mixed small orbits"
author: "Pomirleanu Vlad-Andrei"
date: "2 December 2026"
geometry: margin=1in
---

## Abstract

We prove a restricted, all-orders case of Stanley's vertex-switching reconstruction problem. Suppose a switching class on \(n\ge8\) vertices has a metabelian signed Seidel symmetry group, has both odd and even coordinate orbits, and every even orbit has size two or four. Then every graph in the class is determined up to isomorphism by its vertex-switching deck, including multiplicities. The proof passes from switching to a Boolean-cube kernel, where a possible collision has a forced parity. In the last case the actual graph has a local switch of two vertices that contradicts this parity. The general conjecture is not settled.

## 1. Statement and cube reduction

Use a symmetric Seidel matrix \(S\) with zero diagonal and off-diagonal entries in \(\{1,-1\}\) to represent a graph. A sign vector \(x\) represents the switched graph \(D_x S D_x\), where \(D_x=\operatorname{diag}(x)\). Switching at a vertex toggles one coordinate of \(x\); the switching deck is the multiset of the resulting unlabeled graphs. The signed symmetry group consists of signed coordinate permutations preserving \(S\), and its coordinate orbits forget the signs. The theorem concerns the full signed group; an arbitrary subgroup does not suffice.

**Theorem.** Let \(n\ge8\). If the coordinate orbits include both odd- and even-size orbits, the even orbits all have size two or four, and the full signed group is metabelian, the vertex-switching deck reconstructs every graph in the switching class. More generally, if all effective groups on the even coordinate orbits are 2-groups, the metabelian hypothesis is unnecessary.

To pass to an ordinary permutation group, choose one odd orbit \(P\). Define \(q_i=\prod_{j\in P,\ j\ne i}S_{ij}\), and conjugate \(S\) by \(D_q\). For a signed symmetry \((\pi,\epsilon)\), the identity \(S_{\pi(i)\pi(j)}=\epsilon_i\epsilon_j S_{ij}\) gives
\[
 q_{\pi(i)}=\epsilon_i\Bigl(\prod_{j\in P}\epsilon_j\Bigr)q_i.
\]
This follows both when \(i\notin P\) (the product has odd length) and when \(i\in P\) (it omits the factor at \(i\)). Thus all signed symmetries in the new gauge are ordinary permutations times one common sign. Conversely every ordinary symmetry of the gauged matrix is a signed symmetry. Write \(G\) for the full ordinary automorphism group; the switched graph types are the orbits of the cube under \(G\) and global sign reversal, with the same coordinate orbits as before. If two switching decks agree, any common card puts the two original graphs in the same switching class.

Let \(f\) be the difference of the uniform cube orbit measures associated to two candidates. Equality of decks implies \(A f=0\) for the cube adjacency operator \(A\): the adjacency image is invariant under the acting group, so equality of mass on its quotient orbits is equality pointwise. A Walsh monomial of degree \(k\) has eigenvalue \(n-2k\); global sign reversal retains only even degrees. Thus \(f=0\) unless \(4\mid n\). In the remaining case \(n\ge8\), all quadratic moments agree.

For each coordinate orbit \(O_i\) write \(s_i(x)=\sum_{j\in O_i}x_j\). The quadratic products \(s_i s_j\) are invariant under \(G\) and global sign reversal, hence agree for the candidates. Their spin-sum vectors therefore differ at most by a common sign. For the chosen sign, their ordinary measures live on a common count profile; \(f\) is supported on this profile and its global complement. Their distance in the count lattice is \(D=\sum_i |s_i|\). If \(D>2\), their one-step neighboring profiles cannot meet. On any unbalanced block, the incidence map one step toward the middle layer is injective: below the middle, the Boolean up/down commutator is \([D_{\rm B},U_{\rm B}]=(m-2k)I\) on \(k\)-sets of an \(m\)-set, and taking squared norms proves injectivity; above the middle use complements. The fiberwise map to that neighboring profile then forces \(f=0\).

There is an even number of odd orbits, and at least one exists. A nonzero \(f\) must therefore have exactly two odd orbits, both of imbalance one, with all even orbits balanced. On one count profile, convert upper odd layers to lower ones by complement for notation. The restricted signed measure is a scalar times the difference of two uniform ordinary orbit measures. Each individual downward incidence \(D_i\) annihilates it: the image profile is outwards from the middle and cannot arise from the opposite profile or from a different one-block move on the chosen profile. The condition is vacuous for a zero selected layer. We call these the private down equations.

**Product criterion.** If the ordinary action factors across two collections of blocks, each with a nonzero selected layer, a collision is impossible. The two orbit distributions then factor. Applying the private down equation in one collection and marginalizing its output forces the distributions on the other collection to agree, because one-step deletion has the same positive total mass (the selected layer size) for either candidate. Reversing the roles forces both marginals to agree, hence \(f=0\).

We will also use this elementary factorization rule: if a subgroup acts transitively on each individual orbit on one side of a cut and fixes the other side pointwise, all cross blocks are constant across each pair of orbits (transitivity on the other side gives the other direction). Every full automorphism can then be restricted to either side while acting trivially on the other, so the full action is a product.

## 2. Eliminate tetrahedral images and nonsingleton odd orbits

A transitive group on four points has order divisible by four and dividing 24. A metabelian one cannot be \(S_4\), whose commutator is \(A_4\), which is not abelian. Thus its image is either a 2-group or the order-twelve subgroup \(A_4\). An effective order-twelve subgroup of \(S_4\) has index two and is \(A_4\), since transpositions are conjugate and generate \(S_4\).

Let \(H\) be the normal subgroup of \(G\) generated by its odd-order elements. Its quotient is a 2-group: any nontrivial odd prime order in the quotient would lift to an element whose odd-order part still projects nontrivially. On each odd orbit, \(H\) is transitive, because its orbit count divides both the odd coordinate-orbit size and an index in a 2-group. It also acts transitively on any \(A_4\) orbit, since it projects onto its three-cycles. It acts trivially on all 2-group even images.

If there is both a 2-group even orbit and an \(A_4\) orbit, the above cut splits these two collections and the product criterion applies. If all even images are \(A_4\), the Sylow 2-subgroup of the abelian commutator \(G'\) is normal and maps onto the transitive Klein four subgroup \(A_4'\) on every even orbit. It fixes every odd orbit pointwise: the orbits of a normal 2-group have a common power-of-two size dividing the odd orbit size. The cut between even and odd again factors. If an odd orbit is nonsingleton, both collections have positive selected layers and the product criterion applies. If the odd orbits are the two singletons, then \(n\equiv2\pmod4\) in this all-\(A_4\) case, which was already excluded.

Finally, if all even images are 2-groups, the subgroup \(H\) splits off all odd orbits from the even ones. A nonsingleton odd orbit gives a nonzero selected layer, so only two odd singleton orbits remain. This argument in the all-2-group case has not needed metabelianity.

## 3. Reduce to one movable pair

Call the even two-point orbits pairs, and let \(r\) be their number. With two fixed singletons, \(4\mid n\) forces \(r\) odd. If no four-point orbit is present, interchanging both vertices in every pair at once is an automorphism: in a cross matrix between two pairs, the allowed subgroup of two independent flips projects onto both factors, so it contains the double flip; the singleton incidences and each internal edge are unchanged. But the private down equation on a pair changes the sign of \(f\) under a single pair toggle, so \(r\) simultaneous toggles negate nonzero \(f\), a contradiction.

If four-point orbits are present, fix a tuple of their selected sets at which some \(f\) value is nonzero. The private pair equations force the slice on \(\{0,1\}^r\) to be a nonzero constant times the parity character. Each sign occupies a single conditional orbit: a uniform ordinary orbit restricted to a fiber over the tuple is a scalar times a single orbit under the tuple stabilizer. Its parity sign must be preserved. Thus the image of this stabilizer on the \(r\) pairs is exactly the even-parity hyperplane (it preserves each half, and acts transitively on each half).

However, fixing the selected two-set in each four-point orbit leaves two distinguished pair cells there. The tuple stabilizer is exactly the automorphism group preserving this refined partition into pair cells and singletons. A cross block between any two pair cells allows a subgroup of \(\mathbb F_2^2\) of flips, hence imposes only zero pins or equalities between the bits. Singleton incidences are unary. Therefore the whole subgroup, and any coordinate projection of it, is described by zero pins and equality components. For \(r\ge3\), the even-parity hyperplane is proper but has all pairwise projections surjective. It cannot be such a projection. We are left with exactly one original movable pair \(X\).

## 4. The last case: an actual graph swap breaks the required parity

The private down equation on \(X\) gives \(f(X+,S)=-f(X-,S)\), where \(S\) denotes the tuple of selected two-sets in the four-point blocks. The two projected orbit measures on this tuple are equal, and hence share one projected ordinary orbit. On any four-block, the down kernel consists of values constant on the three pairs of complementary two-sets, with the three resulting values summing to zero. To see the complement relation, sum the down equations over two vertices and subtract the sum over their complement; the crossing terms cancel. The zero sum then follows from any single vertex's equation.

The projected 2-group acts on the three complementary pairs with orbits of size one or two. The possible selected two-sets in any block of the common projected orbit must use two complementary pairs: a single pair cannot give a nonzero private harmonic slice. The third, invariant matching supplies the two **halves** of this block. The four allowed two-sets are the transversals, one vertex from each half. Starting from a nonzero signed tuple, the private equations propagate its nonzero value to every combination of transversals: replacing a transversal by its complement preserves the value, and moving to the other permitted matching reverses the value. In particular the projected ordinary orbit is the full product of the four-element transversal sets.

Let \(\chi_X(g)\) be the pair-flip bit of \(g\in G\), and \(\psi_i(g)\) its bit for exchanging the two permitted matchings of block \(i\). Invariance of \(f\) and that fixed local sign pattern give
\[
                     \chi_X(g)=\sum_i\psi_i(g) \quad\text{in }\mathbb F_2.       \tag{1}
\]
We show that actual graph incidence contradicts (1).

First consider a Seidel cross matrix between two four-blocks. It is biregular by vertex transitivity in each block. The sum of the four entries between independently chosen transversals is an invariant, hence constant over the full product. Taking a mixed difference in a choice within one row half and within one column half shows that each \(2\times2\) half-submatrix has zero checkerboard contrast. A sign-valued matrix with this property is constant, row-only or column-only: it is additive across rows and columns, and if both variations were nonzero it would take at least three values. A row-varying submatrix forces opposite row variation across the other column half, because changing the row choice does not affect the transversal total. It rules out any column-varying submatrix, which would require column variation across both row halves. The other row half cannot be constant: column regularity would make its two constant signs equal, giving row sum \(\pm4\) there against zero in the varying half. Thus either the full matrix is constant within each half-submatrix or it has one of the forms
\[
                 a(x)h_Z(y) \quad\text{or its transpose},
\]
where \(a\) balances within each row half and \(h_Z\) is the column-half sign. The accompanying code independently enumerates the finite classification.

The one-sided form is impossible. Write a row vertex as \((h,u)\in\mathbb F_2^2\), with half \(h\) and within-half bit \(u\). Any automorphism sends it to \((h+\alpha,u+\beta_h)\), and \(a(h,u)=(-1)^{u+c_h}\). Preservation of \(a(x)h_Z(y)\) forces \(a(gx)/a(x)\) to be independent of \(x\), since the column-half sign moves by a common scalar. Its exponent is \(\beta_h+c_h+c_{h+\alpha}\). The last two terms have the same sum for both halves, so \(\beta_0=\beta_1\) for every \(g\). But the allowed matching classes are exactly the two values of \(u_0+u_1\), so this would give \(\psi_i=0\) on the row block, contrary to its nontrivial matching action. The transpose case is identical. Every four-by-four cross block is therefore constant on half-submatrices.

Within any four-block, all cross-half edges agree, because each transversal occurs and its selected edge is invariant. Singleton incidences are constant. If the \(X\)-to-four-block cross matrix is nonconstant, its two rows define a split into two halves: column regularity gives opposite signs on each column and row regularity gives two of each. This split must be the invariant half split. Indeed \(f\) is unchanged by complementing only the selected transversal in that block. The two tuples of the same sign lie in the same ordinary orbit, so an actual automorphism sends one to the other while preserving the choice on \(X\). It fixes \(X\) pointwise and thus preserves the split defined by its incidence, forcing every supported transversal to be balanced across that split. A distinct two-by-two split has an entire half among the four transversals, a contradiction.

Now interchange the two vertices inside just one half of any four-block. It preserves all cross matrices, the within-half edge and the constant internal cross-half edges. It is therefore an actual ordinary automorphism. It fixes \(X\) but exchanges the two permitted matchings on exactly its own block, contradicting (1). This completes the proof.

## Verification and scope

The proof is all-orders within the stated class; it is not enumeration of graphs up to a size bound. The standalone Python replay independently checks the finite four-site Boolean kernel, its transitive group possibilities, the two-by-two constraint classification, and all four-by-four cross matrices used in the proof. Neither this note nor those checks settle odd-free classes, larger even orbits, or the general Stanley conjecture. This is a written proof with exact supporting replays, not an end-to-end Lean formalization or an externally refereed priority claim.

**Reference.** R. P. Stanley, *Reconstruction from Vertex-Switching*, Journal of Combinatorial Theory, Series B 38 (1985), 132–138. [Author's copy](https://math.mit.edu/~rstan/pubs/pubfiles/63.pdf).

