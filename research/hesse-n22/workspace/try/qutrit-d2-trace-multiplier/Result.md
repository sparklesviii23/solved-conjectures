# A quadratic price multiplier for the determinant sum

**Floating only.** For the [three-label games](../qutrit-d2-biased-master/Result.md), let S be the sum of the three trace prices and L the minimum adjusted sum of costs over an ordered orthonormal basis. This experiment asks whether
\[
  \mathbb E[D^k S L]\le0 .
\]
This is a separate sufficient condition. It gives the local upper-bound search access to quadratic price terms and does not establish either earlier sum conjecture. Scores divide by \(\mathbb E[D^k S^2]\) for comparison.

[The 33 joint searches](double/report.csv) gave a largest normalized score about \(1.002\times10^{-9}\). Ten reported convergence, eight hit the iteration limit and 15 ended abnormally. Each of the powers 1.5, 2, 2.5 was tested from eleven initializations. See [derivative checks](grad.log), [run log](double.log) and [endpoint replay](audit.log).

[The homogeneous fit](pilot.log) and [the equal-price fit](quadratic.log) attempted a local majorant of the weighted minimum with globally nonpositive expectation. They use the conditional cost Grams, trace sum one, and cuts obtained by optimizing the three dual offsets together with the costs. Concavity of the local minimum gives lower estimates on lines between cuts. Separation is heuristic. The last finite LP values correspond to visibilities .74943045 and .76569265. Both missed the target and still had adverse rows. These values establish no universal bound or obstruction. The audit checks the stored cuts and recomputes all 33 endpoints.

Run in this directory with Python 3.11+, NumPy, SciPy and Clarabel. First inspect the saved records. The remaining commands regenerate the exploratory fits.

~~~sh
export PYTHONPATH=../qutrit-d2-local-majorant:../qutrit-d2-biased-master:../qutrit-volume-transport:../qutrit-iid-global-mean:../qutrit-iid-cost-grams:../qutrit-matrix-game-six:../qutrit-pure-anchor-envelope:../qutrit-anchor-game:../qutrit-coherent-anchor:../qutrit-six-adaptive-library
python3 audit.py
python3 powers.py
python3 powers.py double 2 80 6300 2
python3 homogeneous.py pilot 22 7 2
python3 equal.py quadratic 22 7 2
~~~
