# Flag-SOS v2 numerical solver

The model combines exact qutrit contact constraints with sparse affine moments. Each label index is drawn independently from `pi_i=c_i/3`, so a name such as `a01*s0*x01` denotes the full ordered-pair expectation. In particular, `q0` is `Tr(A_0²)` and `g0` is the gap between the two eigenvalues of the cost on its contact complement. The v1 verifier instead names the eigenvalue gap `q`. The combined stages substitute the archived v1 moments into the common coordinates, including the off-diagonal expectation `E_off[f]=E[f]-E[pi_i f(i,i)]`. The original files are used as sources and left intact. The v2 copies of the relevant exact builder and interior-point routines are self-contained.

For an affine block `B(x)`, the C++ driver uses Frobenius-isometric packing with an off-diagonal factor of `sqrt(2)`. It applies only positive block rescalings and reverses them for the dual export. The core stages use the Accelerate eigensolver, Cholesky factorization and over-relaxed ADMM. The combined stages use the v1 Mehrotra predictor-corrector solver with affine constants and the same output interface. A separator is exported only if its floating coefficients clear the absolute moment-bound correction used by the exact verifier. An independent Fraction replay, including PSD checks, decides whether that numerical separator certifies the claimed rational visibility.

Run a combined-stage bisection, compile with Apple Accelerate, and dump the backend and requested boundary diagnostics with:

```sh
python3 solve_v2.py --stage combined-product --steps 17 --output runs_combined_product
```

Each output folder contains its progression, the final feasible endpoint, the iteration budget and residual at all probes, and the `separator + 1/10000` primal moment dump if a separator was found. A stage can also be run at a single rational `--visibility`. The standalone exact verifier is the authority on the exported duals.

## Numerical progression

The figures below describe the numerical run and are rounded. The saved JSON includes exact rational trial values and all indeterminate solver classifications. The table uses the highest reported separator and lowest reported feasible trial. Different backends and tolerances can give different numerical classifications close to a boundary.

| Stage | Highest separator | Lowest feasible trial | Median solver ms |
|---|---:|---:|---:|
| Fresh core baseline, supplementary bracket | 0.594042969 | 0.594091797 | 5.2 |
| Core + fixed Gram recovery (7A) | 0.670338184 | 0.670438184 | 3.2 |
| Core + lifted polar bound (7B) | 0.670338184 | 0.670438184 | 3.5 |
| Core + cost-biased, anti-ray and purity (8) | 0.670338184 | 0.670438184 | 5.3 |
| Core + trace and pair boxes | 0.669495313 | 0.670526758 | 52.7 |
| Core + cubic and switched-column constraints | 0.669495313 | 0.670526758 | 73.0 |
| Core + remaining cost and RLT constraints | 0.669395313 | 0.670526758 | 143.5 |
| Combined with v1 geometry | 0.605034048 | 0.605035521 | 24.4 |
| Combined, geometric cuts without 7A | 0.630124731 | 0.630171875 | 56.0 |
| Combined, geometric cuts with additional bounds, without 7A | 0.630162299 | 0.630164509 | 69.7 |
| Combined full with 7A | 0.670385327 | 0.670397113 | 53.1 |
| Combined with explicit moment bounds | 0.670391220 | 0.670392693 | 53.7 |
| Combined with phase-aware Gram | 0.670391220 | 0.670392693 | 63.6 |
| Combined with two spectral Sym³ blocks | 0.670391220 | 0.670392693 | 59.3 |
| Combined with Parseval contraction closure | 0.670391220 | 0.670392693 | 60.0 |
| Combined with triangle moment localizers | 0.670391220 | 0.670392693 | 57.6 |
| Combined with spectral residual cap | 0.670391220 | 0.670392693 | 63.1 |
| Combined with independent one-body products | 0.670397113 | 0.670398586 | 63.0 |
| Combined with exact polynomial direction identities | 0.670397113 | 0.670398586 | 64.2 |
| Optional combined with exact polynomial residual identities | 0.670397113 | 0.670398586 | 77.1 |
| Combined with conditional volume leakage and late Parseval closure | 0.670397481 | 0.670397850 | 76.0 |
| Combined with available factor bounds | 0.670397850 | 0.670398218 | 109.7 |
| Combined with saturated scalar localizers | 0.670397850 | 0.670398218 | 130.1 |

A lower separator in the standalone ADMM sequence reflects numerical indeterminacy with the larger cone. Adding valid constraints can only shrink the feasible set. The projective geometry run includes 7B in its candidate search. An exact rational dual can drop all 7B multipliers and still certify the reported geometric bound.

