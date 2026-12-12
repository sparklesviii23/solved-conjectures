# Pair-conditioned tensor tests at 0.764

**Floating-point negative result.** The extra tests in [pairspin.py](pairspin.py) left a last retained objective near $-6.94\cdot10^{-8}$ in the [0.764 search](p764.log). No candidate proceeded to exact verification. This gives no upper bound.

The starting point is the [conditional harmonic construction](../qutrit-conditional-harmonics/Result.md). Fix an ordered pair of labels. On the other two slots $k,l$ use powers of $z=v_k^*v_l$ and $\bar z$, with matching phase degrees in the two row generators. One family uses the scalar harmonic factors of degree up to four, including $(3|z|^2-1)/2$ and $(10|z|^4-8|z|^2+1)/3$. Another starts with the frame Bessel complement and takes entrywise products with extra copies of the Gram matrix and its conjugate. For exponents $m+n\ge1$ this gives a diagonal with weight $u_k$ minus the full sum with kernel $u_k u_l z^m\bar z^n/3$. In both families the diagonal is returned to the triple cone. The new family added 270 blocks for the cost and binary channels.

## Replay

Use the numerical dependencies of the [0.762 run](../qutrit-conditional-harmonics/Result.md#floating-point-discovery) in a scratch copy. The compiler and DYLIB lines apply to macOS.

~~~sh
export PYTHONPATH=../qutrit-conditional-harmonics:../qutrit-aggregate-bases:../qutrit-beyond755:../qutrit-four-kernels:../qutrit-four-minors:../qutrit-independent-labels:../qutrit-four-gram:../qutrit-mean-fields:../qutrit-color-blocks:../qutrit-gram-stream:../qutrit-weight-five:../qutrit-weight-four:../qutrit-three-weights:../qutrit-anchor-lift:../qutrit-anchor-weights:../qutrit-nested-anchor:../qutrit-schur:../qutrit-gram-higher:../qutrit-cost-quadratic:../qutrit-trace-sos:../qutrit-cost-colors:../qutrit-distinct-triples:../qutrit-weighted-triples:../qutrit-projected-sos:../qutrit-tilted-bands
cc -O3 -dynamiclib ../qutrit-anchor-weights/scatter.c -o ../qutrit-anchor-weights/scatter.dylib
export DYLIB=../qutrit-anchor-weights/scatter.dylib
python pairspin.py
SAVE=p764 IT=60 TOL=2e-7 python pairspin.py .764
~~~
