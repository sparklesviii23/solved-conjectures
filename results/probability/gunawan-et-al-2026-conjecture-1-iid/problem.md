# Uniform permuton limit for Gaussian elimination with partial pivoting

**Gunawan et al. (2026), Conjecture 1, iid case**

For each $n$, take an $n$ by $n$ matrix of independent real entries with the same fixed nondegenerate law. Use exact Gaussian elimination with partial pivoting. Choose the first current row of maximum absolute pivot value. If the active column is zero, use the first active row and skip the update.

Does the empirical probability measure on the scaled graph of the resulting permutation converge weakly in probability to the uniform probability measure on the unit square?

This restates the iid part of [Random permutations using GEPP](https://arxiv.org/abs/2610.10481), equation (1) and Conjecture 1. Index V3987. The source also asks about Wigner matrices.
