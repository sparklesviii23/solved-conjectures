# A marked spectral direction on six contacts

**Numerical negative result.** The target is $V=79313/100000$. These experiments mark one pure cost of trace one, at resolving weight $1/2$. They allow arbitrary weights on the other five contacts. Both searches missed a positive margin. They give no upper bound.

In the [marked contraction algebra](../qutrit-six-marked-resolution/Result.md), keep the contact projector $P_*$ and an additional fixed rank-one direction $Z$ orthogonal to it. The marked cost is
\[
 A_*=(1-r)(I-P_*)+(2r-1)Z,\qquad 1/2\le r\le1.
\]
Use the index 6 for $Z$ and indices 0 through 5 for the contacts. The fixed axis is absent from the resolving sum. In a word paired against the marked cost, evaluate the trace against $A_*$ explicitly. The extra three-slot tests replace the marked contact geometry by $Z$ while retaining its label. The extra four-slot tests use $Z$ as a fourth geometric direction with the three labelled columns held fixed. The zero identities are determinant and adjugate identities, as in the marked calculation. Both trials set $r=1$.

[Small trial](axis2.log) · [larger trial](axis3.log) · [physical checks](check.log). The check at zero loss shift gave no eigenvalue below $-10^{-6}$ across 3,297 blocks and verified 600 random contractions. This checks a numerical implementation at a sample.

## Replay

Use NumPy and SciPy, the earlier numerical environment and the macOS compilation command.

~~~sh
export PYTHONPATH="../qutrit-support-descent:../qutrit-conditional-harmonics:../qutrit-aggregate-bases:../qutrit-beyond755:../qutrit-four-kernels:../qutrit-four-minors:../qutrit-independent-labels:../qutrit-four-gram:../qutrit-mean-fields:../qutrit-color-blocks:../qutrit-gram-stream:../qutrit-weight-five:../qutrit-weight-four:../qutrit-three-weights:../qutrit-anchor-lift:../qutrit-anchor-weights:../qutrit-nested-anchor:../qutrit-schur:../qutrit-gram-higher:../qutrit-cost-quadratic:../qutrit-trace-sos:../qutrit-cost-colors:../qutrit-distinct-triples:../qutrit-weighted-triples:../qutrit-projected-sos:../qutrit-tilted-bands"
export DYLIB=../qutrit-anchor-weights/scatter.dylib
cc -O3 -dynamiclib ../qutrit-anchor-weights/scatter.c -o "$DYLIB"
export CONTACTS=6
export PYTHONPATH=../qutrit-six-orbit:$PYTHONPATH
export PYTHONPATH=../qutrit-six-marked-resolution:$PYTHONPATH
A=.5 L=0 H=1 R=1 ZD=2 TDEG=6 IT=36 python axis.py 0 6
A=.5 L=0 H=1 R=1 ZD=3 TDEG=6 MINOR=1 MINORS=TBS IT=46 python axis.py 3 6
A=.5 L=0 H=1 R=1 ZD=3 TDEG=6 MINOR=1 MINORS=TBS python check.py 3 6
~~~
