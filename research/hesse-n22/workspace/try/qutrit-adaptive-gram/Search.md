# Diagnostics on bigger lists of local tests

**Floating point only.** Repeating the [37/50 construction](../qutrit-larger-grams/Result.md) at [.75](../qutrit-larger-grams/g75.log) and adding the third conditional overlap power at [.745](../qutrit-larger-grams/d745.log) both lost the margin. A separate [adaptive test](p745.log) at .745 keeps selected geometry rows and increases the weight lists. It includes a positive Gram polynomial with weight rows \(1,u,v,w,uv,vw,wu\) and factors from the box constraints \(0\le u,v,w\le3\). This also lost its margin. Negative solver estimates close to zero refer only to these searches and imply no upper bound. See also the separate [analytic endpoint inequality](../qutrit-endpoint-swap/Result.md).

Use a scratch copy with NumPy, SciPy, highspy and Clarabel. Omit the compiler command and DYLIB assignment away from macOS.

~~~sh
export PYTHONPATH=../qutrit-four-gram:../qutrit-mean-fields:../qutrit-color-blocks:../qutrit-gram-stream:../qutrit-weight-five:../qutrit-weight-four:../qutrit-three-weights:../qutrit-anchor-lift:../qutrit-anchor-weights:../qutrit-nested-anchor:../qutrit-schur:../qutrit-gram-higher:../qutrit-cost-quadratic:../qutrit-trace-sos:../qutrit-cost-colors:../qutrit-distinct-triples:../qutrit-weighted-triples:../qutrit-projected-sos:../qutrit-tilted-bands
cc -O3 -dynamiclib ../qutrit-anchor-weights/scatter.c -o ../qutrit-anchor-weights/scatter.dylib
export DYLIB=../qutrit-anchor-weights/scatter.dylib
SAVE=g75 python ../qutrit-four-gram/split.py 4 0 .75 .4 12 10 6
SAVE=d745 IT=65 python ../qutrit-larger-grams/d3.py 4 0 .745 .4 12 10 6
SAVE=p745 LEAN=2 PLUS=1 IT=65 python menu_fit.py 4 0 .745 .4 12 10 8
~~~
