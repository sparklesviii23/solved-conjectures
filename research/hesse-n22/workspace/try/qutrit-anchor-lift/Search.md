# Search notes for the marked contact

**Exploratory floating point.** The [proof](Result.md) uses the rounded files and independent checks. No solver status or grid margin is an acceptance criterion.

The first exchange tests marked a [heaviest contact](../qutrit-nested-anchor/w17all.log) or a [minimum trace](../qutrit-nested-anchor/amin.log) with probability .17. Both left unresolved violations. In the [affine test](../qutrit-nested-anchor/afull.log) at total trace 2.5 the margin was .0121671 and the last observed violation was about 3.9e−6. Only a subset of weights was separated at each iteration and 73 of 418 geometries had no accepted initial solution. The [Bernstein search](../qutrit-nested-anchor/bern.log) lost its margin at degrees 2 through 6 and had a residual at degree 9. The [centered search](../qutrit-nested-anchor/centered.log) lost its margin at anchor weight .0001 and total 2.5. Other finite runs need not generalize to all costs or weights.

[Direct coefficient comparison](../qutrit-anchor-weights/forms.log) checks the weight expansion. The unlifted semidefinite test lost its margin at .75, .17 and total trace 2.5 with both [12/10/8/8](../qutrit-anchor-weights/c12.log) and [12/10/10/8](../qutrit-anchor-weights/mid10.log) degrees. The lifted [12/10/8/8](e12.log) and [12/10/10/8](e1010.log) runs also lost their margins there. At lower degree the [sweep](bands.log) returned a positive objective at total trace 3, leading to the verified [fixed certificate](av3replay.log). The [interval fit](band3.log) also passed. [Further tests](extended.log) illustrate positive and negative fitted margins before exact charges. A [selection experiment](tilt.log) marking a minimum of \(s_i/(1+c p_i)\) and adding the implied trace inequalities also failed at the tested points. No failure provides a counterexample.

## Replay of numerical searches

Use NumPy, SciPy, highspy and Clarabel. From this directory use a scratch copy if preserving floating-point checkpoints. The scatter helper accelerates assembly on macOS, with a NumPy fallback if DYLIB is unset.

~~~sh
export PYTHONPATH=../qutrit-anchor-weights:../qutrit-nested-anchor:../qutrit-schur:../qutrit-gram-higher:../qutrit-cost-quadratic:../qutrit-trace-sos:../qutrit-cost-colors:../qutrit-distinct-triples:../qutrit-weighted-triples:../qutrit-projected-sos:../qutrit-tilted-bands
(
 cd ../qutrit-nested-anchor
 CYCLE=1 SEED=0 SAVE=w17all python nested.py .17 418 3 16 2 1 1
 CYCLE=1 SEED=0 SAVE=amin python nested.py .17 418 3 16 2 1 1 2.33 .75 min
 BOX=1 PP=0,.06,.105,.17,.25,.333333 EXACT=1 CYCLE=2 SEED=0 SAVE=afull python affine.py .17 418 6 22 2 2 1 2.33 .75 min
 sh bern.sh
 sh centered.sh
)
(
 cd ../qutrit-anchor-weights
 cc -O3 -dynamiclib scatter.c -o scatter.dylib
 EXACT=1 python forms.py
 SAVE=rep python solve.py .17 2.33 10 8 8 6 1 2 2 .73
 python pack.py rep.npz try.gz
 DYLIB=./scatter.dylib SAVE=c12 python compact.py .17 2.33 12 10 8 8 1 2 2 .75
 DYLIB=./scatter.dylib SAVE=mid10 python compact.py .17 2.33 12 10 10 8 1 2 2 .75
)
export DYLIB=../qutrit-anchor-weights/scatter.dylib
export FILL=2
sh bands.sh
sh tilt.sh
SAVE=e12 python slack.py .17 2.33 12 10 8 8 1 2 2 .75
SAVE=e1010 python slack.py .17 2.33 12 10 10 8 1 2 2 .75
SAVE=rep74 python slack.py .17 2.33 10 8 8 6 1 2 2 .74
python pack2.py rep74.npz gen74.gz
python pack2.py f.17-2.83.npz gen.gz
SAVE=bandtrial python fitregion.py av3.gz .17,.185,3,10
python fitregion.py av3.gz .17,.185,2.95,10 .17,.17,2.75,3 .17,.2,3.2,10 .17,.25,3.5,10 .17,1/3,4,10 .17,1/3,5,10
~~~
