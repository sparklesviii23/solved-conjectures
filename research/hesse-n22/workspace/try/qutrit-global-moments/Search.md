# Diagnostics after the unrestricted 147/200 certificate

**Floating point only.** All claims in this file concern numerical searches. Neither a positive fitted objective nor a failed search decides the unrestricted theorem. The [exact bound](../qutrit-weight-four/Result.md) remains available.

## Probability and trace moments

Use the notation of the [nine-slot reduction](../qutrit-three-weights/Result.md), in particular \(u_i=9p_i\), \(M=\sum p_i s_i\), \(m=\min_i s_i/M\). Consider
\[
 B=\tfrac19\sum_i u_i^2,\qquad J=\tfrac1{9M}\sum_i u_i^2 s_i.
\]
At prescribed B, a conditional mean for the remaining seven squares is \((9B-u^2-v^2)/7\). The analogous trace-weighted mean is \((9JM-u^2s_i-v^2s_j)/7\). The [implementation](variance.py) uses these conditional means and their one-index versions, and the inequality
\[
 9B-u^2-v^2-w^2\ \ge\ (9-u-v-w)^2/6
\]
from the six omitted contacts. At visibility .75 and m=.4 the [single moment scan](variance.log) had a positive objective at B=1 but lost it at 1.02, 1.1, 1.25, 1.5. The [joint scan](joint.log) had positive objectives at B=J equal to 1.1, 1.25, 1.5 and 2. At B=1.25 both J=.75 and J=1.5 had positive margins while J=1 lost its margin. These are isolated samples. In particular interpolation between them is unjustified because B and J multiply fitted variables. A [linear test](direct.py) with new single-contact terms \(u^2s_i-Xus_i\) and optionally \((u^2-Y)M\) failed to give a separating half-plane at the [six chosen points](fast.log).

For the [unconditioned quartic trial](../qutrit-dual-weights/probe.log) with m=.4 and visibility .75, we also recovered the [numerical dual](../qutrit-dual-weights/probe.txt). Each row lists one ordered weight monomial, its value, its first two overlap moments and either the directed cost or the third overlap moment. These are linear functionals on the selected polynomial coordinates. Missing or dependent rows can give arbitrary outputs outside the selected span. Even on that span these data need not be moments of a physical frame. In particular the entries around B=1.595 and J=1.127 motivate new tests, without giving a counterexample.

## Other relaxations

* [Quartic scan](../qutrit-weight-four/near.log) and [side degrees](../qutrit-weight-four/try.log). The unrestricted objective vanished at .7375 using main degree 10, and at .74 with degree 10 or 12. Increasing selected side degrees did not recover .74.
* [Fifth-degree tests](../qutrit-weight-five/quint.py) extend the centered terms through total degree five. Both [level 0](../qutrit-weight-five/q50.log) and [level 1](../qutrit-weight-five/q.74-1-10.log) lost the objective at .74. A larger run was stopped for memory use after allocating [534 million dense entries](../qutrit-weight-five/resource.log). The [streaming implementation](../qutrit-gram-stream/stream.py) stores sparse coefficients and forms one dense contribution at a time. Its [control run](../qutrit-gram-stream/base.log) reproduced the positive .73 cubic objective.
* [Rational weights](../qutrit-rational-weight/rational.py) divide centered ordered terms by factors \(1+\rho u,1+\rho v\). The local tests clear denominators by multiplying by the positive product over all three slots. With the chosen smaller numerator family [all trials](../qutrit-rational-weight/trials.log) lost their margins.
* [Conditional kernels](../qutrit-weight-kernels/cov.py) add sums over ordered neighbors of a pivot, restoring the missing diagonal once by distributing it over seven third slots. The test families include squared matrix sums against \(A_i\) or \(s_i(I-P_i)-A_i\), centered overlap kernels on the full space or the orthogonal plane, and the inequality \((\sum_j u_j h_j P_j)^2\preceq3\sum_j u_j h_j^2P_j\) for real \(h_j\). The latter follows by compression of a diagonal matrix through the frame isometry, with zero at the pivot. The [trials](../qutrit-weight-kernels/pilot.log) lost the objective at .7375, .74 and .75.
* [Two trace classes](../qutrit-color-blocks/colors.py) use distinct coefficients on the first two labels according to trace class and one local cone per triple pattern. A [blockwise solver](../qutrit-color-blocks/solver.py) reproduced the [.73 control](../qutrit-color-blocks/base.log). The [mixed run](../qutrit-color-blocks/mixed.log) at .75 used the intervals [.4,.85] and [.85,4] and lost the objective.
* [Trace products](../qutrit-trace-products/squares.py) multiply some of the conditional terms by a first or second trace and add tests weighted by distances to upper or lower trace bounds. The [first run](../qutrit-trace-products/pilot.log) at .75 and m=.4 lost its objective.

## Numerical replay

Use NumPy, SciPy, highspy and Clarabel. Start in a scratch copy of this directory and retain the sibling directories. The scripts use an optional macOS scatter routine. On other platforms omit the compiler line and unset DYLIB, including the assignments in the scripts. Allow substantial memory and time. The stopped allocation is deliberately omitted.

~~~sh
export PYTHONPATH=../qutrit-color-blocks:../qutrit-gram-stream:../qutrit-weight-five:../qutrit-weight-four:../qutrit-three-weights:../qutrit-anchor-lift:../qutrit-anchor-weights:../qutrit-nested-anchor:../qutrit-schur:../qutrit-gram-higher:../qutrit-cost-quadratic:../qutrit-trace-sos:../qutrit-cost-colors:../qutrit-distinct-triples:../qutrit-weighted-triples:../qutrit-projected-sos:../qutrit-tilted-bands
cc -O3 -dynamiclib ../qutrit-anchor-weights/scatter.c -o ../qutrit-anchor-weights/scatter.dylib
export DYLIB=../qutrit-anchor-weights/scatter.dylib
sh variance.sh
sh joint.sh
sh fast.sh
(cd ../qutrit-dual-weights && TOP=.4 SAVE=probe IT=75 python dual.py .75 .4 && python read.py probe.npz)
(cd ../qutrit-weight-four && sh near.sh && sh try.sh)
(cd ../qutrit-weight-five && for n in 0 1; do IT=100 TOL=1e-10 LEVEL=$n SAVE=attempt$n python quint.py 2 0 .74 .4 10 8 6 2; done)
(cd ../qutrit-gram-stream && IT=95 SAVE=base python run.py 2 0 .73 .4 10 8 6 2)
(cd ../qutrit-rational-weight && sh trials.sh)
(cd ../qutrit-weight-kernels && sh pilot.sh)
(cd ../qutrit-color-blocks && SAVE=base python solver.py && SAVE=mixed IT=75 python colors.py .75 .4 .85 4 10 8 6 1)
(cd ../qutrit-trace-products && SAVE=pilot LEVEL=0 TOP=.4 python squares.py .75 .4 10 8 6)
~~~
