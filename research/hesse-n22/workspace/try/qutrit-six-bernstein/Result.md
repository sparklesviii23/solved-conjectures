# Local Bernstein coefficients on six contacts

[tensor.py](tensor.py) uses the degree-two Bernstein basis in each of the three local weights $u,v,w\in[1,2]$ with $\sum_i u_i=9$. Permutations reduce the 27 nodes to ten orbits. The signed target and quartet transfers are shared. Each node gets an independent geometric Gram decomposition for the local strategies. The lower endpoint gives a constant residual-frame constraint.

None of four runs at 0.79313 had a positive objective. The largest run had appreciable residuals. The method did not close the gap between the [exact window](../qutrit-six-weight-window/Result.md) and this wider interval.

**Scope.** These are floating-point discovery runs. Nonpositive solver estimates give no infeasibility certificate.

[base.log](base.log) · [t8.log](t8.log) · [tq.log](tq.log) · [x8.log](x8.log)

## Replay

From this directory use the numerical environment of the [six-contact relaxation](../qutrit-support-descent/Six-seven.md) and its sibling modules. The compilation command is for macOS. Run each note in a fresh shell with the numerical environment active.

~~~sh
export PYTHONPATH="../qutrit-support-descent:../qutrit-conditional-harmonics:../qutrit-aggregate-bases:../qutrit-beyond755:../qutrit-four-kernels:../qutrit-four-minors:../qutrit-independent-labels:../qutrit-four-gram:../qutrit-mean-fields:../qutrit-color-blocks:../qutrit-gram-stream:../qutrit-weight-five:../qutrit-weight-four:../qutrit-three-weights:../qutrit-anchor-lift:../qutrit-anchor-weights:../qutrit-nested-anchor:../qutrit-schur:../qutrit-gram-higher:../qutrit-cost-quadratic:../qutrit-trace-sos:../qutrit-cost-colors:../qutrit-distinct-triples:../qutrit-weighted-triples:../qutrit-projected-sos:../qutrit-tilted-bands"
export DYLIB=../qutrit-anchor-weights/scatter.dylib
cc -O3 -dynamiclib ../qutrit-anchor-weights/scatter.c -o "$DYLIB"
export CONTACTS=6
SAVE=base python tensor.py .79313 3 6 6 1 2
SAVE=x8 IT=40 python tensor.py .79313 3 8 6 1 2
SAVE=tq python tensor.py .79313 4 6 6 1 2
SAVE=t8 IT=45 python tensor.py .79313 4 8 6 1 2
~~~
