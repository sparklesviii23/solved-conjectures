# Qutrit volume-polar majorant and unrestricted visibility sweep

**The pair-data bridge passes both Hesse tests. The best gap-free unrestricted bound certified in this run is \(177/250=0.708\).** A squared-overlap moment of the frame and a directed second cost moment in each row supply information absent from a single triple. The resulting polynomial majorant uses the ordinary, equal-weight polar. The new construction did not require fitting a weighted-polar analogue.

| Hesse fixture, per unit cost trace | Sharp local envelope, interval | Contracted pair-data majorant | Required upper budget |
|---|---:|---:|---:|
| Isotropic | \((0.06895,0.06896)\) | \(179/2250=0.079555\ldots\) | \(1/12\) |
| Secondary eigenvalue \(79/200\) | \((0.07460,0.07461)\) | \(1463/18000=0.081277\ldots\) | \(1/12\) |

The majorant values are exact scores of the explicit rational polynomial. Neither is asserted optimal among polynomials. Multiplying each row by an arbitrary positive trace preserves the tests. On the normalized mixed fixture the resulting total surplus is \(37/6000\) at \(3/4\). [Polynomial, proof and exact coefficients](spectral/Polynomial.md) · [Pair-profile consumer](profiles/joint.py)

## Why the extra moments matter

A universal majorant of the *local* sharp envelope using only the four geometric scalars, two directed costs and their pivot trace cannot meet the Hesse budget. On each relevant Hesse triple, a rank-one cost can reproduce those inputs and incur larger leakage. Any such majorant scores above \(0.13488\) at isotropy and \(0.13390\) on the mixed fixture. Even allowing the cost determinant, the stated class using only first moments in the nonincident overlap and triple determinant scores above \(0.08431\) on mixed Hesse. [Exact obstructions](obstruction/Obstruction.md)

The positive construction first certifies a local polynomial with the normalized complementary determinant \(d_i\) retained. It then eliminates that variable after using the constraint that a **single cost matrix generates the entire row**. With \(p_{ij}=a_{ij}/s_i\), the pair observables give
\[
 E=\sum_{jk}c_jc_k x_{jk}^2-\tfrac32,\qquad
 \hat d_i=1-2\sum_jc_jp_{ij}^2,\qquad
 |d_i-\hat d_i|\le2\sqrt E .
\]
After an explicit polynomial replacement, all terms contract into pair sums and products of row sums. There are no remaining triple variables in the frame-level test. The code enforces the inequality on the full local physical domain using a trivial PSD bound away from the selected data and outward interval arithmetic on the remaining boxes. The second moments are essential to this construction. [Contraction and interval certificate](spectral/Polynomial.md) · [Simpler spectrum-free polynomial](construction/Contractible-majorant.md)

**A continuous family is covered at \(3/4\) for every cost orientation.** For all \(|t|=1\), take the nine cyclic shifts and cube-root phases of \((0,1,-t)/\sqrt2\). The actual conditional volume-polar leakage operator has largest eigenvalue at most \(981/12500=0.07848<1/12\) at every label. This allows arbitrary, independently varying spectra, traces and eigendirections. The reference ensemble continues to pass for matched contact rays within operator distance \(17/2000\). The proof uses the new isotropic polynomial bound on fluctuating transversal triples and an exact Fourier calculation for their missing-coordinate components. [Full phase-family theorem](spectral/Phase-family.md)

## Global sweep

Here \(m=\min_i s_i\) after normalizing \(\sum_i c_i s_i=3\). Intervals in the middle column are proved for **every** physical tuple at those values of \(m\). The last column is the complement of the replayed trace-only coverage. Additional geometry and spectra can certify individual tuples anywhere in those gaps.

| Trial visibility | Certified \(m\) bands | Remaining in trace-only test |
|---|---|---|
| \(3/4\) | \([0,0.19539]\) | \((0.19539,1]\) |
| \(0.735\) | \([0,0.23859]\) | \((0.23859,1]\) |
| \(0.725\) | \([0,0.27301]\cup[0.945,1]\) | \((0.27301,0.945)\) |
| \(0.715\) | \([0,0.31096]\cup[0.69,1]\) | \((0.31096,0.69)\) |
| \(177/250\) | \([0,1]\) | Empty |

The low-trace gains come from rational distinguished-label collision bounds. The high-trace gains come from conditional-pair and trace-slope certificates. The moment-based volume cut, optimized conditional pair with retained default credit, and planted complementary-qubit branch are evaluated on the same data. The archived gap-free proof continues to use its selected combination of earlier strategies. No global Bernstein table coupling the new squared moments across all admissible frames was certified. [Exact table coverage and provenance](profiles/Sweep.md)

Both sources of slack are visible. On the explicit \(e=2/5\) control the unsplit polynomial penalizes a small change in directed costs and exceeds the budget for every \(m\), although the true volume-polar branch passes. At \(m=1\) every pair-normal and planted-contact-axis basis fails on those same costs even after optimizing labels. That frame is handled separately by the Hesse geometry gates. On other frames the profile engine still needs joint control of the row second moments and \(E\). The finite sweep does not establish a true worst visibility in the uncovered intervals or a counterexample to \(3/4\). [Exact control](obstruction/Obstruction.md)

## Replay

From an empty directory run the [standalone standard-library verifier](verify_polar_majorant.pyz).

~~~sh
python3 -IS "/Users/vii/Projects/harness/proof-harness/hesse conjecture/try/polar-majorant-075/verify_polar_majorant.pyz"
~~~

Default mode includes the unchanged unrestricted certificate. The optional flag \(\texttt{--new-only}\) skips that archived proof. [Full replay transcript](full-replay.txt)
