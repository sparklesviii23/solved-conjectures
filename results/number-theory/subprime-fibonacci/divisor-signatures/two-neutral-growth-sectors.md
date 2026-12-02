# Forced growth in two neutral sectors

**Pomirleanu Vlad-Andrei · 2 December 2026**

Use the four neutral matrices A,B,C,D from the [neutral-phase classification](neutral-phase-matrices.md). Let X=B or X=D. A genuine coprime neutral tail restricted to {A,X}, if it exists indefinitely, must have stretched-exponential growth in the number of phases. In particular neither sector supports a neutral cycle with all odd sums exceeding 3. This does not prove that infinite tails of either kind exist, and does not settle Conway.

In a putative noncycling tail all odd sums can be taken >3 after finitely many phases, and the mod-3 table forces every A run between X phases to have even length. The same mod-3 rule applies to any cycle with all odd sums exceeding 3. No infinite pure A or pure X run is possible by the existing determinant identity with the primitive fixed vectors.

At a checkpoint immediately after a positive X run the ratio y/x is between X's two column ratios: [4/15,2/5] for B and [4/21,8/35] for D. Group each next super-block as A^(2r) then X^s, r,s≥1. The A power is a convex combination of A² and P_A=(2,3;6,9)/11, its positive spectral projector. Also X^s is a convex combination of X and X²: both eigenvalues are 1 and −1/d (d=10 or28), and (−1/d)^s lies between −1/d and 1/d². Convexity reduces the first-coordinate amplification to the two endpoints of the input ratio interval and four endpoint products. In exact rational arithmetic we obtain
  11683/10000 ≤ x_next/x ≤ 16/11 for X=B,
  8831/8400 ≤ x_next/x ≤ 1739/1540 for X=D.
Both lower endpoints exceed one. Thus any infinite tail respects exponential checkpoint growth in the number of switches and cannot cycle in these sectors under the mod-3 guard.

This also gives growth versus phase count. After j super-blocks the logarithm of the pair size is O(j+1), by the upper amplification and the fixed ratio box. Positive powers of A and X have uniformly bounded norm (diagonalizable eigenvalues 1 and −1/d). Thus both entry pairs to each run have size at most a constant times the entry size of its super-block. For any one run of length L, d^L divides the nonzero determinant of the entry pair with the corresponding primitive fixed vector. This bounds L by O(j+1) for the jth super-block. The number of phases through j completed blocks is O((j+1)²), so x is at least exp(c sqrt(n)) for all sufficiently late phase checkpoints, with constants allowed to depend on the starting tail. Between block endpoints powers also have first-coordinate lower bounds by a constant factor on the positive cone (use the positive endpoint powers and projectors; the identity occurs only at the start). Hence long runs cannot conceal the lower size bound. The exact replay checks all 16 endpoint products.

[Exact replay](verify_two_neutral_growth_sectors.js).
