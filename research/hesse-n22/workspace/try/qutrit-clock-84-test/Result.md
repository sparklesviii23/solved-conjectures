# The 84 qutrit clock bases at visibility 3/4

**The universal \(3/4\) question remains open. Hesse is ruled out as the worst frame for this library.** The smallest certified upper bound is \(0.772268\) on a near-reducible frame. That same exact frame has a clock-only simulator at \(0.752265\). The principal search logged 10,511 successful floating-point evaluations, including repeats. Its lowest value was \(0.771500991225\) on a numerically ill-conditioned frame. No certified frame fell below \(3/4\).

## Exact results

Each row refers to one fixed physical equal-weight nine-ray Parseval frame. Both endpoints of each enclosure below are certified on that same center. A number in the last column includes additional projective bases.

| Frame or family | Visibility from the 84 isotropic clock triples | Adding pair-plane bases |
|---|---:|---:|
| Cluster near a reducible frame | \([0.752265,\,0.772268]\) | |
| Stable \(3+2+2+1+1\) cluster | \([0.775677,\,0.775715]\) | |
| Three near-double clusters | \([0.774383,\,0.782031]\) | \(\ge 0.81232\) |
| Continuous phased SIC family | Exact minimum \((1+4\cos(\pi/9))/6\), approximately \(0.793128414\); exact maximum approximately \(0.801244447\) | |

Each separating certificate encloses an exactly Parseval frame, all 84 contrast polars and all their eigenlines. Columnwise maximization covers every deterministic labeling. For the three near-double clusters, 22 clock bases and 13 pair-plane bases suffice for the higher certified visibility. This exhibits a precise loss from restricting the available bases. The upper bounds apply only to the specified 84-clock library. [Adversarial search and rational upper certificates](search/Adversarial-84.md) · [Primal and repair certificates](cert/Primal-certificates.md)

The phased SIC result gives the full pointwise optimum through matching primal and dual formulas, including all singular completions. At \(3/4\) it extends to every physical complex equal-weight frame within maximum per-projector operator distance \(1/12000\) of any member of the family, allowing common rotations and corresponding label identifications. The simulation in this neighborhood uses the perturbed frame's own clock bases. The proof transports a stable subset of the SIC bases and corrects all effect errors by stochastic relabeling. The maximum required probability correction is \(37/6786\); the available reserve is at least \(4/711\). [Exact curve and overlap–Bargmann-phase triple test](theory/Clock-theory.md) · [Uniform neighborhood proof](theory/Tube.md)

The verifier also establishes clock-only balls at \(3/4\) around the three centers in the table, with respective radii \(10^{-16},10^{-12},10^{-7}\), and around a full-rank near-Hesse frame with radius \(10^{-6}\). Around a frozen jointly real center it proves a clock-only radius \(10^{-8}\) within real perturbations and a radius \(1/100\) for general complex perturbations using additional binary measurements. The numerical search treats singular contrasts by selecting one completion. The analytic SIC upper bound treats all completions, and the exact separating examples have no ambiguous triples. [Replay with the full list of checked bounds](replay.txt)

## What would settle the question

It suffices to prove the \(3/4\) inclusion for frames in which every triple is linearly independent. Every such triple has a unique polar factor with **three distinct eigenvalues**, and limits of passing frames still pass even when the limiting contrast admits extra completions. Combining these facts with density of full-spark finite unit-norm tight frames removes the need for separate global lower-bound proofs at singular contrasts. The reduction gives a single, explicit existential system over real algebraic coefficients: it is feasible exactly when the universal \(3/4\) assertion fails. [Proof and complete system](theory/Global-reduction.md) · [Cahill, Mixon and Strawn on density](https://doi.org/10.1137/16M1068773)

The search points to the approach to the reducible locus with several almost coinciding rays as the first case for that inequality. Their clock spectral gaps can be very small, and the independent-triple reduction supplies no uniform lower bound on those gaps. The algebraic support inequalities retain the directions in which the clusters split. On the certified stable partition the remaining visibility margin above \(3/4\) is confined to \([0.025677,0.025715]\). A global lower bound must control these splitting directions as well as the rest of the full-spark space. The proof for phased SICs and the search leave that step open. The unrestricted qutrit Hesse conjecture also remains unresolved by these results.

## Standalone replay

Run the [zero-dependency verifier](verify_clock_84.pyz) under Python with isolated mode and site loading disabled. The recorded replay ran from an empty directory and exited successfully. The Python code checks the rational bounds, matrices and interval inequalities. The proof notes supply the analytic implications for continuum families. [Replay transcript and SHA-256](replay.txt)

~~~sh
python3 -IS "/Users/vii/Projects/harness/proof-harness/hesse conjecture/try/qutrit-clock-84-test/verify_clock_84.pyz"
~~~
