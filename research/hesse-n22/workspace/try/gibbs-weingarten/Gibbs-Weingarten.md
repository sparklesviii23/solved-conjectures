# Finite-temperature Gibbs and Haar power-law projective simulation

The Gibbs criterion is valid for every finite contact tuple in every dimension. On the isotropic Hesse contact, however, no prior attains a partition threshold of 0.515 or a derivative threshold of 0.699 at any 0<β≤32. On that same contact the primal power rule and even the dual rule with arbitrary prior and admissible tilt have visibility below 0.665 at every integer 1≤k≤8. These are exact exclusions for the proposed strategies. The certified unrestricted projective-simulation floors remain 0.670825 in dimension three and 0.56100229 in dimension four.

## What can be proved universally

On the product reference law of a Haar basis and independent prior labels put S=Σ_r[(1−v)s_label/d−u_r*A_label u_r]. Then Z=E exp(βS), the log derivative is the mean of S under the tilted **joint** law, and its second derivative is the joint variance. This proves the secant criterion. Splitting identical costs preserves Z when their prior masses sum to the old mass. Independently varying new costs changes the integrand.

For fixed positive weights, the zero-temperature score limit is the maximum projective score by compactness and full support. At an exposing contact with maximum zero, every finite β has Z<1 and negative derivative: the event where all labels coincide has positive probability and score −v s_i. Optimizing the weights at that temperature also gives a strict gap by compactness of the closed simplex. Conversely, for any established unrestricted contact floor, every strictly smaller visibility admits a uniform finite β and tuple-dependent positive weights. The explicit proof combines a Haar ball around a passing assignment with a separate estimate when the smallest cost trace tends to zero. It transfers a known floor. It does not yield a higher floor unless one controls a positive-score assignment or neighborhood for every contact at the new visibility. [Proof and explicit temperature](analytic/ANALYTIC.md)

For the two canonical dual-power priors (frame weights and trace weights), the infimum over all normalized finite contacts of the best score visibility over γ is **exactly zero for each fixed k**. Both priors can even be tried on each contact. A rational family with a large cost on a rare label bounds the best visibility from above by a quantity tending to zero; γ tending to zero gives the matching lower direction. For arbitrary optimized priors a separate rare-label family gives the upper bound k/(d+k). In particular k≤6 cannot certify 0.65 on all ququart tuples. Neither obstruction excludes a simulator that selects a separate binary strategy on these tuples. [Canonical-prior proof](Designs-and-temperature.md) · [Optimized-prior proof](analytic/ANALYTIC.md)

The primal k=1 simulator gives exactly v=1/(d+1) for every frame. In higher orders denominator cancellation gives a positive physical output; its effects can have traces different from the target for every v, even on a seven-ray qutrit frame. For example the qutrit flag plus planar Pauli design has output flag trace 8865/8837 at k=2 and 11949/11897 at k=3. The expected output tested against an additional observable has one more Haar projector than the kd factors in the normalizer. The invariant formulas handle this insertion explicitly. The Haar polynomial integrals can also be written using standard unitary Weingarten calculus. [Exact invariant derivation](analytic/ANALYTIC.md) · [General Haar polynomial integration](https://arxiv.org/abs/math-ph/0402073)

## Results on the requested grid

The C++17/Accelerate evaluator used 12 workers, all 28 archived qutrit contacts, three named ququart benchmarks and 934 additional adversarial contacts. High-resolution held-out integration was applied to the shortlisted cases. At β=32 the empirical minima over the best of four tried Gibbs priors were:

| Dimension | Z threshold | Derivative threshold | Previous floor | Target |
|---|---:|---:|---:|---:|
| 3 | 0.498628 | 0.698169 | 0.670825 | 0.75 |
| 4 | 0.324959 | 0.591741 | 0.56100229 | 0.65 |

Only the derivative at β=32 cleared the previous floors on the held-out grid. All tested β and k missed the target pair. The fitted priors are heuristic. At unequal traces the reported derivative visibility is an observed score root. The full data also records the scores directly at the fixed targets. The leading best-tested-prior candidates for the minimum of Z at the targets were:

| β | Qutrit at v=0.75 | Ququart at v=0.65 |
|---:|---|---|
| 2 | wh_d3_j19 | random_d4_n11_seed20261111 |
| 4 | hesse_sic_iso | wh_d4_sic |
| 8 | hesse_sic_iso | wh_d4_sic |
| 16 | hesse_sic_iso | wh_d4_sic |

The verifier proves Z<1 in all 32 separate dimension/β/prior finalist cells (exact normalized repairs for decimal proposals). Their intervals certify failure on these contacts. The ordering, especially at β=2, and the exact global minimizing tuples remain unresolved. [Full numerical tables and reproducible inputs](evaluator/README.md) · [Certified intervals](audit/verified_report.json)

## Exact benchmark gates

The Hesse Laplace calculation integrates each ordered triple analytically through a conditional two-dimensional projection, with a rational tail enclosure. For the canonical prior at β=32 the partition threshold lies in (0.498627616080, 0.498627616081) and the derivative threshold in (0.698141692935, 0.698141692936). The first integer inverse temperatures at which this Hesse derivative clears 0.670825 and 0.75 are 26 and 70. All six temperatures and exact Hesse power-law fractions appear in the [Hesse integral note](Hesse-integrals.md).

For all isotropic ququart costs and **all priors**, sequential spherical integration followed by Cauchy–Schwarz on the last two columns bounds the partition threshold by 0.612099 for β≤32. A finite isotropic design with canonical priors has derivative threshold below 0.626771 at β=32. All 192 benchmark temperature/prior cells have rigorous partition enclosures, including flagged Hesse, the flagged tetrahedron, the doubly flagged tetrahedron, and the two orthogonal tetrahedra. Several general enclosures are wider than those for isotropic Hesse. The calculations use exact diagonal contributions, spherical integrals, interval inertia, and a rank-two HCIZ upper bound for selected 2+2 label assignments. [Design and spherical bounds](Designs-and-temperature.md) · [Interval audit](audit/AUDIT.md)

From an empty directory run python3 -IS with the absolute path to verify_gibbs.pyz. The archive carries all checker code and the selected exact benchmark inputs. Numerical searches, optional dependencies and the old milestone directories are unnecessary for replay. The final archive SHA-256 is 83deb738ebc6e7fac8284106964e653631c16178f5d099a640cb4fff13d35051.

The outstanding universal problem is a quantitative lower bound on the measure and score of favorable labeled bases, uniform over contacts, that improves the existing floors. Fixed odd Taylor truncations with the canonical weights are unbounded below on a rare large-trace family even as its true partition function grows. The exact extremal thresholds for the unrestricted optimized-power rule, including a hybrid with binary or trace-ratio fallback, remain open.
