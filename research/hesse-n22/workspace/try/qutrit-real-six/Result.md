# Numerical discovery for jointly real measurements

These are floating-point searches. Only the [separate exact verification](../qutrit-real-outcomes/Result.md) establishes the theorem. A failed search is a failure of that run to produce a usable certificate. None of the unsuccessful runs gives a bound on the physical visibility.

[real.py](real.py) uses undirected Gram edges, a scalar triangle reduction, normal vectors, signed rank identities and local matrix squares on triples and quartets. The local searches [23](test23.log), [33](test33.log), [34](test34.log), [43](a43.log) and [44](a44.log) had no positive usable objective at 0.79313. The small [0.75 control](check75.log) was positive and the [0.78 control](check78.log) failed.

[kernel.py](kernel.py) adds conditional Legendre squares and a positive residual-frame test. The [smaller trial](k33.log) failed. At orders 4 and 3 with both additions the estimates were about 0.00398450 at [0.79313](k43.log) and 0.00104774 at [0.80](k80.log). Both led to exact certificates. The numerical objective is a normalized search margin, not a visibility increment.

[multi.py](multi.py) also varies weight multipliers, omissions and extra determinant identities. The [smaller model](late.log) failed. The [larger model](large.log) found a positive estimate at 0.79313. The weighted variant was positive at [0.80](alt80.log) and unsuccessful at [0.81](alt81.log) and [0.815](alt815.log). These variants were not used for the theorem.

## Discovery commands

Use a shell with Python, NumPy and SciPy and the earlier solver folders in this branch. The compile command below is for macOS. Run from this directory. The generated numerical arrays stay local.

~~~sh
export PYTHONPATH="../qutrit-support-descent:../qutrit-conditional-harmonics:../qutrit-aggregate-bases:../qutrit-beyond755:../qutrit-four-kernels:../qutrit-four-minors:../qutrit-independent-labels:../qutrit-four-gram:../qutrit-mean-fields:../qutrit-color-blocks:../qutrit-gram-stream:../qutrit-weight-five:../qutrit-weight-four:../qutrit-three-weights:../qutrit-anchor-lift:../qutrit-anchor-weights:../qutrit-nested-anchor:../qutrit-schur:../qutrit-gram-higher:../qutrit-cost-quadratic:../qutrit-trace-sos:../qutrit-cost-colors:../qutrit-distinct-triples:../qutrit-weighted-triples:../qutrit-projected-sos:../qutrit-tilted-bands"
export DYLIB=../qutrit-anchor-weights/scatter.dylib
cc -O3 -dynamiclib ../qutrit-anchor-weights/scatter.c -o "$DYLIB"
export CONTACTS=6
export PYTHONPATH=../qutrit-six-orbit:$PYTHONPATH
SAVE=test23 python real.py 2 3
SAVE=test33 python real.py 3 3
SAVE=test34 python real.py 3 4
LEVEL=2 SAVE=a43 IT=50 python real.py 4 3
LEVEL=2 SAVE=a44 IT=50 python real.py 4 4
VIS=.75 LEVEL=2 IT=36 SAVE=check75 python real.py 3 3
VIS=.78 LEVEL=2 IT=36 SAVE=check78 python real.py 4 3
LEVEL=2 SAVE=k33 python kernel.py 3 3
LEVEL=2 CAP=2 SAVE=k43 IT=50 python kernel.py 4 3
VIS=.80 LEVEL=2 CAP=2 SAVE=k80 IT=52 python kernel.py 4 3
BERN=1 OMIT=1 ID=4 LATE=2 SAVE=late python multi.py 3 3
BERN=1 OMIT=1 ID=4 LATE=2 CAP=2 SAVE=large python multi.py 4 3
VIS=.8 BERN=1 CAP=2 SAVE=alt80 IT=52 python multi.py 4 3
VIS=.81 BERN=1 CAP=2 SAVE=alt81 IT=50 python multi.py 4 3
VIS=.815 BERN=1 CAP=2 SAVE=alt815 IT=50 python multi.py 4 3
cd ../qutrit-real-outcomes
export PYTHONPATH=../qutrit-real-six:$PYTHONPATH
VIS=.80 LEVEL=2 CAP=2 python pack.py ../qutrit-real-six/k80 trial 4 3
python3 -IS replay.py trial.json.gz
LEVEL=2 CAP=2 python pack.py ../qutrit-real-six/k43 second 4 3
python3 -IS replay.py second.json.gz
~~~

The exporter uses Cholesky factors and integer rounding. The exact replay reads only the resulting records. Solver iteration details can depend on the numerical libraries. The submitted exact data can be checked without any numerical packages or dynamic library.
