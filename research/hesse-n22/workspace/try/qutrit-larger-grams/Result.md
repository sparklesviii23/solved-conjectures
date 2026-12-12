# Unrestricted projective simulation of qutrit POVMs at 37/50

**Theorem, exact and computer-assisted.** Every finite measurement on complex three-space admits a convex mixture of labelled orthonormal-basis measurements with effects
\[
  \frac{37}{50}E_i+\frac{13}{150}\operatorname{tr}(E_i)I .
\]
There are no restrictions on weights, ranks, phases or the number of outcomes. This improves the [59/80 bound](../qutrit-four-gram/Result.md). The target 3/4 is still open.

## Exact replay

Keep the sibling experiments in place. From this directory use Python 3.13 or a compatible interpreter with the standard library only.

~~~sh
D="$PWD"
F="$D/../qutrit-four-gram"
cd "$(mktemp -d)"
python3 -IS "$F/verifyq.py" "$D/q74.gz"
python3 -IS "$F/auditq.py" "$D/q74.gz"
~~~

The [integer data](q74.gz) give [exact net](replay74.log)
\[
 \frac{193831662592431182799}{317616363720304230400}>0.6102 .
\]
The [audit](audit74.log) checks 469 matrix and determinant identities, 23 orbit tests, 738 signed contractions, exact cancellations on complex and padded rational frames, and six rejected mutations. These additional tests are separate from the proof.

## Proof

Use [Sections 1–4 of the four-contact proof](../qutrit-four-gram/Result.md) with \(V=37/50,\ \alpha=13/150,\ R=124/13\). The binary tests still imply \(s_i\le R s_j\). The sole changes of the Gram lists are as follows.

* In the [quartic three-contact part](../qutrit-weight-four/Result.md) use degree parameters 12, 10, 6 with side degree 6. Thus both the multiplier \(uv\) on constant weight rows and the multiplier \(u\) on rows \(1,v,w\) use geometry parameter 10. The probability monomials, their nonnegative multipliers, and all 290 free coefficients have the same interpretation. No trace interval is used.
* In the four-contact part use generator parameter 4 for T, B, S and R. The additional B and R terms use the same binary and trace-ratio inequalities, with larger positive Gram matrices. Products before taking traces use at most eight overlap factors. Taking a trace uses at most nine. The same zero identities and single-occurrence contractions apply.

The [same checker](../qutrit-four-gram/verifyq.py) reads these parameters from the file and checks every Gram matrix with integer arithmetic. The only possible new contribution to the error is already included when summing absolute coefficients in each array. After accounting for the three-contact part the remaining margin is approximately 0.61921 in certificate units. The four-contact charge is approximately 0.00895. Their exact difference is the positive rational number displayed above. Equations (1) and (2) of the linked proof contradict a strict separator. This proves the theorem.

## Numerical diagnostics

The [floating fit](g4.log) stopped when a later factorization failed. It returned the best earlier iterate. The acceptance decision uses only the integer data in the independent replay. The [smaller trial](u738.log) at .738 with triple parameter 8 and binary quartet parameter 3 lost its margin. A [tagged quartet search](../qutrit-tagged-four/t74.log) with smaller geometry blocks also lost its margin at .74. That trial permits one probability exponent to be zero, with multipliers 1 and \(3-u\) at the omitted slot. When a missing slot occurs in neither a cost nor an overlap factor, summing over it counts six choices. Other eliminations use the usual weighted identity resolution. The optional [block size](w74.log) and [contribution diagnostics](detail.log) are floating point.

Replay in a scratch directory with NumPy, SciPy, highspy and Clarabel. The compiler command is for macOS. Omit it and unset DYLIB on other platforms.

~~~sh
export PYTHONPATH=../qutrit-independent-labels:../qutrit-four-gram:../qutrit-mean-fields:../qutrit-color-blocks:../qutrit-gram-stream:../qutrit-weight-five:../qutrit-weight-four:../qutrit-three-weights:../qutrit-anchor-lift:../qutrit-anchor-weights:../qutrit-nested-anchor:../qutrit-schur:../qutrit-gram-higher:../qutrit-cost-quadratic:../qutrit-trace-sos:../qutrit-cost-colors:../qutrit-distinct-triples:../qutrit-weighted-triples:../qutrit-projected-sos:../qutrit-tilted-bands
cc -O3 -dynamiclib ../qutrit-anchor-weights/scatter.c -o ../qutrit-anchor-weights/scatter.dylib
export DYLIB=../qutrit-anchor-weights/scatter.dylib
B4=4 SAVE=g4 python ../qutrit-four-gram/split.py 4 0 .74 .4 12 10 6
python ../qutrit-four-gram/packq.py g4.npz gen74.gz 4 0 .74 .4 12 10 6
python weights.py q74.gz
python detail.py q74.gz
B4=3 SAVE=u738 python ../qutrit-four-gram/split.py 4 0 .738 .4 12 8 6
(cd ../qutrit-tagged-four && EXD=2 B4=3 SAVE=t74 python mix.py 3 0 .74 .4 12 8 6)
~~~
