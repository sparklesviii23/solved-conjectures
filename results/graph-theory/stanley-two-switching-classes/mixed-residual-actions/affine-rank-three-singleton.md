# Stanley — all affine rank-three singleton quotients are excluded

For a fixed-exterior private-down slice with singleton fibers on affine F3³, no quotient action can carry a collision. Previous arguments exclude zero and proper nonzero translation subgroups. The result here checks the full-translation case exactly. Odd fibers of size larger than one with full translations, affine rank two, and unrestricted Stanley remain open.

## Candidate groups

If Γ contains all translations, it is V⋊L with L≤GL(3,3), since any lift of a linear map can be composed with a translation to fix zero. The private-down support bound at rank 13 requires 2^12=4096 members in each sign orbit. Thus 27|L|≥4096 and |L|≥152.

Use the [ATLAS maximal subgroup list for PSL(3,3)](https://brauer.maths.qmul.ac.uk/Atlas/lin/L33/), identifying GL(3,3)/{±I} with SL(3,3)=PSL(3,3). Besides the two parabolics (point and line stabilizers, order 432), the proper maximal subgroups are of orders 39 and 24. The preimages of those smaller groups have order at most 78. Thus L is full GL, full SL, or lies in one of the two parabolics of GL of order 864. The index-two group, when the projective image is full, is SL because elementary transvections have order three and generate SL.

Let U be the order-nine normal shear subgroup of a GL parabolic. The diagonal quotient is GL(2,3)×C2 of order 96. If L∩U is trivial its order is at most 96; if of order three, its image in the diagonal quotient preserves a line in U. That fixes one of four transitive projective directions and has order at most 24, yielding |L|≤72. Thus L contains U and is the full inverse image of a diagonal subgroup of order ≥17. The exact subgroup enumeration by adjoining generators produces all 193 diagonal subgroups, and seven conjugacy representatives of the required sizes: two of order 24, one of order 32, three of order 48, and one of order 96. Run each in both parabolics, plus SL and GL, giving 16 candidate images in total. Conjugation is safe because it relabels the points in both signs and commutes with down.

## Exact orbit and incidence replay

Every 13-subset S of V has a unique translate of centroid sum zero, since 13 ≡1 mod 3 and translation by x changes the sum by x. In particular full translation orbits have 27 elements. The script enumerates all binom(27,13)=20,058,300 masks and obtains all 742,900 centered representatives. For each candidate linear group, breadth-first closure assigns each centered representative to its full L-orbit. Those orbits lift exactly to Γ-orbits. The generator and matrix actions, labels and normalization are computed over F3 with integer arithmetic.

Discard L-orbits of size below 152 by the support bound. If a surviving signed trade existed, average its values over Γ to make each constant on its sign orbit; the signs survive the averaging. The positive and negative total masses must be equal, since summing the down equations counts each selected subset its rank times. Thus the relevant comparison is of normalized incidence arrays. For each pair of distinct surviving L-orbits, let A be one representative mask in the first. For each lower B=A minus one point, count completions B∪{x} whose translated center belongs to either candidate orbit, then compare these integer counts after cross-multiplication by their orbit sizes. Any difference excludes the pair. One mask representative from the first suffices: every lower set meeting its affine orbit is an affine image of one such B, and equality there would, by equal total mass, also imply equality away from its lower support. The replay found a differing lower set for every pair, testing 36,774,462 eligible orbit pairs across all 16 groups. The ATLAS classification is the only external finite group classification input; the incidence enumeration is not a Lean certificate.

This removes the full-translation affine rank-three singleton branch. Larger odd fibers still need a mechanism connecting true selected subset trades to label-occupancy patterns; the above exact 13-subset test does not apply verbatim when multiple vertices have the same label.

[Exact supporting replay](verify_affine_rank_three_singleton.js).
