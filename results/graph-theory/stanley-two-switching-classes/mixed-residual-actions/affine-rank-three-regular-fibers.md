# Stanley — regular fibers in the affine rank-three full-translation branch

Work in the fixed-exterior private-down rank-three affine quotient on 27 labels with equal odd fiber size m. Assume the graph group supplies a normal subgroup H fixing every label and acting regularly within each fiber. Its fiber image is therefore an odd group R of order m, up to isomorphism by transitivity of quotient translations. Let r be the number of different H-action kernels on the fibers. These are graph-side hypotheses, not a consequence of an arbitrary affine trade.

**Normalizer bound.** The part E0 of the fixed-exterior stabilizer acting trivially on labels normalizes H. It therefore preserves each fiber's kernel K of H, and conjugation induces a single automorphism on H/K shared by all fibers having that kernel. On a given regular fiber, once this automorphism is prescribed, an induced permutation is determined up to a member of the centralizer of the regular H-image, which has size m. This centralizer may be identified with the right regular action on the group identified via a basepoint. Thus the image of E0 on O has order at most m^27 |Aut R|^r. Taking the maximum possible affine group on the labels gives the collision requirement
      303264 · m^27 |Aut R|^r ≥ 2^((27m−3)/2)
by the existing private-down support bound. One may substitute the actual quotient group order for 303264.

Equality of kernels is invariant under quotient translations: choose a lift of each translation and conjugate H, and using a different lift only conjugates or permutes kernels within the same induced action. Since translations act regularly on the labels, an invariant equivalence relation has coset classes of an additive subspace (the class of zero is a subgroup by translating equivalences). Hence r∈{1,3,9,27}. The subgroup remains invariant under the linear quotient image. If that image is irreducible then r is 1 or 27.

**Concrete exclusions.**
- For cyclic prime fibers m≥19 the all-r bound already fails, even at r=27, using |Aut R|=m−1. For a common kernel r=1, every odd regular fiber with m≥9 is excluded.
- Without a cyclic assumption every odd regular fiber of size m≥63 is excluded, even at r=27. The general estimate |Aut R|≤m^(log₃ m) follows by choosing a generating set of at most log₃ m elements (every nontrivial index in an odd group is at least three) and bounding choices of their images.
- For primes m=11,13,17 the exact integer test excludes r≤9. If the actual label image has order at most 23328 and r=1, it already excludes cyclic fibers of size seven.

For the thresholds, the exact checker evaluates at m=19,9,63. In the general all-r test at m=63 replace |Aut R| by the larger 63^4 since 63<3^4. The logarithm of the ratio RHS/LHS then grows beyond 63 because the derivative of (1+log₃ m)ln m is (1+2log₃ m)/m and is decreasing there. The common-kernel ratio similarly grows beyond 9, since the derivative of (27+log₃ m)ln m is (27+2log₃ m)/m, decreasing and less than 27ln(2)/2 at 9. The prime cyclic ratio increases beyond 19, by the derivative 27/m+27/(m−1) against 27ln(2)/2. No lower bound is claimed on fibers failing the strict inequality.

The affine rank-three singleton case was checked separately. Fibers with irregular action, small regular fibers, and the general Stanley conjecture remain open. Next test small r=27 primitive fibers using independent local movements and occupancy parity, rather than total automorphism order.

[Exact supporting replay](verify_affine_rank_three_regular.js).
