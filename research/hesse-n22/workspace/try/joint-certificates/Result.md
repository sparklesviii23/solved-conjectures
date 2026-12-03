# What the 165 certificates establish

The unrestricted qutrit and ququart conjectures remain open. Write $v_d$ for the visibility that works for every finite POVM in dimension $d$. The new proofs give
$$
 2703/4000\le v_3\le (1+4\cos(\pi/9))/6,\qquad
 5669/10000\le v_4\le v_{\rm flagged\ Hesse}.
$$
The lower bounds are $0.67575$ and $0.5669$. The respective upper bounds are approximately $0.793128413857$ and $0.782330022833$. The attained example visibilities give the ceilings. The strict-certificate formulation asks whether a *different* witness separates a physical tuple at the relevant ceiling. [Original conjectures](https://arxiv.org/abs/2508.03652)

## Dimension three

**One physical tuple can satisfy 164 of the 165 strict certificates at the exact Hesse threshold.** The example has nine nonzero Gaussian-rational, independent rank-one effects. Its projective score is strictly too small on every multiset except $(0,1,2)$, already at $0.79$. The coordinate basis on those three labels passes even at $0.999$. Both conclusions persist when the nine cost matrices are independently perturbed on their kernel complements. Relabeling makes any prescribed distinct triple the sole passing multiset. This shows precisely why infeasibility of a *fixed proper subsystem omitting a distinct triple* cannot prove the conjecture for all physical tuples. Which triple passes can depend on the entire tuple. [Construction and verifier](one-survivor/One-survivor.md)

There is a joint obstruction at $2703/4000$ for arbitrary traces, ranks and directions. The proof modifies the conditional three-slot measurement with terms whose means vanish and recovers probability from repeated-label assignments. A single rational inequality in the physical contact weights contradicts simultaneous failure. An exact dual bound on the same ten-coefficient family at Hesse also shows that its residual **average score** fails already at $0.687$, for all admissible coefficient choices. Raising the lower bound to Hesse needs more information than this average retains. [Proof and method ceiling](qutrit-moments/Centered-stars.md)

A separate class result gives $0.8775\le v_{3,\le3}<0.8776051$ for the worst qutrit POVM with at most three **reported outcomes**, allowing arbitrary ranks. These probabilities were certified with 4,032 polygon vertices and rigorous interpolation. The outcome count of the input differs from the three slots used to test each of the 165 projective assignments. A second primal result directly covers all witnesses on a nine-outcome family with two independently varying binary refinements at $0.83$, plus full-dimensional neighborhoods above Hesse. [Three-outcome theorem](qutrit-structure/Ternary.md) · [Nine-outcome theorem](refinements/Binary-refinements.md)

**The exact remaining inequality.** Let $s_i=\operatorname{tr} A_i$ and $T_i=A_i-s_iI/3$ for one physical tuple of nine nonzero complementary costs. For a probability vector $q$ put
$$
 L(q)=\min_{X=X^*,\ \operatorname{tr}X=0}\sum_i q_i\lambda_{\max}(X-T_i).
$$
Physicality supplies weights $p_i=c_i/3$ giving $L(p)=\sum p_i s_i/3$. The full qutrit conjecture is equivalent to existence, for every such tuple, of a $q$ with all $3q_i$ nonnegative integers, summing to three, and
$$
 L(q)\ge \frac{v_{\rm Hesse}}3\sum_i q_i s_i.
$$
Nine constant cases and 72 two-label cases have explicit spectral formulas, leaving 84 distinct triples with a traceless matrix minimization. The common points $T_i$ couple all 165 tests. A universal inequality of this form would prove the qutrit case. One physical rational tuple with all 165 strict failures at a rational visibility below Hesse would disprove it. The example above misses that condition by exactly one multiset. [Derivation](qutrit-structure/Three-median.md) · [Original qutrit SDP characterization](https://arxiv.org/abs/1609.06139)

## Dimension four

The unrestricted bound $0.5669$ uses a ternary simulation in a three-space and an explicit fourth column. The following stronger results use actual ququart bases and reach above flagged Hesse.

| Class of ququart input | Certified visibility |
|---|---:|
| Any finite POVM with a common two-dimensional reducing subspace | 0.782441 |
| All effects commuting with one antiunitary $J$ with $J^2=-I$, including complex-irreducible examples | 0.784 |
| Every cyclically covariant three-outcome POVM | 0.79 |
| The independent-refinement qutrit family above with an orthogonal sharp flag | $249/317$ |

The two-plane theorem treats different, arbitrary qubit POVMs on the two blocks. Its proof couples two independent pairs of qubit directions in a single four-dimensional basis. It checks 183,690 nonplanar nodes, 56 planar nodes, six refinements, and the continuum between them. For the antiunitary class, tetrahedral assignments of actual basis columns give the inclusion and determine the exact visibility $3/\sqrt{10}$ of a six-outcome irreducible example. Reducible inputs with a general irreducible qutrit block and a flag, and general fully irreducible ququart inputs, remain open. [Two-plane proof](ququart/Two-qubit-blocks.md) · [Antiunitary symmetry proof](ququart/Quaternionic.md) · [Cyclic theorem](qutrit-structure/Cyclic-four.md)

## Replay

Run `python3 -IS verify_joint_certificates.pyz`. The package contains the integer and interval checks, the data they require, and the prior general qutrit checker used for the three-outcome upper example. The proposal solvers are unnecessary for verification. The archive was replayed from an empty directory. [Standalone verifier](verify_joint_certificates.pyz) · [Output](replay.txt)
