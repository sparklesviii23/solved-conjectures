# Conditional sums with all six slots

**Numerical discovery.** These runs target $79313/100000$ with arbitrary costs. [The proof](../qutrit-six-marked-certificate/Result.md) checks two regions independently. No failed search establishes an upper bound.

[marked.py](marked.py) retains one distinguished label even when it is absent from a local triple. The remaining five labels are exchangeable under uniform random permutations. Weights in the moment algebra are twice the physical weights. A node outside the marked positions with weight to the first power and at most one projector occurrence is removed by substituting the conditional residual frame divided by the count. Three-vertex determinant identities simplify scalar terms. The basis strategy can omit the distinguished label, which was missing from an [earlier control](../qutrit-single-anchor-six/Result.md).

[minor.py](minor.py) adds Gram matrices multiplied by principal determinants on quartets. The exponents in the ordinary triple blocks use products of endpoint distances, with one additional degree at one local position in the larger test. [pooled.py](pooled.py) separately couples fully symmetric four-slot tests to marked triples by contracting one unmarked slot before conditioning. This file is experimental and is not used by the certificates.

* The [equal control](flat.log) and [equal triples with only rank transfers](flat3.log) missed. With the added minors the [equal case](flatm.log), [0.6 against five 0.48 weights](ms06.log) and [0.7 against five 0.46 weights](skewm.log) were positive. These fixed-profile diagnostics permit substituting the same ordinary weight at every position.
* The [0.55 case with remaining weights in 0.45–0.55](window.log) missed in the smaller marked model, even though an [earlier certificate](../qutrit-six-weight-window/Result.md) already covers those weights. The [larger marked variant](w.55-.45.log) also missed. The [symmetric quartet variant](pooled.log) gave a positive estimate.
* For a marked weight of 0.7 and the other weights in 0–0.7, the [first](basic3.log) and [higher weight degree](w.7-0.log) runs missed. On the [0.4–0.52 slice](w.7-.4.log) the latter gave a positive estimate, verified in [extras.log](../qutrit-six-marked-certificate/extras.log). The [separate pooled fit](p7.log) was also positive numerically.
* [0.65–0.80 against 0.40–0.50](reg2.log) missed. The [0.68–0.72 trial](reg1.log) and [0.70–0.78 trial](sl.7.log) gave positive estimates. Two smaller fits with the same marked range as the first or a subinterval also gave positive estimates ([fit A](sl.68.log), [fit B](sl.69.log)). A solver breakdown on a late iteration is recorded in the logs. The candidate comes from an earlier iterate.

## Correcting the equality residual

[refine.py](refine.py) uses a Newton step in the space of positive matrices. Write the equality residual as $r=Cz+\mathcal B(X)$, keeping the target coefficient fixed and omitting its column from $C$ in the derivative. Solve the normal equations
$$
 (CC^*+\mathcal B \mathcal L_X\mathcal B^*)y=-r,\qquad
 \mathcal L_X(U)=UX+XU.
$$
With $U=\mathcal B^*y$, update each block by $(I+tU)X(I+tU)$ and the free coordinates by $tC^*y$. A line search uses the exact quadratic expansion in $t$, evaluated numerically. This retains positivity in exact arithmetic. [First correction](fix1.log) · [second correction](fix7.log) · [redundant subregion](fix69.log). In the first region the numerical residual sum decreased from about $3.59\cdot 10^{-5}$ to $5.20\cdot 10^{-13}$. The original rounded file [fails](../qutrit-six-marked-certificate/rejection.log). The two corrected and newly rounded files [pass](../qutrit-six-marked-certificate/exact.log).

## Search replay

Use the numerical environment from the [six-contact calculation](../qutrit-support-descent/Six-seven.md). The compilation command is for macOS. Export to trial filenames so the checked files remain unchanged. The solver can vary by platform.

