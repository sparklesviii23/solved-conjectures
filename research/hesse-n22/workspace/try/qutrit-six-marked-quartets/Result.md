# Four-slot terms with omitted weights

[marked.py](marked.py) gives different weight monomials their own four-slot equations. A missing weight permits an unweighted count contraction when a geometry term is independent of that slot. With six contacts the complementary operator $3I-\sum_{i\in S}u_iP_i$ for four distinct slots $S$ has rank at most two, because only two rank-one effects remain. The last run tests multiples of its vanishing determinant. All three optimization runs at 0.79313 finished without positive margins. The size log records the number of generated columns and equations.

**Scope.** These are floating-point discovery runs. Nonpositive solver estimates give no infeasibility certificate.

[one.log](one.log) · [rank.log](rank.log) · [size.log](size.log) · [test.log](test.log)

## Replay

From this directory use the numerical environment of the [six-contact relaxation](../qutrit-support-descent/Six-seven.md) and its sibling modules. The compilation command is for macOS. Run each note in a fresh shell with the numerical environment active.

~~~sh
export PYTHONPATH="../qutrit-support-descent:../qutrit-conditional-harmonics:../qutrit-aggregate-bases:../qutrit-beyond755:../qutrit-four-kernels:../qutrit-four-minors:../qutrit-independent-labels:../qutrit-four-gram:../qutrit-mean-fields:../qutrit-color-blocks:../qutrit-gram-stream:../qutrit-weight-five:../qutrit-weight-four:../qutrit-three-weights:../qutrit-anchor-lift:../qutrit-anchor-weights:../qutrit-nested-anchor:../qutrit-schur:../qutrit-gram-higher:../qutrit-cost-quadratic:../qutrit-trace-sos:../qutrit-cost-colors:../qutrit-distinct-triples:../qutrit-weighted-triples:../qutrit-projected-sos:../qutrit-tilted-bands"
export DYLIB=../qutrit-anchor-weights/scatter.dylib
cc -O3 -dynamiclib ../qutrit-anchor-weights/scatter.c -o "$DYLIB"
export CONTACTS=6
python marked.py size
SAVE=test IT=39 python marked.py .79313 3 8 6 4 0002
SAVE=one IT=46 python marked.py .79313 3 8 6 4 0003
RANK4=3 SAVE=rank IT=45 python marked.py .79313 3 8 6 4 2222
~~~
