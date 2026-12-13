# Fitting the simultaneous-column polynomial

**Numerical discovery.** The proof for one recovered coefficient vector is [separate](../qutrit-uniform-volume-certificate/Result.md). All results in this directory use floating point. Logs whose filenames include “proof” are stress tests only.

For three rays let $x_i$ be the squared overlaps, $D$ the determinant, $T=4+4\cos(\pi/9)$ and $g_*$ the largest simultaneous squared column fidelity. [cloud.py](cloud.py) fits $g_*$ by searching the weighted nuclear norm. This supplies approximate targets $D^2(9g_*-T)$, including singular and symmetric geometries. See [7,645 initial geometries](init.log) and [59,472 wider tests](wide.log). The numerical spread between primal and dual estimates reached about 0.000374 in the logged normalization.

[fit.py](fit.py) forms linear conditions for a polynomial with known expectation. It enforces contact values and derivatives on the Hesse shapes and at repeated indices. The [small feature set](run3.log) was infeasible in this run. The two larger sets [4](run4.log) and [6](run6.log) fit the initial sample. On the [wider set](check.log) they had 149 and 236 negative gaps, respectively. A second fit to the larger sample also failed in continuous minimization, with [60 misses](a4.log) and [132 misses](a6.log) in 350 starts each.

[refine.py](refine.py) alternates linear programming with adversarial searches. Its margin term on the finite sample is
$$
 \sum_i(1-J_i)(x_i-1/4)^2+2D(D-3/8)^2 .
$$
The inner search uses half the determinant penalty for generating additional points. The resulting [first](tight4.log) and [second](tight6.log) fits with gain 0.0002 gave no misses among [1,500](proof4.log) and [1,500](proof6.log) starts. Increasing the required gain on the first feature set failed numerically at [0.05](direct05.log) and [0.01](direct01.log). The [0.005 run](direct005.log) supplied the coefficient vector rounded to $10^{-9}$ for independent reconstruction. On the second feature set [0.025](high025.log) was infeasible in this run, while [0.01](high01.log) gave another candidate. The infeasibility reports concern these sampled programs.

An early C++ interpolation test called the standard floating-point interpolation overload when an integer interpolation was intended. That scan was discarded. The replacement names the integer operation explicitly. The [independent Python verifier](../qutrit-uniform-volume-certificate/replay.py) redistributes no rounding errors from that search. It checks each final interpolation node and the complete subdivision.

To reproduce the searches with NumPy, SciPy and the sibling modules, use the following commands. Solver and platform differences can change the active constraints.

~~~sh
export PYTHONPATH=../qutrit-volume-uniform:../qutrit-volume-transport:../qutrit-anchor-game:../qutrit-coherent-anchor:../qutrit-six-adaptive-library
python cloud.py 13 703 init >init.log
python cloud.py 16 4321 wide >wide.log
python fit.py init run3 3 2 1 >run3.log
python fit.py init run4 4 3 2 >run4.log
python fit.py init run6 6 4 2 >run6.log
python stress.py wide run4 run6 >check.log
for k in 4 6;do
    python coarse.py run$k wide solid$k .001 >solid$k.log
    python adverse.py solid$k 350 >a$k.log
    python refine.py solid$k wide tight$k .001 22 .0002 >tight$k.log
    python adverse.py tight$k 1500 >proof$k.log
done
python poly.py >poly.log
for c in 05 01 005;do python refine.py solid4 wide direct$c .001 22 0.$c >direct$c.log;tail -1 direct$c.log;done
for c in 025 01;do python refine.py solid6 wide high$c .001 22 0.$c >high$c.log;tail -1 high$c.log;done
~~~

To extract the archived input, run

~~~sh
python - <<'PY'
import numpy as np, json
d=np.load('direct005.npz')
open('rounded.json','w').write(json.dumps({str(i):round(float(a)*1.e9) for i,a in enumerate(d['coef']) if a})+'\n')
PY
~~~
