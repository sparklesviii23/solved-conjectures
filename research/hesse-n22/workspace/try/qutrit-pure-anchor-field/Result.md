# Pointwise dual search over the four geometry variables

**Numerical diagnostics at 0.79313.** For the [fixed pure-anchor score](../qutrit-pure-symmetric-cone/coeff.json), the [trace-product system](../qutrit-pure-anchor-trace-witness/Result.md) gives positive candidate residuals on the six sets of 512 sampled rows below. The matrices are reconstructed from positive parts of numerical dual blocks. If the total multiplier trace exceeds 5000 they are rescaled before recomputing the least eigenvalue. No primal feasibility statement is inferred. Some solvers reported NumericalError or returned very large multipliers. Even where all rows give positive estimates, no certified conclusion follows from this experiment.

| Geometry | Smallest reconstructed eigenvalue | Rescaled lists |
|---|---:|---:|
| [Both vertical coordinates zero and real transverse product](o.log) | 0.00325634 | 0 |
| [Equal coordinates and unit transverse magnitude](phase.log) | 0.00708470 | 83 |
| [Unequal coordinates allowed, product ±1](r.log) | 0.00525169 | 61 |
| [Equal coordinates and complex transverse disk](disk.log) | 0.00330625 | 88 |
| [All four variables](all.log) | 0.00809292 | 37 |
| [Boundary mixtures](edge.log) | 0.00051605 | 189 |

The first sample uses the nonnegative part of the real diameter. The two vertical coordinates are squared moduli and run to \(16/25\). All columns of the saved data follow the order of probe.py, ending in the reconstructed minimum and original total trace. The real products ±1 now have a separate [exact interval proof](../qutrit-pure-anchor-common-line/Result.md).

Replay using NumPy, SciPy and Clarabel.

~~~sh
export PYTHONPATH=../qutrit-pure-anchor-trace-witness:../qutrit-pure-anchor-free-pair:../qutrit-pure-quadratic-envelope:../qutrit-pure-anchor-envelope:../qutrit-anchor-game:../qutrit-coherent-anchor:../qutrit-six-adaptive-library
for s in o phase r disk all edge
do
  python probe.py "$s" 9 271
done
~~~
