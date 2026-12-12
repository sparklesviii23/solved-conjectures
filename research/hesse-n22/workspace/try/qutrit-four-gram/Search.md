# Search diagnostics and unsuccessful checks

**Exact.** The two files accepted in the [proof](Result.md) are q7375.gz and q737.gz. With the smaller geometry blocks at 59/80, [raw.gz](raw.gz) failed the [exact error check](rejected.log). A reflected projection attempt still had a negative net at [step 800](rejected_800.log) and [step 2500](rejected_pol.log). These checks concern those coefficient vectors only. An exact rejection of the first file can be replayed as follows.

~~~sh
D="$PWD"
cd "$(mktemp -d)"
python3 -IS "$D/verifyq.py" "$D/raw.gz"
~~~

The last assertion must fail with net approximately −0.0119945. Enlarging the degree of the T and S geometry blocks from 3 to 4 supplied the successful replacement.

**Floating point.** The [smaller trial](u7375.log) and [postprocessing](pol.log) illustrate why numerical objectives cannot substitute for rational checks. The [successful 59/80 search](u4t.log) used up to 80 steps. The [737/1000 search](u737.log) stopped on a later failed factorization and returned an earlier iterate. The real-valued linear constraints, symmetry selections, solver stopping criteria and eigenvalue clipping in the fit are unnecessary for exact replay. Direct [degree 3](test3.log) and [degree 4](test4.log) matrix tests gave small errors before the exact audits.

The [degree 3 trial](u74.log) and [degree 4 trial](d4.log) at .74 with main triple parameter 10 did not give a positive objective. The [trace-restricted trial](m75.log) also lost its margin at .75 with minimum .4. A separate [test](../qutrit-summed-effects/summed.py) allows transferring a signed effect from one stage to the other, so equality of ternary traces and completeness can be imposed after summing out the fourth index. Its [smaller](../qutrit-summed-effects/s74.log) and [larger](../qutrit-summed-effects/s4.log) fits lost the margin at .74. [Independent sampling](../qutrit-independent-labels/graph.py) replaces the ordered distinct slots with independent draws with replacement. It contracts nonessential labels occurring once using the mean projector I/3 and averages auxiliary labels before enforcing ternary constraints. All [pilot runs](../qutrit-independent-labels/pilot.log) lost their margins. No failed fit proves an upper bound.

## Numerical replay

Run in a scratch copy with NumPy, SciPy, highspy and Clarabel. The compiler command is for macOS. Omit it and unset DYLIB, including in the scripts, on systems without that shared library. Timings and iterates can vary. The rejection trial below does not pack its unsuccessful iterates.

~~~sh
export PYTHONPATH=../qutrit-four-gram:../qutrit-mean-fields:../qutrit-color-blocks:../qutrit-gram-stream:../qutrit-weight-five:../qutrit-weight-four:../qutrit-three-weights:../qutrit-anchor-lift:../qutrit-anchor-weights:../qutrit-nested-anchor:../qutrit-schur:../qutrit-gram-higher:../qutrit-cost-quadratic:../qutrit-trace-sos:../qutrit-cost-colors:../qutrit-distinct-triples:../qutrit-weighted-triples:../qutrit-projected-sos:../qutrit-tilted-bands
cc -O3 -dynamiclib ../qutrit-anchor-weights/scatter.c -o ../qutrit-anchor-weights/scatter.dylib
export DYLIB=../qutrit-anchor-weights/scatter.dylib
python test4.py 3
python test4.py 4
SAVE=u737 python split.py 3 0 .737 .4 12 8 6
python packq.py u737.npz gen737.gz 3 0 .737 .4 12 8 6
B4=3 SAVE=u4t python split.py 4 0 .7375 .4 12 8 6
B4=3 python packq.py u4t.npz gen7375.gz 4 0 .7375 .4 12 8 6
SAVE=u7375 python split.py 3 0 .7375 .4 12 8 6
SAVE=pol python refine.py u7375.npz 2500 3 0 .7375 .4 12 8 6
SAVE=u74 python fit.py 3 0 .74 .4 10 8 6
B4=3 SAVE=d4 python split.py 4 0 .74 .4 10 8 6
TOP=.4 SAVE=m75 python fit.py 3 1 .75 .4 10 8 6
(cd ../qutrit-summed-effects && SAVE=s74 python summed.py 3 0 .74 .4 12 8 6 && B4=3 SAVE=s4 python summed.py 4 0 .74 .4 12 8 6)
(cd ../qutrit-independent-labels && sh pilot.sh)
~~~
