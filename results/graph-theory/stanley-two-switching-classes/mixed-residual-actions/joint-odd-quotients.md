# Joint odd translations and the coupled-line matroid

**Pomirleanu Vlad-Andrei · 2 December 2026**

Continue in the mixed residual-triple gauge and selected rank above two. These results extend [the nine-point analysis](size-nine-odd-packets.md) and [the affine orbit bound](rank-two-odd-fiber-lifting.md), not the unrestricted Stanley conjecture.

## Both odd packets of size nine

If neither odd packet couples to an even triple, use the earlier transfer result. Otherwise choose a coupled nine-point packet O. By the affine 2-group bound each odd packet can couple to at most one sibling pair. Freeze all selections except the even pair coupled to O. The four signed states force an element g of the exterior stabilizer inducing a quarter turn on O, identified with F3²; the linear part has no invariant line. This freezes both odd selections.

Let K be the image in the translations of O of the H-stabilizer of any point of the other odd packet O'. The subgroup is independent of the chosen point by conjugacy and the abelian image, and invariant under g by conjugation. Thus K is either the whole plane or zero. In the first case every column of the block O–O' is constant; transitivity on O' makes the block constant. A triple cannot couple to both packets in this case, since a common nonzero character would vanish on the stabilizer image K. Reflect O and the first label of its pair while fixing O' and any separate even pair. The constant blocks and the prior nine-point reflection proof apply.

If K=0, the equivariant map from O' to the translation plane is a bijection because both have nine elements. Choose the respective unique fixed points of g as origins. Then H acts by diagonal translations and g by a common linear quarter turn. If O' coupled to a different pair, g would fix its selected configurations, so it could not swap its two children (their selected cardinalities differ). It would preserve each of their quotient partitions, forcing an invariant line in the plane. Thus O' either does not couple or couples to the same pair.

Both internal signed graphs and their mutual signed block depend on displacement and are quarter-turn invariant. A simultaneous reflection in the first quotient coordinate preserves those displacement orbits and the chosen odd subsets, since each quarter-turn orbit is invariant under it. Any shared even label quotient has the same linear character on the two planes via diagonal translations; its origin label in either plane is the unique fixed label of g² on that triple. Therefore simultaneously reflecting the first label in the pair preserves all the quotient blocks. The sibling block is constant by independent characters; other outside blocks are constant by isolation or no coupling. This symmetry fixes the orientation and the exterior choices but flips one label, contradiction.

## Bound using only the coupled character span

Let b be the number of sibling pairs coupling to one odd packet, r the number of original even packets they meet, and U the span of their distinct 2b projective character lines. The exterior affine image on the U-quotient injects into a linear 2-group preserving the set of coupled lines. This follows as before since a pure translation preserving the fiber weights would force the selected odd total divisible by three. Its action on the coupled selections is determined by the quotient. The lower orbit count is 2^(3b−1), so this is at most the 2-part of the line-set stabilizer in GL(U).

When dim U≤2 the GL order gives b≤1. For dim U=3 its 2-part gives b≤2, but b=2 is impossible: four spanning projective lines are a projective frame if no three are collinear. Its projective stabilizer embeds in S4 (fixing the four lines forces a scalar), giving GL 2-part at most 16. If a collinear triple occurs it is unique, so the permutation image has order dividing 6. The kernel consists of scalars on its plane and on the remaining line, of order at most 4. In either case the 2-part is less than 32, as required for b=2.

More generally let c be the number of connected components of the represented matroid on these lines, counting isolated coloops. The line permutation image, preserving sibling pairs and original packets, has order at most 2^(2b−r): on each packet of b_i pairs the 2-group at pair level has order at most 2^(b_i−1), and internal swaps add at most 2^b_i. The pointwise line kernel has order at most 2^c. Indeed it scales each line by ±1, and those scalars agree around a circuit, since its dependence has one-dimensional relation space and nonzero coefficients; circuits generate the components. Comparing orders gives c≥b+r−1. In particular a connected coupled matroid with b≥2 is excluded in every rank.

[Exact local replay](verify_joint_odd_quotients.js) checks the finite projective and affine data. The orbit argument is analytic and no Lean formalization is claimed.
