# A restricted single-contact control

**Floating point.** This program replaces the pure cost in the [four-ordinary-slot calculation](../qutrit-pure-gram/Result.md) with an arbitrary cost complementary to a marked ray. Five ordinary slots remain. The conditional mean of $I-aZ-uX-4vY$ is zero. These tests use no triple of three ordinary labels.

The first run at $a=0.5$ used a collapsed interval and is discarded. The [0.7](a.7.log) and [0.9](a.9.log) degree-one runs returned no positive estimate. With the larger degree-two family, the run at 0.5 lost the search objective in the numerical rank test ([diagnostic](rank.log)). [0.7](m.7.log) and [0.95](m.95.log) gave no positive estimate. These are control failures. They imply no infeasibility theorem. The [marked calculation](../qutrit-six-marked-resolution/Result.md) also uses triples omitting the designated label.

Use the macOS numerical environment from [the six-contact calculation](../qutrit-support-descent/Six-seven.md).

~~~sh
export PYTHONPATH="../qutrit-support-descent:../qutrit-conditional-harmonics:../qutrit-aggregate-bases:../qutrit-beyond755:../qutrit-four-kernels:../qutrit-four-minors:../qutrit-independent-labels:../qutrit-four-gram:../qutrit-mean-fields:../qutrit-color-blocks:../qutrit-gram-stream:../qutrit-weight-five:../qutrit-weight-four:../qutrit-three-weights:../qutrit-anchor-lift:../qutrit-anchor-weights:../qutrit-nested-anchor:../qutrit-schur:../qutrit-gram-higher:../qutrit-cost-quadratic:../qutrit-trace-sos:../qutrit-cost-colors:../qutrit-distinct-triples:../qutrit-weighted-triples:../qutrit-projected-sos:../qutrit-tilted-bands"
export DYLIB=../qutrit-anchor-weights/scatter.dylib
cc -O3 -dynamiclib ../qutrit-anchor-weights/scatter.c -o "$DYLIB"
export CONTACTS=6
export PYTHONPATH=../qutrit-six-orbit:$PYTHONPATH
export PYTHONPATH=../qutrit-pure-gram:$PYTHONPATH
for a in .7 .9; do A=$a MD=min1 IT=42 python anchor.py 8; done
for a in .7 .95; do A=$a MD=min2 IT=50 python anchor.py 8; done
A=.5 MD=min2 IT=50 python anchor.py 8
~~~
