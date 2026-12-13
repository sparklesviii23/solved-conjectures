# Higher eigenvalue floors for the column maximum

**Floating only.** This follows the [analytic seven-ray counterexample](../qutrit-d2-biased-master/Result.md), which covers all floors through .35 and powers from 1.5 to 2.5. The global critical floor remains unknown. No violation of N22 follows from failure of this sufficient condition.

The normalized M score divides by the positive mean of the determinant power. A relaxed measurement game provides a lower bound on the basis maximum, subject here to numerical solver error. [The completed batch](complete/report.csv) used nine joint searches per combination of floor .38, .40, .45 and determinant power 1.5, 2, 2.5. The [replay](audit.log) reads all 81 endpoints. Eight optimizers reported convergence, 16 hit the iteration limit and 57 stopped abnormally. The positive scores below were observed at feasible frames to numerical tolerance. No optimizer termination certifies a maximum.

| Floor | Power | Scores above 2e−6 | Largest | Saved data |
|---|---:|---:|---:|---|
| .38 | 1.5 | 5/9 | .001516015 | [eight rays](complete/10016.npz) |
| .38 | 2 | 1/9 | .000340033 | [nine rays](complete/10008.npz) |
| .40 | 1.5 | 2/9 | .000871016 | [eight rays](complete/10043.npz) |

The other six sets gave no positive score over that tolerance. The [symmetric family](cross.log) crosses zero near .383086, .377128 and .372526 at those powers in order. Thus the symmetric family alone misses some adverse frames. The [Hesse curvature calculation](hessian.log) eliminates the six infinitesimal basis rotations and two independent local price deviations per nonsingular triple. On the 28 frame and 27 bias directions, its largest estimated quadratic coefficient at power two is −.00207322. The calculation uses finite differences and supplies no certified neighborhood.

A preliminary 80-iteration batch stopped on a disk write. Its partial log is [high.log](high.log). All reported endpoints come from the separate 100-iteration [completed run](complete.log). First re-evaluate them, then optionally reproduce the searches with Python, NumPy, SciPy and Clarabel.

~~~sh
export PYTHONPATH=../qutrit-d2-biased-master:../qutrit-volume-transport:../qutrit-anchor-game:../qutrit-coherent-anchor:../qutrit-six-adaptive-library
python3 audit.py
python3 hessian.py
python3 search.py
python3 search.py complete 4 100
~~~
