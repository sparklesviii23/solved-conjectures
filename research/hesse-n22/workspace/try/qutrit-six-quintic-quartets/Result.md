# Higher phase charges and a partial degree-five quartet test

**Numerical negative results.** Both searches used six contacts, arbitrary complementary costs and $V=79313/100000$. Neither gives a positive margin or an infeasibility theorem. These were incomplete extensions of the Gram basis.

The [extra-charge test](ch3.log) kept the fourth-degree quartet terms and allowed column phase charge vectors of $\ell^1$ norm up to three, scalar and normal charges up to four. It used the original determinant multipliers and conditional harmonics. The quartet cone had 607 blocks and 328,705 coordinates. The [degree-five test](first.log) appended selected degree-five rows of the vector and scalar generators and degree-four rows of the normal generators in the T, B and S channels. It counted endpoint incidences in a row, including those of the terminal vector or normal, and admitted the added row when each slot occurred two or three times. It retained signed rank relations through degree ten. This is a smaller set than the complete degree-five program. [Size of that selection](centre.log) · [alternate size control](thin.log).

[expand.py](expand.py) reuses the [six-slot modules](../qutrit-support-descent/Six-seven.md). Use their numerical environment. Compilation below is for macOS.

~~~sh
export PYTHONPATH="../qutrit-support-descent:../qutrit-conditional-harmonics:../qutrit-aggregate-bases:../qutrit-beyond755:../qutrit-four-kernels:../qutrit-four-minors:../qutrit-independent-labels:../qutrit-four-gram:../qutrit-mean-fields:../qutrit-color-blocks:../qutrit-gram-stream:../qutrit-weight-five:../qutrit-weight-four:../qutrit-three-weights:../qutrit-anchor-lift:../qutrit-anchor-weights:../qutrit-nested-anchor:../qutrit-schur:../qutrit-gram-higher:../qutrit-cost-quadratic:../qutrit-trace-sos:../qutrit-cost-colors:../qutrit-distinct-triples:../qutrit-weighted-triples:../qutrit-projected-sos:../qutrit-tilted-bands"
export DYLIB=../qutrit-anchor-weights/scatter.dylib
cc -O3 -dynamiclib ../qutrit-anchor-weights/scatter.c -o "$DYLIB"
export CONTACTS=6
EXTRA=3 IT=38 SAVE=ch3 python expand.py 10 8 6
FILTER=centre UP=TBS RANK=10 IT=38 SAVE=first python expand.py 8 6 4
FILTER=centre UP=TBS RANK=10 COUNT=1 python expand.py
FILTER=thin UP=T RANK=10 COUNT=1 python expand.py
~~~
