# Qutrit joint signed-STAR profile at 143/200

**The certified unrestricted lower bound is \(v_3\ge177/250=0.708\).** The \(0.715\) interval still has a gap. The new trace-only tables moved its left endpoint from \(0.32\) to \(0.3204\) and its right endpoint from \(0.66\) to \(0.634\). No physical counterexample was found.

Here \(m\) is the minimum normalized Helstrom cost trace, \(w_i=c_i/3\), \(\sum_iw_iP_i=I/3\), and \(\sum_iw_is_i=1\).

| Trial visibility | Closed intervals certified for every admissible tuple | Open interval in the trace-only proof |
|---|---|---|
| \(177/250\) | \([0,1]\) | Empty |
| \(143/200\) | \([0,801/2500]\cup[317/500,1]\) | \((801/2500,317/500)\) |
| \(29/40\) | \([0,27301/100000]\cup[233/250,1]\) | \((27301/100000,233/250)\) |

The \(29/40\) entry is inherited. Its stretch search was conditional on closing \(143/200\). No new obstruction at \(29/40\) was tested. The previously proved all-trace nine-contact box there is \(991/3000\le c_i\le1009/3000\). The archived physical tuple at \(m=63/100\) still obstructs the binary, optimized conditional-pair with a fixed normal report per pivot, and switched planted-qubit tests there. On this tuple the latter two maxima are already at most \(-1097/100000\) and \(-37/2500\) at \(143/200\). For every fixed strategy the score is \(((1-v)/3)\) times its nonnegative assigned trace sum minus its cost, so the same upper bounds persist at \(29/40\), including after maximizing within those classes. This is an inherited obstruction to those tests. The complete portfolio at \(29/40\) has no certified failure in this run. [Archived physical tuple and exact scores](../qutrit-moment-profile/Result.md)

## What the joint certificate establishes

**Every fivefold gap in the sorted cost traces passes at \(143/200\).** Let \(s_1\le\cdots\le s_n\) be a physical contact tuple. If \(s_{k+1}\ge5s_k\) for any index, the result holds for every weight, ray geometry and cost rank, at every minimum trace. The strategy samples a high-trace label as the normal and relabels all high-group plane outputs to the minimum-trace label. Under binary failure, its guaranteed surplus is at least \((28015350199/3006592000000)m>0.009m\) throughout the inherited middle interval. Its proof is a quadratic maximization over eigenvalues and is included in the standalone archive. [Fivefold theorem and exact derivation](obstruction/Fivefold.md)

A separate single-pivot calculation also covers profiles with no large adjacent trace gap. If one label can be chosen so that the weighted excess of every other trace adds up to at most \(7/100\), in units of the minimum trace, the tuple passes for every geometry and every \(m\). This includes the case of one exceptional high trace and arbitrarily weighted equal others. Two rational endpoint checks give a surplus greater than \(87m/10000\) in the inherited middle. [Supplemental proof and standalone check](obstruction/One-pivot.md)

The new kernel combines the signed STAR recovery polynomial with the optimized paired plane, the conditional default credit and the switched planted-qubit surplus on the same labeled edge. It also evaluates the full three-dimensional binary tests when the common cost Gram is known. At Gate 0 the fixed strategy weights \((192,6,1,1)/200\) give a certified surplus of at least \(317/25000\) on every fixture and \(367/20000\) on the central \(m=63/100\) tuple. The trace-profile solver also passed its own gate with its more conservative lower bound. Its continuum tables use outer pair domains. Exact shared three-dimensional determinant constraints were evaluated on the common-data fixtures and on the virtual obstruction, but a single global determinant-constrained table covering the middle interval was not obtained. [Joint formulas and fixture results](joint/Star-pair-kernel.md)

The new trace tables cover all admissible support sizes. The strongest lower table reaches \(801/2500\) in 100 cells and 79,416 pair vertices. The strongest upper table covers \([317/500,319/500]\) in 192 cells and 267,360 pair vertices using the necessary binary inequality on the line perpendicular to both rays. Together with the tables on \([637/1000,643/1000]\) and \([321/500,33/50]\), it connects directly to the inherited high tail. Separate distinguished-slot LPs certified both low-weight placements on the upper band. The two high-weight offset-only attempts failed a row inequality. A support-multiplier adjustment gave the all-support table used above. Coarse proposal runs tiled the prior gap \([0.32,0.66]\) in nine intervals. Rejected fits supply no continuum infeasibility proof. [Band checks and rejected continuations](bands/Gap-0715.md) · [Tiled search diagnostics](bands/tiling/summary.txt)

