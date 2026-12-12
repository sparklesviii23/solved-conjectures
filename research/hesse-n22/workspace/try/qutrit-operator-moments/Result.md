# Tests of matrix-valued witnesses for independent draws

**Floating-point negative result.** None of the tested families gave the required sign. These sampled fits supply neither an impossibility proof nor a counterexample to Hesse. In particular failure even at $0.75$ reflects the restricted search. The [unrestricted 0.762 theorem](../qutrit-conditional-harmonics/Result.md) uses additional labels and constraints.

## Question

Fix contact data $P_i,A_i$ with $A_i\succeq 0$ supported on $I-P_i$. Draw three labels independently from a resolution of $I/3$. Can one find a matrix $M_i$ on each marked plane, as a function of the ordered rays, with nonnegative conditional expectation and with $\sum_i\operatorname{tr}(A_i M_i)\le0$ on every losing triple? A strict margin or an equality argument would be needed for a proof.

[family.py](family.py) combines terms of conditional mean zero from the first moment with positive matrix kernels. [spin.py](spin.py) builds the two-row features from symmetric powers on the plane. Products with shifted powers of the squared overlap give the radial terms. In the sharp runs the positive blocks are restricted to numerical nullspaces at Hesse. The fit imposes approximate values and first-order constraints at the four Hesse patterns. For an independent triple the reference value is the compression of $\alpha I-R_i$, where $R_i$ is the polar column projection. The other three patterns use zero. Finite differences and a numerical rank cutoff enter these constraints.

[oracle.py](oracle.py) maximizes the marked sum for each fixed geometry. It imposes total trace one, positivity of the three costs, the six binary tests and the dual constraint for the three balanced effects. The latter uses a common traceless Hermitian matrix and three scalar offsets of sum zero. [learn.py](learn.py) adds cuts at detected violations. [equalcost.py](equalcost.py) instead fixes all three traces to $1/3$ and adds scalar second and third moment terms. A separate pair of runs replaces the Hesse tangencies by a requested unit margin, bounding each coefficient by 2000.

## Results

The sample contained 90 triples, including equal overlaps, repeated labels and perturbed Hesse patterns. Each row in the iteration logs gives the iteration, cumulative cuts, **previous** regularized objective, number of returned oracle values, largest violation with sample index and residual estimate, and elapsed seconds. The figures below use the largest reported value on the final iteration.

| Experiment | Last maximum |
|---|---:|
| [4,5,1 sharp](spin-final.log) | 0.31122 |
| [6,8,2 sharp](largespin-final.log) | 0.08016 |
| [4,5,1 sharp, equal traces](ec-final.log) | 0.00724 |
| [4,5,1 unit margin at 0.75](open.75-final.log) | 1.00000 |
| [4,5,1 unit margin at 0.78](open.78-final.log) | 1.00000 |

The last two fits recovered approximately the trivial slack. They printed the shapes and trace allocations with appreciable weights in the last numerical dual solution. The changing samples and local trace allocations need not be consistent with a single global frame. The [seven-ray obstruction](../qutrit-directional-columns/Result.md) is a separate exact result for a stronger, per-column requirement.

## Replay

Run in this directory with NumPy, SciPy, CVXPY and Clarabel. Solver versions may change the intermediate cuts.

~~~sh
python spin.py 4 5 1 50 16
python spin.py 6 8 2 50 24
python equalcost.py 4 5 1 50 16
for v in .75 .78
do
  VS=$v CAP=2000 PEN=1e-6 TOL=.01 python spin.py 4 5 1 50 16 0
done
~~~
