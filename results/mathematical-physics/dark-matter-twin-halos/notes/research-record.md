# Research record: twin dark matter halos

Date: 22 and 23 December 2026.

**Goal.** Decide if complete, exact line-of-sight data P(R,v) fix the potential of a spherical dark matter halo.

**Result.** No, not in general. There is an explicit pair for each 0 < c < 3 (Theorem 1). These are the only two regular-edge solutions for these data (Theorem 2). The halo is unique under the conditions of Theorem 3. See ../PROOF.md.

**Assumptions.** Spherical, stationary f(E,L) >= 0, tracers without mass. Theorems 2 and 3 compare models with a regular edge (../PROOF.md, section 2). Dimensionless units: largest star radius 1, frequency of halo 1 equal to 1, G = 1.

## Path

1. The edge of P(R,v) fixes a relation between the largest energy e(L) and the potential. The strength of P at the edge gives, for each L, an equation for e'(L). This equation has a second root in general, so a second halo is possible at leading order.
2. At second order in the size of the perturbation, the only degenerate star population in a uniform halo is a(L) times a step in energy. This is equivalent to the symmetry between position and velocity.
3. The region r^2 + v^2 + c r^2 v^2 < 1 has this symmetry. A polynomial fit gave a partner with an error of 1e-12, and the value at the centre was recognised as 2F1(-1/2, 3/2; 1; -c). The closed form then came from the transform of [(1+X^2)(1+V^2)]^-s.
4. Two automated reviewers derived the formulas again and used their own programs. They found no wrong theorem. Corrections after the review: the continuity argument at the edge, the pairs with Q >= 4, a proof of the theorem on bounded moments, small conditions in sections 2, 6 and 7, credit for known special cases of uniqueness, and several statements that were too strong. The reviewers did not read the corrected text.

## Failed attempts

- First fit: the line-of-sight range of model 1 was cut at the limit of model 2. The error stayed at 4e-2. After the correction it fell to 1e-12.
- The guess f1 = sqrt((1-J)/D) 2F1(-1/2, 3/2; 1; 1-C/D) is correct only at the centre and at the edge.
- A Kepler potential outside the outermost circular orbit is not possible, because the edge condition |W'| < 1 fails.
- A cusp in halo 2 with this symmetry is not possible with positive mass, because the enclosed mass would be zero at the largest radius.

## Numerical evidence without proof

- `explore_continuous.py c alpha k twin`: the output is in ../exploration.txt. The best case with both densities decreasing outward is c = 2, alpha = 1.3, k = 0.05. The control (`wrong`) uses an edge that does not satisfy the amplitude condition, and its mismatch stays at 4e-4 or more.
- `explore_other_stars.py`: the partner is positive for a(L) = 1, exp(-3L^2/Lm^2) and exp(2L^2/Lm^2). It is negative in places for L^2 and L^4.

## Open

- A proof for pairs with a continuous f.
- A core and a cusp with the same complete data, or a proof that they cannot exist.
- A search of the ADS citation index, and a review by a human expert.
