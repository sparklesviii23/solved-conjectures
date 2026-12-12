# Five independent draws coupled to distinct labels

**Floating-point negative result.** The [0.764 trial](f764.log) in [five.py](five.py) retained a nonpositive objective near $-1.17\cdot 10^{-7}$. It supplied no proof, no counterexample and no upper bound.

A third block couples five independent draws to the [conditional harmonic search](../qutrit-conditional-harmonics/Result.md). It uses the [independent-draw algebra](../qutrit-independent-labels/graph.py) at degree three. Auxiliary labels occurring just once can be contracted by the frame moment. The cost terms with at most three surviving neighbors have a direct translation into the existing four- and three-slot arrays. Expand a sum on independent draws by the equality partition of its slots. A partition into four classes gives a distinct quartet. A partition into three or fewer classes gives a triple with weight exponents equal to the class sizes. Divide by the number of ordered completions, 1, 7 or 56 respectively for three, two or one classes. The trial introduced 66 signed couplings. It kept the ternary balance constraints of the independent draws separate.

## Replay

Use the numerical dependencies of the [0.762 run](../qutrit-conditional-harmonics/Result.md#floating-point-discovery) in a scratch copy. The compiler and DYLIB lines apply to macOS.

~~~sh
export PYTHONPATH=../qutrit-conditional-harmonics:../qutrit-aggregate-bases:../qutrit-beyond755:../qutrit-four-kernels:../qutrit-four-minors:../qutrit-independent-labels:../qutrit-four-gram:../qutrit-mean-fields:../qutrit-color-blocks:../qutrit-gram-stream:../qutrit-weight-five:../qutrit-weight-four:../qutrit-three-weights:../qutrit-anchor-lift:../qutrit-anchor-weights:../qutrit-nested-anchor:../qutrit-schur:../qutrit-gram-higher:../qutrit-cost-quadratic:../qutrit-trace-sos:../qutrit-cost-colors:../qutrit-distinct-triples:../qutrit-weighted-triples:../qutrit-projected-sos:../qutrit-tilted-bands
cc -O3 -dynamiclib ../qutrit-anchor-weights/scatter.c -o ../qutrit-anchor-weights/scatter.dylib
export DYLIB=../qutrit-anchor-weights/scatter.dylib
python five.py 5 3
SAVE=f764 IT=60 TOL=2e-7 python five.py 5 3 .764
~~~
