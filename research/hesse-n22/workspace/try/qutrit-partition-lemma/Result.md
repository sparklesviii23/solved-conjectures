# Fixed determinant partitions for nine qutrit rays

**The equal-weight \(3/4\) matrix-marginal lemma remains open. Hesse is not even a local minimum of its fixed-law visibility.** A full-spark frame has certified threshold in \([0.789921,0.789924)\), and a separate Gaussian-rational frame has threshold in \([0.79070,0.79072)\). The search found no counterexample at \(3/4\). The unequal-weight extension with one appearance of each of the nine labels fails exactly.

## Full matrix witnesses

Here \(v\) is the maximal visibility of a simulator with the indicated partition probabilities. Each interval on the following two frames uses a feasible primal and an independent strict upper certificate.

| Partition probabilities | Full-spark Weyl frame | Gaussian-rational frame near a SIC |
|---|---:|---:|
| Proportional to \((\prod D_T)^{1/2}\) | \([0.781525,0.781528)\) | \([0.78191,0.78193)\) |
| Proportional to \(\prod D_T\) | **\([0.789921,0.789924)\)** | **\([0.79070,0.79072)\)** |
| Proportional to \((\prod D_T)^2\) | \([0.799041,0.799044)\) | \([0.80083,0.80085)\) |
| Arbitrary partition probabilities | \([0.813889,0.813892)\) | \([0.80575,0.80578)\) |

For the first frame the Weyl fiducial has entries in \(\mathbb Q(\sqrt{-3})\). All 84 triple determinants exceed \(1/500\). The nine witness matrices, after subtracting one common matrix, span all eight real traceless Hermitian directions. In relative Hilbert–Schmidt norm the fixed-law witness lies between 9% and 9.5% away from the closest scalar multiple of the centered projector tuple. Thus the Hesse comparison fails in the interior, with a genuinely multidirectional witness. Squaring the weights recovers the Hesse benchmark on both displayed frames. A universal guarantee for that power remains open. [Exact witness, solver, search and data](search/Witness-stress-test.md)

There is also a short analytic mechanism. Vary the Hesse fiducial as \((0,1,-e^{it})/\sqrt2\) and use \(W_i=P_i-I/3\). The triple support is a function of its Gram determinant alone and is obtained from a cubic. Averaging the exact support gives an upper bound \(U(t)\) with \(U(0)=v_{\rm Hesse}\) and \(U(t)=U(0)+bt^2+O(|t|^3)\), where \(-0.11<b<-0.08\). The penalty from triples that acquire positive mass outweighs the gain from the other triples to second order. The negative coefficient applies to this upper bound, which suffices for strict descent. Counting the 81 partitions with exactly one opening triple also proves Hesse fails to be a local minimum for every power \(0<\alpha<1\). [Derivation, rational construction and interval proof](sic/Deformation.md)

## Extent of the search

The full-matrix cone program eliminates slot traces and the third effect of each triple. It optimizes over the entire positive cone; Clarabel solves the resulting finite-dimensional problem numerically. Rational and outward-rounded verification is separate. The initial scout covered 1,010 frames, including 900 generated frames and 596 numerically full-spark generated frames. There were 46 general descents with 805 accepted steps and 24 Weyl refinements with 800 evaluations. The lowest observed fixed-law value was approximately **0.789921905**. No finite search here bounds the global infimum from below.

Three previously difficult clock frames had numerical **fixed determinant** thresholds of approximately 0.829029 (joined-library frame), 0.828074 (two-pair limit) and 0.826635 (reducible fixture). An independent search on the reducible stratum made 2,933 evaluations and reached 0.812282. Another 851 evaluations imposed five rays exactly in one plane, a geometry in which some independent triples cannot extend to a positive partition. The lowest numerical value there was 0.820003. On the doubled-trine plus tripled-flag stratum the threshold for every positive determinant power is exactly \((16+18\sqrt2)/49\). [Reducible SOCP and exact calculation](reducible/Plane.md) · [Five-in-plane search](strata/five_in_plane.py)

## The closed-form obstruction

The co-occurrence correction \(L=I-M/3\) is always solvable modulo constant label potentials. An exchange that leaves both triples independent connects each pair of basis blocks in a positive partition. This makes \(L\) positive definite on the zero-sum subspace and proves the proposed minimum-norm transport satisfies every affine equation.

Positivity fails even when each of the 84 triples gets its own polar-versus-white mixing coefficient. At the enclosed full-spark two-pair frame, **every** choice \(\eta_T\in[0,1]\) followed by the proposed transport has a normalized slot with a Rayleigh quotient below \(-1/500\). A different table on the same frame satisfies all the same marginals at \(3/4\) with **every normalized slot strictly above \(0.03 I\)**. Eighty-two rational direction tests certify the negative bound uniformly over the coefficient box. Simpler rational frames isolate failures of the pure polar, clock and common-coefficient constructions. The numerical panel also compares scaled polar and full-rank Sinkhorn baselines. [Proofs, all baselines and minimum eigenvalues](explicit/Closed-form-F.md)

