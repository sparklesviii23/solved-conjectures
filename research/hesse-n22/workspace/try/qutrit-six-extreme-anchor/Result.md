# Conditioning on an extreme contact weight

[base.py](base.py) fixes a weight $r$ at a chosen ray $X$. For the two other weights and projectors it uses the conditional difference $wZ-(3I-rX-vY)/4$. The target uses the trace of the fixed cost. [star.py](star.py) adds four-slot terms on the chosen ray and three other contacts. Most runs take the chosen weight to be largest, so $0\le v,w\le r$. The last run takes the smallest weight to be 0.6 instead. Three runs also use Bernstein products in the two free variables.

All eleven tests at 0.79313 ended without a positive margin. These restrictions keep only strategies through the chosen ray in the local sums and appear weaker than the unrestricted ordered-triple method, even near the equal-weight point.

**Scope.** These are floating-point discovery runs. Nonpositive solver estimates give no infeasibility certificate.

[b1.5.log](b1.5.log) · [b2.log](b2.log) · [b3.log](b3.log) · [center.log](center.log) · [star1.5.log](star1.5.log) · [star2.7.log](star2.7.log) · [star2.log](star2.log) · [weak.log](weak.log) · [wide1.65.log](wide1.65.log) · [wide2.7.log](wide2.7.log) · [wide2.log](wide2.log)

## Replay

From this directory use the numerical environment of the [six-contact relaxation](../qutrit-support-descent/Six-seven.md) and its sibling modules. The compilation command is for macOS. Run each note in a fresh shell with the numerical environment active.

~~~sh
export PYTHONPATH="../qutrit-support-descent:../qutrit-conditional-harmonics:../qutrit-aggregate-bases:../qutrit-beyond755:../qutrit-four-kernels:../qutrit-four-minors:../qutrit-independent-labels:../qutrit-four-gram:../qutrit-mean-fields:../qutrit-color-blocks:../qutrit-gram-stream:../qutrit-weight-five:../qutrit-weight-four:../qutrit-three-weights:../qutrit-anchor-lift:../qutrit-anchor-weights:../qutrit-nested-anchor:../qutrit-schur:../qutrit-gram-higher:../qutrit-cost-quadratic:../qutrit-trace-sos:../qutrit-cost-colors:../qutrit-distinct-triples:../qutrit-weighted-triples:../qutrit-projected-sos:../qutrit-tilted-bands"
export DYLIB=../qutrit-anchor-weights/scatter.dylib
cc -O3 -dynamiclib ../qutrit-anchor-weights/scatter.c -o "$DYLIB"
export CONTACTS=6
for t in 2 3 1.5
do
  SAVE=b$t python base.py $t 8 6 4
done
for t in 2 2.7 1.5
do
  SAVE=star$t IT=42 python star.py .79313 2 $t 8 6 4
done
SAVE=center IT=45 python star.py .79313 3 2 8 6 4
for t in 2 2.7 1.65
do
  BERN=1 SAVE=wide$t IT=47 python star.py .79313 3 $t 8 6 6
done
SAVE=weak IT=42 LO=.6 HI=3 python star.py .79313 3 .6 8 6 6
~~~
