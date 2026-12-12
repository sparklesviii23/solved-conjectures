# Eight-contact and eight-outcome theorem at 153/200

**Exact computer-assisted result.** Every qutrit POVM with at most eight outcomes is projective-simulable at $V=153/200=0.765$, with arbitrary ranks. At this visibility any strict separation for the unrestricted problem would require an extreme maximizing input with nine positive, linearly independent rank-one effects.

## Certificate

Use the [contact inequality and counting proof](Result.md#counting-proof) with $n=8$, $\alpha=47/600$, and $R=506/47$. The positive-contact count may be smaller by zero padding. The [full integer check](exact8.log) on [v8.gz](v8.gz) gives
$$
 63\delta=\frac{1475760379779}{274877906944},\qquad
 63\delta-D_3-D_4=\frac{1371484426048479303147}{256256138211334553600}>0 .
$$
Thus the assumption of strict loss on every labelled basis leads to a contradiction. The proof allows arbitrary cost traces and arbitrary directions in the two-dimensional complementary planes.

The [rank argument](Six-seven.md#2-from-contacts-to-outcomes) shows that any extreme qutrit input with a higher-rank effect has at most seven spectral contacts. If every effect has rank one, the number of positive contacts is at most the outcome count and at most nine. A linear dependence of positive rank-one effects would give a two-sided perturbation by varying their coefficients. This proves both conclusions. For a larger label set the conclusion about the maximizing input refers to the separator's optimization, not to the ranks of the original measurement.

The [block audit](audit8.log) checks the 5,195 positive definite blocks and the sign changes after removal of either major conditional family. Independent checks cover [582 transfer terms](contraction8.log), [harmonics](angles8.log), and [21,304 sorted weight vectors](masses8.log) with 256 trace corners and 22 marked exponent patterns. These finite weight checks supplement the continuous counting argument.

## Replay

From this directory, using Python 3.10 or later with assertions active, the standard library suffices.

~~~sh
python3 -IS replay.py v8.gz 153/200 8
sh check.sh 8 153/200
shasum -a 256 -c SHA256-8
~~~

For the optional [numerical discovery](c8.log) and [packing step](pack8.log), use the [harmonic setup](Result.md#floating-point-discovery) in a scratch copy.

~~~sh
CONTACTS=8 SAVE=c8 IT=62 TOL=2e-7 python spherical.py .765
CONTACTS=8 python pack.py c8.npz k8.gz 4 0 .765 .4 12 10 6
python3 -IS export.py k8.gz v8.gz
~~~
