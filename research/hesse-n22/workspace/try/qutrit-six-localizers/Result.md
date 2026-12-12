# Complementary principal minors and weight profiles

[local.py](local.py) forms the principal two- and three-slot determinants of the residual frame operator, times nonnegative endpoint factors. For example the two-slot determinant, after removing a constant factor, is $9-3u-3v+uv(1-x_{01})$. The degree-four setting of the additional blocks in this run produced only scalar ratio blocks. It did not give a positive margin for $1\le u_i\le2$ at 0.79313.

[profiles.py](profiles.py) fixes $h=\sum_i u_i^2/9$ and uses the resulting conditional expectation of the square of a third weight. It adds Jensen's inequality for the remaining three weights. At 0.79313 the small relaxation found positive numerical values at $h=1.5,2.25,2.6$ and no positive value at $1.55,1.6,1.8$. Two larger tests at $1.8$ also did not find positive values. No interpolation between these values is inferred. The separate [high-moment certificate](../qutrit-six-weight-moment/Result.md) treats the upper range rigorously.

**Scope.** These are floating-point discovery runs. Nonpositive solver estimates give no infeasibility certificate.

[cap.log](cap.log) · [var1.5.log](var1.5.log) · [var1.55.log](var1.55.log) · [var1.8.log](var1.8.log) · [var16.log](var16.log) · [var18q.log](var18q.log) · [var2.25.log](var2.25.log) · [var2.6.log](var2.6.log) · [varplus.log](varplus.log)

## Replay

From this directory use the numerical environment of the [six-contact relaxation](../qutrit-support-descent/Six-seven.md) and its sibling modules. The compilation command is for macOS. Run each note in a fresh shell with the numerical environment active.

~~~sh
export PYTHONPATH="../qutrit-support-descent:../qutrit-conditional-harmonics:../qutrit-aggregate-bases:../qutrit-beyond755:../qutrit-four-kernels:../qutrit-four-minors:../qutrit-independent-labels:../qutrit-four-gram:../qutrit-mean-fields:../qutrit-color-blocks:../qutrit-gram-stream:../qutrit-weight-five:../qutrit-weight-four:../qutrit-three-weights:../qutrit-anchor-lift:../qutrit-anchor-weights:../qutrit-nested-anchor:../qutrit-schur:../qutrit-gram-higher:../qutrit-cost-quadratic:../qutrit-trace-sos:../qutrit-cost-colors:../qutrit-distinct-triples:../qutrit-weighted-triples:../qutrit-projected-sos:../qutrit-tilted-bands"
export DYLIB=../qutrit-anchor-weights/scatter.dylib
cc -O3 -dynamiclib ../qutrit-anchor-weights/scatter.c -o "$DYLIB"
export CONTACTS=6
export PYTHONPATH=../qutrit-six-weight-window:$PYTHONPATH
LO=1 HI=2 SAVE=cap IT=48 TOL=2e-8 python local.py .79313 4 6 6
for h in 1.5 1.55 1.6 1.8 2.25 2.6
do
  name=var$h
  if [ "$h" = 1.6 ]; then name=var16; fi
  H=$h SLACK=1 SAVE=$name IT=42 TOL=2e-8 python profiles.py .79313 3 8 6 4
done
H=1.8 SLACK=1 SAVE=var18q IT=47 TOL=2e-8 python profiles.py .79313 4 8 6 4
H=1.8 SLACK=1 SAVE=varplus IT=52 TOL=2e-7 ANG=1 python profiles.py .79313 4 12 10 6
~~~
