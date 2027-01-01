# 568 · PrincipiaPhys PP-003 - Optimal nine-bit random access codes with one qubit

**Status** · Proved by exact sum-of-squares certificates

[Paper (PDF)](paper.pdf) · [LaTeX source](paper.tex) · [Certificate](certificate.json) · [Exact check](verify.py) · [Lean](Proof.lean) · [Verification log](verification.txt)

A nine-bit word is encoded in one qubit. The decoder receives an index and guesses the corresponding bit. With input-independent shared randomness and no prior entanglement, the optimal mean success probability for uniform independent words and indices equals the optimal minimum success probability over all word–index pairs.

$$
P_{\min}=P_{\rm av}
=\frac12+\frac{30\sqrt3+27\sqrt{11}+9\sqrt{19}}{1152}
=0.65689278130080570894\ldots
$$

Almost every branch of an optimal strategy uses three mutually orthogonal projective measurement axes, each with multiplicity three. The encoding in that branch is uniquely determined by the signed sum of the measurement vectors.

## Prior data

[Ambainis, Leung, Mančinska and Ozols, §4.1.5](https://arxiv.org/abs/0810.2937v3) gave the code and its value. [PrincipiaPhys PP-003](https://quanllm.com/problems.en) asks “For nine bits, can any strategy improve on using each of three orthogonal axes for three queries?” The [20 December 2026 draft, Theorems 8–9](https://quanllm.com/principia-qrac-v5) gives local optimality and an unrestricted upper bound. The two polynomial certificates establish the global bound and its equality cases.

## Reduction to unit vectors

For unit Bloch vectors $v_1,\ldots,v_9$, let the signs $\varepsilon_i$ be independent and uniform. Write

$$
X=\left\|\sum_i\varepsilon_i v_i\right\|^2,\quad
F=\sum_i v_i v_i^{\mathsf T},\quad d=\operatorname{tr}(F-3I)^2,\quad
H=\sum_{i,j}g_{ij}^2(1-g_{ij}^2),\quad g_{ij}=v_i\cdot v_j.
$$

Optimizing the transmitted states reduces the mean to $1/2+\mathbb E\sqrt X/18$. A strict convexity argument rules out interior measurement vectors at equality. For three copies of each coordinate axis the squared norms $3,11,19,27$ occur respectively $216,216,72,8$ times among 512 sign strings. Denote the resulting mean norm by $C$.

Hermite interpolation at positive nodes with multiplicity two gives a polynomial majorant of the square root. On $0\le d\le4$ the mean of the degree-seven interpolant is at most $C-10^{-7}(d+H)$. On $4\le d\le11$ the mean of a degree-five interpolant is at most $C-10^{-7}$. A cubic comparison and two rational endpoint bounds give a strict gap on $11\le d\le54$.

Equality forces $d=H=0$. Each pair of axes is then identical or orthogonal, and $F=3I$ fixes the multiplicities. Shared random bit flips and an index permutation make the mean attainable on every pair.

## Exactness and verification

| Squared frame defect | Degree in $X$ | Positive matrices | Correction rank |
|---|---:|---:|---:|
| $[0,4]$ | 7 | 17 | 32 |
| $[4,11]$ | 5 | 25 | 33 |
| $[11,54]$ | 3 | Analytic | Two endpoint inequalities |

The [checker](verify.py) reconstructs the exact coefficients from rational approximations and six radical coordinates. Both identities are invariant under rotations, permutations and independent sign changes. Their total degree in the vector coordinates is at most 14. The space of such restrictions to nine unit spheres has dimension 33. A nonsingular 33-row minor proves that evaluations on the listed frames determine both identities everywhere. Fraction-free elimination certifies strict positivity of all 42 matrices after allowing for the radical approximation errors.

The [Lean proof](Proof.lean) counts the multisets of rotation weights at half-degrees zero through seven, verifies that the weight-zero and weight-one multiplicities differ by 33 in total, and checks the four frequencies for the construction. The paper gives the rotation averaging argument, the polynomial comparisons and the equality analysis.

Run [bash verify.sh](verify.sh) with Elan and Python 3.10 or later. The [second check](audit.py) uses the reconstructed coefficients, repeats the positivity test by rational Schur complements and checks the identities modulo 2,147,483,647 on twelve additional frames. No optimizer or third-party Python library is required.