## Polar cut and structural constraints

For a triple let `L=P_0+P_1+P_2`, `D=det(L)`, and `p(x)=2.595681−2.434773x+0.756177x²`. The stored polar atoms describe these quantities in the coordinate system of the selected first label.

- `pu = Tr(A_0 p(L) P_0 p(L))`.
- `pr = 1+Tr(P_0[L p(L)^4−2p(L)^2])`. This is the first diagonal of `(I−G p(G)^2)^2` for the Gram matrix `G`.
- `pc = Tr(A_0 adj(sqrt(L)) P_0 adj(sqrt(L)))`. This is the exact first-column cost multiplied by `D`. For singular `L`, `adj(sqrt(L))` vanishes on its range, which contains every selected ray, and the expression gives zero.

For invertible `L` the actual polar column is `L^{-1/2} psi_0`. The column with polynomial approximation `p(L) psi_0` has squared distance at most `pr`, by the eigenvalue inequality `(1-r)^2≤(1-r²)^2` for `r=√λ p(λ)≥0`. The cost satisfies Young's inequality with parameter `1/50`, giving `pc≤D[(51/50)pu+51 s_0 pr]`. The determinant-volume sampling probability is `c_i c_j c_k D` over unordered triples, and each label is included with probability `c_i`. Hence the trace budget is `1-v` and the cost of the sampler is `(27/2) E[pc]`. The PSD failure row requires that expected cost be at least the budget. Floating tuple evaluation sets each of these atoms from actual operators. The SDP uses affine moment constraints on their contractions.

For a stronger `pu` bound, contact lets one remove the scalar projection along `psi_0`. The largest cost eigenvalue is `(s_0+g_0)/2`, so `pu≤(s_0+g_0) Var_{psi_0}(p(L))/2`. The variance uses exact fourth-degree moments of L at `psi_0`, reduced via the Cayley–Hamilton polynomial `λ³−3λ²+(3−Σx)λ−D`. For `pr`, divide `1−x p(x)^2` by `x³−3x²+9x/4−3/8`. The quotient and remainder have absolute bounds 14 and 1/100000 on [0,3], using the sum of absolute coefficients times powers of 3. Applied to the actual Gram matrix, this gives the localizer with squared deviations of `Σx` from 3/4 and D from 3/8.

The tighter bound `D pr≤7/4` follows from `λ_1+λ_2+λ_3=3`, which implies `D≤λ_i(3−λ_i)^2/4` for every eigenvalue. The exact code verifies the resulting univariate upper bound on 128 rational intervals using Bernstein coefficients. All triple-average formulas involve at most three independent labels. The polar polynomials have higher algebraic degree in their trace coordinates.

The conditional volume row also bounds the exact polar cost directly. If the triple contains label i, the squared polar leakage is `1-(sqrt(G)_ii)²`. Hölder bounds it by `u/(1+u)` with `u=x_ij+x_ik`. Cauchy–Binet gives the conditional partner inclusion probabilities `c_j(1-x_ij)`, so
`E[u | i]=Σ_(j≠i)c_j x_ij(1-x_ij)≤2(1-c_i)/(3-c_i)` by Parseval and Cauchy–Schwarz. Jensen then bounds the conditional leakage by `2(1-c_i)/(5-3c_i)`. This expression is at most `5/12-c_i/4`, with exact difference `(1-3c_i)²/[12(5-3c_i)]`. Bounding the cost by its maximum eigenvalue `(s_i+g_i)/2` gives the scalar PSD row `E[(s+g)(5/12-3p/4)]/9-E[pc]≥0`.

The phase-aware block is the realification of the Gram matrix of `psi_0`, `conj(G_01) psi_1` and `conj(G_02) psi_2`. Conjugating the matrix if needed permits an unsigned imaginary Bargmann atom. The model links this to `xyz` through the squared Bargmann modulus.

Let `T=Σ_i c_i P_i^{⊗3}` on `Sym³(C³)`. The operator inequality `0≤T≤I` follows from `P_i^{⊗3}≤P_i⊗I⊗I` and Parseval. With `m_r=Tr(T^r)`, the two spectral 10-by-10 blocks have entries `m_(i+j+1)` and `m_(i+j)−m_(i+j+1)`. They are respectively the Gram sums weighted by eigenvalues and their complements. The first moments are fixed by `m_0=10`, `m_1=3`, `m_2=9 E[x^3]`, and `m_3=27 E[4 b^3-3b xyz]`. The higher power sums are exact lifted invariants with range [0,3].

