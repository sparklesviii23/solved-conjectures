# 79 · Uniform permuton limit for Gaussian elimination with partial pivoting

**Gunawan et al. (2026), Conjecture 1, iid case**

[Question](problem.md) · [Written proof](paper.pdf) · [Source file](paper.tex) · [Check](verify.py)

For a random matrix with independent and identically distributed (iid) real entries, the row permutation from Gaussian elimination with partial pivoting (GEPP) converges to the uniform permuton. Ties use the first current row.

The limiting measure is uniform for independent real entries with a fixed common law that is not concentrated at one point. This includes discrete laws. The Wigner case remains outside the proof.

The proof bounds the chance of a tied maximum in the middle steps. It then uses row symmetry after removal of a small initial set. The argument allows the first steps to have many ties.

Run **sh verify.sh** with Python 3 to check the pivot identities on all three by three sign matrices. This check illustrates the argument. The limit proof uses no computed values. External review is pending. No claim of priority is made.