There is a stronger result on the *geometries* behind the seven fixtures. Inside explicit neighborhoods of their weights and squared overlaps, \(143/200\) passes across the whole middle interval for **arbitrary physical complementary costs**. For example, the central geometry permits every \(w_i\) and off-diagonal \(x_{ij}\) to change by at most \(10^{-5}\). Under binary failure its signed STAR surplus remains at least \(17733/10^7\). The proof keeps the signed terms in a single Hermitian row operator and bounds its least eigenvalue on the complementary plane. The inherited tails complete the trace interval for each of these geometric neighborhoods. [All-cost neighborhood proof](geometry/Geometry.md)

The arbitrary-cost result also extends to an entire family specified solely by the weights. One of nine weights can range throughout \([0,1/3]\) whenever the other eight are each within \(1/1000\) of their mean. This family has every trace covered, including its strongly unequal-weight members. On three subintervals of the distinguished weight the tolerance increases to \(1/300\). The middle-interval proof checks 73 rational supporting-plane cells. A separate ten-slot refinement also covers profiles with several large weights. It applies when the original weights can be divided into ten identical-ray copies whose individual weights lie in \([191/2000,209/2000]\), and gives a row surplus of at least \(6799/50000000\) for every trace. [Eight regular weights and one arbitrary weight](geometry/outlier/Outliers.md)

## What still blocks unrestricted coverage

At \(m=1617/5000\), an exact two-type pair distribution drives the fixed Gate 0 mixture below \(-127/50000\) while obeying the two Parseval row identities and the pinched binary tests. It is **nonphysical**. Five B labels have mutual squared overlap \(5/8\), yet all five directed costs from an A pivot vanish. A physical row must give these five costs a sum of at least \(3/16\), by the spectral-tail inequality in the obstruction note. Imposing the shared cost determinant across pairs gives a second, independent contradiction. A separate rational dual certificate proves that this measure uniquely minimizes the specified fixed-mixture surrogate on its 10,032-atom grid. All nonbasic reduced costs exceed \(1/500000\). Optimality here is specific to the finite pinched model and the chosen mixture. [Exact atoms, masses and exclusion proof](obstruction/Obstruction.md) · [Finite-LP dual certificate](obstruction/Finite-LP.md)

A reusable constraint for the remaining interval is, for any five-label set \(T\),
\[
 2\sum_{j\in T}p_{ij}\ \ge\ \lambda_{\min}\bigl((x_{jk})_{j,k\in T}\bigr).
\]
The weighted form bounds the entire Gram eigenvalue tail after the four largest eigenvalues. Its affine version uses only directed first moments and squared-overlap deviations on \(T\). It cuts out the entire displayed example, including perturbations. The high-ratio conditional-pair estimate also proves a strict surplus of at least \(28283m/3600000\) for a class containing the example’s weights and traces, independently of its geometry. At the exhibited two-type weights and traces, the cross-group spectral bound forces mean squared overlap among distinct high-group rays to exceed \(23/24\). Consequently every measure in the specified finite grid is incompatible with physical binary failure, including measures supported on atoms other than the minimizing seven. The open step is to certify a positive joint lower bound, or exclude all simultaneous failures, on the remaining middle-interval profiles. They have irregular weights, every adjacent trace ratio is below five, and the weighted trace excess outside each single pivot exceeds \(7/100\). Fixture checks and removal of this particular relaxation artifact do not establish that implication.

## Replay

Run the archive by absolute path from an empty directory:

~~~sh
python3 -IS "/Users/vii/Projects/harness/proof-harness/hesse conjecture/try/qutrit-star-joint-0715/verify_star_joint_0715.pyz"
~~~

The archive contains the frozen prior certificate, eleven exact trace tables, all seven Gate 0 fixtures, the all-cost geometry, weight-family and fivefold trace checks, the virtual-measure and finite-dual verifiers, and the high-group overlap cut. The transcript records the SHA-256 hash and exit status of the immutable archive. [Standalone archive](verify_star_joint_0715.pyz) · [Full replay transcript](full-replay.txt)