The near-sharp effect exclusion is a failure row for trials up to 0.793129, using the archived reducibility theorem. The lower-outcome theorem limits the possible number of labels, though this moment implementation has no effective cardinality-five lower constraint. The existential contact-purity hull theorem is not represented by a chosen set of convex weights in the SDP. The averaged and localized binary purity constraints are explicit.

## Boundary diagnosis

The stored primal values are numerical. Each identity below is exact on the physical domain.

1. The combined full boundary gave `E[pc]=141.809...` despite the bound `E[pc]≤E[D s_0]=2/9`. It also gave `E[a01 z02]=−2.499...` despite nonnegativity of both factors. The tightened stages impose both inequalities and the absolute a priori moment bounds directly in the SDP.
2. At 0.75 even the phase and Sym³ stage had `E[x01 x02]=0.13985...` versus the exact Parseval value 1/9, and `E[x01 x02 x12]=0.37463...` exceeded `E[x01 x02]`, although `0≤x12≤1`. The next stage closes the Parseval contractions over leaf labels and these overlap dominance inequalities.
3. At the next boundary `E[(Re Bargmann)^2]=−0.03746...`. An unconditional triangle moment block, three localizers, and positivity of signed squares rule this out.
4. The determinant-weighted polar remainder still reached `E[D s_0 pr]=55.97...` in the earlier boundary iterate. The exact spectral cap `E[D s_0 pr]≤7/4` rules out that value.
5. At 0.75 after the cap, the moment iterate had `E[s_0² s_1²]=6.87055...` versus `(E[s_0²])²=9.07945...`. Sampling labels independently forces equality on every contact tuple, and Jensen gives the lower bound on every convex mixture of tuples. The next run imposed the full product Gram of means for `(1,pi,s²,q,g,pi s)`.

6. An exact pseudo-moment lift used the true Hesse moments in the geometric part while replacing the polar atoms. The two exact polynomial direction identities reject it. The optional last stage also enforces the plain and determinant-weighted polynomial residual identities via Cayley–Hamilton.

The exact direction identity expands the approximate column in the projected vectors `Q_0 psi_1` and `Q_0 psi_2` and evaluates the mixed terms using the anticommutator in dimension two. The last stage evaluates the squared residual polynomial in powers of the ray Gram matrix. Its first three diagonal moments are `1`, `1` and `1+x+y`. The remaining diagonal powers follow the same cubic Cayley–Hamilton recurrence. This represents both exact polynomial terms in lower-level trace moments, including their determinant-weighted contractions. The optional last stage exceeds the initial 450-moment target.

7. The earlier 521-coordinate rational certificate at 0.75 violates the conditional volume row by `−463954286025246499/10800000000000000000`. It also violates the exact Parseval identity `E[x01³ x02]=E[x01³]/3` by about 0.423285. The final stage adds the volume row and 12 late Parseval contractions over existing variables.
8. The conditional-volume stage's exact moments at 0.6704 and 0.75 violate `E[q0² x01²]≤E[q0² x01]` by `7891008755799101/37500000000000` and `461489753533079/12500000000000` respectively. The overlap closure imposes `E[M X]≤K E[M]` for each factor `X≤K` with both moment coordinates present and a pointwise nonnegative multiplier `M`. This includes every available overlap factor, the weight bound `p≤1/3`, and cost bounds based on the trace cap on the failure locus. It also uses pointwise inequalities such as `g≤s`, `q≤s²` and `a_ij≤s_j(1−x_ij)` wherever the whole affine inequality is represented. The closure adds 827 scalar PSD blocks and no new coordinates.

9. The next exact near-boundary pseudo-moment violated the contact-purity localizer `E[q0² q1]≥E[q0 q1 s0²]/2`. The final stage applies all implemented pointwise scalar inequalities to the available nonnegative monomials, accounting for relative label placement and requiring the product terms already appear in the moment basis. The catalogue includes the contact-purity interval, trace and overlap boxes, joint cross-cost Cauchy–Schwarz bounds, Gram determinants and polar error bounds. This adds 901 scalar PSD blocks and no new coordinates.

The saturated basis still returns feasible numerical moment vectors at 0.6704 and 0.75. These moment conditions give a relaxation of physical contact data. Feasible moment vectors supply no counterexample to the underlying visibility conjecture.
