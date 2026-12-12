# Five ordinary rows with one pure cost

**Numerical negative result.** The [four-ordinary-row method](../qutrit-pure-cost-exclusion/Result.md) certifies the six spectral slots of the five-outcome problem. This trial increases the number of ordinary rows to five. There are now seven spectral slots in the rank-two case and six cost labels. It does not settle either the seven-slot case or the six-outcome problem.

Keep the cost $Z$ of trace one and the resolution $B+\sum u_iP_i=I$ with $BZ=0$. On a uniformly ordered pair of distinct ordinary labels the conditional multiplier for the other weight changes from three to four. Thus, for example, $\mathbb E[4vY\mid X,u]=I-B-uX$. The bound for the sum of the three weights outside the chosen pair is now three. The lower localizing multiplier that required $u+v\ge s_{\min}-2$ in the earlier computation is absent. See [morewt.py](morewt.py) and [five.py](five.py).

At $V=79313/100000$ the [2.5](f2.5.log), [2](f2.log) and [2.8](f2.8.log) trials with specified sums $s=\sum u_i$ gave no usable positive margins. Such failures give no bound on projective simulation.

## Replay

Run in the numerical environment of the [earlier calculation](../qutrit-pure-gram/Result.md), with the compile command for macOS.

~~~sh
export PYTHONPATH="../qutrit-support-descent:../qutrit-conditional-harmonics:../qutrit-aggregate-bases:../qutrit-beyond755:../qutrit-four-kernels:../qutrit-four-minors:../qutrit-independent-labels:../qutrit-four-gram:../qutrit-mean-fields:../qutrit-color-blocks:../qutrit-gram-stream:../qutrit-weight-five:../qutrit-weight-four:../qutrit-three-weights:../qutrit-anchor-lift:../qutrit-anchor-weights:../qutrit-nested-anchor:../qutrit-schur:../qutrit-gram-higher:../qutrit-cost-quadratic:../qutrit-trace-sos:../qutrit-cost-colors:../qutrit-distinct-triples:../qutrit-weighted-triples:../qutrit-projected-sos:../qutrit-tilted-bands"
export DYLIB=../qutrit-anchor-weights/scatter.dylib
cc -O3 -dynamiclib ../qutrit-anchor-weights/scatter.c -o "$DYLIB"
export CONTACTS=6
export PYTHONPATH=../qutrit-six-orbit:$PYTHONPATH
export PYTHONPATH=../qutrit-pure-gram:$PYTHONPATH
for t in 2.5 2 2.8
do
  MD=min2 S=$t IT=53 SAVE=f$t python five.py 8
done
~~~
