# Determinant and low-degree completion tests

**Floating point.** [close6.py](close6.py) adds the scalar inequalities $0\le D\le 1$, $D\le 1-x$, $D\le(1-x)(1-y)$ for every permitted overlap or pair of overlaps of a unit Gram triple, plus the overlap range. Here $x,y$ are squared overlaps. Projecting the two neighbors off their common vertex gives the last bound by the two-dimensional Gram determinant. The scalar localizers multiply positive costs, and the unweighted part also uses local strategy blocks.

Two larger variants retain low-dimensional vector and normal blocks omitted by a size filter. Level 1 adds blocks with constant multiplier. Level 2 permits the additional geometry multipliers. The programs use the same moment recovery as [the baseline](../qutrit-six-pseudo/Result.md).

The unweighted cost-marked mean Gram determinant moved into $[0,1]$ in all three recovered functionals. The values were about 0.3724, 0.2448 and 0.2464. No fit gave a positive margin at 0.79313. This shows why an unphysical coordinate of a particular extended dual can be an unhelpful guide. It does not certify anything about all dual solutions or unrestricted frames.

[Scalar test](t0.log) · [Constant multiplier](t1.log) · [Extra multipliers](t2.log) · [Moments](probe.log)

## Replay

The last command alone after setup reads the stored multipliers. The full command list regenerates them. Use the existing numerical environment and sibling modules, with a macOS compiler for the scatter kernel.

~~~sh
export PYTHONPATH="../qutrit-support-descent:../qutrit-conditional-harmonics:../qutrit-aggregate-bases:../qutrit-beyond755:../qutrit-four-kernels:../qutrit-four-minors:../qutrit-independent-labels:../qutrit-four-gram:../qutrit-mean-fields:../qutrit-color-blocks:../qutrit-gram-stream:../qutrit-weight-five:../qutrit-weight-four:../qutrit-three-weights:../qutrit-anchor-lift:../qutrit-anchor-weights:../qutrit-nested-anchor:../qutrit-schur:../qutrit-gram-higher:../qutrit-cost-quadratic:../qutrit-trace-sos:../qutrit-cost-colors:../qutrit-distinct-triples:../qutrit-weighted-triples:../qutrit-projected-sos:../qutrit-tilted-bands"
export DYLIB=../qutrit-anchor-weights/scatter.dylib
cc -O3 -dynamiclib ../qutrit-anchor-weights/scatter.c -o "$DYLIB"
export CONTACTS=6
export PYTHONPATH=../qutrit-dual-autopsy:../qutrit-six-joint-moments:../qutrit-six-pseudo:$PYTHONPATH
export TOL=2e-8 IT=45
SAVE=t0 python close6.py 3 8 6 4
LEVEL=1 SAVE=t1 python close6.py 3 8 6 4
LEVEL=2 SAVE=t2 python close6.py 3 8 6 4
python ../qutrit-six-pseudo/probe.py t0 t1 t2
~~~
