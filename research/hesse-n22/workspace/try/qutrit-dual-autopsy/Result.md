# Recovering the dual multipliers of the two failed 0.764 searches

**Floating-point discovery.** The original search archives saved the signed coefficients and primal Gram iterates. These reruns also saved the dual multipliers. The [separate rational certificates](../qutrit-dual-certificate/Result.md) turn the numerical output into exact zero-optimum results for the two fixed programs.

The sign convention here is $C^\top w=e_\delta$ and $B^\top w+\eta I\succeq 0$ in each block. The trace caps of the numerical optimizer allow a small positive price $\eta$. [solver.py](solver.py) retains the multipliers at the best iteration, the row permutation, scaling and the elimination map. [recover.py](recover.py) solves for the equality multipliers lost during nullspace elimination and maps the solution back to the full input coordinates. Discarded rows have multiplier zero. Evaluations outside the program span can therefore be arbitrary.

* The [pair harmonic run](p.log) gave a maximum equality residual about $6.86\cdot10^{-7}$, with [unscaled output](p.json.gz).
* The [fifth-draw run](f.log) gave about $5.90\cdot10^{-5}$, with [unscaled output](f.json.gz).

These are initial estimates only. The exact verifications require zero equality residual, zero trace price and all full matrices positive semidefinite. The two rows of results here have none of those guarantees on their own.

## Replay

From this directory use the numerical environment of the [pair-harmonic search](../qutrit-pair-harmonics/Result.md), including the compiled scatter library in that experiment, and add two siblings to the module path. To inspect the supplied multipliers skip the first two Python calls.

~~~sh
export PYTHONPATH=../qutrit-pair-harmonics:../qutrit-fifth-draw:$PYTHONPATH
SAVE=p IT=60 TOL=2e-7 python extract.py p
SAVE=f IT=60 TOL=2e-7 python extract.py f
for t in p f; do
    python moments.py "$t"
    python design.py "$t"
done
~~~

[moments.py](moments.py) uses the projected triple arrays. [design.py](design.py) sums over equality partitions including repeated draws. [diagnostic.log](diagnostic.log) gives the initial moment estimates. They suggest a defect near 0.055 for the linear mark. Conditional averages for individual monomials can have no physical significance outside the tested span. The companion exact proof checks membership for every term in the fourth-power and band arguments.