~~~sh
export PYTHONPATH="../qutrit-support-descent:../qutrit-conditional-harmonics:../qutrit-aggregate-bases:../qutrit-beyond755:../qutrit-four-kernels:../qutrit-four-minors:../qutrit-independent-labels:../qutrit-four-gram:../qutrit-mean-fields:../qutrit-color-blocks:../qutrit-gram-stream:../qutrit-weight-five:../qutrit-weight-four:../qutrit-three-weights:../qutrit-anchor-lift:../qutrit-anchor-weights:../qutrit-nested-anchor:../qutrit-schur:../qutrit-gram-higher:../qutrit-cost-quadratic:../qutrit-trace-sos:../qutrit-cost-colors:../qutrit-distinct-triples:../qutrit-weighted-triples:../qutrit-projected-sos:../qutrit-tilted-bands"
export DYLIB=../qutrit-anchor-weights/scatter.dylib
cc -O3 -dynamiclib ../qutrit-anchor-weights/scatter.c -o "$DYLIB"
export CONTACTS=6
export PYTHONPATH=../qutrit-six-orbit:$PYTHONPATH
export MD=2
A=.72 K=.68 L=.4 H=.52 IT=52 SAVE=reg1 python minor.py 3 6
A=.78 K=.7 L=.4 H=.5 IT=60 SAVE=sl.7 python minor.py 3 6
A=.72 K=.68 L=.4 H=.52 python refine.py reg1
A=.78 K=.7 L=.4 H=.5 python refine.py sl.7
cd ../qutrit-six-marked-certificate
export PYTHONPATH=../qutrit-six-marked-resolution:$PYTHONPATH
A=.72 K=.68 L=.4 H=.52 python pack.py ../qutrit-six-marked-resolution/reg1_fix trial1
A=.78 K=.7 L=.4 H=.5 python pack.py ../qutrit-six-marked-resolution/sl.7_fix trial2
python3 -IS replay.py trial1.json.gz trial2.json.gz
~~~

Additional controls from this directory in a fresh shell with the same search environment follow.

~~~sh
export PYTHONPATH="../qutrit-support-descent:../qutrit-conditional-harmonics:../qutrit-aggregate-bases:../qutrit-beyond755:../qutrit-four-kernels:../qutrit-four-minors:../qutrit-independent-labels:../qutrit-four-gram:../qutrit-mean-fields:../qutrit-color-blocks:../qutrit-gram-stream:../qutrit-weight-five:../qutrit-weight-four:../qutrit-three-weights:../qutrit-anchor-lift:../qutrit-anchor-weights:../qutrit-nested-anchor:../qutrit-schur:../qutrit-gram-higher:../qutrit-cost-quadratic:../qutrit-trace-sos:../qutrit-cost-colors:../qutrit-distinct-triples:../qutrit-weighted-triples:../qutrit-projected-sos:../qutrit-tilted-bands"
export DYLIB=../qutrit-anchor-weights/scatter.dylib
cc -O3 -dynamiclib ../qutrit-anchor-weights/scatter.c -o "$DYLIB"
export CONTACTS=6
export PYTHONPATH=../qutrit-six-orbit:$PYTHONPATH
A=.5 FIX=1 python marked.py 2 8
A=.5 FIX=1 QTYPES='' python marked.py 3 8
A=.5 FIX=1 IT=65 python minor.py 3 8
A=.7 FIX=.92 IT=60 python minor.py 3 8
A=.6 FIX=.96 IT=55 python minor.py 3 8
A=.55 L=.45 python minor.py 3 8
A=.7 python marked.py 3 8
A=.55 L=.45 MD=2 IT=46 python minor.py 3 6
A=.7 L=0 H=.7 MD=2 IT=46 python minor.py 3 6
A=.7 L=.4 H=.52 MD=2 IT=46 python minor.py 3 6
A=.55 L=.45 OBJECT=5 MD=2 IT=47 python pooled.py 0 6 4
A=.7 L=.4 H=.52 OBJECT=5 MD=2 IT=47 python pooled.py 0 6 4
A=.8 K=.65 L=.4 H=.5 MD=2 IT=46 python minor.py 3 6
A=.72 K=.68 L=.43 H=.49 MD=2 IT=60 python minor.py 3 6
A=.72 K=.69 L=.4 H=.5 MD=2 IT=60 SAVE=sl.69 python minor.py 3 6
A=.72 K=.69 L=.4 H=.5 MD=2 python refine.py sl.69
~~~

Two additional fully symmetric quartet fits did not give positive margins when the five ordinary slots ranged through [0.4,0.6] and the distinguished slot was in [0,0.4] or [0.6,1]. [Low](ptest.4.log) · [high](ptest1.log). With the same numerical environment, run

~~~sh
A=.4 K=0 L=.4 H=.6 MD=2 IT=49 OBJECT=5 python pooled.py 0 6 4
A=1 K=.6 L=.4 H=.6 MD=2 IT=49 OBJECT=5 python pooled.py 0 6 4
~~~