**A matrix-weighted correction succeeds on that same obstruction.** Start from the polar–white block \(Q_{iT}\) with \(\eta=1/5\). Among corrections \(D_{iT}\) that enforce the exact affine constraints, minimize \(\sum m_T\|Q_{iT}^{-1/2}D_{iT}Q_{iT}^{-1/2}\|_F^2\). This charges more for changes in nearly exhausted eigendirections. A single \(64\times64\) linear solve gives a normalized eigenvalue floor **strictly greater than \(1/125\)** on the exact two-pair frame. The rational replay certifies the formula itself, including the error in solving the linear system. Since this frame is full spark, the polar factors and the pinned inverse vary continuously nearby. The strict positive margin and the strict scalar obstruction therefore persist together on an open neighborhood. [One-step theorem](metric/Certificate.md)

With \(\eta=3/20\), a damped version takes a fraction of the correction that preserves positivity, then recomputes the matrix weights. It passed all 1,056 saved scout/descent cases in at most two steps (998 in one, 58 in two). Another 1,458 evaluations targeted failure of the two-step formula and found none. These are numerical tests. A uniform bound on the relative negative eigenvalue of either correction would prove the requested equal-weight lemma. [Precise two-step inequality and test data](metric/Damped.md)

## A uniform bound and the unequal-weight obstruction

For every equal-weight frame the prescribed law satisfies
\[
 v_{\rm det}\ \ge\ \frac{13\sqrt3}{112}\ >\ \frac15.
\]
This is a covering-free constructive separation bound for this particular law. Exchanging columns between two independent triples, then summing over inverse swaps, gives a lower bound on the expected number of co-occurring pairs across **every** cut of the nine labels. Applying that cut inequality to scalar projections of Hermitian witnesses and averaging controls the weighted sum of witness distances. A positive three-outcome block on each triple converts that estimate into the stated visibility. This bound leaves a large gap to \(3/4\). [Exact cut counts and proof](weighted/Unequal-weights.md)

For unequal weights, \(\prod_{T\in\pi}\prod_{i\in T}c_i=\prod_i c_i\) for every partition. The factor cancels on normalization. Uniform selection of one of the three triples forces every output trace to \(1/3\); depolarization preserves each desired trace \(c_i\). A separate example has nine distinct rays, positive normalization, a rare weight \(1/10000\), and signed contact-cost support at most \(-213/100\) in three-triple units. Even the weaker signed-cost criterion can therefore fail. Other unequal tuples can have \(Z=0\).

The original runs for all **311 archived volume-polar failures** were regenerated. The two decompressed trial archives matched byte for byte. All 311 rationally reconstructed contact tuples have the trace obstruction, while each individual archived cost passes the weaker signed-cost test on its reconstruction. The worst certified signed-support lower bound was \(1489/10000\). Passing one cost does not imply existence of all the matrix marginals. [Fixtures, reproduction and exact checks](weighted/Unequal-weights.md)

A trace-compatible generalization exists for rational weights \(c_i\). Make \(kc_i\) copies of each label, partition the \(3k\) rays into \(k\) triples, then merge the copies. Its law on original labels is exactly that of \(k\) independent determinant-sampled triples conditioned to have the prescribed occurrence counts. This explains the equal-nine rule as one member of a larger family. A \(3/4\) proof uniform in \(k\) would imply the unrestricted qutrit theorem. For the *unconditioned* single-triple law a monotone determinantal coupling gives exact simulation of the dephased input in every chosen basis, hence visibility \(1/4\) after Haar averaging. [Construction and scope](lift/Replication.md)

## Reproduction

Run the self-contained archive with assertions enabled, from any directory.

~~~sh
python3 -IS /absolute/path/to/verify_partition_lemma.pyz
~~~

For another exactly tight Gaussian-rational frame, the proposal generator takes nine unnormalized rays, each given as three integer real/imaginary pairs (clear denominators within each ray). It computes all four SDPs, attempts rational primal–dual enclosures, and emits a certificate only after verification. General floating-point frames can be explored directly with the conic solver. An arbitrary floating-point array does not by itself specify an exactly tight frame.

~~~sh
python3 sic/build_rational.py --rays rays.json --out bounds.json.gz
python3 -IS verify_partition_lemma.pyz --frame-certificate bounds.json.gz
~~~

The archive includes its exact arithmetic, interval checks, finite coefficient comparisons and compressed fixtures. Numerical search generators use NumPy, SciPy and Clarabel. They are unnecessary for replay. [Standalone verifier](verify_partition_lemma.pyz) · [Replay transcript](replay.txt) · [Package manifest](package.py)
