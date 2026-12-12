# Numerical discovery for the pure cost with four other slots

**Scope.** These searches use floating point. The separate [five-outcome proof](../qutrit-pure-cost-exclusion/Result.md) checks integer files with an independent standard-library program. No upper bound on the achievable margins follows from the unsuccessful searches.

The first construction [pg.py](pg.py) uses weighted vectors and contracts the identity in the plane normal to a pure cost. Its [flagterms.py](flagterms.py) variant counts the unit normal separately. With four ordinary slots and degree five the weighted-vector program gave a positive estimate at [0.60](d5.60.log) and no positive estimate at [0.71](d5.71.log) or [0.79313](d5.log). The [degree-three normal-variant run](ft43.79313.log) also missed the target.

The new pair calculation uses unit vectors, explicit physical weights and the identity $BZ=0$ for the effect $B$ of the pure cost $Z$. The [equal-weight experiment](plane.py) led to [pairweight.py](pairweight.py). Neither the [first-degree](min1.log) nor the [second-degree](min2.log) weight factors alone gave positive estimates on the full weight domain. The successful [capac.py](capac.py) adds principal minors, scalar and matrix bounds on the residual effect, and conditioning on the total ordinary weight $s$.

At visibility $79313/100000$, conditioning on [a single sum of 2.5](capm2.5.log) gave a positive estimate. The wide interval [1.56 through 2.2](band2.2.log) also gave a positive estimate. Two wider tests [2.2 through 2.6](band2.6.log) and [2.6 through 3](band3.log) missed. Subdivision produced positive estimates in [2.2–2.3](b2.3.log), [2.3–2.4](b2.4.log), [2.4–2.5](b2.5.log), [2.5–2.6](b2.6.log), [2.6–2.7](b2.7.log), [2.7–2.8](b2.8.log), [2.8–2.9](b2.9.log) and [2.9–3](b3.0.log). These runs produced the candidates in [pack.log](../qutrit-pure-cost-exclusion/pack.log).

## Search replay

Use the numerical environment from [the six-contact calculation](../qutrit-support-descent/Six-seven.md) with its sibling modules. The compilation command is for macOS. Exact certificate checking requires none of these dependencies.

~~~sh
export PYTHONPATH="../qutrit-support-descent:../qutrit-conditional-harmonics:../qutrit-aggregate-bases:../qutrit-beyond755:../qutrit-four-kernels:../qutrit-four-minors:../qutrit-independent-labels:../qutrit-four-gram:../qutrit-mean-fields:../qutrit-color-blocks:../qutrit-gram-stream:../qutrit-weight-five:../qutrit-weight-four:../qutrit-three-weights:../qutrit-anchor-lift:../qutrit-anchor-weights:../qutrit-nested-anchor:../qutrit-schur:../qutrit-gram-higher:../qutrit-cost-quadratic:../qutrit-trace-sos:../qutrit-cost-colors:../qutrit-distinct-triples:../qutrit-weighted-triples:../qutrit-projected-sos:../qutrit-tilted-bands"
export DYLIB=../qutrit-anchor-weights/scatter.dylib
cc -O3 -dynamiclib ../qutrit-anchor-weights/scatter.c -o "$DYLIB"
export CONTACTS=6
export PYTHONPATH=../qutrit-six-orbit:$PYTHONPATH
for t in .60 .71 .79313; do VIS=$t python pg.py 4 5; done
python flagterms.py run 4 3
for m in min1 min2; do MD=$m python pairweight.py 8; done
MD=min2 S=2.5 python capac.py 8
MD=min2 LO=2.2 S=2.6 python capac.py 8
MD=min2 LO=2.6 S=3 python capac.py 8
MD=min2 LO=1.56 S=2.2 IT=65 SAVE=band2.2 python capac.py 8
low=2.2
for t in 2.3 2.4 2.5 2.6 2.7 2.8 2.9 3.0; do
  MD=min2 LO=$low S=$t IT=65 SAVE=b$t python capac.py 8
  low=$t
done
cd ../qutrit-pure-cost-exclusion
export PYTHONPATH=../qutrit-pure-gram:$PYTHONPATH
python pack.py
python3 -IS replay.py
~~~
