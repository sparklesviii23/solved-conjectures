# Correcting all assigned bases together

**Floating tests.** For each triple J take the fixed probability proportional to the squared Gram determinant times the product of the three resolution weights. For each label, average the assigned column projector conditionally on the label occurring, then compress that average to its orthogonal plane. The target is for all these two-dimensional matrices to be at most \(\alpha I\), \(\alpha=(1-v_H)/3\). This would give the [E sum bound](../qutrit-d2-biased-master/Result.md). The bases are shared by all costs and may use the whole frame. See [the corresponding exact local theorem](../qutrit-d2-hesse-response/Result.md).

[flow.py](flow.py) initializes with the polar bases. Each triple uses two equally weighted copies and independent six-parameter Cayley rotations. The objective is the sum of squares of the positive eigenvalue excesses with a target tightened by \(10^{-7}\). Opposite perturbations of the two copies break ties when needed. The success test uses the original target with numerical visibility tolerance \(10^{-8}\). The [derivative check and first tests](flow.log) include the flagged tetrahedron. Its polar rule starts near .724745 and the first-order search can stall there before a perturbation.

| Sample | Cases | Polar misses | After rotation | After fallback |
|---|---:|---:|---:|---:|
| [Examples, random frames, stored corpus](scores.csv) | 766 | 577 | 0 | 0 |
| [Additional atlas records](atlas.csv) | 9760 | 9457 | 0 | 0 |
| [Perturbations](paths.csv) | 1800 | 1779 | 8 | 0 |

The atlas weights are recovered by solving the resolution system in least squares. Across the 12,326 tests the maximum resolution residual was below \(2\cdot10^{-12}\), and the maximum unitarity entry error was below \(5\cdot10^{-15}\). These cases can overlap. They are not a covering.

All eight misses occurred for perturbations with scale \(10^{-6}\) of Hesse, where the tightened target can exceed the available gain. [balance.py](balance.py) independently starts at the polar bases and solves for a common isotropic compression on every mark. It uses a weighted least-norm right inverse of the projected Jacobian and then a Cayley rotation on each triple. Two Newton steps cleared each of these eight tests. This fallback can fail separately, particularly near the flagged tetrahedron. See [Newton results](balance.log) and [the summary audit](audit.log). [linear.py](linear.py) is an exploratory version using a quadratic upper bound for a single rotation, plus an optional second linear solve. Among 757 initial cases with a solvable system and 9760 atlas cases, the better of these two estimates passed strictly on 366 and 6734, respectively. It is weaker than applying the rotations.

Run the summary check from this directory. The remaining commands regenerate the numerical tests with NumPy, SciPy and Clarabel. They use the adjacent corpus and atlas data.

~~~sh
python3 -IS audit.py
export PYTHONPATH=../qutrit-d2-biased-master:../qutrit-volume-transport:../qutrit-anchor-game:../qutrit-coherent-anchor:../qutrit-six-adaptive-library
python3 flow.py all
python3 stress_flow.py 4
python3 balance.py
python3 audit.py
~~~
