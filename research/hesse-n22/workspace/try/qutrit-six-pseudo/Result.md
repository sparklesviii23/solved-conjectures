# Dual diagnostics on the six-contact test

**Floating point.** [get.py](get.py) recovers dual functionals of three failed fits at 0.79313 using the [dual recovery routine](../qutrit-dual-autopsy/Result.md). [probe.py](probe.py) evaluates some monomials in the triple layer, with and without local weights. Here $u_i$ sums to nine, $s_i=\operatorname{tr}A_i$, $D$ denotes the Gram determinant and the constant matrix marks a cost trace. On a physical distribution the unweighted average of $D$ against $s_i$ would belong to $[0,1]$ because $s_i$ is nonnegative.

The [basic fit](a.log) returned a functional whose unweighted ratio is about 6.2933. The [joint moment fit](hj.log) with $\sum u_i^2/9=1.8$ and $\sum u_i^2s_i/\sum u_i s_i=1.5$ returned about 225.79. The [larger fit](b.log) gave about 0.2694, within the physical range for this statistic. See [measurements](probe.log). The first two extended functionals cannot represent actual frame statistics. Rows outside the span tested by the program are nonunique. These values do not show that every functional defining a zero dual bound must violate the determinant range.

The [direct localizer test](../qutrit-six-closures/Result.md) restores the range without producing a positive margin. None of the saved numerical multipliers is used as an exact infeasibility certificate.

## Replay

The last command alone after setup uses the stored compressed output. To regenerate all of it use the sibling modules of the six-contact experiments with the numerical research Python environment. The compiler command is for macOS.

~~~sh
export PYTHONPATH="../qutrit-support-descent:../qutrit-conditional-harmonics:../qutrit-aggregate-bases:../qutrit-beyond755:../qutrit-four-kernels:../qutrit-four-minors:../qutrit-independent-labels:../qutrit-four-gram:../qutrit-mean-fields:../qutrit-color-blocks:../qutrit-gram-stream:../qutrit-weight-five:../qutrit-weight-four:../qutrit-three-weights:../qutrit-anchor-lift:../qutrit-anchor-weights:../qutrit-nested-anchor:../qutrit-schur:../qutrit-gram-higher:../qutrit-cost-quadratic:../qutrit-trace-sos:../qutrit-cost-colors:../qutrit-distinct-triples:../qutrit-weighted-triples:../qutrit-projected-sos:../qutrit-tilted-bands"
export DYLIB=../qutrit-anchor-weights/scatter.dylib
cc -O3 -dynamiclib ../qutrit-anchor-weights/scatter.c -o "$DYLIB"
export CONTACTS=6
export PYTHONPATH=../qutrit-dual-autopsy:../qutrit-six-joint-moments:../qutrit-six-pseudo:$PYTHONPATH
export TOL=2e-8 IT=45
SAVE=a python get.py 3 8 6 4
INC=1 H=1.8 J=1.5 SAVE=hj python get.py 3 8 6 4
SAVE=b python get.py 4 8 6 6
python probe.py a hj b
~~~
